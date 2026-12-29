#!/usr/bin/env python3
"""
build_hub.py — writes the exam hub page (one card per cohort, a button per MCQ / KF / OSPE set).

Run after build_quiz.py (from the CVS folder):
    python Output/tools/build_quiz.py --all --out exams --lecture-base ../lectures/ --hub ./
    python Output/tools/build_hub.py

Reads Output/data/exam_*.json for titles and question counts; links to quiz_<set_id>.html next to the hub.
The hub reads each quiz's saved progress (localStorage "cvsquiz:<set_id>", same site) to show "ทำแล้ว x / n".
"""
import argparse, glob, html, json, os

TYPES = [
    ("MCQ", "MCQ", "Multiple Choice Question — ปรนัยเลือกตอบ"),
    ("KF", "KF", "Key Feature — สถานการณ์ จุดตัดสินใจ"),
    ("OSPE", "OSPE", "Objective Structured Practical Exam — สถานี/รูป"),
]

PAGE = """<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>ข้อสอบเก่า · Endocrine</title>
<link rel="icon" href="../icons/icon.svg" type="image/svg+xml">
<script>
  // Same light/dark choice as the lecture viewer (shared site storage).
  (function () {
    var t = null;
    try { t = localStorage.getItem('cvs.theme'); } catch (e) {}
    if (t !== 'light' && t !== 'dark') t = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    document.documentElement.dataset.theme = t;
  })();
</script>
<style>
  :root {
    --bg: #f6f3f0; --panel: #fffdfb; --ink: #221c19; --muted: #776d66; --line: #e7e0d9; --hover: #f2ece6;
    --accent: #b3261e; --accent-soft: #f7e3e0; --ok: #2e7d4f; --shadow: 0 8px 30px rgba(40, 20, 10, .10);
    color-scheme: light;
  }
  :root[data-theme="dark"] {
    --bg: #1c1c1c; --panel: #212121; --ink: #ececec; --muted: #9a9a9a; --line: #333; --hover: #2c2c2c;
    --accent: #ff6f61; --accent-soft: #3a2422; --ok: #72d39b; --shadow: 0 8px 30px rgba(0, 0, 0, .5);
    color-scheme: dark;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; background: var(--bg); color: var(--ink);
    font: 15px/1.5 "Segoe UI", "Leelawadee UI", Tahoma, system-ui, sans-serif;
    padding: calc(16px + env(safe-area-inset-top, 0px)) 16px calc(32px + env(safe-area-inset-bottom, 0px));
  }
  .wrap { max-width: 860px; margin: 0 auto; }
  .back {
    display: inline-flex; align-items: center; gap: 6px; padding: 7px 12px; border-radius: 8px;
    border: 1px solid var(--line); background: var(--panel); color: var(--ink); text-decoration: none; font-size: 14px;
  }
  .back:hover { background: var(--hover); }
  h1 { margin: 18px 0 2px; font-size: 24px; }
  h1 span { color: var(--accent); }
  .lead { margin: 0 0 22px; color: var(--muted); font-size: 14px; }
  .cohort { background: var(--panel); border: 1px solid var(--line); border-radius: 14px; padding: 16px; margin-bottom: 14px; }
  .cohort h2 { margin: 0 0 12px; font-size: 17px; display: flex; align-items: baseline; gap: 8px; }
  .cohort h2 small { color: var(--muted); font-weight: 400; font-size: 13px; }
  .sets { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 10px; }
  a.set {
    display: block; padding: 12px 14px; border-radius: 10px; border: 1px solid var(--line); background: var(--bg);
    color: inherit; text-decoration: none; transition: border-color .15s, transform .15s;
  }
  a.set:hover { border-color: var(--accent); transform: translateY(-1px); }
  .set .top { display: flex; align-items: baseline; justify-content: space-between; gap: 8px; }
  .set b { font-size: 18px; letter-spacing: .3px; }
  .set .n { color: var(--muted); font-size: 13px; white-space: nowrap; }
  .set .what { color: var(--muted); font-size: 12px; margin: 2px 0 10px; }
  .bar { height: 5px; border-radius: 99px; background: var(--line); overflow: hidden; }
  .bar i { display: block; height: 100%; width: 0; background: var(--ok); }
  .prog { margin-top: 4px; font-size: 12px; color: var(--muted); }
  .missing { padding: 12px 14px; border-radius: 10px; border: 1px dashed var(--line); color: var(--muted); font-size: 13px; }
  .tools { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 10px; margin: 0 0 18px; }
  a.tool { display: block; padding: 12px 14px; border-radius: 10px; border: 1px solid var(--accent); background: var(--panel); color: inherit; text-decoration: none; }
  a.tool b { font-size: 16px; } a.tool span { display: block; color: var(--muted); font-size: 12.5px; margin-top: 2px; }
  .foot { margin-top: 20px; color: var(--muted); font-size: 12.5px; }
</style>
</head>
<body>
<div class="wrap">
  <a class="back" href="../index.html">← Lecture viewer</a>
  <h1><span>⚗</span> ข้อสอบเก่า Endocrine</h1>
  <p class="lead">เลือกรุ่นและประเภทข้อสอบ · ความคืบหน้าเก็บไว้ในเครื่องนี้ (แยกแต่ละเครื่อง)</p>
__TOOLS__
__COHORTS__
  <p class="foot">กดชุดไหนจะเปิดหน้าทำข้อสอบ มีแท็บ ทำข้อสอบ / Guidereader / สรุปผล · ในหน้าข้อสอบกด “← รวมข้อสอบ” เพื่อกลับมาหน้านี้</p>
</div>
<script>
  // Show how far each set has been answered on this device.
  document.querySelectorAll('a.set[data-set]').forEach(function (a) {
    var s = null;
    try { s = JSON.parse(localStorage.getItem('cvsquiz:' + a.dataset.set)); } catch (e) {}
    var total = +a.dataset.total, done = 0;
    if (s && s.answers) done = Math.min(total, Object.keys(s.answers).length);
    a.querySelector('.bar i').style.width = (total ? done / total * 100 : 0) + '%';
    a.querySelector('.prog').textContent = done ? ('ทำแล้ว ' + done + ' / ' + total) : 'ยังไม่ได้เริ่ม';
  });
</script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="Output/data")
    ap.add_argument("--quiz-dir", default="Output/quiz", help="folder holding quiz_<set_id>.html; the hub is written here as index.html")
    a = ap.parse_args()

    sets = {}
    for p in sorted(glob.glob(os.path.join(a.data, "exam_*.json"))):
        with open(p, encoding="utf-8") as f:
            exam = json.load(f)
        meta = exam.get("meta", {})
        sid = meta.get("set_id") or os.path.basename(p)[5:-5]
        if not os.path.exists(os.path.join(a.quiz_dir, "quiz_%s.html" % sid)):
            print("skip (no quiz built):", sid)
            continue
        cohort = str(meta.get("year") or sid.split("_")[0])
        sets.setdefault(cohort, {})[meta.get("type", sid.split("_")[-1])] = (sid, len(exam.get("questions", [])))

    blocks = []
    for cohort in sorted(sets, key=lambda c: -int(c) if c.isdigit() else 0):
        cards, total = [], 0
        for key, label, what in TYPES:
            if key not in sets[cohort]:
                cards.append('      <div class="missing">%s — ยังไม่มี</div>' % label)
                continue
            sid, n = sets[cohort][key]
            total += n
            cards.append(
                '      <a class="set" href="quiz_%s.html" data-set="%s" data-total="%d">'
                '<div class="top"><b>%s</b><span class="n">%d ข้อ</span></div>'
                '<div class="what">%s</div><div class="bar"><i></i></div><div class="prog"></div></a>'
                % (html.escape(sid), html.escape(sid), n, label, n, html.escape(what)))
        blocks.append('  <section class="cohort">\n    <h2>รุ่น %s <small>%d ข้อ</small></h2>\n    <div class="sets">\n%s\n    </div>\n  </section>'
                      % (html.escape(cohort), total, "\n".join(cards)))

    out = os.path.join(a.quiz_dir, "index.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        tools = ""
        if os.path.exists(os.path.join(a.quiz_dir, "map_MCQ.html")):  # mechanism map + what-if (build_map.py)
            tools = ('  <div class="tools">\n'
                     '    <a class="tool" href="map_MCQ.html"><b>🧭 Linkbook · MCQ</b><span>ต่อความรู้ข้าม Lecture (ลิงก์หน้า PDF) + chain + ข้อสอบที่ใช้</span></a>\n'
                     + ('    <a class="tool" href="map_KF.html"><b>🧭 Linkbook · KF</b><span>chain สำหรับเขียนตอบ KF</span></a>\n'
                        if os.path.exists(os.path.join(a.quiz_dir, "map_KF.html")) else '')
                     + '    <a class="tool" href="whatif.html"><b>❓ What if</b><span>โจทย์แนวเดิมเปลี่ยนคำ → ควรตอบอะไร</span></a>\n  </div>')
        f.write(PAGE.replace("__TOOLS__", tools).replace("__COHORTS__", "\n".join(blocks)))
    print("built", out, "(%d cohorts)" % len(blocks))


if __name__ == "__main__":
    main()
