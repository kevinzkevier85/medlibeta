"""Register a block's lectures and the lecture pages each MCQ uses.

  python auditor/tools/import_lecture_map.py --map <mcq_lecture_map.json> --block GI [--drive-ids <json>] [--offsets <json>]

Reads the lecture map made in analysis/ (GI: analysis/GI/lecture/_build_mcq_map.py):
  questions[<question id>] = {refs: [{lecture, pages}], weak}, pages[<lecture>] = page count.
Writes
  data/blocks/<B>/topics.json › lectures[<question id>] = [{lecture, pages}]   (topics/questions kept)
  data/blocks/<B>/block.json  › lectures = [{id, title, pages, drive_file_id?, spec}]
then run  node tools/apply_topics.cjs <B>  to put the refs into the exam files (lecture_pages_from_map: refs
  the map no longer gives are removed).
Questions not on the site are skipped with a warning; questions with no refs are skipped.
--drive-ids: {"<lecture id>": "<drive file id>"}; ids already in block.json are kept.
--offsets: {"<file name in map.files>": n} (analysis/GI/lecture-toc/_offsets.json): only when the PDFs on Drive have n
  contents pages in front, so page counts and lecture pages are shifted by n (map pages stay original).
"""
import argparse, json, os, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

# GI table of spec 2569 (number of items, not %). L4 = one file for L4, 5, 7, 10.
LECTURES = {
    "GI": [
        ("L1A", "Overview + anterior abdominal wall", {"mcq": 6, "kf": 0, "low": 0}),
        ("L1B", "Abdominal viscera + posterior abdominal wall", {"mcq": 6, "kf": 0, "low": 0}),
        ("L2", "Histology of GI", {"mcq": 0, "kf": 0, "low": 6}, 51),
        ("L3", "Development of GI", {"mcq": 2, "kf": 0, "low": 2}),
        ("L4", "GI physiology: L4, 5, 7, 10 (function, hepatobiliary, intestine, digestion)", {"mcq": 18, "kf": 27, "low": 6}),
        ("L6", "Pathology of foregut", {"mcq": 6, "kf": 9, "low": 0}),
        ("L8A", "Pathology of hepatobiliary", {"mcq": 2, "kf": 5, "low": 1}),
        ("L8B", "Pancreas pathology", {"mcq": 0, "kf": 0, "low": 0}),
        ("L9", "Liver function tests", {"mcq": 3, "kf": 5, "low": 0}),
        ("L11", "Pathology of midgut and hindgut", {"mcq": 4, "kf": 9, "low": 2}),
        ("L12", "Ascitic fluid analysis", {"mcq": 4, "kf": 0, "low": 0}),
        ("L13", "Antiemetics and prokinetics", {"mcq": 2, "kf": 6, "low": 2}),
        ("L14", "Food toxicology", {"mcq": 2, "kf": 0, "low": 2}),
        ("L15R", "Viral infection", {"mcq": 4, "kf": 6, "low": 0}),
        ("L16", "Bacterial infection", {"mcq": 6, "kf": 0, "low": 0}),
        ("L17", "Parasite I", {"mcq": 6, "kf": 0, "low": 0}),
        ("L18A", "Parasite II", {"mcq": 2, "kf": 0, "low": 2}),
        ("L18B", "Parasite III: intestinal protozoa", {"mcq": 2, "kf": 0, "low": 2}),
        ("L19", "GI imaging", {"mcq": 4, "kf": 0, "low": 0}),
        ("L20", "Anthelmintics and antiamebics", {"mcq": 4, "kf": 6, "low": 0}),
        ("L21", "Vitamins and minerals", {"mcq": 2, "kf": 6, "low": 2}),
        ("L22", "Basic clinical nutrition", {"mcq": 6, "kf": 9, "low": 0}),
        ("L23", "Antidiarrheal, antispasmodic and other GI drugs", {"mcq": 4, "kf": 9, "low": 2}),
        ("L24A", "Stool examination", {"mcq": 3, "kf": 5, "low": 0}),
        ("L24B", "Stool culture", {"mcq": 2, "kf": 4, "low": 1}),
    ],
}
SPEC_TOTAL = {"GI": {"mcq": 100, "kf": 106, "low": 30}}


def load(f):
    with open(f, encoding="utf-8") as h: return json.load(h)


def write_like(f, data):
    """Keep the file's indent and final newline (same as tools/apply_topics.cjs)."""
    raw = open(f, encoding="utf-8").read() if os.path.exists(f) else "{\n  \n}\n"
    ind = len(raw.split("\n")[1]) - len(raw.split("\n")[1].lstrip(" ")) if raw.startswith("{\n") else 2
    out = json.dumps(data, ensure_ascii=False, indent=ind or 2) + ("\n" if raw.endswith("\n") else "")
    if out != raw:
        with open(f, "w", encoding="utf-8", newline="\n") as h: h.write(out)


def build(block, m, block_json, site_ids, drive_ids, offsets=None):
    """Return (lectures list, topics lectures dict, warnings). Raises ValueError on bad input.
    offsets: {lecture id: contents pages in front of the Drive file}; page ranges are checked on the original."""
    offsets = offsets or {}
    rows = LECTURES[block]
    total = {k: sum(r[2][k] for r in rows) for k in ("mcq", "kf", "low")}
    if total != SPEC_TOTAL[block]: raise ValueError(f"spec รวมไม่ตรง: {total} ≠ {SPEC_TOTAL[block]}")
    old = {l["id"]: l for l in block_json.get("lectures", [])}
    lectures = []
    for r in rows:
        lid, title, spec = r[0], r[1], r[2]
        pages = r[3] if len(r) > 3 else m["pages"].get(lid)
        if not pages: raise ValueError(f"{lid}: ไม่รู้จำนวนหน้า")
        l = {**old.get(lid, {}), "id": lid, "title": title, "pages": pages + offsets.get(lid, 0)}
        did = drive_ids.get(lid) or l.get("drive_file_id")
        if did: l["drive_file_id"] = did
        l["spec"] = spec
        lectures.append(l)
    known = {l["id"]: l["pages"] - offsets.get(l["id"], 0) for l in lectures}
    out, warn = {}, []
    for qid, v in sorted(m["questions"].items()):
        refs = [x for x in v.get("refs") or []]
        if not refs: continue
        if qid not in site_ids: warn.append(f"{qid}: ไม่อยู่บนเว็บ ข้าม"); continue
        for x in refs:
            if x["lecture"] not in known: raise ValueError(f"{qid}: ไม่มี lecture {x['lecture']}")
            bad = [p for p in x["pages"] if not 1 <= p <= known[x["lecture"]]]
            if bad: raise ValueError(f"{qid}: {x['lecture']} เลขหน้า {bad} เกิน {known[x['lecture']]} หน้า")
        out[qid] = [{"lecture": x["lecture"], "pages": sorted({p + offsets.get(x["lecture"], 0) for p in x["pages"]})}
                    for x in refs]
    return lectures, out, warn


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")  # Windows Thai console (cp874)
    ap = argparse.ArgumentParser()
    ap.add_argument("--map", required=True); ap.add_argument("--block", required=True); ap.add_argument("--drive-ids")
    ap.add_argument("--offsets")
    a = ap.parse_args(argv)
    m = load(a.map)
    offsets = {}
    if a.offsets:
        by_file = load(a.offsets)
        missing = [lid for lid, f in m["files"].items() if f not in by_file]
        if missing: raise SystemExit(f"--offsets ไม่มีไฟล์ของ {missing}")
        offsets = {lid: by_file[f] for lid, f in m["files"].items()}
        for r in LECTURES[a.block]:  # lectures with no questions (GI L2) are not in map.files: match "<id>_"
            hit = [f for f in by_file if f.startswith(r[0] + "_")]
            if r[0] not in offsets and len(hit) == 1: offsets[r[0]] = by_file[hit[0]]
    bdir = os.path.join(ROOT, "data", "blocks", a.block)
    bfile, tfile = os.path.join(bdir, "block.json"), os.path.join(bdir, "topics.json")
    bj = load(bfile)
    site = {q["id"] for s in bj.get("exam_sets", []) if os.path.exists(os.path.join(bdir, "exams", f"{s}.json"))
            for q in load(os.path.join(bdir, "exams", f"{s}.json"))["questions"]}
    lectures, lec_map, warn = build(a.block, m, bj, site, load(a.drive_ids) if a.drive_ids else {}, offsets)
    nb = {}
    for k, v in bj.items():
        nb[k] = lectures if k == "lectures" else v
    write_like(bfile, nb)
    tj = load(tfile) if os.path.exists(tfile) else {"topics": [], "questions": {}}
    # OSPE refs come from ospe_lecture_map.py, not from this MCQ map: keep them
    tj["lectures"] = lec_map | {k: v for k, v in tj.get("lectures", {}).items() if "-OSPE-" in k}
    tj["lecture_pages_from_map"] = True  # every lecture page of this block comes from the map: a ref dropped here leaves the exams too
    write_like(tfile, tj)
    for w in warn: print("⚠", w)
    n_drive = sum(1 for l in lectures if l.get("drive_file_id"))
    print(f"{a.block}: lecture {len(lectures)} ไฟล์ (มี drive id {n_drive}) · ข้อที่มีเลขหน้า {len(lec_map)} ข้อ · ข้าม {len(warn)} ข้อ")
    print(f"ต่อไป: node tools/apply_topics.cjs {a.block} && node tools/validate.cjs")


if __name__ == "__main__":
    sys.exit(main())
