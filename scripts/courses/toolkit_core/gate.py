#!/usr/bin/env python3
"""TOOLKIT-001 regression gate for the four general toolkit panels. Run it before review of every course build or translation that has one of them.

    NODE_PATH=<folder with katex 0.18.2> python3 scripts/courses/toolkit_core/gate.py            check, exit 1 on any problem
    ... gate.py --table            the same, with the six-column table
    ... gate.py --write-inventory  after a page or language is added on purpose
    ... gate.py --accept NAME ...  after a reviewer has read the named changed texts against the law; records them in reviewed.json, and nothing else

1 science    each statement, number and condition of the four source panels, and each number in a course's own paragraph, is worked out again here
2 pages      every published panel, in every language, is the source plus this course's own paragraph, compared as HTML without decoding; formula, text line under it, and
             left-to-right marks included; pages are found by reading them, and one that is not in inventory.json is a failure
3 builders   the panels each course builder really hands to the page, after its own changes
4 old lines  none of the withdrawn statements stands anywhere in a course page
5 words      claims.py reads each proportion on each published page: factors, powers, the quantities said to be fixed, and what is measured
6 reviewed   reviewed.json holds the SHA-256 of every text that was read against the law, exactly as stored: shared panels (title and formula too), course paragraphs, and
             the titles, headings and labels around them on the pages. Any change, in the source, on the pages or in both together, needs a new reading
7 plants     damaged copies must be caught

Fingerprints, 31 December 2026: until 1c418c41 they were made from text without its tags, cut to 16 digits, and V<sub>e</sub> to V<sup>e</sup> went unseen. They were
made again once from the exact texts, after all 187 old ones had matched and with no source text or page changed; the entries under "frame/" are new."""
import json
import math
import re
import subprocess
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import toolkit_core as K  # noqa: E402
import toolkit_core.claims as C  # noqa: E402

INV = K.HERE / 'inventory.json'
rows, bad = [], []


def row(where, item, pub, calc, ok):
    rows.append((where, item, str(pub), str(calc), bool(ok)))
    if not ok:
        bad.append(f'{where}: {item}: {pub} / {calc}')
    return bool(ok)


def integral(f, a, b, n=2000):   # Simpson
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + (2 * i + 1) * h) for i in range(n // 2)) + 2 * sum(f(a + 2 * i * h) for i in range(1, n // 2)))


def text(p, lang):
    """all words and formulas of a source panel in one language"""
    return '\n'.join(str(K.L(v, lang)) for v in K.texts(p, None).values())


# what each language must say: conditions that made the old lines wrong when they were missing
NEED = {
    'tk-explog': ['x > 0', 'a > 0', 'b > 0', 'ln(a/b) = ln a − ln b', 'x ≠ 0', 'y > 0', 'x² = |x|²', '2 ln|x| + ½ ln y', 'A = ±e^C', 'y = 0', 'y′ = ky'],
    'tk-prop': ['½ρAv³', 'g = GM/r²', 'T ≈ 2π√(L/g)', 'T = 2π√(m/k)', 'P ∝ A ∝ r²', 'g ∝ 1/r²'],
    'tk-antideriv': ['v(t) = v₀ + ∫₀ᵗ a(s) ds', 'x(t) = x₀ + ∫₀ᵗ v(s) ds', 'Δx', 'W = ∫F·dr', '+½kx²', '−½kx²', 'n = −1', 't > 0', '∫dt/t = ln|t| + C', '9 m', '1.0 J'],
    'tk-heat': ['q = mcΔT', 'ΔT = T₂ − T₁', 'q = m∫c dT', 'q₁ + q₂ = 0', '+10.5 kJ', '0.44 J/(g·°C)', '4.78 °C', 'q = −200 J', '1.5 J/(g·°C)', '30.0 °C']}
WORDS = {   # conditions said in words: en fr es ar it he
    'tk-prop': [('fixed air density', 'masse volumique de l’air ρ et aire A fixes', 'densidad del aire ρ y área A fijas', 'ثبات كثافة الهواء', 'densità dell’aria ρ e area A fisse', 'צפיפות האוויר ρ והשטח A קבועים'),
                ('same power coefficient', 'même coefficient de puissance', 'mismo coeficiente de potencia', 'وبمعامل القدرة نفسه', 'stesso coefficiente di potenza', 'אותו מקדם הספק'),
                ('small swings', 'petites oscillations', 'oscilaciones pequeñas', 'التأرجحات الصغيرة', 'piccole oscillazioni', 'בתנודות קטנות'),
                ('ideal spring', 'ressort idéal', 'resorte ideal', 'نابض مثالي', 'molla ideale', 'קפיץ אידיאלי'),
                ('Outside a spherical body', 'l’extérieur d’un corps sphérique', 'Fuera de un cuerpo esférico', 'خارج جسم كروي', 'l’esterno di un corpo sferico', 'מחוץ לגוף כדורי')],
    'tk-antideriv': [('signed area', 'aire algébrique', 'área con signo', 'المساحة ذات الإشارة', 'area con segno', 'השטח המסומן'), ('natural length', 'longueur naturelle', 'longitud natural', 'طوله الطبيعي', 'lunghezza naturale', 'מאורכו הטבעי')],
    'tk-heat': [('no change of phase', 'Sans changement d’état', 'Sin cambio de fase', 'من دون تغيّر في الطور', 'Senza cambiamento di fase', 'בלי שינוי פאזה'),
                ('taken up by the cup', 'absorbée par le gobelet', 'absorbe el vaso', 'يمتصه الكأس', 'assorbito dal bicchiere', 'שהכוס קולטת')]}
# withdrawn statements, as they stood in one of the six languages; none may come back
OLD = ['2 ln x + ½ ln y', 'P ∝ area ∝ r²', 'q_lost = −q_gained', 'v = v₀ + ∫a dt', 'W = ∫F dx', 'wind power ∝ v³, gravity', 'puissance du vent ∝ v³, gravité', 'potencia del viento ∝ v³, gravedad', 'قدرة الرياح ∝ v³، والجاذبية',
       'potenza del vento ∝ v³, gravità', 'הספק הרוח ∝ v³, כבידה', 'ln|t| + C holds']


# every number in the courses' own paragraphs (extras.json): course, panel, the words on the page, the value, decimals shown
OWN = [('Aerospace_Structures', 'tk-explog', 't = 8^(1/3) = 2', 8 ** (1 / 3), 0), ('Avionics_Systems_Engineering', 'tk-explog', 'r = 8^(1/3) = 2', 8 ** (1 / 3), 0),
       ('Avionics_Systems_Engineering', 'tk-explog', 'R = 1/2.718 = 0.368', math.exp(-1), 3), ('Avionics_Systems_Engineering', 'tk-explog', '10 log₁₀ 100 = 20', 10 * math.log10(100), 0),
       ('Avionics_Systems_Engineering', 'tk-prop', '100', 10 ** 2, 0), ('Heat_Transfer', 'tk-explog', 'r = 8^(1/3) = 2', 8 ** (1 / 3), 0), ('Heat_Transfer', 'tk-explog', 'e = 2.718', math.e, 3),
       ('Heat_Transfer', 'tk-prop', '16', 2 ** 4, 0), ('Numerical_Methods', 'tk-explog', 't = 8^(1/3) = 2', 8 ** (1 / 3), 0), ('Numerical_Methods', 'tk-explog', 'n = ln 0.001/ln 0.5 = 9.97', math.log(.001) / math.log(.5), 2),
       ('Numerical_Methods', 'tk-prop', '1/4', 1 / (1 / 2) ** 2, 0), ('Orbital_Mechanics', 'tk-explog', 'r = 8^(1/3) = 2', 8 ** (1 / 3), 0), ('Probability_Statistics', 'tk-explog', 't = 8^(1/3) = 2', 8 ** (1 / 3), 0),
       ('Probability_Statistics', 'tk-explog', 'n = ln 0.05/ln 0.98 = 148.3', math.log(.05) / math.log(.98), 1), ('Propulsion', 'tk-explog', '10^0.2857 = 1.93', 10 ** (.4 / 1.4), 2),
       ('Propulsion', 'tk-explog', '= 10^0.2857', .4 / 1.4, 4), ('Propulsion', 'tk-explog', '1.8^3.5 = 7.82', 1.8 ** (1.4 / .4), 2), ('Spacecraft_Design', 'tk-explog', 'r = 8^(1/3) = 2', 8 ** (1 / 3), 0),
       ('Spacecraft_Design', 'tk-explog', '10 log₁₀ 100 = 20', 10 * math.log10(100), 0), ('Spacecraft_Design', 'tk-prop', '16', 2 ** 4, 0), ('Sustainable_Aviation', 'tk-explog', 'r = 8^(1/3) = 2', 8 ** (1 / 3), 0),
       ('Sustainable_Aviation', 'tk-explog', 'n = ln 2/ln 1.03 = 0.69315', math.log(2), 5), ('Sustainable_Aviation', 'tk-explog', '0.69315/0.029559', math.log(1.03), 6),
       ('Sustainable_Aviation', 'tk-explog', '= 23.4', math.log(2) / math.log(1.03), 1), ('Sustainable_Aviation', 'tk-explog', '10 log₁₀ 2 = 3.01', 10 * math.log10(2), 2)]

def own_numbers(extras):
    clean = lambda x: K.norm(x).replace('٫', '.')  # noqa: E731
    nums = lambda x: sorted(n.replace(',', '.') for n in re.findall(r'\d+(?:[.,]\d+)?', clean(x)))  # noqa: E731
    for page, pid, pub, val, dec in OWN:
        shown = re.findall(r'\d+(?:\.\d+)?', pub)[-1]; there = [g for g, t in extras[page][pid].items() if pub.replace(' ', '') in clean(t).replace(',', '.').replace(' ', '')]
        row(f'{page} {pid}, course paragraph', pub, shown, f'{val:.{dec}f}', f'{val:.{dec}f}' == shown and len(there) == len(extras[page][pid]))
    diff = [f'{p} {i} {g}' for p, v in extras.items() for i, t in v.items() for g in t if nums(t[g]) != nums(t['en'])]
    row('extras.json', 'numbers of every course paragraph, each translation against the English', 'the same', '; '.join(diff) or 'the same', not diff)


REVIEWED = K.HERE / 'reviewed.json'


def paragraph(x, page, pid):
    """the course's own paragraph of a published panel, as the reader sees it"""
    e = [K.norm(x[a:b]) for n, a, b in K.slots(x) if n.startswith('explain')]
    return e[min(K.AFTER.get(pid, len(e) - 1), len(e) - 1)] if e else ''


def shared_text(x, key):
    """question and answer of one item of a published tk-prop panel"""
    t = {n: K.norm(x[a:b]) for n, a, b in K.slots(x)}; k, j = key
    return ' '.join((t[f'exq{j + 1}'], t[f'exa{j + 1}']) if k == 'ex' else (t[f'prac{j}.0'], t[f'prac{j}.2']) if k == 'pr' else (t['good'],))


def mark(x):
    """the fingerprint of a reviewed text: SHA-256 of the text exactly as it is stored, tags, signs, spaces and all. Nothing is normalised first, because
    whatever is normalised away can be changed unseen (V<sub>e</sub> to V<sup>e</sup>, found by ChatGPT in 1c418c41)."""
    import hashlib
    return hashlib.sha256(x.encode('utf-8')).hexdigest()


def reviewed_texts(src, extras):
    """{name: exact text} of all that a scientific reviewer has read: the shared panels with title and formula, and each course's own paragraph"""
    out = {f'shared/{i}/{g}': json.dumps({'title': K.L(src[i]['title'], g), 'tex': src[i]['tex'], **{k: K.L(v, g) for k, v in K.texts(src[i], None).items()}}, ensure_ascii=False) for i in K.IDS for g in K.LANGS}
    out.update({f'{p}/{i}/{g}': t for p, v in extras.items() for i, d in v.items() for g, t in d.items()})
    return out


def frames(pg):
    """{name: frame}: the usual one of each panel and language, and one under the page's own name wherever a page differs from it (Statics has its own
    button and heading words). Only the kind of space is made equal, as in K.same. A page that starts to differ gets a new name, which nobody has read yet."""
    import collections
    got, out = collections.defaultdict(dict), {}
    for page, langs in pg.items():
        for g, ids in langs.items():
            s = K.inline(K.path(page, g).read_text(encoding='utf-8'))
            for i in ids:
                got[i, g][page] = K.frame(s[slice(*K.span(s, i))]).replace('&nbsp;', ' ').replace('\u00a0', ' ')
    for (i, g), fs in got.items():
        usual = collections.Counter(fs.values()).most_common(1)[0][0]; out[f'frame/{i}/{g}'] = usual
        out.update({f'frame/{page}/{i}/{g}': f for page, f in fs.items() if f != usual})
    return out


def fingerprints(src, extras, fr):
    return {k: mark(v) for k, v in {**reviewed_texts(src, extras), **fr}.items()}


def laws():
    """the physics behind each statement, before any page is read"""
    for (page, pid), cl in C.CLAIMS.items():
        for c in cl:
            pr = C.law_problems(c); fixed = [v for d in (c['fixed'], c.get('page_fixed', {})) for k in d for v in k]
            row(f'{page} {pid}', f'{c["law"].__name__}: quantities that must be named as fixed when {c["vary"]} changes', ', '.join(fixed) or 'none', 'each one is in the law and changes the answer' if not pr else '; '.join(pr), not pr)
            for name, val, right in C.counter(c):
                row(f'{page} {pid}', f'left out by the wording: {name}', f'not {right:g}', f'{val:.4g}', abs(val / right - 1) > .01)
    for key, c in C.SHARED:
        pr = C.law_problems(c); row('tk-prop', f'{c["law"].__name__}: quantities that must be named as fixed', ', '.join(v for k in c['fixed'] for v in k), 'each one is in the law and changes the answer' if not pr else '; '.join(pr), not pr)


def said(page, lang, x, pid):
    """problems with what one published panel says"""
    out = []
    if pid in K.EXTRAS.get(page, {}):
        t = paragraph(x, page, pid); cl = C.CLAIMS.get((page, pid))
        out += C.problems(t, lang, cl) if cl else C.plain_problems(t, lang, page, pid)
    if pid == 'tk-prop':
        for key, c in C.SHARED:
            out += C.problems(shared_text(x, key), lang, [c], True)
    return out


def science(src):
    p = src['tk-explog']; f = lambda x, y: 2 * math.log(abs(x)) + .5 * math.log(y)  # noqa: E731
    for x, y, want in ((-1, 1, 0), (-2, 4, math.log(8)), (2, 4, math.log(8)), (0.3, 7, None)):
        row('tk-explog', f'ln(x²√y) at x = {x}, y = {y}', K.L(p['practice'][1][2], 'en'), f'{f(x, y):.6f}', abs(math.log(x * x * math.sqrt(y)) - f(x, y)) < 1e-12 and (want is None or abs(f(x, y) - want) < 1e-12))
    out = 0
    for x, y in ((0, 1), (1, 0), (1, -4)):
        try:
            f(x, y)
        except ValueError:
            out += 1
    row('tk-explog', 'x = 0, y = 0 and y < 0 have no value', 'x ≠ 0, y > 0', f'{out} of 3 refused', out == 3)
    row('tk-explog', '100e^(0.05t) = 200', K.L(p['examples'][0]['a'], 'en'), f'{20 * math.log(2):.2f}', f'{20 * math.log(2):.2f}' in K.L(p['examples'][0]['a'], 'en'))
    row('tk-explog', 'e^(3x) = 5', K.L(p['practice'][0][2], 'en'), f'{math.log(5) / 3:.3f}', f'{math.log(5) / 3:.3f}' in K.L(p['practice'][0][2], 'en'))
    p = src['tk-prop']
    wind = lambda v, r, rho=1.2, cp=.4: cp * .5 * rho * math.pi * r * r * v**3  # noqa: E731
    for item, pub, val in (('wind speed 5 to 10 m/s, same air and area', p['examples'][0]['a'], ('8', wind(10, 1) / wind(5, 1))), ('gravity one quarter', p['examples'][1]['a'], ('2R', math.sqrt(4))),
                           ('pendulum four times longer', p['practice'][0][2], ('= 2', (2 * math.pi * math.sqrt(4 / 9.81)) / (2 * math.pi * math.sqrt(1 / 9.81)))),
                           ('turbine radius doubled', p['practice'][2][2], ('4', wind(5, 2) / wind(5, 1))), ('mass on a spring times four', p['practice'][3][2], ('= 2', math.sqrt(4 / 9) / math.sqrt(1 / 9)))):
        s = K.L(pub, 'en'); row('tk-prop', item, s, f'{val[1]:g}', val[0] in s and abs(val[1] - float(re.search(r'\d', val[0])[0])) < 1e-9)
    row('tk-prop', 'the factor 4 needs the same air and wind', 'stated', f'{wind(5, 2, rho=.6) / wind(5, 1):g} in air half as dense', wind(5, 2, rho=.6) / wind(5, 1) != 4)
    row('tk-prop', 'the pendulum law fails for wide swings', 'small swings', '18% longer at 90°', abs(2 / math.pi * integral(lambda u: 1 / math.sqrt(1 - .5 * math.sin(u)**2), 0, math.pi / 2) - 1.18034) < 1e-4)
    p = src['tk-antideriv']
    row('tk-antideriv', 'displacement for v = 4t − t², 0 to 3 s', p['examples'][1]['a'], f'{integral(lambda t: 4 * t - t * t, 0, 3):.6f}', p['examples'][1]['a'] == '9 m' and abs(integral(lambda t: 4 * t - t * t, 0, 3) - 9) < 1e-9)
    row('tk-antideriv', 'the start x₀ is not part of the displacement', 'Δx', 'x(3) − x(0) = 9 for any x₀', (5 + 9) - 5 == 9 and p['examples'][1]['steps'][0].startswith('Δx'))
    row('tk-antideriv', 'stretching a spring, k = 50 N/m, 0.20 m', p['practice'][2][2], f'{integral(lambda x: 50 * x, 0, .2):.4f} J', '1.0 J' in p['practice'][2][2] and abs(integral(lambda x: 50 * x, 0, .2) - 1) < 1e-9)
    row('tk-antideriv', 'work done by the spring itself', '−½kx²', f'{integral(lambda x: -50 * x, 0, .2):.4f} J', abs(integral(lambda x: -50 * x, 0, .2) + 1) < 1e-9)
    for n in (2, -2, .5, -.5):
        row('tk-antideriv', f'power rule, n = {n}, 1 to 3', 'tⁿ⁺¹/(n + 1)', f'{(3**(n + 1) - 1) / (n + 1):.6f}', abs(integral(lambda t: t**n, 1, 3) - (3**(n + 1) - 1) / (n + 1)) < 1e-8)
    row('tk-antideriv', '∫dt/t from −3 to −1', 'ln|t|', f'{-math.log(3):.6f}', abs(integral(lambda t: 1 / t, -3, -1) + math.log(3)) < 1e-8)
    row('tk-antideriv', '∫₀² (3t² + 1) dt', p['practice'][3][2], f'{integral(lambda t: 3 * t * t + 1, 0, 2):g}', p['practice'][3][2].endswith('= 10'))
    p = src['tk-heat']; en = lambda x: K.L(x, 'en')  # noqa: E731
    for item, pub, val in (('250.0 g of water, 20.0 to 30.0 °C', en(p['examples'][0]['a']), ('10.5 kJ', 250 * 4.184 * 10 / 1000, 1)), ('metal in water', en(p['examples'][1]['a']), ('0.44 ', 100 * 4.184 * 2 / (25 * 76), 2)),
                           ('500 J into 25.0 g of water', en(p['practice'][0][2]), ('4.78 ', 500 / (25 * 4.184), 2)), ('200 J released', en(p['practice'][1][2]), ('−200', -200, 0)),
                           ('1500 J into 50.0 g of metal', en(p['practice'][2][2]), ('1.5 ', 1500 / (50 * 20), 1)), ('4.184 kJ into 100.0 g of water', en(p['practice'][3][2]), ('30.0 ', 20 + 4184 / (100 * 4.184), 1))):
        row('tk-heat', item, pub, f'{val[1]:.6g}', val[0] in pub and f'{val[1]:.{val[2]}f}'.replace('-', '−') == val[0].split()[0])
    row('tk-heat', 'q₁ + q₂ for the metal example', '0', '0', abs(25 * (836.8 / 1900) * (24 - 100) + 100 * 4.184 * 2) < 1e-9)
    cup = 100 * 4.184 * 2 + 40 * 2   # a cup that takes 40 J per degree
    row('tk-heat', 'a cup that takes up heat changes the answer', 'add a term', f'{cup / 1900:.2f} instead of 0.44', f'{cup / 1900:.2f}' != '0.44')
    for i in K.IDS:
        for n, g in enumerate(K.LANGS):
            t = text(src[i], g).replace('\u200f', '').replace('\u00a0', ' ')
            miss = [x for x in NEED[i] if x not in t] + [w[n] for w in WORDS.get(i, []) if w[n] not in t]
            row(i, f'conditions and results in {g}', f'{len(NEED[i]) + len(WORDS.get(i, []))} lines', 'missing: ' + '; '.join(miss) if miss else 'all there', not miss)


def inventory(pg):
    return {p: {g: list(ids) for g, ids in v.items()} for p, v in sorted(pg.items())}


def page_problems(s, page, lang, src):
    """problems of one inlined page"""
    import tplus
    out = [f'{pid} {n}: {(a or "")[:90]!r} / {(b or "")[:90]!r}' for pid in K.IDS if (page, pid) not in K.OTHER and K.span(s, pid) for n, a, b in K.compare(s, page, lang, pid, src)]
    for pid in K.IDS:
        if (page, pid) not in K.OTHER and (z := K.span(s, pid)):
            h = re.search(r'<summary class="btn"><h3>(.*?)</h3></summary>', s[z[0]:z[1]])
            if not h or not K.same(h[1], K.render(src[pid]['title'], lang, 'point')):
                out.append(f'{pid} title: {h and h[1]!r}')
    own = K.norm(' '.join(s[slice(*K.span(s, i))] for i in K.IDS if (page, i) not in K.OTHER and K.span(s, i)))
    out += [f'withdrawn line: {x}' for x in OLD if x in own] + [f'withdrawn line elsewhere on the page: {x}' for x in OLD[:2] if x in K.norm(s[s.index('<main'):]) and x not in own]
    if lang in K.RTL:
        for pid in K.IDS:
            if (page, pid) not in K.OTHER and (z := K.span(s, pid)):
                x = s[z[0]:z[1]]
                for n, a, b in K.slots(x):
                    t = x[a:b]
                    if n not in ('math', 'eq') and '<sub>' not in t and t.count('<bdi') < tplus.bidi_html('<p>' + re.sub(r'</?bdi[^>]*>', '', t).replace('\u00a0', ' ') + '</p>').count('<bdi'):
                        out.append(f'{pid} {n}: a formula without its left-to-right mark')
    return out


BUILDERS = {'struct': 'Aerospace_Structures', 'perf': 'Aircraft_Performance', 'fluids': 'Fluid_Mechanics', 'aero1': 'Aerodynamics_I', 'numerics': 'Numerical_Methods', 'probstat': 'Probability_Statistics', 'orbit': 'Orbital_Mechanics',
            'prop': 'Propulsion', 'heat': 'Heat_Transfer', 'scdesign': 'Spacecraft_Design', 'avionics': 'Avionics_Systems_Engineering', 'sustain': 'Sustainable_Aviation'}
TOOLS = {'fdc': 'Flight_Dynamics_Controls', 'circuits': 'Circuits', 'statics': 'Statics', 'mom': 'Mechanics_of_Materials', 'dynamics': 'Dynamics', 'phys2': 'Physics_II', 'phys1': 'Physics_I', 'calc2': 'Calculus_II', 'chem1': 'General_Chemistry_I'}
ONE = r'''
import sys, json
sys.path[:0] = ['scripts', 'scripts/courses']
kind, cid = sys.argv[1:3]
sys.argv = [sys.argv[0]]
if kind == 'build':
    m = __import__(cid + '_plus.build', fromlist=['x']); P = m.panels()
elif kind == 'thermo':
    from thermo_plus import wrapup as m; P = m.panels()
else:
    P = __import__(cid + '_plus.toolkit', fromlist=['x']).PANELS
print('\x02' + json.dumps([p for p in P if p['id'] in ('tk-explog', 'tk-prop', 'tk-antideriv', 'tk-heat')], ensure_ascii=False))
'''


def builder_problems(kind, cid, page, src, langs):
    r = subprocess.run([sys.executable, '-c', ONE, kind, cid], cwd=K.ROOT, capture_output=True, text=True)
    if '\x02' not in r.stdout:
        return ['does not load: ' + r.stderr.strip().splitlines()[-1][:200]], 0
    P, out = json.loads(r.stdout.split('\x02')[1]), []
    if cid == 'calc2':
        P = [p for p in P if p['id'] == 'tk-explog']
    flat = lambda x, g: K.norm(K.render(x, g, 'point')).replace('_', '')  # noqa: E731
    for p in P:
        want = K.texts(K.with_extra(src[p['id']], page), None); got = K.texts(p, None)
        if set(want) != set(got) or p['tex'] != src[p['id']]['tex']:
            out.append(f'{p["id"]}: other lines or another formula'); continue
        for k in want:
            for g in langs:
                if flat(want[k], g) != flat(got[k], g):
                    out.append(f'{p["id"]} {k} {g}: {flat(got[k], g)[:80]!r}')
    return out, len(P)


def run():
    src = K.canon()
    science(src)
    own_numbers(K.EXTRAS)
    laws()
    fr = frames(K.pages()); now = fingerprints(src, K.EXTRAS, fr)
    seen = json.loads(REVIEWED.read_text(encoding='utf-8')); new = sorted(k for k in now.keys() | seen.keys() if now.get(k) != seen.get(k))
    if '--accept' in sys.argv:   # by name only, and only what has changed, so that a second change cannot slip in with the first
        names = [a for a in sys.argv[sys.argv.index('--accept') + 1:] if not a.startswith('--')]
        assert names and set(names) <= set(new), f'name the texts that were read again. Changed: {", ".join(new) or "none"}'
        for k in names:
            seen.pop(k, None); seen.update({k: now[k]} if k in now else {})
        REVIEWED.write_text(json.dumps(dict(sorted(seen.items())), ensure_ascii=False, indent=1) + '\n', encoding='utf-8'); new = [k for k in new if k not in names]
    row('reviewed.json', 'exact text, markup, title and labels of every panel and course paragraph since the last scientific reading', f'{len(seen)} texts', f'{len(now)} texts, unchanged' if not new else 'changed: ' + ', '.join(new[:6]), not new)
    pg = K.pages(); inv = inventory(pg)
    if '--write-inventory' in sys.argv:
        INV.write_text(json.dumps(inv, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    known = json.loads(INV.read_text(encoding='utf-8'))
    row('inventory.json', 'pages that hold a general panel', f'{sum(map(len, known.values()))} pages, {len(known)} courses', f'{sum(map(len, inv.values()))} pages, {len(inv)} courses', known == inv)
    total = 0
    for page, langs in pg.items():
        for lang, ids in langs.items():
            s = K.inline(K.path(page, lang).read_text(encoding='utf-8')); pr = page_problems(s, page, lang, src); total += len(ids)
            say = [f'{i}: {q}' for i in ids for q in said(page, lang, s[slice(*K.span(s, i))], i)]
            row(f'{page}, {lang}', ', '.join(ids), 'as the source', 'as the source' if not pr else ' | '.join(pr[:4]), not pr)
            row(f'{page}, {lang}', 'what the published words claim, put into the law', 'factors, powers and conditions', 'agree with the law' if not say else ' | '.join(say[:4]), not say)
    for kind, group in (('build', BUILDERS), ('thermo', {'thermo': 'Thermodynamics'}), ('tool', TOOLS)):
        for cid, page in group.items():
            pr, n = builder_problems(kind, cid, page, src, ['en'] if kind == 'build' else K.LANGS)
            row(f'{cid} builder', f'{n} panels after all course changes', 'as the source', 'as the source' if not pr else ' | '.join(pr[:4]), not pr and n)
    seen, lost, first = every_sign(src)
    row('all published panels', 'each visible character changed in turn: does the comparison see it?', f'{seen} changes', 'all seen' if not lost else f'{lost} not seen, first: {first}', not lost and seen > 100000)
    missing = sorted(set(pg) - set(BUILDERS.values()) - set(TOOLS.values()) - {'Thermodynamics'})
    row('builders', 'every course with a panel has its builder in this gate', 'none left out', ', '.join(missing) or 'none left out', not missing)
    return src, total


def pieces(x):
    """a line of HTML as tags, entities and characters"""
    return re.findall(r'</?[A-Za-z][^<>]*>|&#?\w+;|.', x, re.S)


def every_sign(src):
    """changes every visible character of every published line, one at a time: digits, signs, letters, small letters. Each change must be seen"""
    seen = lost = 0; first = ''; other = {'&lt;': '&gt;', '&gt;': '&lt;'}
    for page, langs in K.pages().items():
        for lang, ids in langs.items():
            s = K.inline(K.path(page, lang).read_text(encoding='utf-8'))
            for pid in ids:
                x = s[slice(*K.span(s, pid))]
                for name, a, b in K.slots(x):
                    if name == 'math':
                        continue   # drawn formulas are compared byte for byte
                    p = pieces(x[a:b])
                    for i, c in enumerate(p):
                        if c.startswith('</bdi') or c.startswith('<bdi') or not c.strip() or c == '&nbsp;':
                            continue
                        new = '' if c.startswith('<') else other.get(c, '9' if c != '9' else '8'); seen += 1
                        if K.same(x[a:b], ''.join(p[:i] + [new] + p[i + 1:])):
                            lost += 1; first = first or f'{page} {lang} {pid} {name}: {c} to {new}'
    return seen, lost, first


def plants(src):
    """damaged copies: each must be caught"""
    import copy
    got, names = 0, []

    def page_plant(name, page, lang, old, new):
        nonlocal got
        s = K.inline(K.path(page, lang).read_text(encoding='utf-8')); assert old in s, (name, old)
        names.append(name); hit = bool(page_problems(s.replace(old, new), page, lang, src)); got += hit
        if not hit:
            bad.append('planted error not caught: ' + name)

    def source_plant(name, pid, change):
        nonlocal got
        keep = rows[:], bad[:]; c = copy.deepcopy(src); change(c[pid]); names.append(name)
        science(c); hit = len(bad) > len(keep[1]); rows[:], bad[:] = keep; got += hit
        if not hit:
            bad.append('planted error not caught: ' + name)
    page_plant('the unrestricted log answer', 'Heat_Transfer', 'es', '2 ln|x| + ½ ln y', '2 ln x + ½ ln y')
    page_plant('a power rule without its exception', 'Statics', 'en', ' + C (n ≠ −1)', ' + C')
    page_plant('a heat balance without its conditions', 'Thermodynamics', 'it', 'Si trascurano così', 'Si considerano così')
    page_plant('a turbine without its power coefficient', 'Dynamics', 'fr', 'avec le même coefficient de puissance', 'avec la même hauteur')
    for name, page, lang, pid, old, new in (
            ('a changed limit inside an isolate, ar: q < 0 to q < 9', 'Thermodynamics', 'ar', 'tk-heat', 'q &lt; 0', 'q &lt; 9'), ('a changed limit inside an isolate, he: q < 0 to q < 9', 'General_Chemistry_I', 'he', 'tk-heat', 'q &lt; 0', 'q &lt; 9'),
            ('a turned sign, he: q < 0 to q > 0', 'Thermodynamics', 'he', 'tk-heat', 'q &lt; 0', 'q &gt; 0'), ('a turned sign, ar: a > 0 to a < 0', 'Calculus_II', 'ar', 'tk-explog', 'a\u00a0&gt;\u00a00', 'a\u00a0&lt;\u00a00'),
            ('a changed small letter, ar', 'Propulsion', 'ar', 'tk-prop', 'V<sub>e</sub>', 'V<sub>i</sub>'), ('a small letter made large, he', 'Sustainable_Aviation', 'he', 'tk-prop', 'C<sub>L</sub>', 'CL'),
            ('an isolate turned right to left, ar', 'Heat_Transfer', 'ar', 'tk-prop', '<bdi dir="ltr">q = kAΔT/L</bdi>', '<bdi dir="rtl">q = kAΔT/L</bdi>')):
        s = K.inline(K.path(page, lang).read_text(encoding='utf-8')); z = K.span(s, pid); x = s[slice(*z)]
        assert old in x, (name, old); names.append(name); hit = bool(page_problems(s[:z[0]] + x.replace(old, new) + s[z[1]:], page, lang, src)) and not page_problems(s[:z[0]] + x + s[z[1]:], page, lang, src); got += hit
        if not hit:
            bad.append('planted error not caught: ' + name)
    names.append('signs in plain source text'); a = 'if x<b and c>0, q < 0'
    got += K.plain_norm(a) == a and len({K.plain_norm(t) for t in (a, a.replace('q < 0', 'q < 9'), a.replace('c>0', 'c>1'), a.replace('x<b', 'x<d'))}) == 4 and K.norm('<bdi dir="ltr">q &lt; 0</bdi>') == 'q < 0'
    page_plant('a formula replaced', 'General_Chemistry_I', 'en', K.katex(src['tk-heat']['tex']), K.katex('q=mc\\,\\Delta T'))
    page_plant('a formula without its left-to-right mark', 'Aircraft_Performance', 'he', '<bdi dir="ltr">ln(aʳ) = r ln a</bdi>', 'ln(aʳ) = r ln a')
    page_plant('a course paragraph lost', 'Orbital_Mechanics', 'ar', K.EXTRAS['Orbital_Mechanics']['tk-prop']['ar'], '')
    source_plant('a wrong sign for the spring', 'tk-antideriv', lambda p: p['explain'][1].update(he=p['explain'][1]['he'].replace('−½kx²', '½kx²')))
    source_plant('a wrong specific heat', 'tk-heat', lambda p: p['examples'][1].update(a='c = 0.46 J/(g·°C)'))
    source_plant('a log rule without its domain', 'tk-explog', lambda p: p['practice'].__setitem__(1, ({g: 'ln(x²√y)' for g in K.LANGS}, '√y = y^(1/2)', '2 ln x + ½ ln y')))
    keep = rows[:], bad[:]; c = copy.deepcopy(K.EXTRAS); c['Propulsion']['tk-explog']['ar'] = c['Propulsion']['tk-explog']['ar'].replace('7.82', '7.28'); names.append('a wrong number in one course paragraph, one language')
    own_numbers(c); hit = len(bad) > len(keep[1]); rows[:], bad[:] = keep; got += hit
    if not hit:
        bad.append('planted error not caught: ' + names[-1])
    def said_plant(name, page, lang, old, new, pid='tk-prop'):
        # the page in memory, one phrase changed; only the reading of the words may catch it (not the comparison with the source, not reviewed.json)
        nonlocal got
        s = K.inline(K.path(page, lang).read_text(encoding='utf-8')); x = s[slice(*K.span(s, pid))]
        y = x.replace(old, new); assert y != x, (name, old); names.append(name); hit = bool(said(page, lang, y, pid)) and not said(page, lang, x, pid); got += hit
        if not hit:
            bad.append('planted error not caught: ' + name)
    said_plant('wrong factor in words, en: half to a quarter', 'Sustainable_Aviation', 'en', 'half the coefficient', 'a quarter the coefficient')
    said_plant('wrong factor in words, ar: half to a quarter', 'Heat_Transfer', 'ar', 'نصف تدفق', 'ربع تدفق')
    said_plant('wrong factor in words, he: 16 to 8', 'Spacecraft_Design', 'he', 'פי 16', 'פי 8')
    said_plant('wrong change in words, it: four times to twice the data', 'Probability_Statistics', 'it', 'quattro volte', 'il doppio del')
    said_plant('a fixed quantity left out, fr: the area of the wall', 'Heat_Transfer', 'fr', 'à k, A et ΔT fixes', 'à k et ΔT fixes')
    said_plant('a fixed quantity left out, es: airspeed', 'Sustainable_Aviation', 'es', 'la velocidad y ', '')
    said_plant('the statement of 839663c2: drag force without its conditions', 'Sustainable_Aviation', 'en', ' only if air density, speed and wing area also stay fixed', '')
    said_plant('emitted power turned into net exchange, en', 'Heat_Transfer', 'en', '16 times the emitted power', '16 times the net exchange')
    said_plant('emitted power turned into net exchange, it', 'Spacecraft_Design', 'it', '16 volte la potenza emessa', '16 volte lo scambio netto')
    said_plant('unequal variances let in, en', 'Probability_Statistics', 'en', ' from one population with a finite variance σ²', '')
    said_plant('dependent observations let in, he', 'Probability_Statistics', 'he', 'בלתי תלויות', '')
    said_plant('pressure thrust left out, ar', 'Propulsion', 'ar', 'فقط عندما يكون حدّ الضغط صفرًا', '')
    said_plant('a wrong power, fr: 1/r² to 1/r', 'Spacecraft_Design', 'fr', '1/r²', '1/r')
    said_plant('a wrong power, es: V⁸ to V⁶', 'Propulsion', 'es', 'V⁸', 'V⁶')
    said_plant('a new claim nobody has checked, en', 'Orbital_Mechanics', 'en', 'eight times longer.', 'eight times longer. Twice the mass gives half the speed.')
    said_plant('a new proportion nobody has checked, it', 'Numerical_Methods', 'it', 'circa 1/4.', 'circa 1/4. Il tempo di calcolo ∝ 1/h.')
    said_plant('the shared panel: wrong factor for the turbine, fr', 'Statics', 'fr', 'multipliée par 4', 'multipliée par 8')
    said_plant('the shared panel: air density no longer fixed, he', 'Dynamics', 'he', 'וצפיפות האוויר והשטח אינם משתנים', 'והשטח אינו משתנה')
    import inspect
    keep = C.slab; names.append('a law with a quantity that no condition names')
    c = dict(C.CLAIMS['Heat_Transfer', 'tk-prop'][0], law=lambda k, A, dT, L, contact: k * A * dT / (L + contact)); C.BASE['contact'] = .01
    got += bool(C.law_problems(c)); C.BASE.pop('contact'); assert inspect.signature(keep)
    e = copy.deepcopy(K.EXTRAS); e['Aircraft_Performance']['tk-prop']['fr'] += ' '; e['Aircraft_Performance']['tk-prop']['es'] = e['Aircraft_Performance']['tk-prop']['es'].replace('solo', 'casi'); names.append('a changed word that nobody has read again')
    fr = frames(K.pages()); b = json.loads(REVIEWED.read_text(encoding='utf-8'))
    differ = lambda ex, f=fr: [k for k, v in fingerprints(src, ex, f).items() if v != b.get(k)]  # noqa: E731
    def tell(name, hit):
        nonlocal got
        got += bool(hit)
        if not hit:
            bad.append('planted error not caught: ' + name)
    tell(names[-1], set(differ(e)) == {'Aircraft_Performance/tk-prop/es', 'Aircraft_Performance/tk-prop/fr'})
    # the same change made in the source and on the page: the page still matches its source, so only the fingerprint of the reviewed text can object
    def paired(name, page, lang, pid, old, new, back=False):
        """back: the changed text is taken as the reviewed one, and the change leads back to today's text"""
        ex = copy.deepcopy(K.EXTRAS); t = ex[page][pid][lang]; assert old in t, (name, old); ex[page][pid][lang] = t.replace(old, new, 1); names.append('source and page changed together, ' + name)
        s = K.inline(K.path(page, lang).read_text(encoding='utf-8')); x = s[slice(*K.span(s, pid))]
        a, z = next((u, v) for n, u, v in K.slots(x) if n.startswith('explain') and K.same(x[u:v], K.render(('html', t), lang, 'point')))
        parity = K.same(x[a:z], t) if back else K.same(x[a:z].replace(old, new, 1), ex[page][pid][lang])
        read, now = fingerprints(src, ex, fr), fingerprints(src, K.EXTRAS, fr)
        tell(names[-1] + ('' if parity else ' (page and source differ, so the test proves nothing)'), parity and ([k for k in now if now[k] != read[k]] if back else differ(ex)) == [f'{page}/{pid}/{lang}'])
    paired('ar: small letter to power', 'Propulsion', 'ar', 'tk-prop', 'V<sub>e</sub>', 'V<sup>e</sup>')
    paired('ar: power to small letter', 'Propulsion', 'ar', 'tk-prop', 'V<sub>e</sub>', 'V<sup>e</sup>', back=True)
    paired('he: power to small letter', 'Sustainable_Aviation', 'he', 'tk-prop', 'C<sub>L</sub>', 'C<sup>L</sup>', back=True)
    paired('he: small letter to power', 'Sustainable_Aviation', 'he', 'tk-prop', 'C<sub>L</sub>', 'C<sup>L</sup>')
    paired('en: small letter to power in a line without proportions', 'Propulsion', 'en', 'tk-explog', 'm<sub>f</sub>', 'm<sup>f</sup>')
    paired('fr: small letter made plain', 'Aircraft_Performance', 'fr', 'tk-prop', 'C<sub>D</sub>', 'CD')
    paired('es: a power moved', 'Heat_Transfer', 'es', 'tk-prop', 'εσAT⁴', 'εσA⁴T')
    paired('he: a hidden right-to-left mark', 'Heat_Transfer', 'he', 'tk-prop', 'q = kAΔT/L', 'q = kAΔT\u200f/L')
    names.append('V to the e and V sub e read differently'); tell(names[-1], K.norm('V<sup>e</sup>') != K.norm('V<sub>e</sub>'))
    names.append('a changed limit in the shared source itself'); c = copy.deepcopy(src); q = json.dumps(c['tk-heat'], ensure_ascii=False); assert 'q < 0' in q or 'q &lt; 0' in q, 'q < 0'
    c['tk-heat'] = json.loads(q.replace('q < 0', 'q < 9')); tell(names[-1], any(v != b.get(k) for k, v in fingerprints(c, K.EXTRAS, fr).items()))
    # labels: "Common mistake:" and "Instead:" changed places on every page at once
    f2 = {k: v.replace('Common mistake:', '\x03').replace('Instead:', 'Common mistake:').replace('\x03', 'Instead:') for k, v in fr.items()}; names.append('labels exchanged on all pages together'); tell(names[-1], set(differ(K.EXTRAS, f2)) == {f'frame/{i}/en' for i in K.IDS})
    page_plant('a changed title', 'Statics', 'it', K.L(src['tk-prop']['title'], 'it'), 'Altro titolo')
    # every character and tag of every reviewed text, one at a time: each must change the fingerprint
    n = miss = 0
    for k, t in reviewed_texts(src, K.EXTRAS).items():
        p, m = pieces(t), mark(t)
        for i, ch in enumerate(p):
            swap = {'<sub>': '<sup>', '</sub>': '</sup>', '<sup>': '<sub>', '</sup>': '</sub>', '<bdi dir="ltr">': '<bdi dir="rtl">'}.get(ch, '' if ch.startswith('<') else '9' if ch != '9' else '8')
            n += 1; miss += mark(''.join(p[:i] + [swap] + p[i + 1:])) == m
    names.append(f'each of {n} characters and tags of the reviewed texts changed in turn'); tell(names[-1], n > 50000 and not miss)
    known = json.loads(INV.read_text(encoding='utf-8')); known.pop('Circuits'); names.append('a course that is not in the inventory')
    got += known != inventory(K.pages())
    return got, len(names)


if __name__ == '__main__':
    src, total = run()
    got, n = plants(src) if not bad else (0, 0)
    if n and got != n:
        bad.append(f'{n - got} planted errors not caught')
    if '--table' in sys.argv:
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for a, b, c, d, ok in rows:
            print('| ' + ' | '.join(x.replace('|', '\\|') for x in (a, b, c, d)) + f' | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
    for b in bad:
        print('PROBLEM', b[:600])
    print(f'{len(rows)} rows, {total} published panels, {len(bad)} problems; {got} of {n} planted errors caught')
    sys.exit(bool(bad))
