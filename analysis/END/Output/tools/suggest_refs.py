"""Phase 3 helper: for each question print top candidate lecture pages (keyword overlap with page heading/keywords/summary).
Usage: suggest_refs.py SET [n_from n_to]"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
S = sys.argv[1]; a = int(sys.argv[2]) if len(sys.argv) > 2 else 0; b = int(sys.argv[3]) if len(sys.argv) > 3 else 9999
L = {l["lecture_id"]: l for l in json.load(open("data/lectures.json", encoding="utf-8"))["lectures"]}
STOP = set("the of and in to a an with on for by from is are as at or vs not no end page หน้า".split())
def toks(t): return {w for w in re.findall(r"[a-z0-9]+", t.lower()) if len(w) > 2 and w not in STOP}
d = json.load(open(f"data/exam_{S}.json", encoding="utf-8"))
for q in d["questions"]:
    if not a <= q["n"] <= b: continue
    t = q.get("tags", {}); lg = t.get("lecture_guess") or []
    ans = ""
    if q["type"] == "MCQ":
        ans = next((o["text"] for o in q["options"] if o["key"] == q.get("answer")), "")
        body = q["stem"]
    else:
        body = (q.get("case") or q.get("stem") or "") + " " + " ".join(i.get("prompt", "") + " " + " ".join(i.get("accepted", [])[:2]) for i in q["items"])
    qt = f"{t.get('topic','')} {t.get('topic','')} {body} {ans} {ans} {(q.get('key_concept') or '')[:300]}"
    Q = toks(qt)
    cands = []
    for lid in lg:
        if lid not in L: continue
        for p in L[lid].get("pages", []):
            kw = toks(" ".join(p["keywords"]) + " " + p["heading"]); sm = toks(p["summary"])
            sc = 2 * len(Q & kw) + len(Q & sm)
            if sc: cands.append((sc, lid, p["page"], p["heading"]))
    cands.sort(reverse=True)
    print(f"#{q['n']} [{','.join(lg)}] {t.get('topic','')} | ans: {ans[:60]}")
    print("   " + " ; ".join(f"{l} p{pg} {h[:38]} ({sc})" for sc, l, pg, h in cands[:4]))
