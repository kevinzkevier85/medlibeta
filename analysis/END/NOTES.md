# CLAUDE.md — Endocrine Exam Analysis + Linkbook

> หลักการวิเคราะห์ที่ใช้อยู่ตอนนี้รวมไว้ที่ `analysis/PRINCIPLES.th.md` ถ้าขัดกับไฟล์นี้ให้ยึดไฟล์นั้น

โปรเจกต์พี่น้องของ `projects/CVS/` (ใช้ pipeline และ template ชุดเดียวกัน — แผนเต็ม/มาตรฐานคำอธิบายอยู่ใน `../CVS/CLAUDE.md` ข้อ 5.1 และ 6)
ทุก session: อ่าน `Output/PROGRESS.md` → `Output/REVIEW.md` → ทำต่อจากจุดที่ค้าง ตอบผู้ใช้เป็นภาษาไทย ศัพท์แพทย์ภาษาอังกฤษ

## ขอบเขต (ผู้ใช้เลือก 2026-11-03)
- **MCQ เท่านั้น** รุ่น 52 → 51 → 50 → 49 → 47 (ไม่มีรุ่น 48; รุ่น 49 ไม่มีตัวเลือก = recall topics)
- Deliverable: (1) วิเคราะห์ว่าข้อสอบใช้ความรู้ส่วนไหน `Output/analysis/END_report_<รุ่น>.md` (2) **Linkbook** = refs/guidereader ใน quiz + ผังข้ามบท `map_MCQ.html` + `whatif.html` (3) quiz ต่อชุด
- ต้นฉบับอ่านอย่างเดียว: lecture `data/blocks/END/pdf/`, `ข้อสอบ/` · ผลลัพธ์ทั้งหมดอยู่ใน `Output/`

## สิ่งที่ต่างจาก CVS (ข้อเสนอปรับปรุงที่ผู้ใช้เลือก)
1. **Linkbook ข้ามบท** — ทุกโหนดใน `data/map/map_src.py` มี `lec` = (role, lecture, หน้า, ได้ชิ้นความรู้อะไร) เรียง anatomy → physio → path → lab → pharm → clinical
2. **Index เฉพาะหน้าที่ใช้** — ไม่ทำ lecture index ทั้ง 951 หน้า: `find_pages.py` (TF-IDF บน raw text) หาหน้าผู้สมัคร → อ่านยืนยัน → refs → `index_used_pages.py` เติม `lectures.json` เฉพาะหน้าที่ถูกอ้าง
3. **ตัดสินเฉลยจบในแต่ละรุ่น** — จบรุ่นแล้วส่งตาราง REVIEW ให้ผู้ใช้ทันที (สั้น) ไม่สะสมข้ามรุ่น

## Pipeline ต่อรุ่น (MCQ)
```bash
python Output/tools/extract_exam.py --only MCQ_<n> [--mark r,g,b]   # สีวงเฉลยต่างกันทุกรุ่น (52 = ชมพู 1,0.53,0.84)
python Output/tools/parse_mcq.py MCQ_<n>_A
# เขียน Output/data/work/mcq<n>_src.py (คำอธิบาย + tags + search) → รัน
python Output/tools/find_pages.py --set <n>_MCQ          # หน้าผู้สมัคร → อ่านยืนยัน → refs_src_<n>_MCQ.py → รัน
python Output/tools/make_exam.py --set <n>_MCQ --year <n> --parsed MCQ_<n>_A --source "..." --skipped ...
python Output/tools/index_used_pages.py && python Output/tools/analyze.py --data Output/data --out Output/analysis --recent 3
# เพิ่ม Q()/W() ใน Output/data/map/map_src.py (โหนดเดิมก่อน) → รัน
python Output/tools/build_map.py --hub index.html && python Output/tools/build_quiz.py --all --hub index.html && python Output/tools/build_hub.py
python Output/tools/make_review.py && python Output/tools/make_report.py <n>
node _test/qa.mjs
```
- รูปในไฟล์เฉลยส่วนใหญ่เป็นสไลด์ประกอบคำอธิบาย **ไม่ใช่รูปโจทย์** → อย่าใส่ `--images` เว้นแต่โจทย์อ้างรูปจริง
- เฉลยลายมือ/สีอื่น: ดูภาพหน้าแล้วใส่ `src="X"` ใน `q(...)` เอง
- รุ่น 51: สีวงเปลี่ยนทุกหน้าและใช้ไฮไลต์คำในโจทย์ด้วย + ภาษาไทยในไฟล์เฉลยเพี้ยน → `parse_mcq.py MCQ_51_Q` (ไฟล์โจทย์สะอาด), `make_exam.py --parsed MCQ_51_Q`, ใส่ `src=` ทุกข้อจากภาพ `Output/raw/_peek/51A_pNN.png`
- PDF ที่ render เป็นหน้าขาว = Form XObject `/BBox [0 0 0 0]` → `extract_exam.py` ขยาย BBox ใน memory ให้แล้ว (ไฟล์ต้นฉบับไม่ถูกแก้)

## ปัญหาไฟล์ที่รู้แล้ว
- `L6_Adrenal gland.pdf` = ไฟล์เดียวกับ L8 (md5 ตรงกัน) → Lecture adrenal physiology ตัวจริงหาย (รอผู้ใช้หาไฟล์)
- `L7` กับ `SDL2` = Pituitary drugs ชุดเดียวกัน · CC2 เป็นภาพถ่าย + ลายมือ (ค้นข้อความไม่ได้) · ไม่มีไฟล์ ToS
