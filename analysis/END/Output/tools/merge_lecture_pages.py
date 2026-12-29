"""Merge data/work/lec_<ID>.json page entries into data/lectures.json (heading carried forward when empty)."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
P = "data/lectures.json"
D = json.load(open(P, encoding="utf-8"))
for lid in sys.argv[1:]:
    w = json.load(open(f"data/work/lec_{lid}.json", encoding="utf-8"))
    lec = next(l for l in D["lectures"] if l["lecture_id"] == lid)
    pages, last = [], ""
    for page, heading, summary, kw in w["pages"]:
        heading = heading or last; last = heading
        pages.append({"page": page, "heading": heading, "summary": summary, "keywords": kw})
    missing = sorted(set(range(1, lec["page_count"] + 1)) - {p["page"] for p in pages})
    lec["pages"] = pages
    print(f"{lid}: {len(pages)}/{lec['page_count']} pages" + (f"  MISSING {missing}" if missing else ""))
json.dump(D, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
