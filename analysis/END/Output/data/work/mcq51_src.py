# 51_MCQ explanations -> data/work/51_MCQ_a.json   (python Output/data/work/mcq51_src.py)
# stems/options parsed from the question file (MCQ_51_Q: clean Thai); answers read by eye from the key PDF
# (circles/highlights change colour page by page and also mark stem words -> every answer typed as src=)
# key PDF ends at 71A: 52, 71, 75 have no key -> status="drafted"
import json, os
Q = []


def q(n, why, expl, kc, tags, style="principle", mech=None, src=None, status=None, proposed=None,
      note=None, review=None, search="", options=None):
    e = {"n": n, "style": style, "why": dict(zip("ABCDE", why)), "explanation": expl, "key_concept": kc,
         "tags": {"discipline": tags[0], "bloom": tags[1], "topic": tags[2], "lecture_guess": tags[3]},
         "search": search}
    if src: e["source"] = src
    if status: e["status"] = status
    if proposed: e["proposed"] = proposed
    if note: e["audit_note"] = note
    if review: e["review"] = review
    if mech: e["mechanism"] = mech
    if options: e["options"] = options
    Q.append(e)


q(1, ["Amine จาก tyrosine — สร้างบน thyroglobulin ไม่ผ่าน ER/Golgi แบบ prepro→pro", "Secosteroid จาก cholesterol (ผิวหนัง → ตับ → ไต)", "Steroid จาก cholesterol — หลั่งทันทีโดยไม่เก็บใน granule", "ถูก — peptide hormone: preprohormone → prohormone → เก็บใน secretory vesicle", "Steroid จาก cholesterol"],
  "ภาพ ribosome → ER → Golgi → secretory vesicle = การสร้างและหลั่ง peptide hormone → Growth hormone",
  "• Peptide/protein: preprohormone (ribosome, signal sequence) → prohormone (ER) → hormone ใน Golgi → granule → exocytosis\n• Steroid: cholesterol → enzyme ใน mitochondria/SER → ซึมผ่าน membrane ทันที ไม่เก็บ\n• Amine: catecholamine, thyroid hormone (จาก tyrosine)\nTrap: thyroxine มี precursor protein (thyroglobulin) แต่ไม่ใช่เส้นทาง prepro→pro",
  ("physiology", "recall", "Hormone synthesis classes", ["L01"]), src="D",
  search="peptide hormone preprohormone prohormone Golgi secretory vesicle synthesis")
q(2, ["PDE สลาย cAMP — ทิศตรงข้ามกับ Gs", "ถูก — Gαs → adenylyl cyclase → cAMP → PKA", "Gq → PLC → IP3/DAG (เช่น TRH, GnRH, ADH-V1)", "Cytokine receptor (GH, prolactin)", ""],
  "PTH receptor (PTH1R) จับ Gαs → adenylyl cyclase → cAMP ↑ → PKA",
  "• Gs: AC → cAMP ↑ (PTH, TSH, ACTH, glucagon, ADH-V2)\n• Gi: AC ถูกยับยั้ง → cAMP ↓\n• Gq: PLC → IP3 (Ca²⁺ ↑) + DAG (PKC)\n• PTH1R จับได้ทั้ง Gs และ Gq แต่ข้อนี้กำหนด Gαs\nTrap: PDE เป็นตัวหยุดสัญญาณ cAMP ไม่ใช่ตัวสร้าง",
  ("physiology", "recall", "G-protein second messengers", ["L01", "L14"]), src="B",
  search="PTH receptor Gs adenylyl cyclase cAMP protein kinase A second messenger")
q(5, ["Adrenal medulla — catecholamine", "ถูก — supraoptic nucleus สร้าง ADH เป็นหลัก → เสียหาย = central DI", "สร้าง oxytocin เป็นหลัก (ADH ส่วนน้อย)", "Anterior pituitary สร้าง ACTH", "Anterior pituitary สร้าง GH"],
  "ดื่มน้ำ 10 ลิตร/วัน → polyuria-polydipsia จากขาด ADH → supraoptic nucleus ผิดปกติ (central DI)",
  "• Magnocellular neuron: supraoptic (ADH เด่น), paraventricular (oxytocin เด่น) → axon ผ่าน pituitary stalk → posterior pituitary\n• Central DI: ADH ↓ → urine เจือจาง → กระหายน้ำ\n• Nephrogenic DI: ADH ปกติ/สูง แต่ไตไม่ตอบสนอง (ดูข้อ 7)\nTrap: paraventricular ก็สร้าง ADH ได้ แต่ข้อสอบจับคู่ SON = ADH, PVN = oxytocin",
  ("anatomy", "apply", "Hypothalamic nuclei: ADH source", ["L02", "L03", "L07"]), src="B",
  search="supraoptic nucleus paraventricular nucleus ADH vasopressin oxytocin posterior pituitary diabetes insipidus")
q(6, ["ระบายเลือดจาก adrenal gland", "เลี้ยง thyroid", "เลี้ยง thyroid + parathyroid", "ถูก — นำ CRH จาก median eminence ไป anterior pituitary", "ระบายเลือดออกจาก pituitary — ไม่ได้นำ releasing hormone เข้า"],
  "Hypophyseal portal vein อุดตัน → CRH ไปไม่ถึง corticotroph → ACTH ↓ (ซ้ำกับรุ่น 52 ข้อ 6)",
  "• Superior hypophyseal a. → primary plexus (median eminence) รับ releasing hormone\n• Hypophyseal portal veins → secondary plexus ใน anterior pituitary\n• Inferior hypophyseal a. → posterior pituitary\nTrap: anterior pituitary ไม่มี axon จาก hypothalamus — สั่งงานผ่าน portal system อย่างเดียว",
  ("anatomy", "apply", "Hypophyseal portal system", ["L02", "L03"]), style="both",
  mech=["Portal vein อุดตัน", "CRH จาก median eminence ไปไม่ถึง anterior pituitary", "Corticotroph ไม่ถูกกระตุ้น", {"s": "ACTH ↓", "answer": True}],
  src="D", search="hypophyseal portal system superior hypophyseal artery median eminence anterior pituitary blood supply")
q(7, ["Hyperglycemia → osmotic diuresis ได้ แต่โจทย์ไม่มีข้อมูลน้ำตาล", "ถูก — nephrogenic DI: ไตไม่ตอบสนอง ADH → ปัสสาวะมากและใส", "Oxytocin ไม่คุมน้ำ (labor, milk ejection)", "ADH เกิน (SIADH) → ปัสสาวะเข้มข้น น้อย, hyponatremia", "CRH เกิน → ACTH/cortisol ↑ (Cushing)"],
  "กระหายน้ำ + ปัสสาวะมาก ใส (dilute) → ขาดผลของ ADH → ADH resistance (nephrogenic DI)",
  "• ADH → V2 receptor (Gs) ที่ collecting duct → AQP2 ไปที่ apical membrane → ดูดน้ำกลับ\n• Central DI: ADH ↓ · Nephrogenic DI: V2/AQP2 ผิดปกติ, lithium, hypercalcemia, hypokalemia\n• แยกด้วย desmopressin test: central ตอบสนอง, nephrogenic ไม่ตอบสนอง\nTrap: DM ก็ polyuria แต่ urine มี glucose (osmotic) ไม่ใช่ pale dilute urine",
  ("physiology", "understand", "Diabetes insipidus (ADH resistance)", ["L03", "L07", "SDL1"]), style="both",
  mech=["V2 receptor/AQP2 ที่ collecting duct ไม่ตอบสนอง ADH", {"s": "ดูดน้ำกลับ ↓ (ADH resistance)", "answer": True}, "ปัสสาวะมาก เจือจาง (pale)", "Plasma osmolality ↑ → กระหายน้ำ ดื่มบ่อย"],
  src="B", search="diabetes insipidus nephrogenic ADH resistance V2 receptor aquaporin polyuria polydipsia")
q(8, ["ทำให้ DI ไม่ใช่ตัวสูง", "Stalk เสียหาย → GH ↓ (prolactin ↑)", "GH ต่ำ → เตี้ย (ทิศตรงข้าม)", "ถูก — GH เกิน → ตับสร้าง IGF-1 ↑ → gigantism + acromegalic features", "GHIH (somatostatin) ↑ → GH ↓ ทิศตรงข้าม"],
  "เด็ก 14 ปี ตัวสูงมาก + frontal bossing, มือเท้าโต, ลิ้นโต → GH เกิน (gigantism) ซึ่งออกฤทธิ์ผ่าน IGF-1 ↑",
  "• Epiphysis ยังไม่ปิด → gigantism (สูง) · ปิดแล้ว → acromegaly (กระดูก/soft tissue หนา)\n• GH → ตับสร้าง IGF-1 → chondrocyte ใน growth plate โต\n• วินิจฉัย: IGF-1 ↑ + GH ไม่ถูกกดหลัง OGTT\nTrap: ไม่มีตัวเลือก 'GH hypersecretion' ตรงๆ — IGF-1 ↑ คือผลที่ตามมาโดยตรง",
  ("physiology", "apply", "GH excess: gigantism/acromegaly", ["L03", "L07", "SDL2"]), src="D",
  search="gigantism acromegaly growth hormone IGF-1 excess epiphyseal plate")
q(9, ["ถูก — thyroid hormone ↑ จำนวน β-adrenergic receptor → HR ↑", "Hyperthyroid → BMR ↑ → น้ำหนักลด (weight gain = hypothyroid)", "พบได้ทั้ง hyper และ hypo — ไม่จำเพาะ", "Easy bruising = Cushing (protein catabolism, capillary fragility)", "ซ้ำกับ D"],
  "TSH ต่ำ + thyroid hormone สูง = primary hyperthyroidism (เช่น Graves) → tachycardia",
  "• Thyroid hormone ↑: BMR ↑, heat intolerance, weight loss แม้กินมาก, tremor, palpitation\n• ↑ β1 receptor ที่หัวใจ → tachycardia, AF → ใช้ β-blocker คุมอาการ\n• TSH ต่ำ = negative feedback ทำงานปกติ → ต้นเหตุอยู่ที่ thyroid\nTrap: fatigue/weakness ก็พบใน hyperthyroid (myopathy) แต่ไม่จำเพาะเท่า tachycardia",
  ("clinical", "apply", "Hyperthyroidism manifestations", ["L03", "L05"]), src="A",
  search="hyperthyroidism tachycardia weight loss low TSH high thyroxine Graves disease symptoms")
q(10, ["Thyroglobulin สร้างจาก gene TG — ไม่เกี่ยวกับ NIS", "ถูก — NIS (basolateral) นำ I⁻ เข้า follicular cell", "TPO ทำ oxidation/organification/coupling — ขั้นถัดไป"],
  "NIS mutation → iodide trapping บกพร่อง → สร้าง T3/T4 ไม่ได้ → congenital hypothyroidism",
  "• ขั้นสร้าง: 1) I⁻ trapping (NIS ใช้ Na⁺ gradient) 2) oxidation (TPO + H2O2) 3) organification → MIT/DIT 4) coupling (TPO) 5) endocytosis + proteolysis\n• Pendrin นำ I⁻ ออกด้าน apical\nTrap: perchlorate/thiocyanate ยับยั้ง NIS ได้เหมือนกัน (ซ้ำรุ่น 52 ข้อ 10)",
  ("physiology", "understand", "Thyroid hormone synthesis steps", ["L03"]), src="B",
  search="sodium iodide symporter NIS iodide trapping thyroid peroxidase organification")
q(12, ["หญิงอายุน้อย โตช้า กระจายทาง lymph node", "กระจายทางเลือด (กระดูก ปอด) ไม่โตเร็ว", "ถูก — ผู้สูงอายุ ก้อนโตเร็ว กดหลอดลม/หลอดอาหาร", "Oncocytic variant ของ follicular — ไม่ใช่ลักษณะโตเร็ว", "อยู่ระหว่าง well-differentiated กับ anaplastic"],
  "หญิง 68 ปี + ก้อน thyroid 5 cm + dyspnea/dysphagia (compression) → Anaplastic carcinoma",
  "• Papillary: พบบ่อยสุด, Orphan Annie nuclei, psammoma, lymphatic spread\n• Follicular: capsular/vascular invasion, hematogenous\n• Medullary: C cell, calcitonin, amyloid, MEN2\n• Anaplastic: อายุ > 60, โตเร็วมาก, invade โครงสร้างข้างเคียง, prognosis แย่สุด\nTrap: ทุกชนิดกดได้ถ้าก้อนใหญ่ — คำใบ้คืออายุมาก + อาการ compression",
  ("pathology", "apply", "Thyroid carcinoma types", ["L04"]), src="C",
  search="anaplastic thyroid carcinoma elderly rapidly enlarging compression dyspnea dysphagia")
q(13, ["ไม่ใช่การตอบสนองต่อ Ca ต่ำ", "ทิศตรงข้าม — ต่อมถูกกระตุ้นตลอดจึงโต", "ถูก — secondary HPT: ทั้ง 4 ต่อมโต (diffuse/nodular hyperplasia)", "ไม่ใช่กลไก", "Metastatic calcification เกิดที่เนื้อเยื่ออื่น ไม่ใช่พยาธิสภาพหลักของต่อม"],
  "CKD → PO4 ค้าง + 1,25(OH)2D ↓ → Ca ต่ำ → PTH ↑ เรื้อรัง → parathyroid hyperplasia (secondary HPT)",
  "• Primary HPT: adenoma (~85%), Ca ↑\n• Secondary HPT: CKD/vit D ขาด → Ca ↓/PO4 ↑ → hyperplasia ทั้ง 4 ต่อม\n• Tertiary HPT: ต่อมทำงานอิสระหลังกระตุ้นนาน → Ca ↑\n• Renal osteodystrophy: osteitis fibrosa cystica\nTrap: 'fibrosis' ฟังคล้าย osteitis fibrosa (เป็นที่กระดูก ไม่ใช่ที่ต่อม)",
  ("pathology", "apply", "Secondary hyperparathyroidism (CKD)", ["L04", "L14"]), style="both",
  mech=["CKD → GFR ↓", "PO4 ค้าง + 1α-hydroxylase ↓ → 1,25(OH)2D ↓", "Ca²⁺ ↓", "PTH ↑ เรื้อรัง", {"s": "Parathyroid hyperplasia (ทั้ง 4 ต่อม)", "answer": True}],
  src="C", search="secondary hyperparathyroidism chronic kidney disease parathyroid hyperplasia phosphate calcitriol")
q(14, ["Levothyroxine กินวันละครั้ง (half-life ~7 วัน) — ไม่ใช่สัปดาห์ละครั้งเพื่อลด cardiotoxicity", "เหตุผลผิด — ขนาดที่ถูกต้องไม่ทำให้นอนไม่หลับ", "ถูก — ท้องว่าง 30–60 นาทีก่อนอาหารเช้า ดูดซึมดีสุด", "Ca, Fe, antacid จับยา → ดูดซึมลด (ห่าง ≥ 4 ชม.)", "อาหารลดการดูดซึม"],
  "Levothyroxine กินตอนท้องว่าง (ก่อนอาหารเช้า 30–60 นาที) เพื่อให้ดูดซึมได้ดีที่สุด",
  "• T4 สังเคราะห์, half-life ~7 วัน → กินวันละครั้ง ปรับขนาดทุก 6–8 สัปดาห์ตาม TSH\n• สิ่งที่ลดการดูดซึม: อาหาร, Ca/Fe, PPI, bile acid sequestrant\n• ผู้สูงอายุ/โรคหัวใจ: เริ่มขนาดต่ำ ค่อยๆ เพิ่ม\nTrap: D ฟังดูดี (เพิ่มพลังงาน) แต่ mineral supplement จับยา",
  ("pharmacology", "recall", "Levothyroxine administration", ["L05"]), src="C",
  search="levothyroxine empty stomach absorption calcium iron interaction hypothyroidism dosing")
q(19, ["Glucocorticoid ทำให้ RBC/neutrophil ↑ ไม่ใช่ anemia", "Glucocorticoid → gluconeogenesis ↑ → hyperglycemia", "ถ้ามีผล mineralocorticoid จะเป็น hypokalemia", "Glucocorticoid ลด Ca absorption + ↑ Ca excretion → ไม่ทำ hypercalcemia", "ถูก — redistribution ของไขมัน: truncal obesity, moon face, buffalo hump"],
  "Exogenous glucocorticoid → iatrogenic Cushing → truncal obesity",
  "• Cushing: central obesity, moon face, buffalo hump, purple striae, proximal myopathy, osteoporosis, hyperglycemia, HTN\n• Exogenous: ACTH ถูกกด → adrenal atrophy → หยุดยาทันทีเสี่ยง adrenal crisis\n• ไม่มี hyperpigmentation (ACTH ต่ำ)\nTrap: K⁺ ต่ำ (ไม่ใช่สูง) ถ้ามีผล mineralocorticoid; Ca ในเลือดไม่สูง",
  ("clinical", "recall", "Iatrogenic Cushing syndrome", ["L09", "CC2"]), src="E",
  search="exogenous glucocorticoid Cushing syndrome truncal obesity adverse effects")
q(23, ["ถูก — neuroendocrine marker (chromogranin A, synaptophysin)", "AFP = hepatocellular carcinoma, yolk sac tumor", "Myelin ไม่ใช่ marker ของ tumor ตับอ่อน"],
  "Pancreatic neuroendocrine tumor (islet cell tumor) → ย้อม chromogranin A ได้ผลบวก",
  "• Neuroendocrine marker: chromogranin A, synaptophysin, CD56, NSE\n• Islet cell tumor: insulinoma (พบบ่อยสุด), gastrinoma, glucagonoma, VIPoma, somatostatinoma\n• Chromogranin A ในเลือดใช้ติดตาม NET\nTrap: chromogranin บอกว่าเป็น NET แต่ไม่บอกชนิดฮอร์โมน (ดูข้อ 34)",
  ("pathology", "recall", "Pancreatic neuroendocrine tumor markers", ["L10", "SDL4"]), src="A",
  search="pancreatic neuroendocrine tumor chromogranin synaptophysin islet cell tumor immunohistochemistry")
q(34, ["Marker ของ NET — ไม่แยก insulin จากภายนอกกับ insulinoma", "ถูก — insulinoma: insulin ↑ + C-peptide ↑; ฉีด insulin เอง: insulin ↑ + C-peptide ↓", "สะท้อนน้ำตาลเฉลี่ย 2–3 เดือน", "ต่ำทั้งสองภาวะ", "ใช้ใน acromegaly (non-islet tumor hypoglycemia ใช้ IGF-2)"],
  "Hypoglycemia + insulin สูง: C-peptide แยก endogenous (insulinoma, C-peptide ↑) จาก exogenous insulin (C-peptide ↓)",
  "• Proinsulin → insulin + C-peptide (1:1) → C-peptide = marker ของ insulin จากตับอ่อน\n• Insulin ฉีดไม่มี C-peptide และกด β cell → C-peptide ↓\n• Sulfonylurea: insulin ↑ + C-peptide ↑ เหมือน insulinoma → ตรวจระดับยา\nTrap: chromogranin ก็สูงใน insulinoma แต่ไม่ใช่ test แยกจาก factitious insulin",
  ("lab", "apply", "C-peptide in hypoglycemia workup", ["SDL5", "L10"]), src="B",
  search="C-peptide insulinoma factitious insulin hypoglycemia proinsulin")
q(37, ["ถูก — SU จับ SUR1 → ปิด K-ATP channel → depolarize → Ca²⁺ เข้า → insulin หลั่ง", "SU ไม่เปลี่ยน ATP (glucose ทำ ATP ↑ เพื่อปิด channel)", "SU กระตุ้นการหลั่ง ไม่ใช่การสร้าง vesicle", "Ca²⁺ influx ↑ ไม่ใช่ ↓", "SU ทำให้เกิด depolarization"],
  "Sulfonylurea ปิด ATP-sensitive K⁺ channel (SUR1) บน β cell → insulin secretion ↑",
  "• Glucose → ATP ↑ → K-ATP ปิด → depolarization → VGCC เปิด → Ca²⁺ → exocytosis\n• SU/meglitinide ข้าม step ATP ไปปิด channel ตรง → หลั่งแม้น้ำตาลต่ำ → hypoglycemia (ดูข้อ 45)\n• Diazoxide เปิด K-ATP → ลด insulin (ใช้ใน insulinoma)\nTrap: B/D/E เป็นทิศตรงข้ามของแต่ละ step",
  ("pharmacology", "understand", "Sulfonylurea mechanism", ["L11", "L10"]), style="both",
  mech=["SU จับ SUR1", {"s": "K-ATP channel ปิด", "answer": True}, "β cell depolarization", "Voltage-gated Ca²⁺ channel เปิด → Ca²⁺ ↑", "Insulin exocytosis ↑"],
  src="A", search="sulfonylurea SUR1 ATP-sensitive potassium channel beta cell depolarization insulin secretion")
q(38, ["ถูก — T2DM: insulin resistance ที่ peripheral tissue (+ β-cell dysfunction ตามมา)", "Monogenic (MODY) — onset < 25 ปี, autosomal dominant หลายรุ่น", "Autoimmune = T1DM — มักอายุน้อย, ketosis"],
  "ชาย 45 ปี อาการ polyuria/polydipsia หลายเดือน + พ่อเป็น T2DM → T2DM: insulin resistance",
  "• T2DM: insulin resistance (กล้ามเนื้อ ตับ ไขมัน) + relative insulin deficiency; polygenic + obesity\n• T1DM: autoimmune ทำลาย β cell (anti-GAD, ICA) → absolute insulin deficiency\n• MODY: single gene (HNF1A, GCK) → insulin secretion ↓\nTrap: ประวัติครอบครัวไม่ได้แปลว่า monogenic — T2DM เป็น polygenic ที่ heritability สูง",
  ("pathology", "understand", "T2DM pathogenesis", ["SDL4", "CC3"]), src="A",
  search="type 2 diabetes insulin resistance peripheral tissue family history pathogenesis MODY")
q(40, ["DKA: ketone +, pH < 7.3, glucose มักไม่ถึง 900", "น้ำตาลสูงมาก ไม่ใช่ต่ำ", "ถูก — glucose > 600, osmolality > 320, ไม่มี ketoacidosis", "Chronic complication ไม่ใช่ภาวะเฉียบพลัน", "Lactate ↑ จาก hypoperfusion/metformin — โจทย์บอกไม่มี"],
  "เบาหวาน + glucose 900 mg/dL + ไม่มี ketone/acid → Hyperglycemic hyperosmolar state (HHS)",
  "• HHS: glucose > 600 mg/dL, effective osmolality > 320 mOsm/kg, dehydration รุนแรง, altered mental status, ketone น้อย\n• Insulin ยังพอกด lipolysis/ketogenesis แต่ไม่พอคุมน้ำตาล\n• พบใน T2DM ผู้สูงอายุ, เกิดช้าหลายวัน–สัปดาห์\nTrap: โจทย์จำมาเขียน 'no lactic acid in urine' — ความหมายคือไม่มี ketone/acidosis",
  ("clinical", "apply", "HHS vs DKA", ["SDL4", "CC3"]), src="C",
  search="hyperglycemic hyperosmolar state HHS glucose 600 osmolality DKA ketone")
q(45, ["ใช้เดี่ยวไม่ทำ hypoglycemia (ถ้าเกิดต้องแก้ด้วย glucose ไม่ใช่ sucrose)", "GLP-1 RA กระตุ้น insulin แบบ glucose-dependent → เสี่ยงต่ำ", "ถูก — sulfonylurea (long-acting, ขับทางไต) → hypoglycemia รุนแรง", "Dopamine agonist (quick-release) — เสี่ยงต่ำ", "SGLT2 inhibitor — เสี่ยงต่ำ"],
  "T2DM ได้ยาตัวเดียวแล้วหมดสติ glucose 40 mg/dL → Glibenclamide (sulfonylurea)",
  "• ยาที่ทำ hypoglycemia: insulin, sulfonylurea, meglitinide\n• Glibenclamide: ฤทธิ์ยาว, active metabolite ขับทางไต → ระวังผู้สูงอายุ/CKD\n• ยาเสี่ยงต่ำ: metformin, TZD, DPP-4i, GLP-1 RA, SGLT2i, α-glucosidase inhibitor\nTrap: ทุกยาเบาหวานเสริม hypoglycemia ได้ถ้าใช้ร่วม SU/insulin — ข้อนี้ใช้ยาตัวเดียว",
  ("pharmacology", "recall", "Antidiabetic drugs: hypoglycemia risk", ["L11"]), src="C",
  search="glibenclamide sulfonylurea hypoglycemia risk antidiabetic drugs")
q(50, ["ถูก — ขาด insulin → lipolysis ↑ + glucagon ↑ → ketogenesis ↑", "Glycogenolysis ↑ (ไม่มี insulin ยับยั้ง)", "", "Protein breakdown ↑ ไม่ใช่ synthesis", ""],
  "T1DM = absolute insulin deficiency → lipolysis ↑ → FFA ไปตับ → ketogenesis ↑",
  "• Insulin ↓ + glucagon ↑: glycogenolysis ↑, gluconeogenesis ↑, lipolysis ↑, proteolysis ↑, ketogenesis ↑\n• Malonyl-CoA ↓ → CPT-1 ไม่ถูกยับยั้ง → β-oxidation → ketone body\n• ผลสุดท้าย: hyperglycemia + DKA\nTrap: ทุกตัวเลือกที่เป็น anabolic (synthesis, ↓ breakdown) คือผลของ insulin — ทิศตรงข้าม",
  ("physiology", "understand", "Metabolic effects of insulin deficiency", ["L10", "SDL3", "SDL4"]), style="both",
  mech=["T1DM: β cell ถูกทำลาย", "Insulin ↓, glucagon/insulin ratio ↑", "Hormone-sensitive lipase ↑ → FFA ไปตับ", {"s": "Ketogenesis ↑", "answer": True}, "Ketoacidosis"],
  src="A", search="type 1 diabetes insulin deficiency ketogenesis lipolysis glucagon metabolic effects")
q(51, ["เสนอ — reverse cholesterol transport: HDL รับ cholesterol ที่ efflux จาก macrophage/foam cell กลับไปตับ (ข้อความตัวเลือกจำมาไม่ครบ)", "ตามเฉลย — แต่การเปลี่ยน cholesterol เป็น bile acid เป็นงานของตับ (CYP7A1) ไม่ใช่ HDL", "ทิศตรงข้าม — LDL นำ cholesterol ไป peripheral tissue", "ส่งเสริม atherosclerosis — HDL ลด adhesion molecule", "HDL ลด inflammation ของ macrophage"],
  "บทบาทหลักของ HDL ที่ป้องกัน atherosclerosis = reverse cholesterol transport (นำ cholesterol จากผนังหลอดเลือดกลับไปตับ)",
  "• ABCA1/ABCG1: cholesterol efflux จาก macrophage → HDL → LCAT esterify → SR-B1 ที่ตับ (หรือผ่าน CETP ไป LDL/VLDL)\n• ตับขับออกทาง bile (cholesterol/bile acid)\n• HDL ยังมีฤทธิ์ antioxidant (PON1) ลด oxidized LDL และ anti-inflammatory\nTrap: B คือขั้นสุดท้ายของเส้นทางที่ตับทำ — ไม่ใช่ฤทธิ์ของ HDL เอง",
  ("physiology", "understand", "HDL reverse cholesterol transport", ["L12", "SDL7"]),
  src="B", status="source_disagree", proposed="A",
  note="เฉลยวง B (convert cholesterol to bile) แต่โน้ตในเฉลยเองไฮไลต์ 'reverse cholesterol transport' ซึ่งตรงกับ A; ตัวเลือกจำมาไม่ครบ",
  search="HDL reverse cholesterol transport cholesterol efflux macrophage ABCA1 LCAT liver atherosclerosis")
q(52, ["TG 500 เริ่มเสี่ยง (เกณฑ์เริ่มรักษา) แต่ pancreatitis มักเกิดเมื่อ > 1000", "เสนอ — TG > 1000 mg/dL ทำให้ acute pancreatitis", "LDL สูงทำ atherosclerosis ไม่ใช่ pancreatitis", "Cholesterol ไม่ทำ pancreatitis", "Cholesterol ไม่ทำ pancreatitis"],
  "Hypertriglyceridemia-induced pancreatitis: TG > 1000 mg/dL (chylomicron ↑) → ตอบ TG 1200",
  "• Chylomicron อุดตัน capillary ตับอ่อน + lipase ย่อย TG → FFA ทำลายเนื้อเยื่อ\n• TG ≥ 500: เริ่มยา fibrate เพื่อป้องกัน pancreatitis · > 1000: เสี่ยงสูง\n• สาเหตุ: LPL/apoC-II deficiency, uncontrolled DM, alcohol, estrogen\nTrap: cholesterol สูงแค่ไหนก็ไม่ทำ pancreatitis",
  ("clinical", "apply", "Hypertriglyceridemia and pancreatitis", ["SDL6", "SDL8", "CC4"]),
  status="drafted", proposed="B", note="ไฟล์เฉลยไม่มีวงคำตอบข้อนี้ — เสนอจากความรู้",
  search="hypertriglyceridemia acute pancreatitis triglyceride 1000 chylomicron")
q(55, ["ถูก — siRNA ยับยั้ง mRNA ของ PCSK9 ในตับ → ลดการ 'สร้าง' PCSK9", "mAb จับ PCSK9 ในเลือด — ไม่ลดการสร้าง", "Statin กลับทำ PCSK9 expression ↑ (ผ่าน SREBP-2)", "Bile acid sequestrant", ""],
  "ต้องการยาที่ลดการสร้าง PCSK9 → Inclisiran (siRNA) — ต่างจาก alirocumab/evolocumab ที่เป็น mAb จับ PCSK9",
  "• PCSK9 จับ LDL receptor → พา receptor ไปทำลายใน lysosome → LDL-C ↑\n• PCSK9 inhibitor: mAb (alirocumab, evolocumab) block binding · siRNA (inclisiran) ↓ synthesis ฉีดปีละ 2 ครั้ง\n• ใช้ใน FH หรือ LDL ไม่ถึงเป้าหลัง statin + ezetimibe\nTrap: ทั้ง B และ A เป็น 'PCSK9 inhibitor' — คำว่า lower synthesis ชี้ siRNA",
  ("pharmacology", "understand", "PCSK9 inhibitors: mAb vs siRNA", ["L13"]), src="A",
  search="inclisiran siRNA PCSK9 alirocumab evolocumab monoclonal antibody LDL receptor familial hypercholesterolemia")
q(57, ["ถูก — PTH กระตุ้น 1α-hydroxylase (CYP27B1) ที่ proximal tubule", "FGF-23 ยับยั้ง 1α-hydroxylase และเพิ่ม 24-hydroxylase", "24-hydroxylase ทำให้ vitamin D หมดฤทธิ์ (24,25(OH)2D)", "Ca²⁺ สูงกด PTH → 1,25D ↓", "PO4 สูง → FGF-23 ↑ → 1,25D ↓"],
  "PTH (และ PO4 ต่ำ) กระตุ้น 1α-hydroxylase → 1,25(OH)2D3 ↑",
  "• 25(OH)D (ตับ) → 1,25(OH)2D (ไต, 1α-hydroxylase)\n• กระตุ้น: PTH, hypophosphatemia, hypocalcemia (ผ่าน PTH)\n• ยับยั้ง: FGF-23, 1,25D เอง (negative feedback), Ca/PO4 สูง\nTrap: hyperphosphatemia ยับยั้ง — hypophosphatemia ต่างหากที่กระตุ้น",
  ("physiology", "recall", "Regulation of 1α-hydroxylase", ["L14"]), style="both",
  mech=["Ca²⁺ ↓ → PTH ↑", {"s": "PTH กระตุ้น 1α-hydroxylase (CYP27B1)", "answer": True}, "25(OH)D → 1,25(OH)2D ↑", "ดูดซึม Ca/PO4 ที่ลำไส้ ↑"],
  src="A", search="PTH 1 alpha hydroxylase CYP27B1 calcitriol FGF23 24-hydroxylase vitamin D regulation")
q(58, ["Calcitonin ↓ จะทำให้ Ca ↑ (และบทบาทใน human น้อย) — ไม่ทำ hypocalcemia", "ถูก — PTH ↓ → bone resorption ↓ (+ renal Ca reabsorption ↓, 1,25D ↓) → hypocalcemia", "ไม่ใช่กลไกหลักของ hypocalcemia หลังผ่าตัด", "PTH ↓ → 1,25D ↓ ไม่ใช่ ↑", ""],
  "ผ่าตัด thyroid แล้ว parathyroid เสียหาย → hypoparathyroidism → PTH ↓ → bone resorption ↓ → hypocalcemia (tetany, arrhythmia)",
  "• PTH ↓: bone resorption ↓, Ca reabsorption ที่ DCT ↓, PO4 excretion ↓ (PO4 ↑), 1,25D ↓\n• Hypocalcemia: perioral numbness, Chvostek/Trousseau, tetany, QT prolong → arrhythmia\n• รักษา: Ca gluconate IV, calcitriol\nTrap: โจทย์ล่อด้วย thyroidectomy → calcitonin ↓ แต่ calcitonin ↓ ไม่ทำ Ca ต่ำ",
  ("physiology", "apply", "Post-thyroidectomy hypoparathyroidism", ["L14", "L04"]), style="both",
  mech=["Thyroidectomy ทำลาย parathyroid", "PTH ↓", {"s": "Bone resorption ↓ + renal Ca reabsorption ↓ + 1,25D ↓", "answer": True}, "Hypocalcemia", "Neuromuscular excitability ↑ → spasm, arrhythmia"],
  src="B", search="hypoparathyroidism post thyroidectomy hypocalcemia PTH bone resorption tetany")
q(59, ["Ca ต่ำ → PTH ↑ + CaSR ไม่ถูกกระตุ้น → reabsorption ↑", "ถูก — ยับยั้ง NKCC2 ที่ TAL → lumen-positive voltage ↓ → paracellular Ca/Mg reabsorption ↓", "PTH ↑ Ca reabsorption ที่ DCT", "Vitamin D เพิ่ม Ca reabsorption", "ไม่เกี่ยวกับการดูดกลับที่ไต"],
  "Loop diuretic ยับยั้ง Na-K-2Cl ที่ thick ascending limb → ดูด Ca กลับ ↓ → calciuria (ใช้รักษา hypercalcemia)",
  "• TAL: NKCC2 + K⁺ recycling (ROMK) → lumen positive → Ca²⁺/Mg²⁺ ผ่าน paracellular (claudin-16)\n• DCT: PTH → TRPV5 → transcellular Ca reabsorption\n• Thiazide → Ca reabsorption ↑ (ใช้ใน hypercalciuria/stone)\nTrap: hyperparathyroidism มี hypercalciuria จาก filtered load ↑ แต่ PTH เองเพิ่มการดูดกลับ",
  ("physiology", "understand", "Renal calcium handling: loop vs thiazide", ["L14"]), style="both",
  mech=["Loop diuretic ยับยั้ง NKCC2 ที่ TAL", "K⁺ recycling ↓", "Lumen-positive transepithelial voltage ↓", {"s": "Paracellular Ca²⁺ reabsorption ↓", "answer": True}],
  src="B", search="loop diuretic furosemide thick ascending limb NKCC2 paracellular calcium reabsorption lumen positive voltage")
q(60, ["Estrogen ↓ → OPG ↓ (ไม่ใช่ ↑)", "TRAP เป็น marker ของ osteoclast ที่ ↑ ตามมา — ผลปลายทาง ไม่ใช่กลไกต้นเหตุ", "Estrogen ↓ → RANKL ↑ (ไม่ใช่ ↓)", "ถูก — ขาด estrogen → RANKL ↑ (+ OPG ↓) → osteoclastogenesis ↑", "NFATc1 อยู่ปลายทางของ RANK signaling — ผลตามมา"],
  "Postmenopausal osteoporosis: estrogen ↓ → RANKL ↑/OPG ↓ (+ IL-1, IL-6, TNF ↑) → osteoclast ↑ → bone resorption > formation",
  "• Osteoblast/stromal cell สร้าง RANKL + M-CSF → RANK บน preosteoclast → NFATc1 → osteoclast\n• OPG = decoy receptor จับ RANKL\n• Estrogen: ↓ RANKL, ↑ OPG, ส่งเสริม osteoclast apoptosis\nTrap: B, E ก็เพิ่มจริงแต่เป็นผลปลายทาง — ข้อถามกลไก (upstream) จึงเลือก RANKL",
  ("pathology", "understand", "Postmenopausal osteoporosis: RANKL/OPG", ["SDL9", "CC5"]), src="D",
  review="B (TRAP ↑) และ E (NFATc1 ↑) ก็เกิดจริงในภาวะนี้ แต่เป็นผลปลายทาง — ยืนเฉลย D",
  search="estrogen deficiency postmenopausal osteoporosis RANKL osteoprotegerin osteoclast NFATc1")
q(61, ["ถูก — estrogen ↓ การสร้าง RANKL จาก osteoblast/T cell", "Estrogen ออกฤทธิ์ที่ RANKL/OPG เป็นหลัก ไม่ใช่การแสดงออกของ RANK", "Estrogen ↑ OPG → OPG จับ RANKL มากขึ้น — จริงเช่นกัน (กำกวม)", "ทิศตรงข้าม", "ทิศตรงข้าม — estrogen ลด RANK–RANKL"],
  "HRT (estrogen) → RANKL ↓ + OPG ↑ → osteoclast ↓ → ลด bone resorption",
  "• Estrogen ↓ RANKL, ↑ OPG, ↓ IL-1/IL-6/TNF-α, ↑ osteoclast apoptosis\n• Denosumab = anti-RANKL mAb (ทำงานเหมือน OPG)\n• HRT ไม่ใช่ยาหลักสำหรับ osteoporosis เพราะเสี่ยง VTE, breast cancer\nTrap: C ก็เป็นผลของ OPG ↑ — เฉลยไฮไลต์ทั้ง A และ C แต่วงหลักที่ A",
  ("pharmacology", "understand", "Estrogen/HRT effect on bone", ["SDL9", "CC5"]), src="A",
  review="ไฟล์เฉลยไฮไลต์ทั้ง A และ C (estrogen → OPG ↑ ทำให้ RANKL-OPG interaction ↑ ได้จริง) — ยืนเฉลย A",
  search="hormone replacement therapy estrogen RANKL osteoprotegerin osteoclast postmenopausal osteoporosis")
q(64, ["ถูก — prolactinoma: prolactin ↑ กด GnRH → LH/FSH ↓ → libido ↓; macroadenoma กด optic chiasm", "TSH-oma พบน้อย อาการ hyperthyroid", "Gonadotroph adenoma ส่วนใหญ่ non-functioning", "Cushing disease — อาการ cortisol เกิน", "LH ↑ จะทำ testosterone ↑ ไม่ใช่ libido ↓"],
  "ชาย + ปวดหัว + ตามัว (กด chiasm) + libido ลด → prolactinoma (functioning pituitary adenoma ที่พบบ่อยสุด)",
  "• Prolactin ↑ → GnRH ↓ → hypogonadotropic hypogonadism: ชาย libido ↓, ED; หญิง amenorrhea, galactorrhea\n• ผู้ชายมักมาช้าเป็น macroadenoma → mass effect (bitemporal hemianopia, headache)\n• รักษา: dopamine agonist (cabergoline, bromocriptine)\nTrap: non-functioning macroadenoma ก็ทำ prolactin สูงเล็กน้อย (stalk effect)",
  ("clinical", "apply", "Prolactinoma", ["L07", "SDL1", "SDL2"]), src="A",
  search="prolactinoma hyperprolactinemia decreased libido headache visual field pituitary adenoma")
q(65, ["ถูก — primary adrenal insufficiency: cortisol ↓ (+ aldosterone ↓) → อ่อนเพลีย น้ำหนักลด BP ต่ำ", "Cortisol สูง", "Weight loss ได้ แต่ cortisol ไม่ต่ำ", "Fatigue ได้ แต่ weight gain, cortisol ไม่ต่ำ", "Polyuria/polydipsia"],
  "Fatigue + ผอม + ความดันต่ำ + cortisol ต่ำ → Addison disease",
  "• Primary (Addison): cortisol ↓ + aldosterone ↓ → hyponatremia, hyperkalemia, hypotension; ACTH ↑ → hyperpigmentation\n• Secondary (ACTH ↓): ไม่มี hyperpigmentation, aldosterone ปกติ\n• ยืนยัน: ACTH stimulation test (cosyntropin)\nTrap: secondary AI ก็ cortisol ต่ำ — โจทย์ไม่ให้ ACTH จึงเลือกชื่อโรคที่ตรงที่สุด",
  ("clinical", "recall", "Adrenal insufficiency (Addison)", ["CC2", "SDL1"]), src="A",
  search="Addison disease primary adrenal insufficiency low cortisol hypotension weight loss hyperpigmentation")
q(69, ["ช่วยลดน้ำตาลทางอ้อมแต่ไม่ใช่กลไกที่ทำให้ปกติ", "เสนอ — β cell ชดเชยโดยหลั่ง insulin ↑ (compensatory hyperinsulinemia) → น้ำตาลยังปกติ", "ตามเฉลย (ผู้ทำเฉลยไม่แน่ใจ) — glucosuria เกิดเมื่อ glucose เกิน renal threshold ~180 คือผิดปกติแล้ว", "สมองใช้ glucose ผ่าน GLUT1/3 ไม่ขึ้นกับ insulin — ไม่เพิ่มขึ้น", "ไม่ใช่การปรับตัวของร่างกาย"],
  "ใน insulin resistance ที่น้ำตาลยังปกติ เป็นเพราะ β cell หลั่ง insulin มากขึ้นชดเชย (hyperinsulinemia) — เมื่อ β cell ชดเชยไม่ไหวจึงเป็น T2DM",
  "• Insulin resistance → ต้องใช้ insulin มากขึ้นเพื่อนำ glucose เข้ากล้ามเนื้อ/กด HGP\n• ระยะ compensated: insulin ↑, glucose ปกติ → ระยะ IGT/IFG → T2DM เมื่อ β cell ล้ม\n• Glucosuria เป็นทางออกเมื่อ glucose เกิน renal threshold (หรือจากยา SGLT2i)\nTrap: C ถูกถ้าโจทย์เป็นเรื่อง SGLT2 inhibitor — โจทย์จำมาไม่ได้ระบุยา",
  ("physiology", "understand", "Compensatory hyperinsulinemia", ["SDL3", "L10", "SDL4"]),
  src="C", status="source_disagree", proposed="B",
  note="ผู้ทำเฉลยเขียน 'ไม่แน่ใจ' ข้างข้อ; ทาง physiology กลไกที่ทำให้น้ำตาลปกติใน insulin resistance คือ insulin secretion ↑",
  search="insulin resistance compensatory hyperinsulinemia beta cell normal glucose renal threshold glucosuria")
q(71, ["VLDL ขน TG ที่ตับสร้าง (~55–65%) — รองลงมา", "IDL — TG ลดลงแล้ว", "HDL — protein/phospholipid สูงสุด, TG น้อย", "LDL — cholesterol เป็นหลัก", "เสนอ — chylomicron มี TG ~85–90% นำ TG จากอาหารไปเก็บที่ adipose/ใช้ที่กล้ามเนื้อ"],
  "Lipoprotein ที่ขน TG (พลังงานสะสม) มากที่สุดไปให้เซลล์ = Chylomicron (exogenous TG)",
  "• Density ↑ ตามสัดส่วน protein: chylomicron < VLDL < IDL < LDL < HDL\n• TG มากสุด: chylomicron > VLDL · cholesterol มากสุด: LDL · protein มากสุด: HDL\n• LPL (apoC-II) ที่ capillary ของ adipose/muscle ย่อย TG → FFA เข้าเซลล์\nTrap: VLDL ก็ขน TG เข้าเซลล์ — ถ้าโจทย์จริงถาม endogenous TG คำตอบคือ A",
  ("biochemistry", "recall", "Lipoprotein composition", ["L12"]),
  status="drafted", proposed="E", note="ไฟล์เฉลยจบที่ข้อ 71 ตัวเลือก A — ไม่มีวงคำตอบ (โน้ตเขียนเพียง '= Triglyceride')",
  review="ไม่มีเฉลย — เสนอ E (chylomicron, TG สูงสุด); A (VLDL) เป็นไปได้ถ้าหมายถึง endogenous TG",
  search="lipoprotein composition chylomicron VLDL triglyceride content lipoprotein lipase")
q(75, ["เสนอ — modeling เปลี่ยนขนาดและรูปร่างกระดูกระหว่างเติบโต (formation/resorption คนละตำแหน่ง ไม่ coupled)", "Remodeling = ทดแทนกระดูกเก่า (coupled resorption → formation) ไม่เปลี่ยนรูปร่าง", "Periosteal apposition เพิ่มความกว้าง — เป็นส่วนหนึ่งของ modeling", "ไม่เกี่ยวข้อง", "ไม่เกี่ยวข้อง"],
  "การเปลี่ยนขนาด/รูปร่างของกระดูกระหว่างเติบโต = Bone modeling",
  "• Modeling: ช่วงเติบโต, osteoblast/osteoclast ทำงานคนละผิว → กระดูกใหญ่ขึ้น/เปลี่ยนรูป\n• Remodeling: ตลอดชีวิต, BMU, coupled (resorption → reversal → formation) ซ่อม microdamage, คุม Ca\n• Longitudinal growth = endochondral ossification ที่ growth plate\nTrap: apposition คือกลไกย่อยของ modeling — คำถามถามภาพรวม",
  ("physiology", "recall", "Bone modeling vs remodeling", ["SDL9"]),
  status="drafted", proposed="A", note="ไฟล์เฉลยไม่มีหน้าข้อ 72–75 — เสนอจากความรู้",
  search="bone modeling remodeling growth shape size apposition basic multicellular unit")

out = os.path.join(os.path.dirname(__file__), "51_MCQ_a.json")
json.dump(Q, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
meta = {"recall_topics": [
    {"n": 15, "topic": "Hyperthyroid ได้ Lugol solution — iodide ขนาดสูงยับยั้งการหลั่ง/สร้าง (Wolff–Chaikoff) ใช้ก่อนผ่าตัด", "lecture_guess": ["L05"]},
    {"n": 18, "topic": "CAH จาก 11β-hydroxylase deficiency: DOC ↑ → HTN, hypokalemia; androgen ↑", "lecture_guess": ["CC2"]},
    {"n": 33, "topic": "ผลของ insulin (ไม่มีโจทย์): lipolysis ↓, glycogenolysis ↓, ketogenesis ↓, protein synthesis ↑, GLUT4 ↑", "lecture_guess": ["L10"]},
    {"n": 43, "topic": "เบาหวาน + UTI → SGLT2 inhibitor (dapagliflozin) ADR: genitourinary infection", "lecture_guess": ["L11"]},
    {"n": 53, "topic": "Small dense LDL — atherogenic สูงสุด", "lecture_guess": ["L12", "SDL6"]},
    {"n": 63, "topic": "Raloxifene (SERM): agonist ที่กระดูก, antagonist ที่เต้านม", "lecture_guess": ["CC5"]},
    {"n": 74, "topic": "Estrogen deficiency osteoporosis: RANKL ↑ / OPG ↓ (คล้ายข้อ 60)", "lecture_guess": ["SDL9", "CC5"]}],
    "recall_note": "ชุดจำมา 75 ข้อ: ใช้ได้ 32 ข้อ; ว่าง 36 ข้อ; ข้อ 15, 18, 33, 43, 53, 63, 74 มีแค่หัวข้อ/ตัวเลือกเดียว (เก็บเป็นหัวข้อ); ไฟล์เฉลยจบที่ข้อ 71A (52, 71, 75 ไม่มีเฉลย)"}
json.dump(meta, open(os.path.join(os.path.dirname(__file__), "51_MCQ.meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(Q), "questions")
