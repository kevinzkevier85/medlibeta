"""Make ../MCQ-ANSWERS.th.html: MCQ 47-52 with answer + reasons, grouped by lecture (spec order).
Run:  ../../../.venv/Scripts/python.exe -X utf8 _build_mcq_answers.py
Order and page numbers come from ../MCQ-LECTURE-MAP.th.md (edit _build_mcq_map.py, not this).
Questions/answers come from ../../../data/blocks/GI/exams/<cohort>_MCQ.json (read only).
Images are copied to ../mcq-img/ so the GI folder works on its own.
"""
import html, json, os, re, shutil

import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _sitelink import site
HERE = os.path.dirname(os.path.abspath(__file__))
GI = os.path.normpath(os.path.join(HERE, ".."))
MEDLIB = os.path.normpath(os.path.join(GI, "..", "..", "data", "blocks", "GI"))
MD = open(os.path.join(GI, "MCQ-LECTURE-MAP.th.md"), encoding="utf-8").read()
FILES = json.load(open(os.path.join(GI, "mcq_lecture_map.json"), encoding="utf-8"))["files"]
COHORTS = range(47, 53)

Q = {}
for c in COHORTS:
    for q in json.load(open(os.path.join(MEDLIB, "exams", f"{c}_MCQ.json"), encoding="utf-8"))["questions"]:
        Q[q["id"]] = q

os.makedirs(os.path.join(GI, "mcq-img"), exist_ok=True)


def usable(q):
    return q and (q.get("stem") or "").strip() not in ("", "-", "–") and q.get("answer")


def section_key(title):
    if re.match(r"L(4|5|7|10)\b", title): return "L4"
    if title.startswith("L1 Overview"): return "L1A"
    if title.startswith("L1 "): return "L1B"
    if title.startswith("L8 "): return "L8A"
    if title.startswith("L15 "): return "L15R"
    return title.split()[0]


# contents pages inserted at the front of each lecture-toc copy (written by _build_toc.py)
OFFSETS = json.load(open(os.path.join(GI, "lecture-toc", "_offsets.json"), encoding="utf-8"))


def pdf_href(key, page):
    f = FILES.get(key) or FILES.get(key + "A")
    return "lecture-toc/" + f.replace("%", "%25").replace("#", "%23") + f"#page={int(page) + OFFSETS.get(f, 0)}"


def inline(s):
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
    return s


def pages_html(cell, key):
    out = []
    for part in [p.strip() for p in cell.split("+")]:
        m = re.match(r"(L\d+[AB]?)\s*น\.(.+)", part)
        k, nums, label = (m.group(1), m.group(2), m.group(1) + " ") if m else (key, part, "")
        k = {"L1": "L1A", "L15": "L15R", "L5": "L4", "L7": "L4", "L10": "L4", "L8": "L8A"}.get(k, k)
        links = [f"<a href='{html.escape(pdf_href(k, n))}'>{n}</a>" for n in re.findall(r"\d+", nums)]
        if links: out.append(html.escape(label) + " ".join(links))
    return "สไลด์ น. " + " · ".join(out) if out else "ไม่มีในสไลด์"


# ---- parse map sections: [(title, note, [(qid, pages_html, hint)])]
secs, placed = [], set()
for part in re.split(r"^## ", MD, flags=re.M)[1:]:
    lines = part.split("\n")
    title = lines[0].strip()
    if title in [s[0] for s in secs]: continue
    key = section_key(title)
    note = next((l.strip("* ") for l in lines[1:4] if l.startswith("*")), "")
    rows = []
    for ln in lines:
        if not ln.startswith("| ") or ln.startswith("| หน้า") or ln.startswith("|---"): continue
        cells = [c.strip() for c in ln.strip().strip("|").split(" | ")]
        if len(cells) != 3: continue
        pg, hint, ids = cells
        for raw in [x.strip() for x in ids.split(",") if x.strip()]:
            m = re.match(r"(\d+)#(\d+)", raw)
            if not m: continue
            qid = f"GI-{m[1]}-MCQ-{int(m[2]):03d}"
            if qid in placed: continue
            placed.add(qid)
            rows.append((qid, pages_html(pg, key), hint.lstrip("⚠ ")))
    if rows: secs.append((title, note, rows))

# Not in the MCQ map (map covers the Wednesday MCQ only): put them in by hand.
EXTRA = {"GI-49-MCQ-052": "L21", "GI-47-MCQ-017": "L4"}
for qid, pre in EXTRA.items():
    if qid in placed: continue
    sec = next(s for s in secs if s[0].startswith(pre + " "))
    sec[2].append((qid, "", "")); placed.add(qid)
left = [i for i, q in Q.items() if i not in placed and usable(q)]
if left: secs.append(("L2 จุลกายวิภาค (histology) · low-stake", "ปีนี้ L2 อยู่ใน low-stake MCQ 6 ข้อ ไม่อยู่ใน MCQ วันพุธตาม spec",
                      [(i, "", "") for i in sorted(left)]))

# Questions the rememberers could not recall are dropped from the built exams; count them from the auditor work files.
WORK = os.path.normpath(os.path.join(GI, "..", "..", "auditor", "data", "work"))
SKIPPED = sum(1 for c in COHORTS for q in json.load(open(os.path.join(WORK, f"gi_{c}_MCQ.json"), encoding="utf-8"))["questions"]
              if (q.get("audit") or {}).get("answer_status") == "skipped")

STATUS = {
    "disputed": ("bad", "เฉลยต้นฉบับขัดกับ AI"),
    "ai_generated": ("warn", "ไม่มีเฉลยต้นฉบับ · AI ตอบ"),
    "drafted": ("warn", "เฉลยร่าง ยังไม่ตรวจ"),
}


def card(qid, pg, hint):
    q = Q.get(qid)
    if not usable(q): return "", 0
    c, n = q["cohort"], q["n"]
    st = q.get("answer_status") or ""
    cls, label = STATUS.get(st, ("", ""))
    badge = f"<span class='b {cls}'>{label}</span>" if label else ""
    img = ""
    if q.get("image"):
        src = os.path.join(MEDLIB, q["image"])
        if os.path.exists(src):
            dst = os.path.join(GI, "mcq-img", os.path.basename(src))
            if not os.path.exists(dst): shutil.copy2(src, dst)
            img = f"<img loading='lazy' src='mcq-img/{html.escape(os.path.basename(src))}' alt='ภาพประกอบโจทย์'>"
    ans = q["answer"]
    opts = q.get("options") or {}
    why = q.get("option_why") or {}
    lis = "".join(f"<li data-k='{k}'{' class=ok' if k == ans else ''}><b>{k}.</b> {html.escape(v or '')}"
                  f"<span class='why'>{html.escape((why.get(k) or '').lstrip('✓ '))}</span></li>" for k, v in opts.items())
    extra = []
    if st == "disputed" and q.get("ai_answer"):
        extra.append(f"<p class='note bad'>ต้นฉบับเฉลย <b>{ans}</b> · AI ตอบ <b>{html.escape(q['ai_answer'])}</b> — สอบจริงถามอาจารย์/ดูสไลด์ก่อนเชื่อ</p>")
    if q.get("audit_note") and q["audit_note"] != "เฉลยขัดกับ AI":
        extra.append(f"<p class='note'>{html.escape(q['audit_note'])}</p>")
    kc = (q.get("key_concept") or "").strip()
    kc_html = "<ul class='kc'>" + "".join(f"<li>{html.escape(l.lstrip('•- ').strip())}</li>" for l in kc.split("\n") if l.strip()) + "</ul>" if kc else ""
    hint_html = f"<p class='hint'>จำ: {inline(hint)}</p>" if hint else ""
    return (f"<article class='q' id='{qid}'><header><span class='id'>รุ่น {c} ข้อ {n}</span>{badge}<span class='pg'>{pg}</span></header>"
            f"<p class='stem'>{html.escape(q['stem']).replace(chr(10), '<br>')}</p>{img}<ol class='opts'>{lis}</ol>"
            f"<details><summary>ดูเฉลย</summary><p class='ans'>ตอบ <b>{ans}</b> · {html.escape(q.get('explanation') or '')}</p>"
            f"{''.join(extra)}{hint_html}{kc_html}</details></article>"), 1


body, nav, total, nbad = [], [], 0, 0
for i, (title, note, rows) in enumerate(secs):
    cards = [card(*r) for r in rows]
    n = sum(k for _, k in cards)
    if not n: continue
    total += n
    nbad += sum(1 for r in rows if usable(Q.get(r[0])) and Q[r[0]].get("answer_status") == "disputed")
    sid = f"s{i}"
    nav.append(f"<a href='#{sid}'>{html.escape(title.split(' · ')[0].split(' (')[0])} <small>{n}</small></a>")
    body.append(f"<section id='{sid}'><h2>{html.escape(title.split(' · ')[0])} <small>· {n} ข้อ</small></h2>"
                + (f"<p class='sub'>{html.escape(note)}</p>" if note else "") + "".join(c for c, _ in cards) + "</section>")

skipped = SKIPPED + sum(1 for q in Q.values() if not usable(q))
CSS = """
:root{--line:#e5e7eb;--muted:#6b7280;--red:#dc2626;--orange:#c2410c;--green:#15803d;--blue:#0b57d0}
*{box-sizing:border-box}body{font:16px/1.6 system-ui,'Sarabun',sans-serif;max-width:820px;margin:0 auto;padding:20px 16px 80px;color:#1f2937;background:#fafafa}
h1{font-size:24px;margin:0 0 4px}h2{font-size:19px;margin:36px 0 8px;position:sticky;top:0;background:#fafafa;padding:6px 0;z-index:1}h2 small{color:var(--muted);font-weight:400}
a{color:var(--blue);text-decoration:none}.sub{color:var(--muted);font-size:14px;margin:0 0 12px}
nav{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0}nav a{background:#fff;border:1px solid var(--line);border-radius:99px;padding:2px 10px;font-size:13px}nav small{color:var(--muted)}
.bar{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}button{font:inherit;font-size:14px;border:1px solid var(--line);background:#fff;border-radius:8px;padding:4px 12px;cursor:pointer}
.q{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:10px 0}
.q header{display:flex;gap:8px;flex-wrap:wrap;align-items:center;font-size:13px;color:var(--muted)}.q .id{font-weight:600;color:#374151}.q .pg{margin-left:auto}
.b{font-size:12px;font-weight:600;padding:1px 8px;border-radius:99px}.b.bad{background:#fee2e2;color:var(--red)}.b.warn{background:#ffedd5;color:var(--orange)}
.stem{margin:6px 0}.q img{max-width:100%;border-radius:8px;margin:4px 0}
.opts{list-style:none;padding:0;margin:4px 0}.opts li{padding:3px 8px;border-radius:6px;cursor:pointer}.opts li:hover{background:#f3f4f6}
.opts .why{display:none;color:var(--muted);font-size:13px;margin-left:6px}
.q.shown .opts .why{display:inline}.q.shown .opts li.ok{background:#dcfce7}.q.shown .opts li.picked:not(.ok){background:#fee2e2}
.q.shown .opts .why:before{content:'— '}
details{margin-top:6px}summary{cursor:pointer;color:var(--blue);font-size:14px}
.ans{margin:6px 0}.note{font-size:14px;margin:4px 0;color:var(--muted)}.note.bad{color:var(--red)}
.hint{font-size:14px;background:#eff6ff;border-radius:6px;padding:4px 8px;margin:6px 0}.kc{font-size:14px;margin:4px 0;padding-left:20px;color:#374151}
.score{position:fixed;right:12px;bottom:12px;background:#111827;color:#fff;border-radius:99px;padding:6px 14px;font-size:14px}
@media print{.bar,nav,.score{display:none}details{display:block}h2{position:static}}
"""
JS = """
const KEY='gi-mcq-answers';const st=JSON.parse(localStorage.getItem(KEY)||'{}');
function show(a,pick){a.classList.add('shown');a.querySelector('details').open=true;
 if(pick){a.querySelectorAll('.opts li').forEach(l=>l.classList.toggle('picked',l.dataset.k===pick));}}
function score(){const v=Object.values(st);document.getElementById('score').textContent=
 `ทำแล้ว ${v.length} · ถูก ${v.filter(x=>x.ok).length}`;}
document.querySelectorAll('.q').forEach(a=>{const s=st[a.id];if(s)show(a,s.pick);
 a.querySelectorAll('.opts li').forEach(l=>l.onclick=()=>{if(a.classList.contains('shown'))return;
  st[a.id]={pick:l.dataset.k,ok:l.classList.contains('ok')};localStorage.setItem(KEY,JSON.stringify(st));show(a,l.dataset.k);score();});
 a.querySelector('details').addEventListener('toggle',e=>{if(e.target.open)a.classList.add('shown');});});
document.getElementById('all').onclick=()=>document.querySelectorAll('.q').forEach(a=>show(a));
document.getElementById('reset').onclick=()=>{if(confirm('ล้างคำตอบที่ทำไว้ทั้งหมด?')){localStorage.removeItem(KEY);location.reload();}};
document.getElementById('wrong').onclick=()=>{document.querySelectorAll('.q').forEach(a=>{const s=st[a.id];a.style.display=(s&&!s.ok)?'':'none';});
 document.querySelectorAll('section').forEach(s=>s.style.display=[...s.querySelectorAll('.q')].some(a=>a.style.display!=='none')?'':'none');};
score();
"""
h = ["<!DOCTYPE html>", "<html lang='th'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>",
     "<title>GI · MCQ เก่า 47–52 พร้อมเฉลย</title><style>" + CSS + "</style></head><body>",
     "<p class='sub'><a href='STUDY-PLAN.th.html'>← แผนอ่าน</a></p>",
     "<h1>MCQ เก่า 47–52 · เฉลยพร้อมเหตุผล</h1>",
     f"<p class='sub'>{total} ข้อ เรียงตาม lecture ตาม table of spec (มาก→น้อย) · <b>กดตัวเลือกเพื่อตอบ</b> แล้วเฉลยจะเปิด (จำในเครื่องนี้) · "
     f"เลขหน้าสไลด์กดแล้วเปิด PDF หน้านั้น · <span class='b bad'>เฉลยต้นฉบับขัดกับ AI</span> {nbad} ข้อ ให้ดูสไลด์ก่อนเชื่อ · "
     f"ไม่รวม {skipped} ข้อที่ผู้จำจำโจทย์ไม่ได้</p>",
     "<div class='bar'><button id='wrong'>ดูเฉพาะข้อที่ตอบผิด</button><button onclick='location.reload()'>ดูทุกข้อ</button>"
     "<button id='all'>เปิดเฉลยทุกข้อ (อ่านทวน)</button><button id='reset'>ล้างที่ทำไว้</button></div>",
     "<nav>" + "".join(nav) + "</nav>"] + body + ["<div class='score' id='score'></div><script>" + JS + "</script></body></html>"]
out = os.path.join(GI, "MCQ-ANSWERS.th.html")
open(out, "w", encoding="utf-8").write(site("\n".join(h)))
print(f"wrote {out}: {total} questions in {len(nav)} sections, {nbad} disputed, {skipped} skipped, unplaced {len(left)}")
