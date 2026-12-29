#!/usr/bin/env python3
"""
build_dashboard.py — writes analysis/END_dashboard.html (one file, data embedded).

Run from Output/ after analyze.py and the *_stats tools:
    python tools/build_dashboard.py [--lecture-base ../../lectures/]

Embeds: END_analysis.json (reading list, tiers, minimum set), lecture × cohort counts per format
(analysis/mcq_stats.json, KF_stats.json, OSPE_stats.json — primary lecture per item), ToS planned items.
"""
import argparse, collections, json, os, sys

sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser()
ap.add_argument("--lecture-base", default="../../../../data/blocks/END/pdf/")
ap.add_argument("--out", default="analysis/END_dashboard.html")
ap.add_argument("--viewer", default="", help="lecture viewer page; empty = raw PDF links")
a = ap.parse_args()

J = lambda p: json.load(open(p, encoding="utf-8"))
an = J("analysis/END_analysis.json")
tos = J("data/tos.json")["blueprint"]
lecs = J("data/lectures.json")["lectures"]

heat = {"MCQ": collections.defaultdict(dict), "KF": collections.defaultdict(dict), "OSPE": collections.defaultdict(dict)}
for y, o in J("analysis/mcq_stats.json").items():
    for l, c in o["by_lecture"].items():
        heat["MCQ"][l][y] = c
for t in ("KF", "OSPE"):
    for y, items in J(f"analysis/{t}_stats.json").items():
        for it in items:
            l = (it.get("lec") or ["?"])[0]
            heat[t][l][y] = heat[t][l].get(y, 0) + 1
cohorts = sorted({int(y) for t in heat.values() for row in t.values() for y in row}, reverse=True)

planned = collections.defaultdict(dict)
for r in tos:
    planned[r["lecture_id"]][r["type"]] = r["items_planned"]

data = {
    "generated": an["generated_at"], "recent": an["recent_years"], "n_items": an["n_items"],
    "min": {k: an["minimum_set"][k] for k in ("target", "pages_total", "coverage")},
    "cohorts": cohorts, "heat": {t: dict(v) for t, v in heat.items()}, "planned": planned,
    "lectures": [{"id": l["lecture_id"], "title": l["title"], "file": l["file"], "type": l.get("type", "lecture")} for l in lecs],
    "summary": [{k: l[k] for k in ("lecture", "title", "n_items", "by_year", "weighted_score", "best_tier")} for l in an["lectures"]],
    "windows": an["reading_list"], "gaps": an["gaps"], "lecture_base": a.lecture_base, "viewer": a.viewer,
}

HTML = open(os.path.join(os.path.dirname(__file__), "dashboard_template.html"), encoding="utf-8").read()
out = HTML.replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
open(a.out, "w", encoding="utf-8").write(out)
print(f"built {a.out} ({len(data['windows'])} windows, cohorts {cohorts[-1]}–{cohorts[0]}, {len(out)/1e6:.2f} MB)")
