# สร้าง ../MCQ-LECTURE-MAP.th.md และ ../mcq_lecture_map.json · รัน: ../../../.venv/Scripts/python.exe -X utf8 _build_mcq_map.py
# แก้การจับคู่ที่ MAP ข้างล่างเท่านั้น · บรรทัด = "หน้า | คำใบ้ → คำตอบ | ข้อ" · ! นำหน้า = สไลด์มีไม่พอ
import os, re, json, glob, collections, sys
import fitz
DOC = {"L1A": "L1A_Over", "L1B": "L1B_Abd", "L3": "L3_", "L4": "L4,5", "L6": "L6_", "L8A": "L8A", "L8B": "L8B", "L9": "L9_", "L11": "L11_", "L12": "L12_",
       "L13": "L13_", "L14": "L14_", "L15R": "L15_Viral", "L16": "L16_", "L17": "L17_", "L18A": "L18A", "L18B": "L18B", "L19": "L19_", "L20": "L20_",
       "L21": "L21_", "L22": "L22_", "L23": "L23_", "L24A": "L24A", "L24B": "L24B"}
# (ชื่อหัวข้อ, MCQ ตาม spec, หมายเหตุ)
MAP = {
("L4 หน้าที่/การควบคุม น้ำลาย กระเพาะ (ไฟล์ L4,5,7,10 น.1–67)", 8, ""): """
!L4 11,12,16 | Norepinephrine/epinephrine ที่กล้ามเนื้อเรียบลำไส้ → **hyperpolarization** = spike ลด บีบตัวลด (สไลด์มีแค่ spike → แรงบีบ ต้องจำว่า sympathetic = ยับยั้ง) | 51#13 50#19 48#14
L4 19 | ดื่มน้ำหวาน (OGTT) → ฮอร์โมนที่ขึ้น **GIP** (กระตุ้น insulin) | 49#13 52#27 46#26 45#10 43#128
L4 30,45 | เห็น/คิดถึงอาหาร → **cephalic phase**: น้ำลาย กรด เอนไซม์ออกก่อนกิน (vagus) | 49#15 50#25 47#26 52#16
L4 45,127 | ตัด cephalic phase ได้ด้วย → **vagotomy** | 51#20 52#19
L4 30 | ยาจิตเวช (anticholinergic) → **น้ำลายลด** ปากแย่ลง | 50#23
L4 25,29,30 | น้ำลาย: หลั่งเร็ว → Na⁺ สูง osm สูง (anticholinesterase) · osm ต่ำสุดตอน**นอน** | 48#75 47#30 43#314
L4 38 | กรดไหลย้อนขึ้นหลอดอาหาร → กระตุ้น **secondary peristalsis** | 51#18 49#14 47#28 52#36 44#25 43#131
L4 39 | สาเหตุ GERD → **LES tone ลด** | 48#17
L4 62,63,66 | Gastric hypertrophy + ปวดท้องดีขึ้นด้วย antacid (ZES) → **gastrin สูง** · *H. pylori* ทำลาย D cell → somatostatin ลด → **gastrin สูง** | 51#15 50#26 52#14 52#39 43#150 43#310 43#373
!L4 66,127 | ZES → กรดมาก → duodenum pH ต่ำ → **secretin สูง** (ต้องต่อเหตุผลเอง) | 50#21
L4 65 | กระเพาะไม่ย่อยตัวเอง → เยื่อเมือก + HCO₃⁻ (สไลด์) · เฉลยเดิมตอบ somatostatin | 48#16
L6 41 | Pernicious anemia → กรดลด → **gastrin สูงมาก** | 48#18 47#33
L4 51 | กินแล้วอืด แน่นท้อง (ไขมัน/โปรตีนใน duodenum ชะลอกระเพาะ) → **enterogastric reflex** | 52#49
L4 11,12 | กราฟไหนบีบแรงสุด → **spike potential ถี่สุด** | 46#19
L4 13 | ความถี่สูงสุดของ slow wave กำหนดโดย → **interstitial cell of Cajal** (pacemaker) | 46#20
L4 29,30,32 | Parasympathetic → น้ำลายออกมาก **เจือจาง** (เฉลยเดิม dilution ไม่ตรงกับ AI) | 46#27
!L4 25,26 | ลักษณะน้ำลาย → เฉลยเดิม: ปริมาณที่หลั่งขึ้นกับน้ำหนักต่อม (สไลด์ไม่มีข้อนี้ตรงๆ) | 45#11
!L4 62,63 | ไม่มี CCK-2 (gastrin) receptor → **gastrin สูงขึ้น** (ไม่มี feedback · ต้องต่อเหตุผลเอง) | 44#22
!L4 48 | ใส่บอลลูนวัดความดันกระเพาะ → เฉลยเดิม **cholinergic agonist** (receptive relaxation · เฉลยไม่ตรงกับ AI) | 44#27
!L4 62 | Histamine → parietal cell **tubular canaliculi เพิ่มพื้นที่** (สไลด์มีแค่ histamine กระตุ้นกรด) | 44#28
L4 67 | NSAIDs ทำให้เกิด peptic ulcer → **prostaglandin ลด** | 44#45
L4 40 | Achalasia: LES คลายไม่ได้ เพราะ myenteric neuron เสีย → **NO ลด** | 43#9
L4 53 | ส่วนของกระเพาะที่สร้าง HCl มากสุด → **body** (oxyntic gland) | 43#120
L4 48 | กินมื้อใหญ่ ความดันกระเพาะไม่ขึ้น → **receptive relaxation** | 43#132
L4 35,38 | Primary peristalsis เริ่มจาก → **กลไกที่ pharynx** (กลืน) | 43#315
L4 59 | เห็น/ได้กลิ่นอาหาร vagus กระตุ้น G cell ผ่าน → **GRP** | 43#316
L4 63 + L23 35 | ยาที่กดการหลั่งกรดได้ทุกทาง → **PPI** | 43#317
""",
("L7 ลำไส้ + การหลั่งของตับอ่อน (ไฟล์ L4,5,7,10 น.93–127)", 6, ""): """
L4 9,95,96,97 | ช่วงอดอาหาร → **MMC** กวาดของค้าง (เม็ดมังคุดผ่าน pylorus) · ไม่มี MMC → **แบคทีเรียโตเกิน** | 51#31 50#20 47#27 52#17
L4 95 | ฮอร์โมนของ MMC → **motilin** | 49#58 49#65 43#139 43#324
L4 98,131 | การบีบที่ทำให้ดูดซึมดีที่สุด → **segmentation** | 50#22 52#20 45#15 43#6 43#126 43#313
L4 99 | อาหารวิ่งเร็วจาก duodenum ถึง cecum → **power propulsion** | 50#36 49#21 46#21
L4 100 | ท้องอืด อึดอัด → **ileogastric reflex** | 50#35
L4 103 | กินแล้วอยากถ่าย → **gastrocolic** (กระเพาะยืด) / **duodenocolic** (duodenum ยืด) | 51#30 47#29 52#18 46#33 43#138 43#323
!L4 5,103 | Ileocecal reflex เกี่ยวกับ → defecation (ไม่มีในสไลด์) | 48#24
L4 112,114,124 | Cholera toxin → cAMP → เปิด **CFTR** → ท้องเสียเป็นน้ำ | 50#33 48#23 52#23 52#48 44#34
L4 124,125,126 | CFTR เสีย → HCO₃⁻ ออกไม่ได้ → น้ำตับอ่อน**เป็นกรดขึ้น** | 49#19 52#38 44#37 43#32 43#322
L4 90,127 | กรดเข้า duodenum (pH < 4.5) → S cell → **secretin** → HCO₃⁻ จาก duct cell | 51#26 50#32 49#20 48#15 52#28 43#7
!L4 127 | ตับอ่อนเสีย 90% → HCO₃⁻ น้อย → duodenum เป็นกรด → **secretin สูง** (ต้องต่อเหตุผลเอง) | 47#34
L4 127 | อะไรยับยั้งเอนไซม์ตับอ่อน → สไลด์: **trypsin** ยับยั้งกลับ (กรดไขมันทำให้ CCK หลั่ง = กระตุ้น) | 48#22
L4 99,102 | Colon บีบแรงดันอุจจาระจาก transverse ไป rectum หลังกิน → **mass movement** | 52#13
L4 86,127 | อาหารไขมัน → **CCK** → ถุงน้ำดีบีบ + ตับอ่อนหลั่งเอนไซม์ | 52#15 45#14 43#321
!L4 103 | อะไรทำให้ ileocecal sphincter คลาย → **กระเพาะยืด** (gastroileal reflex · สไลด์ไม่มีชื่อนี้) | 44#35
!L4 6,40 | ลำไส้ส่วนที่บีบตัวอ่อนเมื่อกระตุ้นเส้นประสาทภายนอก แต่ยืดแล้วบีบได้ → ปกติที่ **myenteric plexus** | 44#47
!L4 51 | Ileal brake ทำงานมาก (ไขมันถึง ileum → กระเพาะว่างช้า) → **dyspepsia** (สไลด์ไม่มีคำนี้) | 43#10
!L4 103 | อยากถ่ายแต่ถ่ายไม่ออก ส่วนที่เสีย → **spinal cord** (defecation reflex · สไลด์ไม่มี) | 43#140
!L4 114 | Secretory diarrhea: เพิ่ม transporter ตัวไหนลดการขาดน้ำ → **Na⁺/K⁺ ATPase** (สไลด์ไม่มี) | 43#141
L4 127 | Cephalic phase กระตุ้นเอนไซม์ตับอ่อนด้วย → **ACh** (vagus) | 43#142
!L4 99 | การเคลื่อนไหวที่เร็วที่สุดของลำไส้เล็ก → เฉลยเดิม **mass movement** (ควรเป็น power propulsion · เฉลยไม่ตรงกับ AI) | 43#30
L4 104 | Colon บีบแบบ segmentation (haustra) มากขึ้น → **ดูดน้ำและเกลือแร่เพิ่ม** | 43#331
""",
("L5 ตับและน้ำดี (ไฟล์ L4,5,7,10 น.68–92)", 4, ""): """
L4 72,80 | เซลล์ตับที่จับกินเชื้อ → **Kupffer** | 49#18 52#76 44#32 43#134
L4 73 | เซลล์ที่สร้าง collagen ทำให้ตับเป็นพังผืด → **stellate (Ito) cell** ที่ถูกกระตุ้น | 50#30 47#16 46#30
L4 87 | ตัด terminal ileum → ดูดน้ำดีกลับน้อย → **สร้าง bile เพิ่ม** | 49#17 43#136
L4 87 + L23 15,16 | ตัด terminal ileum → น้ำดีลงลำไส้ใหญ่ → **น้ำในอุจจาระเพิ่ม** | 51#24 45#12
L4 87,88,143 | Cholestyramine จับน้ำดี → ตับเปลี่ยน **cholesterol เป็น bile acid เพิ่ม** | 50#29
L4 91 | UGT ลด → **unconjugated bilirubin สูง** | 49#16
L4 87,88,163 | ตัด terminal ileum → bile acid ดูดกลับไม่ได้ → ย่อยไขมันไม่ได้ → **steatorrhea** (52#37 เฉลยเดิมตอบ secondary bile acid เพิ่ม) | 52#30 52#37 46#25 44#40
!L4 74,165 | ตับเสียหน้าที่ → **ดูดซึม/เก็บ vitamin A ลด** (ต้องต่อเหตุผลเอง: น้ำดีน้อย → ไขมันและวิตามินละลายในไขมันดูดซึมไม่ได้) | 46#29
!L4 72,73 | Chylomicron remnant เข้าถึงผิว hepatocyte ผ่าน → **sinusoid** (มีรู) | 45#13
!L4 74 | ตัดตับ → ฮอร์โมนที่ตับทำลายไม่ได้จะ**สูง** (เฉลยเดิม progesterone / aldosterone · ไม่ตรงกับ AI) | 43#11 43#137
L4 82 | Bile acid ละลายน้ำดีที่สุด → **cholic acid** (trihydroxy · 3 OH) | 43#29 43#319
L4 90 | น้ำดีผ่านท่อแล้วมีอะไรเพิ่ม → **HCO₃⁻** (duct cell หลั่งน้ำ + HCO₃⁻) | 43#320
""",
("L10 ย่อยและดูดซึม (ไฟล์ L4,5,7,10 น.128–174)", 0, "ปีนี้ L10 อยู่ใน low-stake ไม่อยู่ใน MCQ วันพุธตาม spec → อ่านท้ายสุด"): """
L4 138 | ดูด glucose + galactose ไม่ได้ แต่ fructose ได้ → **SGLT1** · galactose เข้าพร้อม Na⁺ | 47#19 48#19 52#21 44#41 43#33
L4 140 | กินนม/ไอศกรีมแล้วท้องเสีย → **lactase ขาด** (brush border enzyme) | 49#23 47#36 43#230
L4 136,137 | ย่อยกิ่งของ amylopectin → **isomaltase** | 49#24
L4 146 | Enterokinase (brush border) เปลี่ยน trypsinogen → ขาดแล้ว **trypsin ลด** | 50#31 48#20 46#24 44#39 43#328
!L4 150 | Dipeptide เข้าพร้อม H⁺ → **PepT1** (สไลด์ไม่เขียนชื่อ) | 47#24 43#147
L4 160,162 | ไขมันสายยาว/phospholipid → chylomicron → น้ำเหลือง → thoracic duct (ไม่ผ่าน portal vein) | 48#21 47#31
!L4 160 | Glycerol ไม่อยู่ใน chylomicron → ดูดเข้าเส้นเลือดฝอยตรง | 47#25
L4 132 | ท้องเสีย ท้องอืดหลังกินข้าวสาลี → **gluten** (celiac) | 52#95
L4 112,135 | อืดหลังกินนม หมากฝรั่งไร้น้ำตาล น้ำผลไม้ → **คาร์บที่ดูดซึมไม่ได้/ไม่ดี** (lactose, sorbitol, fructose) → osmotic diarrhea | 52#96
L4 133,136 | ท้องเสียกับแป้ง แต่ไม่ท้องเสียกับนม/น้ำตาลทราย → เฉลยเดิม **villi surface** (AI: amylase ตับอ่อนลดจากเหล้า) | 46#22
!L4 150 | Hartnup (ขนส่ง neutral amino acid เสีย) ยังดูด phenylalanine ได้ทาง → **PepT1** (dipeptide) · สไลด์ไม่มีคำว่า Hartnup | 46#23 43#329
L4 112,113,132 | สาเหตุ osmotic diarrhea → สารที่ดูดซึมไม่ได้ เช่น **gluten sensitivity**, lactase ขาด | 46#31 44#38
L4 138 + L23 5 | ORS: Na⁺ ดูดซึมพร้อม glucose ทาง → **SGLT1** | 46#32
!L4 174 | กัน hypocalcemia → เพิ่ม **calbindin** (สไลด์เป็นรูปการดูดซึม Ca²⁺) | 46#34
L4 164,165 | Abetalipoproteinemia → ไม่มี chylomicron → ขาด **vitamin ละลายในไขมัน (E)** | 46#70
!L4 109 | NOD2 ผิดปกติ ส่วนแรกที่เสีย → **crypt of Lieberkühn** (Paneth cell · สไลด์มีแค่ส่วนประกอบของ crypt) | 44#19
!L4 136 + L23 5 | ท้องเสีย villi หลุด → ORS ที่มี sucrose ได้ผลน้อย เพราะ **sucrase (brush border) ลด** | 44#33
!L4 138 | ทารกดูด fructose ไม่ได้ → **GLUT5** (สไลด์เป็นรูป) · osmotic diarrhea จาก **fructose** | 43#145 43#327
!L4 112,113 | สาเหตุ osmotic diarrhea → เฉลยเดิม **ZES** (ZES เป็น secretory · ควรถามต่อ) | 43#31
L4 157,158 | ท่อน้ำดีอุดตัน → เสีย **micelle formation** | 43#330
!L4 174 | อะไรช่วยดูดซึม Ca²⁺ → **lactose** (สไลด์เป็นรูป) | 43#369
""",
("L1 Overview + ผนังหน้าท้อง", 6, ""): """
L1A 18 + L1B 62 | ปวดรอบสะดือ (ไส้ติ่งระยะแรก) → **T10** | 51#1
L1A 58 + L1B 17 | Cirrhosis + caput medusae → **paraumbilical vein** | 51#2 52#2
L1A 60 | น้ำเหลืองใต้สะดือ / อวัยวะเพศ → **superficial inguinal node** (เหนือสะดือ → axillary) | 51#4 48#6 44#3 43#102
L1A 22,23 | แทง right hypochondriac → **liver** · 1/3 นอกจาก ASIS ถึงสะดือ → **appendix** (McBurney) | 51#6 48#4 52#4 44#4
!L1A 22 | Transpyloric plane = L1 → **pylorus** (อวัยวะที่อยู่ระดับนี้ต้องจำเพิ่ม) | 50#1 47#12 43#302
!L1A 9,17 | Linea semilunaris ตัดชายโครงขวาที่ 9th costal cartilage → **fundus ของ gallbladder** (สไลด์มีแค่ตำแหน่งเส้น) | 50#5 49#4 48#5 47#8 52#1 46#5 43#105
L1A 25 | Medial umbilical fold → **obliterated umbilical artery** (median = urachus, falciform = umbilical vein) | 50#6 48#2 52#6 43#106 43#304
L1A 37 | Superficial inguinal ring → รูใน **aponeurosis ของ external oblique** | 48#1
L1A 27,47,53 | Hernia ที่ไปกับ spermatic cord → **indirect** (lateral ต่อ inferior epigastric a.) | 49#2 52#3
L1A 49 | Spermatic cord ในผู้หญิง → **round ligament of uterus** | 49#5 48#3 46#8
L1A 54,55 | ขอบล่างของ posterior rectus sheath → **arcuate line** · ชั้นที่ต้องเย็บ = aponeurosis ของ 3 oblique/transversus | 47#9 49#1
L1A 59 | เส้นเลือด/ประสาทวิ่งระหว่าง **internal oblique กับ transversus** | 47#3 45#2 43#103
!L1A 43 | Sit up และ forced inspiration → ข้อนี้เฉลยไม่แน่น (สไลด์: กล้ามเนื้อท้องช่วยหายใจ**ออก**แรง) | 51#10 47#4
L1A 68 | เยื่อระหว่างกระเพาะกับตับ → **lesser omentum** (hepatogastric lig.) | 48#8
!L1A 28 | ผ่าตัดไส้เลื่อนแล้วชาด้านหน้าถุงอัณฑะ แต่ cremasteric reflex ปกติ → **ilioinguinal n.** (สไลด์มีแค่ชื่อเส้นที่เลี้ยงผนังท้อง) | 52#7
L1A 44,54 | ก้อนเลือดผนังหน้าท้องหลังกระแทกท้อง**ส่วนบน** → **superior epigastric a.** (ใน rectus sheath ต่อกับ inferior epigastric) | 52#10
!L1A 68 | Pringle: บีบ hepatoduodenal lig. หน้า epiploic foramen · ผนังหลังของรู = **IVC** (สไลด์มีแค่ชื่อรู) | 52#8
L1A 43 | ไอ / หายใจออกแรง → **กล้ามเนื้อหน้าท้อง (rectus) + internal intercostal** | 46#1 43#305
L1A 41,47 | Deep inguinal ring = รูใน **fascia transversalis** | 46#3
!L1A 43 + L1B 56 | Sit up ใช้ → **psoas major** (งอสะโพก · สไลด์มีแค่ตำแหน่ง psoas) | 46#4 44#7
L1A 43 | กล้ามเนื้อหน้าท้อง**ไม่**ได้ใช้ตอน → **หายใจเข้า** (ใช้ตอนหายใจออกแรง เบ่ง อาเจียน) | 43#107
""",
("L1 อวัยวะในช่องท้อง + ผนังหลัง", 6, "เลขที่พิมพ์มุมสไลด์มากกว่าหน้า PDF อยู่ 1 หลัง น.10"): """
L1B 4 | IMA ออกที่ **L3** (celiac T12, SMA L1) | 47#2 45#1 43#104
L1B 6,8,9 | Celiac ขาด อะไรกระทบน้อยสุด → **pancreas** (ได้จาก SMA ด้วย) · gallbladder ← cystic ← hepatic proper | 51#9 47#1 46#2 46#9 44#10 43#110
L1B 8 | Splenic a. อยู่หลังกระเพาะ → แผลทะลุผนังหลังเลือดออก · ผูก splenic a. → **fundus** ขาดเลือด (short gastric) | 48#7 47#11
L1B 6,10 | SMA เลี้ยงอย่างเดียว → **ileum** · IMA ตัน → ได้จาก **middle colic** | 49#7 47#5 46#11 43#111 43#307
L1B 12,13,14 | Parasympathetic ของ descending colon/rectum → **S2–S4** (pelvic splanchnic) | 50#14 48#13 47#6
L1B 17,22 | Portal HT: อาเจียนเป็นเลือด → **esophageal + left gastric v.** · ถ่ายเป็นเลือด → **inferior rectal v.** | 49#6 48#9 50#10 43#112
L1B 47,50 | เลือดในช่องท้อง ผู้หญิง**ยืน** → **rectouterine pouch** | 50#11 44#11
!L1B 51 | ของเหลวในช่องท้อง **นอนหงาย** → **hepatorenal pouch (Morison)** (สไลด์มีแค่ subphrenic/gutter) | 51#3 47#7 52#5
L1B 62 | นิ่วถุงน้ำดี ปวดร้าวไป → **ไหล่ขวา** | 50#2
!L1B 25 + L1A 72 | SMA กดทับ duodenum → **ส่วนที่ 3** | 50#4
L1B 26,46 | ตัดด้านหลัง duodenum ส่วนที่ 2 → เสี่ยงโดนอวัยวะ retroperitoneal · โดนยากสุด = transverse colon | 49#3
!L1B 42 | กลั้นอุจจาระเองไม่ได้ (external sphincter = voluntary) → **pudendal nerve** (ชื่อเส้นไม่มีในสไลด์) | 49#8 48#25
!L1B 58 | รูหลอดอาหารที่กะบังลม → **T10** (สไลด์มีแค่รูป) | 47#10
!L1B 8,24 | แขนงของ gastroduodenal a. ตาม greater curvature → **right gastroepiploic a.** (ไม่มีชื่อในสไลด์) | 52#11
!L1B 18,63 | ผูก left renal v. → เลือดจาก left testis ไปทาง **lumbar v.** (สไลด์: right gonadal ลง IVC ตรง, left suprarenal ลง left renal v.) | 52#9 43#109
!L1B 12 | ผ่าตัดใกล้ IVC/หลอดอาหาร ระวัง autonomic ของกระเพาะเสีย → **vagus n.** (vagal trunk) | 52#12
L1B 63 | Superior suprarenal a. แยกจาก → **inferior phrenic a.** | 46#6
L1B 59 | เลือดเลี้ยง diaphragm: inferior phrenic, musculophrenic, pericardiacophrenic → **superior epigastric ไม่เลี้ยง** | 46#7
!L1B 7 | ท่อที่นำน้ำดีจากตับและถุงน้ำดีลง duodenum → **common bile duct** (โจทย์เขียน "ท่อน้ำเหลือง") | 46#10
!L1B 55,56 | ท่าในรูป / forced inspiration ใช้ → **quadratus lumborum** (ยึดซี่โครง 12 · สไลด์มีแค่ตำแหน่ง) | 45#3 45#45 43#108
!L1B 4 | อะไรอยู่ระดับ L4 → **aorta แยกเป็น common iliac** (สไลด์มีแค่ระดับ celiac/SMA/IMA) | 44#2
!L1B 62 | ปวดร้าวจากนิ่วในท่อน้ำดี → เฉลยเดิม **left lumbar** (สไลด์: ถุงน้ำดีร้าวไหล่ขวา · เฉลยไม่ตรงกับ AI) | 43#101
!L1B 14 | Greater splanchnic n. ร้าวไปลิ้นปี่ → **descending duodenum** (foregut · สไลด์มีแค่ greater splanchnic = foregut) | 43#301
!L1B 55,56 | ผ่าตัดไตจากด้านหน้า กระทบ → **renal fascia** (สไลด์ไม่มีคำนี้) | 43#303
L1B 21 | หลอดอาหารส่วนกลางมีมะเร็ง เส้นเลือดที่เลี้ยงส่วนบน → **inferior thyroid a.** | 43#306
""",
("L6 พยาธิวิทยา foregut", 6, ""): """
L6 5 | ทารกสำลัก ไอ เขียวตอนกินนม ปอดอักเสบ → **tracheoesophageal fistula** | 50#37 49#27 48#28 46#35 43#337
L6 12 | อายุ 3–6 สัปดาห์ อาเจียนพุ่ง **ไม่มีน้ำดี** → **pyloric stenosis** | 50#9 49#25 47#20 43#116
L6 14,17 | กลืนลำบากทั้งของแข็งและเหลว, myenteric plexus เสีย → **achalasia** | 50#12 50#24
!L6 14,17 | สาเหตุ achalasia → เฉลยเดิม GERD แต่สไลด์ว่า LES ไม่คลาย ช้อยส์ A (เสีย NO/VIP neuron) ถูกหลักกว่า | 50#38
L6 19 + L8A 45 | Cirrhosis/HBV + อาเจียนเป็นเลือดมาก → **esophageal varices** | 51#33 50#41 49#29 52#40 44#52
L6 21 | แสบร้อนอกหลังกิน ก้มแล้วแย่ลง → **GERD / reflux esophagitis** | 51#8 51#34 52#45
!L6 21 | Hiatal hernia แทรกซ้อนเป็น → **esophagitis** | 47#48 43#12 43#153 43#332
L6 23,24,27 | Intestinal metaplasia → **Barrett** → **adenocarcinoma** | 51#35 47#43 52#43 46#36 44#17 43#13 43#155 43#333
L6 18,29 | กลืนลำบาก + ผอม → **squamous cell CA** · เสี่ยง: บุหรี่ เหล้า (Mallory-Weiss ไม่ใช่) | 51#7 49#30 47#37
L6 37 | Curling ulcer → **burn** (Cushing = สมอง) | 47#44
L6 39,40,44 | *H. pylori* อยู่ **antrum** → ulcer, **adenocarcinoma** · รักษา = กำจัดเชื้อ | 47#39 49#61 47#41
L6 39,41 | Pernicious anemia → **intrinsic factor ลด** → ขาด B12 (51#37: *H. pylori* นาน → atrophic gastritis → B12) | 49#26 51#37 52#44
L6 43,44,45 | กิน NSAID/ยาชุด + ปวดท้อง อาเจียนเป็นเลือด → **gastric/peptic ulcer** | 49#28 48#26 47#89
L6 39,59 | MALT lymphoma → ***H. pylori*** | 48#27
L6 53 | Linitis plastica → กระเพาะแข็งหดจาก **diffuse adenocarcinoma** | 47#47 46#40 44#53 43#339
L6 36 | กิน NSAID นาน → ยับยั้ง COX → **prostaglandin ลด** → mucus/HCO₃⁻ ลด | 52#41
!L6 35,36 | คนท้องไตรมาสแรก คลื่นไส้ แน่นท้อง → เฉลยเดิม **acute gastritis** (สไลด์ไม่ได้พูดถึงการตั้งครรภ์) | 52#42
L6 52 | *H. pylori* ไม่รักษา → **gastric adenocarcinoma** | 45#16 43#156 43#334 43#338
!L6 21 | ผลของ hiatal hernia → เฉลยเดิม esophageal web (สไลด์: hiatal hernia → GERD · เฉลยไม่ตรงกับ AI) | 44#48
L6 37 | ไฟไหม้ + ถ่ายดำ → **acute gastritis** / Curling ulcer | 44#51 43#154 43#335
L6 44 | Gross แยก peptic ulcer จากมะเร็ง → ฐานแผลมี **hemorrhage, fibrin, fibrosis** ขอบเรียบ | 44#54 43#336
""",
("L16 แบคทีเรีย", 6, ""): """
L16 17,20 | A/E lesion + pedestal → **EPEC** (ถ้าไม่มี EPEC ในช้อยส์ → EHEC O157:H7) | 51#65 47#72 49#39 46#60
L16 16 | Traveler's diarrhea → **ETEC** | 50#65 52#73 52#74 43#197 43#350
L16 19 | เนื้อดิบ → ถ่ายเป็นเลือด, verotoxin, HUS → **EHEC O157:H7** · toxin = **Shiga toxin** | 50#69 50#73 49#40 48#53 52#75 44#115 43#347
L16 37,38 | HUS แต่ไม่มี EHEC ในช้อยส์ → ***Shigella*** | 50#68 48#56
L16 36,37 | ไข้ + ถ่ายเป็นเลือด + lactoferrin (+) → ***Shigella*** | 47#81
L16 44 | Secretory diarrhea → **cholera toxin** (cAMP) | 50#84 43#326
L16 49,52 | ไก่ดิบ, แท่งโค้ง, โตที่ **42 °C** → ***Campylobacter*** · แทรกซ้อน Guillain-Barré, Reiter | 51#70 48#55 52#70 46#59 43#195 43#349
L16 53 | *H. pylori* ทนกรดด้วย → **urease** | 50#67 48#54 52#77
L16 60,61 | ติดผ่านรก ทารกเยื่อหุ้มสมอง/สมองอักเสบ → ***Listeria*** | 48#52 47#83 52#69 44#107
L16 6,67 | Preformed toxin → ***S. aureus* (enterotoxin ทนร้อน), *B. cereus*** | 47#71 47#76 52#72 44#105 43#348
!L16 6 | *C. difficile* → pseudomembranous colitis หลังยาปฏิชีวนะ (รายละเอียดอยู่บล็อกอื่น) | 47#68
L16 38 | ไม่หมัก lactose + toxin ยับยั้งการสร้างโปรตีน (Shiga toxin) → ***S. dysenteriae*** | 52#78
L16 25 | ไก่ดิบ + ถ่ายเป็นเลือด + ไม่หมัก lactose + **H₂S** → ***Salmonella*** | 52#71
!L16 6 + L4 114 | ข้าวผัดค้าง → *B. cereus* → ลำไส้หลั่ง **Cl⁻** → ถ่ายเป็นน้ำ (L16 มีแค่ชื่อเชื้อ) | 52#50
L16 6 + L24B 31 | Colitis + ท้องเสียหลังยาปฏิชีวนะ → ***C. difficile*** | 46#58 44#63 43#169
!L16 6 | กินแป้งโรตีดิบแล้วอาหารเป็นพิษ → เฉลยเดิม ***Salmonella*** (ไข่ดิบ · เฉลยไม่ตรงกับ AI) | 46#61
L16 50 | Gram-negative แท่งโค้ง **gull wing** → ***Campylobacter jejuni*** | 46#75
L16 30,31 | เชื้อลำไส้ที่ทำให้ **bacteremia** → ***Salmonella*** (typhoid, septicemia) | 45#37
L16 5 | อาหารเป็นพิษแบบ **infection** (เชื้อเข้าไปแบ่งตัว) → ***Salmonella* Typhi** (ต่างจาก preformed toxin) | 44#110
L16 40 | ท้องเสียเป็นน้ำตลอด ไม่มีอาการอื่น → ***Vibrio cholerae*** | 44#111
L16 54 | โตได้ที่ **4 °C** (ตู้เย็น) → ***Yersinia enterocolitica*** | 43#26
L16 28,29 | คนงานฟาร์มไก่ ไข่ → ***Salmonella* Enteritidis** | 43#27
!L16 8 + L24B 25 | ท้องเสียหลังกินแกงไก่ หมัก lactose บน MacConkey → เฉลยเดิม ***E. coli*** (โจทย์จำมาไม่ครบ) | 43#196
L16 45,48 | ท้องเสียเป็นน้ำ มีไข้ (อาหารทะเล) → เฉลยเดิม ***V. parahaemolyticus*** (เฉลยไม่ตรงกับ AI) | 43#346
!L16 6 | ท้องเสียหลังกิน amoxicillin → **แบคทีเรียที่ไม่ก่อโรคโตเกิน** (เสียสมดุลเชื้อประจำถิ่น) | 43#344
""",
("L22 โภชนาการคลินิก", 6, ""): """
L22 9 | เด็กอ้วน + โรคหัวใจ เลี่ยง → **saturated fat** · ของว่างที่ดี → ผลไม้ โยเกิร์ต | 50#98 47#60 52#93
L22 10 | BMI คนเอเชีย: 70 กก. 170 ซม. = 24.2 → **overweight** | 51#94 50#99
L22 11 | วัดความเสี่ยง cardiometabolic → **รอบเอว** | 47#64
L22 13 | อดอาหาร: glycogenolysis → gluconeogenesis → **ketogenesis** | 48#72 47#40 49#53 52#26 45#40
L22 15,17,18 | เลี้ยงด้วยนมข้นหวาน + บวม + ตับโตไขมัน → **kwashiorkor** | 51#95
L22 19,20 | บาดเจ็บ/sepsis (stress) → **metabolic rate เพิ่ม, ดื้อ insulin** | 51#97 50#96
L22 22 | เด็กอ้วน + acanthosis → **เพิ่ม physical activity** | 51#98 48#71 52#91 43#215
!L22 21 | ฮอร์โมนหิว → **ghrelin** (อยู่ในรูป) | 47#65
!L21 22 | เด็กเข่าชนกัน (rickets) → **vitamin D / Ca–P ไม่สมดุล** | 47#61
L22 15 | เด็กผอมมาก น้ำตาลต่ำ ซึม → **glycogen สะสมน้อย** ตับสร้าง glucose ไม่ทัน | 46#74
!- | Nephrotic ต้องการโปรตีนคุณภาพสูง → **ไข่ขาว** (สไลด์ไม่มี) | 44#125
L22 9 | พ่อไขมันสูง เพิ่งทำบอลลูนหัวใจ ควรเปลี่ยนเป็น → **นมพร่องมันเนย** (ลดไขมันอิ่มตัว) | 43#212
!L22 10 | เด็กไตวาย บวม ท้องมาน ประเมินภาวะโภชนาการด้วย → เฉลยเดิม **weight for height** (บวมทำน้ำหนักเพี้ยน · เฉลยไม่ตรงกับ AI) | 43#213
L22 13 | อด 6 ชม. ใช้พลังงานจาก → **hepatic glycogen** ก่อน | 43#216
!L22 20 | กินโปรตีนครึ่งหนึ่งของที่แนะนำ → เฉลยเดิมเรื่องเกณฑ์ 2SD (เฉลยไม่ตรงกับ AI) | 43#380
L22 15,17 | บวม ผิวลอก moon face ผมสีจาง (kwashiorkor) → **albumin สร้างลด** | 43#381
L22 10,11 | 46 kg สูง 160 cm (BMI 18) → **ผอม** | 43#382
""",
("L11 พยาธิวิทยา midgut/hindgut", 4, ""): """
L11 3,4,72 | ทารกไม่ถ่าย colon มีอุจจาระค้าง → **Hirschsprung** (ไม่มี ganglion cell) | 50#7 47#49 43#312
L11 13 | Intestinal obstruction พบบ่อยสุดจาก → **adhesion** | 48#37 52#47
L11 13,14,20 | ท้องอืด ลมเต็มลำไส้เล็ก → เฉลยเดิม **volvulus** (สองข้อนี้เฉลยไม่แน่น) | 50#47 48#39
L11 21,22 | ไฟเบอร์ต่ำ กระเปาะหลายอันที่ sigmoid เยื่อปกติ → **diverticulosis** | 48#40 43#170 43#173
!L11 21 | Diverticulitis แทรกซ้อน → แตก → **peritonitis** (สไลด์ไม่ได้เขียน) | 50#48 49#59
!L11 35 | ท้องเสียเป็นๆ หายๆ + อุจจาระปนปัสสาวะ (fistula) → **Crohn** (สไลด์มีแค่ transmural/perforation) | 47#46
L11 37,38,50 | UC (ต่อเนื่องจาก rectum) → เสี่ยง **adenocarcinoma** | 50#50 49#34
L11 39,41 | รอยโรคก่อนมะเร็งลำไส้ → **tubular adenoma** | 48#36 46#41 45#21 43#168 43#343
L11 41,50 | มะเร็งลำไส้ใหญ่พบบ่อยสุด → **rectosigmoid** | 47#45
L11 61,62 | ไส้ติ่งอักเสบ → **ผ่าตัด** กันแตก/ฝี | 48#38
L11 65,66 | คนท้อง + ถ่ายเจ็บ เลือดแดงสด หายหลังคลอด → **hemorrhoid** | 51#45 50#49 52#46
!L4 13 | c-KIT (+) (GIST) → **interstitial cell of Cajal** (L11 ไม่มี · L4 บอกแค่ ICC = pacemaker) | 48#29
L11 29 | ปวดท้องขวาล่าง เป็นๆ หายๆ ตรวจไม่พบอะไร → **IBS** | 46#39 45#19 44#61
L11 31 | Ulcerative colitis เป็นที่ **rectum** เกือบทุกราย (Crohn → terminal ileum) | 46#42
L11 65,66,67 | ถ่ายมีเลือดติดกระดาษ (hemorrhoid) → คำแนะนำ เฉลยเดิม: **กินอาหารกากใย** (เฉลยไม่ตรงกับ AI) | 45#20
L11 58,59,60 | Prognosis หลังผ่าตัดมะเร็งลำไส้ → **TNM stage** (เฉลยเดิม tumor size ไม่ตรงกับ AI) | 45#22
L11 61 | สงสัยไส้ติ่งอักเสบ ส่งแล็บ → **CBC** (เม็ดเลือดขาวสูง) | 45#23
!L11 20 + L19 60 | ภาพลำไส้บิด → **sigmoid volvulus** (สไลด์ไม่มีภาพ X-ray ของโรค) | 45#44 44#78 43#364
L11 65,66,67 | Hemorrhoid เล็ก → เฉลยเดิม **ไม่ต้องทำอะไร** (เฉลยไม่ตรงกับ AI) | 44#62
L11 58,59 | ปัจจัยพยากรณ์มะเร็งลำไส้ใหญ่ที่สำคัญที่สุด → **depth of invasion (T)** | 43#18 43#172
!L11 58,60 | CEA ขึ้นอีกหลังผ่าตัด + เคมีบำบัด → **มะเร็งแพร่กระจาย** (สไลด์ไม่มี CEA) | 43#171
""",
("L12 วิเคราะห์น้ำในช่องท้อง", 4, "ออกซ้ำน้อยในข้อสอบเก่า แต่ spec ปีนี้ให้ 4 ข้อ → อ่าน น.27–33 ให้ครบ"): """
L12 10,29 | Exudate → **LDH สูง** โปรตีนสูง | 51#47
L12 11 | หัวใจวาย → ascites จาก **hydrostatic pressure เพิ่ม** | 51#48
L12 27,28 | SAAG = serum − ascites albumin · **≥ 1.1 + โปรตีนต่ำ = cirrhosis** (2.5 − 1.2 = 1.3) · **< 1.1 + โปรตีนต่ำ = nephrotic** | 51#49 51#50 52#97 52#98
L12 24,31 | Ascites SAAG < 1.1 โปรตีนสูง + ไข้ → TB peritonitis → **monocyte/lymphocyte เด่น** (ADA > 36–40) | 52#99
L12 29 | ปวดท้องร้าวไปหลัง + ascites → ตับอ่อนอักเสบ → **amylase สูง** | 52#100
""",
("L15 ไวรัส", 4, "หน้า = ไฟล์ L15_Viral Infection of GI.pdf (61 หน้า ฉบับใหม่ 19 ธ.ค. มีแค่ Hepatitis A, E ไม่มี HBV/HDV)"): """
L15R 10,11 | Polio อัมพาต → ไวรัสทำลาย **motor neuron** | 47#70
L15R 12 | เคยเป็น polio แล้วอ่อนแรงอีกตอนโต → **PPMA** = neuron ตายตาม**อายุ** | 51#60 50#64 52#67 46#56
L15R 14 | ข้อเสีย OPV (Sabin) → **กลับเป็น wild type** | 51#62 50#63 52#66 46#55 44#101
!L15R 14 | ได้ OPV แล้วติด polio → OPV ให้ IgA ในลำไส้ + IgG ในเลือด (สไลด์ไม่มีรายละเอียด) | 47#78
L15R 18,22 | Herpangina → **Coxsackie A** | 50#62 46#54
L15R 23,24 | มือเท้าปาก → **Coxsackie A16** (บ่อยสุด) / **EV71** (ขึ้น**สมอง**) | 51#61 50#61 48#59 52#65 46#57 44#102
L15R 36,37 | Rotavirus **NSP4 = enterotoxin** | 48#57 47#80 43#188 43#362
!L15R 43,46 | หอยนางรมดิบ → **Norovirus** (สไลด์ไม่ได้บอกอาหาร) | 47#67
L15R 55,57 | นักท่องเที่ยว + อาหารข้างทาง + ตัวเหลือง → **Hepatitis A** | 47#75
L15R 59,60 | **คนท้อง** + หมู + stillbirth → **Hepatitis E** | 51#63 52#68
!- | ต้องมี HBV ร่วม → **Hepatitis D** (ฉบับใหม่ไม่มี HDV) | 47#51 45#34
!- | HBV fulminant ในใคร → เฉลยไม่แน่น (AIDS หรือ transplant) (ฉบับใหม่ไม่มี HBV) | 48#58
!L15R 36,37 | Gene reassortment (จีโนมเป็นท่อน) → **Rotavirus** (สไลด์เป็นรูป) | 45#35
!- | Dane particle → **HBV** (ฉบับใหม่ไม่มี HBV) | 45#36
!- | HBV: มี **reverse transcriptase** · Dane particle · anti-HBs (+) = หายแล้ว (ฉบับใหม่ไม่มี HBV) | 44#99 44#100 44#104
!L15R 36,37 | โปรตีนที่เป็น hemagglutinin → เฉลยเดิม **VP4** (rotavirus · สไลด์เป็นรูป · เฉลยไม่ตรงกับ AI) | 44#103
!- | HBV serology: chronic = HBsAg (+) anti-HBc IgG (+) · window = HBsAg (−) anti-HBs (−) anti-HBc IgM (+) (ฉบับใหม่ไม่มี HBV) | 43#24 43#360
!- | ไวรัสที่ใช้สารพันธุกรรมต่างจากตัวอื่น → **adenovirus** (DNA · ฉบับใหม่ไม่มี) | 43#25 43#361
!- | รักษา HCV → **PEG-IFN α** (ฉบับใหม่ไม่มี) | 43#363
!L15R 55,57 | ไวรัสตับอักเสบที่มีวัคซีน (ในช้อยส์) → **HAV** (สไลด์เป็นรูป) | 43#340
!L15R 36,37 | Rotavirus ทำ brush border enzyme ลด → เฉลยเดิม **secretory diarrhea** (ควรเป็น osmotic · เฉลยไม่ตรงกับ AI) | 43#193
""",
("L19 X-ray / CT / US", 4, "สไลด์มีแต่ภาพ**ปกติ** ข้อสอบถามภาพ**ผิดปกติ** → ใช้สไลด์จำของปกติ แล้วดูภาพโรคเพิ่มเอง"): """
!L19 4,9,59 | ลำไส้เล็กโป่งกลางท้อง + air-fluid เป็นขั้นบันได → **small bowel obstruction** | 48#41 47#96
!L19 4,9,60 | ลำไส้ใหญ่โป่งขอบท้อง (haustra) + ลมใต้กะบังลม → **large bowel obstruction + perforation** | 50#78
!L19 4 | ลมใต้กะบังลม → **ทะลุ** (duodenum) | 47#98 52#53 52#54
!L19 54,55 | หลอดอาหารโป่ง ปลายเรียว → **achalasia** | 50#79 48#45 43#365
L19 54 | ตีบสั้นขรุขระ = **มะเร็ง** (CA esophagus, apple core = CA colon) · ตีบยาว = อักเสบ | 51#77 47#97
!L19 56 | กระเพาะเหนือกะบังลม → **hiatal hernia** | 50#80 52#51
!L19 60 | กระเปาะยื่นจาก colon → **diverticulosis** | 48#44
L19 67 | US ปกติ: ตับ = ไต · ตับ**ขาวกว่าไต** → **fatty liver** | 48#42 52#52
!L19 67,69 | US ผิวขรุขระ + portal vein โต + ม้ามโต → **cirrhosis + portal HT** | 48#43 47#99
!L19 3,4 | โจทย์เหลือแค่ "อ่าน X-ray" ไม่มีรูป | 51#75
!L19 10,21 | ลูกศรชี้อวัยวะในภาพ → **liver** (ต้องดูภาพ) | 45#43
!L19 4,60 | ภาพลำไส้เล็กโป่งหลายห่วง → **small bowel obstruction** (สไลด์มีแต่ภาพปกติ) | 43#345
""",
("L23 ยาท้องเสีย ท้องผูก กรด", 4, ""): """
L23 5,6 | ORS: เป้าหมาย → **แก้ขาดน้ำ** · **glucose** พา Na⁺ เข้าทาง SGLT1 | 48#62 47#87 47#95 44#74 43#218 43#325
L23 9,17 | IBS ท้องเสีย → **loperamide** | 51#85 50#86 48#63 52#83 45#26 44#71 43#222
L23 15,16 | ตัด ileum → bile salt diarrhea → **cholestyramine** | 49#47 47#86 52#82 44#73 43#219
L23 32 | Hepatic encephalopathy → **lactulose** | 51#83 50#87 46#68 45#27 43#372
L23 35,36 | GERD → **omeprazole** ยับยั้ง H⁺/K⁺ ATPase **ถาวร** · *H. pylori* → กำจัดเชื้อ + PPI | 51#80 47#85 49#48 52#80 46#28 45#25 43#374
L23 17,18 | IBS ปวดบิด → antispasmodic **dicyclomine** (antimuscarinic) | 52#85
L23 11 | ยาที่ทำให้ท้องอืด (bloating) → **loperamide** (เฉลยเดิม ไม่ตรงกับ AI) | 46#69
L23 18 | Loperamide ห้ามใช้ใน → **ถ่ายเป็นเลือด/บิด (*Shigella*)** (ยาต้านการบีบตัว) | 43#1
L23 7 | ยาดูดซับในท้องเสีย → **attapulgite** (kaolin, pectin) | 43#220
L23 8 | Traveler's diarrhea ป้องกัน/รักษา → **bismuth subsalicylate** | 43#311
""",
("L9 LFT", 3, ""): """
L9 13,16 | Indirect สูงอย่างเดียว (hemolytic) → urine **bilirubin (−) urobilinogen ↑** | 49#63 48#32
L9 15,16,22 | Direct สูง + ALP สูงมาก ซีด ปัสสาวะเข้ม → **อุดตัน** · urine **bilirubin (+) urobilinogen ↓** | 51#22 51#40 47#53 52#29
!L9 15 + L3 18 | ทารกเหลือง + อุจจาระขาว → **biliary atresia** | 50#8
L9 17 | Gilbert → **unconjugated สูง** อย่างอื่นปกติ (UGT1A1) | 50#27
L9 24,25,26,27 | ALT > AST สูงมาก (> 10 เท่า) → **acute/viral hepatitis** | 51#38 48#30 47#55 52#35 45#17
L9 26 | AST > ALT (≈ 2 เท่า) → **alcoholic hepatitis/cirrhosis** | 49#31 48#31 47#54 52#33
L9 26,32 | + **albumin ต่ำ** → เรื้อรัง/**cirrhosis** | 50#43 49#32 48#34 52#34 43#167
!L23 32 | ตับวายเฉียบพลัน + สับสน asterixis → **ammonia สูง** (L9 ไม่มี) | 48#33 43#318
L9 14,16 | DB สูง + urine bilirubin (+) urobilinogen (+) → **hepatocellular (viral hepatitis)** | 44#58
""",
("L8 พยาธิวิทยาตับ ทางเดินน้ำดี ตับอ่อน", 2, ""): """
L8A 26 | Ground-glass hepatocyte → **HBV** (HBsAg) | 47#14
L8A 27 | Chronic hepatitis จะเป็น cirrhosis → **bridging necrosis** | 47#18 45#18
L8A 45 + L1B 17 | Cirrhosis/portal HT → **caput medusae**, ม้ามโต ascites (right heart failure **ไม่ใช่**ผลแทรกซ้อน) | 48#35 47#50
L8A 55 | หญิงกินยาคุม + ก้อนแตก → **hepatic adenoma** | 50#45
L8A 57 | Cirrhosis + ผอม + AFP สูง → **HCC** | 47#38 43#164
L8A 62 | ก้อนตับในเด็กเล็ก → **hepatoblastoma** | 47#52
L8B 6 | เสี่ยงตับอ่อนอักเสบ → **alcohol**, นิ่ว | 49#33
L8A 60 | Tumor cell เรียง trabecular หนา > 2 เซลล์ + ไม่มี HBV → **HCC** | 46#37
L8A 40 | สาเหตุ cirrhosis (virus, เหล้า, ยา, biliary, hemochromatosis) → **TB ไม่ใช่** | 46#38
L8A 2 | โครงสร้างที่บอกการทำงานของตับ → **hepatic acinus** | 46#18
L8A 2 | Lobule ที่บอกการไหลของน้ำดีไป bile duct เดียว → **portal lobule** | 45#9
L8A 10,11,12 | กิน acetaminophen เกินขนาด → **massive necrosis** | 44#56 43#163
L8A 11 | ความดันต่ำ / ischemia → **centrilobular necrosis** | 44#57
L8A 41 | พยาธิสภาพของ cirrhosis → **fibrosis + regenerative nodule** | 43#16
L8A 63,64 | มะเร็งที่พบบ่อยสุดในอีสาน → **cholangiocarcinoma** (พยาธิใบไม้ตับ) | 43#17
!L8A 27 | บอกตับเสียหายรุนแรงสุด → เฉลยเดิม portal inflammation / portal fibrosis (สไลด์: grade + stage · เฉลยไม่ตรงกับ AI) | 43#162 43#341
L8B 17 | ปวดลิ้นปี่ น้ำหนักลด ตัวเหลือง → **pancreatic carcinoma** | 43#165
!L8A 45 + L12 13 | อะไร**ไม่ใช่**ผลของ portal hypertension จาก cirrhosis → **hepatic vein thrombosis** (Budd-Chiari เป็นสาเหตุ ไม่ใช่ผล) | 43#342
""",
("L3 พัฒนาการ", 2, "ข้อ TE fistula, pyloric stenosis, Hirschsprung ตอบจาก L6 น.5, 12 และ L11 น.3"): """
L3 4,7,8 | Esophagus มาจาก → **foregut สัปดาห์ที่ 4** | 47#23 45#4
L3 16,17 | Ventral bud ของ pancreas → **uncinate process** | 47#22 46#15
L3 18,20 | Hepatic diverticulum ส่วนล่าง → **gallbladder** | 47#21 46#14 44#15 43#309
L3 36 + L6 11 + L1A 76 | Meckel = เศษ **vitelline duct / yolk sac** (กฎเลข 2) ไม่ใช่ urachus | 49#57 48#10
L3 39 | ปัสสาวะไหลที่สะดือ → **patent urachus** (allantois) | 49#64
!- | เส้นใยบนตับ ต่อ IVC กับ left portal v. → เศษ **ductus venosus** (ligamentum venosum ไม่มีในสไลด์) | 52#22
L3 11,12 | กระเพาะหมุนรอบแกนยาว → เกิด **omental bursa (lesser sac)** | 46#12 45#5
!L3 25,27 | Proximal (cranial) limb ของ midgut → **jejunum** (สไลด์มีแค่การหมุนของ midgut) | 46#13
!L3 16,17 | Islet of Langerhans เกิดเดือนที่ → เฉลยเดิม **5 เดือน** (สไลด์มีแค่ pancreatic bud · เฉลยไม่ตรงกับ AI) | 45#6
L3 16,17 | ถุงยื่นจากผนัง duodenum แล้วกลายเป็นต่อม → **pancreas** (pancreatic bud) | 44#14
L3 4 | ส่วนท้ายของ foregut (ตับ ถุงน้ำดี ตับอ่อน duodenum ต้น) เลี้ยงโดย → **celiac trunk** | 43#3 43#115
!L3 24 | ตับเริ่มสร้างเม็ดเลือดสัปดาห์ที่ → **6** (สไลด์บอกแค่เป็น hematopoietic center) | 43#4 43#308
!L3 39 | Anorectal anomaly ที่พบบ่อยสุด → เฉลยเดิม **anal membrane ค้าง** (สไลด์มีแค่ anal membrane · เฉลยไม่ตรงกับ AI) | 43#5
""",
("L13 ยาแก้อาเจียน/prokinetic", 2, ""): """
L13 24,38 | เมารถ → **diphenhydramine / promethazine** (H1) | 51#78 47#91
L13 10,11,39 | เคมีบำบัด → **ondansetron** (5-HT₃) | 47#90 46#62 44#67 43#159
L13 14,16 | Dystonia/akathisia หลังยา → **metoclopramide** (D2) | 47#93 52#32 46#63 44#68 43#15 43#157
L13 18,41,56 | Prokinetic ที่ไม่ผ่าน BBB ไม่มี EPS → **domperidone** | 50#82 49#46 44#69
L13 41,44 | QT ยาว → **cisapride** | 48#64 43#158 43#376
L13 9,38 | คนท้องคลื่นไส้เล็กน้อย → **vitamin B6** (± doxylamine) | 52#31
L13 22,38,39 | Motion sickness → **scopolamine** (hyoscine, M1 antagonist) | 46#64
L13 10,11 | ยาแก้อาเจียนจากเคมีบำบัดที่ทำให้ **QT ยาว** → **dolasetron** (5-HT₃) | 45#24 43#378
L13 27,35 | อาเจียนจากเคมีบำบัด metoclopramide ไม่ได้ผล เพิ่ม → **dexamethasone** | 43#377
L13 24,38 | คนท้องเมารถ → **meclizine** (H1 ง่วงน้อย) | 43#375
L13 44,45 | กิน cisapride ร่วมกับยาไหนแล้วอันตราย (QT ยาว) → **roxithromycin** (macrolide ยับยั้ง CYP3A4) | 43#14
""",
("L14 พิษจากอาหาร", 2, "ออกเรื่องเดิมทุกปี อ่าน 5 หน้านี้คุ้มมาก"): """
L14 19,21 | ปลาปักเป้า ชารอบปาก → tetrodotoxin **ปิด Na⁺ channel** | 51#93 50#100 47#59 45#41
L14 26,27 | อาหารกระป๋องทำเอง อัมพาตบนลงล่าง → botulinum **ยับยั้งหลั่ง ACh** | 51#99 50#66 50#101 49#55 47#56 46#78
L14 5 | ไข่ขาวดิบ + ผื่น → **ovalbumin** | 49#54 47#57
L14 13,14 | มันสำปะหลังดิบ → **cyanide (HCN)** | 48#67 47#58
L14 36 | PKU ห้าม → **aspartame** | 48#66 45#42
!- | ลดการดูดซึม doxycycline → **นม** (Ca²⁺, ไม่มีในสไลด์) | 49#42
L14 4 | แพ้ไข่ขาว + atopic dermatitis → กลไก **IgE** | 46#76
L14 25 | Aflatoxin B1 พบใน → **ข้าวโพด**, ถั่วลิสง (เชื้อรา) | 46#77
""",
("L21 วิตามิน/แร่ธาตุ", 2, ""): """
L21 6 | Pyruvate → acetyl-CoA → **B1** | 47#62
L21 14 | กัน neural tube defect → **folate** (ผักใบเขียว) | 47#63
L21 15 | ตัดกระเพาะ / ไม่มี IF / ileum เสีย → **B12** · methyl-THF → THF ใช้ B12 | 50#92 50#95 47#32 47#42 52#25 43#133
L21 16 | เหล้า + จ้ำเลือด corkscrew hair → **vitamin C** | 49#62
L21 27 | ทารกเลือดออกที่สะดือ → **vitamin K** | 48#68 52#94
L21 16,27 | Antioxidant → สไลด์เขียนทั้ง **C และ K** (ช้อยส์มีทั้งคู่ C แน่นกว่า) | 48#70
L21 37 | คนท้อง: ferrous sulfate → **microcytic anemia** | 48#69 43#210
L21 22,31 | ปวดกระดูก ไม่โดนแดด Ca ต่ำ (osteomalacia) → **vitamin D** | 52#24 46#71
L21 11 | กินยาปฏิชีวนะ → ขาดวิตามินที่แบคทีเรียสร้าง → สไลด์เขียนไว้ที่ **B5** | 49#51
!L21 16 | Vitamin ช่วยดูดซึมเหล็ก → **vitamin C** (สไลด์ไม่ได้เขียนเรื่องเหล็ก) | 46#72
L21 12,13 | อด 24 ชม. น้ำตาลคงที่ (gluconeogenesis) → cofactor **B6 + biotin** | 46#73
!L21 16,17 | สังเคราะห์ catecholamine ใช้ → **vitamin C** (สไลด์มีแค่ hydroxylation) | 45#38
L21 16,17 | กินซีเรียลกับอะไรช่วยดูดเหล็ก → **น้ำส้ม** (vitamin C · citrus) | 45#39
L21 12 | Coenzyme ของ decarboxylation (สร้าง GABA, histamine) → **vitamin B6** | 44#121
L21 38 | เด็กไม่โต + ไม่เข้าวัยเจริญพันธุ์ → **ขาด zinc** | 44#122
L21 17 | ขาดเหล็กมากทำให้สร้าง collagen ไม่ได้ที่ขั้น → **hydroxylation ของ proline/lysine** | 43#28
L21 15 | สิ่งที่มีเอนไซม์สร้าง B12 → **แบคทีเรีย** | 43#208
L21 10 | Niacin: เป็นต้นตอ coenzyme ขนส่งอิเล็กตรอน (NAD) · ขาดแล้วเป็น **pellagra** | 43#209 43#371
!- | กินอะไรมากไปแล้วท้องเสีย อาเจียน → เฉลยเดิม **potassium** (เฉลยไม่ตรงกับ AI) | 43#211
!- | ซีด + basophilic stippling → **พิษตะกั่ว** (สไลด์ไม่มี) | 43#231
!L21 39 | ขาด copper กระทบใครมากสุด → **ทารก** (สไลด์มีแค่หน้าที่ของ copper) | 43#370
""",
("L24B เพาะเชื้ออุจจาระ", 2, ""): """
!L24B 25,27 | ไม่หมัก lactose + **H₂S** / XLD แดงจุดดำ → ***Salmonella*** (TSI, XLD ไม่มีในสไลด์) | 51#72 50#74 49#41 48#60
L24B 27 | ยืนยัน *Shigella* → slide agglutination (**serotyping**) | 51#71
L24B 31,32 | Pseudomembrane → *C. difficile* ส่ง**อุจจาระ ตรวจ toxin** | 49#43 52#92
L24B 25,27 | ขึ้นบน MacConkey แต่ไม่ขึ้นบน TCBS → ***E. coli*** (TCBS = Vibrio) | 43#192
L24A 27,28 | Reducing substance ในอุจจาระ → **carbohydrate malabsorption** | 43#207
""",
}
PAR = {"L17 พยาธิตัวกลม": 6, "L18A ใบไม้ + ตัวตืด": 2, "L18B โปรโตซัว": 2, "L20 ยา": 4, "L24A ตรวจอุจจาระ": 3}
NOTE24 = ""

sys.stdout.reconfigure(encoding="utf8")
# ไม่มี PDF ในเครื่อง (อยู่บน Drive) → ใช้ชื่อไฟล์และจำนวนหน้าจากแผนที่เดิม
old = json.load(open("../mcq_lecture_map.json", encoding="utf8"))
files = {d: (glob.glob(p + "*.pdf") or [old["files"][d]])[0] for d, p in DOC.items()}
pages = {d: len(fitz.open(f)) if os.path.exists(f) else old["pages"][d] for d, f in files.items()}
W = "../../../auditor/data/work/"
# รุ่นเก่า 43–46 (เพิ่ม 21 ธ.ค.): ไม่มีป้ายใน _analysis ใช้ทุกข้อที่ขึ้นเว็บ ยกเว้นเลขใน OLD (= histology L2 ไม่รวมเหมือนรุ่นใหม่)
OLD = {46: "16 17", 45: "7 8", 44: "20", 43: "2 117 122 123 124 125"}
FN = lambda c: "41-43" if c == 43 else c   # ชุดรวม 41–43 บนเว็บคือรุ่น 43
Q = {f"{c}#{q['number']}": q for c in (52, 51, 50, 49, 48, 47, *OLD) for q in json.load(open(W + f"gi_{FN(c)}_MCQ.json", encoding="utf8"))["questions"]}
src = open("_analysis_mcq_by_lecture.py", encoding="utf8").read(); ns = {"re": re}; exec(src[src.index("L={"):src.index("txt=lambda")], ns)
want = {f"{c}#{n}" for c in (52, 51, 50, 49, 48, 47) for n, l in ns["ex"](ns["L"][str(c)]).items()
        if l != "H" and f"{c}#{n}" in Q and not (c == 52 and Q[f"{c}#{n}"]["audit"].get("answer_status") == "skipped")}
want |= {i for i, q in Q.items() if int(i.split("#")[0]) in OLD and q["audit"].get("answer_status") != "skipped"
         and i.split("#")[1] not in OLD[int(i.split("#")[0])].split()}
CS = sorted({int(i.split("#")[0]) for i in want}); CR = f"{CS[0]}–{CS[-1]}"

secs = []   # (title, spec, note, [(weak, refs, clue, ids)])
for (t, n, note), body in MAP.items():
    rows = []
    for ln in body.strip().splitlines():
        a, clue, ids = [x.strip() for x in ln.split(" | ")]
        weak = a.startswith("!"); a = a.lstrip("!").strip()
        refs = [] if a == "-" else [(x.split()[0], [int(p) for p in x.split()[1].split(",")]) for x in a.split(" + ")]
        rows.append((weak, refs, clue, ids.split()))
    secs.append((t, n, note, rows))
# ส่วนพยาธิ: ตรวจและเขียนไว้แล้วใน lecture/_parasite_map.md
for ch in re.split(r"^### ", open("_parasite_map.md", encoding="utf8").read(), flags=re.M)[1:]:
    head = ch.split("\n")[0]; key = next(k for k in PAR if head.startswith(k)); d = key.split()[0]; rows = []
    for ln in ch.splitlines():
        m = re.match(r"\| ([^|]+) \| (.+) \| ([^|]+) \|$", ln)
        if not m or m[1].strip() in ("หน้า", "---"): continue
        ps = [int(x) for x in re.findall(r"\d+", m[1])]; weak = "⚠" in m[2]
        rows.append((weak, [(d, ps)] if ps else [], m[2].replace("⚠ ", ""), re.findall(r"\d\d#\d+", m[3])))
    secs.append((key, PAR[key], NOTE24, rows))

seen = collections.Counter(i for s in secs for r in s[3] for i in r[3]); bad = []
bad += [f"ซ้ำ {i}" for i, k in seen.items() if k > 1] + [f"ขาด {i}" for i in sorted(want - set(seen))] + [f"เกิน {i}" for i in sorted(set(seen) - want)]
bad += [f"หน้าเกิน {d} {p}" for s in secs for r in s[3] for d, ps in r[1] for p in ps if not 1 <= p <= pages[d]]
tot = sum(s[1] for s in secs)
if tot != 100: bad.append(f"spec รวม {tot} ≠ 100")
if bad: print("\n".join(bad)); sys.exit(1)

dis = lambda i: Q[i]["audit"].get("answer_status") == "source_disagree"
def label(refs, main):
    f = lambda d, ps: ("" if d == main else {"L15R": "15R"}.get(d, d) + " น.") + ", ".join(map(str, ps))
    return " + ".join(f(d, ps) for d, ps in refs) or "–"
secs.sort(key=lambda s: -s[1] if s[1] else 99)
nq = len(seen); weakq = sum(len(r[3]) for s in secs for r in s[3] if r[0])
used = {(d, p) for s in secs for r in s[3] for d, ps in r[1] for p in ps}
R = len({i.split('#')[0] for i in seen})
o = [f"# MCQ วันพุธ 23 ธ.ค.: ข้อสอบเก่าใช้ lecture หน้าไหนตอบ", "",
 f"**สรุป: {nq} ข้อ (รุ่น {CR}) ใช้สไลด์แค่ {len(used)} หน้า จาก {sum(pages.values()):,} หน้า** และ {nq - weakq} ข้อตอบได้จากสไลด์ตรงๆ", "",
 "วิธีใช้: อ่านจากบนลงล่าง (เรียงตามจำนวนข้อใน table of spec) → เปิดหน้าตามคอลัมน์แรก → ปิดฝั่งคำตอบแล้วนึกเอง → ทำข้อในคอลัมน์ขวา", "",
 "- เลขหน้า = หน้า PDF · `51#30` = รุ่น 51 ข้อ 30",
 f"- ⚠ = สไลด์มีไม่พอ ต้องจำเพิ่ม ({weakq} ข้อ) · `?` หลังเลขข้อ = เฉลยเดิมกับการตรวจของ AI ไม่ตรงกัน ({sum(dis(i) for i in seen)} ข้อ) อย่าเสียเวลานาน",
 "- ไม่รวม L2 กับข้อที่โจทย์ไม่ครบ (ผู้จำจำโจทย์ไม่ได้)",
 "- การจับคู่หน้าทำโดย AI จากข้อความในสไลด์ ถ้าเปิดแล้วไม่ตรงให้บอก", "",
 f"| Lecture | MCQ ปีนี้ | ข้อเก่า {len(CS)} รุ่น | หน้าที่ต้องเปิด |", "|---|---|---|---|"]
for t, n, note, rows in secs:
    o.append(f"| {t} | {n or '– (low-stake)'} | {sum(len(r[3]) for r in rows)} | {len({(d, p) for r in rows for d, ps in r[1] for p in ps})} |")
o.append(f"| **รวม** | **{tot}** | **{nq}** | **{len(used)}** (ไม่นับหน้าซ้ำ) |")
for t, n, note, rows in secs:
    main = collections.Counter(d for r in rows for d, _ in r[1][:1]).most_common(1)[0][0]
    o += ["", f"## {t} · {f'{n} ข้อ' if n else 'ไม่อยู่ใน MCQ วันพุธ'}"] + ([f"*{note}*"] if note else []) + ["", "| หน้า | คำใบ้ในโจทย์ → คำตอบ | ข้อ |", "|---|---|---|"]
    for weak, refs, clue, ids in rows:
        o.append(f"| {label(refs, main)} | {'⚠ ' if weak else ''}{clue} | {', '.join(i + ('?' if dis(i) else '') for i in ids)} |")
open("../MCQ-LECTURE-MAP.th.md", "w", encoding="utf8", newline="\n").write("\n".join(o) + "\n")
js = {"pages": pages, "files": files, "questions": {
    f"GI-{i.split('#')[0]}-MCQ-{int(i.split('#')[1]):03d}": {"refs": [{"lecture": d, "pages": ps} for d, ps in refs], "weak": weak}
    for s in secs for weak, refs, _, ids in s[3] for i in ids}}
json.dump(js, open("../mcq_lecture_map.json", "w", encoding="utf8", newline="\n"), ensure_ascii=False, indent=1)
print("ผ่าน:", nq, "ข้อ", len(used), "หน้า /", sum(pages.values()), "⚠", weakq, "ข้อ ? ", sum(dis(i) for i in seen), "spec", tot)
