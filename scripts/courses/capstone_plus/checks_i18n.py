#!/usr/bin/env python3
"""Independent check of the five translated Capstone pages and their 50 banks against the English ones (reads only the finished files).

    python3 scripts/courses/capstone_plus/checks_i18n.py
Same tags in the same order, same numbers in every block, no English line left, right-to-left isolates closed, links that exist,
answers in the same places, workbooks present."""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
P, LANGS = 'Capstone_Design.html', ('fr', 'es', 'ar', 'it', 'he')
bad = 0


def say(*a):
    global bad
    bad += 1
    if bad < 60:
        print('  !', *a)


def main_of(s):
    return s[s.index('<main'):s.index('</main>')]


def clean(s):   # isolates are added in ar and he, language marks around English names too
    s = re.sub(r'<(script|style|template|svg)\b.*?</\1>', '', s, flags=re.S)
    return re.sub(r'</?bdi\b[^>]*>', '', s)


def nums(x):
    x = re.sub(r'<sup class="crs-cite">.*?</sup>', '', x, flags=re.S)
    x = html.unescape(re.sub(r'<[^>]+>', ' ', x)).replace('\u00a0', ' ')
    x = re.sub(r'(?<=\d)[ ,](?=\d{3}(?!\d))', '', x)
    return sorted(re.findall(r'\d+(?:\.\d+)?', x))


def text(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()


BL = re.compile(r'<(h[1-6]|p|li|td|th|dt|dd|figcaption|summary|option)\b([^>]*)>((?:(?!<(?:h[1-6]|p|li|td|th|dt|dd|figcaption|summary|option)\b).)*?)</\1>', re.S)


def blocks(s):
    g = s.index('<section id="glossary">'); e = s.index('</section>', g); k = s.index('id="sources"')
    return BL.findall(s[:g] + s[e:k]), re.findall(r'<dt>(.*?)</dt>\s*<dd>(.*?)</dd>', s[g:e], re.S), s[k:]


en = (ROOT / P).read_text(encoding='utf-8')
E0, EG, ES = blocks(clean(main_of(en)))
EN_WORDS = re.compile(r"\b(the|and|of|is|are|with|that|this|from|what|your|you|does|how|which|for|it)\b", re.I)
n_num = 0
for lang in LANGS:
    s = (ROOT / lang / P).read_text(encoding='utf-8')
    m = main_of(s)
    if m.count('<bdi') != m.count('</bdi>'):
        say(lang, 'isolates not closed')
    T0, TG, TS = blocks(clean(m))
    if [b[0] for b in T0] != [b[0] for b in E0]:
        say(lang, 'blocks differ', len(T0), len(E0))
    for a, b in zip(E0, T0):
        if 'crs-film-cite-t' in a[1] or 'lang="en"' in b[2] and 'crs-film' in b[1]:
            continue
        n_num += 1
        if a[0] == 'figcaption' and 'crs-film-title' in a[2]:
            continue
        # "base-10 logarithm" is "logarithme décimal"; "the ten units" are written out in Arabic
        if nums(a[2]) != nums(b[2]) and not (lang == 'fr' and 'décimal' in b[2] and 'base-10' in a[2]) and not (lang in ('ar', 'he') and re.search('العشر|עשר היחידות', b[2])):
            say(lang, 'numbers', text(a[2])[:90], '|', text(b[2])[:90], '|', nums(a[2]), nums(b[2]))
        x = re.sub(r'<(\w+)\b[^>]*lang="en"[^>]*>.*?</\1>', ' ', b[2], flags=re.S)
        x = x.replace('American Institute of Aeronautics and Astronautics', '')   # the name of the institute
        x = re.sub(r'<math\b.*?</math>|<span class="katex-html".*', ' ', x, flags=re.S)
        if len(EN_WORDS.findall(text(x))) >= 2 and 'crs-eqtext' not in b[1] and not re.search('“.*”', a[2]) or (text(a[2]) == text(b[2]) and len(EN_WORDS.findall(text(a[2]))) > 1 and 'lang="en"' not in b[2]):
            say(lang, 'English left:', text(x)[:140])
    if len(TG) != len(EG):
        say(lang, 'glossary size', len(TG), len(EG))
    if len({text(k).casefold() for k, _ in TG}) != len(TG):
        say(lang, 'glossary term twice')
    if re.findall(r'href="(https?://[^"]+)"', TS) != re.findall(r'href="(https?://[^"]+)"', ES):
        say(lang, 'sources differ')
    for u in set(re.findall(r'(?:href|src|data-src|data-meta|data-plyr|data-plyr-css)="(?!https?:|#|mailto:|/|data:)([^"#?]+)', m)):
        if not (ROOT / lang / u).resolve().exists() and 'watch-meta/' not in u:   # films without a transcript have no such file in English either
            say(lang, 'missing file', u)
    ids = re.findall(r'\sid="([^"]+)"', s)
    for u in set(re.findall(r'href="#([^"]+)"', s)):
        if u not in ids:
            say(lang, 'dead anchor', u)
    for i in {i for i in ids if ids.count(i) > 1}:
        say(lang, 'id twice', i)
    for lab in set(re.findall(r'(?:aria-label|alt|title)="([^"]*)"', m)):
        if len(EN_WORDS.findall(lab)) > 1 or lab in ('Watch and Learn', 'Sources') or lab.startswith(('Source ', 'Back to')) and lang != 'fr':
            say(lang, 'English label', lab)
    for n in range(1, 11):
        a, b = (json.loads((ROOT / f'assets/courses/capstone/u{n}.{x}.json').read_text(encoding='utf-8')) for x in ('en', lang))
        if [q['ok'] for q in a['quiz']] != [q['ok'] for q in b['quiz']] or len(b['cards']) != 20:
            say(lang, n, 'answers moved')
        for x, y in list(zip(a['quiz'], b['quiz'])) + list(zip(a['cards'], b['cards'])):
            for k in ('q', 'why', 'f', 'b', 'opts'):
                if k in x:
                    for p, q in zip(x[k] if k == 'opts' else [x[k]], y[k] if k == 'opts' else [y[k]], strict=True):
                        q = re.sub('[\u2066-\u2069\u200e\u200f]', '', q); n_num += 1
                        if nums(p) != nums(q):
                            say(lang, n, 'bank numbers', p, '|', q)
                        if len(EN_WORDS.findall(q)) > 2:
                            say(lang, n, 'bank English', q)
print(f'{len(E0)} blocks and {len(EG)} terms per page, {n_num} places compared in five languages, {bad} problems')
sys.exit(bool(bad))
