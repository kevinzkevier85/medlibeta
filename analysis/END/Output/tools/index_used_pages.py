"""END Phase 1 (lean): index only lecture pages that exam refs point to (± --pad), instead of every page.

For each such page writes into data/lectures.json:
  heading  = slide title candidate from raw/lectures/<ID>/_index.json (carried forward when empty)
  summary  = first meaningful text lines of the page (auto; image pages say so)
  keywords = []  (refs carry the exam-specific 'focus')
  auto     = true   -> hand-written summaries (auto=false) are never overwritten
Usage: python Output/tools/index_used_pages.py [--pad 0]
"""
import argparse, glob, json, os, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser(); ap.add_argument("--pad", type=int, default=0); a = ap.parse_args()
LP = "Output/data/lectures.json"
D = json.load(open(LP, encoding="utf-8"))
want = {}
for f in glob.glob("Output/data/exam_*.json"):
    for q in json.load(open(f, encoding="utf-8"))["questions"]:
        for r in q.get("refs", []):
            s, e = r["pages"]
            for p in range(s - a.pad, e + a.pad + 1):
                want.setdefault(r["lecture"], set()).add(p)

JUNK = re.compile(r"^\s*(\d+|[•➢❑\-–]|.*@.*|.*psu\.ac\.th.*)\s*$", re.I)


def summary(txt):
    lines = [l.strip(" •➢❑\t") for l in txt.splitlines() if l.strip() and not JUNK.match(l)]
    out = ""
    for l in lines:
        if len(out) + len(l) > 220:
            break
        out += (" · " if out else "") + l
    return out


added = 0
for L in D["lectures"]:
    lid = L["lecture_id"]
    if lid not in want:
        continue
    idx = json.load(open(f"Output/raw/lectures/{lid}/_index.json", encoding="utf-8"))
    heads = {p["page"]: (p["head"], p["image"]) for p in idx["pages"]}
    have = {p["page"]: p for p in L.get("pages", [])}
    for n in sorted(want[lid]):
        if n < 1 or n > L["page_count"] or (n in have and not have[n].get("auto", True)):
            continue
        h, img = heads.get(n, ("", False))
        k = n
        while not h and k > 1:  # carry heading forward from the previous titled slide
            k -= 1; h = heads.get(k, ("", False))[0]
        txt = open(f"Output/raw/lectures/{lid}/p{n:03d}.txt", encoding="utf-8").read()
        have[n] = {"page": n, "heading": h or L["title"], "summary": "(หน้าภาพ — เปิด PDF)" if img else summary(txt),
                   "keywords": [], "auto": True}
        added += 1
    L["pages"] = [have[k] for k in sorted(have)]
json.dump(D, open(LP, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
tot = sum(L["page_count"] for L in D["lectures"])
print(f"indexed {sum(len(L.get('pages', [])) for L in D['lectures'])} / {tot} pages ({added} written this run)")
