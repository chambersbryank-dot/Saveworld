"""Part of checks.py: the five translated Fluid Mechanics pages and their 50 banks against the approved English page.
run(bad, equations) adds one line to `bad` for each difference in
  - numbers, units' exponents, signs and symbols, block by block, in the whole course text (every heading, line, table cell, caption);
  - formulas (the TeX of every formula, by position) and Lab F's table, recomputed by checks.py;
  - printed equations: each "expression = value" that checks.py has evaluated in English is in the translation, character for character;
  - banks: answer-key positions, source, numbers and symbols of every question, option, explanation and card;
  - the head (description, canonical, hreflang), share links, Google Classroom slots, and interface text against Calculus I."""
import html
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[3]
LANGS, PAGE, SITE = ['fr', 'es', 'ar', 'it', 'he'], 'Fluid_Mechanics.html', 'https://www.savingplanets.com/'
RPM = {'fr': 'tr/min', 'es': 'rpm', 'ar': 'rpm', 'it': 'giri/min', 'he': 'סל״ד'}
# formula changes made on purpose: English words taken out of the TeX, the words are in the caption (tr_course.FORMULA_CAP, PI_CAP)
TEX_OK = {r'\Pi\text{ groups}=n-k': r'N_\Pi=n-k', r'\text{Homologous points: }Q\propto N,\ H\propto N^2,\ P\propto N^3': r'Q\propto N,\ H\propto N^2,\ P\propto N^3',
          r'y_c=(q^2/g)^{1/3}\ \text{(rectangular)}': r'y_c=(q^2/g)^{1/3}', r'y_2/y_1=\tfrac12(\sqrt{1+8Fr_1^2}-1)\ \text{(rectangular)}': r'y_2/y_1=\tfrac12(\sqrt{1+8Fr_1^2}-1)'}
# approved lines that write a number as a word in some languages, or add a "1": English line -> languages (each read and found right, Dec 26 2026)
SAME = {
    'Integrate twice; both starting values are 0.': LANGS,
    'Raise the power by one and divide by it.': ['he'],
    'The least precise factor, 1.2, has 2 significant figures.': ['ar'],   # the Arabic dual
    'Answer: 8 times as much': ['ar'],
    'It becomes 4 times as large.': ['ar'],
}
SAME_START = {'This course gives students a clear, structured path': ['ar', 'he'],   # "the ten units"
              'On a plane surface the resultant force is F = ρg h': ['ar']}         # "h_c is the depth" for "h_c = depth"
OLD_LAB_F = ('0.0417', '0.0333', '0.579', '0.296', '30.0', '20.8')
# scope words that must stand beside the formulas they limit
SCOPE = {'fr': ('homologue', 'hauteur statique', 'canal rectangulaire', 'profondeur hydraulique'), 'es': ('homólogo', 'elevación estática', 'canal rectangular', 'profundidad hidráulica'),
         'ar': ('متناظر', 'رفع ساكن', 'مستطيلة', 'العمق الهيدروليكي'), 'it': ('omolog', 'dislivello statico', 'canale rettangolare', 'profondità idraulica'),
         'he': ('הומולוגי', 'הרמה סטטית', 'תעלה מלבנית', 'עומק ה?הידראולי')}


def text(h):
    h = re.sub(r'<(script|style|template|svg)\b.*?</\1>', '', h, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', '', h))
    return re.sub(r'[ \t\n]+', ' ', re.sub('[\u200e\u200f\u2066-\u2069]', '', t)).strip()


def flatnum(t):
    """thousands without separator: 99,600 = 99 600 = 99600"""
    return re.sub(r'(?<=\d)[,\u00a0\u202f](?=\d{3}(?!\d))', '', t)


def sig(t, lang='en'):
    """what must survive a translation: numbers, and the symbols that carry mathematics (not hyphens, slashes in words, or brackets)"""
    t = flatnum(t).replace(RPM.get(lang, 'rpm'), 'rpm').replace('\u00a0', ' ')
    return Counter(re.findall(r'\d+(?:\.\d+)?', t)) + Counter(re.findall(r'[₀-₉⁰¹²³⁴⁵⁶⁷⁸⁹⁻√πρμνσηψωθδβεΔΣ×∝≈=−%½∂∇°<>]', t))


def blocks(page):
    """(tag, text) of every innermost heading, line, cell, caption and term of the course text, in order"""
    a = page.index('<main'); b = page.index('id="sources"')
    x = re.sub(r'<(script|style|svg)\b.*?</\1>', '', page[a:b], flags=re.S)
    x = re.sub(r'<sup class="crs-cite">.*?</sup>', '', x, flags=re.S)
    x = re.sub(r'<section id="glossary">.*?</section>', '', x, flags=re.S)
    x = re.sub(r'<nav\b.*?</nav>', '', x, flags=re.S)
    x = re.sub(r'<div class="crs-fs">.*?</div><h3>', '<h3>', x, flags=re.S)   # the formula sheet: checked as TeX
    return [(m[1], text(m[2])) for m in re.finditer(r'<(p|li|td|th|h[1-4]|figcaption|summary|dt|dd)\b[^>]*>((?:(?!<(?:p|li|td|th|h[1-4]|figcaption|summary|dt|dd|ul|ol|table|div|details)\b).)*?)</\1>', x, re.S)]


def ordered(b):
    return [x for x in b if x[0] not in ('dt', 'dd')]


def lists(b):
    """the unit glossaries are sorted by each language's own alphabet, so their lines are compared as a set"""
    return [t for k, t in b if k == 'dd']


def tex(page):
    kx = json.loads((ROOT / re.search(r'name="crs-kx" content="(?:\.\./|/)?([^"]+)"', page)[1]).read_text(encoding='utf-8'))
    return [html.unescape(re.search(r'x-tex">(.*?)</annotation>', kx[int(i)], re.S)[1]) for i in re.findall(r'data-kx="(\d+)"', page)]


def glossary(page):
    a = page.index('<section id="glossary">')
    return re.findall(r'<dt>(.*?)</dt>\s*<dd>(.*?)</dd>', page[a:page.index('</section>', a)], re.S)


def run(bad, equations, labf):
    en = (ROOT / PAGE).read_text(encoding='utf-8')
    EA, ET, EG = blocks(en), tex(en), glossary(en)
    EB = ordered(EA)
    n_block = n_eq = n_bank = 0
    rows = {}
    for lang in LANGS:
        page = (ROOT / lang / PAGE).read_text(encoding='utf-8')
        calc = (ROOT / lang / 'Calculus_I.html').read_text(encoding='utf-8')
        no = lambda m, lang=lang: bad.append(f'{lang}: {m}')  # noqa: E731
        start = len(bad)
        # course text, block by block
        LA = blocks(page)
        LB = ordered(LA)
        if [t for t, _ in LB] != [t for t, _ in EB]:
            k = next((i for i, (p, q) in enumerate(zip(LB, EB)) if p[0] != q[0]), min(len(LB), len(EB)))
            no(f'the page has other blocks than the English page ({len(LB)}, {len(EB)}) from block {k}: {LB[k:k + 1]} / {EB[k:k + 1]}')
        many = lambda ts, lg: sorted(sorted(sig(t, lg).elements()) for t in ts)  # noqa: E731
        if many(lists(LA), lang) != many(lists(EA), 'en'):
            no('unit glossaries: numbers or symbols differ')
        for (_, x), (_, e) in zip(LB, EB):
            n_block += 1
            if lang in SAME.get(e, ()) or any(e.startswith(k) and lang in v for k, v in SAME_START.items()):
                continue
            if lang in ('ar', 'he') and sig(x, lang) != sig(e):   # Physics I is "Physics 1" there
                e = re.sub(r'\b(Physics|Calculus|Aerodynamics) (I{1,3})\b', lambda m: f'{m[1]} {len(m[2])}', e)
            if sig(x, lang) != sig(e):
                no(f'numbers or symbols differ: {e[:110]} || {x[:110]} || {dict(sig(e) - sig(x, lang))} / {dict(sig(x, lang) - sig(e))}')
            if e and not x:
                no(f'empty: {e[:80]}')
        LG = glossary(page)
        if len(LG) != len(EG) or sorted(sorted(sig(text(d), lang).elements()) for _, d in LG) != sorted(sorted(sig(text(d)).elements()) for _, d in EG):
            no('course glossary: terms, numbers or symbols differ')
        # formulas
        if tex(page) != [TEX_OK.get(t, t) for t in ET]:
            no(f'formulas differ: {[(x, e) for x, e in zip(tex(page), ET) if x != TEX_OK.get(e, e)][:3]} ({len(tex(page))}, {len(ET)})')
        # Lab F
        a = page.index('id="labF"'); lab = page[a:page.index('crs-planet-s', a)]
        body = lab[lab.index('<tbody>'):lab.index('</tbody>')]
        cells = [[text(c) for c in re.findall(r'<td>(.*?)</td>', r, re.S)] for r in re.findall(r'<tr>(.*?)</tr>', body, re.S)]
        if [r[1:] for r in cells] != [r[1:] for r in labf] or [re.match(r'\d+', r[0])[0] for r in cells] != [re.match(r'\d+', r[0])[0] for r in labf]:
            no(f'Lab F table: {cells}, computed {labf}')
        for old in OLD_LAB_F:
            if re.search(rf'(?<![\d.]){re.escape(old)}(?!\d)', text(lab)):
                no(f'Lab F still shows {old}')
        # printed equations, character for character
        flat = re.sub(r'\s', '', flatnum(text(page[page.index('<main'):])).replace(RPM[lang], 'rpm'))
        for q in equations['page']:
            n_eq += 1
            if re.sub(r'\s', '', flatnum(q)) not in flat:
                no(f'printed equation missing: {q}')
        # scope of the affinity laws (Unit 8), and Fr with A/T, Manning with A/P, rectangular scope (Unit 10)
        u = {n: text(page[page.index(f'<section class="crs-unit" id="u{n}"'):page.index('</section></details>', page.index(f'<section class="crs-unit" id="u{n}"'))]) for n in (8, 10)}
        for n, words, least in ((8, SCOPE[lang][:2], 5), (10, SCOPE[lang][2:], 3)):
            for w in words:
                if len(re.findall(w, u[n], re.I)) < least:
                    no(f'Unit {n}: "{w}" stands {len(re.findall(w, u[n], re.I))} times, expected {least} or more')
        for f in ('Fr = V/√(gyh)', 'yh = A/T', 'Rh = A/P', 'Fr₁ = V₁/√(gy₁)', 'Q²T/(gA³) = 1'):
            if f not in u[10]:
                no(f'Unit 10: {f} missing')
        # banks
        for n in range(1, 11):
            z, e = (json.loads((ROOT / f'assets/courses/fluids/u{n}.{x}.json').read_text(encoding='utf-8')) for x in (lang, 'en'))
            if len(z['quiz']) != 20 or len(z['cards']) != 20:
                no(f'u{n}: {len(z["quiz"])} questions, {len(z["cards"])} cards')
            for i, (p, q) in enumerate(zip(z['quiz'], e['quiz']), 1):
                n_bank += 1
                if (p['ok'], p['type'], p['src'], p['srcName'], len(p['opts'])) != (q['ok'], q['type'], q['src'], q['srcName'], 4):
                    no(f'u{n} question {i}: key, type or source differs')
                if len({text(o).casefold() for o in p['opts']}) != 4:
                    no(f'u{n} question {i}: two options are the same')
                for x, y in ((p['q'], q['q']), (p['why'], q['why']), *zip(p['opts'], q['opts'])):
                    if sig(text(x), lang) != sig(text(y)) or not text(x):
                        no(f'u{n} question {i}: numbers or symbols differ: {text(y)[:80]} || {text(x)[:80]}')
            for p, q in zip(z['cards'], e['cards']):
                n_bank += 1
                if sig(text(p['f']), lang) != sig(text(q['f'])) or sig(text(p['b']), lang) != sig(text(q['b'])):
                    no(f'u{n} card: numbers or symbols differ: {text(q["f"])[:60]} || {text(p["f"])[:60]} | {text(p["b"])[:60]}')
            flat = re.sub(r'\s', '', flatnum(' '.join(text(p['why']) for p in z['quiz'])))
            for q in equations[n]:
                n_eq += 1
                if re.sub(r'\s', '', flatnum(q)) not in flat:
                    no(f'u{n} bank: printed equation missing: {q}')
        # head
        d = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', page)[1])
        if not 70 <= len(d) <= 155:
            no(f'description has {len(d)} characters')
        if re.search(r'rel="canonical" href="([^"]+)"', page)[1] != f'{SITE}{lang}/{PAGE}':
            no('canonical')
        alt = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', page))
        if alt != {'en': SITE + PAGE, 'x-default': SITE + PAGE, **{x: f'{SITE}{x}/{PAGE}' for x in LANGS}}:
            no(f'hreflang: {alt}')
        m = re.search(r'<html\b([^>]*)>', page)[1]
        if f'lang="{lang}"' not in m or ('dir="rtl"' in m) != (lang in ('ar', 'he')):
            no(f'html tag: {m}')
        # interface blocks: the same markup and words as on Calculus I
        bar = lambda s: re.sub(r'(?:text|title)=[^"&]*', 'T', re.sub(r'Calculus_I|Fluid_Mechanics', 'PAGE', re.search(r'<section class="share-bar".*?</section>', s, re.S)[0]))  # noqa: E731
        strip = lambda s: re.sub(r'(data-(?:title|text)|href="mailto)[^ >]*', '', bar(s))  # noqa: E731
        if strip(page) != strip(calc):
            no('share bar differs from Calculus I')
        for rx, name in ((r'<p class="sol-top">.*?</p>', 'Back to top'), (r'<p class="crs-print-row">.*?</p>', 'print label'), (r'data-gc-body="[^"]*"', 'Classroom text')):
            if len(set(re.findall(rx, page, re.S)) - set(re.findall(rx, calc, re.S)) - ({x for x in re.findall(rx, page, re.S) if 'data-unit' in x})):
                no(f'{name} differs from Calculus I')
        for x in re.findall(r'(?:url|u)=(https?%3A%2F%2Fwww\.savingplanets\.com[^&"]*)', page) + re.findall(r'data-gc-url="([^"]*)"', page):
            if not unquote(x).startswith(f'{SITE}{lang}/{PAGE}'):
                no(f'share or Classroom link to another page: {unquote(x)}')
        if len(re.findall(r'<div class="gc-slot"', page)) != len(re.findall(r'<div class="gc-slot"', en)):
            no('Classroom slots: other number than in English')
        if lang == 'it' and ('autoverifica' in page.lower() or page.count('Quiz di autovalutazione') < 10):
            no('self-check label is not "autovalutazione" everywhere')
        for x in re.findall(r'(?:src|href)="((?!https?:|#|mailto:|/|data:)[^"?#]+)', page) + re.findall(r'data-src="([^"]+)"', page):
            if not (ROOT / lang / x).exists():
                no(f'missing file: {x}')
        rows[lang] = len(bad) - start
    return f'five translated pages: {n_block} text blocks, {5 * len(ET)} formulas, {n_bank} questions and cards in 50 banks and {n_eq} printed equations match the English; Lab F, scope wording, head, share and Classroom links checked'
