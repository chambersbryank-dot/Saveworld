#!/usr/bin/env python3
"""AERO 101 (Intro_to_Aerospace_Engineering) Additional Studies toolkit and Solving Guide card (Dec 14 2026).

AERO 101 is the original course shell, so it is not rebuilt with scripts/tplus.py: this script only adds, to the six
pages as they are, the same two course-level blocks Template+ gives the other courses:
  - the Additional Studies toolkit (panels from scripts/courses/aero101_plus/toolkit.py), placed before the course
    tools bar (<!-- OCW:START -->), rendered with tplus.Course.toolkit so the markup matches Calculus II and the rest;
  - the Solving Guide card in Readings, once scripts/courses/aero101_plus/guide_urls.json exists (written by the
    "Build a course Solving Guide" workflow after it uploads the PDFs to R2).
Units, quizzes, films and everything else on the page stay untouched. Idempotent: both blocks sit between
<!-- AERO101-TK:START/END --> and <!-- AERO101-GUIDE:START/END --> markers and are replaced on every run.

    python3 scripts/aero101-toolkit.py            write the six pages (formulas need KaTeX 0.18: run after `npm ci`)
    python3 scripts/aero101-toolkit.py --check    build in memory and print counts only
Formulas are rendered at build time with the repo's KaTeX (package-lock: 0.18.2) through scripts/katex-render.cjs.
"""
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'courses'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
os.environ.setdefault('NODE_PATH', os.path.join(ROOT, 'node_modules'))

_spec = importlib.util.spec_from_file_location('tplus', os.path.join(ROOT, 'scripts', 'tplus.py'))
TP = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(TP)
TP.NODE_PATH = os.environ['NODE_PATH']

from aero101_plus.course import CFG  # noqa: E402
from aero101_plus.toolkit import PANELS  # noqa: E402

PAGE = 'Intro_to_Aerospace_Engineering.html'
LANGS = TP.LANGS
TK = ('<!-- AERO101-TK:START -->', '<!-- AERO101-TK:END -->')
GD = ('<!-- AERO101-GUIDE:START -->', '<!-- AERO101-GUIDE:END -->')
GUIDE_URLS = os.path.join(ROOT, 'scripts', 'courses', 'aero101_plus', 'guide_urls.json')


def path(lang):
    return PAGE if lang == 'en' else f'{lang}/{PAGE}'


def labels(s):
    """The page's own words for the toolkit's headings and buttons (same sources as tplus.Course.labels)."""
    i = s.index('<section class="crs-unit" id="u1"')
    u = s[i:s.index('</section></details>', i)]
    w = TP.elem(u, u.index('<div class="crs-card crs-worked">'))
    pr = u[u.index('<ol class="crs-prac">'):]
    return {
        'worked': re.search(r'<h3>([^<]*)</h3><div class="crs-card crs-worked">', u).group(1),
        'steps': re.search(r'<summary class="btn">(.*?)</summary>', w).group(1),
        'ans': re.search(r'<p class="crs-ans"><strong>(.*?)</strong>', w).group(1),
        'show': re.search(r'<summary class="btn">(.*?)</summary>', pr).group(1),
        'prac': re.search(r'<h3>([^<]*)</h3><p>[^<]*</p><ol class="crs-prac">', u).group(1),
        'work': re.search(r'<h3>[^<]*</h3><p>([^<]*)</p><ol class="crs-prac">', u).group(1),
        'back': re.search(r'<a class="sol-top-a" href="#top">(.*?)</a>', s).group(1),
    }


def strip(s, marks):
    a, b = marks
    i = s.find(a)
    if i < 0:
        return s
    return s[:i] + s[s.index(b, i) + len(b):]


def course():
    c = TP.Course.__new__(TP.Course)
    c.cid, c.CFG, c.PANELS, c.page = 'aero101', dict(CFG), PANELS, PAGE
    if os.path.exists(GUIDE_URLS):
        c.CFG['guide'] = dict(CFG['guide'], urls=json.load(open(GUIDE_URLS, encoding='utf8')))
    return c


def build(lang, c):
    s = open(path(lang), encoding='utf8').read()
    s = strip(strip(s, TK), GD)
    H = labels(s)
    tk = c.toolkit(lang, H).replace('data-stick="calc"', 'data-stick="aero"', 1)  # aero formula field, as on the rest of AERO 101
    assert s.count('<!-- OCW:START -->') == 1
    s = s.replace('<!-- OCW:START -->', TK[0] + tk + TK[1] + '<!-- OCW:START -->', 1)
    card = c.guide_card(lang)
    if card:
        i = s.index('<section id="readings">')
        cb = s.index('<div class="crs-book">', i)
        assert cb < s.index('</section>', i)
        k = TP.elem(s, cb)
        k = cb + len(k)
        s = s[:k] + GD[0] + card + GD[1] + s[k:]
    return s


def main():
    check = '--check' in sys.argv
    c = course()
    pages = {lang: build(lang, c) for lang in LANGS}
    pages = TP.render_tex(pages)
    for lang, s in pages.items():
        assert '\x01EQ' not in s
        n = s.count('class="crs-deeper crs-tk"')
        print(lang, 'panels', n, 'guide card', 'id="solving-guide"' in s, 'bytes', len(s.encode()))
        if not check:
            open(path(lang), 'w', encoding='utf8').write(s)


if __name__ == '__main__':
    main()
