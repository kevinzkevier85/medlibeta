"""Parse raw MCQ text (from extract_exam.py) into a draft question list.

  python Output/tools/parse_mcq.py MCQ_52_A  -> Output/raw/exams/MCQ_52_A/_parsed.json + report

Detects: question number "N." at line start, options "A." .. "E.", answer = option line tagged [ANS]
(if several, the one whose line has the largest overlap is unknown -> all listed, flagged),
notes = [NOTE] lines following the question. This is a draft: human/Claude review fills gaps.
"""
import glob, json, os, re, sys

sys.stdout.reconfigure(encoding="utf-8")
Q_RE = re.compile(r"^(?:\[ANS\] |\[NOTE\] )*(\d{1,3})(?:\s*-\s*(\d{1,3}))?\s*[\.\)](?!\d)\s*(.*)")
O_RE = re.compile(r"^((?:\[ANS\] |\[NOTE\] )*)\(?([A-Ea-e])\s*[\.\)]\s*(.*)")


def parse(slug):
    d = os.path.join("Output/raw/exams", slug)
    lines = []
    for f in sorted(glob.glob(os.path.join(d, "p*.txt"))):
        pg = int(os.path.basename(f)[1:4])
        for l in open(f, encoding="utf-8").read().splitlines():
            lines.append((pg, l.strip()))
    qs, cur, expect = [], None, 1
    for pg, l in lines:
        if not l or re.match(r"^(VICHAKARN|-?Vichakarn|BY VICHAKARN)", l, re.I):
            continue
        m = Q_RE.match(l)
        if m and int(m.group(1)) == 1 and expect > 1 and not any(q["options"] for q in qs):
            qs, expect = [], 1  # numbered exam instructions came first; restart at the real Q1
        if m and expect <= int(m.group(1)) <= expect + 3:
            n0 = int(m.group(1)); n1 = int(m.group(2)) if m.group(2) else n0
            for k in range(expect, n0):  # numbers skipped in the recall = blank questions
                qs.append({"n": k, "page": pg, "stem": "", "options": [], "ans": [], "notes": []})
            for k in range(n0, n1):      # "51-53." range of blanks
                qs.append({"n": k, "page": pg, "stem": "", "options": [], "ans": [], "notes": []})
            cur = {"n": n1, "page": pg, "stem": m.group(3), "options": [], "ans": [], "notes": []}
            qs.append(cur)
            expect = n1 + 1
            continue
        if cur is None:
            continue
        o = O_RE.match(l)
        if o and (not cur["options"] or ord(o.group(2).upper()) == ord(cur["options"][-1]["key"]) + 1 or o.group(2).upper() == "A"):
            key = o.group(2).upper()
            txt = o.group(3)
            note = ""
            if "[ANS]" in o.group(1):
                cur["ans"].append(key)
            cur["options"].append({"key": key, "text": txt})
            continue
        if l.startswith("[NOTE]") or "[NOTE]" in l[:14]:
            cur["notes"].append(re.sub(r"\[(ANS|NOTE)\] ", "", l))
        elif "[ANS]" in l and cur["options"]:
            # continuation of option text on next line
            cur["options"][-1]["text"] += " " + l.replace("[ANS] ", "")
        elif cur["options"]:
            # text after options = trailing note in black, or wrapped option
            cur["options"][-1]["text"] += " " + l
        else:
            cur["stem"] += " " + l.replace("[ANS] ", "")
    out = os.path.join(d, "_parsed.json")
    json.dump(qs, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    bad = [q["n"] for q in qs if len(q["ans"]) != 1]
    few = [q["n"] for q in qs if len(q["options"]) < 4]
    print(f"{slug}: {len(qs)} questions | answer!=1: {bad} | <4 options: {few}")
    return qs


if __name__ == "__main__":
    for s in sys.argv[1:]:
        parse(s)
