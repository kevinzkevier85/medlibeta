## Phase status
- [x] 0 Inventory (`Output/inventory.md`) — scope: MCQ 52, 51, 50, 49 (recall), 47
- [~] 2+3+3.5 Extract / refs / audit — 52 ✓ · 51 ✓
- [x] 1 Lecture index (lean) — `index_used_pages.py`: 155 / 951 หน้า (เฉพาะหน้าที่ถูกอ้าง)
- [~] 4 Analysis — `END_analysis.json/.md`, `END_report_52.md`, `END_report_51.md`; dashboard ติดที่ไม่มี `data/tos.json` (ไม่มีไฟล์ ToS)
- [~] Linkbook — `data/map/map_src.py`: 37 nodes / 8 domains, 105 lecture links, 33 what-if (รุ่น 52 + 51)
- [~] 5 Build — `Output/quiz/`: index.html, quiz_52_MCQ.html, quiz_51_MCQ.html, map_MCQ.html, whatif.html
- [~] 6 QA — `node _test/qa.mjs` 19/19

## Exam files
| set_id | extract | audit | refs | linkbook | quiz |
|---|---|---|---|---|---|
| 52_MCQ | ✓ 67/81 (14 ว่าง/โน้ต → recall_topics) | agree 67 · ไม่มี disagree · กำกวม 9 (REVIEW ส่วน B) | ✓ 67/67 | ✓ 67 จุด | ✓ |
| 51_MCQ | ✓ 32/75 (36 ว่าง, 7 → recall_topics) — เฉลยอ่านจากภาพทุกข้อ | agree 27 · disagree 2 · drafted 3 (ไฟล์เฉลยจบที่ 71A) · กำกวม 2 | ✓ 32/32 | ✓ 32 จุด (+2 โหนด adh, t4rx) | ✓ |
| 50_MCQ | ⬜ | | | | |
| 49_MCQ | ⬜ (ไม่มีตัวเลือก → recall topics เท่านั้น) | | | | |
| 47_MCQ | ⬜ (ทุกหน้ามีภาพ — อาจต้องอ่านจากภาพ) | | | | |

## Waiting for user
- หาไฟล์ L6 Adrenal gland ตัวจริง (ไฟล์ปัจจุบันซ้ำกับ L8)
- **REVIEW 51 ส่วน A: 5 ข้อ (51, 52, 69, 71, 75)** — ตัดสินก่อนเริ่มรุ่น 50
- REVIEW 52/51 ส่วน B (ไม่บังคับ)

## Last session
2026-11-03 (2): รุ่น 51 เสร็จ — PDF เฉลยมี Form XObject `/BBox [0 0 0 0]` (render ขาว) → แก้ใน `extract_exam.py`; ภาษาไทยในไฟล์เฉลยเพี้ยน → parse จาก `MCQ_51_Q` แล้วใส่ `src=` เองทุกข้อ; `make_exam.py` ตัดตัวเลือก '–' — ต่อไป: ผู้ใช้ตัดสิน REVIEW 51 → รุ่น 50