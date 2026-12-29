"""Make ../MCQ-LECTURE-MAP.th.html (easy-to-read view) from ../MCQ-LECTURE-MAP.th.md.
Run after _build_mcq_map.py:  ../../../.venv/Scripts/python.exe -X utf8 _build_mcq_html.py
Every page number links to the bookmarked copy in ../lecture-toc/ at that page (_sitelink.py turns it into a website link).
"""
import html, json, os, re

import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _sitelink import site
HERE = os.path.dirname(os.path.abspath(__file__))
GI = os.path.join(HERE, "..")
MD = open(os.path.join(GI, "MCQ-LECTURE-MAP.th.md"), encoding="utf-8").read()
FILES = json.load(open(os.path.join(GI, "mcq_lecture_map.json"), encoding="utf-8"))["files"]
FILES.setdefault("L8", FILES["L8A"])


def section_key(title):
    """Which lecture file the bare page numbers of a section refer to."""
    if re.match(r"L(4|5|7|10)\b", title): return "L4"
    if title.startswith("L1 Overview"): return "L1A"
    if title.startswith("L1 "): return "L1B"
    if title.startswith("L8 "): return "L8A"
    if title.startswith("L15 "): return "L15R"
    return title.split()[0]


def toc_anchor(key):
    return {"L8": "L8A"}.get(key, key)


# contents pages inserted at the front of each lecture-toc copy (written by _build_toc.py)
OFFSETS = json.load(open(os.path.join(GI, "lecture-toc", "_offsets.json"), encoding="utf-8"))


def pdf_href(key, page):
    f = FILES.get(key) or FILES.get(key + "A")
    return "lecture-toc/" + f.replace("%", "%25").replace("#", "%23") + f"#page={int(page) + OFFSETS.get(f, 0)}"


def inline(s):
    s = html.escape(s)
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
        links = []
        for n in re.findall(r"\d+", nums):
            links.append(f"<a class='pg' href='{html.escape(pdf_href(k, n))}' title='เปิด PDF หน้า {n}'>{n}</a>")
        out.append(f"<span class='pgs'>{html.escape(label)}{' '.join(links)}</span>")
    return " ".join(out)


def ids_cell(cell):
    chips = []
    for q in [c.strip() for c in cell.split(",") if c.strip()]:
        doubt = q.endswith("?")
        q = q.rstrip("?")
        chips.append(f"<span class='q{' doubt' if doubt else ''}'{' title=\"เฉลยเดิมกับการตรวจไม่ตรงกัน\"' if doubt else ''}>{html.escape(q)}{'?' if doubt else ''}</span>")
    return "".join(chips)


def hint_cell(cell):
    weak = cell.startswith("⚠")
    cell = cell.lstrip("⚠ ").strip()
    if "→" in cell:
        a, b = cell.split("→", 1)
        body = f"<span class='hint'>{inline(a.strip())}</span> <span class='arrow'>→</span> <span class='ans'>{inline(b.strip())}</span>"
    else:
        body = f"<span class='ans'>{inline(cell)}</span>"
    return body, weak


# ---- parse sections
parts = re.split(r"^## ", MD, flags=re.M)
sections = []
for chunk in parts[1:]:
    lines = chunk.strip().splitlines()
    title = lines[0].strip()
    name, _, count = title.partition(" · ")
    key = section_key(name)
    note = " ".join(l.strip("* ") for l in lines[1:] if l.startswith("*") and not l.startswith("**"))
    rows = []
    for l in lines:
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) == 3 and c[0] not in ("หน้า", "---") and not c[0].startswith("---"):
            rows.append(c)
    sections.append((name, count, key, note, rows))

total = sum(len(r) for *_, r in sections)
nq = len(set(re.findall(r"\d\d#\d+", MD.split("\n## ", 1)[1])))

css = """:root{--line:#e5e7eb;--muted:#6b7280;--blue:#0b57d0}
*{box-sizing:border-box}body{font:16px/1.6 system-ui,'Sarabun',sans-serif;max-width:900px;margin:0 auto;padding:20px 16px 80px;color:#1f2937;background:#fafafa}
h1{font-size:24px;margin:0 0 4px}a{color:var(--blue);text-decoration:none}a:hover{text-decoration:underline}
.sub{color:var(--muted);font-size:14px;margin:0 0 14px}
.box{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:10px 0}
.box ol{margin:4px 0;padding-left:22px}.legend span{margin-right:14px;font-size:14px}
.bar{position:sticky;top:0;background:#fafafaee;backdrop-filter:blur(4px);padding:8px 0;z-index:5;display:flex;gap:8px;flex-wrap:wrap;align-items:center;border-bottom:1px solid var(--line)}
.bar input[type=search]{flex:1;min-width:180px;padding:7px 10px;border:1px solid var(--line);border-radius:8px;font:inherit}
.btn{border:1px solid var(--line);background:#fff;border-radius:8px;padding:6px 10px;font:inherit;font-size:14px;cursor:pointer}.btn.on{background:var(--blue);color:#fff;border-color:var(--blue)}
nav{margin:10px 0;display:flex;flex-wrap:wrap;gap:6px}nav a{font-size:13px;background:#fff;border:1px solid var(--line);border-radius:99px;padding:2px 10px}
nav a small{color:var(--muted)}
details.lec{background:#fff;border:1px solid var(--line);border-radius:12px;margin:8px 0;padding:0}
details.lec>summary{cursor:pointer;padding:10px 16px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;list-style:none}
details.lec>summary::-webkit-details-marker{display:none}
details.lec>summary::before{content:'▸';color:var(--muted)}details.lec[open]>summary::before{content:'▾'}
.lname{font-weight:600}.meta{color:var(--muted);font-size:13px}.prog{margin-left:auto;font-size:13px;color:var(--muted)}
.prog.full{color:#15803d;font-weight:600}
.note{color:var(--muted);font-size:13px;padding:0 16px 6px}
ul.rows{list-style:none;margin:0;padding:0 8px 8px}
ul.rows li{display:grid;grid-template-columns:22px 1fr;gap:4px 8px;padding:8px;border-top:1px solid var(--line)}
ul.rows li.done .main{opacity:.45}
ul.rows input{margin-top:6px;transform:scale(1.15)}
.top{display:flex;gap:8px;flex-wrap:wrap;align-items:center;font-size:13px}
.pgs{color:var(--muted)}a.pg{display:inline-block;min-width:26px;text-align:center;background:#eef2ff;border-radius:6px;padding:0 5px;margin:1px 1px;font-weight:600}
.q{display:inline-block;font-size:12px;color:#374151;background:#f3f4f6;border-radius:5px;padding:0 6px;margin:1px 2px}
.q.doubt{background:#ffedd5;color:#9a3412}
.weak{font-size:12px;background:#fef3c7;color:#92400e;border-radius:5px;padding:0 6px}
.hint{color:#374151}.arrow{color:var(--muted)}.ans b{color:#111}
body.quiz .ans{filter:blur(6px);cursor:pointer;user-select:none}body.quiz .ans.show{filter:none}
.hide{display:none!important}"""

h = [f"<!DOCTYPE html><html lang='th'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>",
     f"<title>GI · ข้อสอบเก่า → หน้า lecture</title><style>{css}</style></head><body>",
     "<h1>ข้อสอบเก่า MCQ → เปิด lecture หน้าไหน</h1>",
     f"<p class='sub'>รุ่น 47–52 · {nq} ข้อ รวมเป็น {total} เรื่อง · เรียงตามจำนวนข้อปีนี้ (table of spec) · "
     "<a href='STUDY-PLAN.th.html'>← กลับแผนอ่าน</a> · <a href='Central_Lecture.html'>สารบัญ lecture</a></p>",
     "<div class='box'><b>วิธีใช้</b><ol><li>กด <b>ซ่อนคำตอบ</b> แล้วอ่านคำใบ้ ลองนึกคำตอบเอง จากนั้นแตะที่คำตอบเพื่อเปิดดู</li>"
     "<li>นึกไม่ออก ให้กดเลขหน้าสีฟ้า PDF จะเปิดตรงหน้านั้น</li><li>จำได้แล้วติ๊กช่องหน้าเรื่องนั้น ติ๊กไว้จะจำอยู่ในเครื่องนี้</li></ol>"
     "<div class='legend'><span><span class='weak'>⚠ สไลด์ไม่พอ</span> ต้องจำเพิ่มเอง</span>"
     "<span><span class='q doubt'>51#30?</span> เฉลยไม่ตรงกัน อย่าเสียเวลานาน</span><span><span class='q'>51#30</span> = รุ่น 51 ข้อ 30</span></div>"
     "<div class='meta'>การจับคู่หน้าทำโดย AI ถ้าเปิดแล้วไม่ตรงให้บอก</div></div>",
     "<div class='bar'><input type='search' id='q' placeholder='ค้นคำ เช่น gastrin, Giardia, 51#30'>"
     "<button class='btn' id='quiz'>ซ่อนคำตอบ</button><button class='btn' id='openall'>เปิดทั้งหมด</button>"
     "<button class='btn' id='todo'>ซ่อนข้อที่จำได้</button></div><nav>"]
for i, (name, count, key, note, rows) in enumerate(sections):
    short = name.split(" (")[0]
    h.append(f"<a href='#s{i}' data-open='s{i}'>{html.escape(short)} <small>{len(rows)}</small></a>")
h.append("</nav>")
for i, (name, count, key, note, rows) in enumerate(sections):
    h.append(f"<details class='lec' id='s{i}'><summary><span class='lname'>{html.escape(name)}</span>"
             f"<span class='meta'>ปีนี้ {html.escape(count)} · {len(rows)} เรื่อง · <a href='Central_Lecture.html#{toc_anchor(key)}'>สารบัญ</a></span>"
             f"<span class='prog' data-p='s{i}'></span></summary>")
    if note:
        h.append(f"<div class='note'>{inline(note)}</div>")
    h.append("<ul class='rows'>")
    for j, (pg, hint, ids) in enumerate(rows):
        body, weak = hint_cell(hint)
        rid = f"s{i}r{j}"
        h.append(f"<li data-s='s{i}'><input type='checkbox' id='{rid}'><div class='main'>"
                 f"<div class='top'>{pages_cell(pg, key)}{' <span class=weak>⚠ สไลด์ไม่พอ</span>' if weak else ''} {ids_cell(ids)}</div>"
                 f"<label for='{rid}x'></label><div>{body}</div></div></li>")
    h.append("</ul></details>")
h.append("""<script>
const KEY='gi-mcq-map', st=JSON.parse(localStorage.getItem(KEY)||'{}'), save=()=>localStorage.setItem(KEY,JSON.stringify(st));
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
function prog(){ $$('.prog').forEach(p=>{const li=$$(`li[data-s="${p.dataset.p}"]`),d=li.filter(l=>l.classList.contains('done')).length;
  p.textContent=`จำได้ ${d}/${li.length}`; p.classList.toggle('full',d===li.length);}); }
$$('ul.rows input').forEach(cb=>{ if(st[cb.id]){cb.checked=true;cb.closest('li').classList.add('done');}
  cb.addEventListener('change',()=>{st[cb.id]=cb.checked;save();cb.closest('li').classList.toggle('done',cb.checked);prog();applyTodo();}); });
prog();
$('#quiz').onclick=e=>{document.body.classList.toggle('quiz');e.target.classList.toggle('on');$$('.ans.show').forEach(a=>a.classList.remove('show'));};
document.addEventListener('click',e=>{const a=e.target.closest('.ans'); if(a&&document.body.classList.contains('quiz')){a.classList.toggle('show');}});
let all=false; $('#openall').onclick=e=>{all=!all;$$('details.lec').forEach(d=>d.open=all);e.target.textContent=all?'ปิดทั้งหมด':'เปิดทั้งหมด';};
let todo=false; function applyTodo(){ $$('ul.rows li').forEach(li=>li.classList.toggle('hide',todo&&li.classList.contains('done')&&!li.dataset.m)); }
$('#todo').onclick=e=>{todo=!todo;e.target.classList.toggle('on',todo);applyTodo();};
$$('nav a').forEach(a=>a.addEventListener('click',()=>{$('#'+a.dataset.open).open=true;}));
$('#q').addEventListener('input',e=>{const v=e.target.value.trim().toLowerCase();
  $$('details.lec').forEach(d=>{let n=0; d.querySelectorAll('li').forEach(li=>{const ok=!v||li.textContent.toLowerCase().includes(v); li.style.display=ok?'':'none'; if(ok)n++;});
    d.style.display=n?'':'none'; if(v) d.open=n>0;});});
</script></body></html>""")
out = os.path.join(GI, "MCQ-LECTURE-MAP.th.html")
open(out, "w", encoding="utf-8").write(site("\n".join(h)))
print(f"wrote {out}: {len(sections)} sections, {total} rows, {nq} question ids")
