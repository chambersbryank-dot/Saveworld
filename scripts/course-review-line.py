#!/usr/bin/env python3
"""Add the ongoing-review line to the authorship block of every course page (six languages).

The wording lives in scripts/courses/aero101_review.py (T[lang]['ongoing']), which box() also uses, so a
course rebuild keeps it. Idempotent. Never touches a review date: only the founders set those.
Usage: python3 scripts/course-review-line.py [--check]
"""
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from courses import aero101_review as AR  # noqa: E402

os.chdir(ROOT)
BLOCK = re.compile(r'(<section class="crs-review" id="authorship"[^>]*>.*?)(</section>)', re.S)
OLD = re.compile(r'<p class="crs-meta crs-ongoing">.*?</p>', re.S)


def main():
    check = '--check' in sys.argv
    with open('scripts/courses/years.json', encoding='utf-8') as f:
        pages = [p for y in json.load(f)['years'] for p in y['pages']]
    stale = 0
    for page in pages:
        for lang in AR.T:
            path = page if lang == 'en' else f'{lang}/{page}'
            with open(path, encoding='utf-8', newline='') as f:
                src = f.read()
            if len(BLOCK.findall(src)) != 1:
                raise SystemExit(f'{path}: expected one authorship block')
            out = BLOCK.sub(lambda m: OLD.sub('', m.group(1)) + AR.ongoing(lang) + m.group(2), src)
            if out != src:
                stale += 1
                if not check:
                    with open(path, 'w', encoding='utf-8', newline='') as f:
                        f.write(out)
    print(f'{len(pages)} courses x {len(AR.T)} languages; {stale} page(s) {"out of date" if check else "updated"}')
    if check and stale:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
