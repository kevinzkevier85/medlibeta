# Endocrine linkbook = one map + cross-lecture layers + What-if  ->  data/map/map.json
#   python Output/data/map/map_src.py && python Output/tools/build_map.py
# ต่อเติมทีละรุ่น: Q(...) ใส่โหนดเดิมก่อน → สร้าง N(...) ใหม่เมื่อไม่มีเรื่องที่ใช้ได้
# lec = ชิ้นความรู้จากแต่ละ Lecture: (role, lecture, page_from, page_to, what) — role: anat/physio/path/lab/pharm/clinical
# chain step: "ข้อความ" (↑ ↓ ถูกระบายสี) — ขึ้นต้น "⤷ " = แขนงย่อย
import json, os

HERE = os.path.dirname(__file__)
DOMAINS = [
    ("basic", "พื้นฐานฮอร์โมน", "ชนิดฮอร์โมน · receptor · signaling"),
    ("hp", "Hypothalamus–Pituitary", "portal system · GH · prolactin · pituitary tests"),
    ("thy", "Thyroid", "การสร้าง · TFT · ยา · tumor"),
    ("adr", "Adrenal", "HPA axis · insufficiency · CAH · mineralocorticoid · ยา steroid"),
    ("glu", "Glucose & DM", "insulin action · ขาด insulin · ชนิด/lab DM · crisis"),
    ("dmdrug", "ยาเบาหวาน", "secretagogue · sensitizer · ADR"),
    ("lip", "Lipid & atherosclerosis", "lipoprotein pathway · plaque · ยาลดไขมัน"),
    ("bone", "Calcium & bone", "PTH/vit D · bone cells · osteoporosis"),
]
ROLE = {"anat": "Anatomy", "physio": "Physio", "bio": "Biochem", "path": "Patho", "lab": "Lab", "pharm": "Pharm", "clin": "Clinical"}
NODES, ORDER = {}, []


def N(id, d, t, core, lec=(), chain=None, pts=None, trap=None, links=()):
    NODES[id] = {"id": id, "d": d, "t": t, "core": core,
                 "lec": [{"role": ROLE[r], "L": L, "p": [a, b], "what": w} for r, L, a, b, w in lec],
                 "chain": chain or [], "pts": pts or [], "trap": trap, "links": list(links), "q": []}
    ORDER.append(id)


def Q(id, set_id, n, ask, ans):
    NODES[id]["q"].append({"set": set_id, "n": str(n), "ask": ask, "ans": ans})


WHATIF = []


def W(node, set_id, n, base, variant, kw, ans, why):
    """variant ใช้ [[...]] ครอบคำที่เปลี่ยน"""
    WHATIF.append({"node": node, "set": set_id, "n": str(n), "base": base, "variant": variant, "kw": kw, "ans": ans, "why": why})


# ======================================================================= พื้นฐาน
N("hclass", "basic", "ชนิดฮอร์โมน: peptide · steroid · amine",
  "ชนิดฮอร์โมนกำหนดวิธีสร้าง เก็บ ขนส่ง และ receptor",
  [("physio", "L01", 8, 10, "Classification + peptide: prepro → pro → hormone เก็บใน granule"),
   ("physio", "L01", 24, 24, "Peptide → membrane receptor")],
  ["Peptide: ER (signal peptide) → Golgi → granule → exocytosis เมื่อถูกกระตุ้น", "Steroid: cholesterol → สร้างแล้วหลั่งทันที (ไม่เก็บ) → จับ protein ในเลือด → intracellular receptor",
   "Amine: catecholamine (คล้าย peptide) · thyroid hormone (คล้าย steroid)"],
  ["Peptide: insulin, glucagon, PTH, GH, ACTH, ADH", "Steroid: cortisol, aldosterone, sex steroid, 1,25(OH)2D"],
  "Thyroid hormone สร้างบน thyroglobulin แต่ไม่ใช่ prepro → pro hormone", ["receptor"])
Q("hclass", "52_MCQ", 1, "Preprohormone → prohormone → active", "Glucagon (peptide)")

N("receptor", "basic", "Receptor & signaling",
  "เลือก receptor class จากชนิดฮอร์โมน แล้วไล่ second messenger",
  [("physio", "L01", 21, 29, "GPCR (Gs/Gi/Gq) · RTK · JAK-associated · nuclear receptor"),
   ("physio", "L10", 6, 6, "Insulin receptor α2β2 → autophosphorylation → IRS"),
   ("pharm", "L07", 4, 4, "GH receptor → JAK2-STAT")],
  ["Ligand จับ RTK", "Dimerization", "Autophosphorylation ของ tyrosine", "Adaptor (IRS, SH2) → PI3K/Akt หรือ MAPK"],
  ["RTK: insulin, IGF-1", "JAK: GH, PRL, leptin, EPO", "GPCR Gs: glucagon, PTH, TSH, ACTH, β", "Nuclear: steroid, T3, vit D"],
  "GH receptor phosphorylate tyrosine ได้ แต่ kinase มาจาก JAK2 ไม่ใช่ receptor เอง", ["hclass", "insact", "ghigf"])
Q("receptor", "52_MCQ", 2, "Receptor ที่กลไกเหมือน insulin receptor", "IGF-1 receptor (RTK)")
Q("receptor", "52_MCQ", 4, "RTK เติม phosphate ที่ tyrosine ของตัวเอง", "Autophosphorylation")

# ======================================================================= Hypothalamus–pituitary
N("portal", "hp", "Hypophyseal portal system",
  "Releasing hormone จาก hypothalamus ไป anterior pituitary ทางเลือด ไม่ใช่ทางเส้นประสาท",
  [("anat", "L02", 12, 12, "Superior hypophyseal a. → primary plexus → portal veins → secondary plexus"),
   ("physio", "L03", 16, 17, "CRH → corticotroph → ACTH")],
  ["Hypothalamus หลั่ง CRH ที่ median eminence", "Primary capillary plexus", "Hypophyseal portal veins", "Secondary plexus ใน anterior pituitary", "Corticotroph หลั่ง ACTH"],
  ["Inferior hypophyseal a. → posterior pituitary (ADH, oxytocin จาก axon)"],
  "Portal vein อุดตัน → anterior pituitary ขาด releasing hormone; posterior pituitary ยังทำงาน", ["hpa", "pittest"])
Q("portal", "52_MCQ", 6, "อุดตันหลอดเลือดไหนทำให้ส่ง ACTH ไม่ได้", "Hypophyseal portal vein")

N("ghigf", "hp", "GH – IGF-1 axis",
  "GHRH/somatostatin → GH → ตับสร้าง IGF-1 → growth plate",
  [("physio", "L03", 18, 21, "Somatotrope, GH effects, gigantism vs acromegaly"),
   ("pharm", "L07", 3, 9, "GH axis, somatropin, mecasermin"), ("pharm", "L07", 13, 16, "Octreotide, pegvisomant (acromegaly)"),
   ("lab", "SDL1", 37, 39, "Pituitary function tests")],
  ["GHRH ↑ (somatostatin ↓)", "GH ↑", "GH receptor (JAK2) ที่ตับ", "IGF-1 ↑", "Chondrocyte proliferation → สูงขึ้น", "⤷ IGF-1 feedback กด GH (ผ่าน somatostatin)"],
  ["GH deficiency: GH ↓ IGF-1 ↓ → ให้ somatropin", "GH insensitivity (Laron): GH ↑ IGF-1 ↓ → ให้ mecasermin",
   "GH excess: ก่อน epiphysis ปิด = gigantism, หลังปิด = acromegaly → octreotide/pegvisomant"],
  "Screening GH ใช้ IGF-1 (GH หลั่งเป็น pulse); ยืนยัน acromegaly ด้วย OGTT ไม่กด GH", ["receptor", "pittest", "prl"])
Q("ghigf", "52_MCQ", 8, "เด็กเตี้ยโตช้า: ฮอร์โมนเปลี่ยนอย่างไร", "IGF-1 ↓")
Q("ghigf", "52_MCQ", 28, "IGF-1 ต่ำทั้งที่ GH ปกติ/สูง → ยาทางเลือก", "Mecasermin (rhIGF-1)")
Q("ghigf", "52_MCQ", 32, "มือเท้าโต prognathism ในผู้ใหญ่", "GH excess (acromegaly)")

N("prl", "hp", "Prolactin & dopamine",
  "Dopamine (PIH) กด lactotroph ผ่าน D2 — ตัว 'เบรก' หลักของ prolactin",
  [("physio", "L03", 22, 23, "Lactotroph: dopamine inhibition"), ("pharm", "L07", 29, 31, "Prolactin, dopamine agonists")],
  ["Dopamine จาก hypothalamus", "D2 receptor (Gi) บน lactotroph", "cAMP ↓", "Prolactin ↓"],
  ["Hyperprolactinemia: galactorrhea, amenorrhea (GnRH ↓)", "Cabergoline > bromocriptine (half-life ยาว, ADR น้อย)", "D2 antagonist (antipsychotic, metoclopramide) → prolactin ↑"],
  "Stalk compression → dopamine มาไม่ถึง → prolactin ↑ (ฮอร์โมนอื่นลด)", ["ghigf", "portal"])
Q("prl", "52_MCQ", 29, "Cabergoline ออกฤทธิ์อย่างไร", "D2 agonist → prolactin ↓")

N("pittest", "hp", "Dynamic tests: แยกระดับ hypothalamus / pituitary / end-organ",
  "ให้ตัวกระตุ้นของ 'ชั้นบน' แล้วดูว่า 'ชั้นล่าง' ตอบสนองไหม",
  [("lab", "SDL1", 17, 19, "CRH stimulation test"), ("lab", "SDL1", 37, 39, "Combined (triple) pituitary stimulation"),
   ("lab", "L08", 17, 19, "ACTH (cosyntropin) test, CRH test")],
  ["ACTH ต่ำ + cortisol ต่ำ", "ให้ CRH", "⤷ ACTH ไม่ขึ้น → pituitary (secondary)", "⤷ ACTH ขึ้น → hypothalamus (tertiary)"],
  ["ACTH stimulation: primary AI ไม่ตอบสนอง", "Triple (insulin + TRH + GnRH): panhypopituitarism ไม่ตอบสนอง", "Suppression test (dexamethasone) ใช้กับภาวะ 'เกิน'"],
  "Stimulation test → ภาวะขาด; suppression test → ภาวะเกิน", ["hpa", "ai", "portal", "ghigf"])
Q("pittest", "52_MCQ", 53, "Cortisol + ACTH ต่ำ แยก pituitary vs hypothalamus", "CRH stimulation test")
Q("pittest", "52_MCQ", 61, "T4, cortisol, testosterone ต่ำ + trophic hormone ต่ำ → ผล test", "Triple stimulation: no response")

N("adh", "hp", "ADH (vasopressin) & diabetes insipidus",
  "ADH มาจาก supraoptic nucleus ลงมาเก็บที่ posterior pituitary แล้วออกฤทธิ์ที่ V2 ของ collecting duct",
  [("anat", "L02", 13, 13, "Pars nervosa: supraoptic → ADH, paraventricular → oxytocin (Herring body)"),
   ("physio", "L03", 9, 9, "Control of ADH secretion (osmolality > BP); DI vs SIADH"),
   ("pharm", "L07", 32, 33, "Vasopressin: V1 (vasoconstrict) / V2 (antidiuretic); desmopressin V2-selective")],
  ["Plasma osmolality ↑ → osmoreceptor", "Supraoptic nucleus หลั่ง ADH ที่ posterior pituitary", "V2 (Gs → cAMP) ที่ collecting duct → AQP2 ไป apical", "ดูดน้ำกลับ → urine เข้มข้น",
   "⤷ Central DI: SON/stalk เสียหาย → ADH ↓", "⤷ Nephrogenic DI: V2/AQP2 ไม่ตอบสนอง (ADH resistance)"],
  ["DI: polyuria ปัสสาวะเจือจาง + polydipsia", "Desmopressin: central ตอบสนอง · nephrogenic ไม่ตอบสนอง", "SIADH: urine เข้มข้น + hyponatremia"],
  "Paraventricular ก็สร้าง ADH ได้ แต่ข้อสอบจับคู่ SON = ADH, PVN = oxytocin", ["portal", "pittest"])

# ======================================================================= Thyroid
N("thsynth", "thy", "การสร้าง thyroid hormone",
  "I⁻ trapping → oxidation → organification → coupling → หลั่ง",
  [("anat", "L02", 18, 20, "Thyroid follicle histology + hormone synthesis"), ("physio", "L03", 31, 35, "ขั้นตอนสร้าง T3/T4 + TSH regulation"),
   ("pharm", "L05", 15, 19, "Thioamides ยับยั้ง TPO (ขั้น oxidation/coupling)")],
  ["NIS (basolateral) นำ I⁻ เข้าเซลล์", "Pendrin นำ I⁻ ออก apical", "TPO + H2O2: oxidation → organification (MIT, DIT)", "TPO: coupling → T3, T4 บน thyroglobulin", "Endocytosis + proteolysis → หลั่ง T4 > T3", "5'-deiodinase: T4 → T3 ที่เนื้อเยื่อ"],
  ["NIS mutation/perchlorate → trapping ↓", "MMI/PTU → TPO ↓; PTU ยับยั้ง 5'-deiodinase เพิ่ม", "Wolff–Chaikoff: I⁻ สูงมาก → organification ↓ ชั่วคราว"],
  "Coupling เป็นงานของ TPO ไม่ใช่ NIS", ["tft", "atd"])
Q("thsynth", "52_MCQ", 10, "NIS mutation ทำให้ hypothyroid อย่างไร", "I⁻ transport เข้า follicular cell ↓")

N("tft", "thy", "Thyroid function test patterns",
  "TSH กับ free T4: ไปคนละทาง = primary, ไปทางเดียวกัน = central",
  [("physio", "L03", 33, 34, "Feedback regulation, TSH"), ("clin", "L03", 40, 41, "Hyper/hypothyroidism"), ("pharm", "L05", 8, 8, "Cause → treatment pathway")],
  ["Graves: TSI กระตุ้น TSH receptor", "T3/T4 ↑", "Negative feedback", "TSH ↓"],
  ["Primary hyper: T4 ↑ TSH ↓ · Primary hypo: T4 ↓ TSH ↑", "Central: T4 ↓ TSH ↓/ปกติ · TSH-oma: T4 ↑ TSH ↑"],
  "TSH ไวที่สุดใน primary disease แต่ใช้ไม่ได้เมื่อสงสัย central", ["thsynth", "atd"])
Q("tft", "52_MCQ", 33, "Thyrotoxic + diffuse goiter: TFT", "T3/T4 ↑, TSH suppressed")

N("atd", "thy", "Antithyroid drugs & pregnancy",
  "MMI vs PTU: เลือกตามไตรมาสและ ADR",
  [("pharm", "L05", 15, 20, "Thioamides: MOA, MMI vs PTU, pregnancy"), ("pharm", "L05", 24, 24, "Radioactive iodine")],
  ["1st trimester: PTU (MMI teratogenic)", "2nd–3rd trimester: เปลี่ยนเป็น MMI (PTU hepatotoxic)"],
  ["MMI embryopathy: aplasia cutis, choanal/esophageal atresia", "PTU: fulminant hepatitis; ยับยั้ง T4→T3 ด้วย", "ทั้งคู่: agranulocytosis, ข้ามรก → fetal hypothyroidism"],
  "PTU ไม่ได้ปลอดภัยตลอดการตั้งครรภ์", ["thsynth", "tft"])
Q("atd", "52_MCQ", 14, "MMI ในครรภ์ 6 สัปดาห์ เกิดอะไร", "Teratogenicity")
Q("atd", "52_MCQ", 15, "เหตุผลเปลี่ยน MMI → PTU ในครรภ์ 6 สัปดาห์", "MMI เสี่ยง congenital malformation (1st trimester)")

N("t4rx", "thy", "Hypothyroidism & levothyroxine (+ iodide)",
  "Levothyroxine (T4) half-life ~7 วัน: กินวันละครั้งตอนท้องว่าง ปรับขนาดตาม TSH ทุก 6–8 สัปดาห์",
  [("clin", "L05", 8, 8, "Hypothyroidism: cause → confirm → treat"), ("pharm", "L05", 10, 10, "Levothyroxine: dose, monitoring, over-replacement"),
   ("pharm", "L05", 23, 23, "Iodide (SSKI, Lugol): ยับยั้งการหลั่งชั่วคราว, ใช้ก่อนผ่าตัด")],
  ["Hypothyroid: T4 ↓", "ให้ levothyroxine (T4)", "5'-deiodinase → T3 ที่เนื้อเยื่อ", "Primary: ติดตาม TSH · Central: ติดตาม free T4"],
  ["กินท้องว่าง 30–60 นาทีก่อนอาหาร; ห่าง Ca/Fe/antacid ≥ 4 ชม.", "ผู้สูงอายุ/โรคหัวใจ: เริ่ม 12.5–25 µg แล้วค่อยเพิ่ม", "Over-replacement → AF, bone loss"],
  "อาหารและ mineral supplement ลดการดูดซึม — ไม่ใช่กินพร้อมอาหาร", ["tft", "thsynth", "atd"])

N("thyca", "thy", "Thyroid tumors",
  "แยกด้วย: nuclear features (papillary) · invasion (follicular) · calcitonin/amyloid (medullary)",
  [("path", "L04", 44, 44, "Overview tumor of thyroid"), ("path", "L04", 49, 51, "Follicular carcinoma"),
   ("path", "L04", 56, 56, "Papillary nuclear features"), ("path", "L04", 60, 63, "Anaplastic, medullary"), ("lab", "L04", 65, 65, "FNA")],
  None,
  ["Papillary: groove, pseudoinclusion, ground glass, psammoma → lymphatic", "Follicular: capsular/vascular invasion → hematogenous (bone, lung)",
   "Medullary: C cell, calcitonin ↑, amyloid, MEN2 (RET)", "Anaplastic: ผู้สูงอายุ โตเร็วมาก กดหลอดลม/เส้นเสียง"],
  "Follicular adenoma vs carcinoma แยกด้วย FNA ไม่ได้ ต้องดู capsule", ["tft"])
Q("thyca", "52_MCQ", 11, "Calcitonin ↑ + amyloid stroma", "Medullary carcinoma")
Q("thyca", "52_MCQ", 12, "Follicles + capsular/vascular invasion, bland nuclei", "Follicular carcinoma")
Q("thyca", "52_MCQ", 13, "FNA: nuclear groove + inclusion", "Papillary carcinoma")

# ======================================================================= Adrenal
N("hpa", "adr", "HPA axis & negative feedback",
  "CRH → ACTH → cortisol → กดกลับทั้ง hypothalamus และ pituitary",
  [("anat", "L02", 26, 28, "Adrenal zones (glomerulosa/fasciculata/reticularis)"), ("physio", "L03", 16, 17, "Corticotroph: POMC → ACTH"),
   ("lab", "SDL1", 15, 16, "Low/high-dose dexamethasone suppression"), ("pharm", "L09", 12, 12, "ADR: HPA axis suppression"),
   ("clin", "CC2", 8, 8, "HPA axis ใน AI + adrenal atrophy")],
  ["Exogenous glucocorticoid ↑", "Feedback → CRH ↓ + ACTH ↓", "Zona fasciculata/reticularis ขาด trophic stimulus", "Adrenal atrophy", "⤷ หยุดยากะทันหัน → adrenal crisis"],
  ["1 mg overnight DST: ปกติ cortisol ถูกกด; Cushing ไม่ถูกกด (feedback เสีย)", "High-dose DST: pituitary adenoma ยังกดได้บางส่วน; ectopic/adrenal กดไม่ได้"],
  "Zona glomerulosa ไม่ฝ่อ (คุมด้วย RAAS)", ["ai", "gcdrug", "pittest", "portal", "cortmeta"])
Q("hpa", "52_MCQ", 23, "ให้ cortisol นาน ผลต่อ adrenal", "Atrophy")
Q("hpa", "52_MCQ", 44, "1 mg DST แล้ว cortisol ยังสูง", "Loss of negative feedback")

N("ai", "adr", "Adrenal insufficiency: primary vs secondary",
  "ดู ACTH: สูง = adrenal เสีย (primary) · ต่ำ = pituitary/hypothalamus",
  [("physio", "L03", 16, 17, "POMC → ACTH + α-MSH"), ("lab", "L08", 17, 23, "ACTH stimulation, CRH test, lab ของ AI"),
   ("clin", "CC2", 7, 8, "Case Addison: tanned, Na ↓ K ↑, SST")],
  ["Adrenal ถูกทำลาย (autoimmune, TB)", "Cortisol ↓ + aldosterone ↓", "⤷ Feedback ↓ → POMC ↑ → ACTH + MSH ↑ → hyperpigmentation", "⤷ Aldosterone ↓ → Na ↓ K ↑ hypotension, salt craving", "⤷ Cortisol ↓ → hypoglycemia, fatigue"],
  ["Secondary: ACTH ↓, ไม่มี hyperpigment, aldosterone ปกติ (K ปกติ)", "ยืนยัน AI: cosyntropin (ACTH) stimulation test"],
  "K ↑ + hyperpigment = primary; ทั้งสองอย่างไม่มีใน secondary", ["hpa", "cah", "pittest"])
Q("ai", "52_MCQ", 25, "Cortisol ↓ + ACTH ↑ + hyperpigment", "Primary adrenal insufficiency")
Q("ai", "52_MCQ", 30, "ทำไม hyperpigment ใน primary AI", "ACTH + MSH ↑ กระตุ้น melanocyte")
Q("ai", "52_MCQ", 37, "Hypotension + hyperpigment + Na ↓ K ↑ + glucose ต่ำ", "Primary adrenal insufficiency")

N("cah", "adr", "Steroidogenesis & CAH",
  "Enzyme ขาดตรงไหน → สารก่อนหน้าสะสม + เบี่ยงไปทาง androgen (ACTH ↑)",
  [("bio", "CC2", 17, 17, "Adrenal hormone production (pathway)"), ("clin", "CC2", 18, 20, "21-OH deficiency, CAH forms, therapy"),
   ("lab", "SDL1", 34, 34, "17-OHP / androgen ใน CAH")],
  ["Enzyme ขาด → cortisol ↓", "ACTH ↑ → adrenal hyperplasia", "⤷ 21-OH ขาด: cortisol ↓ + aldosterone ↓ → salt-wasting (Na ↓ K ↑) + 17-OHP ↑ + virilization",
   "⤷ 11β-OH ขาด: DOC ↑ (mineralocorticoid) → HT + K ↓ + virilization", "⤷ 17α-OH ขาด: sex steroid ↓ + DOC ↑ → HT, ไม่มี virilization"],
  ["21-OH พบบ่อยสุด (~90%) — screen ด้วย 17-OHP", "ACTH ↑ ทุกแบบ → hyperpigmentation ได้"],
  "11β-hydroxylase (CAH) ≠ 11β-HSD2 (AME) — ชื่อคล้ายกัน กลไกต่างกัน", ["ai", "mrx", "hpa"])
Q("cah", "52_MCQ", 18, "เด็ก 2 ปี salt-wasting + hyperpigment", "21-hydroxylase deficiency")
Q("cah", "52_MCQ", 21, "11β-OH deficiency: DOC ↑ เสี่ยงอะไร", "Hypertension")

N("mrx", "adr", "Mineralocorticoid excess: HT + hypokalemia",
  "HT + K ↓ → ดู renin กับ aldosterone เพื่อแยกสาเหตุ",
  [("lab", "L08", 32, 33, "ARR screening, Conn syndrome"), ("lab", "SDL1", 20, 20, "Plasma aldosterone / renin"), ("lab", "SDL1", 32, 32, "Conn’s syndrome")],
  ["MR ถูกกระตุ้น (aldosterone, DOC หรือ cortisol)", "ENaC + Na⁺/K⁺-ATPase ↑ ที่ collecting duct", "Na retention → volume ↑ → HT", "K⁺ + H⁺ excretion ↑ → hypokalemia, metabolic alkalosis", "Volume ↑ → renin ↓"],
  ["Aldo ↑ renin ↓: primary aldosteronism (Conn) → ARR", "Aldo ↑ renin ↑: renovascular, diuretic", "Aldo ↓ renin ↓: AME (11β-HSD2 ↓, licorice), Liddle, CAH 11β-OH"],
  "แก้ K ก่อนวัด ARR (hypokalemia กด aldosterone)", ["cah", "ai"])
Q("mrx", "52_MCQ", 20, "HT + K ↓ ไม่มี aldosterone excess + 11β-HSD2 mutation", "Apparent mineralocorticoid excess")
Q("mrx", "52_MCQ", 38, "HT + K 2.9 ขณะใช้ HCTZ → ตรวจอะไรต่อ", "PAC/PRA (ARR)")

N("cortmeta", "adr", "Metabolic actions ของ cortisol",
  "Cortisol = counter-regulatory: ยก glucose ขึ้น ด้วยการสลาย protein/fat",
  [("physio", "SDL1", 3, 3, "การควบคุมและผลของ cortisol"), ("physio", "L10", 21, 21, "Counter-regulatory hormones"),
   ("clin", "CC2", 12, 13, "Cushing: proximal myopathy, central obesity")],
  ["Cortisol ↑", "Protein catabolism ↑ → amino acid", "Lipolysis ↑ (permissive) → glycerol + FFA", "Hepatic gluconeogenesis ↑", "Peripheral glucose uptake ↓", "Blood glucose ↑"],
  ["Chronic excess: central obesity, proximal myopathy, striae, osteoporosis, hyperglycemia"],
  "ไม่มี lecture ฉบับ L06 Adrenal gland ตัวจริงในชุดไฟล์ (L06 = ไฟล์ซ้ำ L08) — เนื้อหานี้ได้จากเฉลยรุ่นพี่", ["hpa", "insdef", "gcdrug"])
Q("cortmeta", "52_MCQ", 27, "ผล metabolic หลักของ cortisol", "Lipolysis ↑")

N("gcdrug", "adr", "Synthetic steroids & antagonists",
  "GR agonist ลดการอักเสบที่ต้นทาง; antagonist/inhibitor ใช้รักษา Cushing หรือยุติการตั้งครรภ์",
  [("pharm", "L09", 10, 13, "MOA: GR → GRE, anti-inflammatory, glucocorticoids"), ("pharm", "L09", 22, 22, "Key mechanisms: PLA2 inhibition"),
   ("pharm", "L09", 24, 24, "Steroid receptor antagonists (mifepristone, spironolactone)"), ("pharm", "L09", 12, 12, "ADR ของ steroid")],
  ["Prednisolone จับ GR", "Annexin-1 (lipocortin) ↑", "PLA2 ↓ → arachidonic acid ↓", "PG + LT ↓", "⤷ Transrepression: NF-κB ↓ → cytokines, COX-2 ↓"],
  ["Mifepristone: PR + GR antagonist", "Metyrapone, osilodrostat: 11β-hydroxylase inhibitor", "Mitotane: adrenolytic · Ketoconazole: CYP inhibitor", "Fludrocortisone: MR agonist (แทน aldosterone)"],
  "Steroid ไม่ใช่ competitive COX inhibitor (นั่นคือ NSAID)", ["hpa", "cortmeta", "gio"])
Q("gcdrug", "52_MCQ", 34, "ยุติการตั้งครรภ์ + antagonist ที่ GR/PR", "Mifepristone")
Q("gcdrug", "52_MCQ", 35, "Prednisolone ลดอาการ RA ด้วยกลไกใด", "ยับยั้ง phospholipase A2")

N("pheo", "adr", "Pheochromocytoma",
  "Tumor ของ adrenal medulla → catecholamine เกิน → วัด metanephrine",
  [("anat", "L02", 29, 29, "Histology of adrenal medulla (chromaffin cell)"), ("lab", "L08", 38, 40, "Adrenal medulla lab, pheochromocytoma")],
  ["Chromaffin tumor", "Catecholamine → metanephrine ภายในเซลล์ (COMT) ต่อเนื่อง", "Plasma free metanephrine ↑ (ไวสุด)"],
  ["อาการ paroxysmal: headache, sweating, palpitation, HT", "Rule of 10s; MEN2, VHL, NF1", "ก่อนผ่าตัด: α-blocker ก่อน β-blocker"],
  "Chromogranin A + ใน pheochromocytoma ด้วย — อย่าใช้แยกจาก insulinoma", ["insulinoma", "mrx"])
Q("pheo", "52_MCQ", 54, "สงสัย pheochromocytoma ตรวจอะไร", "Plasma free metanephrines")

# ======================================================================= Glucose & DM
N("insact", "glu", "Insulin action (fed state)",
  "Insulin → phosphatase + GLUT4 → เก็บพลังงาน",
  [("physio", "L10", 4, 13, "Insulin biosynthesis, receptor, effects on CHO/lipid/protein"),
   ("bio", "SDL3", 3, 3, "GLUT types"), ("bio", "SDL3", 13, 14, "PFK-2 / F2,6BP regulation")],
  ["Glucose ↑ หลังอาหาร → insulin ↑", "⤷ Muscle/fat: GLUT4 translocation → glucose uptake ↑", "⤷ ตับ: phosphatase → PFK-2 dephosphorylated (active) → F2,6BP ↑ → glycolysis ↑",
   "⤷ Glycogen synthase dephosphorylated → glycogenesis ↑", "⤷ Adipose: HSL ↓, LPL ↑ → เก็บ TG"],
  ["Insulin resistance → β-cell หลั่ง insulin เพิ่มชดเชย", "Glucagon (PKA) ทำตรงข้าม: phosphorylation → F2,6BP ↓ → gluconeogenesis"],
  "PFK-2 และ glycogen synthase active เมื่อ 'dephosphorylated'", ["receptor", "insdef", "su", "appetite"])
Q("insact", "52_MCQ", 42, "หลังฉีด insulin: PFK-2, F2,6BP, muscle uptake", "Dephospho, active, ↑, ↑")
Q("insact", "52_MCQ", 55, "กลไกรักษา glucose ช่วง fed state", "Muscle glucose uptake ↑")
Q("insact", "52_MCQ", 41, "Insulin resistance: ร่างกายชดเชยอย่างไร", "Insulin secretion ↑")

N("insdef", "glu", "Insulin deficiency → ketogenesis",
  "ขาด insulin = ร่างกายเข้าสู่ starvation แม้ glucose สูง",
  [("physio", "L10", 14, 15, "Effects of insulin deficiency"), ("bio", "L10", 24, 24, "Lipolysis → ketogenesis"), ("clin", "SDL4", 3, 4, "พยาธิกำเนิด T1DM/T2DM")],
  ["Insulin ↓ + glucagon ↑", "HSL ↑ → lipolysis ↑ → FFA ไปตับ", "Malonyl-CoA ↓ → CPT-1 เปิด → β-oxidation ↑", "Acetyl-CoA เกิน (OAA ไป gluconeogenesis)", "Ketone bodies ↑ → DKA",
   "⤷ พร้อมกัน: glycogenolysis ↑ + gluconeogenesis ↑ → hyperglycemia"],
  None, "β-oxidation 'เพิ่ม' ไม่ใช่ลด; ketogenesis เด่นใน T1 (T2 ยังมี insulin กด lipolysis)", ["insact", "crisis", "cortmeta"])
Q("insdef", "52_MCQ", 40, "กลไก ketone สูงใน T1DM", "Lipolysis → acetyl-CoA เกิน")
Q("insdef", "52_MCQ", 63, "T1DM: metabolic change ที่คาดได้", "Ketogenesis ↑")

N("dmlab", "glu", "ชนิด DM & lab",
  "เลือก test ตามคำถาม: วินิจฉัย · แยกชนิด · ติดตาม · ครรภ์",
  [("clin", "SDL4", 2, 2, "Autoantibodies (GAD65, IA-2) ใน T1DM"), ("clin", "SDL4", 6, 6, "Other specific types"),
   ("lab", "SDL5", 14, 15, "GDM two-step / one-step"), ("lab", "SDL5", 17, 27, "Glycemic control: HbA1c, fructosamine"), ("lab", "SDL5", 29, 29, "Insulin/proinsulin/C-peptide")],
  None,
  ["แยก T1/T2: autoantibody (GAD) · C-peptide ช่วยประเมิน β-cell", "HbA1c = 2–3 เดือน · fructosamine = 2–3 สัปดาห์",
   "GDM two-step: 50-g GCT ≥ 140 → 100-g OGTT (≥ 2 ค่าผิดปกติ)", "Pancreatectomy/pancreatitis = other specific type"],
  "ต้องฉีด insulin ไม่ได้แปลว่าเป็น T1", ["insdef", "crisis"])
Q("dmlab", "52_MCQ", 48, "50-g GCT = 170 ขั้นต่อไป", "100-g OGTT")
Q("dmlab", "52_MCQ", 49, "แยก T1 vs T2", "GAD antibody")
Q("dmlab", "52_MCQ", 50, "ติดตาม glucose 2–3 สัปดาห์", "Fructosamine")
Q("dmlab", "52_MCQ", 52, "DM หลัง pancreatectomy", "Other specific type")

N("crisis", "glu", "Hyperglycemic crisis: DKA vs HHS",
  "Ketone + acidosis = DKA · glucose/osmolality สูงมาก ไม่มี ketone = HHS",
  [("clin", "SDL4", 10, 11, "Acute complications: DKA, HHS"), ("lab", "SDL5", 34, 34, "Lab ใน DKA")],
  None,
  ["DKA: glucose > 250, pH < 7.3, HCO3 < 18, ketone +, AG ↑ — T1, คนอายุน้อย", "HHS: glucose > 600, osm > 320, pH > 7.3, ketone –/น้อย — T2 ผู้สูงอายุ ซึม dehydrate มาก",
   "รักษา: IV fluid → insulin → K replacement"],
  "Abdominal pain ใน DKA ไม่ได้แปลว่าเป็น surgical abdomen", ["insdef", "dmlab"])
Q("crisis", "52_MCQ", 46, "ผู้สูงอายุ glucose 460 ketone (–) ซึม", "HHS")
Q("crisis", "52_MCQ", 47, "Glucose ↑ + HCO3 ↓ + ketone 4+", "DKA")

N("insulinoma", "glu", "Insulinoma (pancreatic NET)",
  "Hypoglycemia + insulin ↑ + C-peptide ↑ + neuroendocrine marker",
  [("physio", "L10", 3, 3, "Islet cell types"), ("path", "L04", 63, 63, "Immunohistochemistry: chromogranin A, NSE (neuroendocrine marker)"),
   ("lab", "SDL5", 29, 29, "Insulin/proinsulin/C-peptide assay: insulinoma vs exogenous insulin")],
  None,
  ["Whipple triad", "Insulinoma: insulin ↑ C-peptide ↑ · exogenous insulin: insulin ↑ C-peptide ↓ · SU: ทั้งคู่ ↑ + drug screen +", "Chromogranin A = neuroendocrine marker"],
  "Chromogranin + ทั้ง insulinoma และ pheochromocytoma — ใช้อาการ/lab แยก", ["pheo", "su"])
Q("insulinoma", "52_MCQ", 17, "Hypoglycemia + insulin ↑ + chromogranin A (+)", "Insulinoma")

N("appetite", "glu", "Appetite & obesity",
  "Hypothalamus รวมสัญญาณหิว (ghrelin, NPY/AgRP) vs อิ่ม (leptin, insulin, GLP-1, PYY, CCK → POMC)",
  [("physio", "CCX", 31, 34, "Brain control of appetite, weight-loss adaptation")],
  None, ["Ghrelin (กระเพาะ) สูงก่อนอาหาร → หิว", "Leptin (adipose) ↑ → อิ่ม; obesity = leptin resistance", "GLP-1 RA ใช้ลดน้ำหนัก"],
  "Ghrelin เป็นฮอร์โมนเดียวในกลุ่มที่ทำให้หิว", ["insact"])
Q("appetite", "52_MCQ", 45, "ฮอร์โมนกระตุ้นความหิว", "Ghrelin")

# ======================================================================= ยาเบาหวาน
N("su", "dmdrug", "Sulfonylurea & insulin secretion",
  "SU ปิด K-ATP ตรงๆ → ข้ามขั้น glucose → ATP",
  [("physio", "L10", 17, 18, "Regulation of insulin secretion"), ("physio", "SDL3", 5, 6, "กลไกหลั่ง insulin และยา"), ("pharm", "L11", 36, 39, "Sulfonylureas: MOA, side effects")],
  ["Glucose → GLUT2 → ATP ↑ (หรือ SU จับ SUR1)", "K-ATP (Kir6.2/SUR1) ปิด", "β-cell depolarization", "Voltage-gated Ca²⁺ channel เปิด → Ca²⁺ ↑", "Insulin exocytosis"],
  ["ADR: hypoglycemia (glibenclamide เสี่ยงสุด — ออกฤทธิ์นาน, ผู้สูงอายุ, CKD), weight gain", "Diazoxide เปิด K-ATP (ใช้ใน insulinoma)"],
  "SU ไม่เพิ่มการ 'สร้าง' insulin และใช้ไม่ได้ถ้าไม่มี β-cell (T1)", ["insact", "metformin", "insulinoma"])
Q("su", "52_MCQ", 56, "SU ทำอะไรกับ β-cell", "Membrane depolarization")
Q("su", "52_MCQ", 58, "Glyburide ลด glucose อย่างไร", "Release insulin จาก pancreas")
Q("su", "52_MCQ", 65, "Monotherapy ที่ทำ hypoglycemia บ่อยสุด", "Glibenclamide")

N("metformin", "dmdrug", "Metformin",
  "AMPK ↑ → hepatic gluconeogenesis ↓ โดยไม่ทำ hypoglycemia",
  [("pharm", "L11", 41, 47, "Biguanide: MOA (AMPK), side effects, contraindication")],
  ["Metformin → mitochondrial complex I ↓ / AMPK ↑", "Hepatic gluconeogenesis ↓", "⤷ Lactate ไม่ถูกใช้ → lactic acidosis (ไตวาย, hypoxia, contrast)"],
  ["First-line T2DM, weight neutral", "ADR: GI, B12 deficiency, lactic acidosis (พบน้อย)"], "หยุดยาเมื่อ eGFR < 30 หรือก่อนฉีด contrast", ["su", "tzd"])
Q("metformin", "52_MCQ", 57, "ยาเบาหวานเสี่ยง lactic acidosis", "Metformin")

N("tzd", "dmdrug", "TZD (pioglitazone): ประโยชน์และ ADR",
  "PPAR-γ: insulin sensitivity ↑ แต่ fluid retention + bone loss",
  [("pharm", "L11", 48, 53, "Glitazones: actions, MOA, side effects (CHF, edema)"), ("physio", "CC5", 28, 28, "PPAR-γ → MSC เป็น adipocyte แทน osteoblast")],
  ["PPAR-γ agonist", "⤷ Adipose/muscle: insulin sensitivity ↑", "⤷ Collecting duct: ENaC ↑ → Na/water retention → edema → HF แย่ลง", "⤷ Bone marrow: MSC → adipocyte (Runx2 ↓) → osteoblast ↓ → fracture"],
  ["ห้ามใน NYHA III–IV", "Weight gain", "SGLT2i (empagliflozin) กลับลด HF hospitalization"],
  "ข้อสอบ 52 ถาม TZD 3 ข้อ (HF ×2, fracture ×1)", ["metformin", "boneCells", "gio"])
Q("tzd", "52_MCQ", 5, "ยาที่เพิ่มความเสี่ยง HF", "Pioglitazone")
Q("tzd", "52_MCQ", 62, "T2DM + CHF เริ่มยาใหม่ → บวม หอบ", "Pioglitazone")
Q("tzd", "52_MCQ", 79, "ยาเบาหวานเพิ่ม fracture (osteoblast ↓, adipocyte ↑)", "Pioglitazone")

# ======================================================================= Lipid
N("lipopath", "lip", "Lipoprotein pathways",
  "Exogenous (chylomicron) · Endogenous (VLDL → IDL → LDL) · Reverse (HDL)",
  [("bio", "L12", 10, 16, "Composition, exogenous/endogenous pathway, LPL, HDL"), ("path", "SDL6", 22, 23, "Disorders: ApoE defect (type III)")],
  ["อาหาร → chylomicron (B-48)", "LPL (C-II) ปล่อย FFA ให้ adipose เก็บ", "Chylomicron remnant → ตับ (ApoE)", "ตับ → VLDL (B-100) → IDL → LDL → LDLR", "⤷ HDL: ABCA1 efflux → LCAT → SR-BI กลับตับ"],
  ["ApoE ผิดปกติ (E2/E2) → IDL + chylomicron remnant ↑ (type III)", "ApoC-II/LPL ขาด → chylomicron ↑ (type I)"],
  "VLDL ขน TG ที่ 'ตับสร้าง'; chylomicron ขน TG จาก 'อาหาร'", ["athero", "lipdrug", "tgpanc"])
Q("lipopath", "52_MCQ", 70, "Lipoprotein เก็บไขมันหลังมื้ออาหาร", "Chylomicron")
Q("lipopath", "52_MCQ", 71, "ApoE ผิดปกติ → อะไรเพิ่ม", "IDL")
Q("lipopath", "52_MCQ", 51, "HDL ป้องกัน atherosclerosis อย่างไร", "Cholesterol efflux → ตับ")

N("athero", "lip", "Atherosclerosis → ACS",
  "Endothelial injury เริ่ม plaque · plaque rupture เริ่ม MI",
  [("path", "SDL7", 4, 8, "Endothelial dysfunction → foam cell → plaque → rupture"), ("lab", "SDL8", 22, 24, "Small dense LDL")],
  ["Endothelial dysfunction", "LDL (โดยเฉพาะ sdLDL) เข้า intima → oxidized", "Macrophage (scavenger receptor) → foam cell → fatty streak", "Fibrous cap + necrotic core", "Plaque rupture", "Thrombus → MI"],
  ["sdLDL: LDLR affinity ต่ำ, เข้า intima ง่าย, oxidize ง่าย (พบใน TG สูง/DM)"],
  "ถาม 'initial event ของ atherosclerosis' = endothelial injury; 'ของ MI' = plaque rupture", ["lipopath", "lipdrug"])
Q("athero", "52_MCQ", 59, "Initial event ที่นำไปสู่ MI", "Plaque rupture")
Q("athero", "52_MCQ", 60, "sdLDL ทำให้เกิด atherosclerosis อย่างไร", "Fatty streak formation")

N("tgpanc", "lip", "Hypertriglyceridemia → pancreatitis",
  "TG > 1,000 mg/dL (chylomicronemia) เสี่ยง acute pancreatitis",
  [("lab", "SDL8", 13, 13, "Pancreatitis + hypertriglyceridemia"), ("path", "SDL6", 13, 13, "Chylomicronemia syndromes")],
  None, ["TG ≥ 500: เริ่มให้ยาลด TG (fibrate)", "Lipemic serum → amylase ต่ำผิด"], "Cholesterol สูงไม่ทำ pancreatitis", ["lipopath", "lipdrug"])
Q("tgpanc", "52_MCQ", 72, "Lab ที่สัมพันธ์ acute pancreatitis", "TG 1,200 mg/dL")

N("lipdrug", "lip", "ยาลดไขมัน",
  "ทุกตัวที่ลด LDL สุดท้ายมาจบที่ LDL receptor ↑ — ต่างกันที่ 'ทางเข้า'",
  [("pharm", "L13", 8, 13, "Statins: MOA, CYP metabolism, interactions"), ("pharm", "L13", 14, 15, "Ezetimibe"),
   ("pharm", "L13", 16, 18, "PCSK9 inhibitors: mAb (alirocumab) จับ PCSK9 · siRNA (inclisiran) ลดการสร้าง"), ("pharm", "L13", 20, 22, "Fibrates")],
  ["⤷ Statin: HMG-CoA reductase ↓ → hepatic cholesterol ↓ → SREBP-2 → LDLR ↑", "⤷ Ezetimibe: NPC1L1 ↓ → chylomicron remnant cholesterol ↓ → LDLR ↑",
   "⤷ Bile acid sequestrant: bile acid recycling ↓ → ใช้ cholesterol → LDLR ↑ (TG ↑ ได้)", "⤷ Fibrate: PPAR-α → LPL ↑, ApoC-III ↓ → TG ↓"],
  ["CYP3A4: simva, lova, atorva — หลีกเลี่ยงร่วม amiodarone/macrolide/azole", "Pravastatin ไม่ผ่าน CYP → ปลอดภัยสุดเรื่อง interaction"],
  "PPAR-α = fibrate (lipid) · PPAR-γ = glitazone (glucose)", ["lipopath", "athero", "tgpanc"])
Q("lipdrug", "52_MCQ", 66, "ใช้ amiodarone (CYP3A4 inhibitor) เลือก statin ไหน", "Pravastatin")
Q("lipdrug", "52_MCQ", 67, "LDLR ↑ ผ่าน chylomicron remnant ↓", "Ezetimibe")
Q("lipdrug", "52_MCQ", 68, "PPAR-α agonist ลด TG", "Fenofibrate")

# ======================================================================= Calcium & bone
N("careg", "bone", "PTH · vitamin D · การดูดกลับ Ca ที่ไต",
  "PTH ยก Ca ผ่าน 3 อวัยวะ: กระดูก ไต (+ vit D) และลำไส้ (ทางอ้อม)",
  [("anat", "L02", 22, 23, "Parathyroid gland: chief cell histology"), ("physio", "L14", 8, 15, "Ca homeostasis, intestinal Ca transport, renal Ca/PO4 reabsorption"),
   ("physio", "L14", 18, 18, "Regulation of vitamin D: PTH ↑ 1α(OH)ase, FGF-23 ยับยั้ง"),
   ("physio", "L14", 26, 26, "Comparative actions: vit D, PTH, calcitonin"), ("path", "L04", 77, 77, "Hypoparathyroidism: หลังผ่าตัด thyroid")],
  ["Ca ↓ → CaSR → PTH ↑", "⤷ กระดูก: RANKL ↑ → resorption ↑", "⤷ ไต: Ca reabsorption ↑ (DCT), PO4 excretion ↑, 1α-hydroxylase ↑", "⤷ 1,25(OH)2D ↑ → intestinal Ca + PO4 absorption ↑", "Ca กลับปกติ",
   "⤷ Thiazide: NCC ↓ → intracellular Na ↓ → NCX ↑ → Ca reabsorption ↑"],
  ["Hypoparathyroidism: Ca ↓ PO4 ↑ → tetany, QT ยาว", "Loop diuretic: Ca excretion ↑ (ตรงข้าม thiazide)"],
  "PTH ↓ ลดทั้ง bone resorption และ vit D → ทั้งสองเป็นกลไก hypocalcemia", ["hpt", "boneCells"])
Q("careg", "52_MCQ", 73, "Hypoparathyroid หลังผ่าตัด: กลไก Ca ต่ำ", "Intestinal Ca absorption ↓ (vit D ↓)")
Q("careg", "52_MCQ", 69, "Thiazide: intracellular Na ใน DCT", "Na ↓")

N("hpt", "bone", "Hyperparathyroidism",
  "ดู Ca คู่กับ PTH: Ca สูง + PTH ไม่ถูกกด = primary",
  [("path", "L04", 71, 73, "Primary / secondary / tertiary HPT"), ("clin", "CC5", 45, 45, "Secondary osteoporosis")],
  None, ["Primary: Ca ↑ PO4 ↓ PTH ↑/inappropriately normal (adenoma)", "Secondary: Ca ↓/ปกติ PTH ↑ (CKD, vit D ขาด)", "Tertiary: PTH autonomous หลัง secondary นาน → Ca ↑"],
  "T-score ต่ำร่วมกับ Ca สูง → หาสาเหตุ secondary osteoporosis", ["careg", "osteo"])
Q("hpt", "52_MCQ", 80, "T-score −2.6 + Ca ↑ PO4 ↓ PTH upper normal", "Primary hyperparathyroidism")

N("boneCells", "bone", "Bone cells: RANKL / OPG / Runx2",
  "Osteoblast คุม osteoclast ผ่าน RANKL (เร่ง) และ OPG (เบรก)",
  [("physio", "SDL9", 2, 5, "Osteoblast (Runx2), RANKL, osteoclast differentiation, remodeling"), ("physio", "SDL9", 7, 7, "Estrogen ↓ → bone resorption ↑ (postmenopausal)"),
   ("physio", "CC5", 5, 8, "Modeling vs remodeling, bone cells")],
  ["Osteoblast/stromal cell → RANKL + M-CSF", "RANKL จับ RANK บน osteoclast precursor", "NFATc1 → osteoclast differentiation + activation", "⤷ OPG (decoy) จับ RANKL → ยับยั้งทั้งหมด"],
  ["Estrogen: OPG ↑ · Glucocorticoid: OPG ↓ RANKL ↑ Runx2 ↓", "Denosumab = anti-RANKL (เลียนแบบ OPG)"],
  "Runx2, BMP-2, ALP อยู่ฝั่ง osteoblast", ["gio", "osteo", "careg"])
Q("boneCells", "52_MCQ", 76, "ตัวยับยั้ง osteoclast differentiation/activation/survival", "Osteoprotegerin")

N("gio", "bone", "Glucocorticoid-induced osteoporosis",
  "Steroid ลด 'การสร้าง' เป็นหลัก (osteoblast) + เพิ่มการสลายระยะแรก",
  [("physio", "SDL9", 6, 7, "ปัจจัยที่ทำให้ bone loss รวม glucocorticoid"), ("pharm", "L09", 12, 12, "ADR ของ steroid: osteoporosis")],
  ["Glucocorticoid ↑", "Runx2 ↓ + Wnt ↓ → osteoblast differentiation ↓", "Osteoblast/osteocyte apoptosis ↑", "⤷ RANKL ↑ OPG ↓ → resorption ↑", "⤷ Intestinal Ca absorption ↓", "BMD ↓ → fracture"],
  None, "OPG 'ลดลง' ไม่ใช่เพิ่ม (ตัวเลือก A ล่อ)", ["boneCells", "gcdrug", "tzd"])
Q("gio", "52_MCQ", 75, "Glucocorticoid-induced osteoporosis สัมพันธ์กับอะไร", "Runx2 down-regulation")

N("osteo", "bone", "Osteoporosis: วินิจฉัยและยา",
  "วินิจฉัยด้วย DEXA T-score หรือ fragility fracture · ยาแบ่ง antiresorptive vs anabolic",
  [("clin", "CC5", 30, 34, "Definition, fragility fracture, BMD/DEXA"), ("pharm", "CC5", 59, 63, "Therapy: Ca/vit D, SERM, bisphosphonate")],
  None,
  ["T-score ≤ −2.5 = osteoporosis; −1 ถึง −2.5 = osteopenia", "Antiresorptive: bisphosphonate, denosumab, raloxifene (SERM), calcitonin", "Anabolic: teriparatide, romosozumab",
   "Ca supplement ADR: constipation (Ca carbonate)"],
  "Hip/vertebral fragility fracture = osteoporosis ทางคลินิกได้เลย", ["boneCells", "hpt"])
Q("osteo", "52_MCQ", 77, "SERM รักษา postmenopausal osteoporosis", "Raloxifene")
Q("osteo", "52_MCQ", 78, "ADR ที่พบบ่อยของ calcium supplement", "Constipation")
Q("osteo", "52_MCQ", 81, "หลัง hip fracture ประเมินกระดูกด้วย", "DEXA")

# ======================================================================= What if (โจทย์แนวเดิม เปลี่ยนคำ)
W("cah", "52_MCQ", 21, "11β-OH deficiency: DOC ↑ เสี่ยงอะไร → Hypertension",
  "เด็ก ambiguous genitalia + [[Na ต่ำ K สูง hypotension]] เกิดจาก enzyme ใด", ["salt-wasting", "virilization"], "21-hydroxylase deficiency", "Salt-wasting = aldosterone ↓ → 21-OH (11β-OH จะ HT)")
W("cah", "52_MCQ", 18, "เด็ก 2 ปี salt-wasting → 21-OH", "Lab ใดใช้ screen 21-hydroxylase deficiency ใน[[ทารกแรกเกิด]]", ["screening"], "17-hydroxyprogesterone", "สารก่อน enzyme สะสม")
W("mrx", "52_MCQ", 20, "11β-HSD2 mutation → AME", "HT + K ↓ + renin ↓ aldosterone ↓ หลัง[[กินชะเอม (licorice)]]เป็นประจำ", ["licorice", "glycyrrhizin"], "Apparent mineralocorticoid excess (11β-HSD2 ถูกยับยั้ง)", "Licorice ยับยั้ง 11β-HSD2")
W("mrx", "52_MCQ", 38, "HT + K ↓ → ARR", "ARR สูง ยืนยันแล้ว: [[ขั้นต่อไปเพื่อแยกข้างของ adenoma]]", ["lateralization"], "Adrenal vein sampling (หลัง CT)", "CT อย่างเดียวแยก unilateral/bilateral ไม่ได้แน่นอน")
W("ai", "52_MCQ", 37, "Hyperpigment + K ↑ → primary AI", "อ่อนเพลีย hypotension Na ↓ แต่ [[K ปกติ ไม่มี hyperpigmentation]] ACTH ต่ำ", ["ACTH ↓", "K ปกติ"], "Secondary adrenal insufficiency", "Aldosterone (RAAS) ยังปกติ, ACTH ต่ำ")
W("hpa", "52_MCQ", 44, "1 mg DST ไม่ถูกกด → loss of feedback", "Cortisol ไม่ถูกกดด้วย 1 mg DST แต่[[ถูกกดด้วย high-dose (8 mg)]]", ["high-dose DST"], "Cushing disease (pituitary adenoma)", "Adenoma ยังคง feedback บางส่วน; ectopic/adrenal กดไม่ได้")
W("hpa", "52_MCQ", 23, "Exogenous cortisol นาน → atrophy", "ผู้ป่วยใช้ prednisolone นาน[[หยุดยาทันที]] แล้วช็อก", ["withdrawal"], "Adrenal crisis (HPA suppression)", "Adrenal ฝ่อ ตอบสนองต่อ stress ไม่ได้ → ต้อง taper")
W("ghigf", "52_MCQ", 28, "IGF-1 ต่ำ GH สูง → mecasermin", "Acromegaly ที่[[ผ่าตัดไม่หาย และ somatostatin analog ไม่ได้ผล]]", ["GH receptor antagonist"], "Pegvisomant", "บล็อก GH receptor → IGF-1 ↓")
W("prl", "52_MCQ", 29, "Cabergoline = D2 agonist", "หญิงใช้[[antipsychotic]]แล้ว galactorrhea + amenorrhea", ["D2 antagonist"], "Dopamine D2 blockade → prolactin ↑", "ตัด dopamine brake")
W("atd", "52_MCQ", 15, "1st trimester → PTU", "หญิงตั้งครรภ์[[ไตรมาสที่ 2]] hyperthyroid ใช้ PTU อยู่ ควรทำอย่างไร", ["2nd trimester"], "เปลี่ยนเป็น methimazole", "PTU hepatotoxic; teratogenic window ผ่านแล้ว")
W("thsynth", "52_MCQ", 10, "NIS mutation → trapping ↓", "ยาที่ยับยั้ง[[ทั้ง TPO และ peripheral T4 → T3]]", ["5'-deiodinase"], "Propylthiouracil", "MMI ยับยั้งแค่ TPO")
W("thyca", "52_MCQ", 11, "Calcitonin + amyloid → MTC", "MTC ร่วมกับ[[pheochromocytoma + hyperparathyroidism]]", ["MEN"], "MEN 2A (RET)", "MEN2A = MTC + pheo + parathyroid hyperplasia")
W("crisis", "52_MCQ", 46, "Ketone (–) glucose สูง → HHS", "เด็กวัยรุ่น glucose 400 [[pH 7.1 HCO3 10 ketone 3+]]", ["acidosis", "ketone"], "DKA", "มี ketoacidosis")
W("dmlab", "52_MCQ", 50, "2–3 สัปดาห์ → fructosamine", "ผู้ป่วย[[sickle cell / hemolytic anemia]] ใช้อะไรติดตาม glucose", ["RBC อายุสั้น"], "Fructosamine", "HbA1c ต่ำผิดเมื่อ RBC อายุสั้น")
W("dmlab", "52_MCQ", 48, "GCT 170 → 100-g OGTT", "GDM [[one-step]] ใช้ test อะไร", ["one-step"], "75-g OGTT (fasting/1 h/2 h; ผิด 1 ค่าก็พอ)", "IADPSG")
W("insulinoma", "52_MCQ", 17, "Insulin ↑ + chromogranin → insulinoma", "Hypoglycemia + insulin ↑ แต่[[C-peptide ต่ำ]]", ["C-peptide ↓"], "Exogenous insulin (factitious)", "Insulin สำเร็จรูปไม่มี C-peptide")
W("su", "52_MCQ", 56, "SU → depolarization", "ยาที่[[เปิด K-ATP]]ใช้รักษา insulinoma", ["opener"], "Diazoxide", "Hyperpolarize → insulin ↓")
W("tzd", "52_MCQ", 62, "CHF + บวม → pioglitazone", "T2DM + HFrEF ควรเลือกยาเบาหวานตัวใด[[ที่ลด HF hospitalization]]", ["cardioprotective"], "Empagliflozin (SGLT2i)", "Natriuresis/ลด preload")
W("lipdrug", "52_MCQ", 66, "CYP3A4 inhibitor → pravastatin", "ยาลด LDL ที่[[ADR = flushing (prostaglandin)]]", ["flushing"], "Niacin", "ป้องกันด้วย aspirin ก่อนกิน")
W("lipdrug", "52_MCQ", 68, "PPAR-α → fenofibrate", "Fibrate ตัวใด[[ห้ามใช้ร่วมกับ statin]]มากที่สุด", ["myopathy"], "Gemfibrozil", "ยับยั้ง statin glucuronidation → myopathy")
W("lipopath", "52_MCQ", 71, "ApoE ผิด → IDL", "เด็กมี eruptive xanthoma + TG > 2,000 + [[ApoC-II deficiency]]", ["LPL"], "Chylomicron ↑ (type I)", "LPL ไม่ถูกกระตุ้น")
W("careg", "52_MCQ", 69, "Thiazide → Na ใน cell ↓ → Ca reabsorption ↑", "ยาขับปัสสาวะที่[[เพิ่ม Ca excretion]] ใช้รักษา hypercalcemia", ["loop"], "Furosemide (loop)", "NKCC2 ↓ → paracellular Ca reabsorption ↓")
W("careg", "52_MCQ", 73, "PTH ↓ → vit D ↓ → absorption ↓", "Ca ↓ PO4 ↑ PTH ↑ + [[CKD]]", ["secondary"], "Secondary hyperparathyroidism", "ไตขับ PO4 ไม่ได้ + 1α-hydroxylase ↓")
W("boneCells", "52_MCQ", 76, "OPG ยับยั้ง osteoclast", "ยา[[monoclonal antibody]]ที่ทำงานเลียนแบบ OPG", ["anti-RANKL"], "Denosumab", "จับ RANKL")
W("osteo", "52_MCQ", 77, "SERM → raloxifene", "ยา osteoporosis แบบ[[anabolic]]", ["bone formation"], "Teriparatide (PTH 1-34, intermittent)", "PTH เป็นช่วงๆ กระตุ้น osteoblast")

# ======================================================================= รุ่น 51 (โหนดเดิมก่อน)
S = "51_MCQ"
Q("hclass", S, 1, "ภาพ ER → Golgi → secretory vesicle เป็นฮอร์โมนใด", "Growth hormone (peptide)")
Q("receptor", S, 2, "PTH จับ Gαs → cellular response", "Produce cAMP")
Q("adh", S, 5, "ดื่มน้ำ 10 ลิตร/วัน ผิดปกติที่ไหน", "Supraoptic nuclei")
Q("portal", S, 6, "อุดตันหลอดเลือดไหนทำให้ ACTH ↓", "Hypophyseal portal vein")
Q("adh", S, 7, "กระหายน้ำ ปัสสาวะมากและใส: กลไก", "ADH resistance")
Q("ghigf", S, 8, "เด็ก 14 ปี สูงมาก + acromegalic features", "IGF-1 overproduction")
Q("tft", S, 9, "TSH ต่ำ + thyroid hormone สูง: อาการ", "Tachycardia")
Q("thsynth", S, 10, "NIS mutation ทำให้ hypothyroid อย่างไร", "ยับยั้ง iodine transport")
Q("thyca", S, 12, "หญิง 68 ปี ก้อน 5 cm + dyspnea/dysphagia", "Anaplastic carcinoma")
Q("hpt", S, 13, "CKD: Ca ↓ Pi ↑ PTH ↑ → พยาธิสภาพ parathyroid", "Hyperplasia")
Q("t4rx", S, 14, "คำแนะนำการกิน levothyroxine", "ท้องว่าง เพื่อการดูดซึม")
Q("cortmeta", S, 19, "Exogenous glucocorticoid → Cushing: พบอะไร", "Truncal obesity")
Q("insulinoma", S, 23, "Pancreatic tumor ย้อมอะไรได้ผลบวก", "Chromogranin")
Q("insulinoma", S, 34, "แยก insulin ฉีดเกินกับ insulinoma", "C-peptide")
Q("su", S, 37, "Sulfonylurea ออกฤทธิ์อย่างไร", "Inhibit ATP-sensitive K⁺ channel")
Q("dmlab", S, 38, "ชาย 45 ปี + พ่อเป็น T2DM: กลไก", "Insulin resistance ของ peripheral tissue")
Q("crisis", S, 40, "Glucose 900 ไม่มี ketoacidosis", "HHS")
Q("su", S, 45, "T2DM ยาตัวเดียว หมดสติ glucose 40", "Glibenclamide")
Q("insdef", S, 50, "เด็ก T1DM: อะไรเกิดขึ้น", "Ketogenesis ↑")
Q("lipopath", S, 51, "HDL ป้องกัน atherosclerosis (เฉลย: convert to bile; เสนอ: efflux → ตับ)", "Reverse cholesterol transport")
Q("tgpanc", S, 52, "Lab ที่สัมพันธ์ acute pancreatitis (ไม่มีเฉลย)", "TG 1,200 mg/dL")
Q("lipdrug", S, 55, "FH ต้องการยาที่ลดการ 'สร้าง' PCSK9", "Inclisiran (siRNA)")
Q("careg", S, 57, "อะไรกระตุ้นการสร้าง 1,25(OH)2D3", "PTH")
Q("careg", S, 58, "หลัง thyroidectomy parathyroid เสียหาย → Ca ต่ำ", "Bone resorption ↓")
Q("careg", S, 59, "อะไรลด Ca reabsorption ที่ไต", "Loop diuretics")
Q("boneCells", S, 60, "กลไก postmenopausal osteoporosis", "RANKL up-regulation")
Q("boneCells", S, 61, "HRT ใน postmenopausal osteoporosis", "RANKL down-regulation")
Q("prl", S, 64, "ชาย ปวดหัว ตามัว libido ↓ + pituitary adenoma", "Prolactin")
Q("ai", S, 65, "อ่อนเพลีย ผอม BP ต่ำ cortisol ต่ำ", "Addison")
Q("insact", S, 69, "อะไรทำให้ glucose ปกติใน insulin resistance (เฉลย: glucosuria; เสนอ: insulin ↑)", "Compensatory insulin secretion ↑")
Q("lipopath", S, 71, "Lipoprotein ขน TG (พลังงาน) ให้เซลล์ (ไม่มีเฉลย)", "Chylomicron")
Q("boneCells", S, 75, "Bone dimensional growth (ไม่มีเฉลย)", "Bone modeling")

W("adh", S, 7, "ปัสสาวะใส กระหายน้ำ → ADH resistance", "Polyuria เจือจาง แต่[[ตอบสนองต่อ desmopressin]]", ["desmopressin"], "Central DI (ADH ↓)", "V2 ที่ไตยังปกติ ขาดแค่ ADH")
W("adh", S, 7, "ADH resistance → DI", "ผู้ป่วย[[ใช้ lithium นาน]] แล้วปัสสาวะมาก", ["lithium"], "Nephrogenic DI", "Lithium รบกวน AQP2 ที่ collecting duct")
W("careg", S, 59, "Loop → Ca reabsorption ↓", "ยาขับปัสสาวะที่[[ลด Ca ในปัสสาวะ]] ใช้ป้องกันนิ่ว", ["thiazide"], "Thiazide", "NCC ↓ → Na ใน cell ↓ → NCX ↑ → Ca reabsorption ↑")
W("careg", S, 57, "PTH → 1α-hydroxylase ↑", "ฮอร์โมนจาก osteocyte ที่[[ยับยั้ง 1α-hydroxylase]] และขับ PO4", ["FGF-23"], "FGF-23", "↑ 24-hydroxylase ด้วย → 1,25D ↓")
W("lipdrug", S, 55, "ลดการสร้าง PCSK9 → inclisiran", "ยาที่เป็น[[monoclonal antibody จับ PCSK9 ในเลือด]]", ["mAb"], "Alirocumab / evolocumab", "Block PCSK9–LDLR binding ไม่ได้ลดการสร้าง")
W("insulinoma", S, 34, "C-peptide แยก exogenous insulin", "Insulin ↑ + C-peptide ↑ + [[พบยาในปัสสาวะ]]", ["sulfonylurea screen"], "Sulfonylurea ingestion", "SU กระตุ้น β cell เหมือน insulinoma")
W("t4rx", S, 14, "Levothyroxine ท้องว่าง", "ผู้ป่วย hypothyroid[[อายุ 80 ปี มี coronary disease]] เริ่ม levothyroxine อย่างไร", ["start low"], "เริ่มขนาดต่ำ 12.5–25 µg/วัน แล้วค่อยเพิ่ม", "ป้องกัน angina/arrhythmia")
W("thyca", S, 12, "ผู้สูงอายุ ก้อนโตเร็ว → anaplastic", "หญิง 30 ปี ก้อนโตช้า + [[cervical lymph node + Orphan Annie nuclei]]", ["lymphatic"], "Papillary carcinoma", "Papillary กระจายทาง lymph")

# ======================================================================= checks + write
for nid in ORDER:
    for l in NODES[nid]["links"]:
        assert l in NODES, f"{nid} → missing link {l}"
for w in WHATIF:
    assert w["node"] in NODES, w
LEC = json.load(open(os.path.join(HERE, "..", "lectures.json"), encoding="utf-8"))["lectures"]
lecs = {L["lecture_id"]: {"t": L["title"], "file": L["file"], "n": L["page_count"]} for L in LEC}
for nid in ORDER:
    for x in NODES[nid]["lec"]:
        assert x["L"] in lecs and 1 <= x["p"][0] <= x["p"][1] <= lecs[x["L"]]["n"], (nid, x)
data = {"subject": "Endocrine", "modes": ["MCQ", "WHATIF"], "lecbase": "../../../../data/blocks/END/pdf/", "lectures": lecs,
        "domains": [{"id": d, "t": t, "sub": s} for d, t, s in DOMAINS], "nodes": [NODES[i] for i in ORDER], "whatif": WHATIF,
        "sets": {"52_MCQ": {"year": 52, "type": "MCQ"}, "51_MCQ": {"year": 51, "type": "MCQ"}}}
out = os.path.join(HERE, "map.json")
json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(out, len(ORDER), "nodes,", sum(len(n["q"]) for n in NODES.values()), "attachments,",
      sum(len(n["lec"]) for n in NODES.values()), "lecture links,", len(WHATIF), "what-if")
