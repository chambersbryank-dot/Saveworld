#!/usr/bin/env python3
"""Move a course's pre-rendered KaTeX out of its six pages into one shared JSON file (Lighthouse mobile, Dec 13).

tplus.lazy_katex already parks every formula in <template class="crs-kx"> until its section opens, but the markup
still ships in the HTML: on Physics I that is 74 formulas and about 320 KB of each 840 KB page. The formulas are the
same in all six languages, so they go once into assets/courses/kx/<Page>.<hash>.json. Each template keeps only its
index (<template class="crs-kx" data-kx="N"></template>), and <meta name="crs-kx"> in <head> points at the file.
assets/courses.js fetches the file after load (or the moment a section opens) and fills the templates as before.
The plain-text line under each formula (p.crs-eqtext) stays in the page, so nothing is lost without scripts.

Usage: python3 scripts/kx_external.py Physics_I [Calculus_III ...]   (tplus.py calls externalize() itself)
Only formulas inside templates move; templates that are already external are left alone.
"""
import glob, hashlib, json, os, re, sys

LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
T_RE = re.compile(r'<template class="crs-kx">(.*?)</template>', re.S)
META_RE = re.compile(r'<meta name="crs-kx" content="[^"]*">')


def externalize(pages, page):
    """pages: {lang: html} for one course page name like 'Physics_I.html'. Returns new pages; writes the JSON."""
    if not any(T_RE.search(s) for s in pages.values()):
        return pages
    uniq, idx = [], {}
    for lang in LANGS:
        for inner in T_RE.findall(pages.get(lang, '')):
            if inner not in idx:
                idx[inner] = len(uniq)
                uniq.append(inner)
    data = json.dumps(uniq, ensure_ascii=False, separators=(',', ':'))
    h = hashlib.sha1(data.encode()).hexdigest()[:10]
    stem = page[:-5]
    os.makedirs('assets/courses/kx', exist_ok=True)
    for old in glob.glob(f'assets/courses/kx/{stem}.*.json'):
        os.remove(old)
    with open(f'assets/courses/kx/{stem}.{h}.json', 'w', encoding='utf8') as f:
        f.write(data)
    out = {}
    for lang, s in pages.items():
        s = T_RE.sub(lambda m: f'<template class="crs-kx" data-kx="{idx[m.group(1)]}"></template>', s)
        pre = '' if lang == 'en' else '../'
        meta = f'<meta name="crs-kx" content="{pre}assets/courses/kx/{stem}.{h}.json">'
        s = META_RE.sub(meta, s) if META_RE.search(s) else s.replace('</head>', meta + '</head>', 1)
        out[lang] = s
    return out


if __name__ == '__main__':
    for name in sys.argv[1:]:
        page = name if name.endswith('.html') else name + '.html'
        paths = {l: (page if l == 'en' else f'{l}/{page}') for l in LANGS}
        pages = {l: open(p, encoding='utf8').read() for l, p in paths.items()}
        new = externalize(pages, page)
        for l, p in paths.items():
            if new[l] != pages[l]:
                open(p, 'w', encoding='utf8').write(new[l])
        print(page, 'before', sum(map(len, pages.values())), 'after', sum(map(len, new.values())))
