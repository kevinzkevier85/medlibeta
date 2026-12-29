"""Make ../HIGH-YIELD.th.html: per lecture, what past exams asked most.
MCQ rows come from ../MCQ-LECTURE-MAP.th.md (run _build_mcq_map.py first); each row is ranked by how many
cohorts (รุ่น 43-52; 41-43 count as 43) asked it. KF themes (รุ่น 43-52, 196 cases) are tagged by hand in KF below.
Run:  python -X utf8 _build_high_yield.py
"""
import html, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _high_yield_read import READ

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _sitelink import site
HERE = os.path.dirname(os.path.abspath(__file__))
GI = os.path.join(HERE, "..")
MD = open(os.path.join(GI, "MCQ-LECTURE-MAP.th.md"), encoding="utf-8").read()
FILES = json.load(open(os.path.join(GI, "mcq_lecture_map.json"), encoding="utf-8"))["files"]
OFFSETS = json.load(open(os.path.join(GI, "lecture-toc", "_offsets.json"), encoding="utf-8"))

# KF this year (table of spec ปี 69), by section code
KF_SPEC = {"L4": 12, "L5": 6, "L6": 9, "L7": 9, "L8": 5, "L9": 5, "L11": 9, "L13": 6, "L15": 6,
           "L20": 6, "L21": 6, "L22": 9, "L23": 9, "L24A": 5, "L24B": 4}

# KF themes: section code -> [(theme "question → answer", [cohort-case ...])]
KF = {
 "L4": [
  ("กราฟไฟฟ้ากล้ามเนื้อเรียบ: เส้นขึ้นลง = **slow wave** (สร้างโดย **ICC** = interstitial cell of Cajal) · ยอดแหลม = **spike potential** · แรงและเวลาบีบ ขึ้นกับความถี่ของ spike · ความถี่การบีบ = นับ spike ต่อนาที · ไม่มี ICC → เส้นตรง = RMP (resting membrane potential) · กระตุ้น: ACh, substance P · ยับยั้ง: NE/epinephrine, NO, VIP",
   ["43-1", "44-1", "47-1", "49-1", "50-1", "51-1", "52-1"]),
  ("กลืนเหรียญ หมอให้อดอาหาร → ช่วง **fasting** เกิด **MMC** (migrating motor complex) จากกระเพาะถึง ileum · วาด 3 phase: I เงียบ (slow wave อย่างเดียว) · II มี spike บางครั้ง · III บีบแรงถี่สุด · **กินอาหาร → MMC หยุด** · ACh/motilin กระตุ้น · MMC เสีย → SIBO (แบคทีเรียในลำไส้เล็กมากเกิน)",
   ["43-24", "44-6", "46-4", "47-3", "48-4", "49-5", "50-5", "51-5", "52-7"]),
  ("ฮอร์โมนและแหล่งสร้าง: gastrin (**G cell**) → กรด · somatostatin (**D cell**) → ยับยั้งกรด · motilin → MMC · CCK → เอนไซม์ตับอ่อน + บีบถุงน้ำดี · VIP → คลายกล้ามเนื้อ · ACh มาจาก cholinergic neuron",
   ["44-2", "46-2", "47-2"]),
  ("ภาพ parietal cell: A = **ACh**, B = **gastrin**, C = **histamine** · เอนไซม์ที่ใช้ = carbonic anhydrase · ยับยั้งด้วย **somatostatin**", ["50-2"]),
  ("ทำไมน้ำลาย hypotonic: ท่อดูด Na⁺ Cl⁻ กลับ แต่น้ำตามไม่ได้ (tight junction แน่น, aquaporin น้อย) · หลั่งน้อยสุด Na⁺ ต่ำสุดตอน **นอนหลับ**",
   ["43-23", "44-3", "51-2"]),
  ("Pernicious anemia → parietal cell ถูกทำลาย → กรดลด → **gastrin สูง**", ["44-4"]),
  ("ENS: myenteric (Auerbach) plexus → การเคลื่อนไหว · submucosal (Meissner) plexus → การหลั่ง · ตัดเส้นประสาทภายนอกแล้วลำไส้ยังทำงานได้", ["46-1"]),
 ],
 "L7": [
  ("ฉีดสารเข้า duodenum → ฮอร์โมนไหน: glucose → **GIP** → insulin · HCl → **secretin** (S cell) → HCO₃⁻ จากตับอ่อน · fatty acid → **CCK** → เอนไซม์ตับอ่อน + บีบถุงน้ำดี · amino acid → gastrin · secretin ถูกยับยั้งด้วย somatostatin",
   ["51-3", "52-2", "48-3"]),
  ("ปวดใต้ชายโครงขวาหลังกินของมัน → **CCK** · ยาต้าน **CCK₁ receptor** → sphincter of Oddi **หดตัว**", ["48-1", "52-6", "50-3", "51-4"]),
  ("ท้องเสียจาก cholera / ETEC: toxin → adenylyl cyclase → **cAMP ↑** → **CFTR** เปิด หลั่ง Cl⁻ → Na⁺ และน้ำตาม → ถ่ายเป็นน้ำ · ORS: glucose ดึง Na⁺ เข้าทาง **SGLT1** (fructose ใช้แทนไม่ได้ เพราะเข้าทาง GLUT5 ไม่พา Na⁺) · ยับยั้ง Na⁺/K⁺-ATPase ลดการหลั่ง",
   ["46-5", "48-5", "51-7", "52-8", "44-5", "47-4"]),
  ("Defecation reflex: ศูนย์อยู่ไขสันหลัง sacral · บาดเจ็บที่ L1 → ยังถ่ายได้ด้วย reflex แต่คุมเองไม่ได้ · กินมื้อใหญ่แล้วอยากถ่าย → **gastrocolic reflex**",
   ["43-4", "43-30", "44-7"]),
  ("Cystic fibrosis: CFTR เสีย → HCO₃⁻ และน้ำน้อย → ท่อตับอ่อนอุด → เอนไซม์ไม่ถึงลำไส้ → **steatorrhea** (ถ่ายเป็นไขมัน)", ["43-34"]),
 ],
 "L5": [
  ("ตัดลำไส้ใหญ่ทั้งหมด → urobilinogen ในปัสสาวะ **ลด** (แบคทีเรียลำไส้ใหญ่เปลี่ยน bilirubin เป็น urobilinogen) · bilirubin ในเลือดไม่เปลี่ยน · ⚠ เฉลยรุ่น 48 ตอบ no change รุ่น 46 กับ 52 ตอบลด · ตัด ileum → bile acid ลด การหลั่งน้ำดีลด แต่ตับ**สร้างเพิ่ม**",
   ["46-3", "48-2", "52-9"]),
  ("Crohn ตัด terminal ileum → ท้องเสียจาก **bile salt** (ดูดกลับไม่ได้ ไปลำไส้ใหญ่ กระตุ้นการหลั่งน้ำ)", ["49-8", "50-6"]),
  ("ตับวายระยะท้าย: albumin **ลด** · ammonia **เพิ่ม** (สร้าง urea ไม่ได้) · glucose **ลด** (⚠ เฉลยรุ่น 49 ตอบเพิ่ม รุ่น 50–51 ตอบลด)", ["49-4", "50-4", "51-6"]),
  ("ดีซ่านแล้วคันทั้งตัว → bile salt สะสมที่ผิวหนัง", ["43-18"]),
 ],
 "L10": [
  ("Celiac แล้วดื่มนมท้องเสีย → villi เสีย → **lactase ลด** → lactose ดึงน้ำ + แบคทีเรียหมัก → osmotic diarrhea · ไม่มี bile/เอนไซม์ตับอ่อน → steatorrhea", ["43-2", "44-8"]),
  ("เด็กโตช้า บวม โปรตีนต่ำ ตั้งแต่เกิด → ขาด **enterokinase** → trypsin ไม่ถูกเปิด", ["44-9"]),
  ("ขาด amino acid transporter ไม่ขาดโปรตีน → ดูด **dipeptide/tripeptide** ทาง PepT1 แทน", ["44-10"]),
  ("กรดไขมันสายสั้น/กลางไม่อยู่ใน chylomicron → เล็ก ละลายน้ำได้ เข้าเส้นเลือด portal ตรง", ["44-11"]),
 ],
 "L3": [
  ("ทารกอาเจียนนมมื้อแรก ต่อมามีไข้ หอบ → **tracheoesophageal fistula** (esophageal atresia) → **aspiration pneumonia**", ["43-5", "43-11", "43-26", "44-12"]),
 ],
 "L6": [
  ("ตาราง H. pylori vs autoimmune gastritis (ออกเกือบทุกปี): ตำแหน่ง **antrum** vs **body/fundus** · เซลล์ neutrophil + plasma cell vs lymphocyte + macrophage · gastrin ปกติ/ลด vs **สูง** · ผลตามมา peptic ulcer, adenocarcinoma vs atrophy, **pernicious anemia**, carcinoma",
   ["44-16", "46-9", "47-8", "49-16", "50-10", "43-14"]),
  ("3 ข้อสั้นที่ออกซ้ำ: แสบร้อนอก ไอเรื้อรัง → **hiatal hernia** · หญิงตั้งครรภ์อาเจียนแรงแล้วมีเลือด → **Mallory-Weiss tear** · Barrett esophagus → **adenocarcinoma** ของหลอดอาหาร (มาจาก GERD เรื้อรัง)",
   ["46-6", "46-7", "46-8", "47-5", "47-6", "47-7", "50-7", "50-8", "50-9", "43-12"]),
  ("ชายสูงอายุกลืนลำบาก น้ำหนักลด → **squamous cell carcinoma** หลอดอาหาร · เสี่ยง: **เหล้า บุหรี่**", ["44-13", "44-14", "51-9", "52-4"]),
  ("ปวดลิ้นปี่ อาเจียนเลือด → **peptic ulcer** · เสี่ยง H. pylori, NSAIDs, บุหรี่ · H. pylori ทำให้เกิด **adenocarcinoma + MALT lymphoma**", ["51-8", "52-3"]),
  ("กระเพาะแข็งทั้งกระเพาะ (linitis plastica) → **signet ring cell (diffuse) adenocarcinoma**", ["48-6"]),
  ("ดื่มเหล้า อาเจียนเลือดมาก → **esophageal varices** (จาก portal hypertension) · บาดเจ็บสมอง → acute gastritis/ulcer (vagus กระตุ้นกรด)", ["44-15", "43-13"]),
 ],
 "L8": [
  ("ชายดื่มเหล้า อาเจียนเลือด ท้องโต → น้ำในช่องท้อง = **ascites** · ตับ = **cirrhosis** (fibrosis + regenerative nodules) · กลไก = **portal hypertension** → varices, ม้ามโต, SBP · โรคตับจากเหล้า: fatty liver → alcoholic hepatitis → cirrhosis",
   ["43-16", "47-10", "49-13", "50-13", "52-11"]),
  ("ซีดจากเม็ดเลือดแดงแตก → นิ่ว **pigment stone** · cholangiocarcinoma มาจาก **พยาธิใบไม้ตับ**", ["43-32", "43-15"]),
 ],
 "L9": [
  ("อ่าน LFT แยกชนิดดีซ่าน (ออกทุกปี): ALT > 3 เท่า ALP < 2 เท่า → **hepatocellular** · ALP > 2 เท่า + direct bilirubin สูง → **cholestatic/obstructive** · cholestasis: urine bilirubin **บวก**, urobilinogen **ลด**, GGT **สูง** (บอกว่า ALP มาจากตับ)",
   ["43-15", "44-17", "46-10", "48-8", "49-6", "50-11", "51-10"]),
  ("ALT สูงมาก → ไวรัสตับอักเสบ, ยา (paracetamol + เหล้า), ขาดเลือด · ibuprofen 3 สัปดาห์ → cholestatic hepatitis · ALT ยังสูงเกิน 6 เดือน → ตับอักเสบเรื้อรัง → cirrhosis, HCC",
   ["43-19", "43-33", "44-18", "51-10"]),
 ],
 "L11": [
  ("วัยรุ่น ญาติเป็น ติ่งเนื้อนับไม่ถ้วน → **FAP** (familial adenomatous polyposis) · ภาพชิ้นเนื้อ = **tubular adenoma** · ยีน **APC (5q21)** · **autosomal dominant** · ตัดลำไส้ใหญ่ทิ้งเพราะเป็นมะเร็งแทบทุกราย",
   ["49-7", "50-14", "50-15", "52-10"]),
  ("ท้องเสียสลับท้องผูก ซีด น้ำหนักลด → **colorectal adenocarcinoma** · ถามประวัติครอบครัว · ตรวจ **CEA** · ท้องเสียเรื้อรังหลังอาหาร → **ulcerative colitis** · ปวดท้อง อาเจียน ท้องผูก → คิดถึง intestinal obstruction",
   ["44-19", "46-19", "47-9"]),
 ],
 "L13": [
  ("ตารางกลไกยาแก้อาเจียน (ออกเกือบทุกปี): metoclopramide = **D₂ antagonist** (ขนาดสูงต้าน 5-HT₃ ด้วย, กระตุ้น 5-HT₄ → prokinetic) · ondansetron = **5-HT₃ antagonist** · diphenhydramine = **H₁** (+M₁) · scopolamine = **M₁** · promethazine = **D₂ H₁ M₁ α₁** · aprepitant = **NK₁** · dronabinol = **CB₁ agonist** · domperidone = D₂ นอกสมอง · vitamin B₆ = cofactor สร้าง **GABA**",
   ["44-20", "46-14", "47-12", "48-11", "49-12", "52-5"]),
  ("อาเจียนจากเคมีบำบัด → **ondansetron** · ADR: ปวดหัว ง่วง ท้องผูก", ["43-17", "49-10"]),
  ("Metoclopramide ADR = **extrapyramidal** (dystonia, tardive dyskinesia) · ยาแทน = **domperidone**", ["43-35", "50-21", "51-14"]),
 ],
 "L15": [
  ("HBV serology: HBsAg + anti-HBc IgG + → **chronic HBV** · ถามประวัติเพศสัมพันธ์ เข็ม เลือด · ตรวจเพิ่ม HBeAg, HBV DNA, ALT · ยา pegylated interferon · ติดร่วมได้: HIV, HDV · แม่เป็นแต่ลูก HBsAg ลบ → ตรวจ anti-HBc, anti-HBe · ปลายทาง cirrhosis",
   ["43-3", "43-25", "44-27", "46-11"]),
  ("ไวรัสตับที่ defective (ต้องอาศัย HBV) = **HDV** · ไวรัสตับที่เป็น DNA (ต่างจากตัวอื่น) = **HBV**", ["44-28", "44-29", "46-12", "46-13"]),
  ("จับคู่ไวรัส: herpangina = **Coxsackie A** · Bornholm = **Coxsackie B** · มือเท้าปาก = **EV71** (+CA16) · รูปดาว = **astrovirus** · segmented genome (สลับยีนได้) = **rotavirus** · คนท้องตาย/ฟาร์มหมู = **HEV** · traveler's diarrhea = norovirus",
   ["47-11", "49-11", "52-13", "44-26"]),
 ],
 "L16": [
  ("ผู้สูงอายุ ใช้ยาปฏิชีวนะ แล้วท้องเสีย → ***C. difficile*** (pseudomembranous colitis) · ตรวจ toxin (EIA, PCR) ไม่ใช่เพาะเชื้อธรรมดา · รักษา metronidazole หรือ vancomycin กิน", ["43-31", "44-23", "50-17"]),
 ],
 "L24B": [
  ("ไปอินเดีย/น้ำท่วม ถ่ายเป็นน้ำ → ***V. cholerae*** · เก็บใน **Cary-Blair** · เพาะ **TCBS = โคโลนีเหลือง** + alkaline peptone water · กินหอยแครง → ***V. parahaemolyticus*** (TCBS เขียว) · ขนมแป้งดิบ ถ่ายเป็นเลือด → ***Shigella***",
   ["46-17", "47-17", "48-9", "49-14", "51-18", "52-12"]),
 ],
 "L24A": [
  ("FOBT (ตรวจเลือดในอุจจาระ): กิน **vitamin C → ผลลบปลอม** · หยุดก่อนตรวจ ≥ 3 วัน · immunochemical FOBT จับ **globin ของคน**", ["44-25", "50-19"]),
  ("เก็บอุจจาระหาโปรโตซัว (เช่น Giardia): อุจจาระ**สด** ส่งเร็ว ภาชนะสะอาด ไม่ปนปัสสาวะ", ["46-16", "50-18", "51-19", "52-15"]),
 ],
 "L17": [
  ("**Hookworm**: ทำงานสวนยาง เดินเท้าเปล่า ผื่นคันเป็นทาง (creeping eruption) ซีดขาดเหล็ก eosinophil สูง · ป้องกัน = **ใส่รองเท้า** · ยา mebendazole/albendazole",
   ["43-27", "43-36", "47-15", "49-9"]),
  ("เด็กลำไส้ตรงยื่น + ไข่รูปมะนาว → ***Trichuris*** · คันก้นกลางคืน → ***Enterobius*** · ไข่ fertilized/decorticated → ***Ascaris***", ["43-6", "43-21", "44-22", "44-24", "47-16"]),
 ],
 "L18A": [
  ("กินปลาดิบ (ก้อยปลา) → ***Opisthorchis viverrini*** (ดูภาพไข่) · ยา **praziquantel** · แทรกซ้อน = **cholangiocarcinoma**", ["46-18", "50-20", "51-21"]),
  ("Taeniasis / neurocysticercosis → **albendazole + glucocorticoid** (ลดการอักเสบเมื่อพยาธิตาย)", ["50-23", "51-15", "52-22"]),
 ],
 "L18B": [
  ("ท้องเสียน้ำ กลิ่นเหม็น หลังเดินทาง/ดื่มน้ำแม่น้ำ, trophozoite เคลื่อนแบบใบไม้ร่วง → ***Giardia lamblia***", ["46-16", "50-18", "51-19", "52-16"]),
 ],
 "L20": [
  ("กลไกยาถ่ายพยาธิ (ออกทุกปี): **benzimidazole** (mebendazole, albendazole) จับ **β-tubulin** ยับยั้ง microtubule · ADR: ไม่สบายท้อง · ห้ามในหญิงตั้งครรภ์ · **ivermectin** เปิด glutamate-gated Cl⁻ channel (strongyloidiasis) · **praziquantel** ให้ Ca²⁺ เข้า → พยาธิเกร็ง · **metronidazole** (amebic liver abscess, Trichomonas, Giardia) · filaria → **DEC**",
   ["43-21", "43-27", "43-36", "44-22", "44-24", "46-18", "50-23", "50-24", "50-25", "51-15", "51-16", "52-22", "52-23", "52-24"]),
 ],
 "L21": [
  ("กินไข่ขาวดิบมาก ผมร่วง → avidin จับ **biotin** · biotin = coenzyme ของ **carboxylase**", ["43-7", "48-12"]),
  ("ดื่มเหล้า ปากแตก ลิ้นแดง → ขาด **riboflavin (B₂)** = FAD/FMN ใน electron transport · อาหาร: นม ไข่ ตับ", ["44-32", "49-2"]),
  ("กระดูกหัก/พรุน → **vitamin D, Ca, P** · vitamin D: ผิวหนัง UVB → ตับ (25-OH) → ไต (1,25-(OH)₂)", ["43-28", "47-18"]),
 ],
 "L22": [
  ("**คำนวณ BMI** = น้ำหนัก (kg) ÷ ส่วนสูง (m)² แล้วบอกระดับ (ออกเกือบทุกปี) · < 18.5 ผอม · ≥ 25 อ้วน (เกณฑ์เอเชีย) · รอบเอว ≥ 80 cm หญิง / ≥ 90 cm ชาย = อ้วนลงพุง · ⚠ ระดับ class เฉลยแต่ละรุ่นใช้เกณฑ์ต่างกัน ให้เขียนเลข BMI และเกณฑ์ที่ใช้กำกับ",
   ["43-8", "43-9", "44-30", "47-19", "49-15", "50-29", "52-18"]),
  ("โรคตามมาของอ้วน: **OSA** (ไขมันคอ ทางเดินหายใจยุบตอนหลับ) · **acanthosis nigricans** (insulin resistance) · กินเพราะเครียด (cortisol, reward) · DM, HT, dyslipidemia, fatty liver",
   ["43-8", "43-20", "43-29", "44-30", "49-15", "50-29"]),
  ("ขาดอาหาร → reductive adaptation: ลดการใช้พลังงาน ภูมิคุ้มกันและการอักเสบลด · มะเร็ง/หลังผ่าตัด → metabolic rate เพิ่ม insulin resistance · BMI เท่ากันแต่ไขมันต่างกัน → คนที่ออกกำลังน้อยเสี่ยง NCD มากกว่า",
   ["43-9", "43-10", "44-31", "48-13"]),
 ],
 "L23": [
  ("**ส่วนประกอบ ORS** และหน้าที่ (ออกทุกปี): NaCl, KCl → แทนที่ที่เสีย · **glucose → ดึง Na⁺ (และน้ำ) ผ่าน SGLT1** · citrate/HCO₃⁻ → แก้ **acidosis**",
   ["43-22", "44-21", "47-13", "49-3", "50-22", "51-17", "52-17"]),
  ("Loperamide, diphenoxylate = **μ-opioid agonist** → ลดการบีบ เพิ่มเวลาดูดน้ำ · ADR: ท้องผูก ง่วง ติดยา (diphenoxylate) · loperamide ขนาดสูง → torsades",
   ["44-21", "46-15", "48-10", "49-3", "50-22", "51-17"]),
  ("กลไกยาอื่น: attapulgite ดูดซับ · bismuth subsalicylate ต้านการหลั่ง ต้านเชื้อ · dicyclomine = antimuscarinic · clonidine = α₂ agonist · cholestyramine จับ bile salt", ["43-22", "47-14", "49-12"]),
 ],
}


def section_key(title):
    if re.match(r"L(4|5|7|10)\b", title): return "L4"
    if title.startswith("L1 Overview"): return "L1A"
    if title.startswith("L1 "): return "L1B"
    if title.startswith("L8 "): return "L8A"
    if title.startswith("L15 "): return "L15R"
    return title.split()[0]


def pdf_href(key, page):
    f = FILES.get(key) or FILES.get(key + "A")
    return "lecture-toc/" + f.replace("%", "%25").replace("#", "%23") + f"#page={int(page) + OFFSETS.get(f, 0)}"


def inline(s):
    s = html.escape(s)
    s = re.sub(r"\*\*\*(.+?)\*\*\*", r"<b><i>\1</i></b>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s


def pages_cell(cell, key):
    out = []
    for part in [p.strip() for p in cell.split("+")]:
        m = re.match(r"(L\d+[AB]?)\s*น\.(.+)", part)
        k, nums, label = (m.group(1), m.group(2), m.group(1) + " ") if m else (key, part, "")
        k = {"L1": "L1A", "L15": "L15R", "L5": "L4", "L7": "L4", "L10": "L4"}.get(k, k)
        links = [f"<a class='pg' href='{html.escape(pdf_href(k, n))}' title='เปิด PDF หน้า {n}'>{n}</a>"
                 for n in re.findall(r"\d+", nums)]
        out.append(f"<span class='pgs'>น. {html.escape(label)}{' '.join(links)}</span>")
    return " ".join(out)


def hint_html(cell):
    weak = cell.startswith("⚠")
    cell = cell.lstrip("⚠ ").strip()
    if "→" in cell:
        a, b = cell.split("→", 1)
        body = f"<span class='hint'>{inline(a.strip())}</span> <span class='arrow'>→</span> <span class='ans'>{inline(b.strip())}</span>"
    else:
        body = f"<span class='ans'>{inline(cell)}</span>"
    return body + (" <span class='weak'>⚠ สไลด์ไม่พอ</span>" if weak else "")


def cohorts(ids):
    return sorted({i.split("#")[0] for i in ids}, reverse=True)


def badge(n):
    cls = "hot" if n >= 5 else "rep" if n >= 3 else "two" if n == 2 else "one"
    return f"<span class='b {cls}'>{n} รุ่น</span>"


# ---- parse MCQ map
sections = []
for chunk in re.split(r"^## ", MD, flags=re.M)[1:]:
    lines = chunk.strip().splitlines()
    name, _, count = lines[0].strip().partition(" · ")
    code = name.split()[0]
    rows = []
    for l in lines:
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) == 3 and c[0] != "หน้า" and not c[0].startswith("---"):
            ids = [q.strip() for q in c[2].split(",") if q.strip()]
            rows.append({"pg": c[0], "hint": c[1], "ids": ids, "coh": cohorts(ids)})
    rows.sort(key=lambda r: (-len(r["coh"]), -len(r["ids"])))
    sections.append({"name": name, "count": count, "code": code, "key": section_key(name), "rows": rows})

kf_codes = {"L8A": "L8", "L8": "L8"}
for s in sections:
    s["kf"] = sorted(KF.get(s["code"], []), key=lambda t: -len({c.split("-")[0] for c in t[1]}))
    s["kf_spec"] = KF_SPEC.get(s["code"])
rkeys = {s["key"] if s["code"] == "L1" else s["code"] for s in sections}
assert rkeys == set(READ), (rkeys ^ set(READ))
missing = set(KF) - {s["code"] for s in sections}
assert not missing, missing

n_mcq = len({q.rstrip("?") for s in sections for r in s["rows"] for q in r["ids"]})
n_kf = len({c for v in KF.values() for _, cs in v for c in cs})


def mcq_li(r, key, code=None):
    ids = ", ".join(r["ids"])
    lab = f"<span class='tag'>{html.escape(code)}</span> " if code else ""
    return (f"<li>{lab}{badge(len(r['coh']))} {hint_html(r['hint'])}"
            f"<div class='sm'>{pages_cell(r['pg'], key)} · <span class='ids'>{html.escape(ids)}</span></div></li>")


def kf_li(theme, cases, code=None):
    coh = sorted({c.split("-")[0] for c in cases}, reverse=True)
    lab = f"<span class='tag'>{html.escape(code)}</span> " if code else ""
    return (f"<li>{lab}{badge(len(coh))} <span class='kfx'>{inline(theme)}</span>"
            f"<div class='sm'><span class='ids'>KF " + html.escape(", ".join(c.replace("-", "#") for c in cases)) + "</span></div></li>")


css = """:root{--line:#e5e7eb;--muted:#6b7280;--blue:#0b57d0}
*{box-sizing:border-box}body{font:16px/1.65 system-ui,'Sarabun',sans-serif;max-width:920px;margin:0 auto;padding:20px 16px 80px;color:#1f2937;background:#fafafa}
h1{font-size:24px;margin:0 0 4px}h2{font-size:19px;margin:22px 0 6px}h3{font-size:15px;margin:12px 0 4px;color:#374151}
a{color:var(--blue);text-decoration:none}a:hover{text-decoration:underline}
.sub{color:var(--muted);font-size:14px;margin:0 0 12px}
.box{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:10px 0}
.box ul{margin:4px 0;padding-left:20px}
.bar{position:sticky;top:0;background:#fafafaee;backdrop-filter:blur(4px);padding:8px 0;z-index:5;display:flex;gap:8px;flex-wrap:wrap;align-items:center;border-bottom:1px solid var(--line)}
.bar input{flex:1;min-width:180px;padding:7px 10px;border:1px solid var(--line);border-radius:8px;font:inherit}
.btn{border:1px solid var(--line);background:#fff;border-radius:8px;padding:6px 10px;font:inherit;font-size:14px;cursor:pointer}.btn.on{background:var(--blue);color:#fff;border-color:var(--blue)}
nav{margin:10px 0;display:flex;flex-wrap:wrap;gap:6px}nav a{font-size:13px;background:#fff;border:1px solid var(--line);border-radius:99px;padding:2px 10px}
details.lec{background:#fff;border:1px solid var(--line);border-radius:12px;margin:8px 0}
details.lec>summary{cursor:pointer;padding:10px 16px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;list-style:none}
details.lec>summary::-webkit-details-marker{display:none}
details.lec>summary::before{content:'▸';color:var(--muted)}details.lec[open]>summary::before{content:'▾'}
.lname{font-weight:600}.meta{color:var(--muted);font-size:13px}
.inner{padding:0 16px 10px}
ul.hy{list-style:none;margin:0;padding:0}ul.hy li{padding:7px 0;border-top:1px solid var(--line)}
.sm{font-size:12.5px;color:var(--muted);margin-top:2px}
.ids{font-size:12px}
a.pg{display:inline-block;min-width:24px;text-align:center;background:#eef2ff;border-radius:6px;padding:0 5px;margin:1px;font-weight:600}
.b{display:inline-block;font-size:12px;font-weight:600;border-radius:6px;padding:0 7px;margin-right:2px;white-space:nowrap}
.b.hot{background:#dc2626;color:#fff}.b.rep{background:#fde68a;color:#78350f}.b.two{background:#e0e7ff;color:#3730a3}.b.one{background:#f3f4f6;color:#4b5563}
.tag{font-size:12px;background:#111827;color:#fff;border-radius:5px;padding:0 6px}
.weak{font-size:12px;background:#fef3c7;color:#92400e;border-radius:5px;padding:0 6px}
.hint{color:#374151}.arrow{color:var(--muted)}.ans b,.kfx b{color:#111}
details.more{margin-top:6px}details.more>summary{cursor:pointer;color:var(--blue);font-size:14px}
body.quiz .ans{filter:blur(6px);cursor:pointer;user-select:none}body.quiz .ans.show{filter:none}
.none{color:var(--muted);font-size:14px}
.read{background:#f0fdf4;border:1px solid #bbf7d0;border-radius:10px;padding:8px 14px;margin:4px 0 10px}
.read h3{margin:4px 0;color:#166534}.read ol{margin:0;padding-left:20px}.read>ol>li{margin:6px 0}
.read ul{margin:2px 0;padding-left:18px}.read ul li{margin:2px 0}.rt{font-weight:600}"""

h = ["<!DOCTYPE html><html lang='th'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>",
     f"<title>GI · High yield ทีละบท</title><style>{css}</style></head><body>",
     "<h1>GI high yield ทีละบท (จากข้อสอบเก่าทั้งหมด)</h1>",
     f"<p class='sub'>MCQ รุ่น 43–52 {n_mcq} ข้อ + KF รุ่น 43–52 {n_kf} ข้อ · เรียงบทตามจำนวนข้อปีนี้ (table of spec) · "
     "<a href='STUDY-PLAN.th.html'>← แผนอ่าน</a> · <a href='MCQ-LECTURE-MAP.th.html'>map ข้อสอบ→หน้า lecture</a> · <a href='Central_Lecture.html'>สารบัญ lecture</a></p>",
     "<div class='box'><b>อ่านยังไง</b><ul>"
     "<li>ป้ายสีบอกว่าเรื่องนี้เคยออกกี่รุ่น (จาก 10 รุ่น · รุ่น 41–43 นับรวมเป็น 1): "
     "<span class='b hot'>5+ รุ่น</span> ต้องได้ · <span class='b rep'>3–4 รุ่น</span> ควรได้ · <span class='b two'>2 รุ่น</span> · <span class='b one'>1 รุ่น</span> ซ่อนไว้ใต้ \"ดูเพิ่ม\"</li>"
     "<li>แต่ละบทเริ่มที่กล่องเขียว <b>📖 ต้องอ่านอะไร</b> = สรุปเรื่องที่ข้อสอบถามซ้ำ พร้อมเลขหน้าที่ต้องเปิด</li><li>จากนั้นดู <b>MCQ ออกซ้ำ</b> แล้วต่อด้วย <b>KF</b> (สอบบ่ายวันเดียวกัน ต้องเขียนตอบเอง)</li>"
     "<li>กดเลขหน้าสีฟ้า PDF เปิดตรงหน้านั้น · กด <b>ซ่อนคำตอบ</b> เพื่อทดสอบตัวเอง แตะคำตอบเพื่อเปิด</li>"
     "<li><span class='weak'>⚠</span> = สไลด์มีไม่พอ หรือเฉลยแต่ละรุ่นไม่ตรงกัน · ข้อที่ลงท้าย ? = เฉลยเดิมกับการตรวจของ AI ไม่ตรงกัน อย่าเสียเวลานาน</li>"
     "</ul><div class='sub' style='margin:4px 0 0'>สรุป KF ทำโดย AI จากเฉลยที่แยกไว้ใน MedLib · ไม่รวม L2 histology</div></div>",
     "<div class='bar'><input type='search' id='q' placeholder='ค้นคำ เช่น gastrin, ORS, Giardia'>"
     "<button class='btn' id='quiz'>ซ่อนคำตอบ</button><button class='btn' id='openall'>เปิดทุกบท</button></div>"]

# ---- top of whole block
top_mcq = sorted([(r, s) for s in sections for r in s["rows"] if len(r["coh"]) >= 5],
                 key=lambda t: (-len(t[0]["coh"]), -len(t[0]["ids"])))
top_kf = sorted([(t, s) for s in sections for t in s["kf"] if len({c.split('-')[0] for c in t[1]}) >= 5],
                key=lambda t: -len({c.split('-')[0] for c in t[0][1]}))
h.append(f"<h2>🔥 ออกบ่อยที่สุดทั้ง block</h2><div class='box'><h3>MCQ ออก 5 รุ่นขึ้นไป ({len(top_mcq)} เรื่อง)</h3><ul class='hy'>")
h += [mcq_li(r, s["key"], s["code"]) for r, s in top_mcq]
h.append(f"</ul><h3>KF ออก 5 รุ่นขึ้นไป ({len(top_kf)} เรื่อง)</h3><ul class='hy'>")
h += [kf_li(t[0], t[1], s["code"]) for t, s in top_kf]
h.append("</ul></div>")

# ---- per lecture
h.append("<h2>ทีละบท</h2><nav>")
for i, s in enumerate(sections):
    h.append(f"<a href='#s{i}' data-open='s{i}'>{html.escape(s['name'].split(' (')[0])}</a>")
h.append("</nav>")
for i, s in enumerate(sections):
    rows = s["rows"]
    main = [r for r in rows if len(r["coh"]) >= 2]
    once = [r for r in rows if len(r["coh"]) < 2]
    nrep = len([r for r in rows if len(r["coh"]) >= 3])
    spec = f"ปีนี้ MCQ {s['count'].replace(' ข้อ', '')}" + (f" · KF {s['kf_spec']}" if s["kf_spec"] else " · ไม่มี KF")
    if s["code"] == "L10":
        spec = "low-stake ไม่อยู่ใน MCQ วันพุธ · ไม่มี KF แต่ KF เก่าเคยถาม"
    h.append(f"<details class='lec' id='s{i}'><summary><span class='lname'>{html.escape(s['name'])}</span>"
             f"<span class='meta'>{html.escape(spec)} · ออกซ้ำ ≥3 รุ่น {nrep} เรื่อง</span></summary><div class='inner'>")
    rk = s["key"] if s["code"] == "L1" else s["code"]
    h.append("<div class='read'><h3>📖 ต้องอ่านอะไร</h3><ol>")
    for topic, pg, pts in READ[rk]:
        pgs = (" " + pages_cell(pg, s["key"])) if pg else ""
        h.append(f"<li><span class='rt'>{inline(topic)}</span>{pgs}<ul>" + "".join(f"<li>{inline(t)}</li>" for t in pts) + "</ul></li>")
    h.append("</ol></div>")
    h.append(f"<h3>MCQ ออกซ้ำ ({len(main)} เรื่อง)</h3>")
    h.append("<ul class='hy'>" + "".join(mcq_li(r, s["key"]) for r in main) + "</ul>" if main else "<p class='none'>ไม่มีเรื่องที่ออกซ้ำ</p>")
    if s["kf"]:
        h.append(f"<h3>KF ที่เคยออก ({len(s['kf'])} เรื่อง)</h3><ul class='hy'>" + "".join(kf_li(t, c) for t, c in s["kf"]) + "</ul>")
    elif s["kf_spec"]:
        h.append("<h3>KF</h3><p class='none'>KF เก่าไม่เคยถามบทนี้ตรงๆ</p>")
    if once:
        h.append(f"<details class='more'><summary>ดูเพิ่ม: ออกรุ่นเดียว ({len(once)} เรื่อง)</summary><ul class='hy'>"
                 + "".join(mcq_li(r, s["key"]) for r in once) + "</ul></details>")
    h.append("</div></details>")

h.append("""<script>
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
$('#quiz').onclick=e=>{document.body.classList.toggle('quiz');e.target.classList.toggle('on');$$('.ans.show').forEach(a=>a.classList.remove('show'));};
document.addEventListener('click',e=>{const a=e.target.closest('.ans'); if(a&&document.body.classList.contains('quiz'))a.classList.toggle('show');});
let all=false; $('#openall').onclick=e=>{all=!all;$$('details.lec').forEach(d=>d.open=all);e.target.textContent=all?'ปิดทุกบท':'เปิดทุกบท';};
$$('nav a').forEach(a=>a.addEventListener('click',()=>{$('#'+a.dataset.open).open=true;}));
$('#q').addEventListener('input',e=>{const v=e.target.value.trim().toLowerCase();
  $$('ul.hy li').forEach(li=>{li.style.display=!v||li.textContent.toLowerCase().includes(v)?'':'none';});
  if(v) $$('details').forEach(d=>d.open=[...d.querySelectorAll('li')].some(li=>li.style.display!=='none'));});
</script></body></html>""")

out = os.path.join(GI, "HIGH-YIELD.th.html")
open(out, "w", encoding="utf-8").write(site("\n".join(h)))
stat = {s["code"] + (" " + s["name"].split()[1] if s["code"] == "L1" else ""): (len([r for r in s["rows"] if len(r["coh"]) >= 2]), len(s["kf"])) for s in sections}
print(f"wrote {out}: MCQ ids {n_mcq}, KF cases {n_kf}, top MCQ {len(top_mcq)}, top KF {len(top_kf)}")
print(stat)
