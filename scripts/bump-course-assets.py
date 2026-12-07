#!/usr/bin/env python3
"""Give the shared course CSS/JS a new ?v= on named course pages (all six languages).

    python3 scripts/bump-course-assets.py 20261207b Calculus_I.html Physics_I.html

The service worker serves cached assets first, so pages that need newly added CSS rules or JS must ask for a new URL.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ['', 'fr/', 'es/', 'ar/', 'it/', 'he/']
PAT = re.compile(r'(assets/(?:courses\.css|mobile-fix\.css|courses\.js)\?v=)[0-9A-Za-z]+')


def main():
    ver, pages = sys.argv[1], sys.argv[2:]
    for page in pages:
        for lang in LANGS:
            f = ROOT / (lang + page)
            if not f.exists():
                continue
            t = f.read_text(encoding='utf-8')
            n, k = PAT.subn(lambda m: m.group(1) + ver, t)
            if n != t:
                f.write_text(n, encoding='utf-8')
            print(lang or 'en/', page, k, 'refs')


if __name__ == '__main__':
    main()
