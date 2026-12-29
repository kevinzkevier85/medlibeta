"""Build clickable lecture tables of contents.

Each copy gets contents page(s) in front + a back-to-contents button on every slide;
pages inserted per file are saved in ../lecture-toc/_offsets.json (other pages add it to #page=N).

Output:
  ../lecture-toc/<same file name>.pdf  copy of each lecture with bookmarks (originals untouched)
  ../Central_Lecture.html              one page, every topic links to its PDF page + old-MCQ count

Run:   ../../../.venv/Scripts/python.exe -W ignore _build_toc.py [KEY ...]
       (no KEY = all lectures; e.g. `L6` = pilot one file)
Fix a lecture's outline: edit MANUAL / FIX in _toc_manual.py and rerun.
"""
import glob, html, json, os, re, sys
from collections import Counter
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "..", "lecture-toc")
HTML_OUT = os.path.join(HERE, "..", "Central_Lecture.html")
MAP = json.load(open(os.path.join(HERE, "..", "mcq_lecture_map.json"), encoding="utf-8"))

# key, label shown, file prefix, MCQ this year (table of spec), KF
DOCS = [
    ("L1A", "L1 Overview + ผนังหน้าท้อง", "L1A_Overview", 6, 0),
    ("L1B", "L1 อวัยวะในช่องท้อง + ผนังหลัง", "L1B_Abdominal", 6, 0),
    ("L2", "L2 Histology", "L2_", 0, 0),
    ("L3", "L3 Development", "L3_", 2, 0),
    ("L4", "L4, 5, 7, 10 Physiology (ไฟล์รวม)", "L4,5,7,10", 18, 27),
    ("L6", "L6 Pathology of foregut", "L6_", 6, 9),
    ("L8A", "L8A Hepatobiliary pathology", "L8A_", 2, 5),
    ("L8B", "L8B Pancreas pathology", "L8B_", 0, 0),
    ("L9", "L9 LFT", "L9_", 3, 5),
    ("L11", "L11 Pathology of midgut/hindgut", "L11_", 4, 9),
    ("L12", "L12 Ascites analysis", "L12_", 4, 0),
    ("L13", "L13 Antiemetic / prokinetic", "L13_", 2, 6),
    ("L14", "L14 Food toxicology", "L14_", 2, 0),
    ("L15R", "L15 Viral infection", "L15_Viral", 4, 6),
    ("L16", "L16 Bacterial infection", "L16_", 6, 0),
    ("L17", "L17 Parasite I (nematode)", "L17_", 6, 0),
    ("L18A", "L18A Trematode + cestode", "L18A_", 2, 0),
    ("L18B", "L18B Intestinal protozoa", "L18B_", 2, 0),
    ("L19", "L19 X-ray", "L19_", 4, 0),
    ("L20", "L20 Anthelmintic / antiamebic", "L20_", 4, 6),
    ("L21", "L21 Vitamins & minerals", "L21_", 2, 6),
    ("L22", "L22 Clinical nutrition", "L22_", 6, 9),
    ("L23", "L23 Antidiarrheal, antispasmodic", "L23_", 4, 9),
    ("L24A", "L24A Stool exam", "L24A_", 3, 5),
    ("L24B", "L24B Stool culture", "L24B_", 2, 4),
]

# Outline lines that are not topics
SKIP = re.compile(r"^(objectives?|outlines?|contents?|references?|q\s*&\s*a|questions?|thank|learning objectives?)\b", re.I)

# Hand-written outlines and patches live in _toc_manual.py
sys.path.insert(0, HERE)
from _sitelink import site
from _toc_manual import MANUAL, FIX
# Extra top-level parts inserted before everything else: {KEY: [(page, "title"), ...]}
PARTS = {
    "L4": [(1, "L4 หน้าที่/การควบคุม น้ำลาย กระเพาะ"), (68, "L5 ตับและน้ำดี"),
           (93, "L7 ลำไส้ + การหลั่งของตับอ่อน"), (128, "L10 ย่อยและดูดซึม")],
}


def page_titles(doc):
    out = []
    for p in doc:
        spans = [s for b in p.get_text("dict")["blocks"] for l in b.get("lines", [])
                 for s in l["spans"] if s["text"].strip()]
        if not spans:
            out.append((0, "")); continue
        top = max(s["size"] for s in spans)
        t = " ".join(s["text"].strip() for s in spans if s["size"] >= top - 1.5)
        out.append((round(top), re.sub(r"\s+", " ", t).strip()))
    return out


def norm(t):
    return re.sub(r"[^a-z0-9ก-๙]", "", t.lower())


def auto_outline(titles):
    """[(level, title, page)] - level 1 = section (font bigger than usual title), 2 = new slide title."""
    sizes = Counter(s for s, t in titles if s and len(t) > 2)
    body = sizes.most_common(1)[0][0] if sizes else 0
    out, prev = [], None
    for i, (size, t) in enumerate(titles, 1):
        if i == 1 or not t or len(t) < 3 or len(t) > 80 or SKIP.match(t) or size < body * 0.8:
            continue
        t = re.sub(r"\s*\(cont(inued|\.)?\)\s*$", "", t, flags=re.I)
        if norm(t) == prev or norm(t).isdigit():
            continue
        out.append((1 if size > body + 3 else 2, t, i))
        prev = norm(t)
    # a file with no bigger section font: everything level 1
    if not any(l == 1 for l, _, _ in out):
        out = [(1, t, p) for _, t, p in out]
    return out


def outline(key, titles):
    if key in MANUAL:
        rows = [(l, t, p) for l, p, t in MANUAL[key]]
    else:
        items = {p: (l, t) for l, t, p in auto_outline(titles)}
        items.update(FIX.get(key, {}))
        rows = [(l, t, p) for p, (l, t) in sorted(items.items()) if l]
    parts = PARTS.get(key)
    if parts:
        rows = sorted([(1, t, p) for p, t in parts] + [(l + 1, t, p) for l, t, p in rows],
                      key=lambda r: (r[2], r[0]))
    return rows


def mcq_pages(key):
    out = {}
    for qid, q in MAP["questions"].items():
        pages = {pg for r in q["refs"] if r["lecture"] == key for pg in r["pages"]}
        if pages:
            out[qid] = pages
    return out  # question id -> pages of this lecture it uses


FONTS = pymupdf.Archive("C:/Windows/Fonts")
PDF_CSS = ("@font-face{font-family:th;src:url(tahoma.ttf);}"
           "@font-face{font-family:th;src:url(tahomabd.ttf);font-weight:bold;}"
           "*{font-family:th;margin:0;padding:0;line-height:1.15}"
           ".h{font-weight:bold;color:#111}.s{color:#555}.l1{font-weight:bold;color:#0b3d91}.l2{color:#1f2937}.l3{color:#4b5563}"
           ".r{text-align:right;color:#6b7280}.star{color:#b45309;font-weight:bold}")
OFFSETS_FILE = os.path.join(OUT_DIR, "_offsets.json")


def add_contents(doc, label, rows, used):
    """Insert clickable contents page(s) at the front. Returns how many pages were inserted."""
    W, H = doc[0].rect.width, doc[0].rect.height
    m = min(W, H) * 0.06
    fs = max(8.0, min(W, H) / 38)
    lh = fs * 1.5
    head = fs * 3.6
    cols = 2 if W > H * 1.1 else 1
    gap = fs * 2
    colw = (W - 2 * m - gap * (cols - 1)) / cols
    per_col = max(1, int((H - m - head - m) // lh))
    per_page = per_col * cols
    ranges = topic_ranges(rows, len(doc))
    k = max(1, -(-len(ranges) // per_page))
    for i in range(k):
        doc.new_page(pno=i, width=W, height=H)
    for i in range(k):
        pg = doc[i]
        title = f"สารบัญ · {label}" + (f" ({i + 1}/{k})" if k > 1 else "")
        pg.insert_htmlbox(pymupdf.Rect(m, m * 0.7, W - m, m * 0.7 + fs * 1.8),
                          f"<div class='h' style='font-size:{fs * 1.35:.1f}px'>{html.escape(title)}</div>", css=PDF_CSS, archive=FONTS, scale_low=0.4)
        pg.insert_htmlbox(pymupdf.Rect(m, m * 0.7 + fs * 1.9, W - m, m + head),
                          f"<div class='s' style='font-size:{fs * 0.8:.1f}px'>กดหัวข้อเพื่อไปหน้านั้น · ★ = ข้อสอบ MCQ เก่า (รุ่น 47–52) ที่ใช้หัวข้อนี้ · น. = เลขหน้าสไลด์เดิม · "
                          "มุมล่างขวาของทุกหน้ามีปุ่มกลับมาสารบัญ</div>", css=PDF_CSS, archive=FONTS, scale_low=0.4)
    for j, (l, t, p, e) in enumerate(ranges):
        pi, slot = divmod(j, per_page)
        c, r = divmod(slot, per_col)
        x0 = m + c * (colw + gap); y0 = m + head + r * lh
        ind = (l - 1) * fs * 1.4
        hits = sum(1 for pages in used.values() if any(p <= q <= e for q in pages))
        right = (f"<span class='star'>★{hits}</span> " if hits else "") + f"น.{p}"
        rw = fs * 5.2
        pg = doc[pi]
        pg.insert_htmlbox(pymupdf.Rect(x0 + ind, y0, x0 + colw - rw, y0 + lh),
                          f"<div class='l{min(l, 3)}' style='font-size:{fs * (1.0 if l == 1 else 0.92):.1f}px'>{html.escape(t)}</div>",
                          css=PDF_CSS, archive=FONTS, scale_low=0.45)
        pg.insert_htmlbox(pymupdf.Rect(x0 + colw - rw, y0, x0 + colw, y0 + lh),
                          f"<div class='r' style='font-size:{fs * 0.85:.1f}px'>{right}</div>", css=PDF_CSS, archive=FONTS, scale_low=0.5)
        pg.insert_link({"kind": pymupdf.LINK_GOTO, "page": p - 1 + k, "from": pymupdf.Rect(x0 + ind, y0, x0 + colw, y0 + lh),
                        "to": pymupdf.Point(0, 0)})
    # small "back to contents" button, bottom-right of every slide: drawn once, stamped as one shared XObject
    bw, bh = fs * 4.6, fs * 1.35
    btn = pymupdf.open(); bp = btn.new_page(width=bw, height=bh)
    bp.draw_rect(bp.rect, color=(0.04, 0.34, 0.82), fill=(1, 1, 1), width=0.6, fill_opacity=0.85, radius=0.25)
    bp.insert_htmlbox(bp.rect + (0, fs * 0.15, 0, 0), f"<div style='text-align:center;color:#0b57d0;font-size:{fs * 0.75:.1f}px'>↩ สารบัญ</div>",
                      css=PDF_CSS, archive=FONTS, scale_low=0.4)
    btn.subset_fonts()
    for i in range(k, len(doc)):
        pg = doc[i]
        R = pg.rect
        r = pymupdf.Rect(R.x1 - bw - fs * 0.4, R.y1 - bh - fs * 0.4, R.x1 - fs * 0.4, R.y1 - fs * 0.4)
        pg.show_pdf_page(r, btn, 0)
        pg.insert_link({"kind": pymupdf.LINK_GOTO, "page": 0, "from": r, "to": pymupdf.Point(0, 0)})
    doc.set_page_labels([{"startpage": 0, "prefix": "สารบัญ-", "style": "D", "firstpagenum": 1},
                         {"startpage": k, "prefix": "", "style": "D", "firstpagenum": 1}])
    return k


def build(key, label, path):
    doc = pymupdf.open(path)
    rows = outline(key, page_titles(doc))
    # level must not jump by more than 1 (PDF outline rule)
    fixed, last = [], 0
    for l, t, p in rows:
        l = min(l, last + 1); fixed.append((l, t, p)); last = l
    n = len(doc)
    k = add_contents(doc, label, fixed, mcq_pages(key))
    doc.set_toc([[1, "สารบัญ", 1]] + [[l, t, p + k] for l, t, p in fixed])
    os.makedirs(OUT_DIR, exist_ok=True)
    doc.subset_fonts()
    doc.save(os.path.join(OUT_DIR, os.path.basename(path)), garbage=4, deflate=True)
    doc.close()
    return fixed, n, k


def load_offsets():
    return json.load(open(OFFSETS_FILE, encoding="utf-8")) if os.path.exists(OFFSETS_FILE) else {}


def topic_ranges(rows, n):
    """Each row covers pages from its page to the page before the next row of the same or higher level."""
    out = []
    for i, (l, t, p) in enumerate(rows):
        end = n
        for l2, _, p2 in rows[i + 1:]:
            if l2 <= l:
                end = p2 - 1; break
        out.append((l, t, p, max(p, end)))
    return out


def write_html(done):
    css = """body{font:15px/1.5 system-ui,'Sarabun',sans-serif;max-width:900px;margin:24px auto;padding:0 16px;color:#222}
h1{font-size:22px}h2{font-size:17px;margin:28px 0 4px;border-bottom:2px solid #ddd}
.meta{color:#666;font-size:13px;font-weight:normal}a{color:#0b57d0;text-decoration:none}a:hover{text-decoration:underline}
ul{margin:4px 0;padding-left:20px}li{margin:1px 0}.l1>a{font-weight:600}.pg{color:#888;font-size:12px}
.hot{background:#fde68a;border-radius:4px;padding:0 5px;font-size:12px;margin-left:4px}
nav a{display:inline-block;margin:2px 8px 2px 0;font-size:13px}
.dl{font-size:12px;font-weight:normal;border:1px solid #0b57d0;border-radius:5px;padding:1px 7px;margin-left:6px;white-space:nowrap}.dl:hover{background:#eef3fd;text-decoration:none}.note{color:#555;font-size:13px}"""
    h = [f"<!DOCTYPE html><html lang='th'><head><meta charset='utf-8'><title>GI lecture · สารบัญหัวข้อ</title><style>{css}</style></head><body>",
         "<h1>GI lecture · สารบัญหัวข้อ (กดแล้วเปิด PDF ตรงหน้า)</h1>",
         "<p class='note'>ป้ายเหลือง <span class='hot'>★ n</span> = ข้อสอบ MCQ รุ่น 47–52 ที่ใช้หน้าในหัวข้อนั้น n ข้อ · "
         "ลิงก์เปิดหน้า lecture บนเว็บ medlibeta (ต้องต่อเน็ต)</p><nav>"]
    h += [f"<a href='#{k}'>{html.escape(lab.split(' ')[0])}</a>" for k, lab, *_ in done]
    h.append("</nav>")
    for key, label, fname, rows, n, mcq, kf, k in done:
        used = mcq_pages(key)
        href = "lecture-toc/" + fname.replace("%", "%25").replace("#", "%23")
        spec = f"MCQ {mcq} · KF {kf}" if mcq or kf else "ไม่มีใน MCQ/KF (low-stake / OSPE)"
        h.append(f"<h2 id='{key}'><a href='{html.escape(href)}#page=1'>{html.escape(label)}</a> <span class='meta'>{n} หน้า · ปีนี้ {spec}</span></h2>")
        depth = 0
        for l, t, p, e in topic_ranges(rows, n):
            while depth < l: h.append("<ul>"); depth += 1
            while depth > l: h.append("</ul>"); depth -= 1
            hits = sum(1 for pages in used.values() if any(p <= pg <= e for pg in pages))
            badge = f"<span class='hot'>★ {hits}</span>" if hits else ""
            rng = f"น.{p}" if e == p else f"น.{p}–{e}"
            h.append(f"<li class='l{l}'><a href='{html.escape(href)}#page={p + k}'>{html.escape(t)}</a> <span class='pg'>{rng}</span>{badge}</li>")
        h.append("</ul>" * depth)
    h.append("</body></html>")
    open(HTML_OUT, "w", encoding="utf-8").write(site("\n".join(h)))


def main():
    want = set(sys.argv[1:])
    done, offsets = [], load_offsets()
    for key, label, prefix, mcq, kf in DOCS:
        if want and key not in want:
            continue
        path = glob.glob(os.path.join(HERE, prefix + "*.pdf"))[0]
        rows, n, k = build(key, label, path)
        offsets[os.path.basename(path)] = k
        done.append((key, label, os.path.basename(path), rows, n, mcq, kf, k))
        print(f"\n== {key} {os.path.basename(path)} ({n} pages, {len(rows)} entries)")
        for l, t, p in rows:
            print(f"{'  ' * (l - 1)}{p:>3} {t}")
    json.dump(offsets, open(OFFSETS_FILE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if not want:
        write_html(done)  # the HTML lists every lecture, so only rewrite it on a full run
    print("\nwrote", HTML_OUT)


if __name__ == "__main__":
    main()
