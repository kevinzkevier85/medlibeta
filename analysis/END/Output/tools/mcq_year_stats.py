"""Per-year MCQ stats vs ToS: primary lecture = tags.lecture_guess[0].
Counts quiz items + recall_topics (incomplete recalls). Writes analysis/mcq_stats.json and prints a dump."""
import json, glob, collections, sys
sys.stdout.reconfigure(encoding="utf-8")
tos = {r["lecture_id"]: r["items_planned"] for r in json.load(open("data/tos.json", encoding="utf-8"))["blueprint"] if r["type"] == "MCQ"}
order = list(tos) + ["CCX", "SDL1"]
out = {}
for f in sorted(glob.glob("data/exam_*_MCQ.json"), reverse=True):
    d = json.load(open(f, encoding="utf-8")); m = d["meta"]; y = m["year"]
    items = []
    for q in d["questions"]:
        t = q.get("tags", {}); lg = t.get("lecture_guess") or ["?"]
        items.append({"n": q["n"], "src": "quiz", "lec": lg[0], "also": lg[1:], "topic": t.get("topic", ""),
                      "disc": t.get("discipline", ""), "bloom": t.get("bloom", ""), "status": q.get("answer_status")})
    for r in m.get("recall_topics", []):
        lg = r.get("lecture_guess") or ["?"]
        items.append({"n": r["n"], "src": "recall", "lec": lg[0], "also": lg[1:], "topic": r["topic"], "disc": "", "bloom": ""})
    by = collections.Counter(i["lec"] for i in items)
    out[y] = {"n_source": m.get("n_source_items"), "n_quiz": len(d["questions"]),
              "n_recall": len(m.get("recall_topics", [])), "by_lecture": dict(by),
              "discipline": dict(collections.Counter(i["disc"] for i in items if i["disc"])),
              "bloom": dict(collections.Counter(i["bloom"] for i in items if i["src"] == "quiz")),
              "items": items}
for f in sorted(glob.glob("data/topics/*_MCQ.json"), reverse=True):
    d = json.load(open(f, encoding="utf-8")); y = d["year"]
    if y in out: continue
    items = [{"n": r[0], "src": "topic", "lec": r[2][0], "also": r[2][1:], "topic": r[1], "disc": r[3], "bloom": ""}
             for r in d["items"] if not (len(r) > 4 and str(r[4]).startswith("dup"))]
    out[y] = {"n_source": d.get("n_source_items"), "n_quiz": 0, "n_recall": len(items),
              "by_lecture": dict(collections.Counter(i["lec"] for i in items)),
              "discipline": dict(collections.Counter(i["disc"] for i in items)), "bloom": {}, "items": items}
out = {int(k): v for k, v in out.items()}
json.dump(out, open("analysis/mcq_stats.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ys = sorted(out, reverse=True)
print("lec  ToS " + " ".join(f"{y:>4}" for y in ys))
for l in order + sorted(set(k for y in ys for k in out[y]["by_lecture"]) - set(order)):
    print(f"{l:5}{tos.get(l, '-'):>3} " + " ".join(f"{out[y]['by_lecture'].get(l, 0):>4}" for y in ys))
for y in ys:
    o = out[y]; print(f"\n## {y}: source {o['n_source']} quiz {o['n_quiz']} recall {o['n_recall']}  disc {o['discipline']}  bloom {o['bloom']}")
for l in order:
    print(f"\n### {l}")
    for y in ys:
        for i in out[y]["items"]:
            if i["lec"] == l:
                print(f"  {y} #{i['n']} [{i['src'][0]}] {i['topic']}" + (f"  (+{','.join(i['also'])})" if i["also"] else ""))
