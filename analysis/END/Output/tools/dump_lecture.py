"""Print a lecture's cached pages compactly: '## NNN [IMG]' + collapsed text (cap chars). Usage: dump_lecture.py ID [cap] [from] [to]"""
import json, sys, re
sys.stdout.reconfigure(encoding="utf-8")
lid = sys.argv[1]; cap = int(sys.argv[2]) if len(sys.argv) > 2 else 700
a = int(sys.argv[3]) if len(sys.argv) > 3 else 1; b = int(sys.argv[4]) if len(sys.argv) > 4 else 9999
idx = json.load(open(f"raw/lectures/{lid}/_index.json", encoding="utf-8"))
for p in idx["pages"]:
    if not a <= p["page"] <= b: continue
    t = re.sub(r"\s+", " ", open(f"raw/lectures/{lid}/p{p['page']:03d}.txt", encoding="utf-8").read()).strip()
    print(f"## {p['page']:03d}{' [IMG]' if p['image'] else ''} {t[:cap]}")
