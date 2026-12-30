#!/usr/bin/env python3
"""Capstone Design in fr, es, ar, it, he, from the finished English page and its ten banks (dispatch board #871).

    NODE_PATH=<folder with katex> python3 scripts/courses/capstone_plus/i18n_build.py [--draft]
Then: python3 scripts/build-critical.py --only <lang>/Capstone_Design.html, and scripts/courses/capstone_plus/checks_i18n.py

The older translated pages at BASE keep their text wherever the English did not change; every other line comes from i18n/page.txt and
i18n/bank.txt (English TAB fr TAB es TAB ar TAB it TAB he). Films are drawn by the shared player, formulas are those of the English page.
--draft lists the lines that still have no translation and writes nothing."""
import html
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

DRAFT = '--draft' in sys.argv
sys.argv = ['x', 'sustain', '--missing']
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / 'scripts/courses'), str(ROOT / 'scripts')]
import tplus_i18n as T  # noqa: E402
import avionics_plus.build as A  # noqa: E402
from capstone_plus import build_unit1 as B1, units_more as M  # noqa: E402
from glossary_dl import glossary_dl  # noqa: E402

BASE, PAGE = B1.BASE, 'Capstone_Design.html'
W, E, tplus, LANGS, RTL = A.W, A.E, A.tplus, T.LANGS, T.RTL
git = lambda p: subprocess.run(['git', 'show', f'{BASE}:{p}'], cwd=ROOT, check=True, capture_output=True, text=True).stdout  # noqa: E731
I18N = HERE / 'i18n'
T.PAGE_T = {**T.read(I18N / 'bank.txt'), **T.read(I18N / 'page.txt'), **T.read(I18N / 'fixed.txt')}
for p in ('avionics', 'heat', 'struct', 'perf'):   # the source notes that these courses already use
    for k, v in T.read(ROOT / f'scripts/courses/{p}_plus/i18n/page.txt').items():
        if re.match(r'Published by|Published on|\. Linked for free study|From$|\. License', k):
            T.PAGE_T.setdefault(k, v)
UNIT_FILMS = {}


def films(lang, n, src):
    """the film cards of one unit, drawn in this language; each keeps its source number of the English page"""
    W.UNIT_FILMS[n] = [(f, {'en': t, lang: T.look(t, lang)}) for f, t in UNIT_FILMS[n]]
    x = W.films(lang, n).replace('<span class="crs-film-time"><bdi dir="ltr">None</bdi></span>', '')
    for fid, _ in UNIT_FILMS[n]:
        x = A.one(r'(id="cite-apa-' + re.escape(fid) + r'"[^>]*>)[^<]*?\. (?=\(\d{4})', lambda m: m[1] + A.who(fid) + ' ', x)
    return re.sub('\x04film:([^\x04]+)\x04', lambda m: f'<sup class="crs-cite"><a href="#src-{src[m[1]]}">{src[m[1]]}</a></sup>', x)


def cut(s):
    a = s.index('<section id="glossary">'); a = s.index('<dl class="crs-gl">', a); b = s.index('</dl>', a) + 5
    return s[:a], s[a:b], s[b:]


DD = re.compile(r'<dt>(.*?)</dt>\s*<dd>(.*?)</dd>', re.S)
WORD = re.compile(r'(<mtext>|<span class="mord text"><span class="mord">)(Margin|GSD|Float|Coverage|Change)(</mtext>|</span></span>)')


def math(x, lang):
    """words inside a drawn formula"""
    return WORD.sub(lambda m: m[1] + (m[2] if m[2] == 'GSD' else T.look(m[2], lang).replace(' ', '\u00a0')) + m[3], x)


RUN = re.compile(r'(?:<bdi dir="ltr">[^<]*</bdi>|[A-Za-z0-9/²³]+|<sub>[^<]*</sub>)(?:\s*(?:<bdi dir="ltr">[^<]*</bdi>|[A-Za-z0-9/²³]+|<sub>[^<]*</sub>))*')


def subs_whole(x):
    """C_D0 = 0.050 between right-to-left words: the letter, its subscript and the rest are one left-to-right piece"""
    parts = re.split(r'(<(?:script|style|template|svg|math)\b.*?</(?:script|style|template|svg|math)>|<p class="crs-eqtext".*?</p>|<span class="katex-html".*?</div>|<(?!/?bdi|/?sub)[^>]*>)', x, flags=re.S)

    def one(m):
        if '<sub>' not in m[0]:
            return m[0]
        return '<bdi dir="ltr">' + re.sub(r'</?bdi[^>]*>', '', m[0]) + '</bdi>'
    return ''.join(p if i % 2 or '<sub>' not in p else RUN.sub(one, p) for i, p in enumerate(parts))


def numbers(s, lang):
    """the last pass over the page text: isolates in ar and he, a space in thousands elsewhere (as tplus_i18n.finish)"""
    a, b = s.index('<main'), s.index('id="sources"')
    if lang in RTL:
        parts = re.split(r'(<(?:script|style|template|svg|math|bdi|p class="crs-eqtext")\b.*?</(?:script|style|template|svg|math|bdi|p)>|<[^>]*>)', s[a:b], flags=re.S)
        x = ''.join(p if i % 2 else re.sub(T.BARE, lambda m: f'<bdi dir="ltr">{m[0]}</bdi>', p) for i, p in enumerate(parts))
        x = re.sub(r'(>√\w+)</bdi>(<sub>[^<]*</sub>)', r'\1\2</bdi>', x)
        x = re.sub(r'(?<=\d)</bdi>([″′])', r'\1</bdi>', x)
        x = re.sub(r'(?<=[\u0590-\u06ff]) <bdi dir="ltr">([=≈]) ', r' \1 <bdi dir="ltr">', x)
        x = re.sub(r'(?<=\d)\.</bdi>(?= \()', '</bdi>.', x)
        return s[:a] + subs_whole(T.primes(T.word_sums(x, '<bdi dir="ltr">', '</bdi>', '<>'), '<bdi dir="ltr">', '</bdi>')) + s[b:]
    parts = re.split(r'(<(?:script|style|template|p class="crs-eqtext"|svg|math)\b.*?</(?:script|style|template|p|svg|math)>|<[^>]*>)', s[a:b], flags=re.S)
    return s[:a] + ''.join(p if i % 2 else re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '&nbsp;', p) for i, p in enumerate(parts)) + s[b:]


def subs(t):
    return M.tidy(A.sub(tplus.sub_text(A.pre(M.tidy(t)))))


def bank(n, lang, topic):
    en = json.loads((ROOT / f'assets/courses/capstone/u{n}.en.json').read_text(encoding='utf-8'))
    iso = lambda x: tplus.iso(x, lang)  # noqa: E731

    def f(t):
        x = T.look(T.plain(t), lang)
        return subs(T.p_words(x, iso, '\u2066', '\u2069') if lang in RTL and T.PWORDS.search(x) else iso(x))
    quiz = []
    for q in en['quiz']:
        opts = [f(o) for o in q['opts']]
        assert DRAFT or len({o.strip().casefold() for o in opts}) == 4, (n, lang, opts)
        quiz.append({**q, 'topic': topic, 'q': f(q['q']), 'opts': opts, 'why': f(q['why'])})
    d = dict(quiz=quiz, cards=[dict(f=f(c['f']), b=f(c['b'])) for c in en['cards']])
    d = T.isolate(d) if lang in RTL else d
    twice = [k for k, v in Counter(re.sub(r'\W+', ' ', c['f'].lower()).strip() for c in d['cards']).items() if v > 1]
    assert DRAFT or not twice, (n, lang, twice)
    return d


def build(lang, en, old, src):
    tr = git(f'{lang}/{PAGE}')
    f = lambda s: (s.index('<main'), s.index('</main>'))  # noqa: E731
    (a0, a1), (b0, b1), (t0, t1) = f(old), f(en), f(tr)
    o, n, t = cut(old[a0:a1]), cut(en[b0:b1]), cut(tr[t0:t1])
    k = n[2].index('<section class="sp-hub sp-stick crs-sources"')   # the Sources list keeps its English entries; its notes are translated below
    k2 = n[2].index('</section>', k) + 10
    box = n[2][k:k2]
    box = box.replace('>Sources</h2>', f'>{T.course_ux.PU["sources"][lang]}</h2>').replace(f'<p>{LEAD}</p>', f'<p>{T.H(T.look(LEAD, lang), lang)}</p>')
    body = [T.carry(o[0], n[0], t[0], lang), T.carry(o[2], n[2][:k] + n[2][k2:], t[2], lang)]
    body[1] = SRC_AT.sub(lambda m: m[1] + box + m[2], body[1], count=1)
    assert box in body[1]
    pairs = [(T.H(T.look(T.plain(k), lang), lang), T.H(T.look(T.plain(v), lang), lang)) for k, v in DD.findall(n[1])]
    dup = [k for k, v in Counter(T.plain(k).casefold() for k, _ in pairs).items() if v > 1]
    assert DRAFT or not dup, (lang, dup)
    head, tail = tr[:t0], tr[t1:]
    main = body[0] + glossary_dl(pairs) + body[1]
    main = re.sub(r'<!--FILM(\d+)-->', lambda m: films(lang, int(m[1]), src), main)
    main = re.sub(r'(<li><strong>[^<]*<bdi dir="ltr">[\d.]+</bdi>\.</strong> )(Session \d+: [^<]*)', r'\1<span lang="en" dir="ltr">\2</span>', main)
    if lang == 'ar':
        main = main.replace('</a>, <a href=', '</a>، <a href=')
    main = re.sub(r'="assets/', '="../assets/', main)
    main = re.sub(r'(/capstone/u\d+)\.en\.json', rf'\1.{lang}.json', main)
    main = re.sub(r'(Capstone_Workbook_\w+?)\.xlsx', rf'\1_{lang}.xlsx', main)
    s = head + main + tail

    # unit names outside the text: menu, contents list, keywords
    was = [T.plain(re.search(rf'<h2 id="u{u}-h">(.*?)</h2>', tr, re.S)[1]) for u in range(1, 11)]
    now = [T.plain(re.search(rf'<h2 id="u{u}-h">(.*?)</h2>', main, re.S)[1]) for u in range(1, 11)]
    for x, y in zip(was, now):
        for p, q in ((x, y), (E(x), E(y)), (E(x).replace('\u00a0', '&nbsp;'), E(y).replace('\u00a0', '&nbsp;')), (re.sub(r'^[^:]*:\s*', '', x), re.sub(r'^[^:]*:\s*', '', y))):
            if p != q:
                i, j = s.index('<main'), s.index('</main>')
                s = s[:i].replace(p, q) + s[i:j] + s[j:].replace(p, q)
    for k in ('description', 'keywords'):
        x = html.unescape(re.search(rf'<meta name="{k}" content="([^"]*)"', tr)[1])
        y = T.look(html.unescape(re.search(rf'<meta name="{k}" content="([^"]*)"', en)[1]), lang)
        for p, q in ((E(x), E(y)), (x, y)):
            s = s.replace(p, q)
    s = scripts(s, en)
    s, order, gone = W.renumber(s, lang, {})
    assert not gone, gone
    s = re.sub('\x01EQ(\\d+)\x01', lambda m: math(EQ[int(m[1])], lang), s)
    s = numbers(M.plain_subs(s), lang)
    assert '\x04' not in s and '\x01' not in s
    topic = [re.sub(r'^[^:]*:\s*', '', x) for x in now]
    return s, {u: bank(u, lang, topic[u - 1]) for u in range(1, 11)}, order


def scripts(s, en):
    """the film player, the quiz app and its style, in the versions of the English page"""
    s = A.one(r'<link rel="preload" as="style" href="[^"]*video-text\.css[^"]*"[^>]*><noscript class="crit-ns"><link rel="stylesheet" href="[^"]*video-text\.css[^"]*"></noscript>', '', s) if 'video-text.css' in s else s
    if 'nasa-film.js' not in s:
        s = A.one(r'(assets/courses\.js\?v=[^"]+" defer></script>)', r'\1<script src="../assets/courses/nasa-film.js?v=20261209a" defer></script>', s)
    ver = re.search(r'/check\.js\?v=([\w.-]+)', en)[1]
    s = s.replace('<!-- SPFB-JS:START -->', f'<script src="../assets/courses/check.js?v={ver}" defer></script><!-- SPFB-JS:START -->', 1)
    s = s.replace('<!-- SPFB:START -->', re.search(r'<style id="capstone-check-style">.*?</style>', en, re.S)[0] + '<!-- SPFB:START -->', 1)
    assert 'capstone-check-style' in s and 'check.js?v=' in s and 'nasa-film.js' in s
    return s


EQ = []
LEAD = 'References for this course, in the order they first appear. Linked lectures and readings remain under their own terms.'
SRC_AT = re.compile(r'(<!-- CRSREL:END -->)()')


def labels():
    """button and card labels that every course shares, and the unit links to other courses"""
    ui = lambda k: {lg: T.UI[lg][k] for lg in LANGS}  # noqa: E731
    en = (ROOT / PAGE).read_text(encoding='utf-8')
    T.PAGE_T.update({'20 flashcards': T.FT.CARDS20, '20 questions': T.FT.QUEST20, 'Start': T.FT.START, 'Companion video lectures': ui('watch'), 'Unit refresher glossary': ui('glossary'),
                     'Video': {lg: T.FN.T[lg]['vid'] for lg in LANGS}, 'Sources': T.course_ux.PU['sources'], LEAD: {lg: re.match(r'.*?\. .*?\.', T.FT.SOURCES_LEAD[lg])[0] for lg in LANGS}})
    for k in set(re.findall(r'Try it (\d+\.\d+)\.', en)):
        T.PAGE_T[f'Try it {k}.'] = {lg: f'{T.UI[lg]["tryit"]} {k}.' for lg in LANGS}
    for page, u, name in set(re.findall(r'<a href="([A-Z]\w+\.html)#u(\d+)">([^<]*, Unit \d+)</a>', en)):
        T.PAGE_T[html.unescape(name)] = {lg: T.FT.UNIT_REF[lg].format(c=T.course_name(page, lg), u=u) for lg in LANGS}


def english():
    """today's English page with its formulas and films taken out, and its source notes ready to translate"""
    s = (ROOT / PAGE).read_text(encoding='utf-8')

    def eq(m):
        EQ.append(m[2])
        return f'{m[1]}\x01EQ{len(EQ) - 1}\x01{m[3]}'
    s = re.sub(r'(<div class="crs-math">)(.*?)(</div>)', eq, s, flags=re.S)
    for n in range(1, 11):
        a = s.index(f'<div class="crs-film-feature" id="u{n}-watch">'); b = s.index('<h3>Learning objectives</h3>', a)
        s = s[:a] + f'<!--FILM{n}-->' + s[b:]
    return s


def main():
    A.FILMS = {B1.FILM: A.FILMS[B1.FILM]}
    A.FILMS.update(M.FILMS)
    m = json.loads((ROOT / 'scripts/courses/film_meta.json').read_text(encoding='utf-8'))
    W.META = {k: dict(v, length=v.get('length') or 'None') for k, v in m.items()}
    W.FILMS.update({k: v[:3] for k, v in A.FILMS.items()})
    full = (ROOT / PAGE).read_text(encoding='utf-8')
    src = {}
    for k, body in re.findall(r'<li id="src-(\d+)" class="crs-srcitem">(.*?)</li>', full, re.S):
        if v := re.search(r'href="https://www\.youtube\.com/watch\?v=([\w-]+)"', body):
            src[v[1]] = k
    for n in range(1, 11):
        a = full.index(f'<div class="crs-film-feature" id="u{n}-watch">'); x = full[a:full.index('<h3>Learning objectives</h3>', a)]
        UNIT_FILMS[n] = [(f, html.unescape(t)) for f, t in zip(re.findall(r'<figure class="crs-film[^>]*? data-id="([^"]+)"', x), re.findall(r'\(in English\)</p><p>([^<]*)</p>', x), strict=True)]
        assert len(UNIT_FILMS[n]) == x.count('<figure '), n
    labels()
    en, old, out = english(), git(PAGE), {}
    note = re.compile(r'(<li id="src-\d+" class="crs-srcitem">)(.*?)(</li>)', re.S)
    for lang in LANGS:
        e = en
        out[lang] = s, banks, order = build(lang, e, old, src)
        s = note.sub(lambda m: m[1] + T.note(m[2], lang) + m[3], s)
        out[lang] = s, banks, order
    miss = [x for v in T.MISSING.values() for x in v]
    if miss:
        Path('/tmp/i18n').mkdir(exist_ok=True)
        Path('/tmp/i18n/left.txt').write_text('\n'.join(miss) + '\n', encoding='utf-8')
        print(len(miss), 'lines without a translation -> /tmp/i18n/left.txt')
    if DRAFT:
        return
    assert not miss
    for lang, (s, banks, order) in out.items():
        (ROOT / lang / PAGE).write_text(s, encoding='utf-8')
        for n, d in banks.items():
            (ROOT / f'assets/courses/capstone/u{n}.{lang}.json').write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(lang, len(s), 'characters,', len(order), 'sources')


if __name__ == '__main__':
    main()
