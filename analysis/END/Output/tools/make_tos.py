"""Write data/tos.json from the ToS 2569 table (lectures/ตาราง Table of Specification.pdf)."""
import json
ROWS = [  # lecture_id, topic, MCQ, KF, OSPE
    ("L01", "Mediastinum & gross anatomy of heart", 5, 0, 4),
    ("L02", "Electrical activity of the heart", 6, 0, 0),
    ("L03", "Electrocardiography", 6, 0, 4),
    ("L04", "Cardiac cycle & cardiac output", 6, 0, 0),
    ("L05", "Development of CVS", 4, 0, 0),
    ("L06", "Histology of heart & vessels", 4, 0, 4),
    ("L07", "Hemodynamics", 6, 0, 0),
    ("L08", "Antianginal drugs", 4, 0, 0),
    ("L09", "Antiarrhythmic drugs", 4, 0, 0),
    ("L10", "Regulation of circulatory system", 6, 1, 0),
    ("L11", "Common congenital heart disease", 6, 1, 0),
    ("L12", "Roentgenological anatomy (CXR)", 5, 0, 2),
    ("L13", "Antihypertensive agents", 4, 1, 0),
    ("L14", "Hemodynamic disorder & CV pathology", 6, 1, 4),
    ("L15", "Circulation in specific vascular beds", 4, 0, 0),
    ("L16", "Laboratory investigation in CVS", 3, 0.5, 0),
    ("L17", "Exercise physiology", 6, 1, 0),
    ("CC1", "Clinical correlation I: Shock", 4, 1, 0),
    ("CC2", "Clinical correlation II: ECG", 3, 0, 0),
    ("CC3", "Clinical correlation III: CAD", 2, 0.5, 0),
    ("CC4", "Clinical correlation IV: Heart failure", 3, 0.5, 0),
    ("CC5", "Clinical correlation V: Vascular disorders", 3, 0, 0),
]
bp = []
for lid, topic, *n in ROWS:
    for typ, k in zip(("MCQ", "KF", "OSPE"), n):
        if k:
            bp.append({"lecture_id": lid, "topic": topic, "type": typ, "items_planned": k})
tot = {t: sum(r["items_planned"] for r in bp if r["type"] == t) for t in ("MCQ", "KF", "OSPE")}
for r in bp:
    r["weight"] = round(r["items_planned"] / tot[r["type"]], 3)
json.dump({"source_file": "lectures/ตาราง Table of Specification.pdf", "year": 2569,
           "totals": tot, "blueprint": bp}, open("data/tos.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(tot)
