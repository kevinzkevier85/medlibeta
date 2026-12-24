"""OSPE station → lecture page, each link backed by words that are really on that page.

  python auditor/tools/ospe_lecture_map.py --pdf-dir <folder with the lecture PDFs> [--sheet out.html] [--write]

Reads auditor/data/gi_ospe_lecture.json:
  evidence[<key>] = [lecture, page, words on the page, "text" | "eye"]
     text = the words are searched in the PDF page, the run fails if they are not there
     eye  = the words are inside a picture; a person or AI opened the page and read them
  items["<cohort>-<item id>"] = {"ev": [keys], "near": [[key, what is missing]], "none": "what the lectures do not have"}
--write puts the refs into data/blocks/GI/topics.json › lectures (then run node tools/apply_topics.cjs GI).
"""
import argparse, base64, glob, html, io, json, os, re, sys
import pymupdf

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
B = "GI"
bdir = os.path.join(ROOT, "data", "blocks", B)
load = lambda f: json.load(open(f, encoding="utf-8"))
squash = lambda s: re.sub(r"\s+", "", s).lower()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf-dir", required=True); ap.add_argument("--sheet"); ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    d = load(os.path.join(ROOT, "auditor", "data", "gi_ospe_lecture.json")); EV, IT = d["evidence"], d["items"]
    titles = {l["id"]: l for l in load(os.path.join(bdir, "block.json"))["lectures"]}
    pdf, bad = {}, []

    def page(lec, n):
        if lec not in pdf:
            f = [x for x in glob.glob(os.path.join(glob.escape(a.pdf_dir), lec + "*.pdf")) if re.match(re.escape(lec) + r"[_,]", os.path.basename(x))]
            if len(f) != 1: sys.exit(f"{lec}: หาไฟล์ PDF ไม่เจอหรือเจอหลายไฟล์ {f}")
            pdf[lec] = pymupdf.open(f[0])
            if len(pdf[lec]) != titles[lec]["pages"]: bad.append(f"{lec}: PDF {len(pdf[lec])} หน้า แต่ block.json {titles[lec]['pages']}")
        return pdf[lec][n - 1]

    for k, (lec, n, words, how) in EV.items():
        if lec not in titles or not 1 <= n <= titles[lec]["pages"]: bad.append(f"{k}: ไม่มี {lec} หน้า {n}"); continue
        p = page(lec, n)
        if how == "text" and squash(words) not in squash(p.get_text()): bad.append(f"{k}: {lec} หน้า {n} ไม่มีคำว่า “{words}”")
        if how not in ("text", "eye"): bad.append(f"{k}: ชนิดหลักฐาน {how}")

    # every sub-question of the cohorts covered must be decided: ev, near or none
    want, qs = {}, {}
    for c in d["cohorts"]:
        for q in load(os.path.join(bdir, "exams", f"{c}_OSPE.json"))["questions"]:
            qs[q["id"]] = q
            for x in q["items"]: want[f"{c}-{q['n']}/{x['id']}"] = (q, x)
    bad += [f"ขาด {i}" for i in want if i not in IT] + [f"เกิน {i}" for i in IT if i not in want]
    for i, v in IT.items():
        keys = v.get("ev", []) + [n[0] for n in v.get("near", [])]
        bad += [f"{i}: ไม่มีหลักฐาน {k}" for k in keys if k not in EV]
        if not keys and not v.get("none"): bad.append(f"{i}: ว่าง")
    if bad: print("\n".join(bad)); sys.exit(1)

    refs, pages = {}, {}
    for i, (q, x) in want.items():
        v = IT[i]; r = refs.setdefault(q["id"], {})
        for k, note in [(k, None) for k in v.get("ev", [])] + [tuple(n) for n in v.get("near", [])]:
            lec, n, words, _ = EV[k]; o = r.setdefault((lec, n), {"ok": [], "near": []})
            t = o["near"] if note else o["ok"]
            if (note or words) not in t: t.append(note or words)
            pages.setdefault((lec, n), {}).setdefault((x.get("key_text") or x.get("source_key") or "", note), []).append(f"{q['cohort']}#{q['n']}")
    none = {}
    for i, (q, x) in want.items():
        if IT[i].get("none"): none.setdefault(q["id"], []).append(IT[i]["none"])
    out = {}
    for qid, r in refs.items():
        L = []
        for (lec, n), o in sorted(r.items(), key=lambda z: not z[1]["ok"]):   # real pages first
            e = {"lecture": lec, "pages": [n], "focus": " · ".join(o["ok"] + o["near"])}
            if not o["ok"]: e["near"] = True
            L.append(e)
        if none.get(qid): L[-1]["focus"] += " · ไม่พบใน lecture: " + ", ".join(none[qid])
        out[qid] = L
    st = lambda v: "ev" if v.get("ev") else "near" if v.get("near") else "none"
    cnt = {s: sum(st(v) == s for v in IT.values()) for s in ("ev", "near", "none")}
    print(f"ผ่าน: {len(qs)} สถานี · {len(IT)} ข้อย่อย · มีคำตอบในหน้า {cnt['ev']} · ใกล้เคียง {cnt['near']} · ไม่มีใน lecture {cnt['none']} · {len(pages)} หน้า · "
          f"หลักฐาน text {sum(e[3] == 'text' for e in EV.values())} / eye {sum(e[3] == 'eye' for e in EV.values())}")

    if a.write:
        f = os.path.join(bdir, "topics.json"); t = load(f)
        t["lectures"] = {k: v for k, v in t["lectures"].items() if k not in qs} | out
        with open(f, "w", encoding="utf-8", newline="\n") as h: h.write(json.dumps(t, ensure_ascii=False, indent=2) + "\n")
        print("เขียน topics.json แล้ว → node tools/apply_topics.cjs GI")
    if a.sheet: sheet(a.sheet, d, EV, IT, pages, page, titles, want, cnt)


def sheet(path, d, EV, IT, pages, page, titles, want, cnt):
    from PIL import Image
    e = html.escape
    G = [("กายวิภาค (gross)", ("L1A", "L1B")), ("จุลกายวิภาค (histology)", ("L2",)), ("พยาธิวิทยา", ("L6", "L8A", "L11")), ("พยาธิ · อุจจาระ · เพาะเชื้อ", ("L17", "L18A", "L18B", "L24A", "L24B"))]
    left = {l for l, _ in pages} - {l for _, ls in G for l in ls}
    assert not left, left
    words = {}
    for lec, n, w, _ in EV.values(): words.setdefault((lec, n), []).append(w)
    nav, body = [], []
    for gi, (name, ls) in enumerate(G):
        ps = sorted((p for p in pages if p[0] in ls), key=lambda p: (ls.index(p[0]), p[1]))
        nav.append(f'<a href="#g{gi}">{name} <b>{len(ps)}</b></a>'); body.append(f'<h2 id="g{gi}">{name}</h2>')
        for lec, n in ps:
            x = page(lec, n).get_pixmap(dpi=130); im = Image.frombytes("RGB", (x.width, x.height), x.samples); im.thumbnail((1100, 1100))
            b = io.BytesIO(); im.save(b, "JPEG", quality=72)
            rows = pages[(lec, n)]; hits = {s for v in rows.values() for s in v}
            li = "".join(f'<li{" class=near" if note else ""}><b>{e(a)}</b>{f"<i>⚠ {e(note)}</i>" if note else ""}<small>{e(", ".join(sorted(set(v), reverse=True)))}</small></li>'
                         for (a, note), v in sorted(rows.items(), key=lambda z: (bool(z[0][1]), -len(z[1]))))
            body.append(f'<section><h3>{lec} หน้า {n} <span>{e(titles[lec]["title"])}</span><em>ออก {len(hits)} สถานี</em></h3><img loading="lazy" alt="{lec} หน้า {n}" src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"><ul>{li}</ul></section>')
    no = "".join(f"<li><b>{e(IT[i]['none'])}</b><small>{q['cohort']}#{q['n']}</small></li>" for i, (q, _) in want.items() if IT[i].get("none"))
    c = d["cohorts"]
    doc = f"""<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>GI OSPE: หน้า lecture ที่ต้องดู</title><style>
:root{{color-scheme:light dark;--bg:#fbfaf7;--fg:#23211d;--card:#fff;--line:#ddd8cc;--mut:#6b665b;--acc:#8a3324;--warn:#8a5a00}}
@media(prefers-color-scheme:dark){{:root{{--bg:#191816;--fg:#ece8df;--card:#23211e;--line:#3b3832;--mut:#aaa394;--acc:#f0a08f;--warn:#e8b75a}}}}
body{{margin:0 auto;max-width:860px;padding:20px 16px 60px;background:var(--bg);color:var(--fg);font:17px/1.55 "Sarabun","Leelawadee UI",sans-serif}}
h1{{font-size:1.5rem;margin:0 0 6px}}h2{{margin:36px 0 12px;font-size:1.3rem;color:var(--acc)}}p{{margin:6px 0;color:var(--mut)}}
nav{{position:sticky;top:0;background:var(--bg);display:flex;flex-wrap:wrap;gap:4px 16px;padding:10px 0;border-bottom:1px solid var(--line)}}a{{color:var(--acc)}}
section{{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px;margin:0 0 16px}}h2,section{{scroll-margin-top:70px}}
h3{{margin:0 0 8px;font-size:1.05rem}}h3 span{{font-weight:400;color:var(--mut)}}h3 em{{float:right;font-style:normal;font-size:.9rem;color:var(--mut)}}
img{{width:100%;height:auto;border-radius:4px;display:block}}ul{{margin:10px 0 0;padding-left:20px}}li{{margin:3px 0}}small{{color:var(--mut);margin-left:8px;font-size:.85rem}}i{{display:block;font-style:normal;color:var(--warn);font-size:.93rem}}
label{{cursor:pointer}}body:has(#hide:checked) li:not(:hover) b{{background:var(--fg);color:transparent;border-radius:3px}}
@media print{{nav{{display:none}}section{{break-inside:avoid}}}}</style></head><body>
<h1>GI OSPE: หน้า lecture ที่ต้องดู</h1>
<p>ข้อสอบเก่ารุ่น {", ".join(map(str, c))} · {len(set(q["id"] for q, _ in want.values()))} สถานี ใช้ {len(pages)} หน้า · ตัวหนาใต้ภาพ = คำตอบ · 52#1 = รุ่น 52 สถานี 1</p>
<p>⚠ = หน้านี้มีเรื่องใกล้เคียง แต่ไม่มีคำตอบตรงๆ</p>
<nav>{"".join(nav)}<label><input type="checkbox" id="hide"> ปิดคำตอบ (ชี้หรือแตะเพื่อดู)</label></nav>
{"".join(body)}<h2>ไม่พบใน lecture (ต้องจำเพิ่ม)</h2><ul>{no}</ul></body></html>"""
    with open(path, "w", encoding="utf-8", newline="\n") as h: h.write(doc)
    print("แผ่นอ่าน:", path, f"{os.path.getsize(path) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
