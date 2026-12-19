#!/usr/bin/env python3
"""Insert the shared visitor-feedback assets (and hub cards) on the assigned pages.

Course pages get the stylesheet and script; sp-feedback.js then adds a collapsed
strip at the end of each unit and a trigger in the Course contents panel.
Hub pages also get an open card near the bottom of main.

Idempotent. Safe to re-run after a page rebuild.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
VER = '20261219b'
COURSES = [
    'Calculus_I.html',
    'Calculus_II.html',
    'Calculus_III.html',
    'Engineering_Graphics_CAD.html',
    'General_Chemistry_I.html',
    'Intro_to_Aerospace_Engineering.html',
    'Intro_to_Programming.html',
    'Physics_I.html',
]
HUBS = [
    'index.html',
    'Solutions.html',
    'Topics.html',
    'Learn.html',
    'Undergraduate_Studies.html',
    'Future_Programs.html',
]
HUB_CARD = (
    '<!-- SPFB-HUB:START -->'
    '<div class="sp-fb-hub" data-sp-feedback="hub" data-unit="hub" data-pagefind-ignore="all"></div>'
    '<!-- SPFB-HUB:END -->'
)


def path(lang, page):
    return page if lang == 'en' else f'{lang}/{page}'


def assets(pre, course):
    css = f'<link rel="stylesheet" href="{pre}assets/sp-feedback.css?v={VER}">'
    js = f'<script src="{pre}assets/sp-feedback.js?v={VER}" defer></script>'
    body_hook = ' data-sp-feedback="course"' if course else ''
    return css, js, body_hook


def upsert_assets(s, pre, course):
    css, js, body_hook = assets(pre, course)
    block_head = f'<!-- SPFB:START -->{css}<!-- SPFB:END -->'
    block_js = f'<!-- SPFB-JS:START -->{js}<!-- SPFB-JS:END -->'
    if '<!-- SPFB:START -->' in s:
        s = re.sub(r'<!-- SPFB:START -->.*?<!-- SPFB:END -->', block_head, s, count=1, flags=re.S)
    else:
        s = s.replace('</head>', block_head + '</head>', 1)
    if '<!-- SPFB-JS:START -->' in s:
        s = re.sub(r'<!-- SPFB-JS:START -->.*?<!-- SPFB-JS:END -->', block_js, s, count=1, flags=re.S)
    else:
        s = s.replace('</body>', block_js + '</body>', 1)
    if course and 'data-sp-feedback="course"' not in s:
        s, n = re.subn(r'<body\b([^>]*)>', lambda m: '<body' + m.group(1) + body_hook + '>', s, count=1)
        if n != 1:
            raise SystemExit('body tag missing')
    return s


def upsert_hub(s):
    if '<!-- SPFB-HUB:START -->' in s:
        return re.sub(r'<!-- SPFB-HUB:START -->.*?<!-- SPFB-HUB:END -->', HUB_CARD, s, count=1, flags=re.S)
    if '</main>' not in s:
        raise SystemExit('no </main>')
    return s.replace('</main>', HUB_CARD + '</main>', 1)


def main():
    n = 0
    for lang in LANGS:
        pre = '' if lang == 'en' else '../'
        for page in COURSES:
            p = path(lang, page)
            src = open(p, encoding='utf-8').read()
            out = upsert_assets(src, pre, True)
            if out != src:
                open(p, 'w', encoding='utf-8').write(out)
                n += 1
        for page in HUBS:
            p = path(lang, page)
            src = open(p, encoding='utf-8').read()
            out = upsert_hub(upsert_assets(src, pre, False))
            if out != src:
                open(p, 'w', encoding='utf-8').write(out)
                n += 1
    print(f'updated {n} pages')


if __name__ == '__main__':
    main()
