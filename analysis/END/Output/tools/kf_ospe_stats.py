"""KF/OSPE per-year case/station lists (exam_*.json for 50–52, data/topics for older). Writes analysis/<TYPE>_stats.json."""
import json, glob, collections, sys
sys.stdout.reconfigure(encoding="utf-8")
CAT = {"L01": "Gross", "LAB1": "Gross", "L06": "Histology", "L03": "ECG", "LAB3M": "ECG", "CC2": "ECG",
       "L14": "Pathology", "CC5": "Pathology", "L12": "CXR", "L05": "Gross"}
for T in ("KF", "OSPE"):
    out = {}
    for f in glob.glob(f"data/exam_*_{T}.json"):
        d = json.load(open(f, encoding="utf-8")); y = d["meta"]["year"]
        out[y] = [{"n": q["n"], "topic": q.get("tags", {}).get("topic", ""), "lec": (q.get("tags", {}).get("lecture_guess") or ["?"]),
                   "disc": q.get("tags", {}).get("discipline", ""), "src": "quiz"} for q in d["questions"]]
    for f in glob.glob(f"data/topics/*_{T}.json"):
        d = json.load(open(f, encoding="utf-8")); y = d["year"]
        if y in out: continue
        out[y] = [{"n": r[0], "topic": r[1], "lec": r[2], "disc": r[3], "src": "topic"} for r in d["items"]]
    for y in out:
        for i in out[y]:
            i["cat"] = CAT.get(i["lec"][0], i["lec"][0]) if T == "OSPE" else i["lec"][0]
    json.dump({str(k): v for k, v in sorted(out.items(), reverse=True)}, open(f"analysis/{T}_stats.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"\n######## {T}")
    for y in sorted(out, reverse=True):
        c = collections.Counter(i["cat"] for i in out[y])
        print(f"\n== {y} ({len(out[y])}) {dict(c)}")
        for i in out[y]:
            print(f"  {i['n']}: [{','.join(i['lec'])}] {i['topic']}")
