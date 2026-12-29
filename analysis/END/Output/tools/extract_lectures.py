"""Phase 1 step 1: extract lecture text page-by-page (cache) + heading candidate.

Writes Output/raw/lectures/<ID>/p<NNN>.txt (PDF viewer page numbering, from 1),
p<NNN>.png for pages with almost no text (image slides), and _index.json:
  {"id", "file", "pages": [{"page", "chars", "head", "image"}]}
head = the largest-font line on the page (slide title candidate); "" if none.

Usage: python Output/tools/extract_lectures.py [ID ...]   (default: all non-LAB lectures)
"""
import json, os, sys
import fitz

sys.stdout.reconfigure(encoding="utf-8")
LEC = json.load(open("Output/data/lectures.json", encoding="utf-8"))["lectures"]
OUT = "Output/raw/lectures"


def head_of(page):
    best, size = "", 0
    for b in page.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            txt = " ".join(s["text"] for s in ln["spans"]).strip()
            if len(txt) < 3 or txt.isdigit():
                continue
            sz = max(s["size"] for s in ln["spans"])
            if sz > size + 0.5:
                best, size = txt, sz
            elif abs(sz - size) <= 0.5 and len(best) < 60:
                best = (best + " " + txt).strip()
    return best[:120]


def run(lec):
    od = os.path.join(OUT, lec["lecture_id"]); os.makedirs(od, exist_ok=True)
    doc = fitz.open(os.path.join("../../data/blocks/END/pdf", lec["file"]))
    idx = {"id": lec["lecture_id"], "file": lec["file"], "pages": []}
    for p in doc:
        n = p.number + 1
        txt = p.get_text()
        open(os.path.join(od, f"p{n:03d}.txt"), "w", encoding="utf-8").write(txt)
        img = len(txt.strip()) < 40
        if img:
            p.get_pixmap(dpi=60).save(os.path.join(od, f"p{n:03d}.png"))
        idx["pages"].append({"page": n, "chars": len(txt), "head": head_of(p), "image": img})
    json.dump(idx, open(os.path.join(od, "_index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"{lec['lecture_id']:5} {doc.page_count:4} pages  image={sum(x['image'] for x in idx['pages'])}")


ids = sys.argv[1:]
for lec in LEC:
    if lec["lecture_id"].startswith("LAB"):
        continue
    if ids and lec["lecture_id"] not in ids:
        continue
    run(lec)
