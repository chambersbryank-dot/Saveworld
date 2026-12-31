#!/usr/bin/env python3
"""Fluid Mechanics (ENGR 330) in fr, es, ar, it, he: full Template+ parity with the approved English page (5af6438bbf, #862).

    NODE_PATH=<folder with katex> python3 scripts/courses/fluids_plus/build_i18n.py
    then: python3 scripts/build-critical.py --only Fluid_Mechanics.html
          python3 scripts/courses/fluids_plus/checks.py

Input = the five already translated pages at build.BASE, read from git, so a rerun gives the same result.
1. sync(): every line of those pages that the English verification pass changed (tr_course.SYNC, EQS, EXAM, LAB_*), found by
   its position, with a test that no changed line of fluids.py is left without a translation.
2. The Template+ layer of build.py: films, companion lectures, Fluid Mechanics Toolkit, "Need a refresher?", unit glossary,
   Try it cards, and the 20-question / 20-card banks with the English answer positions.
   Translations: i18n/uN.txt, one line per English string in strings() order: number|fr|es|ar|it|he ("=": the same in all).
3. Every off-site link in the text becomes a source number; the Sources list has the same entries, in the same order, as in English.
The English page, its banks and its formula file are read, never written. The formula file of these pages is
kx/Fluid_Mechanics_i18n.<hash>.json: the English formulas, with the three worded formula-sheet entries word-free and captioned.
"""
import copy
import hashlib
import html
import importlib.util
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'scripts' / 'courses')]
import aero101_bank  # noqa: E402
import course_ux  # noqa: E402
import fluids as FL  # noqa: E402
import fluids_plus.build as B  # noqa: E402
import fluids_plus.tr_course as TR  # noqa: E402
import tplus  # noqa: E402
import thermo_plus.review.build_i18n as R  # noqa: E402
from dynamics_plus.common import wordless  # noqa: E402

W, E, FN, UI, L5 = B.W, tplus.E, tplus.FN, R.UI, TR.L5
PAGE, CID, UNITS, one = B.PAGE, B.CID, B.UNITS, B.one
LANGS, RTL = TR.LANGS, ('ar', 'he')
COURSE = {'Physics_I.html': L5('Physique I', 'Física I', 'الفيزياء 1', 'Fisica I', 'פיזיקה 1'),
          'Calculus_III.html': L5('Analyse III', 'Cálculo III', 'التفاضل والتكامل 3', 'Analisi III', 'חשבון אינפיניטסימלי 3'),
          'Thermodynamics.html': L5('Thermodynamique', 'Termodinámica', 'الديناميكا الحرارية', 'Termodinamica', 'תרמודינמיקה')}
MAGNITUDE = '(4.0, 4.0) m/s, magnitude 5.7 m/s'
W.WORDS[MAGNITUDE] = dict(en=MAGNITUDE, **L5('(4.0, 4.0) m/s, module 5.7 m/s', '(4.0, 4.0) m/s, módulo 5.7 m/s', '(4.0, 4.0) m/s، والمقدار 5.7 m/s', '(4.0, 4.0) m/s, modulo 5.7 m/s', '(4.0, 4.0) m/s, גודל 5.7 m/s'))


# ---------------------------------------------------------------- text
def flat(o):
    if isinstance(o, str):
        yield o
    else:
        for v in (o.values() if isinstance(o, dict) else o):
            yield from flat(v)


def strings(n):
    """the English strings of unit n that hold words, each once, in a fixed order: the lines of i18n/uN.txt"""
    out = {}
    for part in ('quiz', 'cards', 'gloss', 'tryit'):
        for x in flat(UNITS[n][part]):
            if not wordless(x):
                out.setdefault(x, len(out))
    return list(out)


def table(n):
    src = strings(n)
    rows = (HERE / 'i18n' / f'u{n}.txt').read_text(encoding='utf-8').strip('\n').split('\n')
    assert len(src) == len(rows), (n, len(src), len(rows))
    out = {}
    for i, (en, row) in enumerate(zip(src, rows)):
        k, *t = row.split('|')
        t = [en] * 5 if t == ['='] else t
        assert int(k) == i and len(t) == 5 and all(x.strip() for x in t), (n, i)
        out[en] = dict(zip(LANGS, t))
    return out


def tidy(s, lang):
    """number and punctuation spacing of this course's pages: 0.25, 10 500 and 50 % (fr, es), no space in ar and he"""
    if lang not in RTL:
        s = re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '\u00a0', s)
    if lang in ('fr', 'es'):
        s = re.sub(r'(?<=\d) ?%', '\u00a0%', s)
    if lang == 'fr':
        s = re.sub(r' (?=[:;?!»])', '\u00a0', s).replace('« ', '«\u00a0')
    return s


def pick(t, lang):
    return t if isinstance(t, str) else t[lang]


def local(en, tab, lang):
    if en not in tab:
        assert wordless(en), f'not translated: {en}'
        return tidy(en, lang)
    return tidy(tab[en][lang], lang)


def H(s, lang):
    """plain text -> page markup (left-to-right isolates around formulas in ar and he); subscripts are set at the end"""
    h = f'<i>{E(s)}</i>'
    if lang in RTL:
        h = tplus.bidi_html(h)
    return h[3:-4].replace('\u00a0', '&nbsp;')


def plain(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()


# ---------------------------------------------------------------- the corrections of #862, carried onto the translated page
def nth(x, rx, n, new, group=1):
    """x with group `group` of the n-th match of rx replaced"""
    m = list(re.finditer(rx, x, re.S))[n]
    return x[:m.start(group)] + new + x[m.end(group):]


def old_source():
    ns = {}
    exec(W.git('scripts/courses/fluids.py'), ns)  # noqa: S102  the repository's own course source at BASE
    return SimpleNamespace(**{k: ns[k] for k in ('UNITS', 'LABS', 'EXAMS', 'FORMULAS', 'GLOSSARY')})


def changed():
    """keys of every line of the units that differs between fluids.py at BASE and now"""
    out = set()
    for o, u in zip(old_source().UNITS, FL.UNITS, strict=True):
        i = u['id']
        for k in ('concepts',):
            out |= {(i, k, j, 0) for j, (a, b) in enumerate(zip(o[k], u[k], strict=True)) if a != b}
        out |= {(i, 'planet', j, 0) for j, (a, b) in enumerate(zip(o['planet']['text'], u['planet']['text'], strict=True)) if a != b}
        for k in ('practice', 'misc'):
            out |= {(i, k, j, c) for j, (a, b) in enumerate(zip(o[k], u[k], strict=True)) for c in (0, 1) if a[c] != b[c]}
        for j, (a, b) in enumerate(zip(o['worked'], u['worked'], strict=True)):
            out |= {(i, 'worked', j, 0)} if a['q'] != b['q'] else set()
            out |= {(i, 'worked', j, -1)} if a['a'] != b['a'] else set()
            out |= {(i, 'worked', j, c) for c, (p, q) in enumerate(zip(a['steps'], b['steps']), 1) if p != q}
            out |= {(i, 'worked', j, 'add')} if len(b['steps']) == len(a['steps']) + 1 else set()
    return out


def eq_figure(tex, cap):
    spec = importlib.util.spec_from_file_location('tex_plain_mod', ROOT / 'scripts/tex-plain.py')
    tp = importlib.util.module_from_spec(spec); spec.loader.exec_module(tp)
    return (f'<figure class="crs-eq"><div class="crs-math">{tplus.tex_slot(tex)}</div><p class="crs-eqtext" dir="ltr">{E(tp.tex_plain(tex))}</p>'
            f'<figcaption>{cap}</figcaption></figure>')


def sync(s, lang):
    assert changed() == set(TR.SYNC), changed() ^ set(TR.SYNC)
    t = lambda v: H(tidy(pick(v, lang), lang), lang)  # noqa: E731

    def section(start, end, f):
        nonlocal s
        a = s.index(start); b = s.index(end, a)
        s = s[:a] + f(s[a:b]) + s[b:]

    def unit(uid):
        def f(x):
            for (u, part, j, c), v in TR.SYNC.items():
                if u != uid:
                    continue
                if part == 'concepts':
                    a = x.index('<ul class="crs-key">'); b = x.index('</ul>', a)
                    x = x[:a] + nth(x[a:b], r'<li>(.*?)</li>', j, t(v)) + x[b:]
                elif part == 'worked':
                    m = list(re.finditer(r'<div class="crs-card crs-worked">.*?</details>', x, re.S))[j]
                    w = m[0]
                    if c == 0:
                        w = nth(w, r'<p class="crs-q"><strong>.*?</strong> (.*?)</p>', 0, t(v))
                    elif c == -1:
                        w = nth(w, r'<p class="crs-ans"><strong>.*?</strong> (.*?)</p>', 0, t(v))
                    elif c == 'add':
                        w = one(r'</ol>', lambda _: f'<li>{t(v)}</li></ol>', w)
                    else:
                        w = nth(w, r'<li>(.*?)</li>', c - 1, t(v))
                    x = x[:m.start()] + w + x[m.end():]
                elif part == 'practice':
                    a = x.index('<ol class="crs-prac">')
                    x = x[:a] + nth(x[a:], r'<li><p>(.*?)</p>.*?</summary><p>(.*?)</p>', j, t(v), c + 1)
                elif part == 'misc':
                    a = x.index('<ul class="crs-mis">'); b = x.index('</ul>', a)
                    li = list(re.finditer(r'<li>.*?</li>', x[a:b], re.S))[j]
                    new = nth(li[0], r'</span> (?!.*</span> )(.*?)</p>', 0, t(v))
                    x = x[:a + li.start()] + new + x[a + li.end():]
                else:
                    a = x.index('crs-planet')
                    x = x[:a] + nth(x[a:], r'<p>(.*?)</p>', j, t(v))
            if uid in TR.EQS:
                a = x.index('<figure class="crs-eq">'); b = x.index('<h3>', a)
                have = re.findall(r'<figcaption>(.*?)</figcaption>', x[a:b], re.S)
                eqs = next(u for u in FL.UNITS if u['id'] == uid)['eqs']
                x = x[:a] + ''.join(eq_figure(tex, have[c] if isinstance(c, int) else t(c)) for (tex, _), c in zip(eqs, TR.EQS[uid], strict=True)) + x[b:]
            if uid == 'u6':   # "\\Pi groups = n − k": the English word leaves the formula and the caption says what N_Π is
                figs = list(re.finditer(r'<figure class="crs-eq">.*?<figcaption>(.*?)</figcaption></figure>', x, re.S))
                g = [m for m in figs if r'\Pi\text{ groups}=n-k' in m[0]]
                assert len(g) == 1
                x = x.replace(g[0][0], eq_figure(r'N_\Pi=n-k', t(TR.PI_CAP)))
                x = B.more_sources(x, *(next(u for u in q if u['id'] == uid) for q in (old_source().UNITS, FL.UNITS)))
            return x
        section(f'<section class="crs-unit" id="{uid}"', '</section></details>', f)
    for uid in sorted({k[0] for k in TR.SYNC} | set(TR.EQS) | {'u6'}):
        unit(uid)

    def lab_a(x):
        a = x.index('<ol>'); b = x.index('</ol>', a)
        return x[:a] + nth(x[a:b], r'<li>(.*?)</li>', 2, t(TR.LAB_A3)) + x[b:]
    section('id="labA"', 'crs-planet-s', lab_a)
    for lid, (line, v) in TR.LAB_CALC.items():
        section(f'id="{lid}"', 'crs-planet-s', lambda x, line=line, v=v: x[:x.rindex('<ol>')] + nth(x[x.rindex('<ol>'):], r'<li>(.*?)</li>', line, t(v)))

    for lid, spec in TR.LAB_LINES.items():
        def lab_lines(x, spec=spec):
            x = nth(x, r'<p><strong>[^<]*</strong> (.*?)</p><figure', 0, t(spec['goal'])) if 'goal' in spec else x
            a = x.index('<ol>'); b = x.index('</ol>', a); steps = x[a:b]
            for j, v in spec['steps'].items():
                steps = nth(steps, r'<li>(.*?)</li>', j, t(v))
            x = x[:a] + steps + x[b:]
            for j, v in spec.get('cells', {}).items():
                a = x.index('<tbody>')
                x = x[:a] + nth(x[a:], r'<td>(.*?)</td>', j, t(v))
            return nth(x, r'<p class="crs-note">(.*?)</p>', 0, t(spec['note'])) if 'note' in spec else x
        section(f'id="{lid}"', 'crs-planet-s', lab_lines)

    def lab_f(x):
        L, F = TR.LAB_F, next(q for q in FL.LABS if q['id'] == 'labF')
        x = nth(x, r'<p><strong>[^<]*</strong> (.*?)</p><figure', 0, t(L['goal']))
        x = nth(x, r'(<figure class="crs-eq">.*?</figure>)', 0, eq_figure(F['eq'][0], t(L['cap'])))
        ols = list(re.finditer(r'<ol>.*?</ol>', x, re.S))
        assert len(ols) == 2 and len(L['steps']) == len(F['steps']) and len(L['calc']) == len(F['calc'])
        x = x.replace(ols[1][0], '<ol>' + ''.join(f'<li>{t(v)}</li>' for v in L['calc']) + '</ol>')
        x = x.replace(ols[0][0], '<ol>' + ''.join(f'<li>{t(v)}</li>' for v in L['steps']) + '</ol>')
        rows = [[t(L['valve']) if c == '1800, valve' else H(c, lang) for c in r] for r in F['table'][1]]
        body = ('<thead><tr>' + ''.join(f'<th scope="col">{t(h)}</th>' for h in L['head']) + '</tr></thead><tbody>'
                + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody>')
        x = nth(x, r'(<thead>.*?</tbody>)', 0, body)
        return nth(x, r'<p class="crs-note">(.*?)</p>', 0, t(L['note']))
    section('id="labF"', 'crs-planet-s', lab_f)

    def exam(x):
        n = len(re.findall(r'<li><p>', x))
        assert n == sum(len(e) for _, e in FL.EXAMS)
        for k, v in TR.EXAM.items():
            x = nth(x, r'<li><p>(.*?)</p>', n + k, t(v))
        return x
    section('<section id="exam"', '</section>', exam)

    def formulas(x):
        a = x.index('<div class="crs-fs">') + len('<div class="crs-fs">'); b = x.index('</div><h3>', a)
        out = []
        for f in FL.FORMULAS:
            if f in TR.FORMULA_CAP:
                tex, cap = TR.FORMULA_CAP[f]
                out.append(eq_figure(tex, t(cap)))
            else:
                assert r'\text' not in f.replace(r'\text{const}', ''), f
                out.append(f'<div class="crs-math">{tplus.tex_slot(f)}</div>')
        return x[:a] + ''.join(out) + x[b:]
    section('<section id="formulas">', '</section>', formulas)

    def froude(x):
        k = [i for i, d in enumerate(re.findall(r'<dd>(.*?)</dd>', x, re.S)) if 'V/√(gL)' in plain(d)]
        assert len(k) == 1
        return nth(x, r'<dd>(.*?)</dd>', k[0], t(TR.FROUDE_GL))
    section('<section id="glossary">', '</section>', froude)
    return s


# ---------------------------------------------------------------- sources
def lic(lang):
    return FN.T[lang]['lic'] + ('&nbsp;:' if lang == 'fr' else ':')


def nptel_note(lang, course):
    name, _, url = B.NPTEL[course]
    return (f'{FN.T[lang]["series"]} <bdi lang="en" dir="ltr">{E(name)}</bdi>. {TR.NPTEL_LIC[lang]}{"&nbsp;" if lang == "fr" else ""}: '
            f'<a href="{url}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA</bdi></a>. {H(tidy(TR.NPTEL_NOTE[lang], lang), lang)}')


def film_entry(lang, fid):
    title, series, when, _ = B.FILMS[fid]
    if series == W.YALE:
        return B.yale_entry(lang, fid)
    b = B.bib(B.NPTEL[series][1], when, title, f'https://www.youtube.com/watch?v={fid}', ' [Video]. NPTEL, IIT Kharagpur. YouTube')
    return f'{b} <span class="crs-srcnote">{nptel_note(lang, series)}</span>'


def lesson_entry(lang, title, course, num, length):
    y = re.search(r'\((\d{4})\)', course[0])
    b = B.bib(course[1], y[1] if y else 'n.d.', title, f'{course[2]}/lesson/{num}', f' [Video, {length}]. NPTEL, IIT Kharagpur')
    return f'{b} <span class="crs-srcnote">{nptel_note(lang, course[0])}</span>'


def web_entry(lang, url):
    tr, cc = FN.T[lang], f'<a href="{B.CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>'
    if url == B.BOOK:
        b = B.bib('Moebs, W., Ling, S. J., & Sanny, J.', '2016', 'University physics volume 1', url).replace('</i>.', '</i>. OpenStax.')
        return (f'{b} <span class="crs-srcnote">{lic(lang)} {cc}. <span lang="en" dir="ltr">Access for free at openstax.org.</span> '
                f'{H(tidy(TR.BOOK_NOTE[lang], lang), lang)}</span>')
    if url in B.OSX:
        sec, bk = B.OSX[url], W.BOOKS['up1']
        return FN.osx_entry(tr, url, FN.sentence_case(f'{sec} {bk["secs"][sec]}'), bk['authors'], bk['title'], bk.get('yr', '2016'))
    a, y, t = B.WEB[url]
    if a == B.OCW:
        note = f'{lic(lang)} {cc} · <a href="{W.AW.OCW_TERMS}" rel="noopener">{tr["terms"]}</a>. {tr["vidnote"]}'
    else:
        note = H(tidy(TR.WEB_NOTE[lang], lang), lang)
    return f'{B.bib(a, y, t, url)} <span class="crs-srcnote">{note}</span>'


# ---------------------------------------------------------------- toolkit panels: approved translations, four lines reworded as in English
def panels():
    raw = {p['id']: p for p in B.panels()}
    T6 = lambda old, k: dict(en=old['en'], **TR.PANEL[k])  # noqa: E731
    raw['tk-derivs']['explain'][0] = T6(raw['tk-derivs']['explain'][0], 'derivs')
    raw['tk-explog']['explain'] = [T6(raw['tk-explog']['explain'][0], 'explog1'), T6(raw['tk-explog']['explain'][1], 'explog2')]
    raw['tk-vec']['explain'][1] = T6(raw['tk-vec']['explain'][1], 'vec')

    glue = lambda x: re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u00a0', x)  # noqa: E731  "3 600" must not break over two lines

    def fix(v):
        if isinstance(v, dict):
            if set(v) == set(W.LANGS):
                return {k: glue(W.num(x, k)) for k, x in v.items()}
            return {k: (x if k in ('id', 'read', 'tex', 'textx') else fix(x)) for k, x in v.items()}
        if isinstance(v, (list, tuple)):
            return type(v)(fix(x) for x in v)
        if isinstance(v, str):
            v = W.WORDS.get(v, v)
            if isinstance(v, dict):
                return {k: W.num(x, k) for k, x in v.items()}
            assert not re.search(r'\b(and|or|so|gives|then|area|water|magnitude)\b', v), v
            return {k: W.num(v, k) for k in W.LANGS}
        return v
    return [fix(copy.deepcopy(raw[k])) for k in ('tk-units', 'tk-prop', 'tk-vec', 'tk-derivs', 'tk-antideriv', 'tk-explog')]


# ---------------------------------------------------------------- unit content and banks
def content(n, lang, tab, ans, extra):
    d, ui, LAB = UNITS[n], UI[lang], tplus.LAB
    p = lambda x: H(local(x, tab, lang), lang)  # noqa: E731
    title, course, num, length = B.MORE[n]
    key = f'web:{course[2]}/lesson/{num}'
    extra[key] = lambda lg, a=B.MORE[n]: lesson_entry(lg, *a)
    k = len(B.UNIT_FILMS[n]) + 1
    o = [f'<h3>{ui["watch"]}</h3><p>{TR.COMPANION[lang]}</p><ul class="crs-how"><li><strong>{FN.T[lang]["vid"]} <bdi dir="ltr">{n}.{k}</bdi>.</strong> '
         f'<span lang="en" dir="ltr">{E(title)} ({E(course[0].split(" (")[0].split(", IIT")[0])}, IIT Kharagpur / NPTEL, {length})</span>\x04{key}\x04</li></ul>',
         f'<h3>{ui["glossary"]}</h3>' + B.glossary_dl([(p(a), p(b)) for a, b in d['gloss']])]
    for j, (q, hint, steps, a) in enumerate(d['tryit'], 1):
        o.append(f'<div id="u{n}-try{j}" class="crs-card crs-worked crs-tryit"><p class="crs-q"><strong>{ui["tryit"]} <bdi dir="ltr">{n}.{j}</bdi>.</strong> {p(q)}</p>'
                 f'<details><summary class="btn">{LAB["hint"][lang]}</summary><p>{p(hint)}</p></details>'
                 f'<details><summary class="btn">{LAB["full"][lang]}</summary><ol>' + ''.join(f'<li>{p(x)}</li>' for x in steps)
                 + f'</ol><p class="crs-ans"><strong>{ans}</strong> {p(a)}</p></details></div>')
    return ''.join(o)


def bank(n, lang, tab, topic):
    en = json.loads((ROOT / f'assets/courses/{CID}/u{n}.en.json').read_text(encoding='utf-8'))
    fe = lambda t: B.sub(tplus.sub_text(t))  # noqa: E731
    f = lambda t: B.sub(tplus.sub_text(tplus.iso(local(t, tab, lang), lang)))  # noqa: E731
    quiz = []
    for z, (q, key, a, b, c, why) in zip(en['quiz'], UNITS[n]['quiz'], strict=True):
        by = {fe(x): x for x in (key, a, b, c)}
        assert z['q'] == fe(q) and by[z['opts'][z['ok']]] == key and z['why'] == fe(why), (n, q)
        opts = [f(by[o]) for o in z['opts']]
        assert len({o.strip().casefold() for o in opts}) == 4, (n, lang, opts)
        quiz.append({**z, 'topic': topic, 'q': f(q), 'opts': opts, 'why': f(why)})
    return dict(quiz=quiz, cards=[dict(f=f(a), b=f(b)) for a, b in UNITS[n]['cards']])


# ---------------------------------------------------------------- page
def build(lang, PAN):
    s, extra = W.git(f'{lang}/{PAGE}'), {}
    s = sync(s, lang)
    calc = W.rd(f'{lang}/Calculus_I.html')
    for name in ('courses.css', 'mobile-fix.css', 'courses.js', 'course-ux.css', 'course-ux.js', 'print-unit.css', 'print-unit.js'):
        m = re.search(r'/' + re.escape(name) + r'\?v=([\w.-]+)', calc)
        if m:
            s = re.sub(r'(/' + re.escape(name) + r'\?v=)[\w.-]+', lambda x: x[1] + m[1], s)
    s = one(r'<link rel="preload" as="style" href="[^"]*video-text\.css[^"]*"[^>]*><noscript class="crit-ns"><link rel="stylesheet" href="[^"]*video-text\.css[^"]*"></noscript>', '', s)
    s = one(r'(assets/courses\.js\?v=[^"]+" defer></script>)', r'\1<script src="../assets/courses/nasa-film.js?v=20261209a" defer></script>', s)
    ver = re.search(r'/check\.js\?v=([\w.-]+)', calc)[1]
    s = s.replace('<!-- SPFB-JS:START -->', f'<script src="../assets/courses/check.js?v={ver}" defer></script><!-- SPFB-JS:START -->', 1)
    s = s.replace('<!-- SPFB:START -->', f'<style id="fluids-check-style">{aero101_bank.CHECK_CSS}</style><!-- SPFB:START -->', 1)
    assert 'fluids-check-style' in s and 'check.js?v=' in s

    short, banks, gloss = {p['id']: p['short'][lang] for p in PAN}, {}, []
    ans = re.search(r'<p class="crs-ans"><strong>(.*?)</strong>', s)[1]
    src_h = course_ux.PU['sources'][lang]
    for n in range(1, 11):
        tab = table(n)
        a = s.index(f'<section class="crs-unit" id="u{n}"'); b = s.index('</section></details>', a)
        x = re.sub(r'<div class="crs-lec">.*?</div>', '', s[a:b], flags=re.S)
        topic = re.sub(r'^[^:]*:\s*', '', plain(re.search(rf'<h2 id="u{n}-h">(.*?)</h2>', s, re.S)[1]), count=1)
        banks[n] = bank(n, lang, tab, topic)
        src = f'../assets/courses/{CID}/u{n}.{lang}.json'
        go = f'<button type="button" class="btn crs-btn crs-go">{TR.START[lang]}</button></div>'
        x = one(r'<h3>([^<]*)</h3><div class="crs-fc"[^>]*>.*?</div><h3>([^<]*)</h3><form\b[^>]*>.*?</form>',
                lambda m: (f'<h3>{m[1]}</h3><div class="crs-deck" data-unit="u{n}" data-src="{src}"><p class="crs-start-lead">{TR.CARDS20[lang]}</p>{go}'
                           f'<h3>{m[2]}</h3><div class="crs-quizapp" data-unit="u{n}" data-src="{src}"><p class="crs-start-lead">{TR.QUEST20[lang]}</p>{go}'), x)
        AND = W.PHYS['and'][lang]
        links = AND.join(f'<a href="#{i}">{E(short[i])}</a>' for i in B.REFRESH[n])
        back = AND.join(f'<a href="{p}#u{u}">' + TR.UNIT_REF[lang].format(c=COURSE[p][lang], u=u) + '</a>' for (_, p), u in B.EARLIER[n])
        ref = '<p class="crs-refresh">' + tidy(TR.REFRESH_LINE[lang], lang).replace('\u00a0', '&nbsp;').format(links=links, back=back) + '</p>'
        i = x.index('</p>', x.index('<p class="crs-print-row">')) + 4
        f = W.films(lang, n)
        for fid, _ in B.UNIT_FILMS[n]:
            who = 'Shankar, R.' if B.FILMS[fid][1] == W.YALE else B.NPTEL[B.FILMS[fid][1]][1]
            f = one(r'(id="cite-apa-' + re.escape(fid) + r'"[^>]*>)[^<]*?\. (?=\(\d{4})', lambda m: m[1] + who + ' ', f)
        x = x[:i] + ref + f + x[i:]
        k = x.rfind('<h3', 0, x.index('<ol class="crs-prac">'))
        x = x[:k] + content(n, lang, tab, ans, extra) + x[k:]
        s = s[:a] + x + s[b:]
        gloss += [(H(local(t, tab, lang), lang), H(local(m, tab, lang), lang)) for t, m in UNITS[n]['gloss']]

    a = s.index('<section id="glossary">'); a = s.index('<dl class="crs-gl">', a); b = s.index('</dl>', a)
    terms = [plain(t).casefold() for t in re.findall(r'<dt>(.*?)</dt>', s[a:b])] + [plain(t).casefold() for t, _ in gloss]
    dup = [t for t, k in Counter(terms).items() if k > 1]
    assert len(terms) == 20 + sum(len(d['gloss']) for d in UNITS.values()) and not dup, (lang, len(terms), dup)
    s = s[:b] + ''.join(f'<dt>{t}</dt><dd>{m}</dd>' for t, m in gloss) + s[b:]

    assert s.count('<!-- OCW:START -->') == 1
    kit = W.toolkit(lang, s, PAN, extra).replace('data-stick="calc"', 'data-stick="water"')
    s = s.replace('<!-- OCW:START -->', kit + '<!-- OCW:START -->')
    s = one(r'(<nav class="cux-toc".*?<ol>)', lambda m: m[1] + f'<li><a class="cux-go" href="#{B.TOOLKIT["id"]}">{TR.TOOLKIT_T[lang]}</a></li>', s)
    s = one(r'(<li><a class="cux-go" href="#rubric">[^<]*</a></li>)(</ol></nav>)', lambda m: f'{m[1]}<li><a href="#sources">{src_h}</a></li>{m[2]}', s)

    # off-site links in the text -> their words and a source number
    en_words = {u: plain(w) for u, w in re.findall(r'<a\b(?=[^>]*\bhref="(https?://[^"]+)")[^>]*>(.*?)</a>', W.git(PAGE), re.S)}
    english = lambda w: re.sub(r'\W+', '', w).casefold()  # noqa: E731
    known = {english(w) for w in en_words.values()}
    a = s.index('<main'); b = s.index('<div class="cux-ribbon cux-ribbon-bottom"')

    def off(m):
        if 'crs-film-poster' in m[0]:
            return m[0]
        url, words = html.unescape(m[1]), m[2]
        u = urlparse(url)
        if u.scheme == 'https' and u.hostname == 'www.savingplanets.com':
            return m[0]
        if u.hostname in ('creativecommons.org', 'www.creativecommons.org'):
            return words
        extra['web:' + url] = lambda lg, u=url: web_entry(lg, u)
        if english(plain(words)) in known or re.fullmatch(r'[\x20-\x7e’–]+', plain(words)):
            w = E(plain(words))
            words = f'<bdi lang="en" dir="ltr">{w}</bdi>' if lang in RTL else f'<span lang="en">{w}</span>'
        return words + f'\x04web:{url}\x04'
    main = re.sub(r'<a\b(?=[^>]*\bhref="(https?://[^"]+)")[^>]*>(.*?)</a>', off, s[a:b], flags=re.S)
    box = (f'<section class="sp-hub sp-stick crs-sources" id="sources" role="doc-endnotes" aria-labelledby="sources-h" data-pagefind-ignore><h2 id="sources-h">{src_h}</h2>'
           f'<p>{TR.SOURCES_LEAD[lang]} <a rel="license noopener" href="{B.CC}"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>.</p><ol class="crs-sources-list"></ol></section>')
    s = s[:a] + main + box + s[b:]
    s, order, gone = W.renumber(s, lang, extra)
    assert not gone
    return s, order, banks


def finish(s, lang):
    s = B.regroup(B.sub_page(tplus.sub_html(tplus.lazy_katex(s))))
    s = s.replace('N_Π', 'N<sub>Π</sub>')
    assert '\x04' not in s and '\x01' not in s
    s, k = re.subn(r'(<!-- CRSREL:END -->)</div>(<section class="sp-hub sp-stick crs-sources".*?</section>)', r'\1\2</div>', s, flags=re.S)
    assert k == 1
    if lang not in RTL:   # 99,600 reads as a decimal on a page that writes 0.0216: thousands get a space, as in the rest of the text
        a = s.index('<main'); b = s.index('id="sources"')
        parts = re.split(r'(<(?:script|style|template|p class="crs-eqtext"|svg)\b.*?</(?:script|style|template|p|svg)>|<[^>]*>)', s[a:b], flags=re.S)
        s = s[:a] + ''.join(p if i % 2 else re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '&nbsp;', p) for i, p in enumerate(parts)) + s[b:]
    if lang == 'it':   # one word for self-check on the whole page (Dec 26 2026), as the rubric already has it
        s = s.replace('Quiz di autoverifica', 'Quiz di autovalutazione')
        assert 'autoverifica' not in s.lower()
    if lang == 'fr':
        s = re.sub(r'(<span class="crs-srcnote">[^<]*Licence): ', r'\1&nbsp;: ', s)
        s = s.replace('Pour approfondir dans le manuel:</strong>', 'Pour approfondir dans le manuel&nbsp;:</strong>')
    return s


def formulas_out(pages):
    """one formula file for the five pages, starting with the English file's own list; the English file stays as it is"""
    en = W.rd(PAGE)
    name = re.search(r'<meta name="crs-kx" content="/?([^"]+)"', en)[1]
    uniq = json.loads(W.rd(name))
    idx = {x: i for i, x in enumerate(uniq)}
    n_en, out = len(uniq), {}
    rx = re.compile(r'<template class="crs-kx">(.*?)</template>', re.S)
    for lang, s in pages.items():
        for x in rx.findall(s):
            if x not in idx:
                idx[x] = len(uniq); uniq.append(x)
        out[lang] = rx.sub(lambda m: f'<template class="crs-kx" data-kx="{idx[m[1]]}"></template>', s)
    data = json.dumps(uniq, ensure_ascii=False, separators=(',', ':'))
    f = f'assets/courses/kx/{PAGE[:-5]}_i18n.{hashlib.sha1(data.encode()).hexdigest()[:10]}.json'
    for old in (ROOT / 'assets/courses/kx').glob(f'{PAGE[:-5]}_i18n.*.json'):
        old.unlink()
    (ROOT / f).write_text(data, encoding='utf-8')
    print(len(uniq), 'formulas,', len(uniq) - n_en, 'not in the English file ->', f)
    return {k: s.replace('</head>', f'<meta name="crs-kx" content="../{f}"></head>', 1) for k, s in out.items()}


def main():
    W.UNIT_FILMS = {n: [(f, TR.FILM_WHY[f]) for f, _ in v] for n, v in B.UNIT_FILMS.items()}
    W.TOOLKIT = {'id': B.TOOLKIT['id'], 'title': dict(en='', **TR.TOOLKIT_T), 'intro': dict(en='', **TR.TOOLKIT_P)}
    W.film_entry = film_entry
    PAN, pages, orders, banks = panels(), {}, {}, {}
    for lang in LANGS:
        pages[lang], orders[lang], banks[lang] = build(lang, PAN)
    pages = {k: finish(s, k) for k, s in B.overlay(W.render(pages)).items()}
    pages = formulas_out(pages)
    urls = lambda s: re.findall(r'<li id="src-\d+" class="crs-srcitem">.*?href="([^"]+)"', s)  # noqa: E731
    want = urls(W.rd(PAGE))
    for lang, s in pages.items():
        got = urls(s)
        assert got == want, (lang, len(got), len(want), [x for x in zip(got, want) if x[0] != x[1]][:2])
        (ROOT / lang / PAGE).write_text(s, encoding='utf-8')
        for n, d in banks[lang].items():
            fr = Counter(re.sub(r'\W+', ' ', c['f'].lower()).strip() for c in d['cards'])
            assert max(fr.values()) == 1, (lang, n, fr.most_common(2))
            (ROOT / f'assets/courses/{CID}/u{n}.{lang}.json').write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(lang, len(got), 'sources, same order as in English; 10 banks')


if __name__ == '__main__':
    main()
