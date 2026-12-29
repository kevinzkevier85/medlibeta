"""Merge parsed source MCQs + Claude-written explanations + cropped images into data/exam_<set_id>.json.

  python Output/tools/make_exam.py --set 52_MCQ --year 52 --parsed MCQ_52_A --images MCQ_52_Q \
      --source "Exam_CVS/MCQ/MCQ_CVS [Med PSU 52].pdf" --time 150

Explanation files: Output/data/work/<set_id>_*.json — a list of objects:
  {"n":1, "why":{"A":"..",..}, "style":"sequence|principle|both", "mechanism":[..], "key_concept":"..",
   "explanation":"..", "status":"source_agree|source_disagree|drafted", "proposed":"B"|null,
   "audit_note":"..", "review":"..(goes to REVIEW.md)", "stem":"..(override)", "options":{"A":"..(override)"},
   "image_caption":"..", "tags":{"discipline":"..","bloom":"..","topic":"..","lecture_guess":["L01"]}}
Questions present in the source but absent from the explanation files are reported as missing.
"""
import argparse, base64, glob, json, os, re, sys

sys.stdout.reconfigure(encoding="utf-8")
PUA = re.compile(r"[-]")


def clean(s):
    s = PUA.sub("", s or "")
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"\s*[>→\-]+\s*$", "", s) if s.endswith(("- >", "->", " >")) else s


def load_refs(set_id):
    """Phase 3 refs kept apart from explanations: data/work/<set>.refs.json = {"<n>": [ref, ...]}."""
    p = f"Output/data/work/{set_id}.refs.json"
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def stacked_image(paths):
    """One data URI for a question: several crops are stacked vertically (template shows one image per question)."""
    from io import BytesIO
    from PIL import Image
    ims = [Image.open(p).convert("RGB") for p in paths]
    if len(ims) > 1:  # side by side when they fit at a common height (saves vertical space for portrait crops)
        H = min(700, min(i.height for i in ims))
        row = [i.resize((int(i.width * H / i.height), H)) for i in ims]
        if sum(i.width for i in row) + 12 * (len(row) - 1) <= 1800:
            sheet = Image.new("RGB", (sum(i.width for i in row) + 12 * (len(row) - 1), H), "white")
            x = 0
            for i in row:
                sheet.paste(i, (x, 0)); x += i.width + 12
            buf = BytesIO(); sheet.save(buf, "JPEG", quality=80)
            return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    W = min(1200, max(i.width for i in ims))
    ims = [i.resize((W, int(i.height * W / i.width))) if i.width != W else i for i in ims]
    sheet = Image.new("RGB", (W, sum(i.height for i in ims) + 12 * (len(ims) - 1)), "white")
    y = 0
    for i in ims:
        sheet.paste(i, (0, y)); y += i.height + 12
    buf = BytesIO(); sheet.save(buf, "JPEG", quality=80)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def img_paths(img_dir, n, only=None):
    if only is not None:  # explicit file list (any question's crop), in the given order, e.g. ["img_q8_1.jpg"]
        # "img_q5.jpg" = from --images folder; "KF_51_A/img_q5.jpg" = from another raw exam folder
        ps = [os.path.join("Output/raw/exams", f) if "/" in f else os.path.join(img_dir, f) for f in only]
        return [p for p in ps if os.path.exists(p)]
    return sorted(glob.glob(os.path.join(img_dir, f"img_q{n}.jpg")) + glob.glob(os.path.join(img_dir, f"img_q{n}_*.jpg")))


def main_case(a, typ):
    """KF / OSPE: case text and items come entirely from the explanation files (free-text answers need hand authoring)."""
    expl = {}
    for f in sorted(glob.glob(f"Output/data/work/{a.set}_*.json")):
        for e in json.load(open(f, encoding="utf-8")):
            expl[e["n"]] = e
    img_dir = f"Output/raw/exams/{a.images}" if a.images else None
    qs, review = [], []
    for n in sorted(expl):
        e = expl[n]
        status = e.get("status", "source_agree")
        q = {"id": f"{a.year}-{typ}-{n:02}", "n": n, "type": typ}
        if typ == "OSPE":
            q["station"] = e.get("station", n); q["stem"] = e.get("stem", "")
        else:
            q["case"] = e.get("case", "")
        q["items"] = []
        for it in e["items"]:  # item-level pictures: image_src (shown with the prompt) / key_image_src (shown with the key)
            it = dict(it)
            for src, dst in (("image_src", "image"), ("key_image_src", "key_image")):
                if it.get(src):
                    ps = img_paths(img_dir or "Output/raw/exams", None, it.pop(src))
                    if ps:
                        it[dst] = stacked_image(ps)
            q["items"].append(it)
        q.update({"answer_verified": status in ("source_agree", "corrected"), "answer_status": status,
                  "explanation_style": e.get("style", "principle")})
        for k in ("audit_note", "mechanism", "key_concept", "image_caption", "source_answer", "source_answer_note"):
            if e.get(k):
                q[k] = e[k]
        q["explanation"] = e.get("explanation", "")
        q["refs"] = e.get("refs") or load_refs(a.set).get(str(n), []); q["tags"] = e.get("tags", {})
        if img_dir:
            ps = img_paths(img_dir, n, e.get("images"))
            if ps:
                q["image"] = stacked_image(ps)
        qs.append(q)
        for it in e["items"]:
            if it.get("status") in ("source_disagree", "drafted") or it.get("review"):
                review.append({"id": f"{q['id']}.{it['id']}", "status": it.get("status", status), "source": it.get("source_answer"),
                               "proposed": it.get("proposed"), "note": it.get("review") or it.get("audit_note", "")})
        if status in ("source_disagree", "drafted", "source_unverified") or e.get("review"):
            review.append({"id": q["id"], "status": status, "source": None, "proposed": None, "note": e.get("review") or e.get("audit_note", "")})
    bad = [f"{q['n']}{it['id']}" for q in qs for it in q["items"]
           if not (it.get("accepted") or it.get("answer")) or not it.get("explanation")]
    meta = {"set_id": a.set, "year": a.year, "type": typ, "title": f"Endocrine {typ} Med PSU {a.year}",
            "source_file": a.source, "time_limit_min": a.time}
    mp = f"Output/data/work/{a.set}.meta.json"
    if os.path.exists(mp):
        meta.update(json.load(open(mp, encoding="utf-8")))
    out = f"Output/data/exam_{a.set}.json"
    json.dump({"meta": meta, "questions": qs}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(review, open(f"Output/data/work/{a.set}.review.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    cnt = {s: sum(1 for q in qs if q["answer_status"] == s) for s in ("source_agree", "source_disagree", "corrected", "drafted")}
    print(f"{out}: {len(qs)} cases, {sum(len(q['items']) for q in qs)} items {cnt} | review {len(review)} | items missing answer/explanation {bad}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", required=True)
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--parsed", default=None, help="MCQ only")
    ap.add_argument("--images", default=None)
    ap.add_argument("--source", default="")
    ap.add_argument("--time", type=int, default=None)
    ap.add_argument("--skipped", default="", help="comma list of source numbers that are blank recalls")
    a = ap.parse_args()
    if a.set.split("_")[-1] in ("KF", "OSPE"):
        return main_case(a, a.set.split("_")[-1])

    raw = {q["n"]: q for q in json.load(open(f"Output/raw/exams/{a.parsed}/_parsed.json", encoding="utf-8"))}
    expl = {}
    for f in sorted(glob.glob(f"Output/data/work/{a.set}_*.json")):
        for e in json.load(open(f, encoding="utf-8")):
            expl[e["n"]] = e
    img_dir = f"Output/raw/exams/{a.images}" if a.images else None
    typ = a.set.split("_")[-1]
    qs, review = [], []
    for n in sorted(expl):
        e, r = expl[n], raw.get(n, {"stem": "", "options": [], "ans": [], "notes": []})
        opts_over = e.get("options", {})
        opts = []
        for o in r["options"]:
            if o["key"] in [x["key"] for x in opts]:  # parser can pick up a stray option from the previous question
                continue
            if o["key"] not in opts_over and o["text"].strip() in ("–", "-", ""):  # recall placeholder: option not remembered
                continue
            opts.append({"key": o["key"], "text": clean(opts_over.get(o["key"], o["text"])), "why": e["why"].get(o["key"], "")})
        for k, t in opts_over.items():  # options that only exist in the override
            if k not in [o["key"] for o in opts]:
                opts.append({"key": k, "text": t, "why": e["why"].get(k, "")})
        opts.sort(key=lambda o: o["key"])
        # source key: auto-read green highlight, or typed by hand from a handwritten key ("source")
        src_ans = e.get("source") or (r["ans"][0] if len(r["ans"]) == 1 else None)
        status = e.get("status", "source_agree" if src_ans else "drafted")
        # corrected = user accepted the proposed answer over the source key (old key kept as source_answer)
        answer = src_ans if status not in ("drafted", "corrected") else (e.get("proposed") or src_ans)
        q = {"id": f"{a.year}-{typ}-{n:03}", "n": n, "type": typ, "stem": clean(e.get("stem") or r["stem"]),
             "options": opts, "answer": answer, "answer_verified": status in ("source_agree", "corrected"),
             "answer_status": status, "explanation_style": e.get("style", "principle")}
        if e.get("proposed") and status == "source_disagree":
            q["proposed_answer"] = e["proposed"]
        if status == "corrected":
            q["source_answer"] = src_ans
            q["source_answer_note"] = e.get("source_answer_note", "")
        for k in ("audit_note", "mechanism", "key_concept", "image_caption"):
            if e.get(k):
                q[k] = e[k]
        q["explanation"] = e.get("explanation", "")
        if r.get("notes"):
            q["source_note"] = clean(" ".join(r["notes"]))
        q["refs"] = e.get("refs") or load_refs(a.set).get(str(n), [])
        q["tags"] = e.get("tags", {})
        if img_dir:
            for p in sorted(glob.glob(os.path.join(img_dir, f"img_q{n}.jpg")) + glob.glob(os.path.join(img_dir, f"img_q{n}_*.jpg"))):
                q.setdefault("image", "data:image/jpeg;base64," + base64.b64encode(open(p, "rb").read()).decode())
        qs.append(q)
        if status in ("source_disagree", "drafted", "source_unverified") or e.get("review"):
            review.append({"id": q["id"], "status": status, "source": src_ans, "proposed": e.get("proposed"),
                           "note": e.get("review") or e.get("audit_note", "")})
    missing = [n for n in raw if n not in expl and raw[n]["options"]]
    skipped = [int(x) for x in a.skipped.split(",") if x]
    meta = {"set_id": a.set, "year": a.year, "type": typ, "title": f"Endocrine {typ} Med PSU {a.year}",
            "source_file": a.source, "time_limit_min": a.time, "n_source_items": len(raw),
            "skipped_blank_recall": skipped}
    mp = f"Output/data/work/{a.set}.meta.json"  # e.g. recall_topics of items too incomplete to quiz
    if os.path.exists(mp):
        meta.update(json.load(open(mp, encoding="utf-8")))
    os.makedirs("Output/data", exist_ok=True)
    out = f"Output/data/exam_{a.set}.json"
    json.dump({"meta": meta, "questions": qs}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(review, open(f"Output/data/work/{a.set}.review.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    cnt = {s: sum(1 for q in qs if q["answer_status"] == s) for s in ("source_agree", "source_disagree", "corrected", "drafted", "source_unverified")}
    bad = [q["n"] for q in qs if typ == "MCQ" and (not q["answer"] or any(not o["why"] for o in q["options"]))]
    print(f"{out}: {len(qs)} questions {cnt} | review {len(review)} | missing expl {missing} | incomplete {bad}")


if __name__ == "__main__":
    main()
