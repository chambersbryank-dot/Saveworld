#!/usr/bin/env python3
"""Thermodynamics (ENGR 320): scientific scope corrections in six languages (ledger rows THERMO-001 to THERMO-004, issue #871).

    NODE_PATH=<folder with katex> python3 scripts/courses/thermo_plus/corrections.py

Last step of the Thermodynamics build. Input = the approved six pages at BASE (after wrapup.py, #855, #857, #858), read from
git, so a rerun gives the same result. Then run scripts/build-critical.py --only Thermodynamics.html and checks.py.

1. Text: every entry of corrections.json replaces its old text once per listed block; an entry that does not match stops the build.
2. Steady-flow equation (key equation and formula sheet): the kinetic term is written as the change in V squared, Δ(V²)/2.
3. Formula sheet: one note says when the formulas apply.
4. Display faults, see display().
5. Sources: the list moves inside the .crs container, as on Calculus I, so it is not bold. Source #28 gets DOE's current address and title.
The course source (thermo.py, i18n/courses/thermo.json) carries the same new text. The Toolkit is not touched (TOOLKIT-001).
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'scripts' / 'courses')]
import tplus  # noqa: E402

PAGE = 'Thermodynamics.html'
BASE = '656a4ac46e65508670ab170452b56070ec64c107'   # origin/main, Dec 27 2026
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
RTL = ('ar', 'he')
LEAF = re.compile(r'<(p|li|dd|dt|figcaption|td)\b[^>]*>')
GAP = r'(?:\s|&nbsp;|\u00a0|\u200e|\u200f|_|<(?:bdi|/bdi|sub|/sub)[^>]*>)*'
TEX = {r'\frac{\Delta V^2}{2}': r'\frac{\Delta(V^2)}{2}', r'\Delta V^2/2': r'\Delta(V^2)/2'}
# Source #28: DOE moved the page and the old address returns 404 (THERMO-003i, read Dec 27 2026)
SRC28 = [('Concentrating solar-thermal power basics', 'Concentrating solar-thermal technology basics'),
         ('https://www.energy.gov/eere/solar/concentrating-solar-thermal-power-basics', 'https://www.energy.gov/cmei/systems/concentrating-solar-thermal-technology-basics')]
EQTEXT = ('(Δ V²)/2', '(Δ(V²))/2')   # the plain-text line under the key equation


def git(path):
    return subprocess.run(['git', 'show', f'{BASE}:{path}'], cwd=ROOT, check=True, capture_output=True, text=True).stdout


def path(lang):
    return PAGE if lang == 'en' else f'{lang}/{PAGE}'


def sub(t):
    """tplus.sub_text cuts capital pairs after the first letter (COP_HP, η_II); here the whole pair is the subscript"""
    return re.sub(r'\x01(\w+)\x01', r'<sub>\1</sub>', tplus.sub_text(re.sub(r'_([A-Z]{2})(?![A-Za-z])', '\x01\\1\x01', t)))


def render(s, lang):
    """source text -> page HTML: subscripts, left-to-right isolates in ar and he, French spacing"""
    if lang == 'fr':
        s = re.sub(r' (?=[:;?!»])', '\u00a0', s)
    h = f'<i>{html.escape(s, quote=False)}</i>'
    if lang in RTL:
        h = tplus.bidi_html(h)
    h = re.sub(r'>([^<]+)<', lambda m: '>' + sub(m.group(1)) + '<', h)[3:-4]
    return h.replace('\u00a0', '&nbsp;')


def pattern(s):
    chars = re.sub(r'[\s_\u00a0\u200e\u200f]', '', s)
    return re.compile(r'(?:<bdi dir="ltr">)?' + GAP.join(re.escape(html.escape(c, quote=False)) for c in chars) + r'(?:</sub>)?(?:</bdi>)?')


def leaves(s):
    a, b = s.index('<div class="crs"'), s.index('id="sources"')
    for m in LEAF.finditer(s, a, b):
        e = s.index(f'</{m[1]}>', m.end())
        inner = s[m.end():e]
        if not re.search(r'<(p|li|dd|td|figcaption|summary|ol|ul|details|div)\b', inner):
            yield m.end(), e, m[1], inner


def plain(h):
    return re.sub(r'[\s_\u00a0\u200e\u200f]', '', html.unescape(re.sub(r'<[^>]+>', '', h)))


def correct(s, lang, rows):
    """all replacements are located on the untouched page first, so one correction can never match another one's new text"""
    blocks = [(a, b, t, h, plain(h)) for a, b, t, h in leaves(s)]
    edits = {}
    for c in rows:
        old, want = c['old'][lang], re.sub(r'[\s_\u00a0\u200e\u200f]', '', c['old'][lang])
        hits = [x for x in blocks if (x[2] == c['tag'] and x[4] == want if c['tag'] else want in x[4] and x[2] != 'figcaption')]
        if not c['tag'] and len(hits) > c['count']:   # a short text can sit inside a longer block: keep the blocks that are exactly it
            hits = [x for x in hits if x[4] == want or re.search(r'<strong>|class="crs-(?:ok|x)"', x[3]) and x[4].endswith(want)]
        assert len(hits) == c['count'], (lang, c['rows'], old[:60], len(hits), c['count'])
        for a, b, _, h, _p in hits:
            assert a not in edits, (lang, old[:60])
            found = list(pattern(old).finditer(h))
            assert len(found) == 1, (lang, old[:60], len(found))
            m = found[0]
            new = h[:m.start()] + render(c['new'][lang], lang) + h[m.end():]
            assert new.count('<bdi') == new.count('</bdi>') and new.count('<sub>') == new.count('</sub>'), (lang, new)
            edits[a] = (b, new)
    for a in sorted(edits, reverse=True):
        b, new = edits[a]
        s = s[:a] + new + s[b:]
    return s


def display(s):
    """display faults that were on the live pages: a subscript cut in two (η_II), raw underscores after dotted symbols, and in
    Arabic and Hebrew the dotted Q left outside its equation, which then read in the wrong order"""
    s = s.replace('η<sub>I</sub>I', 'η<sub>II</sub>')
    s = re.sub(r'([ṁẆ])_(in|out)\b', r'\1<sub>\2</sub>', s)
    return s.replace('Q\u0307 <bdi dir="ltr">', '<bdi dir="ltr">Q\u0307 ')


def one(old, new, s):
    assert s.count(old) == 1, (old[:80], s.count(old))
    return s.replace(old, new)


def katex(tex):
    """rendered with the class names of the site's KaTeX stylesheet, as in wrapup.py (here also accent, for the dotted symbols)"""
    r = subprocess.run(['node', 'scripts/katex-render.cjs'], input=json.dumps(tex), cwd=ROOT, check=True, capture_output=True, text=True)
    return [re.sub(r'(class="(?:[^"]* )?)(base|strut|sizing|accent)(?=[ "])', r'\1katex-\2', x) for x in json.loads(r.stdout)]


def formulas(pages):
    """the shared formula file: two entries re-rendered, same order; the page's link follows the new file name"""
    import hashlib
    name = re.search(r'<meta name="crs-kx" content="([^"]*)">', pages['en'])[1]
    cache = json.loads(git(name))
    old = [html.unescape(re.search(r'<annotation[^>]*>(.*?)</annotation>', x, re.S)[1]) for x in cache]
    todo = {i: t.replace(a, b) for i, t in enumerate(old) for a, b in TEX.items() if a in t}
    assert len(todo) == 2, todo
    assert katex([old[i] for i in todo]) == [cache[i] for i in todo], 'KaTeX here does not reproduce the live formulas'
    for i, h in zip(todo, katex(list(todo.values()))):
        cache[i] = h
    data = json.dumps(cache, ensure_ascii=False, separators=(',', ':'))
    new = f'assets/courses/kx/Thermodynamics.{hashlib.sha1(data.encode()).hexdigest()[:10]}.json'
    for f in (ROOT / 'assets/courses/kx').glob('Thermodynamics.*.json'):
        f.unlink()
    (ROOT / new).write_text(data, encoding='utf-8')
    return {k: one(name, new, one(*EQTEXT, s)) for k, s in pages.items()}


def main():
    d = json.loads((HERE / 'corrections.json').read_text(encoding='utf-8'))
    pages = {}
    for lang in LANGS:
        s = correct(git(path(lang)), lang, d['corrections'])
        i = s.index('id="formulas"')
        j = s.index('</div><h3>', i) + 6
        s = s[:j] + f'<p>{render(d["formula_note"][lang], lang)}</p>' + s[j:]
        s, k = re.subn(r'(<!-- CRSREL:END -->)</div>((?:<!-- SP-THERMO:SOURCES:START -->)?<section class="sp-hub sp-stick crs-sources".*?</section>(?:<!-- SP-THERMO:SOURCES:END -->)?)',
                       r'\1\2</div>', s, flags=re.S)
        assert k == 1, lang
        for old, new in SRC28:
            assert s.count(old) == 2, (lang, old, s.count(old))
            s = s.replace(old, new)
        pages[lang] = display(s)
    pages = formulas(pages)
    for lang, s in pages.items():
        (ROOT / path(lang)).write_text(s, encoding='utf-8')
    print(len(d['corrections']), 'text corrections in', len(LANGS), 'languages')


if __name__ == '__main__':
    main()
