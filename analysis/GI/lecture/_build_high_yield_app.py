"""Make ../HIGH-YIELD-L9-L23.th.html: phone-friendly, self-contained page (no PDF links) for the Claude app.
Content = READ (_high_yield_read.py) + KF (_build_high_yield.py) + MCQ rows of ../MCQ-LECTURE-MAP.th.md.
Run:  python -X utf8 _build_high_yield_app.py
"""
import ast, html, os, re
from _high_yield_read import READ
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "_build_high_yield.py"), encoding="utf-8").read()
KF = next(ast.literal_eval(n.value) for n in ast.parse(src).body
          if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "KF")
MD = open(os.path.join(HERE, "..", "MCQ-LECTURE-MAP.th.md"), encoding="utf-8").read()
# code: (name, MCQ, KF) from the table of spec ปี 69
LEC = {"L9": ("ค่าการทำงานของตับ (LFT)", 3, 5), "L10": ("การย่อยและดูดซึม", 0, 0),
 "L11": ("พยาธิวิทยาลำไส้", 4, 9), "L12": ("น้ำในช่องท้อง (ascites)", 4, 0),
 "L13": ("ยาแก้อาเจียน / prokinetic", 2, 6), "L14": ("พิษจากอาหาร", 2, 0), "L15": ("ไวรัส", 4, 6),
 "L16": ("แบคทีเรีย", 6, 0), "L17": ("พยาธิตัวกลม", 6, 0), "L18A": ("พยาธิใบไม้และตัวตืด", 2, 0),
 "L18B": ("โปรโตซัว", 2, 0), "L19": ("X-ray / ultrasound", 4, 0), "L20": ("ยาถ่ายพยาธิ", 4, 6),
 "L21": ("วิตามินและแร่ธาตุ", 2, 6), "L22": ("โภชนาการคลินิก", 6, 9), "L23": ("ยาท้องเสีย ยาลดกรด", 4, 9)}
ABBR = """A/E = attaching and effacing (เชื้อเกาะแล้วทำลาย microvilli)|ADA = adenosine deaminase|ADR = adverse drug reaction (ผลข้างเคียงของยา)|AFP = alpha-fetoprotein|ALP = alkaline phosphatase|ALT = alanine aminotransferase|APC = adenomatous polyposis coli (ยีน)|AST = aspartate aminotransferase|BBB = blood-brain barrier|BMI = body mass index|CEA = carcinoembryonic antigen|DEC = diethylcarbamazine|EHEC / EPEC / ETEC = enterohemorrhagic / enteropathogenic / enterotoxigenic E. coli|EIA = enzyme immunoassay|EPS = extrapyramidal symptoms|EV71 / CA16 = enterovirus 71 / coxsackievirus A16|FAP = familial adenomatous polyposis|GERD = gastroesophageal reflux disease|GGT = gamma-glutamyl transferase|HAV–HEV = hepatitis A–E virus|HBeAg = hepatitis B e antigen|HBsAg = hepatitis B surface antigen|HUS = hemolytic uremic syndrome|IBD / IBS = inflammatory bowel disease / irritable bowel syndrome|IF = intrinsic factor|LDH = lactate dehydrogenase|NCD = non-communicable disease|NSP4 = nonstructural protein 4|OPV = oral polio vaccine|ORS = oral rehydration solution|OSA = obstructive sleep apnea|PEM = protein-energy malnutrition|PKU = phenylketonuria|PPI = proton pump inhibitor|PPMA = post-polio muscular atrophy|SAAG = serum-ascites albumin gradient|SGLT1 = sodium-glucose cotransporter 1|TNM = tumor, node, metastasis|UC = ulcerative colitis""".split("|")

def fmt(s):
    s = html.escape(s)
    s = re.sub(r"\*\*\*(.+?)\*\*\*", r"<b><i>\1</i></b>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
    return re.sub(r"\s*\(ออก (\d+) รุ่น(ทั้งคู่)?\)", r" <span class=n>ออก \1 รุ่น</span>", s)

rows = {c: [] for c in LEC}
for ch in re.split(r"^## ", MD, flags=re.M)[1:]:
    code = ch.split()[0]
    if code not in LEC: continue
    for l in ch.splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) == 3 and c[0] != "หน้า" and not c[0].startswith("---"):
            n = len({q.strip().split("#")[0] for q in c[2].split(",") if q.strip()})
            h = c[1].lstrip("⚠ ")
            if h.startswith("+ **albumin"): h = "LFT ผิดปกติ " + h
            if n >= 2: rows[code].append((n, h))
    rows[code].sort(key=lambda r: -r[0])

def qa(n, h, code=""):
    q, a = h.split("→", 1) if "→" in h else ("", h)
    # a bold marker must not be cut in half by the split
    if q.count("**") % 2: q, a = q + "**", "**" + a
    tag = f"<a href='#{code}'>{code}</a> " if code else ""
    return f"<li><p>{tag}{fmt(q.strip())} <span class=n>ออก {n} รุ่น</span></p><p class=a>{fmt(a.strip())}</p></li>"

top = sorted([(n, h, c) for c in rows if c != "L10" for n, h in rows[c] if n >= 5], key=lambda r: -r[0])
mcq, kf = sum(v[1] for v in LEC.values()), sum(v[2] for v in LEC.values())
bars = "".join(f"<a href='#{c}'><span>{c} {html.escape(nm)}</span><span class=bar><i style='width:{m/15*100:.0f}%'>{m}</i>"
               + (f"<i class=k style='width:{k/15*100:.0f}%'>{k}</i>" if k else "") + "</span></a>"
               for c, (nm, m, k) in LEC.items() if m)
body = []
for c, (nm, m, k) in LEC.items():
    sp = "low-stake ไม่อยู่ใน MCQ หลัก อ่านท้ายสุดได้" if c == "L10" else f"ปีนี้ MCQ {m} ข้อ" + (f" · KF {k} คะแนน" if k else " · ไม่มี KF")
    b = [f"<section id={c}><h2>{c} {html.escape(nm)}</h2><p class=m>{sp}</p>"]
    for t, pg, pts in READ[c]:
        b.append(f"<h3>{fmt(t)}</h3><ul>" + "".join(f"<li>{fmt(p)}</li>" for p in pts) + "</ul>"
                 + (f"<p class=m>สไลด์หน้า {html.escape(pg)}</p>" if pg else ""))
    if KF.get(c):
        ks = sorted(KF[c], key=lambda t: -len({x.split('-')[0] for x in t[1]}))
        b.append("<div class=kf><h3>KF ที่เคยออก</h3><ul>" + "".join(
            f"<li>{fmt(t)} <span class=n>ออก {len({x.split('-')[0] for x in cs})} รุ่น</span></li>" for t, cs in ks) + "</ul></div>")
    if rows[c]:
        b.append(f"<details><summary>ทดสอบตัวเอง: MCQ ที่ออกซ้ำ {len(rows[c])} เรื่อง</summary><ol class=q>" + "".join(qa(n, h) for n, h in rows[c]) + "</ol></details>")
    body.append("".join(b) + "</section>")

css = """:root{color-scheme:light dark;--bg:light-dark(#fff,#1b1113);--ink:light-dark(#231417,#f5e9ea);--mut:light-dark(#6d5559,#c3a9ad);--hero:light-dark(#7d1f33,#4a1220);--pink:light-dark(#fbe9ea,#321c21);--gold:light-dark(#f4c64e,#e2b23c);--link:light-dark(#9a1f3a,#ff9fb0);--line:light-dark(#ead6d8,#49303a)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:64px}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.7 'IBM Plex Sans Thai',system-ui,sans-serif;overflow-x:clip}
header{background:var(--hero);color:#fff;padding:28px 16px 32px}.w,section{max-width:820px;margin:auto}
h1{font-size:clamp(30px,7vw,44px);line-height:1.2;margin:0 0 8px}header p{margin:0 0 18px}
header a{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:10px;color:#fff;text-decoration:none;font-size:14px;line-height:1.35;padding:5px 0;align-items:center}
.bar{display:flex;gap:2px}.bar i{background:#fff;color:#7d1f33;font:600 13px/22px inherit;font-style:normal;padding-left:6px;height:22px;line-height:22px}.bar .k{background:var(--gold);color:#2b1a00}
.key i{font-style:normal;padding:1px 8px;background:#fff;color:#7d1f33}.key .k{background:var(--gold);color:#2b1a00}
nav{position:sticky;top:0;z-index:2;background:var(--bg);border-bottom:1px solid var(--line);display:flex;overflow-x:auto;padding:0 8px}
nav a{flex:none;padding:10px;min-height:44px;font-weight:600;text-decoration:none}a{color:var(--link)}
section{padding:30px 16px 8px}h2{font-size:27px;line-height:1.3;margin:0}h3{font-size:18px;margin:20px 0 4px}
ul,ol{margin:0;padding-left:22px}li{margin:7px 0;overflow-wrap:anywhere}.m{color:var(--mut);font-size:14px;margin:4px 0}
b{color:var(--link)}.n{display:inline-block;background:var(--gold);color:#2b1a00;font-size:13px;line-height:1.5;padding:0 7px;border-radius:4px;white-space:nowrap}
.kf{background:var(--pink);padding:4px 16px 12px;margin:20px 0;border-radius:8px}
summary{cursor:pointer;padding:11px 0;color:var(--link);font-weight:600}.q p{margin:0}.q li{margin:12px 0}
button{font:600 16px/1.4 inherit;font-family:inherit;min-height:44px;padding:8px 16px;border:0;border-radius:8px;background:var(--hero);color:#fff;cursor:pointer}
.hide .a{background:var(--pink);color:transparent;border-radius:6px;cursor:pointer}.hide .a *{color:transparent}.hide .a.s,.hide .a.s *{color:inherit}.hide .a.s b{color:var(--link)}
:focus-visible{outline:3px solid var(--gold);outline-offset:2px}"""
page = f"""<!DOCTYPE html><html lang=th><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>GI high yield L9–L23</title>
<meta name="claude:search" content="Thai high-yield exam review of gastrointestinal lectures L9 to L23. Lists what past MCQ and KF exams asked most, lecture by lecture, with slide pages and a hide-the-answer self test. Also called a cram sheet or revision summary.">
<link rel=stylesheet href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;600&display=swap"><style>{css}</style></head><body>
<header><div class=w><h1>GI high yield L9–L23</h1><p>ช่วงนี้ออก MCQ {mcq} จาก 100 ข้อ และ KF {kf} จาก 106 คะแนน แตะแถบเพื่อไปบทนั้น</p>
<p class=key><i>MCQ (ข้อ)</i> <i class=k>KF (คะแนน)</i></p>{bars}</div></header>
<nav aria-label="บท"><a href=#top5>ออกบ่อยสุด</a>{''.join(f'<a href=#{c}>{c}</a>' for c in LEC)}<a href=#abbr>คำย่อ</a></nav>
<section id=top5><h2>เวลาน้อย อ่านตรงนี้ก่อน</h2><p class=m>{len(top)} เรื่องที่ออก MCQ ตั้งแต่ 5 รุ่นขึ้นไป (นับรุ่น 43–52 โดยรวม 41–43 เป็นหนึ่งรุ่น)</p>
<button id=t aria-pressed=false>ซ่อนคำตอบ</button><ol class=q>{''.join(qa(*r) for r in top)}</ol></section>
{''.join(body)}
<section id=abbr><h2>คำย่อ</h2><ul>{''.join(f'<li>{html.escape(a)}</li>' for a in ABBR)}</ul>
<p class=m>จำนวนข้อปีนี้มาจาก table of spec ปี 69 เนื้อหาสรุปโดย AI จากข้อสอบเก่าและสไลด์ เลขหน้าของ L15 นับตามไฟล์ 15_Revised Block GI.pdf</p></section>
<script>{{const t=document.getElementById('t');t.onclick=()=>{{const h=document.body.classList.toggle('hide');t.textContent=h?'แสดงคำตอบ':'ซ่อนคำตอบ';t.setAttribute('aria-pressed',h);document.querySelectorAll('.a.s').forEach(e=>e.classList.remove('s'))}};
document.addEventListener('click',e=>{{const a=e.target.closest('.a');if(a&&document.body.classList.contains('hide'))a.classList.toggle('s')}})}}</script></body></html>"""
out = os.path.join(HERE, "..", "HIGH-YIELD-L9-L23.th.html")
open(out, "w", encoding="utf-8").write(page)
txt = re.sub(r"<style>.*?</style>|<script>.*?</script>|<[^>]+>", " ", page, flags=re.S)
print("MCQ", mcq, "KF", kf, "top", len(top), "bytes", len(page.encode()), "stray **:", txt.count("**"))
for r in top: print(r)
