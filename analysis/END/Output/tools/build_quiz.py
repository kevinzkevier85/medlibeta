#!/usr/bin/env python3
"""
build_quiz.py — render one self-contained HTML quiz per exam JSON, with a guidereader page.

Usage (run from the CVS folder):
    python Output/tools/build_quiz.py --all
    python Output/tools/build_quiz.py --exam Output/data/exam_2024_MCQ.json

Defaults assume:
    Output/tools/quiz_template.html
    Output/data/lectures.json, Output/data/exam_*.json
    Output/analysis/END_analysis.json   (optional; without it the guidereader tab shows an empty state)
    Output/quiz/                         (output)
    lecture_base "../../Lectures_CVS/"   (relative link from Output/quiz/ to the lecture files)
"""
import argparse, glob, json, os

def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def overlap(a, b):
    return not (a[1] < b[0] or b[1] < a[0])

def build_guide(exam, analysis):
    """Guide for one exam set, grouped by Lecture -> topics (heading + page range + focus points)."""
    if not analysis:
        return None
    qs = exam["questions"]
    set_ids = {q["id"] for q in qs}
    windows = analysis.get("reading_list", [])
    used = {}      # rank -> window
    adhoc = {}     # (lecture, start) -> topic for refs not covered by analysis
    counts = {}
    for q in qs:
        seen = set()
        for r in q.get("refs", []):
            if r["lecture"] not in seen:
                counts[r["lecture"]] = counts.get(r["lecture"], 0) + 1
                seen.add(r["lecture"])
            pg = r.get("pages") or []
            if not pg:
                continue
            span = [int(pg[0]), int(pg[-1])]
            best = None
            for w in windows:
                if w["lecture"] == r["lecture"] and overlap(span, w["pages"]):
                    if best is None or (w["tier"], -w["weighted_score"]) < (best["tier"], -best["weighted_score"]):
                        best = w
            if best:
                r["hotspot"] = {"tier": best["tier"], "years": best["years"], "rank": best["rank"]}
                used[best["rank"]] = best
            else:
                t = adhoc.setdefault((r["lecture"], span[0]), {"heading": "หน้า %d–%d" % tuple(span), "pages": span, "tier": 3, "years": [],
                                                              "summary": "", "focus": [], "question_ids": [], "in_set": True, "role": "core"})
                if q["id"] not in t["question_ids"]:
                    t["question_ids"].append(q["id"])
                if r.get("focus") and r["focus"] not in [f["text"] for f in t["focus"]]:
                    t["focus"].append({"text": r["focus"], "years": [exam.get("meta", {}).get("year")]})

    lecs = {}
    def add_topics(w, in_set):
        L = lecs.setdefault(w["lecture"], {"lecture": w["lecture"], "topics": []})
        for sb in w.get("subtopics", []) or [{"heading": w.get("topic") or "หน้า %d–%d" % tuple(w["pages"]), "pages": w["pages"],
                                               "summary": "", "focus": [], "item_ids": w["item_ids"], "years": w["years"], "role": "core"}]:
            L["topics"].append({"heading": sb["heading"], "pages": sb["pages"], "tier": w["tier"], "years": sb["years"] or w["years"],
                                "summary": sb.get("summary", ""), "focus": sb.get("focus", []), "role": sb.get("role", "core"),
                                "question_ids": [i for i in sb["item_ids"] if i in set_ids], "in_set": in_set,
                                "n_all_years": len(sb["item_ids"])})
    for w in used.values():
        add_topics(w, True)
    # other high-yield topics in the same lectures that this set did not test
    for w in windows:
        if w["lecture"] in lecs and w["rank"] not in used and w["tier"] <= 2:
            add_topics(w, False)
    for (lec, _), t in adhoc.items():
        lecs.setdefault(lec, {"lecture": lec, "topics": []})["topics"].append(t)

    out = []
    for L in lecs.values():
        L["topics"].sort(key=lambda t: t["pages"][0])
        core = [t for t in L["topics"] if t["in_set"]]
        L["best_tier"] = min([t["tier"] for t in core] or [3])
        L["pages_total"] = sum(t["pages"][1] - t["pages"][0] + 1 for t in core)
        L["n_in_set"] = counts.get(L["lecture"], 0)
        out.append(L)
    out.sort(key=lambda L: (L["best_tier"], -L["n_in_set"]))
    comp = sorted([{"lecture": k, "count": v} for k, v in counts.items()], key=lambda c: -c["count"])
    return {"recent_years": analysis.get("recent_years", []), "set_summary": comp, "lectures": out,
            "minimum_set": analysis.get("minimum_set")}

def build_one(exam_path, tpl, lectures, analysis, out_dir, lecture_base, hub_url=None, viewer=None):
    exam = load(exam_path)
    meta = exam.setdefault("meta", {})
    meta.setdefault("lecture_base", lecture_base)
    if hub_url:
        meta["hub_url"] = hub_url   # "← รวมข้อสอบ" link at the top of the quiz
    if viewer:
        meta["viewer"] = viewer     # open lectures in the site's PDF viewer: <viewer>#lecture=<file>&page=N
    meta.setdefault("title", "Endocrine %s %s" % (meta.get("type", ""), meta.get("year", "")))
    data = {"meta": meta, "lectures": lectures, "questions": exam["questions"], "guide": build_guide(exam, analysis)}
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = tpl.replace("__QUIZ_DATA__", payload)
    name = "quiz_%s.html" % meta.get("set_id", os.path.splitext(os.path.basename(exam_path))[0].replace("exam_", ""))
    out = os.path.join(out_dir, name)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("built", out, "(%d questions, %.1f MB)" % (len(exam["questions"]), os.path.getsize(out) / 1e6))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exam", help="single exam JSON")
    ap.add_argument("--all", action="store_true", help="build every exam_*.json in --data")
    ap.add_argument("--data", default="Output/data")
    ap.add_argument("--analysis", default="Output/analysis/END_analysis.json")
    ap.add_argument("--template", default="Output/tools/quiz_template.html")
    ap.add_argument("--out", default="Output/quiz")
    ap.add_argument("--lecture-base", default="../../../../data/blocks/END/pdf/")
    ap.add_argument("--viewer", help="lecture viewer page (e.g. ../index.html); lecture links open there instead of the raw PDF")
    ap.add_argument("--hub", help="URL of the exam hub page; adds a back link at the top of each quiz")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    with open(a.template, encoding="utf-8") as f:
        tpl = f.read()
    lec_doc = load(os.path.join(a.data, "lectures.json"))
    lectures = {L["lecture_id"]: {"title": L.get("title", ""), "file": L.get("file", "")} for L in lec_doc.get("lectures", [])}
    analysis = load(a.analysis) if os.path.exists(a.analysis) else None
    if analysis is None:
        print("note: no END_analysis.json, guidereader will be empty")
    paths = sorted(glob.glob(os.path.join(a.data, "exam_*.json"))) if a.all else [a.exam]
    if not paths or paths == [None]:
        raise SystemExit("give --exam <file> or --all")
    for p in paths:
        build_one(p, tpl, lectures, analysis, a.out, a.lecture_base, a.hub, a.viewer)

if __name__ == "__main__":
    main()
