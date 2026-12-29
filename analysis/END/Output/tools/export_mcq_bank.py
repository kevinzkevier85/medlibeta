"""Export every built MCQ (wording + key + tags) into one Markdown file for an LLM (e.g. ChatGPT) to regroup.

  python Output/tools/export_mcq_bank.py            -> Output/analysis/MCQ_bank_source.md
Sources: Output/data/exam_*_MCQ.json + Output/data/work/pending/exam_*_MCQ.json (drafted, not yet published).
Questions are ordered by lecture then topic so similar items already sit near each other.
"""
import glob, json, os, re

OUT = "Output/analysis/MCQ_bank_source.md"
lec = {L["lecture_id"]: L.get("title", "") for L in json.load(open("Output/data/lectures.json", encoding="utf-8"))["lectures"]}
STATUS = {"source_agree": "เฉลยต้นฉบับ (ตรวจแล้วตรง)", "corrected": "แก้จากเฉลยต้นฉบับแล้ว", "source_disagree": "ต้นฉบับอาจผิด (รอตัดสิน)",
          "drafted": "ร่างเอง (ไม่มีเฉลยต้นฉบับ)", "source_unverified": "เฉลยต้นฉบับ (โจทย์ไม่ครบ ตรวจไม่ได้)"}


def chain(m):
    return " → ".join(x if isinstance(x, str) else x["s"] + (" ✱" if x.get("answer") else "") for x in m)


def trap(kc):
    m = re.search(r"Trap:\s*(.+)", kc or "")
    return m.group(1).strip() if m else ""


def lec_of(q):
    ids = [r["lecture"] for r in q.get("refs", [])] or q.get("tags", {}).get("lecture_guess", [])
    return list(dict.fromkeys(ids))


rows = []
for p in sorted(glob.glob("Output/data/exam_*_MCQ.json")) + sorted(glob.glob("Output/data/work/pending/exam_*_MCQ.json")):
    d = json.load(open(p, encoding="utf-8"))
    for q in d["questions"]:
        rows.append((d["meta"]["year"], q))
rows.sort(key=lambda r: ((lec_of(r[1]) or ["ZZ"])[0], r[1].get("tags", {}).get("topic", ""), -r[0], r[1]["n"]))

years = sorted({y for y, _ in rows}, reverse=True)
out = ["# คลังข้อสอบ MCQ CVS — ข้อมูลต้นทาง (Med PSU รุ่น " + ", ".join(map(str, years)) + ")", "",
       f"รวม {len(rows)} ข้อ · เรียงตาม Lecture → หัวข้อ (ข้อแนวเดียวกันจึงอยู่ใกล้กัน) · รหัสข้อ = <รุ่น>-MCQ-<เลขข้อ>",
       "สถานะเฉลย: " + " / ".join(STATUS.values()),
       "ข้อที่ขึ้นต้น ✱ ใน Mechanism = ขั้นที่เป็นคำตอบ", ""]
cur = None
for y, q in rows:
    ls = lec_of(q)
    head = ls[0] if ls else "อื่นๆ"
    if head != cur:
        cur = head
        out += ["", f"## {head} — {lec.get(head, '')}".rstrip(" —"), ""]
    t = q.get("tags", {})
    ans = q.get("answer")
    atext = next((o["text"] for o in q["options"] if o["key"] == ans), "")
    out.append(f"### {y}-MCQ-{q['n']:03d} | รุ่น {y} ข้อ {q['n']} | {t.get('topic', '')}")
    out.append(f"- Lecture: {', '.join(f'{l} {lec.get(l, '')}' for l in ls)} · discipline: {t.get('discipline', '')} · bloom: {t.get('bloom', '')}")
    if q.get("image"):
        out.append("- มีรูปประกอบในข้อสอบจริง" + (f": {q['image_caption']}" if q.get("image_caption") else ""))
    out.append(f"- โจทย์: {q['stem']}")
    out += [f"  - {o['key']}. {o['text']}" for o in q["options"]]
    out.append(f"- เฉลย: **{ans}. {atext}** ({STATUS.get(q.get('answer_status'), q.get('answer_status'))})")
    if q.get("answer_status") == "corrected" and q.get("source_answer"):
        out.append(f"- เฉลยต้นฉบับเดิม: {q['source_answer']}")
    if q.get("explanation"):
        out.append(f"- สรุป: {q['explanation']}")
    if q.get("mechanism"):
        out.append(f"- Mechanism: {chain(q['mechanism'])}")
    why = [f"{o['key']}: {o['why']}" for o in q["options"] if o.get("why")]
    if why:
        out.append("- ตัวเลือกแต่ละข้อ: " + " | ".join(why))
    tr = trap(q.get("key_concept"))
    if tr:
        out.append(f"- Trap: {tr}")
    out.append("")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write("\n".join(out))
print(OUT, len(rows), "questions,", "%.0f KB" % (os.path.getsize(OUT) / 1024))
