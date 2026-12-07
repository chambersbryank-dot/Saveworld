#!/usr/bin/env python3
"""Move each formula stick's equation from page text into a data-eq attribute painted by CSS (assets/courses.css).

    python3 scripts/stick-text-css.py Intro_to_Aerospace_Engineering.html Calculus_I.html ...   (all six languages)

The sticks are faint, decorative watermarks; their accessible name is the link's aria-label, so screen readers hear the
equation and its title once, and axe no longer scores the deliberately faint text as body text.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ['', 'fr/', 'es/', 'ar/', 'it/', 'he/']
PAT = re.compile(r'(<a class="sp-stick-link"[^>]*>)<span aria-hidden="true">(.*?)</span>(</a>)', re.S)


def main():
    for page in sys.argv[1:]:
        for lang in LANGS:
            f = ROOT / (lang + page)
            if not f.exists():
                continue
            t = f.read_text(encoding='utf-8')
            n, k = PAT.subn(lambda m: m.group(1) + '<span aria-hidden="true" data-eq="' + html.escape(html.unescape(m.group(2))) + '"></span>' + m.group(3), t)
            if k:
                f.write_text(n, encoding='utf-8')
            print(lang or 'en/', page, k, 'sticks')


if __name__ == '__main__':
    main()
