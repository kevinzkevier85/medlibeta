"""Turn local links (lecture-toc/<file>.pdf#page=N) into MedLib website links that open the same slide.

The PDFs are not kept here (they live on Google Drive), so every generated page links to the website.
lecture-toc copies had contents pages in front; _offsets.json says how many, so N - offset = real page.
"""
import html, json, os, re
from urllib.parse import unquote

SITE = "https://medlibeta.pages.dev/"
_GI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
_read = lambda *p: json.load(open(os.path.join(_GI, *p), encoding="utf-8"))
OFFSETS = _read("lecture-toc", "_offsets.json")
IDS = {f: k for k, f in _read("mcq_lecture_map.json")["files"].items()}
IDS.setdefault("L2_Histology of GI_2569.pdf", "L2")   # L2 has no MCQ, so it is not in the map


def site(page):
    def link(m):
        f = unquote(html.unescape(m[1]))
        n = int(m[2]) - OFFSETS.get(f, 0) if m[2] else 1
        return f"{SITE}#/lec/GI/{IDS[f]}/{max(1, n)}"
    return re.sub(r"lecture-toc/([^'\"<>]+?\.pdf)(?:#page=(\d+))?(?=['\"])", link, page)
