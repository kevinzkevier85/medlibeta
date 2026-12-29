"""Extract exam PDFs page-by-page into Output/raw/exams/<slug>/ (cache, read-only source).

Per page writes p<NNN>.txt with one text line per row, annotated:
  [ANS]  line sits on a green highlight (answer-key files mark the correct option this way)
  [NOTE] blue text (answer-key annotations)
and p<NNN>.png when the page has images or its text layer is garbled (font-encoding issue),
so it can be read visually / OCR'd instead.

Usage:
  python Output/tools/extract_exam.py            # all files
  python Output/tools/extract_exam.py --only 52  # files whose slug contains "52"
"""
import argparse, json, os, re, sys
import fitz

sys.stdout.reconfigure(encoding="utf-8")
ROOT = "ข้อสอบ"
OUT = "Output/raw/exams"


def slug_for(path):
    name = os.path.basename(path)
    kind = os.path.basename(os.path.dirname(path))  # MCQ / KF / OSPE
    m = re.search(r"Med PSU (\d+)(?:\s*(?:&|-)\s*(\d+))?", name, re.I)
    cohort = m.group(1) + ("-" + m.group(2) if m.group(2) else "")
    role = "A" if name.startswith("เฉลย") else "Q"
    extra = ""
    if "โดย" in name:
        extra = "_by" + (re.findall(r"Med PSU (\d+)", name.split("โดย", 1)[1]) or ["x"])[0]
        if "ภูมิ" in name:
            extra = "_phum"
    v = re.search(r"\]\((\d)\)", name)
    if v:
        extra += "_v" + v.group(1)
    return f"{kind}_{cohort}_{role}{extra}"


MARKS = []  # extra answer-mark colours (rgb 0..1) set with --mark, e.g. pink circles in END 52


def is_green(c):
    if not c or len(c) < 3:
        return False
    if any(sum(abs(x - y) for x, y in zip(c, m)) < 0.25 for m in MARKS):
        return True
    return c[1] > 0.6 and c[0] < 0.6 and c[2] < 0.6


def is_blue(rgb_int):
    r, g, b = (rgb_int >> 16) & 255, (rgb_int >> 8) & 255, rgb_int & 255
    return b > 130 and r < 120 and b > g


def garbled(text):
    # Thai rendered through broken font maps shows up as Latin-Extended / symbols
    if not text.strip():
        return False
    bad = sum(1 for ch in text if 0x100 <= ord(ch) <= 0x24F or ch in "øćüĉßčđĊĀ")
    return bad / max(len(text), 1) > 0.02


def extract(path):
    slug = slug_for(path)
    od = os.path.join(OUT, slug)
    os.makedirs(od, exist_ok=True)
    doc = fitz.open(path)
    # some exports wrap each page in a Form XObject with /BBox [0 0 0 0]: MuPDF clips it all
    # (blank render, no text) while other viewers ignore it — widen in memory, source untouched
    for x in range(1, doc.xref_length()):
        try:
            if doc.xref_get_key(x, "Subtype") == ("name", "/Form") and doc.xref_get_key(x, "BBox")[1].replace(" ", "") == "[0000]":
                doc.xref_set_key(x, "BBox", "[-2000 -2000 4000 4000]")
        except Exception:
            pass
    meta ={"source": path.replace(os.sep, "/"), "slug": slug, "pages": doc.page_count, "garbled_pages": [], "image_pages": []}
    for pg in doc:
        n = pg.number + 1
        greens = []
        for dr in pg.get_drawings():
            col = dr.get("fill") if dr.get("fill") else dr.get("color")
            if is_green(col):
                r = dr["rect"]
                w = dr.get("width") or 0
                greens.append(fitz.Rect(r.x0, r.y0 - max(w / 2, 2), r.x1, r.y1 + max(w / 2, 2)))
        for a in pg.annots() or []:
            if a.type[0] == 8 and is_green(a.colors.get("stroke")):  # highlight annot
                greens.append(a.rect)
        raw = []
        for b in pg.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                txt = "".join(s["text"] for s in l["spans"]).rstrip()
                if not txt.strip():
                    continue
                blue = all(is_blue(s["color"]) for s in l["spans"] if s["text"].strip())
                raw.append([fitz.Rect(l["bbox"]), txt, blue, False])
        # each highlight marks exactly one line: the non-note line whose vertical centre is nearest
        for g in greens:
            cy = (g.y0 + g.y1) / 2
            cands = [r for r in raw if not r[2] and r[0].x1 > g.x0 and r[0].x0 < g.x1
                     and abs((r[0].y0 + r[0].y1) / 2 - cy) < 14]
            if cands:
                min(cands, key=lambda r: abs((r[0].y0 + r[0].y1) / 2 - cy))[3] = True
        lines = []
        for bb, txt, blue, ans in raw:
            tag = ("[ANS] " if ans else "") + ("[NOTE] " if blue else "")
            lines.append((round(bb.y0), round(bb.x0), tag + txt))
        lines.sort()
        text = "\n".join(t for _, _, t in lines)
        with open(os.path.join(od, f"p{n:03}.txt"), "w", encoding="utf-8") as f:
            f.write(text)
        bad = garbled(text)
        has_img = bool(pg.get_images())
        if bad:
            meta["garbled_pages"].append(n)
        if has_img:
            meta["image_pages"].append(n)
        if bad or has_img:
            pg.get_pixmap(dpi=110).save(os.path.join(od, f"p{n:03}.png"))
    with open(os.path.join(od, "_meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    return meta


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--mark", action="append", default=[], help="answer-mark colour r,g,b (0..1); repeatable")
    a = ap.parse_args()
    MARKS.extend(tuple(float(x) for x in m.split(",")) for m in a.mark)
    for dp, _, fs in os.walk(ROOT):
        for fn in sorted(fs):
            if not fn.lower().endswith(".pdf"):
                continue
            p = os.path.join(dp, fn)
            if a.only and a.only not in slug_for(p):
                continue
            m = extract(p)
            print(f"{m['slug']:28} pages={m['pages']:3} garbled={len(m['garbled_pages']):3} img={len(m['image_pages']):3}")
