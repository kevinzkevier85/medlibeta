"""Crop the pictures that belong to each question out of an exam PDF.

  python Output/tools/crop_images.py MCQ_52_Q
  -> Output/raw/exams/MCQ_52_Q/img_q<N>[_k].jpg   (<=1200 px wide, JPEG q80)

A picture belongs to the nearest question-number line ("N." at the left) above it on the same page,
or to the last question of the previous page if no number appears above it.
Images smaller than 60x40 pt (logos, bullets) are ignored.
"""
import json, os, re, sys
import fitz
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
Q_RE = re.compile(r"^(\d{1,3})\s*[\.\)](?!\d)")  # no leading tab/space (answer bullets), not "1.1"


def run(slug):
    d = os.path.join("Output/raw/exams", slug)
    src = json.load(open(os.path.join(d, "_meta.json"), encoding="utf-8"))["source"]
    doc = fitz.open(src)
    last_q, expect, saved = None, 1, []
    for pg in doc:
        starts = []
        for b in pg.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                t = "".join(s["text"] for s in l["spans"])
                m = Q_RE.match(t)
                if m and l["bbox"][0] < 120 and int(m.group(1)) == 1 and expect > 1 and not saved:
                    expect, starts = 1, []  # numbered exam instructions came first; restart at the real Q1
                if m and l["bbox"][0] < 120 and int(m.group(1)) in (expect, expect + 1):
                    expect = int(m.group(1)) + 1
                    starts.append((l["bbox"][1], int(m.group(1))))
        boxes = []
        for info in pg.get_image_info():
            r = fitz.Rect(info["bbox"]) & pg.rect
            if r.width >= 60 and r.height >= 40:
                boxes.append(r)
        # merge overlapping/adjacent boxes (ECG strips are often split into tiles)
        merged = []
        for r in sorted(boxes, key=lambda r: (r.y0, r.x0)):
            for m in merged:
                if (m + (-6, -6, 6, 6)).intersects(r):
                    m |= r
                    break
            else:
                merged.append(fitz.Rect(r))
        for r in merged:
            above = [n for y, n in starts if y <= r.y0 + 5]
            q = above[-1] if above else last_q
            if q is None:
                continue
            k = sum(1 for s in saved if s[0] == q)
            name = f"img_q{q}" + (f"_{k}" if k else "") + ".jpg"
            pix = pg.get_pixmap(clip=r, dpi=150)
            im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            if im.width > 1200:
                im = im.resize((1200, int(im.height * 1200 / im.width)))
            im.save(os.path.join(d, name), "JPEG", quality=80)
            saved.append((q, name, pg.number + 1))
        if starts:
            last_q = starts[-1][1]
    for q, name, p in saved:
        print(f"q{q:<4} p{p:<3} {name}")
    return saved


if __name__ == "__main__":
    for s in sys.argv[1:]:
        run(s)
