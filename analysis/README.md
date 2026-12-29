# analysis — วิเคราะห์ข้อสอบก่อนส่งขึ้นเว็บ

งานวิเคราะห์ของทุกบล็อกอยู่ที่นี่ที่เดียว (เดิมแยกเป็นโปรเจกต์ `GI` และ `END` รวมเข้ามาเมื่อ 29 ธ.ค. 2569)

**อ่านก่อน:** [PRINCIPLES.th.md](PRINCIPLES.th.md) หลักการวิเคราะห์ข้อสอบ ว่าคิดและตัดสินอย่างไร ไฟล์นี้บอกแค่ไฟล์และคำสั่ง

## งานเดินอย่างไร

```
PDF บน Google Drive → auditor/ แยกข้อสอบเป็นข้อพร้อมเฉลย → analysis/ จับคู่ข้อกับหน้า lecture → นำเข้าเว็บ
```

| ขั้น | ทำอะไร | GI ใช้ไฟล์ไหน |
|---|---|---|
| 1. ข้อสอบ | แยก PDF เป็นข้อ ตามคู่มือ `auditor/PROGRESS.md` | `auditor/data/work/gi_<รุ่น>_MCQ.json` |
| 2. ระบุ lecture | อ่านโจทย์กับคำตอบ แล้วบอกว่าข้อนั้นมาจาก lecture ไหน | ตัวแปร `L` ใน `lecture/_analysis_mcq_by_lecture.py` |
| 3. หาหน้า | เปิดสไลด์จริง จดหน้าที่ใช้ตอบได้ ถ้าสไลด์มีไม่พอให้ใส่ `!` หน้าบรรทัด | ตัวแปร `MAP` ใน `lecture/_build_mcq_map.py` และ `lecture/_parasite_map.md` |
| 4. สร้างแผนที่ | สคริปต์ตรวจว่าไม่มีข้อซ้ำ ข้อขาด หรือเลขหน้าเกินไฟล์ แล้วเขียนแผนที่ | `mcq_lecture_map.json` |
| 5. สุ่มตรวจ | เทียบ 20 ข้อกับสไลด์จริง ผิดเกิน 2 ข้อให้แก้แผนที่ก่อน | |
| 6. นำเข้าเว็บ | รันคำสั่งด้านล่าง | `data/blocks/GI/topics.json`, `block.json` |

เลขหน้าในแผนที่คือหน้าของ **PDF ต้นฉบับบน Drive**

## คำสั่ง (GI)

รันจาก `analysis/GI/lecture/`:

```bash
../../../.venv/Scripts/python.exe -X utf8 _build_mcq_map.py       # แผนที่ (.json + .md)
../../../.venv/Scripts/python.exe -X utf8 _build_mcq_html.py      # แผนที่แบบอ่านง่าย
../../../.venv/Scripts/python.exe -X utf8 _build_mcq_answers.py   # เฉลยเรียงตาม lecture
../../../.venv/Scripts/python.exe -X utf8 _build_high_yield.py    # เรื่องที่ออกบ่อย
```

นำเข้าเว็บ รันจาก root ของ repo:

```bash
python auditor/tools/import_lecture_map.py --map analysis/GI/mcq_lecture_map.json --block GI
node tools/apply_topics.cjs GI
node tools/validate.cjs
```

ห้ามใส่ `--offsets` เพราะเว็บใช้ PDF ต้นฉบับ ถ้าใส่ เลขหน้าจะเลื่อน

## เพิ่มบล็อกใหม่

1. สร้าง `analysis/<BLOCK>/` แล้วทำตามขั้น 1–5
2. ทำแผนที่ให้มีรูปแบบนี้:
   ```json
   {"pages": {"L1": 79}, "files": {"L1": "ชื่อไฟล์.pdf"},
    "questions": {"GI-52-MCQ-001": {"refs": [{"lecture": "L1", "pages": [14, 17]}], "weak": false}}}
   ```
3. เพิ่มรายชื่อ lecture และจำนวนข้อตาม table of spec ใน `LECTURES` ของ `auditor/tools/import_lecture_map.py`
4. นำเข้าเว็บด้วยคำสั่งเดียวกัน เปลี่ยน `GI` เป็นชื่อบล็อก

## PDF

- ห้ามใส่ PDF lecture หรือข้อสอบใน repo (`analysis/.gitignore` กันไว้แล้ว)
- 4 คำสั่งของ GI ข้างบนใช้ได้โดยไม่ต้องมี PDF
- สคริปต์ที่ต้องอ่าน PDF: `_analysis_mcq_by_lecture.py`, `_build_toc.py`, `tutor-kit/_build.py` ให้โหลด lecture GI จาก Drive มาไว้ใน `analysis/GI/lecture/` ก่อน
- END: โหลด lecture ไว้ที่ `data/blocks/END/pdf/` และข้อสอบไว้ที่ `analysis/END/ข้อสอบ/` แล้วสร้าง `END/Output/raw/` ใหม่ด้วย `extract_lectures.py` และ `extract_exam.py`

## END

มีผลวิเคราะห์ MCQ รุ่น 51–52, ผังเชื่อมเนื้อหาข้ามบท (`Output/quiz/map_MCQ.html`) และ what-if ซึ่งยังไม่มีบนเว็บ วิธีทำอยู่ใน `END/NOTES.md`

ลิงก์ไปไฟล์ `CC2_Adrenal Dysfunction.pdf` เปิดไม่ได้ เพราะตอนนี้ไฟล์นี้แยกเป็น 2 ส่วน (หน้า 1–14 และ 15–29)
