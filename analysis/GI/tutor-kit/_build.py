"""สร้างชุดส่งต่อ NotebookLM/ChatGPT จาก mcq_lecture_map.json + ข้อสอบใน medlib (อ่านอย่างเดียว)
รันจาก analysis/GI/: ../../.venv/Scripts/python.exe -X utf8 -W ignore tutor-kit/_build.py"""
import json, subprocess, collections
from pathlib import Path
import fitz
GI = Path(__file__).resolve().parents[1]; OUT = GI / "tutor-kit"; MED = GI.parents[1]
M = json.loads((GI / "mcq_lecture_map.json").read_text(encoding="utf8"))
def exam(name):  # จาก origin/main ไม่ใช่ไฟล์ที่กำลังแก้
    r = subprocess.run(["git", "-C", str(MED), "show", f"origin/main:data/blocks/GI/exams/{name}.json"], capture_output=True)
    return json.loads(r.stdout.decode("utf8"))["questions"] if r.returncode == 0 else []
Q = {q["id"]: q for c in range(47, 53) for q in exam(f"{c}_MCQ")}
NAME = {"L4":"L4, 5, 7 Physiology","L6":"L6 Pathology of foregut","L1A":"L1 Overview + ผนังหน้าท้อง","L1B":"L1 Abdominal viscera + ผนังหลัง","L22":"L22 Clinical nutrition",
"L17":"L17 Parasite I","L18A":"L18A Parasite II","L18B":"L18B Protozoa","L20":"L20 Anthelmintic / antiamebic","L24A":"L24A Stool exam","L24B":"L24B Stool culture",
"L16":"L16 Bacteria","L15R":"L15 Virus","L23":"L23 GI drug","L11":"L11 Pathology of midgut/hindgut","L9":"L9 LFT","L12":"L12 Ascites","L19":"L19 X-ray/CT/US",
"L13":"L13 Antiemetic/prokinetic","L8A":"L8A Pathology ตับ/ทางเดินน้ำดี","L8B":"L8B Pathology ตับอ่อน","L21":"L21 Vitamins/minerals","L3":"L3 Development","L14":"L14 Food toxicology"}
SPEC = {"L4":18,"L6":6,"L1A":6,"L1B":6,"L22":6,"L17":6,"L18A":2,"L18B":2,"L20":4,"L24A":3,"L24B":2,"L16":6,"L15R":4,"L23":4,"L11":4,"L9":3,"L12":4,"L19":4,"L13":2,"L8A":2,"L8B":0,"L21":2,"L3":2,"L14":2}
SETS = [("1", "Physio-Foregut", ["L4","L6"]), ("2", "Anatomy-Nutrition", ["L1A","L1B","L22"]), ("3", "Parasite-Stool", ["L17","L18A","L18B","L20","L24A","L24B"]),
        ("4", "Infection-Drug-Colon", ["L16","L15R","L23","L11"]), ("5", "LFT-Ascites-Xray-Rest", ["L9","L12","L19","L13","L8A","L8B","L21","L3","L14"])]
assert sorted(l for s in SETS for l in s[2]) == sorted(M["files"]) and sum(SPEC.values()) == 100
def page_txt(refs): return " · ".join(f"{NAME[r['lecture']].split()[0].rstrip(',') if r['lecture']!='L4' else 'L4,5,7'} น.{', '.join(map(str, r['pages']))}" for r in refs)
def block(qid):
    q = Q[qid]; m = M["questions"][qid]; o = [f"### รุ่น {q['cohort']} ข้อ {q['n']}", q["stem"]]
    if q.get("image") or q.get("images"): o.append("(ข้อนี้มีภาพ ดูใน MedLib)")
    o += [f"- {k}. {v}" for k, v in q["options"].items()]
    o.append(f"\n**เฉลย {q['answer']}**" + (f" (รับ {', '.join(q['also_accept'])} ด้วย)" if q.get("also_accept") else "") + f" — {q.get('explanation','')}")
    if q.get("key_concept"): o.append(q["key_concept"])
    w = [f"{k}: {v}" for k, v in (q.get("option_why") or {}).items() if k != q["answer"]]
    if w: o.append("ตัวเลือกอื่น: " + " / ".join(w))
    f = []
    if m["weak"]: f.append("สไลด์มีไม่พอ ต้องจำเพิ่ม")
    if q.get("ai_answer") and q["ai_answer"] != q["answer"]: f.append(f"เฉลยเดิมกับ AI ไม่ตรงกัน (AI เลือก {q['ai_answer']})")
    if q.get("answer_status") not in ("verified", "corrected"): f.append("เฉลยยังไม่ยืนยัน")
    o.append(f"หน้า lecture: {page_txt(m['refs'])}" + (f"\n⚠ {' · '.join(f)}" if f else ""))
    return "\n".join(o)
used, rep, tot = set(), [], 0
for no, nm, lecs in SETS:
    pdf, md, toc = fitz.open(), [f"# ชุด {no} {nm}: MCQ GI รุ่น 47–52 พร้อมเฉลยและหน้า lecture\n"], []; nq = 0
    for l in lecs:
        cnt = collections.Counter(p for v in M["questions"].values() for r in v["refs"] if r["lecture"] == l for p in set(r["pages"]))
        src = fitz.open(GI / "lecture" / M["files"][l]); toc.append([1, NAME[l], len(pdf) + 1])
        for p in sorted(cnt):
            s = src[p - 1]; w, h = 960, 960 * s.rect.height / s.rect.width
            pg = pdf.new_page(width=w, height=h + 34); pg.show_pdf_page(fitz.Rect(0, 34, w, h + 34), src, p - 1)
            lab = "L4,5,7" if l == "L4" else l.replace("R", "")
            pg.insert_text((12, 23), f"{lab}  page {p}   |   {cnt[p]} old MCQ" + ("   |   HIGH YIELD" if cnt[p] >= 4 else ""), fontsize=17, color=(.75, 0, 0) if cnt[p] >= 4 else (0, 0, 0))
            toc.append([2, f"{lab} p.{p} ({cnt[p]})", len(pdf)])
        ids = [i for i, v in M["questions"].items() if v["refs"] and v["refs"][0]["lecture"] == l and i in Q]
        ids.sort(key=lambda i: (M["questions"][i]["refs"][0]["pages"][0], i)); used |= set(ids); nq += len(ids)
        md.append(f"\n## {NAME[l]} (spec ปีนี้ {SPEC[l]} ข้อ · ข้อเก่า {len(ids)} ข้อ)\nไฟล์: {M['files'][l]}\n"); md += [block(i) + "\n" for i in ids]
    pdf.set_toc(toc); f = OUT / f"set{no}_{nm}_slides.pdf"; pdf.save(f, garbage=4, deflate=True)
    (OUT / f"set{no}_{nm}_MCQ.md").write_text("\n".join(md), encoding="utf8")
    tot += len(pdf); rep.append((no, nm, sum(SPEC[l] for l in lecs), len(pdf), nq, round(f.stat().st_size / 1e6, 1)))
# KF 47–52
kf = ["# KF GI รุ่น 47–52 พร้อมเฉลย\n"]; nk = 0
for c in range(52, 46, -1):
    for q in exam(f"{c}_KF"):
        nk += 1; kf.append(f"\n## รุ่น {c} ข้อ {q['n']}\n{q.get('case') or q.get('stem') or ''}" + ("\n(มีภาพ ดูใน MedLib)" if q.get("image") else ""))
        for i, it in enumerate(q["items"], 1):
            kf.append(f"\n**{i}. {it['prompt']}**" + (" (มีภาพ)" if it.get("image") else ""))
            if it["format"] == "select":
                kf += [f"- {o['key']}. {o['text']}" for o in it["options"]]; a = ", ".join(it["answer"])
            else: a = " / ".join(it.get("accepted") or it.get("keywords_all") or []) or "ดูคำอธิบาย"
            kf.append(f"เฉลย: {a}" + (f" — {it['explanation']}" if it.get("explanation") else ""))
        if q.get("answer_status") not in ("verified", "corrected"): kf.append("⚠ เฉลยยังไม่ยืนยัน")
(OUT / "KF_47-52.md").write_text("\n".join(kf), encoding="utf8")
for r in rep: print(r)
print("pages", tot, "mcq", len(used), "ไม่อยู่:", sorted(set(M["questions"]) - used), "KF", nk)
