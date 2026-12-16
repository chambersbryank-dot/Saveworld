#!/usr/bin/env python3
"""Rewrite the plain-text equation lines (.crs-eqtext) of named course pages from each equation's own TeX.

    python3 scripts/fix-eqtext.py Calculus_I.html Physics_I.html ...   (all six languages)
"""
import html
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('tex_plain', ROOT / 'scripts/tex-plain.py')
TP = importlib.util.module_from_spec(spec)
spec.loader.exec_module(TP)
LANGS = ['', 'fr/', 'es/', 'ar/', 'it/', 'he/']
FIG = re.compile(r'<figure class="crs-eq">.*?</figure>', re.S)
TXT = re.compile(r'(<p class="crs-eqtext"[^>]*>).*?(</p>)', re.S)
ANN = re.compile(r'<annotation encoding="application/x-tex">(.*?)</annotation>', re.S)


def fix(figure):
    a = ANN.search(figure)
    if not a:
        return figure
    plain = html.escape(TP.tex_plain(html.unescape(a.group(1))), quote=False)
    return TXT.sub(lambda m: m.group(1) + plain + m.group(2), figure, count=1)


def main():
    for page in sys.argv[1:]:
        for lang in LANGS:
            f = ROOT / (lang + page)
            if not f.exists():
                continue
            t = f.read_text(encoding='utf-8')
            n = FIG.sub(lambda m: fix(m.group(0)), t)
            if n != t:
                f.write_text(n, encoding='utf-8')
            print(lang or 'en/', page, 'changed' if n != t else 'same')


if __name__ == '__main__':
    main()
