"""Print markdown tables from analysis/mcq_stats.json (per-year lecture vs ToS, heatmap)."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
S = json.load(open("analysis/mcq_stats.json", encoding="utf-8"))
T = json.load(open("data/tos.json", encoding="utf-8"))
tos = {r["lecture_id"]: (r["items_planned"], r["topic"]) for r in T["blueprint"] if r["type"] == "MCQ"}
def year(y):
    o = S[y]; known = o["n_quiz"] + o["n_recall"]
    print(f"\n### {y}: known {known} (quiz {o['n_quiz']} + recall {o['n_recall']})")
    print("| Lecture | หัวข้อ | ToS | ออกจริง | % ของข้อที่รู้ | ต่าง (จุด %) |\n|---|---|---|---|---|---|")
    for l, (k, t) in tos.items():
        c = o["by_lecture"].get(l, 0); p = 100 * c / known
        d = p - k; mark = " ⬆" if d >= 3 else (" ⬇" if d <= -3 else "")
        print(f"| {l} | {t} | {k} | {c} | {p:.0f}% | {d:+.0f}{mark} |")
    print("discipline", o["discipline"], "bloom", o["bloom"])
year(sys.argv[1]) if len(sys.argv) > 1 else None
if len(sys.argv) == 1:
    ys = sorted(S, reverse=True)
    print("| Lecture | ToS | " + " | ".join(ys) + " | รวม |\n|---|---|" + "---|" * (len(ys) + 1))
    for l, (k, t) in tos.items():
        cs = [S[y]["by_lecture"].get(l, 0) for y in ys]
        print(f"| {l} {t} | {k} | " + " | ".join(str(c) if c else "·" for c in cs) + f" | {sum(cs)} |")
