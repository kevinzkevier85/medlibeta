"""What to read per lecture, for ../HIGH-YIELD.th.html (used by _build_high_yield.py).
Written from the repeated MCQ rows of MCQ-LECTURE-MAP.th.md + KF 43-52. Edit here, then rerun the builder.
READ[section] = [(topic, pages, [points])]
  section: L1A / L1B for the two L1 parts, else the lecture code (L4, L7, L5, L10 = pages of the L4,5,7,10 file)
  pages:   PDF pages of that lecture, comma separated; "+ L1B น.62" adds pages of another file; "" = none
  points:  **bold** = the answer exams ask for
"""

READ = {
"L4": [
 ("ไฟฟ้าของกล้ามเนื้อเรียบ", "11, 12, 13, 16", [
  "**slow wave** = คลื่นพื้นฐาน สร้างโดย **ICC** (interstitial cell of Cajal = pacemaker) กำหนดความถี่สูงสุดของการบีบ",
  "**spike potential** เกิดเมื่อ slow wave ขึ้นเกิน threshold → กล้ามเนื้อบีบ · spike ยิ่งถี่ ยิ่งบีบแรงและนาน",
  "กระตุ้น: ACh, substance P (depolarize) · ยับยั้ง: **NE/epinephrine → hyperpolarize**, NO, VIP",
  "ไม่มี ICC → ไม่มี slow wave (เส้นตรง = resting membrane potential)"]),
 ("ฮอร์โมนและเซลล์ที่สร้าง", "19, 59, 62, 63, 66", [
  "**gastrin** (G cell ที่ antrum) → กรด · vagus กระตุ้น G cell ผ่าน **GRP** (gastrin-releasing peptide)",
  "**somatostatin** (D cell) ยับยั้ง gastrin และกรด · *H. pylori* ทำลาย D cell → **gastrin สูง**",
  "**GIP** (glucose-dependent insulinotropic peptide, K cell) ← glucose ใน duodenum → กระตุ้น **insulin** (ข้อ OGTT)",
  "gastrin สูงเมื่อ: ZES (Zollinger-Ellison syndrome = เนื้องอกสร้าง gastrin), pernicious anemia (กรดลด), ไม่มี CCK-2 receptor (ไม่มี feedback)",
  "ZES → กรดมาก → duodenum เป็นกรด → **secretin สูง**"]),
 ("น้ำลาย", "25, 29, 30", [
  "สร้างที่ acinus เป็น isotonic → ท่อดูด Na⁺ Cl⁻ กลับ แต่น้ำตามไม่ได้ → **hypotonic**",
  "หลั่งเร็ว (กระตุ้นมาก) → ดูดกลับไม่ทัน → Na⁺ และ osmolality **สูงขึ้น** · หลั่งน้อยสุด osm ต่ำสุดตอน **นอนหลับ**",
  "parasympathetic → น้ำลายมาก · ยา anticholinergic (เช่น ยาจิตเวช) → **ปากแห้ง**"]),
 ("การกลืนและหลอดอาหาร", "35, 38, 39, 40", [
  "primary peristalsis เริ่มจากการกลืนที่ pharynx · **secondary peristalsis** = ตอบสนองต่อกรดไหลย้อน/อาหารค้าง (ออก 6 รุ่น)",
  "GERD เกิดจาก **LES tone ลด** · achalasia = LES ไม่คลาย เพราะ myenteric neuron เสีย → **NO ลด**"]),
 ("กระเพาะ: phase, การหลั่งกรด, การป้องกัน", "30, 45, 48, 51, 53, 62, 65, 67", [
  "**cephalic phase** = เห็น/คิดถึงอาหาร → vagus → น้ำลาย กรด เอนไซม์ออกก่อนกิน · ตัดด้วย **vagotomy**",
  "กินมื้อใหญ่แต่ความดันไม่ขึ้น → **receptive relaxation** · ไขมัน/โปรตีนใน duodenum ชะลอกระเพาะ → **enterogastric reflex**",
  "กรดสร้างมากสุดที่ **body** (oxyntic gland) · parietal cell ถูกกระตุ้นด้วย ACh + gastrin + histamine → H⁺/K⁺-ATPase · **PPI** กดได้ทุกทาง",
  "กระเพาะไม่ย่อยตัวเอง = mucus + HCO₃⁻ + prostaglandin · NSAIDs → **prostaglandin ลด** → ulcer"]),
],
"L7": [
 ("การเคลื่อนไหวของลำไส้เล็ก", "95, 96, 97, 98, 99", [
  "**MMC** (migrating motor complex) เกิดตอน**อดอาหาร** ฮอร์โมน = **motilin** · กวาดของค้าง (เหรียญ เม็ดผลไม้) · กินอาหาร → หยุด · ไม่มี MMC → **แบคทีเรียโตเกิน (SIBO)**",
  "**segmentation** = ผสมอาหาร → ดูดซึมดีที่สุด · **power propulsion** = เร็วที่สุด (ลำไส้ถูกระคายเคือง)",
  "KF ให้วาด MMC 3 phase: I เงียบ · II spike บางครั้ง · III บีบแรงถี่สุด"]),
 ("Reflex และลำไส้ใหญ่", "100, 102, 103, 104", [
  "กินแล้วอยากถ่าย → **gastrocolic** (กระเพาะยืด) / **duodenocolic** · ท้องอืด → **ileogastric** · กระเพาะยืด → ileocecal sphincter คลาย (gastroileal)",
  "**mass movement** = colon บีบแรงดันอุจจาระไป rectum หลังอาหาร · haustral segmentation มากขึ้น → ดูดน้ำเพิ่ม",
  "defecation reflex มีศูนย์ที่ไขสันหลัง sacral (pelvic nerve S2–S4) → บาดเจ็บสูงกว่านี้ยังถ่ายด้วย reflex ได้ แต่คุมเองไม่ได้"]),
 ("การหลั่งน้ำและท้องเสียแบบ secretory", "112, 114, 124", [
  "cholera toxin / ETEC → adenylyl cyclase → **cAMP ↑** → เปิด **CFTR** หลั่ง Cl⁻ → Na⁺ และน้ำตาม → ถ่ายเป็นน้ำ",
  "Na⁺/K⁺-ATPase ที่ฐานเซลล์เป็นตัวสร้างแรงขับ · ORS ใช้ glucose ดึง Na⁺ ผ่าน SGLT1 (ยังทำงานแม้ CFTR เปิด)"]),
 ("ตับอ่อนและ secretin / CCK", "86, 90, 124, 125, 126, 127", [
  "กรดเข้า duodenum (pH < 4.5) → S cell → **secretin** → duct cell หลั่ง **HCO₃⁻** ผ่าน CFTR (ออก 6 รุ่น)",
  "ไขมัน/โปรตีน → I cell → **CCK** → ถุงน้ำดีบีบ + sphincter of Oddi คลาย + acinar หลั่งเอนไซม์ · ปวด RUQ หลังกินมัน = CCK",
  "cephalic phase กระตุ้นเอนไซม์ตับอ่อนผ่าน **ACh** (vagus) · trypsin ยับยั้งการหลั่งกลับ (feedback)",
  "CFTR เสีย (cystic fibrosis) → HCO₃⁻ ออกไม่ได้ → น้ำตับอ่อน**เป็นกรด**เหนียว อุดท่อ → steatorrhea · ตับอ่อนเสีย → HCO₃⁻ น้อย → secretin สูง"]),
],
"L1A": [
 ("Regions, planes และอวัยวะที่อยู่ใต้", "9, 17, 22, 23", [
  "**linea semilunaris ตัดชายโครงขวาที่ 9th costal cartilage → fundus ของ gallbladder** (ออก 7 รุ่น)",
  "**transpyloric plane = L1 → pylorus** · right hypochondriac → liver · McBurney (1/3 จาก ASIS ไปสะดือ) → appendix"]),
 ("ปวดร้าว (referred pain)", "18 + L1B น.62", [
  "ปวดรอบสะดือ (ไส้ติ่งระยะแรก) = **T10** · นิ่วถุงน้ำดีร้าวไป**ไหล่ขวา**"]),
 ("ชั้นผนังหน้าท้องและ rectus sheath", "43, 44, 54, 55, 59", [
  "เส้นเลือด/ประสาทวิ่งระหว่าง **internal oblique กับ transversus abdominis**",
  "ขอบล่างของ posterior rectus sheath = **arcuate line** · superior epigastric a. (ท้องส่วนบน) ต่อกับ inferior epigastric a. ใน rectus sheath",
  "กล้ามเนื้อหน้าท้องใช้ตอน **หายใจออกแรง ไอ เบ่ง อาเจียน** — **ไม่ใช้ตอนหายใจเข้า**"]),
 ("ขาหนีบ (inguinal canal)", "27, 28, 37, 41, 47, 49, 53", [
  "superficial ring = รูใน **aponeurosis ของ external oblique** · deep ring = รูใน **fascia transversalis**",
  "hernia ไปกับ spermatic cord = **indirect** (อยู่ lateral ต่อ inferior epigastric a.) · ในผู้หญิง cord = **round ligament of uterus**",
  "ผ่าตัดไส้เลื่อนแล้วชาหน้าอัณฑะ แต่ cremasteric reflex ปกติ → **ilioinguinal n.**"]),
 ("รอยพับ เส้นเลือดดำ น้ำเหลือง", "25, 58, 60, 68", [
  "median umbilical fold = **urachus** · medial = **obliterated umbilical a.** · falciform lig. = umbilical v.",
  "cirrhosis + caput medusae → **paraumbilical v.** · น้ำเหลืองใต้สะดือ → **superficial inguinal node** (เหนือสะดือ → axillary)",
  "lesser omentum (hepatogastric lig.) · Pringle: บีบ hepatoduodenal lig. · ผนังหลังของ epiploic foramen = **IVC**"]),
],
"L1B": [
 ("ระดับแขนงของ aorta", "4, 58", [
  "celiac **T12** · SMA **L1** · IMA **L3** · aorta แยกเป็น common iliac **L4** · esophageal hiatus **T10**"]),
 ("เลือดเลี้ยงอวัยวะ", "6, 8, 9, 10, 24", [
  "celiac ขาด อวัยวะที่กระทบน้อยสุด = **pancreas** (ได้จาก SMA ด้วย) · cystic a. ← right hepatic ← hepatic proper",
  "splenic a. อยู่หลังกระเพาะ (แผลทะลุผนังหลัง → เลือดออก) · ผูก splenic a. → **fundus** ขาดเลือด (short gastric)",
  "SMA เลี้ยง **ileum** · IMA ตัน → ได้เลือดจาก **middle colic** · gastroduodenal a. → **right gastroepiploic a.**"]),
 ("Portal–systemic anastomosis", "17, 22", [
  "portal hypertension: อาเจียนเลือด → **esophageal + left gastric v.** · ถ่ายเลือด → **rectal v.** · caput medusae → paraumbilical v."]),
 ("ประสาทอัตโนมัติ", "12, 13, 14, 42", [
  "parasympathetic ของ descending colon/rectum = **S2–S4** (pelvic splanchnic) · ส่วนที่อยู่สูงกว่า = vagus",
  "greater splanchnic n. = foregut → ปวดลิ้นปี่ · external anal sphincter (voluntary) = **pudendal n.**"]),
 ("ช่องในเยื่อบุช่องท้อง", "25, 47, 50, 51", [
  "ผู้หญิง**ยืน** เลือดไปขังที่ **rectouterine pouch** · **นอนหงาย** → **hepatorenal pouch (Morison)**",
  "SMA กดทับ duodenum **ส่วนที่ 3** · duodenum ส่วนที่ 2 เป็น retroperitoneal"]),
 ("ผนังหลัง", "55, 56, 63", [
  "sit up / งอสะโพก → **psoas major** · forced inspiration ยึดซี่โครง 12 → **quadratus lumborum**",
  "left gonadal v. → left renal v. (right ลง IVC ตรง) · superior suprarenal a. ← **inferior phrenic a.**"]),
],
"L6": [
 ("หลอดอาหาร", "5, 14, 17, 18, 19, 21, 23, 24, 27, 29", [
  "ทารกสำลัก ไอ เขียวตอนกินนม → **tracheoesophageal fistula** → aspiration pneumonia (ออก 5 รุ่น + KF)",
  "กลืนลำบากทั้งของแข็งและเหลว → **achalasia** (myenteric plexus เสีย)",
  "GERD: แสบร้อนอกหลังกิน ก้มแล้วแย่ · hiatal hernia → esophagitis · **intestinal metaplasia = Barrett → adenocarcinoma** (ออก 6 รุ่น)",
  "กลืนลำบาก ผอม → **squamous cell CA** (เหล้า บุหรี่) · cirrhosis + อาเจียนเลือดมาก → **varices** · คนท้องอาเจียนแรงแล้วมีเลือด → **Mallory-Weiss tear**"]),
 ("กระเพาะในเด็ก", "12", [
  "อายุ 3–6 สัปดาห์ อาเจียนพุ่ง **ไม่มีน้ำดี** → **pyloric stenosis**"]),
 ("Gastritis", "35, 36, 37, 39, 40, 41", [
  "acute: NSAIDs, เหล้า, ไฟไหม้ (**Curling ulcer**), บาดเจ็บสมอง (**Cushing ulcer**)",
  "*H. pylori*: **antrum**, ใช้ **urease** ทนกรด, neutrophil + plasma cell → ulcer, adenocarcinoma, **MALT lymphoma**",
  "autoimmune: **body/fundus**, ต้าน parietal cell/intrinsic factor → B12 ต่ำ (**pernicious anemia**), **gastrin สูง**"]),
 ("Peptic ulcer", "43, 44", [
  "NSAIDs/ยาชุด + ปวดท้อง อาเจียนเลือด → peptic ulcer · NSAIDs ยับยั้ง COX → **prostaglandin ลด**",
  "gross ของ ulcer: ขอบเรียบ ฐานมี fibrin/fibrosis (มะเร็ง: ขอบนูนไม่เรียบ)"]),
 ("มะเร็งกระเพาะ", "52, 53, 59", [
  "*H. pylori* ไม่รักษา → **adenocarcinoma** · กระเพาะแข็งทั้งกระเพาะ (**linitis plastica**) → diffuse type, **signet ring cell**"]),
],
"L16": [
 ("E. coli 3 กลุ่มที่ออก", "16, 17, 19, 20", [
  "**ETEC** = traveler's diarrhea ถ่ายเป็นน้ำ · **EPEC** = A/E lesion + pedestal (เด็ก)",
  "**EHEC O157:H7** = เนื้อดิบ → ถ่ายเป็นเลือด, **Shiga toxin (verotoxin)**, HUS (ออก 6 รุ่น)"]),
 ("ถ่ายเป็นเลือด/บิด", "25, 30, 31, 36, 37, 38, 49, 50, 52, 54", [
  "***Shigella***: ไข้ + ถ่ายเลือด, lactoferrin (+), ไม่หมัก lactose, Shiga toxin ยับยั้งการสร้างโปรตีน (*S. dysenteriae*), HUS ได้",
  "***Salmonella***: ไก่ ไข่, **H₂S (+)**, ทำ bacteremia/typhoid ได้ (infection ไม่ใช่ toxin)",
  "***Campylobacter***: ไก่ดิบ, แท่งโค้ง gull wing, โตที่ **42 °C**, แทรกซ้อน **Guillain-Barré** (ออก 5 รุ่น)",
  "***Yersinia***: โตที่ **4 °C** (ตู้เย็น)"]),
 ("ถ่ายเป็นน้ำ / toxin สร้างไว้ก่อน", "6, 40, 44, 45, 67", [
  "***V. cholerae***: ถ่ายน้ำมาก ไม่มีไข้ (cAMP) · ***V. parahaemolyticus***: อาหารทะเล",
  "preformed toxin (อาการเร็ว): ***S. aureus*** (enterotoxin ทนร้อน), ***B. cereus*** (ข้าวผัดค้าง)"]),
 ("เชื้ออื่นที่ออก", "6, 53, 60, 61", [
  "*H. pylori* ทนกรดด้วย **urease** · ***Listeria***: ผ่านรก → ทารกเยื่อหุ้มสมองอักเสบ",
  "ท้องเสียหลังยาปฏิชีวนะ (ผู้สูงอายุ) → ***C. difficile*** (pseudomembranous colitis) ตรวจ toxin"]),
],
"L22": [
 ("ประเมินภาวะโภชนาการ", "10, 11", [
  "**BMI = น้ำหนัก (kg) ÷ ส่วนสูง (m)²** · เกณฑ์เอเชีย: < 18.5 ผอม · 18.5–22.9 ปกติ · 23–24.9 overweight · ≥ 25 อ้วน (KF ให้คำนวณเกือบทุกปี)",
  "ความเสี่ยง cardiometabolic → **รอบเอว** (หญิง ≥ 80 cm, ชาย ≥ 90 cm)"]),
 ("อดอาหาร", "13, 15", [
  "ลำดับ: **glycogenolysis (ตับ) → gluconeogenesis → ketogenesis** (ออก 5 รุ่น) · อด 6 ชม. ใช้ hepatic glycogen ก่อน",
  "เด็กผอมมาก glycogen สะสมน้อย → น้ำตาลต่ำ ซึม"]),
 ("ขาดสารอาหาร (PEM)", "15, 17, 18", [
  "**kwashiorkor** = ขาดโปรตีน: บวม ตับโตไขมัน ผิวลอก ผมสีจาง **albumin ต่ำ** (เลี้ยงด้วยนมข้นหวาน) · marasmus = ขาดพลังงาน ผอมแห้ง",
  "ร่างกายปรับตัวแบบ reductive adaptation → ลดการใช้พลังงาน ภูมิคุ้มกันลด"]),
 ("Stress metabolism", "19, 20", [
  "บาดเจ็บ sepsis มะเร็ง → **metabolic rate เพิ่ม + insulin resistance**"]),
 ("อ้วน", "9, 21, 22", [
  "ฮอร์โมนหิว = **ghrelin** · เด็กอ้วน + acanthosis nigricans (insulin resistance) → **เพิ่ม physical activity**",
  "โรคหัวใจ/ไขมันสูง → ลด **saturated fat** (นมพร่องมันเนย) · ภาวะแทรก: OSA, DM, HT, dyslipidemia"]),
],
"L17": [
 ("Ascaris", "9, 10, 11, 12", [
  "ติดจากกิน**ไข่ระยะติดต่อ** (ผักดิบ) · ไข่เปลือก albumin ขรุขระ เจริญในดิน",
  "ตัวอ่อนผ่านปอด → **Loeffler syndrome** (ออก 5 รุ่น) · ตัวแก่จับก้อน → ลำไส้อุดตัน · ไชท่อน้ำดี → ปวด RUQ ตัวเหลือง"]),
 ("Hookworm", "14, 15, 16, 17", [
  "ไชผิวหนัง (**เดินเท้าเปล่า**) → อยู่ลำไส้เล็ก ดูดเลือด → **ซีดขาดเหล็ก** + eosinophil · ไข่เปลือกบาง · ป้องกัน = ใส่รองเท้า",
  "พยาธิปากขอหมา/แมว → cutaneous larva migrans (คนเป็น accidental host)"]),
 ("Strongyloides", "19, 20, 23, 25, 26, 27", [
  "เจอ**ตัวอ่อน rhabditiform** ในอุจจาระ (genital primordium ใหญ่) · มี free-living cycle",
  "**autoinfection** → ภูมิต่ำ (HIV, steroid) เป็น hyperinfection · ยา ivermectin (แพ้ → albendazole)"]),
 ("Capillaria และ Trichinella", "28, 30, 32, 33, 37, 38", [
  "***Capillaria***: ปลาน้ำจืดดิบ → ท้องเสียหนัก malabsorption · ไข่จุกแบน 2 ข้าง · เจอทั้งไข่และตัวแก่ในอุจจาระ",
  "***Trichinella***: หมูดิบ → ท้องเสีย → ปวดกล้ามเนื้อ · วินิจฉัยด้วย **muscle biopsy**"]),
 ("Enterobius และ Trichuris", "39, 42, 43, 44, 46, 48", [
  "***Enterobius***: คันก้นกลางคืน · ตรวจด้วย **Scotch tape**",
  "***Trichuris***: เด็ก **rectal prolapse** · ไข่รูปมะนาว/ถังเบียร์ · ยา mebendazole"]),
],
"L5": [
 ("เซลล์ในตับ", "72, 73, 80", [
  "**Kupffer cell** = macrophage จับกินเชื้อ · **stellate (Ito) cell** เก็บ vitamin A ถูกกระตุ้น → สร้าง collagen → **fibrosis**",
  "sinusoid มีรู → chylomicron remnant เข้าถึง hepatocyte"]),
 ("น้ำดีและ enterohepatic circulation", "82, 87, 88, 90", [
  "bile acid สร้างจาก cholesterol · **cholic acid** (3 OH) ละลายน้ำดีสุด · duct cell เติม **HCO₃⁻**",
  "ดูดกลับที่ **terminal ileum** · ตัด ileum → bile acid หาย → ตับ**สร้างเพิ่ม** แต่ไม่พอ → **steatorrhea** + bile acid ไปลำไส้ใหญ่ → **ท้องเสีย**",
  "cholestyramine จับ bile acid → ตับดึง cholesterol มาสร้าง bile acid เพิ่ม"]),
 ("Bilirubin", "91", [
  "UGT (glucuronyl transferase) conjugate bilirubin · UGT ลด → **unconjugated สูง**",
  "แบคทีเรียลำไส้ใหญ่เปลี่ยนเป็น urobilinogen → ตัดลำไส้ใหญ่ → urobilinogen ลด"]),
 ("หน้าที่ตับ", "74", [
  "ตับวาย: **albumin ลด · ammonia สูง** (สร้าง urea ไม่ได้) · glucose ลด · ฮอร์โมนที่ตับทำลายจะสูง · ดูดซึมวิตามินละลายในไขมันลด"]),
],
"L11": [
 ("โรคแต่กำเนิดและลำไส้อุดตัน", "3, 4, 13, 14, 20", [
  "ทารกไม่ถ่าย colon มีอุจจาระค้าง → **Hirschsprung** (ไม่มี ganglion cell)",
  "ลำไส้อุดตันพบบ่อยสุดจาก **adhesion** · ลำไส้บิด → **sigmoid volvulus**"]),
 ("Diverticular disease", "21, 22", [
  "ไฟเบอร์ต่ำ กระเปาะหลายอันที่ sigmoid → **diverticulosis** · diverticulitis แตก → **peritonitis**"]),
 ("IBD และ IBS", "29, 31, 35, 37, 38", [
  "**Crohn**: terminal ileum, เป็นหย่อม, ทะลุทุกชั้น → **fistula**",
  "**UC**: เริ่มที่ **rectum** ลามต่อเนื่อง, เยื่อบุ → เสี่ยง **adenocarcinoma**",
  "**IBS**: ปวดท้องเป็นๆ หายๆ ตรวจไม่พบความผิดปกติ"]),
 ("Polyp และมะเร็งลำไส้ใหญ่", "39, 41, 50, 58, 59, 60", [
  "รอยโรคก่อนมะเร็ง = **tubular adenoma** (ออก 5 รุ่น) · **FAP**: ติ่งเนื้อนับไม่ถ้วน, ยีน **APC 5q21**, autosomal dominant → ตัดลำไส้ใหญ่ (KF 4 รุ่น)",
  "พบบ่อยสุดที่ **rectosigmoid** · พยากรณ์โรค = **TNM / ความลึก (T)** · CEA ขึ้นหลังรักษา = กลับเป็นซ้ำ/แพร่กระจาย"]),
 ("ไส้ติ่งและริดสีดวง", "61, 62, 65, 66", [
  "ไส้ติ่งอักเสบ: CBC (WBC สูง) → **ผ่าตัด** · คนท้อง ถ่ายเจ็บ เลือดแดงสด → **hemorrhoid**"]),
],
"L12": [
 ("SAAG (serum-ascites albumin gradient)", "27, 28", [
  "**SAAG = albumin ในเลือด − albumin ในน้ำท้อง** · ≥ 1.1 = มี portal hypertension · < 1.1 = ไม่ใช่",
  "SAAG ≥ 1.1 + โปรตีนต่ำ → **cirrhosis** · SAAG ≥ 1.1 + โปรตีนสูง → หัวใจวาย",
  "SAAG < 1.1 + โปรตีนต่ำ → **nephrotic** · SAAG < 1.1 + โปรตีนสูง → TB, มะเร็ง, ตับอ่อนอักเสบ",
  "ฝึกคำนวณ เช่น 2.5 − 1.2 = 1.3 → portal hypertension (ออกรุ่น 51, 52 ทั้งคู่)"]),
 ("สาเหตุและการแปลผลน้ำ", "10, 11, 24, 29, 31", [
  "หัวใจวาย → **hydrostatic pressure เพิ่ม** · exudate → **LDH และโปรตีนสูง**",
  "TB peritonitis → **lymphocyte/monocyte เด่น**, ADA > 36–40 · ปวดร้าวไปหลัง → ตับอ่อนอักเสบ → **amylase สูง**"]),
],
"L15": [
 ("Enterovirus", "10, 11, 12, 14, 18, 22, 23, 24", [
  "polio ทำลาย **motor neuron** · เคยเป็น polio แล้วอ่อนแรงอีกตอนโต → **PPMA** (neuron ตายตามอายุ)",
  "ข้อเสีย OPV (Sabin) → **กลับเป็น wild type** (ออก 5 รุ่น) · OPV ให้ IgA ในลำไส้",
  "herpangina → **Coxsackie A** · Bornholm → Coxsackie B · มือเท้าปาก → **CA16** (บ่อยสุด) / **EV71** (ขึ้นสมอง) (ออก 6 รุ่น)"]),
 ("ไวรัสท้องเสีย", "36, 37, 43, 46", [
  "**rotavirus**: จีโนมเป็นท่อน → reassortment · **NSP4 = enterotoxin**",
  "**norovirus**: หอยนางรมดิบ, traveler's diarrhea · **astrovirus**: รูปดาว"]),
 ("Hepatitis A, E", "55, 57, 59, 60", [
  "**HAV**: นักท่องเที่ยว อาหารข้างทาง มีวัคซีน · **HEV**: **หมู คนท้อง** (stillbirth)"]),
 ("HBV, HDV (สไลด์ฉบับใหม่ไม่มี แต่ข้อสอบเก่าถาม)", "", [
  "HBV = **DNA** มี reverse transcriptase, Dane particle · **HBsAg + anti-HBc IgG = chronic** · anti-HBs = หาย/วัคซีน · window = anti-HBc IgM อย่างเดียว",
  "**HDV** = defective ต้องมี HBV ร่วม"]),
],
"L19": [
 ("Plain film ท้อง", "4, 9, 59, 60", [
  "ลำไส้เล็กโป่งกลางท้อง + air-fluid level เป็นขั้นบันได → **small bowel obstruction**",
  "ลำไส้ใหญ่โป่งรอบนอก (เห็น haustra) → large bowel obstruction · **ลมใต้กะบังลม = ทะลุ**"]),
 ("Barium study", "54, 55, 56, 60", [
  "หลอดอาหารโป่ง ปลายเรียว → **achalasia** · ตีบสั้นขรุขระ = **มะเร็ง** (apple core) · ตีบยาวเรียบ = อักเสบ",
  "กระเพาะอยู่เหนือกะบังลม → **hiatal hernia** · กระเปาะยื่นจาก colon → diverticulosis"]),
 ("Ultrasound ตับ", "67, 69", [
  "ปกติตับ ≈ ไต · ตับ**ขาวกว่าไต** → **fatty liver** · ผิวขรุขระ + portal v. โต + ม้ามโต → **cirrhosis + portal HT**",
  "สไลด์มีแต่ภาพปกติ ต้องดูภาพโรคเพิ่มเอง"]),
],
"L23": [
 ("ORS (oral rehydration solution)", "5, 6", [
  "เป้าหมาย = **แก้ขาดน้ำ** · NaCl, KCl แทนที่ที่เสีย · **glucose ดึง Na⁺ (และน้ำ) ผ่าน SGLT1** · citrate/HCO₃⁻ แก้ acidosis (KF ทุกปี)"]),
 ("ยาท้องเสีย / IBS", "7, 8, 9, 11, 17, 18", [
  "**loperamide** = μ-opioid agonist ไม่เข้าสมอง → IBS ท้องเสีย (ออก 7 รุ่น) · **ห้ามใช้ในถ่ายเป็นเลือด/บิด** · diphenoxylate ผสม atropine",
  "attapulgite/kaolin = ดูดซับ · **bismuth subsalicylate** = traveler's diarrhea · **dicyclomine** = antimuscarinic แก้ปวดบิด · clonidine = α₂ agonist"]),
 ("Bile acid และ hepatic encephalopathy", "15, 16, 32", [
  "ตัด ileum → bile salt diarrhea → **cholestyramine** (ออก 5 รุ่น)",
  "hepatic encephalopathy → **lactulose** (ลด ammonia) (ออก 5 รุ่น)"]),
 ("ยาลดกรด", "35, 36", [
  "**omeprazole (PPI)** ยับยั้ง H⁺/K⁺-ATPase **แบบถาวร** → GERD (ออก 7 รุ่น) · *H. pylori* → ยาฆ่าเชื้อ + PPI"]),
],
"L20": [
 ("Benzimidazole (albendazole, mebendazole)", "8, 9, 10", [
  "จับ **β-tubulin** → ยับยั้ง microtubule · ใช้กับพยาธิตัวกลมส่วนใหญ่ · ห้ามในหญิงตั้งครรภ์",
  "cutaneous larva migrans, neurocysticercosis (+ steroid), Trichuris → albendazole/mebendazole"]),
 ("Ivermectin, pyrantel, praziquantel, DEC", "11, 12, 14, 16", [
  "**ivermectin**: เปิด glutamate-gated Cl⁻ channel → Strongyloides · ผลข้างเคียง Mazzotti = **คัน ผื่น**",
  "**pyrantel pamoate**: neuromuscular block → พยาธิอัมพาต (pinworm)",
  "**praziquantel**: Ca²⁺ เข้าเซลล์ → พยาธิเกร็ง → **พยาธิใบไม้ตับ, ตัวตืด**",
  "**DEC (diethylcarbamazine)**: เท้าช้าง hydrocele (ออก 4 รุ่น)"]),
 ("ยาโปรโตซัว", "23, 27, 30", [
  "**metronidazole** ทำลาย DNA → amoeba, Giardia, Trichomonas · **ห้ามดื่มเหล้า** · Giardia กินครั้งเดียว → **tinidazole**",
  "amebic colitis: metronidazole แล้วต่อด้วย **paromomycin** · Leishmania → amphotericin B"]),
],
"L9": [
 ("Bilirubin แยกชนิดดีซ่าน", "13, 14, 15, 16, 17", [
  "**unconjugated (indirect) สูง** (hemolysis, Gilbert) → urine bilirubin **(−)** urobilinogen **↑**",
  "**conjugated (direct) สูง + ALP สูง** (อุดตัน) → urine bilirubin **(+)** urobilinogen **↓** อุจจาระซีด",
  "hepatocellular → urine bilirubin (+) urobilinogen (+) · Gilbert = unconjugated สูงอย่างเดียว (UGT1A1)",
  "ทารกเหลือง + อุจจาระขาว → **biliary atresia**"]),
 ("Enzyme pattern", "22, 24, 25, 26, 27", [
  "**ALT > AST สูงมาก (> 10 เท่า) → acute/viral hepatitis** (ออก 5 รุ่น) · **AST : ALT ≈ 2 → เหล้า**",
  "ALT > 3 เท่าและ ALP < 2 เท่า → hepatocellular · ALP > 2 เท่า → cholestasis · **GGT** ยืนยันว่า ALP มาจากตับ (KF ทุกปี)"]),
 ("Synthetic function", "26, 32", [
  "**albumin ต่ำ** → โรคเรื้อรัง/cirrhosis (ออก 5 รุ่น) · ตับวาย + สับสน asterixis → **ammonia สูง**"]),
],
"L24A": [
 ("FOBT (fecal occult blood test)", "30, 32", [
  "guaiac FOBT: **เนื้อแดง → บวกลวง** · **vitamin C → ลบลวง** (หยุด ≥ 3 วัน) · iFOBT จับ **globin ของ hemoglobin คน**"]),
 ("ตรวจอุจจาระอื่น", "27, 28", [
  "reducing substance ในอุจจาระ → **carbohydrate malabsorption** · หาโปรโตซัวต้องใช้อุจจาระ**สด** ส่งเร็ว"]),
],
"L8": [
 ("โครงสร้างตับ", "2", [
  "**hepatic acinus** = บอกการทำงาน (zone) · **portal lobule** = บอกการไหลของน้ำดี · classic lobule = รอบ central vein"]),
 ("รูปแบบ necrosis", "10, 11, 12, 26, 27", [
  "acetaminophen เกินขนาด → **massive necrosis** · ความดันต่ำ/ischemia → **centrilobular necrosis**",
  "**bridging necrosis** → จะเป็น cirrhosis · **ground-glass hepatocyte = HBV**"]),
 ("Cirrhosis และ portal hypertension", "40, 41, 45", [
  "สาเหตุ: ไวรัส เหล้า ยา biliary hemochromatosis (**TB ไม่ใช่**) · พยาธิ = **fibrosis + regenerative nodule**",
  "ผล: varices, caput medusae, ม้ามโต, ascites (**right heart failure และ Budd-Chiari ไม่ใช่ผล**)"]),
 ("เนื้องอกตับ", "55, 57, 60, 62, 63, 64", [
  "หญิงกินยาคุม ก้อนแตก → **hepatic adenoma** · cirrhosis + AFP สูง → **HCC** (trabecular หนา > 2 เซลล์)",
  "เด็กเล็ก → **hepatoblastoma** · อีสาน พยาธิใบไม้ตับ → **cholangiocarcinoma**"]),
 ("ตับอ่อน", "L8B น.6, 17", [
  "ตับอ่อนอักเสบ ← **เหล้า, นิ่ว** · ปวดลิ้นปี่ น้ำหนักลด ตัวเหลือง → **pancreatic carcinoma**"]),
],
"L3": [
 ("Foregut", "4, 7, 8, 11, 12", [
  "หลอดอาหารมาจาก foregut **สัปดาห์ที่ 4** · foregut ส่วนท้ายเลี้ยงโดย **celiac trunk** · กระเพาะหมุน → เกิด **lesser sac**"]),
 ("ตับ ถุงน้ำดี ตับอ่อน", "16, 17, 18, 20, 24", [
  "hepatic diverticulum ส่วนล่าง → **gallbladder** (ออก 4 รุ่น) · ventral pancreatic bud → **uncinate process**",
  "ตับเริ่มสร้างเม็ดเลือดสัปดาห์ที่ 6"]),
 ("Midgut และเศษตัวอ่อน", "25, 27, 36, 39", [
  "**Meckel** = เศษ **vitelline duct** (กฎเลข 2) · ปัสสาวะไหลที่สะดือ → **patent urachus** · ligamentum venosum = เศษ ductus venosus",
  "โรคแต่กำเนิดที่ออกบ่อย (TE fistula, pyloric stenosis, Hirschsprung) อ่านที่ L6 น.5, 12 และ L11 น.3"]),
],
"L13": [
 ("เลือกยาตามสาเหตุ", "9, 10, 11, 22, 24, 27, 35, 38, 39", [
  "เคมีบำบัด → **ondansetron (5-HT₃)** ± dexamethasone · aprepitant (NK₁) · dolasetron → QT ยาว",
  "เมารถ → **H₁** (diphenhydramine, promethazine, meclizine) หรือ **scopolamine (M₁)**",
  "คนท้องคลื่นไส้ → **vitamin B₆** ± doxylamine"]),
 ("D₂ antagonist และ prokinetic", "14, 16, 18, 41, 44, 45, 56", [
  "**metoclopramide** = D₂ antagonist เข้าสมอง → **dystonia, akathisia (EPS)** (ออก 5 รุ่น)",
  "**domperidone** ไม่ผ่าน BBB → ไม่มี EPS · **cisapride** → QT ยาว (อันตรายเมื่อใช้กับ macrolide ที่ยับยั้ง CYP3A4)",
  "KF ตารางกลไกยา: D₂, 5-HT₃, H₁, M₁, NK₁, CB₁ (dronabinol), B₆ (สร้าง GABA)"]),
],
"L14": [
 ("สารพิษที่ออกทุกปี", "4, 5, 13, 14, 19, 21, 25, 26, 27, 36", [
  "ปลาปักเป้า ชารอบปาก → tetrodotoxin **ปิด Na⁺ channel** · อาหารกระป๋อง อัมพาตบนลงล่าง → botulinum **ยับยั้งการหลั่ง ACh** (ออก 5 รุ่น)",
  "มันสำปะหลังดิบ → **cyanide** · aflatoxin B1 → **ข้าวโพด ถั่วลิสง**",
  "แพ้ไข่ขาว → **ovalbumin** (IgE) · PKU ห้าม **aspartame**"]),
],
"L21": [
 ("Vitamin B", "6, 10, 11, 12, 14, 15", [
  "B1 → pyruvate → acetyl-CoA · niacin (B3) → NAD, ขาด = **pellagra** · B6 → decarboxylation (GABA, histamine)",
  "biotin = carboxylase (ไข่ขาวดิบมี avidin จับ biotin) · B2 = FAD (ปากแตก ลิ้นแดง) · folate → กัน neural tube defect",
  "**B12**: ขาดเมื่อตัดกระเพาะ / ไม่มี intrinsic factor / ileum เสีย (ออก 6 รุ่น) · แบคทีเรียเป็นผู้สร้าง B12"]),
 ("Vitamin C", "16, 17", [
  "เหล้า + จ้ำเลือด ผม corkscrew → **vitamin C** · hydroxylation ของ proline/lysine (collagen) · ช่วยดูดซึมเหล็ก (น้ำส้ม)"]),
 ("วิตามินละลายในไขมัน", "22, 27, 31", [
  "ปวดกระดูก ไม่โดนแดด Ca ต่ำ → **vitamin D** (ผิวหนัง → ตับ → ไต) · ทารกเลือดออกที่สะดือ → **vitamin K**"]),
 ("แร่ธาตุ", "37, 38, 39", [
  "เหล็ก → microcytic anemia · **zinc** ขาด → ไม่โต ไม่เข้าวัยเจริญพันธุ์ · copper ขาดกระทบทารกมากสุด"]),
],
"L24B": [
 ("อาหารเลี้ยงเชื้อ", "25, 27", [
  "MacConkey: หมัก lactose (สีชมพู) = *E. coli* · ไม่หมัก = *Salmonella*, *Shigella*",
  "*Salmonella*: **H₂S (+)** (XLD แดงจุดดำ) · ยืนยัน *Shigella* → slide agglutination (**serotyping**)",
  "TCBS: ***V. cholerae* = เหลือง**, *V. parahaemolyticus* = เขียว · ส่งตัวอย่างใน **Cary-Blair** (KF ทุกปี)"]),
 ("C. difficile", "31, 32", [
  "pseudomembrane → ส่ง**อุจจาระตรวจ toxin** (EIA, PCR) ไม่ใช่เพาะเชื้อธรรมดา"]),
],
"L18A": [
 ("พยาธิใบไม้ (trematode)", "2, 10, 24, 30, 34, 35", [
  "***Opisthorchis viverrini***: ปลาดิบ (ก้อยปลา) อีสาน → **cholangiocarcinoma** · ยา praziquantel (KF ดูภาพไข่)",
  "***Fasciolopsis buski***: ผักบุ้ง/พืชน้ำดิบ (ออก 5 รุ่น) · ***Paragonimus***: ปู → ปอด"]),
 ("พยาธิตัวตืด (cestode)", "36, 43, 49, 52, 54, 56, 58, 59, 69, 72, 73", [
  "***T. solium***: หมู, scolex มี rostellum + hook · **กินไข่ → cysticercosis** (ชัก cyst ในสมอง) → อุจจาระที่อันตรายที่สุด",
  "***T. saginata***: เนื้อวัวดิบ → praziquantel · ***D. latum***: ปลา → แย่ง B12 → macrocytic anemia",
  "***Dipylidium***: คนเลี้ยงหมา · ***Echinococcus***: กินไข่ → hydatid cyst (อุจจาระไม่เจอ) · ***H. nana***: autoinfection"]),
],
"L18B": [
 ("Amoeba", "12, 16, 17, 21, 42", [
  "***E. histolytica***: มูกเลือด, trophozoite กินเม็ดเลือดแดง (ออก 6 รุ่น) · ไปนอกลำไส้บ่อยสุด = **ตับ** (liver abscess)",
  "รักษา metronidazole แล้วต่อ **paromomycin** · ***Balantidium***: ติดจากหมู"]),
 ("Giardia", "32, 33, 34, 36, 37", [
  "รูปลูกแพร์ 2 นิวเคลียส, falling-leaf, อุจจาระมันเหม็น · ตรวจอุจจาระ 2–3 ครั้ง ห่างกัน 1–2 วัน"]),
 ("โปรโตซัวอื่น", "50, 53, 55", [
  "ภูมิต่ำ + ถ่ายเป็นน้ำ + **acid-fast** → ***Cryptosporidium*** (ออก 6 รุ่น) · เจอบ่อยสุดในอุจจาระ → ***Blastocystis***"]),
],
"L10": [
 ("คาร์โบไฮเดรต", "112, 132, 135, 136, 137, 138, 140", [
  "glucose, galactose เข้าพร้อม Na⁺ ทาง **SGLT1** (ออก 5 รุ่น) · fructose ทาง **GLUT5**",
  "brush border: lactase (ขาด → ดื่มนมท้องเสีย), sucrase, isomaltase (ตัดกิ่ง amylopectin)",
  "คาร์บที่ดูดซึมไม่ได้ (lactose, sorbitol, fructose) → **osmotic diarrhea** · gluten → celiac"]),
 ("โปรตีน", "146, 150", [
  "**enterokinase** เปลี่ยน trypsinogen → trypsin · ขาด → โปรตีนต่ำ บวม (ออก 5 รุ่น)",
  "dipeptide/tripeptide เข้าพร้อม H⁺ ทาง **PepT1** → คนขาด amino acid transporter (Hartnup) ไม่ขาดโปรตีน"]),
 ("ไขมัน", "157, 158, 160, 162, 164, 165", [
  "ต้องใช้ micelle (น้ำดี) · ไขมันสายยาว → chylomicron → **น้ำเหลือง** · สายสั้น/กลาง และ glycerol → เส้นเลือด portal",
  "abetalipoproteinemia → ไม่มี chylomicron → ขาด vitamin E"]),
 ("แคลเซียม", "174", [
  "ดูดซึมด้วย **calbindin** (เพิ่มเมื่อมี vitamin D) · lactose ช่วยดูดซึม Ca²⁺"]),
],
}
