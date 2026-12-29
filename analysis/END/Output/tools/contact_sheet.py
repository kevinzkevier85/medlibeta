"""Tile every img_q*.jpg of a raw exam folder into one labelled sheet for quick visual review.
  python Output/tools/contact_sheet.py KF_52_A [cols] -> Output/raw/_peek/<slug>_sheet.jpg"""
import glob, os, sys
from PIL import Image, ImageDraw
slug = sys.argv[1]; cols = int(sys.argv[2]) if len(sys.argv) > 2 else 3
fs = sorted(glob.glob(f"Output/raw/exams/{slug}/img_q*.jpg"), key=lambda p: [int(x) if x.isdigit() else x for x in os.path.basename(p)[5:-4].replace("_", " ").split()])
W = 520; tiles = []
for f in fs:
    im = Image.open(f).convert("RGB"); im = im.resize((W, max(1, int(im.height * W / im.width))))
    t = Image.new("RGB", (W, im.height + 22), "white"); t.paste(im, (0, 22))
    ImageDraw.Draw(t).text((4, 4), os.path.basename(f), fill="red"); tiles.append(t)
rows = [tiles[i:i + cols] for i in range(0, len(tiles), cols)]
H = sum(max(t.height for t in r) for r in rows)
sheet = Image.new("RGB", (W * cols, H), "white"); y = 0
for r in rows:
    for i, t in enumerate(r): sheet.paste(t, (i * W, y))
    y += max(t.height for t in r)
os.makedirs("Output/raw/_peek", exist_ok=True)
out = f"Output/raw/_peek/{slug}_sheet.jpg"; sheet.save(out, quality=80); print(out, sheet.size, len(tiles))
