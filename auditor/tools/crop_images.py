"""Phase 1 — crop each question's picture / lab table from the exam PDF.

Usage:  python3 auditor/tools/crop_images.py [--block end] [--set end_52_KF] [--dpi 150] [--check]

Reads auditor/data/images.json (question id → page + rectangle, every pairing checked by eye) and the cached
PDF in auditor/source/. Writes data/blocks/<BLOCK>/img/<MedLib question id>.jpg (≤ 1200 px wide, JPEG).
  "role": "key"   → crop from the answer-key PDF; file name gets "-key" (picture shown with the answer)
  "file": "img/…jpg" → output name (relative to the block folder) when one question needs more than one picture;
                    the images.json key is then any unique id that starts with the question id, e.g. end_50_KF_009_b
  "native": true  → take the embedded picture that sits in rect at its own full resolution, whole —
                    no hand-drawn box, so no edge of the picture can be cut off (use whenever the
                    picture is a single embedded image; check the page by eye that nothing sits outside it)
After cropping it warns (⚠) about pictures that may have lost a label: a box, arrow, short text (A, II, 10.1, ก่อนหยด) or
part of the embedded picture sits on or just outside the rectangle. A warning is only a hint: open the page and look.
Labels that are part of a scanned page cannot be detected.  --check = only warn, write no picture.
build_work.py puts the path into the work file; build_outputs.py embeds it as a data URI in the quiz JSON.
"""
import argparse, io, json, re, sys
from pathlib import Path
import pymupdf
from PIL import Image
from extract import fix_zero_bbox

AUD = Path(__file__).resolve().parents[1]
ROOT = AUD.parent
MAX_W = 1200


def medlib_id(qid, inv):
    """end_51_MCQ_001 → END-51-MCQ-001 (combined archives use their medlib_cohort)."""
    sid, n = qid.rsplit("_", 1)
    meta = inv[sid]
    c = meta.get("medlib_cohort") or meta["cohort"]
    m = re.fullmatch(r"(\d+)([a-z]*)", n)  # KF/OSPE: a letter suffix (010b) = a 2nd picture of the same question
    return f"{meta['block'].upper()}-{c}-{meta['type']}-{int(m.group(1)):03d}{m.group(2)}"


def native_image(doc, page, rect, qid):
    """The embedded image whose placement on the page overlaps rect most, decoded whole at its own resolution.
    Stops if the picture is clipped on the page (then the visible part differs from the file, crop by rect instead)."""
    best, area = None, 0
    for x in page.get_images(full=True):
        for r in page.get_image_rects(x[0]):
            ov = (r & rect).get_area() if r.intersects(rect) else 0
            if ov > area:
                best, area, placed = x[0], ov, r
    if not best:
        sys.exit(f"ERROR: {qid}: ไม่มีรูปฝังในกรอบ {list(rect)}")
    vis = placed & page.rect
    if abs(vis.get_area() - placed.get_area()) > 1:
        sys.exit(f"ERROR: {qid}: รูปล้นขอบหน้า ใช้ native ไม่ได้ ให้ตีกรอบ rect แทน")
    return Image.open(io.BytesIO(doc.extract_image(best)["image"])).convert("RGB")


LABEL = re.compile(r"[(“\"]?(?:[A-Z]|[IVX]{1,4}|\d{1,2}(?:\.\d)?|[ก-๙]{2,8})[)”\"]?")
NEAR = 40  # pt: labels usually sit this close to their picture


def cut_labels(page, rect):
    """What the rectangle may cut off or miss: list of short descriptions, empty = nothing suspicious."""
    near, out = rect + (-NEAR, -NEAR, NEAR, NEAR), []
    inside = rect + (-2, -2, 2, 2)
    lines = {}
    for w in page.get_text("words"):
        lines.setdefault(w[5:7], []).append(w)
    for ws in lines.values():  # a label stands alone on its line; "7.1 Identify…" is question text
        box = pymupdf.Rect(ws[0][:4])
        if ws[0][4].isdigit() and not 0.1 < box.y0 / page.rect.height < 0.9:
            continue  # page number
        if len(ws) == 1 and LABEL.fullmatch(ws[0][4]) and box.intersects(near) and not inside.contains(box):
            out.append(f"ป้าย {ws[0][4]}")
    for g in page.get_drawings():
        b = g["rect"]
        if inside.contains(b) or (b.width < 3 and b.height < 3) or b.width > 0.6 * page.rect.width:
            continue  # inside · dot · table, underline or page frame
        box = pymupdf.Rect(b.x0, b.y0, max(b.x1, b.x0 + 0.1), max(b.y1, b.y0 + 0.1))  # a straight line has no area
        if box.intersects(rect):
            out.append("ลูกศร/กล่องคร่อมขอบ")
        elif 12 <= b.width <= 60 and 12 <= b.height <= 40 and box.intersects(near):
            out.append("กล่องนอกกรอบ")
    for x in page.get_images(full=True):
        for b in page.get_image_rects(x[0]):
            b &= page.rect
            if b.intersects(rect) and b.width < 0.9 * page.rect.width and not (rect + (-2, -2, 2, 2)).contains(b):
                out.append("รูปต้นฉบับเลยขอบ")
    return list(dict.fromkeys(out))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--block", default="end")
    ap.add_argument("--set", help="only this set (others need their source PDFs cached)")
    ap.add_argument("--images", help="read picture list from this file instead of data/images.json (per-set draft)")
    ap.add_argument("--dpi", type=int, default=150)
    ap.add_argument("--check", action="store_true", help="only warn about labels outside the rectangles, write nothing")
    a = ap.parse_args()
    cfg = json.loads(Path(a.images or AUD / "data" / "images.json").read_text(encoding="utf-8"))
    inv = {s["set_id"]: s for s in json.loads((AUD / "data" / "inventory.json").read_text(encoding="utf-8"))["sets"]}
    docs, n, warn = {}, 0, []
    for qid, im in cfg["images"].items():
        sid = next(s for s in inv if qid.startswith(s + "_"))
        if inv[sid]["block"] != a.block or (a.set and sid != a.set):
            continue
        role = im.get("role", "exam")
        pdf = AUD / "source" / f"{sid}__{role}.pdf"
        if not pdf.exists():
            sys.exit(f"ERROR: ไม่มี {pdf.name} — รัน extract.py --set {sid} ก่อน")
        if pdf not in docs:
            docs[pdf] = pymupdf.open(pdf)
            fix_zero_bbox(docs[pdf])
        doc = docs[pdf]
        page = doc[im["page"] - 1]
        cut = cut_labels(page, pymupdf.Rect(*im["rect"]))
        if cut:
            warn.append(f"⚠ {qid} ({role} หน้า {im['page']}): {', '.join(cut)}")
        if a.check:
            n += 1
            continue
        if im.get("native"):
            img = native_image(doc, page, pymupdf.Rect(*im["rect"]), qid)
        else:
            pix = page.get_pixmap(dpi=a.dpi, clip=pymupdf.Rect(*im["rect"]))
            img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        if img.width > MAX_W:
            img = img.resize((MAX_W, round(img.height * MAX_W / img.width)), Image.LANCZOS)
        bdir = ROOT / "data" / "blocks" / a.block.upper()
        out = bdir / im["file"] if im.get("file") else bdir / "img" / f"{medlib_id(qid, inv)}{'-key' if role == 'key' else ''}.jpg"
        out.parent.mkdir(parents=True, exist_ok=True)
        img.save(out, "JPEG", quality=82, optimize=True)
        n += 1
        print(f"{qid} → {out.relative_to(ROOT)} ({img.width}×{img.height})")
    print(f"{'ตรวจ' if a.check else 'ตัด'}รูป {n} รูป")
    if warn:
        print("\n".join(warn))
        print(f"⚠ {len(warn)} รูปอาจมีป้ายหรือลูกศรหลุดกรอบ เปิดดูหน้า PDF เทียบก่อนใช้")


if __name__ == "__main__":
    main()
