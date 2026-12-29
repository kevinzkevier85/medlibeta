"""Phase 3 helper (END: no full lecture index): rank candidate lecture pages per question by
TF-IDF overlap between the question (stem + answer + key terms) and the raw page text.

Usage:
  python Output/tools/find_pages.py --set 52_MCQ [--from 1 --to 30]   # from data/work/<set>_*.json + raw parsed
  python Output/tools/find_pages.py --q "11 beta hydroxylase DOC hypertension" [--lec L06,CC2]
Prints the top pages as  LEC pPAGE score | slide head
"""
import argparse, glob, json, math, os, re, sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
RAW = "Output/raw/lectures"
STOP = set("""the of and in to a an with on for by from is are as at or vs not no which following most
what this that patient years year old presents shows his her be was were has have can will may due than
into who whose most likely best increased decreased increase decrease effect cause level levels""".split())


def toks(t):
    return [w for w in re.findall(r"[a-z0-9αβγ]+(?:-[a-z0-9]+)?", t.lower()) if len(w) > 2 and w not in STOP]


def load_pages():
    pages = []
    for d in sorted(glob.glob(os.path.join(RAW, "*"))):
        idx = json.load(open(os.path.join(d, "_index.json"), encoding="utf-8"))
        heads = {p["page"]: p["head"] for p in idx["pages"]}
        for f in sorted(glob.glob(os.path.join(d, "p*.txt"))):
            n = int(os.path.basename(f)[1:4])
            pages.append((idx["id"], n, heads.get(n, ""), Counter(toks(open(f, encoding="utf-8").read()))))
    return pages


def rank(pages, df, query, lecs=None, top=6):
    q = Counter(toks(query)); N = len(pages); out = []
    for lid, n, head, tf in pages:
        if lecs and lid not in lecs:
            continue
        s = sum(min(tf[w], 3) * math.log(N / (1 + df[w])) * qc for w, qc in q.items() if w in tf)
        if s > 0:
            out.append((s, lid, n, head))
    out.sort(reverse=True)
    return out[:top]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set"); ap.add_argument("--q"); ap.add_argument("--lec", default="")
    ap.add_argument("--from", dest="a", type=int, default=0); ap.add_argument("--to", dest="b", type=int, default=9999)
    ap.add_argument("--top", type=int, default=5)
    a = ap.parse_args()
    pages = load_pages()
    df = Counter(w for *_, tf in pages for w in tf)
    lecs = set(a.lec.split(",")) if a.lec else None
    if a.q:
        for s, lid, n, h in rank(pages, df, a.q, lecs, a.top):
            print(f"  {lid} p{n} {s:.0f} | {h[:70]}")
        return
    work = {}
    for f in sorted(glob.glob(f"Output/data/work/{a.set}_*.json")):
        for x in json.load(open(f, encoding="utf-8")):
            work[x["n"]] = x
    for n, x in sorted(work.items()):
        if not a.a <= n <= a.b:
            continue
        t = x.get("tags", {})
        query = " ".join([t.get("topic", "")] * 3 + [x.get("search", ""), x.get("explanation", "")])
        L = set(t.get("lecture_guess") or []) or lecs
        print(f"#{n} [{','.join(sorted(L or []))}] {t.get('topic','')}")
        for s, lid, pg, h in rank(pages, df, query, L, a.top):
            print(f"   {lid} p{pg} {s:.0f} | {h[:60]}")


if __name__ == "__main__":
    main()
