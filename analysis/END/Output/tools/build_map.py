"""Build the mechanism map pages from data/map/map.json.

  python Output/tools/build_map.py --out exams --hub ./
Writes map_MCQ.html, map_KF.html and whatif.html (quiz links are relative: quiz_<set>.html#q=N).
"""
import argparse, json, os

ap = argparse.ArgumentParser()
ap.add_argument("--data", default="Output/data/map/map.json")
ap.add_argument("--template", default="Output/tools/map_template.html")
ap.add_argument("--out", default="Output/quiz")
ap.add_argument("--hub", default="")
a = ap.parse_args()
data = json.load(open(a.data, encoding="utf-8"))
tpl = open(a.template, encoding="utf-8").read()
payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
for mode, name in (("MCQ", "map_MCQ.html"), ("KF", "map_KF.html"), ("WHATIF", "whatif.html")):
    if data.get("modes") and mode not in data["modes"]:
        continue
    html = tpl.replace("__MAP_DATA__", payload).replace("__MODE__", mode).replace("__HUB__", a.hub)
    p = os.path.join(a.out, name)
    open(p, "w", encoding="utf-8").write(html)
    print("built", p, "%.0f KB" % (os.path.getsize(p) / 1024))
