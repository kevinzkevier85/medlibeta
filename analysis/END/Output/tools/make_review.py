"""Rebuild Output/REVIEW.md from every Output/data/work/<set>.review.json (newest cohort first).

  python Output/tools/make_review.py

Decisions already made by the user are kept in Output/data/work/decisions.json ({"52-MCQ-070": "A", ...})
and are shown as resolved instead of pending.
"""
import glob, json, os, re, sys

sys.stdout.reconfigure(encoding="utf-8")
W = "Output/data/work"
dec = json.load(open(f"{W}/decisions.json", encoding="utf-8")) if os.path.exists(f"{W}/decisions.json") else {}


def key(p):
    s = os.path.basename(p).split(".")[0]
    m = re.match(r"(\d+)", s)
    return (-int(m.group(1)) if m else 0, s)


L = ["# REVIEW — รายการที่รอผู้ใช้ตัดสิน", "",
     "วิธีตอบ: พิมพ์เช่น `52-MCQ-070: A`, `52-KF-04.4.1: ตามที่เสนอ` หรือ `52-MCQ-005: คงเดิม` แล้วผมจะแก้ JSON + build ใหม่", ""]
pend = 0
for p in sorted(glob.glob(f"{W}/*.review.json"), key=key):
    s = os.path.basename(p).split(".")[0]
    rows = json.load(open(p, encoding="utf-8"))
    if not rows:
        continue
    A = [r for r in rows if r["status"] in ("source_disagree", "drafted", "source_unverified")]
    B = [r for r in rows if r not in A]
    L += [f"## {s}", ""]
    if A:
        L += ["### A. ต้องตัดสิน (source_disagree / drafted)", "", "| ข้อ | สถานะ | เฉลยต้นฉบับ | เสนอ | เหตุผล | ตัดสินแล้ว |", "|---|---|---|---|---|---|"]
        for r in A:
            d = dec.get(r["id"], "")
            pend += 0 if d else 1
            L.append(f"| {r['id']} | {r['status']} | {r.get('source') or '–'} | **{r.get('proposed') or '–'}** | {r['note']} | {d or '⬜'} |")
        L.append("")
    if B:
        L += ["### B. ยืนตามเฉลย แต่กำกวม (ไม่บังคับตัดสิน)", "", "| ข้อ | หมายเหตุ |", "|---|---|"]
        for r in B:
            L.append(f"| {r['id']} | {r['note']} |")
        L.append("")
    ex = f"Output/data/exam_{s}.json"
    if os.path.exists(ex):
        sk = json.load(open(ex, encoding="utf-8"))["meta"].get("skipped_blank_recall")
        if sk:
            L += [f"ข้อที่ข้าม (ต้นฉบับว่าง/จำโจทย์ไม่ได้): {', '.join(map(str, sk))}", ""]
L.insert(3, f"**รอตัดสิน {pend} รายการ**\n")
open("Output/REVIEW.md", "w", encoding="utf-8").write("\n".join(L))
print(f"REVIEW.md: pending {pend}")
