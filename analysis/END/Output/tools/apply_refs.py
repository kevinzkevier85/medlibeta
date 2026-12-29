"""Inject data/work/<set>.refs.json into data/exam_<set>.json (no full rebuild needed). Usage: apply_refs.py SET [SET ...]"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
for s in sys.argv[1:]:
    refs = json.load(open(f"data/work/{s}.refs.json", encoding="utf-8"))
    p = f"data/exam_{s}.json"; d = json.load(open(p, encoding="utf-8"))
    hit = 0
    for q in d["questions"]:
        r = refs.get(str(q["n"]))
        if r:
            q["refs"] = r; hit += 1
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    miss = [q["n"] for q in d["questions"] if not q.get("refs")]
    print(f"{s}: refs on {hit}/{len(d['questions'])}" + (f"  missing {miss}" if miss else ""))
