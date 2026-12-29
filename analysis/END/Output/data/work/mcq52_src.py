# 52_MCQ explanations -> data/work/52_MCQ_a.json   (python Output/data/work/mcq52_src.py)
# answers: pink circles in the source key (extract_exam.py --mark 1,0.53,0.84); src=None -> use parsed key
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


q(1, ["ถูก — peptide hormone สร้างเป็น preprohormone → prohormone → hormone", "Catecholamine สร้างจาก tyrosine ด้วย enzyme ไม่ผ่าน prohormone", "Steroid สร้างจาก cholesterol", "Steroid สร้างจาก cholesterol", "Amine สร้างบน thyroglobulin (iodination + coupling)"],
  "Glucagon เป็น peptide hormone → ผ่าน preprohormone → prohormone (proglucagon) → active",
  "• Peptide/protein: ER (signal peptide) → Golgi → เก็บใน granule → exocytosis เมื่อถูกกระตุ้น\n• Steroid: cholesterol → enzyme ใน mitochondria/SER → ไม่เก็บ หลั่งทันทีที่สร้าง\n• Amine: catecholamine (tyrosine), thyroid hormone (tyrosine บน thyroglobulin)\nTrap: thyroid hormone มี 'precursor protein' (thyroglobulin) แต่ไม่ใช่ prepro→pro hormone",
  ("physiology", "recall", "Hormone synthesis classes", ["L01"]), search="peptide hormone preprohormone prohormone synthesis signal peptide granule")
q(2, ["GPCR (Gs → cAMP)", "Cytokine receptor + JAK2-STAT (ไม่มี kinase ในตัว)", "ถูก — receptor tyrosine kinase เหมือน insulin receptor (α2β2)", "GPCR (Gs)", "GPCR (Gs/Gq)"],
  "Insulin receptor = RTK ในตัว → IGF-1 receptor เป็น RTK แบบเดียวกัน",
  "• RTK (kinase ในตัว): insulin, IGF-1, growth factors\n• Cytokine receptor + JAK: GH, prolactin, leptin, EPO\n• GPCR: glucagon, PTH, β-adrenergic, TSH, ACTH\n• Intracellular (nuclear): steroid, thyroid hormone\nTrap: GH receptor ก็ phosphorylate tyrosine แต่ใช้ JAK2 ที่มาเกาะ ไม่ใช่ kinase ของ receptor เอง",
  ("physiology", "understand", "Hormone receptor classes", ["L01"]), search="receptor tyrosine kinase insulin receptor IGF JAK STAT cytokine receptor GPCR")
q(4, ["สร้าง mRNA จาก DNA", "ถูก — RTK dimerize แล้วเติม phosphate บน tyrosine ของกันและกัน", "ติด ubiquitin เพื่อส่งไปย่อยใน proteasome", "เติม carbohydrate", "ตัด protein"],
  "RTK เติม phosphate บน tyrosine ของตัวเอง = autophosphorylation",
  "• Ligand จับ → receptor dimerize → kinase domain phosphorylate กันเอง (trans-autophosphorylation)\n• P-tyrosine เป็นที่จับของ adaptor (IRS, SH2 protein) → PI3K/Akt, Ras/MAPK\nTrap: เรียกว่า 'auto' แม้จริงๆ จะเป็น cross-phosphorylation ระหว่าง 2 subunit",
  ("physiology", "recall", "RTK signaling", ["L01", "L10"]), style="both",
  mech=["Ligand จับ RTK", "Receptor dimerization", "Intrinsic tyrosine kinase active", {"s": "Autophosphorylation ของ tyrosine residues", "answer": True}, {"s": "Docking ของ adaptor (IRS/SH2)", "note": "→ PI3K/Akt, MAPK"}],
  search="receptor tyrosine kinase autophosphorylation dimerization tyrosine residues")
q(5, ["α-glucosidase inhibitor — ADR ทาง GI", "ไม่มีผลต่อ fluid; ADR = lactic acidosis, GI", "DPP-4 inhibitor (saxagliptin/alogliptin มีสัญญาณ HF แต่ไม่ใช่ตัวหลักที่ข้อสอบต้องการ)", "Sulfonylurea — ADR = hypoglycemia, weight gain", "ถูก — TZD (PPAR-γ) → fluid retention → HF"],
  "Pioglitazone (TZD) → Na/water retention → edema → ทำให้ heart failure แย่ลง",
  "• TZD: PPAR-γ agonist → ↑ insulin sensitivity\n• ADR: fluid retention/edema, HF, weight gain, fracture (ดูข้อ 79)\n• ห้ามใช้ใน NYHA III–IV HF\nTrap: SGLT2i (empagliflozin) กลับ 'ลด' HF hospitalization",
  ("pharmacology", "recall", "TZD adverse effects (HF)", ["L11"]), search="pioglitazone thiazolidinedione heart failure edema fluid retention")
q(6, ["เลี้ยง adrenal gland", "เลี้ยง thyroid", "เลี้ยง posterior pituitary เป็นหลัก", "ถูก — นำ CRH จาก median eminence มายัง anterior pituitary", "เลี้ยง thyroid"],
  "Hypophyseal portal vein อุดตัน → CRH ไปไม่ถึง corticotroph → ACTH ไม่หลั่ง",
  "• Superior hypophyseal a. → primary capillary plexus (median eminence) → รับ releasing hormone\n• Hypophyseal portal veins → secondary plexus ใน anterior pituitary\n• Inferior hypophyseal a. → posterior pituitary\nTrap: anterior pituitary ไม่มีเส้นประสาทจาก hypothalamus — ใช้ portal system อย่างเดียว",
  ("anatomy", "apply", "Hypophyseal portal system", ["L02", "L03"]), style="both",
  mech=["Portal vein อุดตัน", "CRH จาก median eminence ไปไม่ถึง anterior pituitary", "Corticotroph ไม่ถูกกระตุ้น", {"s": "ACTH ↓", "answer": True}],
  search="hypophyseal portal system superior inferior hypophyseal artery median eminence anterior pituitary blood supply")
q(8, ["Prolactin ไม่เกี่ยวกับการเจริญเติบโต", "Oxytocin ไม่เกี่ยว", "IGF-1 ↑ = gigantism/acromegaly", "ถูก — GH/IGF-1 axis บกพร่อง → เตี้ย", "ACTH ↑ ไม่ทำให้เตี้ยโดยตรง"],
  "เด็กเตี้ยโตช้า → GH deficiency หรือ GH resistance → IGF-1 ต่ำ",
  "• GH → ตับสร้าง IGF-1 → growth plate (chondrocyte) โต\n• GH deficiency: GH ↓, IGF-1 ↓\n• Laron (GH receptor defect): GH ↑ แต่ IGF-1 ↓ (ดูข้อ 28)\nTrap: วัด IGF-1 เป็น screening ดีกว่า GH (GH หลั่งเป็น pulse)",
  ("physiology", "understand", "GH–IGF-1 axis in growth", ["L03", "L07"]), style="both",
  mech=["GH ↓ (หรือ GH receptor defect)", {"s": "IGF-1 จากตับ ↓", "answer": True}, "Chondrocyte proliferation ที่ growth plate ↓", "Short stature"],
  search="growth hormone IGF-1 short stature growth deficiency")
q(10, ["Thyroglobulin สร้างจาก gene TG", "ถูก — NIS (basolateral) นำ I⁻ เข้าเซลล์", "TPO ทำ oxidation/organification/coupling", "TSH หลั่งจาก pituitary", "Coupling เป็นงานของ TPO"],
  "NIS mutation → iodide trapping บกพร่อง → สร้าง T3/T4 ไม่ได้",
  "• ขั้นสร้าง thyroid hormone: 1) I⁻ trapping (NIS, ใช้ Na gradient) 2) Oxidation (TPO + H2O2) 3) Organification → MIT/DIT 4) Coupling (TPO) → T3/T4 5) Endocytosis + proteolysis\n• Pendrin = นำ I⁻ ออกด้าน apical\nTrap: perchlorate/thiocyanate ยับยั้ง NIS เหมือนกัน",
  ("physiology", "understand", "Thyroid hormone synthesis steps", ["L03"]), style="both",
  mech=["NIS mutation", {"s": "Iodide uptake เข้า follicular cell ↓", "answer": True}, "Organification ↓", "T3/T4 ↓", "TSH ↑ → goiter"],
  search="sodium iodide symporter NIS iodide trapping thyroid peroxidase organification coupling")
q(11, ["ถูก — C cell tumor: calcitonin ↑ + amyloid stroma + diarrhea/flushing", "Nuclear features (Orphan Annie, groove) ไม่มี amyloid", "Benign ไม่มี calcitonin ↑", "Autoimmune, ไม่ใช่ mass โตเร็ว + calcitonin", "โตเร็วมากแต่ไม่สร้าง calcitonin/amyloid"],
  "Calcitonin ↑ + amyloid (จาก procalcitonin) → Medullary thyroid carcinoma",
  "• MTC: parafollicular C cell; amyloid ใน stroma (Congo red +); ส่ง calcitonin, CEA\n• Diarrhea/flushing จาก calcitonin, VIP, serotonin\n• สัมพันธ์ MEN 2A/2B (RET)\nTrap: anaplastic ก็โตเร็ว + hoarseness แต่ไม่มี calcitonin/amyloid",
  ("pathology", "apply", "Medullary thyroid carcinoma", ["L04"]), search="medullary thyroid carcinoma calcitonin amyloid C cell MEN")
q(12, ["ต้องมี calcitonin ↑/amyloid", "ต้องมี nuclear features (ground glass, groove, inclusion)", "ถูก — follicles + capsular/vascular invasion + bland nuclei", "Lymphocytic infiltrate + Hürthle cell", "Pleomorphic มาก โตเร็ว"],
  "Follicular lesion + capsular/vascular invasion = follicular carcinoma",
  "• Follicular adenoma vs carcinoma แยกด้วย capsular/vascular invasion เท่านั้น (FNA แยกไม่ได้)\n• Follicular carcinoma กระจายทาง blood (bone, lung)\n• Papillary แยกด้วย nuclear features ไม่ใช่ invasion\nTrap: 'bland nuclei' = ไม่ใช่ papillary",
  ("pathology", "apply", "Follicular thyroid carcinoma", ["L04"]), search="follicular carcinoma capsular vascular invasion follicular adenoma")
q(13, ["ไม่มี nuclear inclusion/groove", "Benign colloid + follicles", "Granulomatous, painful", "ถูก — nuclear groove + pseudoinclusion = papillary", "Lymphocytes + Hürthle cells"],
  "Nuclear groove + intranuclear inclusion บน FNA → papillary thyroid carcinoma",
  "• PTC nuclear features: ground glass (Orphan Annie), groove, pseudoinclusion, overlapping\n• Psammoma bodies, papillae\n• กระจายทาง lymphatics; พบบ่อยสุด; RET/PTC, BRAF\nTrap: วินิจฉัย PTC ได้จาก FNA (nuclear features) ต่างจาก follicular ที่ต้องดู invasion",
  ("pathology", "apply", "Papillary thyroid carcinoma cytology", ["L04"]), search="papillary carcinoma nuclear groove inclusion orphan annie psammoma")
q(14, ["ไม่ใช่ผลของยา (เป็นอาการ thyrotoxicosis)", "เป็นอาการของโรค", "MMI ข้ามรกได้ → fetal 'hypo'thyroidism/goiter ไม่ใช่ hyper", "ถูก — MMI ใน 1st trimester → aplasia cutis, choanal/esophageal atresia", "Hepatotoxicity รุนแรงเป็นของ PTU"],
  "MMI ช่วง 6–10 สัปดาห์ (organogenesis) → teratogenic (methimazole embryopathy)",
  "• 1st trimester: ใช้ PTU (MMI teratogenic)\n• 2nd–3rd trimester: เปลี่ยนกลับเป็น MMI (PTU hepatotoxic)\n• MMI embryopathy: aplasia cutis, choanal atresia, TE fistula\nTrap: ทั้งสองข้ามรก → fetal hypothyroidism ได้ ไม่ใช่ hyperthyroidism",
  ("pharmacology", "recall", "Antithyroid drugs in pregnancy", ["L05"]), search="methimazole pregnancy first trimester teratogenic PTU aplasia cutis")
q(15, ["ถูก — MMI teratogenic ใน 1st trimester", "จริง แต่เป็นเหตุผลที่ 'ไม่' ใช้ PTU ตลอด ไม่ใช่เหตุผลให้เปลี่ยนเป็น PTU", "ผิด — PTU ใช้เฉพาะ 1st trimester แล้วเปลี่ยนกลับเป็น MMI", "MMI ได้ผลดี", "PTU ADR มากกว่า (hepatotoxic)"],
  "เปลี่ยนเป็น PTU ใน 1st trimester เพราะ MMI เสี่ยง congenital malformation",
  "• PTU: ยับยั้ง TPO + peripheral 5'-deiodinase (T4→T3); ADR = fulminant hepatitis\n• MMI: potency สูง, วันละครั้ง; teratogenic ใน 1st trimester\n• Agranulocytosis เกิดได้ทั้งคู่\nTrap: C ฟังดูดีแต่ผิด — PTU ไม่ใช้ตลอดการตั้งครรภ์",
  ("pharmacology", "apply", "Antithyroid drugs in pregnancy", ["L05"]), search="PTU methimazole pregnancy switch hepatotoxicity first trimester")
q(17, ["ถูก — insulin ↑ + hypoglycemia + chromogranin A (neuroendocrine) = insulinoma", "Chromogranin + แต่อาการคือ HT/catecholamine ไม่ใช่ hypoglycemia + insulin ↑", "ไม่สร้าง insulin", "ไม่ใช่ tumor", "PTH ↑ + hypercalcemia"],
  "Hypoglycemia + insulin ↑ + chromogranin A (+) → insulinoma (pancreatic NET)",
  "• Chromogranin A = marker ของ neuroendocrine cell (granule)\n• Insulinoma: Whipple triad, insulin ↑ + C-peptide ↑ (แยกจาก exogenous insulin ที่ C-peptide ↓)\n• β-cell tumor พบบ่อยสุดของ pancreatic NET\nTrap: pheochromocytoma ก็ chromogranin + — ใช้อาการ/lab แยก",
  ("pathology", "apply", "Insulinoma", ["L10", "L04"]), search="insulinoma chromogranin neuroendocrine tumor hypoglycemia C-peptide")
q(18, ["Primary adrenal insufficiency ก็เข้าได้ แต่ในเด็ก 2 ขวบ salt-wasting ต้องนึกถึง CAH ก่อน", "Catecholamine ↑ + HT", "Cortisol ↑", "ถูก — cortisol ↓ + aldosterone ↓ + ACTH ↑ (hyperpigment) ในเด็กเล็ก", "Cortisol ↓ แต่ DOC ↑ → HT + hypokalemia ไม่ใช่ hyponatremia"],
  "เด็กเล็ก + salt wasting + cortisol↓ aldo↓ ACTH↑ → 21-hydroxylase deficiency (CAH)",
  "• 21-OH ขาด → ไม่มี 11-deoxycortisol/DOC → cortisol ↓ + aldosterone ↓\n• ACTH ↑ → precursor ไปทาง androgen (17-OHP ↑) → virilization\n• Salt-wasting: Na ↓, K ↑, hypotension, vomiting\n• 11β-OH ขาด: DOC ↑ → HT + K ↓ (ต่างกันตรงนี้)\nTrap: Addison ก็ lab แบบเดียวกัน — ใบ้ที่อายุ 2 ปี (congenital) และ 17-OHP ↑",
  ("physiology", "apply", "CAH: 21-hydroxylase deficiency", ["CC2", "L08"]), style="both",
  mech=["21-hydroxylase ขาด", "Cortisol ↓ + Aldosterone ↓", "Negative feedback ↓ → ACTH ↑", {"s": "Hyperpigmentation + Na ↓/K ↑", "answer": True}, "Precursor → androgen ↑"],
  search="21-hydroxylase deficiency congenital adrenal hyperplasia salt wasting 17-hydroxyprogesterone")
q(20, ["ENaC gain-of-function — HT + K ↓ แต่ไม่ใช่ 11β-HSD2", "ถูก — 11β-HSD2 ขาด → cortisol จับ MR ที่ไต", "Aldosterone ↑ (โจทย์บอกไม่มี aldosterone excess)", "Cortisol ↑ ทั่วร่างกาย", "Catecholamine ↑"],
  "11β-HSD2 mutation → cortisol ไม่ถูกเปลี่ยนเป็น cortisone → จับ MR → AME syndrome",
  "• 11β-HSD2 ที่ distal nephron: cortisol → cortisone (ไม่จับ MR) ปกป้อง MR ให้ aldosterone\n• ขาด/ถูกยับยั้ง (licorice) → cortisol กระตุ้น MR → Na retention, HT, K ↓, renin ↓, aldosterone ↓\nTrap: โจทย์จริงจำมาเป็น 11β-hydroxylase (ดูข้อ 21) — อ่านชื่อ enzyme ให้ดี hydroxysteroid dehydrogenase ≠ hydroxylase",
  ("physiology", "apply", "Apparent mineralocorticoid excess", ["CC2"]), style="both",
  mech=["11β-HSD2 ใช้ไม่ได้", "Cortisol ไม่ถูกเปลี่ยนเป็น cortisone ที่ไต", "Cortisol จับ mineralocorticoid receptor", "ENaC/Na⁺-K⁺ ATPase ↑", {"s": "HT + hypokalemia, renin ↓ aldosterone ↓", "answer": True}],
  search="11 beta hydroxysteroid dehydrogenase type 2 apparent mineralocorticoid excess cortisol mineralocorticoid receptor licorice",
  review="ผู้จำหมายเหตุว่าโจทย์จริงถามเรื่อง 11β-hydroxylase — ตัวเลือกที่เติมอาจไม่ตรงข้อสอบจริง")
q(21, ["DOC ↑ → Na retention → BP ↑ ไม่ใช่ ↓", "DOC มีฤทธิ์ mineralocorticoid → K ↓", "ถูก — DOC เป็น mineralocorticoid → Na/water retention → HT", "Cortisol ↓ ทำ hypoglycemia ได้ แต่ไม่ใช่ผลของ DOC", "ไม่เกิดเพราะ DOC ทดแทน mineralocorticoid ได้"],
  "11β-hydroxylase ขาด → DOC สะสม → ฤทธิ์ mineralocorticoid → hypertension (+ K ↓)",
  "• 11β-OH เปลี่ยน DOC → corticosterone และ 11-deoxycortisol → cortisol\n• ขาด → DOC ↑ (mineralocorticoid), androgen ↑ → virilization + HT + K ↓ + renin ↓\n• ต่างจาก 21-OH ที่ salt-wasting\nTrap: aldosterone ต่ำแต่ BP สูง เพราะ DOC ทำงานแทน",
  ("physiology", "apply", "CAH: 11β-hydroxylase deficiency", ["CC2"]), style="both",
  mech=["11β-hydroxylase ขาด", "Cortisol ↓ → ACTH ↑", "11-DOC สะสม", "DOC จับ MR → Na/water retention", {"s": "Hypertension", "answer": True}, "K ↓, renin ↓ → aldosterone ↓"],
  search="11 beta hydroxylase deficiency deoxycorticosterone DOC hypertension hypokalemia virilization")
q(23, ["ถูก — exogenous steroid กด CRH/ACTH → zona fasciculata/reticularis ฝ่อ", "เกิดจาก ACTH ↑ เรื้อรัง", "Waterhouse–Friderichsen (sepsis)", "ไม่เกี่ยว", "ไม่ใช่ผลของยา"],
  "Steroid จากภายนอกนาน → ACTH ↓ → adrenal cortex atrophy (bilateral)",
  "• Exogenous glucocorticoid → negative feedback → CRH/ACTH ↓\n• ACTH เป็น trophic hormone ของ zona fasciculata/reticularis → ฝ่อ\n• Zona glomerulosa ยังปกติ (คุมด้วย RAAS)\n• หยุดยากะทันหัน → adrenal crisis → ต้อง taper\nTrap: nodular hyperplasia เกิดเมื่อ ACTH ↑ ไม่ใช่ ↓",
  ("pathology", "understand", "Iatrogenic adrenal atrophy", ["L09", "CC2"]), style="both",
  mech=["Exogenous cortisol นาน", "Negative feedback → CRH/ACTH ↓", "ขาด trophic effect ต่อ zona fasciculata/reticularis", {"s": "Adrenal cortical atrophy", "answer": True}],
  search="exogenous glucocorticoid adrenal atrophy ACTH suppression withdrawal taper adrenal crisis")
q(25, ["Catecholamine ↑ + HT", "ถูก — cortisol ↓ + ACTH ↑ = ปัญหาที่ adrenal", "ACTH ต่ำ ไม่มี hyperpigmentation", "CRH ↓ → ACTH ต่ำ", "Aldosterone ↑ + HT + K ↓"],
  "Cortisol ↓ + ACTH ↑ + hyperpigmentation → primary adrenal insufficiency",
  "• Primary (adrenal): cortisol ↓, ACTH ↑, aldosterone ↓ → hyperpigment + K ↑\n• Secondary (pituitary): ACTH ↓; aldosterone ปกติ; ไม่มี hyperpigment\n• Tertiary (hypothalamus): CRH ↓ → ACTH ↓\nTrap: ACTH ↑ ใช้แยก primary ได้ทันที",
  ("clinical", "apply", "Adrenal insufficiency: primary vs secondary", ["CC2", "L08"]), search="primary adrenal insufficiency Addison ACTH cortisol secondary tertiary hyperpigmentation")
q(27, ["Cortisol ลด glucose uptake ใน muscle (insulin antagonist)", "Cortisol เพิ่ม glycogen ที่ตับได้ แต่ข้อนี้ต้องการผลหลักต่อ catabolism", "ถูก — cortisol เพิ่ม lipolysis (permissive ต่อ catecholamine/GH)", "ทิศกลับ — cortisol เพิ่ม gluconeogenesis", "ทิศกลับ — cortisol เพิ่ม protein catabolism"],
  "Cortisol = catabolic/counter-regulatory: ↑ lipolysis, ↑ proteolysis, ↑ gluconeogenesis",
  "• Cortisol ↑ blood glucose: ↑ gluconeogenesis (ตับ), ↓ glucose uptake (muscle/fat)\n• ↑ protein catabolism → amino acid เป็นสารตั้งต้น\n• ↑ lipolysis (permissive) แต่ระยะยาว fat redistribution (central obesity)\nTrap: B กำกวม (cortisol ↑ hepatic glycogen) — แต่ตัวเลือกอื่นผิดทิศชัด",
  ("physiology", "understand", "Metabolic actions of cortisol", ["L06", "L10"]), search="cortisol metabolic effects gluconeogenesis lipolysis protein catabolism glucose uptake",
  review="B (Increase glycogen synthesis ที่ตับ) ก็เป็นผลจริงของ cortisol — ยืนตามเฉลย C แต่ตัวเลือกกำกวม")
q(28, ["ถูก — recombinant IGF-1 ใช้เมื่อ IGF-1 ต่ำทั้งที่ GH ปกติ/สูง (GH resistance)", "Somatostatin analog — ลด GH", "Dopamine agonist — ลด prolactin", "GH receptor antagonist — ใช้ใน acromegaly", "ADH analog"],
  "IGF-1 ต่ำ แต่ GH ปกติ/สูง (GH insensitivity) → ให้ IGF-1 โดยตรง = mecasermin",
  "• Somatropin = rhGH (GH deficiency)\n• Mecasermin = rhIGF-1 (primary IGF-1 deficiency, Laron); ADR = hypoglycemia\n• Octreotide, pegvisomant = รักษา acromegaly\nTrap: ให้ GH เพิ่มไม่ช่วยถ้า receptor/post-receptor บกพร่อง",
  ("pharmacology", "apply", "GH/IGF-1 drugs (mecasermin)", ["L07"]), search="mecasermin IGF-1 recombinant somatropin GH insensitivity Laron")
q(29, ["ไม่ใช่กลไก", "ทิศกลับ — D2 antagonist (antipsychotic) ทำ prolactin ↑", "ถูก — D2 agonist → lactotroph ↓ prolactin", "ไม่ใช่กลไกหลัก", "ไม่ใช่กลไก"],
  "Cabergoline = D2 agonist → ยับยั้ง prolactin (เหมือน dopamine จาก hypothalamus)",
  "• Dopamine (PIH) จาก hypothalamus กด lactotroph ผ่าน D2 (Gi)\n• Cabergoline > bromocriptine: half-life ยาว (สัปดาห์ละ 1–2 ครั้ง), ADR น้อยกว่า\n• ใช้ใน prolactinoma, ลด tumor size\nTrap: ยา D2 antagonist (metoclopramide, antipsychotic) ทำ galactorrhea",
  ("pharmacology", "recall", "Dopamine agonists for hyperprolactinemia", ["L07"]), search="cabergoline bromocriptine dopamine D2 agonist prolactin prolactinoma")
q(30, ["Cortisol ไม่ได้สร้าง melanin", "Aldosterone ↓ ใน primary AI", "ถูก — POMC → ACTH + α-MSH ↑ → MC1R ที่ melanocyte", "Cortisol ต่ำ ไม่ใช่เกิน", "ไม่เกี่ยว"],
  "Cortisol ↓ → ACTH ↑ (จาก POMC พร้อม MSH) → กระตุ้น melanocyte → hyperpigmentation",
  "• POMC → ACTH, β-LPH → α-MSH, β-endorphin\n• ACTH จับ MC1R (melanocortin 1 receptor) ได้ด้วย\n• พบที่ palmar crease, gum, buccal mucosa, scar\nTrap: secondary AI (ACTH ต่ำ) ไม่มี hyperpigmentation",
  ("physiology", "understand", "Hyperpigmentation in primary AI (POMC)", ["CC2", "L03"]), style="both",
  mech=["Adrenal ถูกทำลาย → cortisol ↓", "Negative feedback ↓", "POMC ↑ ใน corticotroph", "ACTH + α-MSH ↑", {"s": "MC1R บน melanocyte → melanin ↑", "answer": True}],
  search="POMC ACTH MSH melanocortin hyperpigmentation primary adrenal insufficiency")
q(32, ["Hyperparathyroidism", "SIADH/ DI", "ถูก — GH ↑ ในผู้ใหญ่ (epiphysis ปิดแล้ว) → acromegaly", "Cushing", "Thyrotoxicosis"],
  "มือเท้าโต + ใบหน้าหยาบ + prognathism ในผู้ใหญ่ → acromegaly (GH ↑)",
  "• GH excess ก่อน epiphysis ปิด = gigantism; หลังปิด = acromegaly\n• Screening: IGF-1; ยืนยัน: OGTT ไม่กด GH\n• สาเหตุ: somatotroph adenoma; รักษา: surgery, octreotide, pegvisomant\nTrap: ผู้ป่วยเสียชีวิตจาก cardiovascular disease (cardiomyopathy, HT, DM)",
  ("clinical", "recall", "Acromegaly", ["L07", "L03"]), search="acromegaly growth hormone excess prognathism coarse facial features")
q(33, ["ถูก — primary hyperthyroidism: T3/T4 ↑ กด TSH", "TSH-secreting adenoma (secondary) — พบน้อย", "Primary hypothyroidism", "Secondary/central hypothyroidism", "Euthyroid"],
  "Graves (diffuse goiter + thyrotoxic) → T3/T4 ↑ + TSH suppressed",
  "• Primary hyper: T4 ↑, TSH ↓\n• Primary hypo: T4 ↓, TSH ↑\n• Central: T4 กับ TSH ไปทางเดียวกัน\nTrap: TSH เป็น test ที่ไวที่สุดใน primary thyroid disease",
  ("clinical", "apply", "Thyroid function test patterns", ["L03", "L05"]), search="thyroid function test TSH free T4 hyperthyroidism Graves suppressed")
q(34, ["11β-hydroxylase inhibitor (ลด cortisol)", "ถูก — progesterone + glucocorticoid receptor antagonist (ยุติการตั้งครรภ์)", "Adrenolytic (ทำลาย adrenal cortex)", "11β-hydroxylase inhibitor", "Mineralocorticoid agonist"],
  "Antagonist ที่ progesterone + glucocorticoid receptor = mifepristone (RU-486)",
  "• Mifepristone: PR antagonist (ยุติการตั้งครรภ์ + misoprostol) + GR antagonist (Cushing)\n• Metyrapone, osilodrostat: 11β-hydroxylase inhibitor\n• Ketoconazole: ยับยั้ง CYP หลายตัว; Mitotane: adrenolytic\nTrap: ทุกตัวขึ้นต้น 'M' — จำกลไกแยกให้ชัด",
  ("pharmacology", "recall", "Steroid receptor antagonists / adrenal inhibitors", ["L09"]), search="mifepristone progesterone glucocorticoid receptor antagonist metyrapone mitotane osilodrostat")
q(35, ["ถูก — GR → annexin-1 (lipocortin) ↑ → ยับยั้ง PLA2 → AA ↓", "เป็นกลไกของ NSAID/coxib (steroid ลดการ 'สร้าง' COX-2 ไม่ใช่ competitive)", "กลไก montelukast", "กลไก anti-TNF biologic", "Steroid ทำให้ lysosomal membrane 'เสถียร'"],
  "Prednisolone → annexin-1 → ยับยั้ง phospholipase A2 → ไม่มี arachidonic acid → PG/LT ↓",
  "• Glucocorticoid จับ GR ใน cytoplasm → nucleus → transactivation (annexin-1) + transrepression (NF-κB, AP-1)\n• ลด COX-2, cytokines (IL-1, TNF), adhesion molecule\n• ลดทั้ง PG และ LT (เพราะตัดต้นทาง)\nTrap: B ฟังคล้าย แต่ steroid ไม่ใช่ competitive inhibitor ของ COX",
  ("pharmacology", "understand", "Anti-inflammatory MOA of glucocorticoids", ["L09"]), style="both",
  mech=["Prednisolone จับ GR", "GR เข้า nucleus → annexin-1 (lipocortin) ↑", {"s": "Phospholipase A2 ถูกยับยั้ง", "answer": True}, "Arachidonic acid ↓", "PG + LT ↓ → inflammation ↓"],
  search="glucocorticoid anti-inflammatory phospholipase A2 lipocortin annexin NF-kB arachidonic",
  review="ผู้จำบอกว่าจำตัวเลือกไม่ได้ เติมเอง — ตัวเลือกอาจไม่ตรงข้อสอบจริง")
q(37, ["Aldosterone ↑ → HT + K ↓ ตรงข้าม", "ACTH ต่ำ → ไม่มี hyperpigmentation; aldosterone ปกติ", "มักเป็น cortisol/androgen excess", "ถูก — hyperpigment + K ↑ + postural hypotension + salt craving", "ACTH ต่ำ: ไม่มี hyperpigment, K ปกติ"],
  "Hyperpigmentation + hyperkalemia + hyponatremia + hypotension → primary adrenal insufficiency (Addison)",
  "• Primary AI: ขาดทั้ง glucocorticoid + mineralocorticoid → Na ↓, K ↑, hypotension, salt craving\n• Glucocorticoid ↓ → hypoglycemia, fatigue, weight loss\n• ACTH ↑ → hyperpigmentation\n• สาเหตุบ่อย: autoimmune, TB\nTrap: K ↑ ชี้ว่า aldosterone ขาด = adrenal เอง (secondary ไม่มี K ↑)",
  ("clinical", "apply", "Addison disease presentation", ["CC2"]), search="Addison disease primary adrenal insufficiency hyperkalemia hyponatremia hyperpigmentation salt craving postural hypotension")
q(38, ["ใช้เมื่อสงสัย pheochromocytoma (paroxysmal symptoms)", "ใช้เมื่อสงสัย Cushing", "K 2.9 + HT ดื้อยา ต้องหาสาเหตุ", "Renovascular HT — renin ↑ (ทำหลัง ARR)", "ถูก — HT + hypokalemia → screen primary aldosteronism ด้วย ARR"],
  "HT + hypokalemia (ไม่ได้เกิดจาก GI) → screen primary aldosteronism ด้วย PAC/PRA (ARR)",
  "• ข้อบ่งชี้ screen PA: HT + K ↓ (แม้ได้ diuretic), resistant HT, adrenal incidentaloma\n• ARR = PAC/PRA สูง + PAC สูง → ยืนยันด้วย saline/captopril test\n• Thiazide ทำ K ↓ ได้ แต่ K 2.9 รุนแรงเกิน → ต้องหาสาเหตุ\nTrap: ต้องแก้ K ให้ปกติก่อนวัด (hypokalemia กด aldosterone → false negative)",
  ("clinical", "apply", "Screening primary aldosteronism (ARR)", ["L08", "SDL1"]), search="aldosterone renin ratio primary aldosteronism screening hypokalemia hypertension")
q(40, ["ถูก — insulin ↓ → lipolysis → FFA → β-oxidation → acetyl-CoA เกิน → ketone", "β-oxidation 'เพิ่ม' ไม่ใช่ลด", "Insulin ขาด → uptake ลด", "Glycogen synthesis ลด", "T1DM insulin ↓"],
  "Insulin ↓ + glucagon ↑ → lipolysis → acetyl-CoA เกิน capacity ของ TCA → ketogenesis",
  "• Insulin ↓ → HSL active → FFA ไปตับ\n• Glucagon ↑ → malonyl-CoA ↓ → CPT-1 ไม่ถูกยับยั้ง → β-oxidation ↑\n• Acetyl-CoA ↑ + oxaloacetate ไปทาง gluconeogenesis → ketone (acetoacetate, β-OHB)\nTrap: B ทิศกลับ — fatty acid oxidation เพิ่มขึ้น",
  ("biochem", "understand", "Ketogenesis in insulin deficiency", ["L10", "SDL4"]), style="sequence",
  mech=["Insulin ↓ / glucagon ↑", "Hormone-sensitive lipase ↑ → lipolysis ↑", "FFA → ตับ → β-oxidation ↑", {"s": "Acetyl-CoA เกิน", "answer": True}, "Ketone bodies ↑ (DKA)"],
  search="ketogenesis insulin deficiency lipolysis acetyl-CoA beta oxidation ketone bodies")
q(41, ["ไม่ใช่กลไกหลัก", "Glucose absorption ไม่ได้ลด", "เกิดเมื่อ glucose > renal threshold (ไม่ใช่กลไก normalize)", "ถูก — β-cell ชดเชยด้วย hyperinsulinemia", "สมองใช้ GLUT1/3 ไม่ขึ้นกับ insulin"],
  "Insulin resistance → β-cell หลั่ง insulin มากขึ้นชดเชย → glucose ปกติได้ระยะหนึ่ง",
  "• ระยะแรกของ T2DM: insulin resistance + compensatory hyperinsulinemia → glucose ปกติ\n• เมื่อ β-cell ชดเชยไม่ไหว (β-cell failure) → IFG/IGT → DM\nTrap: glucosuria เป็นผลของ hyperglycemia ไม่ใช่กลไกควบคุม",
  ("physiology", "understand", "Compensatory hyperinsulinemia", ["SDL3", "SDL4"]), style="sequence",
  mech=["Insulin resistance", "Glucose uptake ↓ → blood glucose ↑ เล็กน้อย", {"s": "β-cell หลั่ง insulin ↑", "answer": True}, "Glucose กลับสู่ปกติ (จนกว่า β-cell fail)"],
  search="insulin resistance compensatory hyperinsulinemia beta cell failure type 2 diabetes")
q(42, ["ถูก — insulin → PFK-2 dephosphorylated (active) → F2,6BP ↑ + GLUT4 → muscle uptake ↑", "PFK-2 active ต้องให้ F2,6BP ↑ ไม่ใช่ low", "Insulin ทำ dephosphorylation ไม่ใช่ phosphorylation", "ทุกอย่างลด = ผลของ glucagon", "Phosphorylation = ผลของ glucagon (PKA)"],
  "Insulin → protein phosphatase → PFK-2 dephosphorylated (active) → F2,6BP ↑ → glycolysis ↑; GLUT4 → muscle uptake ↑",
  "• Bifunctional enzyme PFK-2/FBPase-2 ที่ตับ\n• Insulin (phosphatase): dephospho → kinase active → F2,6BP ↑ → PFK-1 ↑ → glycolysis\n• Glucagon (PKA): phospho → phosphatase active → F2,6BP ↓ → gluconeogenesis\n• Insulin → GLUT4 translocation ใน muscle/fat\nTrap: 'phosphorylation = active' ใช้ไม่ได้กับ PFK-2 (และ glycogen synthase)",
  ("biochem", "apply", "Insulin regulation of PFK-2 / F2,6BP", ["L10", "SDL3"]), style="sequence", src="A",
  mech=["Insulin ↑", "Protein phosphatase ↑", "PFK-2 dephosphorylated → kinase active", {"s": "F2,6BP ↑ → PFK-1 ↑ → glycolysis ↑", "answer": True}, {"s": "GLUT4 translocation → muscle glucose uptake ↑", "answer": True}],
  options={"A": "PFK-2 phosphorylation: No · activity: High · F2,6BP: Increase · muscle glucose uptake: Increase",
           "B": "No · Low · Decrease · Increase", "C": "Yes · High · Increase · Increase",
           "D": "No · Low · Decrease · Decrease", "E": "Yes · High · Increase · Decrease"},
  search="PFK-2 fructose 2,6-bisphosphate insulin glucagon phosphorylation GLUT4 glycolysis")
q(44, ["Loss of circadian rhythm มีจริงใน Cushing แต่ไม่ใช่สิ่งที่ DST ทดสอบ", "เป็นผล ไม่ใช่กลไกที่ test วัด", "ถูก — dexamethasone กด ACTH ไม่ได้ = feedback เสีย (autonomous)", "Dexamethasone ไม่ cross-react กับ cortisol assay (จึงใช้)", "CBG ↑ (เช่น estrogen) ทำ total cortisol ↑ ได้ แต่ไม่ใช่คำอธิบายหลักใน Cushingoid"],
  "1 mg overnight DST แล้ว cortisol ไม่ถูกกด → loss of negative feedback → Cushing syndrome",
  "• 1 mg overnight DST: ปกติ cortisol เช้า < 1.8 µg/dL\n• Cushing (ทุกสาเหตุ) กดไม่ลง → แยกสาเหตุด้วย ACTH + high-dose DST\n• Test อื่น: 24-h UFC, late-night salivary cortisol (circadian)\nTrap: dexamethasone ถูกเลือกเพราะไม่ถูกวัดใน cortisol assay",
  ("clinical", "understand", "Dexamethasone suppression test", ["L08", "SDL1"]), search="dexamethasone suppression test overnight 1 mg Cushing syndrome negative feedback cortisol")
q(45, ["ถูก — ghrelin จากกระเพาะ → hypothalamus (NPY/AgRP) → หิว", "Satiety (incretin)", "Satiety signal ระยะยาว", "Adipose → satiety (POMC)", "Satiety จาก duodenum"],
  "Ghrelin = hunger hormone (stomach); ที่เหลือเป็น satiety signal",
  "• Orexigenic: ghrelin, NPY, AgRP\n• Anorexigenic: leptin, insulin, GLP-1, PYY, CCK, POMC/α-MSH\n• Obesity: leptin resistance\nTrap: ghrelin สูงก่อนมื้ออาหาร ลดลงหลังกิน",
  ("physiology", "recall", "Appetite hormones", ["CCX"]), search="ghrelin hunger leptin satiety appetite NPY POMC hypothalamus")
q(46, ["ต้องมี ketone + pH ต่ำจาก ketoacid", "ถูก — glucose สูงมาก + dehydration + confusion + ketone (–) ในผู้สูงอายุ", "ไม่อธิบาย glucose 460", "ไม่มีข้อมูล infection", "Glucose สูง ไม่ใช่ต่ำ"],
  "ผู้สูงอายุ glucose สูง + dehydrated + ซึม + ketone (–) → HHS",
  "• HHS: glucose > 600, osm > 320, pH > 7.3, ketone น้อย/ไม่มี (insulin พอกด lipolysis)\n• DKA: glucose > 250, pH < 7.3, HCO3 < 18, ketone +\n• HHS พบใน T2DM ผู้สูงอายุ dehydrate มาก, mortality สูงกว่า\nTrap: โจทย์เขียน 'normal pH 7.10' ขัดกัน (7.10 = acidosis) — น่าจะจำค่าผิด ยึด ketone (–)",
  ("clinical", "apply", "HHS vs DKA", ["SDL4", "CC3"]), search="hyperosmolar hyperglycemic state DKA ketone pH osmolality criteria",
  review="Stem ขัดกัน: 'normal arterial blood pH of 7.10' — pH 7.10 ไม่ใช่ปกติ (น่าจะเป็น 7.40) ยืนตามเฉลย B")
q(47, ["Polyuria แต่ glucose ปกติ, ไม่มี ketone", "ถูก — hyperglycemia + HCO3 ↓ + ketone 4+", "Ketone ไม่สูง, pH ปกติ", "Ketone ไม่สูงแบบนี้", "Glucose สูง"],
  "Hyperglycemia + metabolic acidosis (HCO3 ↓) + ketonuria 4+ → DKA",
  "• DKA triad: hyperglycemia + ketosis + anion-gap metabolic acidosis\n• อาการ: polyuria, polydipsia, abdominal pain, Kussmaul, fruity breath\n• รักษา: IV fluid ก่อน, insulin, K replacement\nTrap: abdominal pain ใน DKA ทำให้นึกถึง surgical abdomen",
  ("clinical", "apply", "DKA diagnosis", ["SDL4", "CC3"]), search="diabetic ketoacidosis criteria bicarbonate ketone anion gap")
q(48, ["ถูก — 50-g GCT ≥ 140 mg/dL (two-step) → ทำ 100-g OGTT ยืนยัน", "HbA1c ไม่ใช้ยืนยัน GDM", "ไม่ต้องทำซ้ำ — ผิดปกติแล้วไปขั้นถัดไป", "ยังไม่วินิจฉัย GDM", "≥ 140 ผิดปกติ ต้องตรวจต่อ"],
  "Two-step: 50-g GCT 1 h = 170 (≥ 140) → 100-g OGTT 3 h",
  "• Two-step (Carpenter–Coustan): 50-g GCT ที่ 24–28 สัปดาห์; ≥ 140 → 100-g OGTT\n• 100-g OGTT: ผิดปกติ ≥ 2 ค่า (95/180/155/140) = GDM\n• One-step: 75-g OGTT (92/180/153), 1 ค่าก็พอ\nTrap: 50-g GCT ≥ 200 บางแนวทางวินิจฉัยได้เลย แต่ 170 ต้องทำ OGTT",
  ("clinical", "apply", "GDM screening (two-step)", ["SDL5"]), search="gestational diabetes 50 g glucose challenge test 100 g OGTT two step screening")
q(49, ["Insulin ต่ำได้ทั้ง T1 ระยะท้ายและ T2 ระยะท้าย", "C-peptide บอก residual β-cell function แต่ไม่จำเพาะ", "ถูก — autoantibody (GAD, IA-2, ICA) = autoimmune T1DM", "Glycemic control ไม่บอกชนิด", "บอก hyperglycemia ไม่บอกชนิด"],
  "Anti-GAD antibody = marker ของ autoimmune β-cell destruction → แยก T1 จาก T2",
  "• Autoantibodies: GAD65, IA-2, ICA, insulin autoantibody, ZnT8\n• C-peptide: ประเมิน endogenous insulin (ต่ำใน T1) — ช่วยแต่ไม่จำเพาะ\n• LADA: ผู้ใหญ่ที่ GAD +\nTrap: C-peptide เป็นตัวเลือกล่อ — ข้อสอบต้องการ 'differentiate' = autoantibody",
  ("clinical", "recall", "Lab: T1 vs T2 DM (autoantibodies)", ["SDL5"]), search="GAD antibody C-peptide type 1 type 2 diabetes differentiate autoantibody")
q(50, ["ค่า ณ ขณะนั้น", "สะท้อน 2–3 เดือน (RBC อายุ 120 วัน)", "ถูก — glycated albumin/serum protein อายุ ~ 2–3 สัปดาห์", "ค่า ณ ขณะนั้น", "ใช้วินิจฉัย ไม่ใช่ติดตาม"],
  "Glycemic control 2–3 สัปดาห์ = fructosamine (glycated serum protein)",
  "• HbA1c: 2–3 เดือน; ผิดพลาดใน hemolysis, Hb variant, CKD, ตั้งครรภ์\n• Fructosamine: 2–3 สัปดาห์ (albumin half-life ~ 20 วัน)\n• ใช้ fructosamine เมื่อ HbA1c เชื่อไม่ได้ หรือเปลี่ยนการรักษาเร็ว\nTrap: albumin ต่ำ (nephrotic, cirrhosis) ทำ fructosamine ต่ำผิด",
  ("clinical", "recall", "Fructosamine vs HbA1c", ["SDL5"]), search="fructosamine HbA1c glycated albumin weeks months glycemic control")
q(51, ["ถูก — reverse cholesterol transport (ABCA1, LCAT) นำ cholesterol กลับตับ", "ตับเป็นผู้เปลี่ยนเป็น bile acid ไม่ใช่ HDL", "เป็นบทบาทของ LDL", "HDL ต้าน inflammation", "HDL ต้าน foam cell"],
  "HDL ป้องกัน atherosclerosis ด้วย reverse cholesterol transport (+ antioxidant)",
  "• ABCA1 ที่ macrophage → cholesterol ไป nascent HDL → LCAT esterify → HDL2\n• ส่งกลับตับทาง SR-BI หรือผ่าน CETP ไป LDL/VLDL\n• PON-1 ของ HDL ต้าน LDL oxidation\nTrap: C เป็นงานของ LDL (forward transport)",
  ("biochem", "understand", "HDL reverse cholesterol transport", ["L12", "SDL7"]), search="HDL reverse cholesterol transport ABCA1 LCAT SR-BI efflux atherosclerosis")
q(52, ["Autoimmune β-cell destruction", "Insulin resistance + relative deficiency", "ถูก — diseases of exocrine pancreas (pancreatectomy) = other specific types", "เกิดในการตั้งครรภ์", "Monogenic"],
  "DM หลัง pancreatectomy = other specific type (exocrine pancreas disease, type 3c)",
  "• ADA: T1, T2, GDM, other specific types\n• Other: monogenic (MODY), exocrine pancreas (pancreatitis, pancreatectomy, CF), endocrinopathy (Cushing, acromegaly), drug (steroid)\nTrap: ต้องฉีด insulin ไม่ได้แปลว่าเป็น T1",
  ("clinical", "recall", "Classification of DM", ["SDL4", "CC3"]), search="classification diabetes other specific types exocrine pancreas pancreatectomy MODY")
q(53, ["ใช้แยก primary (adrenal) — ไม่แยก pituitary vs hypothalamus", "ถูก — ให้ CRH: pituitary defect ACTH ไม่ขึ้น; hypothalamic ACTH ขึ้น", "ใช้ใน Cushing", "ทดสอบทั้ง axis (ไม่แยกระดับ)", "ใช้ screen Cushing"],
  "ACTH ต่ำ แยก pituitary vs hypothalamus → CRH stimulation test",
  "• CRH test: secondary (pituitary) → ACTH ไม่ตอบสนอง; tertiary (hypothalamus) → ACTH ตอบสนอง (มัก exaggerated/delayed)\n• ACTH (cosyntropin) test: ยืนยัน AI, primary ไม่ตอบสนอง\n• ITT: gold standard ประเมิน HPA axis ทั้งหมด\nTrap: โจทย์ใช้คำ 'Addison' ทั้งที่ ACTH ต่ำ — Addison = primary; ยึดข้อมูล lab",
  ("clinical", "apply", "CRH stimulation test", ["SDL1", "L08"]), search="CRH stimulation test secondary tertiary adrenal insufficiency pituitary hypothalamus ACTH",
  review="Stem ใช้คำ 'Addison’s disease' กับ ACTH ต่ำ (Addison = primary) — คำตอบ B ยังถูก")
q(54, ["Cushing", "ถูก — metanephrine (O-methylated metabolite) ไวสุด", "Primary aldosteronism", "DM", "Insulinoma"],
  "Pheochromocytoma → plasma free metanephrines (หรือ 24-h urine fractionated metanephrines)",
  "• Tumor สร้าง catecholamine และเปลี่ยนเป็น metanephrine ต่อเนื่องด้วย COMT ในเซลล์ → ไวกว่าการวัด catecholamine\n• ยืนยันแล้วทำ imaging (CT/MRI), MIBG\nTrap: VMA ไวต่ำ ไม่ใช้ screen แล้ว",
  ("clinical", "recall", "Pheochromocytoma lab", ["L08"]), search="pheochromocytoma plasma free metanephrines catecholamine VMA diagnosis")
q(55, ["สมองใช้ GLUT1/3 คงที่ ไม่ขึ้นกับ fed/fast", "Fasting", "Fasting", "เกิดเมื่อ glucose เกิน threshold", "ถูก — insulin → GLUT4 → muscle uptake ↑"],
  "Fed state: insulin ↑ → GLUT4 → muscle/fat glucose uptake ↑ + glycogen synthesis",
  "• Fed: insulin ↑ glucagon ↓ → uptake ↑ (muscle, fat), glycogenesis, lipogenesis, hepatic glucose output ↓\n• Fasting: glucagon ↑ → glycogenolysis → gluconeogenesis\nTrap: muscle เป็นแหล่งรับ glucose หลังมื้อที่ใหญ่สุด",
  ("physiology", "understand", "Fed-state glucose homeostasis", ["SDL3", "L10"]), search="fed state insulin GLUT4 muscle glucose uptake glycogen synthesis absorptive")
q(56, ["ทิศกลับ — SU ปิด K-ATP", "ถูก — K-ATP ปิด → depolarization", "Granule หลั่งโดย Ca²⁺ ไม่ใช่ 'voltage-gated channel'", "Ca²⁺ ใน cell เพิ่ม", "Ca²⁺ channel เปิด"],
  "Sulfonylurea จับ SUR1 → ปิด K-ATP → depolarization → Ca²⁺ เข้า → exocytosis insulin",
  "• Glucose → ATP ↑ → K-ATP (Kir6.2/SUR1) ปิด → depolarize → VDCC เปิด → Ca²⁺ ↑ → insulin release\n• SU/meglitinide ข้ามขั้น ATP — ปิด channel ตรง\n• Diazoxide เปิด K-ATP (ใช้ใน insulinoma)\nTrap: ADR = hypoglycemia, weight gain",
  ("pharmacology", "understand", "Sulfonylurea MOA (K-ATP)", ["L11", "L10"]), style="both",
  mech=["SU จับ SUR1", "K-ATP channel ปิด", {"s": "β-cell membrane depolarization", "answer": True}, "Voltage-gated Ca²⁺ channel เปิด → Ca²⁺ ↑", "Insulin exocytosis"],
  search="sulfonylurea SUR1 K-ATP channel depolarization calcium insulin secretion beta cell")
q(57, ["Hypoglycemia", "ถูก — ยับยั้ง mitochondrial complex I/ glycerophosphate DH → lactate ↑", "Edema/HF", "Pancreatitis/ joint pain", "GI"],
  "Metformin → ยับยั้ง hepatic gluconeogenesis (ใช้ lactate) → lactic acidosis (ระวัง eGFR < 30)",
  "• Metformin: AMPK ↑, hepatic gluconeogenesis ↓, ไม่ทำ hypoglycemia\n• Lactic acidosis เสี่ยง: renal failure, hypoxia, sepsis, contrast, alcohol\n• ADR อื่น: GI, B12 deficiency\nTrap: lactic acidosis พบน้อยแต่เป็น 'most associated'",
  ("pharmacology", "recall", "Metformin adverse effects", ["L11"]), search="metformin lactic acidosis renal contraindication AMPK gluconeogenesis")
q(58, ["ไม่เพิ่มการสร้าง", "กลไก metformin/TZD", "กลไก SGLT2i", "ไม่ลดน้ำหนัก (เพิ่ม)", "ถูก — insulin secretagogue"],
  "Glyburide (glibenclamide) = 2nd-gen SU → กระตุ้นการหลั่ง insulin จาก β-cell",
  "• Secretagogue: SU, meglitinide (repaglinide), incretin\n• Sensitizer: metformin, TZD\n• SU ต้องมี β-cell function เหลือ — ใช้ไม่ได้ใน T1DM\nTrap: SU ไม่เพิ่ม insulin synthesis โดยตรง",
  ("pharmacology", "recall", "Sulfonylurea MOA", ["L11"]), search="glyburide glibenclamide sulfonylurea insulin secretagogue")
q(59, ["ตามหลัง plaque rupture", "เป็นจุดเริ่ม atherogenesis (เรื้อรัง) ไม่ใช่ event เฉียบพลัน", "Prinzmetal ไม่ใช่ thrombus จาก plaque", "เป็นผล ไม่ใช่ initial", "ถูก — vulnerable plaque (thin fibrous cap) แตก → thrombus"],
  "Acute MI: plaque rupture → collagen/TF สัมผัสเลือด → platelet → thrombus",
  "• Vulnerable plaque: lipid core ใหญ่, fibrous cap บาง, macrophage มาก (MMP)\n• Rupture → platelet adhesion/aggregation → thrombus → occlusion\n• Endothelial injury = initiating event ของ atherosclerosis (เรื้อรัง)\nTrap: แยกคำถาม 'เริ่มต้น atherosclerosis' (B) vs 'เริ่มต้น MI' (E)",
  ("pathology", "understand", "Plaque rupture in ACS", ["SDL7"]), style="sequence",
  mech=["Vulnerable plaque (thin cap)", {"s": "Plaque rupture", "answer": True}, "Collagen + tissue factor exposed", "Platelet aggregation + coagulation", "Occlusive thrombus → MI"],
  search="atherosclerotic plaque rupture thrombosis vulnerable plaque fibrous cap myocardial infarction")
q(60, ["ถูก — sdLDL เข้า intima ง่าย ถูก oxidize ง่าย → foam cell → fatty streak", "ทิศกลับ — permeability ↑", "ทิศกลับ — ถูก oxidize ง่าย", "สัมพันธ์กับ HDL ต่ำ", "ทิศกลับ"],
  "sdLDL: affinity ต่อ LDLR ต่ำ อยู่นาน เข้า intima ง่าย oxidize ง่าย → foam cell/fatty streak",
  "• sdLDL พบใน TG สูง (metabolic syndrome, T2DM) ร่วมกับ HDL ต่ำ (atherogenic dyslipidemia)\n• Ox-LDL → scavenger receptor (SR-A, CD36) ของ macrophage → foam cell\nTrap: C ทิศกลับ — sdLDL oxidize ง่ายกว่า",
  ("pathology", "understand", "Small dense LDL atherogenicity", ["SDL7", "SDL6"]), search="small dense LDL oxidation foam cell fatty streak atherogenic")
q(61, ["Pituitary เสีย → ACTH ไม่ขึ้น", "Adrenal ฝ่อจาก ACTH ต่ำนาน → ตอบสนองต่ำ", "ถูก — panhypopituitarism → pituitary ไม่ตอบสนองต่อ releasing hormones", "ใช้ใน Cushing", "ใช้ใน Cushing"],
  "Hormone ปลายทางต่ำ + trophic hormone ต่ำ หลายแกน = panhypopituitarism → triple stimulation ไม่ตอบสนอง",
  "• Triple (combined) pituitary stimulation: insulin (GH, ACTH) + TRH (TSH, PRL) + GnRH (LH/FSH)\n• Pituitary failure → ไม่ตอบสนอง; hypothalamic → ตอบสนอง (delayed)\n• Dexamethasone test ใช้กับ hypercortisolism\nTrap: ต้องดูว่า trophic hormone 'inappropriately low' = central",
  ("clinical", "apply", "Pituitary stimulation tests", ["SDL1"]), search="triple stimulation test combined pituitary function insulin TRH GnRH hypopituitarism")
q(62, ["ไม่ทำ fluid retention", "ถูก — TZD → fluid retention → HF แย่ลง", "SGLT2i ลด HF", "SU ไม่ทำ HF", "Amylin analog — ADR = hypoglycemia, nausea"],
  "T2DM + CHF + เริ่มยาใหม่ → บวม หอบ น้ำหนักขึ้น → pioglitazone",
  "• ดูข้อ 5 (ซ้ำแนวเดียวกันในชุดนี้)\n• TZD: PPAR-γ ที่ collecting duct → ENaC ↑ → Na/water retention\nTrap: empagliflozin = ทางเลือกที่ 'ดี' ใน HF",
  ("pharmacology", "apply", "TZD adverse effects (HF)", ["L11"]), search="pioglitazone heart failure edema weight gain contraindication")
q(63, ["ถูก — insulin absolute deficiency → ketogenesis ↑ (ลักษณะเด่นของ T1)", "ทิศกลับ", "จริงเช่นกัน (insulin ↓ → gluconeogenesis ↑) แต่ไม่จำเพาะ T1", "ทิศกลับ — protein catabolism ↑", "ทิศกลับ — lipolysis ↑"],
  "T1DM (insulin ขาดสมบูรณ์) → lipolysis ↑ → ketogenesis ↑",
  "• Insulin ↓: glycogenolysis ↑, gluconeogenesis ↑, lipolysis ↑, ketogenesis ↑, proteolysis ↑\n• Ketogenesis เด่นใน T1 (T2 ยังมี insulin พอกด lipolysis)\nTrap: C ก็เป็นจริง — ข้อนี้กำกวม ตอบ A เพราะจำเพาะต่อ T1",
  ("biochem", "understand", "Metabolic changes in insulin deficiency", ["L10", "SDL4"]), search="type 1 diabetes insulin deficiency ketogenesis gluconeogenesis lipolysis",
  review="C (Increased gluconeogenesis) ก็ถูกใน T1DM — ข้อกำกวม ยืนเฉลย A (จำเพาะต่อ T1)")
q(65, ["ถูก — SU (glibenclamide ออกฤทธิ์นาน + active metabolite) → hypoglycemia บ่อยสุด", "Hypoglycemia เกิดเมื่อใช้ร่วมกับ insulin", "Monotherapy ไม่ทำ hypoglycemia", "Monotherapy ไม่ทำ", "Monotherapy ไม่ทำ"],
  "Monotherapy ที่ทำ hypoglycemia บ่อยสุด = sulfonylurea (glibenclamide)",
  "• Hypoglycemia เสี่ยง: insulin, SU, meglitinide\n• ไม่เสี่ยง (เดี่ยว): metformin, TZD, DPP-4i, SGLT2i, acarbose, GLP-1 RA\n• Glibenclamide เสี่ยงสุดใน SU (ผู้สูงอายุ, CKD) → glipizide/gliclazide ปลอดภัยกว่า\nTrap: hypoglycemia จาก acarbose ต้องแก้ด้วย glucose ไม่ใช่ sucrose",
  ("pharmacology", "recall", "Antidiabetics causing hypoglycemia", ["L11"]), search="hypoglycemia sulfonylurea glibenclamide monotherapy elderly")
q(66, ["CYP3A4 substrate → myopathy ↑ (ห้ามใช้ร่วมกับ amiodarone ขนาดสูง)", "CYP3A4 substrate", "ไม่ใช่ statin", "ถูก — ไม่ผ่าน CYP (sulfation) → interaction น้อย", "PCSK9 mAb ไม่ใช่ statin (ไม่ใช่ initiation)"],
  "ใช้ CYP3A4 inhibitor → เลือก statin ที่ไม่ผ่าน CYP3A4 = pravastatin (หรือ rosuvastatin)",
  "• CYP3A4: simvastatin, lovastatin, atorvastatin\n• CYP2C9: fluvastatin, rosuvastatin (เล็กน้อย)\n• ไม่ผ่าน CYP: pravastatin\n• Inhibitor: amiodarone, macrolide, azole, HIV PI, grapefruit\nTrap: niacin/evolocumab ไม่ใช่ statin",
  ("pharmacology", "apply", "Statin–CYP3A4 interactions", ["L13"]), search="statin CYP3A4 pravastatin simvastatin myopathy interaction amiodarone")
q(67, ["PPAR-α → TG ↓", "ลด VLDL synthesis (ยับยั้ง lipolysis + DGAT2)", "ถูก — ยับยั้ง NPC1L1 → cholesterol ใน chylomicron remnant ↓ → ตับ upregulate LDLR", "Bile acid sequestrant (เพิ่ม LDLR ผ่านการใช้ cholesterol สร้าง bile acid)", "HMG-CoA reductase inhibitor"],
  "Ezetimibe ยับยั้ง NPC1L1 → cholesterol ไปตับทาง chylomicron remnant ↓ → LDLR ↑",
  "• Statin: ↓ synthesis → SREBP → LDLR ↑\n• Ezetimibe: ↓ absorption (NPC1L1) → LDLR ↑\n• Bile acid sequestrant: ↓ bile acid recycling → ใช้ cholesterol → LDLR ↑ (TG อาจ ↑)\n• Fibrate: PPAR-α; Niacin: ↓ VLDL, HDL ↑\nTrap: D ก็เพิ่ม LDLR แต่กลไกคือ bile acid ไม่ใช่ chylomicron remnant",
  ("pharmacology", "understand", "Ezetimibe MOA (NPC1L1)", ["L13"]), style="both",
  mech=["Ezetimibe ยับยั้ง NPC1L1", "Cholesterol absorption ↓", "Chylomicron remnant ส่ง cholesterol ไปตับ ↓", "Hepatic cholesterol ↓ → SREBP-2", {"s": "LDL receptor ↑ → plasma LDL ↓", "answer": True}],
  search="ezetimibe NPC1L1 cholesterol absorption chylomicron remnant LDL receptor")
q(68, ["HMG-CoA reductase inhibitor", "ถูก — PPAR-α agonist → LPL ↑, ApoC-III ↓ → TG ↓", "NPC1L1 inhibitor", "ยับยั้ง lipolysis ใน adipose → VLDL ↓", "HMG-CoA reductase inhibitor"],
  "Fibrate (fenofibrate, gemfibrozil) = PPAR-α agonist → ลด TG",
  "• PPAR-α: ↑ LPL, ↓ ApoC-III, ↑ fatty acid oxidation → TG ↓ 30–50%, HDL ↑\n• ADR: myopathy (gemfibrozil + statin เสี่ยงสุด), gallstone\n• PPAR-γ = TZD (pioglitazone)\nTrap: α = lipid (fibrate), γ = glucose (glitazone)",
  ("pharmacology", "recall", "Fibrates (PPAR-α)", ["L13"]), search="fenofibrate fibrate PPAR alpha triglyceride lipoprotein lipase")
q(69, ["ทิศกลับ — Na เข้าเซลล์ลดลง", "ถูก — NCC ถูกยับยั้ง แต่ Na⁺/K⁺-ATPase ยังสูบ Na ออก → Na ใน cell ↓", "ไม่ใช่ผลหลัก", "Cl⁻ เข้าเซลล์ลดลง (NCC พา Cl เข้า)", "ไม่ใช่ผล 'ทันที' ที่ถาม — Ca²⁺ ถูก NCX สูบออกด้าน basolateral มากขึ้น (ผลตามมา)"],
  "Thiazide ปิด NCC → Na ใน DCT cell ↓ → NCX (basolateral) ทำงานมากขึ้น → Ca reabsorption ↑ (hypercalcemia)",
  "• Thiazide: ยับยั้ง Na⁺-Cl⁻ cotransporter (apical DCT)\n• Na ใน cell ↓ → gradient ของ Na⁺/Ca²⁺ exchanger ↑ → Ca ออกสู่เลือด ↑ → TRPV5 นำ Ca เข้า apical มากขึ้น\n• ผล: hypercalciuria ↓ (ใช้ป้องกัน Ca stone), serum Ca ↑\nTrap: loop diuretic ตรงข้าม → Ca excretion ↑",
  ("physiology", "understand", "Thiazide and renal Ca reabsorption", ["L14"]), style="sequence",
  mech=["Thiazide ยับยั้ง NCC (apical DCT)", {"s": "Na⁺ เข้าเซลล์ ↓ → intracellular Na⁺ ↓", "answer": True}, "Basolateral Na⁺/Ca²⁺ exchanger ทำงาน ↑", "Ca²⁺ reabsorption ↑ → urinary Ca ↓"],
  search="thiazide distal convoluted tubule calcium reabsorption sodium chloride cotransporter Na Ca exchanger",
  review="ผู้จำเติมตัวเลือกเอง — ตัวเลือก E กำกวม (Ca ใน cell อาจ ↓ จาก NCX ↑) แต่ B ชัดที่สุด")
q(70, ["ขนส่ง TG จากตับ (endogenous)", "ขนส่ง cholesterol ไปเนื้อเยื่อ", "Remnant ของ VLDL", "Reverse cholesterol transport", "ถูก — ขนส่ง dietary TG จากลำไส้ไป adipose (LPL) เพื่อเก็บ"],
  "หลังมื้ออาหาร dietary fat → chylomicron (ApoB-48) → LPL ปล่อย FFA ให้ adipose เก็บ",
  "• Exogenous: chylomicron (B-48, C-II, E) → remnant → ตับ (ApoE)\n• Endogenous: VLDL (B-100) → IDL → LDL\n• Reverse: HDL (A-I)\nTrap: VLDL ก็ขน TG แต่เป็น TG ที่ตับสร้าง ไม่ใช่จากอาหาร",
  ("biochem", "recall", "Lipoprotein pathways (exogenous)", ["L12"]), search="chylomicron dietary triglyceride exogenous pathway lipoprotein lipase apoB-48")
q(71, ["VLDL remnant สะสมได้ แต่ตัวที่ขึ้นเด่นคือ IDL", "LDL clearance ใช้ ApoB-100 เป็นหลัก", "ถูก — ApoE ผิดปกติ (E2/E2) → IDL + chylomicron remnant ไม่ถูกจับที่ตับ", "HDL ไม่ขึ้นกับ ApoE ในการ clearance", "Chylomicron remnant ↑ ด้วย แต่ chylomicron เดิมถูก LPL ย่อยได้ปกติ"],
  "ApoE ผิดปกติ → remnant (IDL, chylomicron remnant) สะสม = dysbetalipoproteinemia (type III)",
  "• ApoE = ligand ให้ remnant จับ LDLR/LRP ที่ตับ\n• E2/E2 → type III: cholesterol + TG ↑ ใกล้กัน, palmar xanthoma, tuberoeruptive xanthoma\n• ApoC-II ขาด → chylomicron ↑ (type I)\nTrap: แยก 'chylomicron' กับ 'chylomicron remnant'",
  ("biochem", "understand", "ApoE and remnant clearance (type III)", ["L12", "SDL6"]), search="apoE dysbetalipoproteinemia type III IDL remnant clearance E2")
q(72, ["TG 500 เสี่ยงต่ำกว่า", "ถูก — TG > 1,000 mg/dL เสี่ยง acute pancreatitis", "LDL สูงสัมพันธ์ ASCVD ไม่ใช่ pancreatitis", "Cholesterol ไม่ทำ pancreatitis", "Cholesterol ไม่ทำ pancreatitis"],
  "Hypertriglyceridemia > 1,000 mg/dL (chylomicronemia) → acute pancreatitis",
  "• TG ≥ 500: เริ่มเสี่ยง → รักษาเพื่อลด TG ก่อน (fibrate)\n• TG > 1,000: chylomicron → lipase ใน pancreas ย่อยเป็น FFA → injury\n• ระวัง lipemic sample → amylase ต่ำผิด\nTrap: cholesterol สูงไม่ทำ pancreatitis",
  ("clinical", "recall", "Hypertriglyceridemia and pancreatitis", ["SDL8", "SDL6"]), search="hypertriglyceridemia pancreatitis triglyceride 1000 chylomicronemia")
q(73, ["Calcitonin ↓ ทำ Ca 'สูง' (ไม่ใช่ปัญหาหลัก)", "จริงเช่นกัน — PTH ↓ → bone resorption ↓", "FGF-23 ↑ ไม่ใช่ผลของ PTH ↓", "ทิศกลับ — 1α-hydroxylase ต้องการ PTH", "ถูก (ตามเฉลย) — PTH ↓ → 1,25(OH)2D ↓ → Ca absorption ↓"],
  "Hypoparathyroidism หลังผ่าตัด → PTH ↓ → 1,25(OH)2D ↓ → intestinal Ca absorption ↓ → hypocalcemia (tetany, arrhythmia)",
  "• PTH ↓ → bone resorption ↓, renal Ca reabsorption ↓, renal 1α-hydroxylase ↓\n• 1,25(OH)2D ↓ → intestinal Ca + PO4 absorption ↓\n• ผล: Ca ↓, PO4 ↑\nTrap: B ก็เป็นกลไกจริง — ข้อนี้กำกวม; เฉลยเลือกทางวิตามิน D",
  ("physiology", "understand", "Hypoparathyroidism: Ca homeostasis", ["L14"]), style="sequence",
  mech=["Parathyroid ถูกทำลาย → PTH ↓", "Renal 1α-hydroxylase ↓", "1,25(OH)2D ↓", {"s": "Intestinal Ca absorption ↓", "answer": True}, "(+ bone resorption ↓, renal Ca reabsorption ↓)", "Hypocalcemia → tetany, QT ยาว"],
  search="hypoparathyroidism PTH 1 alpha hydroxylase calcitriol intestinal calcium absorption hypocalcemia",
  review="B (Decreased bone resorption) ก็เป็นผลจริงของ PTH ↓ — กำกวม 2 คำตอบ; ยืนเฉลย E")
q(75, ["Glucocorticoid ทำ OPG ↓", "Glucocorticoid ทำ RANK/RANKL signaling ↑", "Glucocorticoid ทำ RANKL ↑", "ถูก — GC ยับยั้ง Runx2 → osteoblast differentiation ↓ (กลไกหลักของ GIOP)", "NFATc1 ↓ จะลด osteoclast — ทิศกลับ"],
  "Glucocorticoid-induced osteoporosis: ↓ osteoblast (Runx2 ↓, apoptosis ↑) + RANKL ↑/OPG ↓",
  "• GIOP กลไกหลัก = bone formation ↓: Runx2 ↓, Wnt ↓ (DKK1, sclerostin ↑), osteoblast/osteocyte apoptosis\n• Bone resorption ↑ ระยะแรก: RANKL ↑, OPG ↓\n• ลด Ca absorption ที่ลำไส้, Ca excretion ↑\nTrap: A, C ทิศกลับ — steroid ทำ OPG ↓ และ RANKL ↑",
  ("pathology", "understand", "Glucocorticoid-induced osteoporosis", ["SDL9", "CC5"]), search="glucocorticoid induced osteoporosis Runx2 osteoblast RANKL osteoprotegerin")
q(76, ["Transcription factor ของ osteoblast", "กระตุ้น osteoclast", "ถูก — decoy receptor จับ RANKL ไม่ให้จับ RANK", "กระตุ้น osteoblast", "Marker ของ osteoblast"],
  "OPG = decoy receptor ของ RANKL → ยับยั้ง osteoclast differentiation/activation/survival",
  "• Osteoblast/stromal cell สร้าง RANKL + M-CSF → osteoclastogenesis\n• OPG จับ RANKL → บล็อก RANK\n• Denosumab = mAb ต่อ RANKL (ทำงานเหมือน OPG)\n• Estrogen ↑ OPG; glucocorticoid ↓ OPG\nTrap: RUNX2/BMP-2/ALP เป็นฝั่ง osteoblast",
  ("physiology", "recall", "RANKL/RANK/OPG", ["SDL9"]), search="osteoprotegerin RANKL RANK osteoclast differentiation decoy receptor")
q(77, ["Bisphosphonate", "PTH analog (anabolic)", "ถูก — SERM: agonist ที่กระดูก, antagonist ที่เต้านม/มดลูก", "ยับยั้ง osteoclast (weak)", "Anti-RANKL mAb"],
  "Raloxifene = SERM รักษา postmenopausal osteoporosis (+ ลด breast cancer)",
  "• Antiresorptive: bisphosphonate, denosumab, SERM, calcitonin, estrogen\n• Anabolic: teriparatide/abaloparatide (PTH), romosozumab (anti-sclerostin)\n• Raloxifene ADR: VTE, hot flush; ไม่ลด hip fracture\nTrap: tamoxifen ก็ SERM แต่ใช้ breast cancer และเป็น agonist ที่ endometrium",
  ("pharmacology", "recall", "Osteoporosis drugs: SERM", ["CC5"]), search="raloxifene selective estrogen receptor modulator osteoporosis postmenopausal")
q(78, ["Mg-containing มากกว่า", "ถูก — Ca carbonate → constipation, bloating", "ไม่ใช่", "ไม่ใช่", "ไม่ใช่"],
  "ADR ที่พบบ่อยสุดของ calcium supplement = constipation (GI)",
  "• Ca carbonate: ต้องการกรดในการดูดซึม (กินพร้อมอาหาร), constipation, gas\n• Ca citrate: ดูดซึมดีกว่าเมื่อใช้ PPI\n• ADR อื่น: kidney stone, hypercalcemia\nTrap: Mg ทำ diarrhea; Ca ทำ constipation",
  ("pharmacology", "recall", "Calcium supplement adverse effects", ["CC5"]), search="calcium supplement constipation calcium carbonate citrate adverse")
q(79, ["อาจป้องกันกระดูก (เป็นกลาง)", "ไม่มีผลชัด", "ถูก — PPAR-γ ดึง mesenchymal stem cell ไปเป็น adipocyte แทน osteoblast", "เป็นกลาง", "Canagliflozin เสี่ยง fracture บ้าง แต่ไม่ใช่กลไกนี้"],
  "TZD (PPAR-γ) → MSC → adipocyte แทน osteoblast → bone formation ↓ → fracture",
  "• PPAR-γ กระตุ้น adipogenesis และยับยั้ง Runx2\n• Fracture เสี่ยงในหญิงวัยหมดประจำเดือน (distal limb)\n• ยาอื่นที่ทำ bone loss: glucocorticoid, PPI, heparin, anticonvulsant\nTrap: ซ้ำ TZD ในชุดนี้ 3 ข้อ (5, 62, 79) — HF + fracture + weight gain",
  ("pharmacology", "understand", "TZD and bone", ["L11", "CC5"]), search="pioglitazone thiazolidinedione fracture osteoblast adipocyte PPAR gamma bone marrow")
q(80, ["T-score ≤ −2.5 เข้าได้ แต่ต้องหาสาเหตุ secondary — Ca สูง PTH ไม่ถูกกด", "T-score −1 ถึง −2.5", "ถูก — Ca ↑ + PO4 ↓ + PTH ปกติสูง (ควรถูกกด) = PTH autonomous", "Ca ต่ำ/ปกติ + PTH สูง (CKD, vit D ขาด)", "Ca/PO4 ต่ำ, ALP ↑"],
  "Ca ↑ + PO4 ↓ + PTH 'inappropriately normal' → primary hyperparathyroidism (สาเหตุ secondary osteoporosis)",
  "• Ca ↑ ควรกด PTH — PTH ปกติ/สูงเมื่อ Ca สูง = primary HPT\n• PTH → renal PO4 excretion ↑ → PO4 ↓\n• Primary HPT ทำ BMD ลดที่ cortical bone (distal radius) มากกว่า\nTrap: T-score −2.6 ล่อให้ตอบ osteoporosis — โจทย์ถามสาเหตุจาก lab",
  ("clinical", "analyze", "Primary hyperparathyroidism (secondary osteoporosis)", ["CC5", "L14", "L04"]), search="primary hyperparathyroidism hypercalcemia hypophosphatemia PTH secondary osteoporosis T-score")
q(81, ["ไม่ใช่การประเมิน bone status", "BMD test ก็คือ DEXA (กำกวมกับ E)", "Bone turnover marker ไม่ใช้วินิจฉัย", "Screen secondary cause แต่ไม่ประเมิน bone density", "ถูก (ตามเฉลย) — DEXA = gold standard ของ BMD"],
  "ประเมินกระดูกหลัง hip fracture → BMD ด้วย DEXA (central: hip + lumbar spine)",
  "• WHO: T-score ≤ −2.5 = osteoporosis; −1 ถึง −2.5 = osteopenia\n• Fragility hip/vertebral fracture = วินิจฉัย osteoporosis ทางคลินิกได้เลย\n• DEXA ใช้เป็น baseline เพื่อติดตามการรักษา\nTrap: B กับ E คือ test เดียวกัน — ข้อนี้กำกวม",
  ("clinical", "recall", "DEXA / BMD", ["CC5"]), search="DEXA bone mineral density T-score hip fracture diagnosis osteoporosis WHO",
  review="B (BMD test) กับ E (DEXA) เป็น test เดียวกัน — กำกวม ยืนเฉลย E")

out = os.path.join(os.path.dirname(__file__), "52_MCQ_a.json")
json.dump(Q, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
meta = {"recall_topics": [
    {"n": 7, "topic": "Hypophyseal portal vein อุดตัน → ACTH (ตามโน้ตเฉลย)", "lecture_guess": ["L02", "L03"]},
    {"n": 19, "topic": "21-hydroxylase deficiency: cortisol/aldosterone ↓ ACTH ↑ androgen ↑", "lecture_guess": ["CC2"]},
    {"n": 43, "topic": "Insulin → PFK-2 dephosphorylation, F2,6BP ↑, GLUT4 (คล้ายข้อ 42)", "lecture_guess": ["L10"]},
    {"n": 64, "topic": "Type 1 DM", "lecture_guess": ["SDL4"]}],
    "recall_note": "ชุดจำมา 81 ข้อ: ใช้ได้ 67 ข้อ; ข้อ 3, 9, 16, 22, 24, 26, 31, 36, 39, 74 ว่าง; ข้อ 7, 19, 43, 64 มีเพียงโน้ต (เก็บเป็นหัวข้อ)"}
json.dump(meta, open(os.path.join(os.path.dirname(__file__), "52_MCQ.meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(Q), "questions")
