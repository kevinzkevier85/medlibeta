#!/usr/bin/env python3
"""
analyze.py — build END_analysis.json + END_analysis.md from tagged exam JSON files.

Usage (run from the CVS folder):
    python Output/tools/analyze.py --data Output/data --out Output/analysis --recent 3 --coverage 0.8

Inputs
  <data>/lectures.json          lecture page index (Phase 1)
  <data>/exam_*.json            tagged exams (Phase 2-3), each question has refs[{lecture, pages:[a,b]}]
  <data>/tos.json  (optional)   Table of Spec blueprint
Outputs
  <out>/END_analysis.json       machine-readable (feeds build_quiz.py → guidereader)
  <out>/END_analysis.md         human-readable summary
"""
import argparse, glob, json, os
from collections import defaultdict, Counter
from datetime import date

def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def pr(pg):
    return str(pg[0]) if pg[0] == pg[1] else "%d–%d" % (pg[0], pg[1])

def year_weights(years_all, recent):
    """Newest recent year = 1.0, then -0.25 per year (floor 0.5). Older years = 0.2."""
    ys = sorted(years_all)
    rec = ys[-recent:]
    w = {}
    for i, y in enumerate(reversed(rec)):
        w[y] = max(0.5, 1.0 - 0.25 * i)
    for y in ys:
        w.setdefault(y, 0.2)
    return rec, w

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="Output/data")
    ap.add_argument("--out", default="Output/analysis")
    ap.add_argument("--recent", type=int, default=3, help="number of most recent years treated as 'recent'")
    ap.add_argument("--coverage", type=float, default=0.8, help="target coverage for minimum reading set")
    ap.add_argument("--gap", type=int, default=1, help="merge cited pages whose distance <= gap into one window (1 = contiguous pages only)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    lec_doc = load(os.path.join(a.data, "lectures.json"))
    lectures = {L["lecture_id"]: L for L in lec_doc.get("lectures", [])}
    tos_path = os.path.join(a.data, "tos.json")
    tos = load(tos_path) if os.path.exists(tos_path) else None

    # ---- collect items ----
    items = []  # {id, year, type, refs}
    for p in sorted(glob.glob(os.path.join(a.data, "exam_*.json"))):
        ex = load(p)
        m = ex.get("meta", {})
        for q in ex.get("questions", []):
            items.append({"id": q["id"], "year": int(m.get("year")), "type": q.get("type", m.get("type")),
                          "refs": q.get("refs", []), "set_id": m.get("set_id")})
    if not items:
        raise SystemExit("no exam_*.json found in " + a.data)

    years_all = sorted({i["year"] for i in items})
    recent, W = year_weights(years_all, a.recent)
    by_id = {i["id"]: i for i in items}

    # ---- page -> items per lecture ----
    page_items = defaultdict(lambda: defaultdict(set))  # lec -> page -> {item ids}
    untagged = []
    for it in items:
        if not it["refs"]:
            untagged.append(it["id"])
        for r in it["refs"]:
            pg = r.get("pages") or []
            if not pg:
                continue
            for p in range(int(pg[0]), int(pg[-1]) + 1):
                page_items[r["lecture"]][p].add(it["id"])

    # ---- windows (hotspots) ----
    def heading_for(lec, pages):
        L = lectures.get(lec, {})
        hs = [pg.get("heading") for pg in L.get("pages", []) if pg.get("page") in pages and pg.get("heading")]
        return Counter(hs).most_common(1)[0][0] if hs else ""

    windows = []
    for lec, pmap in page_items.items():
        ps = sorted(pmap)
        groups, cur = [], [ps[0]]
        for p in ps[1:]:
            if p - cur[-1] <= a.gap:
                cur.append(p)
            else:
                groups.append(cur); cur = [p]
        groups.append(cur)
        for g in groups:
            ids = set().union(*[pmap[p] for p in g])
            yrs = sorted({by_id[i]["year"] for i in ids})
            score = round(sum(W[by_id[i]["year"]] for i in ids), 3)
            rec_years = [y for y in yrs if y in recent]
            windows.append({"lecture": lec, "pages": [g[0], g[-1]], "page_count": g[-1] - g[0] + 1,
                            "topic": heading_for(lec, set(range(g[0], g[-1] + 1))),
                            "years": yrs, "recent_years_hit": rec_years,
                            "item_ids": sorted(ids), "n_items": len(ids),
                            "n_recent_items": sum(1 for i in ids if by_id[i]["year"] in recent),
                            "weighted_score": score})

    # ---- subtopics inside each window: group pages by lecture heading, attach questions + focus ----
    page_info = {lec: {pg.get("page"): pg for pg in L.get("pages", [])} for lec, L in lectures.items()}
    for w in windows:
        info = page_info.get(w["lecture"], {})
        subs, prev = [], None
        for p in range(w["pages"][0], w["pages"][1] + 1):
            pg = info.get(p, {})
            h = pg.get("heading") or prev or ("หน้า %d" % p)
            if subs and subs[-1]["heading"] == h:
                subs[-1]["pages"][1] = p
                if pg.get("summary") and pg["summary"] not in subs[-1]["summaries"]:
                    subs[-1]["summaries"].append(pg["summary"])
            else:
                subs.append({"heading": h, "pages": [p, p], "summaries": [pg["summary"]] if pg.get("summary") else [],
                             "item_ids": [], "years": [], "focus": []})
            prev = h
        for iid in w["item_ids"]:
            it = by_id[iid]
            for r in it["refs"]:
                pg = r.get("pages") or []
                if r["lecture"] != w["lecture"] or not pg:
                    continue
                span = (int(pg[0]), int(pg[-1]))
                ov = [max(0, min(span[1], sb["pages"][1]) - max(span[0], sb["pages"][0]) + 1) for sb in subs]
                if not ov or max(ov) == 0:
                    continue
                # most overlapping pages; tie -> the subtopic the ref covers most completely
                k = max(range(len(subs)), key=lambda j: (ov[j], ov[j] / (subs[j]["pages"][1] - subs[j]["pages"][0] + 1)))
                sb = subs[k]
                if iid not in sb["item_ids"]:
                    sb["item_ids"].append(iid)
                if it["year"] not in sb["years"]:
                    sb["years"].append(it["year"])
                if r.get("focus"):
                    f = next((x for x in sb["focus"] if x["text"] == r["focus"]), None)
                    if f:
                        if it["year"] not in f["years"]:
                            f["years"].append(it["year"])
                    else:
                        sb["focus"].append({"text": r["focus"], "years": [it["year"]]})
        for sb in subs:
            sb["years"].sort(); sb["summary"] = " ".join(sb.pop("summaries"))
            sb["role"] = "core" if sb["item_ids"] else "supporting"
            for f in sb["focus"]:
                f["years"].sort()
        w["subtopics"] = subs

    # ---- tiers ----
    scores = sorted(w["weighted_score"] for w in windows)
    p75 = scores[int(0.75 * (len(scores) - 1))] if scores else 0
    for w in windows:
        nr = len(w["recent_years_hit"])
        if nr >= 2 or (nr >= 1 and w["weighted_score"] >= p75 and w["n_items"] >= 2):
            w["tier"] = 1
        elif nr >= 1:
            w["tier"] = 2
        else:
            w["tier"] = 3
        if w["tier"] == 1:
            w["reason"] = "ออกในปีล่าสุด %d จาก %d ปี รวม %d ข้อ" % (nr, len(recent), w["n_items"])
        elif w["tier"] == 2:
            w["reason"] = "ออกในช่วงปีล่าสุด %d ครั้ง" % nr
        else:
            w["reason"] = "ออกเฉพาะปีเก่า (%s)" % ", ".join(map(str, w["years"]))

    windows.sort(key=lambda w: (w["tier"], -w["weighted_score"], -w["n_items"]))
    for i, w in enumerate(windows, 1):
        w["rank"] = i

    # ---- minimum reading set (greedy set cover over recent items, recency-weighted gain per page) ----
    U = {i["id"] for i in items if i["year"] in recent and i["refs"]}
    covered, chosen = set(), []
    pool = list(windows)
    while U and len(covered) / len(U) < a.coverage and pool:
        best = max(pool, key=lambda w: (sum(W[by_id[i]["year"]] for i in set(w["item_ids"]) & (U - covered)) / w["page_count"], -w["tier"]))
        gain = set(best["item_ids"]) & (U - covered)
        if not gain:
            break
        covered |= gain; chosen.append(best["rank"]); pool.remove(best)
    min_set = {"target": a.coverage, "ranks": chosen,
               "pages_total": sum(w["page_count"] for w in windows if w["rank"] in chosen),
               "coverage": round(len(covered) / len(U), 3) if U else 0, "recent_items": len(U)}
    cum = set()
    for order, rk in enumerate(chosen, 1):
        w = next(x for x in windows if x["rank"] == rk)
        cum |= set(w["item_ids"]) & U
        w["in_minimum_set"] = True
        w["min_set_order"] = order
        w["cumulative_coverage"] = round(len(cum) / len(U), 3) if U else 0

    # ---- lecture summaries ----
    lec_sum = []
    all_lecs = set(lectures) | set(page_items)
    for lec in sorted(all_lecs):
        ids = {i for p in page_items.get(lec, {}).values() for i in p}
        ws = [w for w in windows if w["lecture"] == lec]
        lec_sum.append({"lecture": lec, "title": lectures.get(lec, {}).get("title", ""),
                        "file": lectures.get(lec, {}).get("file", ""),
                        "n_items": len(ids),
                        "n_recent_items": sum(1 for i in ids if by_id[i]["year"] in recent),
                        "by_year": {str(y): sum(1 for i in ids if by_id[i]["year"] == y) for y in years_all},
                        "weighted_score": round(sum(W[by_id[i]["year"]] for i in ids), 3),
                        "best_tier": min([w["tier"] for w in ws], default=None),
                        "hotspot_ranks": [w["rank"] for w in ws]})
    lec_sum.sort(key=lambda x: -x["weighted_score"])

    # ---- gaps vs ToS ----
    gaps = []
    if tos:
        for row in tos.get("blueprint", []):
            lec = row.get("lecture_id")
            if not lec:
                continue
            s = next((x for x in lec_sum if x["lecture"] == lec), None)
            if (row.get("items_planned") or row.get("weight") or 0) and (not s or s["n_recent_items"] == 0):
                gaps.append({"lecture": lec, "topic": row.get("topic", ""), "type": row.get("type", ""),
                             "planned": row.get("items_planned") or row.get("weight"),
                             "note": "อยู่ใน ToS แต่ไม่ออกในช่วงปีล่าสุด"})
    for lec in lectures:
        if lec not in page_items:
            gaps.append({"lecture": lec, "topic": lectures[lec].get("title", ""), "note": "ไม่เคยถูกอ้างอิงในข้อสอบที่มี"})

    out = {"generated_at": date.today().isoformat(), "years_all": years_all, "recent_years": recent,
           "weights": {str(k): v for k, v in W.items()}, "n_items": len(items), "untagged_items": untagged,
           "lectures": lec_sum, "reading_list": windows, "minimum_set": min_set, "gaps": gaps}
    with open(os.path.join(a.out, "END_analysis.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    # ---- markdown ----
    T = {1: "ต้องอ่าน", 2: "ควรอ่าน", 3: "อ่านถ้ามีเวลา"}
    md = ["# END_analysis", "",
          "ข้อสอบทั้งหมด %d ข้อ ปี %s ช่วงปีล่าสุดที่ใช้ให้น้ำหนัก: %s" % (len(items), ", ".join(map(str, years_all)), ", ".join(map(str, recent))), "",
          "## Minimum reading set", "",
          "อ่าน %d หน้า ครอบคลุม %.0f%% ของข้อสอบช่วงปีล่าสุด (%d ข้อ)" % (min_set["pages_total"], min_set["coverage"] * 100, min_set["recent_items"]), "",
          "| # (rank) | Lecture | หน้า | หัวข้อ | ปีที่ออก | ข้อ | ครอบคลุมสะสม |", "|---|---|---|---|---|---|---|"]
    for w in sorted([x for x in windows if x.get("in_minimum_set")], key=lambda x: x["min_set_order"]):
        if True:
            md.append("| %d | %s %s | %s | %s | %s | %d | %.0f%% |" % (w["rank"], w["lecture"], lectures.get(w["lecture"], {}).get("title", ""), pr(w["pages"]), w["topic"], ", ".join(map(str, w["years"])), w["n_items"], w["cumulative_coverage"] * 100))
    md += ["", "## Lecture ranking", "", "| Lecture | ข้อทั้งหมด | ข้อช่วงปีล่าสุด | " + " | ".join(map(str, years_all)) + " | Tier สูงสุด |",
           "|---|---|---|" + "---|" * len(years_all) + "---|"]
    for s in lec_sum:
        md.append("| %s %s | %d | %d | %s | %s |" % (s["lecture"], s["title"], s["n_items"], s["n_recent_items"], " | ".join(str(s["by_year"][str(y)]) for y in years_all), s["best_tier"] or "-"))
    for t in (1, 2, 3):
        rows = [w for w in windows if w["tier"] == t]
        if not rows:
            continue
        md += ["", "## Tier %d %s" % (t, T[t]), "", "| # | Lecture | หน้า | หัวข้อ | ปีที่ออก | ข้อ | เหตุผล |", "|---|---|---|---|---|---|---|"]
        for w in rows:
            md.append("| %d | %s | %s | %s | %s | %d | %s |" % (w["rank"], w["lecture"], pr(w["pages"]), w["topic"], ", ".join(map(str, w["years"])), w["n_items"], w["reason"]))
    md += ["", "## Reading guide ราย Lecture", ""]
    for ls in lec_sum:
        ws = sorted([w for w in windows if w["lecture"] == ls["lecture"]], key=lambda w: w["pages"][0])
        if not ws:
            continue
        md += ["### %s %s" % (ls["lecture"], ls["title"]), "", "| หน้า | หัวข้อ | Tier | ปีที่ออก | ประเด็นที่ออก |", "|---|---|---|---|---|"]
        for w in ws:
            for sb in w["subtopics"]:
                foc = "<br>".join("%s (%s)" % (f["text"], ", ".join(map(str, f["years"]))) for f in sb["focus"]) or ("อ่านประกอบ" if sb["role"] == "supporting" else "")
                md.append("| %s | %s | %d | %s | %s |" % (pr(sb["pages"]), sb["heading"], w["tier"], ", ".join(map(str, sb["years"])) or "-", foc))
        md.append("")
    if gaps:
        md += ["", "## Gaps", ""] + ["- %s %s: %s" % (g["lecture"], g.get("topic", ""), g["note"]) for g in gaps]
    if untagged:
        md += ["", "## ข้อที่ยังไม่ได้ map", "", ", ".join(untagged)]
    with open(os.path.join(a.out, "END_analysis.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print("windows=%d  min_set pages=%d coverage=%.0f%%  untagged=%d" % (len(windows), min_set["pages_total"], min_set["coverage"] * 100, len(untagged)))

if __name__ == "__main__":
    main()
