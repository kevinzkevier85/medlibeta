"""Render selected lecture pages into one contact sheet. Usage: page_sheet.py ID p1,p2,... [cols] [dpi]"""
import json, sys, fitz
from PIL import Image
lid, pages = sys.argv[1], [int(x) for x in sys.argv[2].split(",")]
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 2; dpi = int(sys.argv[4]) if len(sys.argv) > 4 else 60
f = next(l["file"] for l in json.load(open("Output/data/lectures.json", encoding="utf-8"))["lectures"] if l["lecture_id"] == lid)
d = fitz.open("../../data/blocks/END/pdf/" + f); ims = []
for n in pages:
    pm = d[n - 1].get_pixmap(dpi=dpi); ims.append(Image.frombytes("RGB", (pm.width, pm.height), pm.samples))
w = max(i.width for i in ims); h = max(i.height for i in ims); rows = -(-len(ims) // cols)
S = Image.new("RGB", (w * cols, h * rows), "white")
for k, i in enumerate(ims): S.paste(i, ((k % cols) * w, (k // cols) * h))
S.save(f"Output/raw/_peek/{lid}_sheet.jpg", quality=75); print(S.size)
