#!/usr/bin/env python3
"""Circuits (ENGR 214) translation pass, finishing steps (Dec 20 2026; owner OK on the English, Dec 20 10:13 HST).

    NODE_PATH=/opt/npm-tools/node_modules python3 scripts/tplus.py circuits
    NODE_PATH=/opt/npm-tools/node_modules python3 scripts/circuits-language-finish.py

tplus.py builds the six pages from the stage A shell (CFG['base'], Dec 16), with the five other languages filled from
scripts/courses/circuits_plus/tr_*.py. Three site-wide passes ran on the live pages after that base, so this script
keeps them:

1. Later site-wide passes, re-applied on the rebuilt page: the course keywords tag of #782 and the top navigation with
   the Future Programs row of #798 are copied from the page as it is on main (MAIN_REF); the stylesheet versions are
   those of Calculus I in the same language (courses.css / mobile-fix.css ?v=20261219c); the hero title line is main's ("Circuits (ENGR 214)", as
   approved). The refreshed critical CSS of #825 comes from running scripts/build-critical.py --only Circuits.html
   afterwards (it also turns the stylesheet links into preload + noscript, as on every other page). The Template+
   scripts the content needs (quiz checker, film player, feedback form) stay as tplus.py wrote them; the fr, es, ar,
   it and he pages on main are the design-only pages, which never had them. Checked on the English page: inside <main>
   the rebuild differs from main only in the title line and the "Algebra you need" lines that now separate words from
   formulas.
2. KaTeX cache. Formulas 11, 12, 15, 16 and 22 have words inside \\text ("out", "around a loop", "branches",
   "source into", "mesh", "adj", "sources", "at"). The English page keeps its cache (Circuits.f8a03f9bb2.json); each
   other language gets its own (Circuits.<first 10 hex of SHA-1>.json) with those five formulas localized, as Statics,
   Differential Equations and Linear Algebra have. KaTeX strict "ignore" (non-Latin text) and the 0.18 class names of the
   vendored CSS, as scripts/diffeq-rtl-finish.py; checked to reproduce the English cache byte for byte first.
3. The plain-text line under those formulas (p.crs-eqtext) and the "KCL" / "KVL" figure captions, which the base pages
   never translated, in the page's language.
4. The textbook line's "Published 2016" in the page's language (the stage A base predates the shell-builder fix of
   Dec 20; same wording as scripts/course-shell-data.py published_text). `--published-only` applies just this step to
   the pages as they are, without a rebuild.
Order: tplus.py circuits, then this script, then build-critical.py --only Circuits.html. Safe to rerun after tplus.py.
"""
import hashlib
import json
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
PAGE = 'Circuits.html'
STEM = PAGE[:-5]
MAIN_REF = os.environ.get('MAIN_REF', '62f17d9e')   # origin/main when the translation pass started
EN_KX = 'assets/courses/kx/Circuits.f8a03f9bb2.json'
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
NODE_PATH = os.environ.get('NODE_PATH', '/opt/npm-tools/node_modules')
MAP = {'base': 'katex-base', 'strut': 'katex-strut', 'sizing': 'katex-sizing'}
META = re.compile(r'<meta name="crs-kx" content="[^"]*">')
TITLE = re.compile(r'<span class="crs-t-line crs-t-line2">.*?</span>', re.S)
KEYWORDS = re.compile(r'<meta name="keywords" content="[^"]*">')
NAV = re.compile(r'<nav id="topnav">.*?</nav>', re.S)


def T(*x):
    return dict(zip(LANGS[1:], x))


# index -> (English TeX, {lang: TeX})
KX = {
    11: (r'\sum i_{\text{out}}=0', {l: rf'\sum i_{{\text{{{w}}}}}=0' for l, w in T('sortant', 'saliente', 'خارج', 'uscente', 'יוצא').items()}),
    12: (r'\sum v=0\ \text{around a loop}', {l: rf'\sum v=0\ \text{{{w}}}' for l, w in T(
        'le long d’une maille', 'en una malla', 'حول عروة', 'lungo una maglia', 'סביב לולאה').items()}),
    15: (r'\sum_{\text{branches}}\frac{v_n-v_k}{R_{nk}}=i_{\text{source into }n}', {l: rf'\sum_{{\text{{{b}}}}}\frac{{v_n-v_k}}{{R_{{nk}}}}=i_{{\text{{{s} }}n}}' for l, (b, s) in T(
        ('branches', 'source vers'), ('ramas', 'fuente hacia'), ('الفروع', 'المصدر إلى'), ('rami', 'sorgente verso'), ('ענפים', 'מקור אל')).items()}),
    16: (r'\sum_{\text{mesh}} R\,(i_m-i_{\text{adj}})=\sum v_{\text{sources}}', {l: rf'\sum_{{\text{{{m}}}}} R\,(i_m-i_{{\text{{{a}}}}})=\sum v_{{\text{{{s}}}}}' for l, (m, a, s) in T(
        ('maille', 'voisine', 'sources'), ('malla', 'vecina', 'fuentes'), ('العروة', 'المجاورة', 'المصادر'), ('maglia', 'adiacente', 'sorgenti'),
        ('לולאה', 'שכנה', 'מקורות')).items()}),
    22: (r'P_{\max}=\frac{V_{Th}^2}{4R_{Th}}\ \text{at}\ R_L=R_{Th}', {l: rf'P_{{\max}}=\frac{{V_{{Th}}^2}}{{4R_{{Th}}}}\ \text{{{w}}}\ R_L=R_{{Th}}' for l, w in T(
        'pour', 'con', 'عند', 'con', 'כאשר').items()}),
}


def R(s):
    return f'<bdi dir="rtl">{s}</bdi>'


# plain-text line under each formula (the paragraph is dir="ltr"; ar and he wrap it in <bdi dir="ltr">)
EQ = {
    '∑ iₒᵤₜ=0': T('∑ i_(sortant)=0', '∑ i_(saliente)=0', '∑ i_(' + R('خارج') + ')=0', '∑ i_(uscente)=0', '∑ i_(' + R('יוצא') + ')=0'),
    '∑ v=0 around a loop': T('∑ v=0 le long d’une maille', '∑ v=0 en una malla', '∑ v=0 ' + R('حول عروة'), '∑ v=0 lungo una maglia', '∑ v=0 ' + R('סביב לולאה')),
    '∑_(branches)(vₙ-vₖ)/(Rₙₖ)=i_(source into n)': T('∑_(branches)(vₙ-vₖ)/(Rₙₖ)=i_(source vers n)', '∑_(ramas)(vₙ-vₖ)/(Rₙₖ)=i_(fuente hacia n)',
                                                   '∑_(' + R('الفروع') + ')(vₙ-vₖ)/(Rₙₖ)=i_(' + R('المصدر إلى') + ' n)',
                                                   '∑_(rami)(vₙ-vₖ)/(Rₙₖ)=i_(sorgente verso n)', '∑_(' + R('ענפים') + ')(vₙ-vₖ)/(Rₙₖ)=i_(' + R('מקור אל') + ' n)'),
    '∑ₘₑₛₕ R (iₘ-i_(adj))=∑ v_(sources)': T('∑_(maille) R (iₘ-i_(voisine))=∑ v_(sources)', '∑_(malla) R (iₘ-i_(vecina))=∑ v_(fuentes)',
                                           '∑_(' + R('العروة') + ') R (iₘ-i_(' + R('المجاورة') + '))=∑ v_(' + R('المصادر') + ')',
                                           '∑_(maglia) R (iₘ-i_(adiacente))=∑ v_(sorgenti)',
                                           '∑_(' + R('לולאה') + ') R (iₘ-i_(' + R('שכנה') + '))=∑ v_(' + R('מקורות') + ')'),
    'Pₘₐₓ=(V_(Th)²)/(4R_(Th)) at R<sub>L</sub>=R_(Th)': T('Pₘₐₓ=(V_(Th)²)/(4R_(Th)) pour R<sub>L</sub>=R_(Th)', 'Pₘₐₓ=(V_(Th)²)/(4R_(Th)) con R<sub>L</sub>=R_(Th)',
                                                         'Pₘₐₓ=(V_(Th)²)/(4R_(Th)) ' + R('عند') + ' R<sub>L</sub>=R_(Th)',
                                                         'Pₘₐₓ=(V_(Th)²)/(4R_(Th)) con R<sub>L</sub>=R_(Th)',
                                                         'Pₘₐₓ=(V_(Th)²)/(4R_(Th)) ' + R('כאשר') + ' R<sub>L</sub>=R_(Th)'),
}
CAPS = {
    '<figcaption>KCL</figcaption>': T('Loi des nœuds', 'LCK', 'قانون كيرشوف للتيار', 'LKC', 'חוק הזרמים של קירכהוף'),
    '<figcaption>KVL</figcaption>': T('Loi des mailles', 'LTK', 'قانون كيرشوف للجهد', 'LKT', 'חוק המתחים של קירכהוף'),
}


def kfix(s):
    return re.sub(r'class="([^"]*)"', lambda m: 'class="' + ' '.join(MAP.get(t, t) for t in m.group(1).split(' ')) + '"', s)


def render(texs):
    js = ("const k=require('katex');let s='';process.stdin.on('data',c=>s+=c).on('end',()=>{"
          "process.stdout.write(JSON.stringify(JSON.parse(s).map(t=>k.renderToString(t,{displayMode:true,"
          "output:'htmlAndMathml',throwOnError:true,strict:'ignore'}))))});")
    r = subprocess.run(['node', '-e', js], input=json.dumps(texs), capture_output=True, text=True, check=True,
                       env=dict(os.environ, NODE_PATH=NODE_PATH))
    return [kfix(x) for x in json.loads(r.stdout)]


def tex_of(rec):
    return re.search(r'<annotation encoding="application/x-tex">(.*?)</annotation>', rec, re.S).group(1)


PUB = re.compile(r'<bdi dir="ltr">(Published \d{4}(?:, revised \d{4})?)</bdi>')


def localize_published(s, l):
    import importlib.util
    spec = importlib.util.spec_from_file_location('shell_data', os.path.join(ROOT, 'scripts', 'course-shell-data.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return PUB.sub(lambda m: mod.published_text(m.group(1), l), s)


def path(l):
    return PAGE if l == 'en' else f'{l}/{PAGE}'


def main():
    en_recs = json.load(open(EN_KX, encoding='utf8'))
    for i, (en, _) in KX.items():
        assert tex_of(en_recs[i]) == en, (i, tex_of(en_recs[i]))
    assert render([KX[11][0]])[0] == en_recs[11], 'local KaTeX does not reproduce the English cache'
    for l in LANGS:
        s = open(path(l), encoding='utf8').read()
        live = subprocess.check_output(['git', 'show', f'{MAIN_REF}:{path(l)}']).decode('utf8')
        kw = KEYWORDS.search(live).group(0)
        if KEYWORDS.search(s):  # the stage A base still had the old Kids Planet Map tag in fr, es, ar, it, he
            s = KEYWORDS.sub(lambda m: kw, s, count=1)
        else:                   # tplus.py drops the tag (#753); main has it just before og:title (#782)
            assert s.count('<meta property="og:title"') == 1, l
            s = s.replace('<meta property="og:title"', kw + '\n<meta property="og:title"', 1)
        for rx in (NAV, TITLE):
            assert len(rx.findall(s)) == 1 and len(rx.findall(live)) == 1, (l, rx.pattern)
            s = rx.sub(lambda m: rx.search(live).group(0), s, count=1)
        calc1 = subprocess.check_output(['git', 'show', f'{MAIN_REF}:' + path(l).replace(PAGE, 'Calculus_I.html')]).decode('utf8')
        for css in ('courses.css', 'mobile-fix.css'):  # the Calculus I master's versions in the same language
            v = re.search(rf'assets/{re.escape(css)}\?v=([0-9A-Za-z]+)', calc1).group(1)
            s = re.sub(rf'(assets/{re.escape(css)}\?v=)[0-9A-Za-z]+', lambda m: m.group(1) + v, s)
        if l != 'en':
            s = localize_published(s, l)
            for en, loc in EQ.items():
                n = s.count(en)
                assert n == 1 or loc[l] in s, (l, en, n)
                s = s.replace(en, loc[l])
            for en, loc in CAPS.items():
                s = s.replace(en, f'<figcaption>{loc[l]}</figcaption>')
            recs = list(en_recs)
            idx = list(KX)
            for i, rec in zip(idx, render([KX[i][1][l] for i in idx])):
                recs[i] = rec
            data = json.dumps(recs, ensure_ascii=False, separators=(',', ':'))
            name = f'assets/courses/kx/{STEM}.{hashlib.sha1(data.encode()).hexdigest()[:10]}.json'
            with open(name, 'w', encoding='utf8') as f:
                f.write(data)
            assert META.search(s), l
            s = META.sub(f'<meta name="crs-kx" content="../{name}">', s)
            print(l, 'kx', name)
        open(path(l), 'w', encoding='utf8').write(s)


if __name__ == '__main__':
    import sys
    if '--published-only' in sys.argv:
        for l in LANGS[1:]:
            t = open(path(l), encoding='utf8').read()
            open(path(l), 'w', encoding='utf8').write(localize_published(t, l))
    else:
        main()
