"""Per-cohort knowledge report: which lecture/domain/discipline each MCQ set draws on.
  python Output/tools/make_report.py 52      -> Output/analysis/END_report_52.md (tables only)
Hand-written insights live in Output/analysis/END_report_<n>.notes.md and are appended when present."""
import collections as C, json, os, sys

sys.stdout.reconfigure(encoding="utf-8")
y = sys.argv[1]
J = lambda p: json.load(open(p, encoding="utf-8"))
qs = J(f"Output/data/exam_{y}_MCQ.json")["questions"]
meta = J(f"Output/data/exam_{y}_MCQ.json")["meta"]
lecs = {L["lecture_id"]: L for L in J("Output/data/lectures.json")["lectures"]}
mp = J("Output/data/map/map.json")
an = J("Output/analysis/END_analysis.json")
set_id = f"{y}_MCQ"
n = len(qs)
pct = lambda k: f"{k} ({k / n:.0%})"

out = [f"# Endocrine MCQ รุ่น {y} — ใช้ความรู้ส่วนไหนบ้าง", "",
       f"ข้อสอบจริง {meta.get('n_source_items')} ข้อ · ใช้ได้ {n} ข้อ (ที่เหลือว่าง/จำมาไม่ครบ → recall topics) · เวลา {meta.get('time_limit_min')} นาที", ""]

# by domain (linkbook)
dom = C.Counter(); node_of = {}
for nd in mp["nodes"]:
    for q in nd["q"]:
        if q["set"] == set_id:
            dom[nd["d"]] += 1; node_of[int(q["n"])] = nd["t"]
dn = {d["id"]: d["t"] for d in mp["domains"]}
out += ["## 1. แยกตามระบบ (domain ใน Linkbook)", "", "| ระบบ | ข้อ | เรื่องย่อย (จำนวนข้อ) |", "|---|---|---|"]
for d, k in dom.most_common():
    sub = C.Counter(node_of[int(q['n'])] for nd in mp["nodes"] if nd["d"] == d for q in nd["q"] if q["set"] == set_id)
    out.append(f"| {dn[d]} | {pct(k)} | " + " · ".join(f"{t} ({c})" for t, c in sub.most_common()) + " |")

# by discipline / bloom
disc = C.Counter(q["tags"]["discipline"] for q in qs); bloom = C.Counter(q["tags"]["bloom"] for q in qs)
out += ["", "## 2. แยกตามศาสตร์และระดับการคิด", "", "| Discipline | ข้อ |", "|---|---|"] + [f"| {k} | {pct(v)} |" for k, v in disc.most_common()]
out += ["", "| Bloom | ข้อ |", "|---|---|"] + [f"| {k} | {pct(v)} |" for k, v in bloom.most_common()]

# by lecture
prim = C.Counter(q["refs"][0]["lecture"] for q in qs if q["refs"])
anyr = C.Counter(L for q in qs for L in {r["lecture"] for r in q["refs"]})
multi = sum(1 for q in qs if len({r["lecture"] for r in q["refs"]}) > 1)
out += ["", "## 3. แยกตาม Lecture", "", f"ข้อที่ต้องใช้ความรู้ > 1 Lecture: **{pct(multi)}** — นี่คือเหตุผลของ Linkbook ข้ามบท", "",
        "| Lecture | ชื่อ | เป็นแหล่งหลัก | ถูกอ้างอิงรวม |", "|---|---|---|---|"]
for L in sorted(lecs, key=lambda k: (-anyr[k], k)):
    out.append(f"| {L} | {lecs[L]['title']} | {prim[L] or '–'} | {anyr[L] or '–'} |")

# reading list (top windows)
out += ["", "## 4. ควรอ่านหน้าไหน (เรียงตามจำนวนข้อที่ใช้)", "",
        f"ชุดหน้าขั้นต่ำ **{an['minimum_set']['pages_total']} หน้า** ครอบคลุม {an['minimum_set']['coverage']:.0%} ของข้อ", "",
        "| # | Lecture | หน้า | ข้อ | ประเด็นที่ถาม |", "|---|---|---|---|---|"]
rl = sorted(an["reading_list"], key=lambda w: (-w["n_items"], w["lecture"]))
for i, w in enumerate(rl[:30], 1):
    foc = {f["text"] for s in w["subtopics"] for f in s.get("focus", [])}
    nums = ", ".join(x.split("-")[-1].lstrip("0") for x in w["item_ids"])
    out.append(f"| {i} | {w['lecture']} | {w['pages'][0]}–{w['pages'][1]} | {nums} | {' / '.join(sorted(foc))[:160]} |")

# answer-key review
rv = J(f"Output/data/work/{set_id}.review.json")
out += ["", "## 5. ข้อที่ต้องตัดสิน (เฉลยหรือโจทย์มีปัญหา)", "", "| ข้อ | สถานะ | ประเด็น |", "|---|---|---|"]
out += [f"| {r['id'].split('-')[-1].lstrip('0')} | {r['status']} | {r['note']} |" for r in rv]

notes = f"Output/analysis/END_report_{y}.notes.md"
if os.path.exists(notes):
    out += ["", open(notes, encoding="utf-8").read().strip()]
p = f"Output/analysis/END_report_{y}.md"
open(p, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("wrote", p)
