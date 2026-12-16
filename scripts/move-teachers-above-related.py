#!/usr/bin/env python3
"""Move the For Teachers block above Want to go deeper / Related Solutions.

Idempotent. Only pages that have both <!-- TEACHER:START -->…<!-- TEACHER:END -->
and <!-- RELATED:START --> are considered. Pages where Teachers already sits
above Related are left untouched. Section content is not changed: the teacher
block is cut and inserted immediately before Related, including a trailing
newline when one already followed the block.
"""
from __future__ import annotations

import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)

LANGS = ('.', 'ar', 'es', 'fr', 'he', 'it')
START = '<!-- TEACHER:START -->'
END = '<!-- TEACHER:END -->'
REL = '<!-- RELATED:START -->'


def teacher_span(src: str) -> tuple[int, int] | None:
    if src.count(START) != 1 or src.count(END) != 1:
        return None
    t = src.find(START)
    e = src.find(END)
    if t < 0 or e < 0 or e < t:
        return None
    end = e + len(END)
    if end < len(src) and src[end] == '\n':
        end += 1
    return t, end


def move(src: str) -> tuple[str, str]:
    """Return (new_src, status) where status is moved|already|skip|error."""
    if START not in src or REL not in src:
        return src, 'skip'
    if src.count(REL) != 1:
        return src, 'error-multi-related'
    span = teacher_span(src)
    if span is None:
        return src, 'error-teacher-markers'
    t, end = span
    r = src.find(REL)
    if t < r:
        return src, 'already'
    if not (r < t):
        return src, 'error-order'
    blk = src[t:end]
    out = src[:t] + src[end:]
    r2 = out.find(REL)
    if r2 < 0:
        return src, 'error-related-lost'
    out = out[:r2] + blk + out[r2:]
    if out.count(START) != 1 or out.count(END) != 1 or out.count(REL) != 1:
        return src, 'error-markers-after'
    if out.find(START) > out.find(REL):
        return src, 'error-still-after'
    # Integrity: removing the teacher block from both versions must match.
    s1, e1 = teacher_span(out)
    if out[s1:e1] != blk or (src[:t] + src[end:]) != (out[:s1] + out[e1:]):
        return src, 'error-integrity'
    return out, 'moved'


def pages():
    for lang in LANGS:
        for name in sorted(os.listdir(lang)):
            if name.endswith('.html'):
                yield os.path.join(lang, name)


def main():
    apply = '--apply' in sys.argv
    counts = {}
    errors = []
    moved_paths = []
    for path in pages():
        src = open(path, encoding='utf8').read()
        out, status = move(src)
        counts[status] = counts.get(status, 0) + 1
        if status.startswith('error'):
            errors.append((path, status))
        elif status == 'moved':
            moved_paths.append(path)
            if apply:
                open(path, 'w', encoding='utf8', newline='\n').write(out)
    print('apply' if apply else 'dry-run')
    for k in sorted(counts):
        print(f'  {k}: {counts[k]}')
    if errors:
        print('ERRORS:')
        for p, s in errors:
            print(' ', p, s)
        sys.exit(1)
    # per-language moved counts (from paths; in dry-run we already have them)
    by = {}
    for p in moved_paths:
        lang = p.split('/', 1)[0] if '/' in p and not p.startswith('./') else 'en'
        # paths are './X.html' or 'ar/X.html'
        if p.startswith('./') or (os.path.dirname(p) in ('.', '')):
            lang = 'en'
        else:
            lang = p.split('/')[0]
        by[lang] = by.get(lang, 0) + 1
    print('moved by language:', dict(sorted(by.items())))
    print('total moved:', len(moved_paths))


if __name__ == '__main__':
    main()
