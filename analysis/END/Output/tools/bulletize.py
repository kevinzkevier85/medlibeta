"""Turn paragraph key_concepts into '• ' bullet lines (keeps 'Trap:' as its own tail) in data/work/<set>_*.json.

  python Output/tools/bulletize.py 52_MCQ 51_MCQ [--dry]

Only touches strings without existing bullets. Splits on sentence ends ('. ' — but not after e.g./i.e./vs./a single
capital such as 'S. aureus') and '; ', and expands 'Head: a = x, b = y, c = z' (>= 3 items) into one bullet per item.
Numbered '(1) (2)' texts are left alone (the template already renders them as a list).
"""
import glob, json, re, sys

sys.stdout.reconfigure(encoding="utf-8")
TRAP = re.compile(r"\s*(Classic trap|Trap)\s*:\s*", re.I)
SENT = re.compile(r"(?<!\be\.g)(?<!\bi\.e)(?<!\bvs)(?<!\b[A-Z])\.\s+(?=[A-Za-z(฀-๿\d])|;\s+")
ITEM = re.compile(r",\s+(?=[^,]{1,60}(?:=|→))")


def bullets(s):
    if "\n•" in s or s.startswith("•"):
        return s
    m = TRAP.search(s)
    trap = ""
    if m:
        trap, s = s[m.end():].strip(), s[:m.start()]
    tail = f"\nTrap: {trap}" if trap else ""
    if len(re.findall(r"\(\d\)", s)) >= 2:
        return s.strip() + tail
    out = []
    for p in (x.strip() for x in SENT.split(s)):
        if not p:
            continue
        m = re.match(r"^(.{0,160}?):\s+(.+)$", p)
        items = ITEM.split(m.group(2)) if m else []
        if m and len(items) >= 3 and all(("=" in i or "→" in i) for i in items):
            out.append(m.group(1).strip() + ":")
            out += [i.strip() for i in items]
        else:
            out.append(p)
    if len(out) < 2:
        return s.strip() + tail
    return "\n".join("• " + p.rstrip(".") for p in out) + tail


if __name__ == "__main__":
    dry = "--dry" in sys.argv
    for st in [a for a in sys.argv[1:] if not a.startswith("--")]:
        for f in sorted(glob.glob(f"Output/data/work/{st}_*.json")):
            L = json.load(open(f, encoding="utf-8"))
            n = 0
            for e in L:
                if e.get("key_concept"):
                    new = bullets(e["key_concept"])
                    if new != e["key_concept"]:
                        n += 1
                        if dry and n <= 3:
                            print(f"--- {st} #{e['n']}\n{new}\n")
                        e["key_concept"] = new
            if not dry:
                json.dump(L, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print(f, "changed", n)
