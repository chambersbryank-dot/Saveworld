#!/usr/bin/env python3
"""Recomputes the numbers in the Fluid Mechanics course and compares them with the source and with the built files.
Run after build.py: python3 scripts/courses/fluids_plus/checks.py   exits 1 if
  - a printed value is not the computed value rounded to the digits shown, or is missing from its unit's text;
  - Lab F (pump and system curves, throttling) differs from its own solution, in fluids.py or in Fluid_Mechanics.html;
  - any text of fluids.py, a Try it card, a quiz question or key, or a flashcard is not on the page or in the banks;
  - a printed "expression = value" step does not give the value shown (source and page);
  - one of the five translated pages or their 50 banks differs from the English in a number, symbol, formula, unit exponent, answer key,
    printed equation or scope word, or in its head, share links or Classroom slots (checks_i18n.py)."""
import html
import json
import re
import sys
from math import pi, sqrt, cos, radians, log10
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import fluids as FL  # noqa: E402
from fluids_plus.units_1_5 import U as A  # noqa: E402
from fluids_plus.units_6_10 import U as B  # noqa: E402
ROOT = Path(__file__).resolve().parents[3]
g, rw, mu, ra, mua = 9.81, 998, 1.002e-3, 1.225, 1.789e-5
area = lambda d: pi * d * d / 4  # noqa: E731
C = []   # unit, computed, printed value, the text it is printed as


def c(u, computed, printed, text):
    C.append((u, computed, printed, text))


# Unit 1
c(1, .10 * .5 / .0002 * .12, 30, 'F = 30 N')
U = pi * .06 * 1200 / 60; tau = .05 * U / 1e-4; Aw = pi * .06 * .08
c(1, U, 3.77, '3.77 m/s'); c(1, tau, 1885, '1885 Pa'); c(1, Aw, .01508, '0.01508'); c(1, tau * Aw, 28.4, '28.4 N'); c(1, tau * Aw * U, 107, '107 W')
c(1, 4 * .48 * cos(radians(130)) / (13600 * g * .002) * 1e3, -4.6, 'h = −4.6 mm')
c(1, .02 * 3 / .001, 60, '60 Pa'); c(1, .85 * rw, 848, '848 kg/m³'); c(1, 4 * .0728 / .001, 291, '291 Pa')
# Unit 2
c(2, (850 * 1.5 + 1000 * 2) * g / 1e3, 32.1, '32.1 kPa'); hc = 2.6
c(2, 1000 * g * hc * 1.44 / 1e3, 36.7, '36.7 kN'); c(2, hc + 1.2 ** 4 / 12 / (hc * 1.44), 2.65, '2.65 m'); c(2, 13600 * g * .18 / 1e3, 24.0, '24.0 kPa')
c(2, 60000 / 41000, 1.46, '1.46 m'); c(2, 20000 / 41000, .49, '0.49 m'); c(2, 80000 / 41000, 1.95, '1.95 m')
c(2, 1000 * g * 4 / 1e3, 39.2, '39.2 kPa'); c(2, 13.6 * .1, 1.36, '1.36 m'); c(2, 100 * .5 / .01, 5000, '5000 N'); c(2, 55 - 101, -46, '−46 kPa')
# Unit 3
c(3, sqrt(2 * 500 / ra), 28.6, '28.6 m/s'); V2 = sqrt(2 * 20000 / 1000 / (1 - 1 / 16)); c(3, V2, 6.53, '6.53 m/s'); c(3, V2 * area(.05), .0128, '0.0128 m³/s')
c(3, .8 * 1000 * g * .5 * 27 / 1e3, 106, '106 kW'); P = 1000 * g * .02 * 16 / .65 / 1e3; c(3, P, 4.83, '4.83 kW'); c(3, P * 5, 24.1, '24.1 kWh')
c(3, sqrt(2 * g * 3.2), 7.9, '7.9 m/s'); c(3, .9 * 1000 * g * 200 / 1e6, 1.77, '1.77 MW'); c(3, 16 / 2 / g, .82, '0.82 m'); c(3, 150000 / 1000 / g, 15.3, '15.3 m')
# Unit 4
V = .03 / area(.1); c(4, V, 3.82, '3.82 m/s'); c(4, 150000 * area(.1), 1178, '1178 N'); c(4, 30 * V, 114.6, '114.6 N'); c(4, sqrt(2) * (150000 * area(.1) + 30 * V) / 1e3, 1.83, '1.83 kN')
a, b = .015 / area(.065), .015 / area(.025); p1 = 500 * (b * b - a * a); F = p1 * area(.065) - 15 * (b - a)
c(4, a, 4.52, '4.52 m/s'); c(4, b, 30.56, '30.56 m/s'); c(4, p1 / 1e3, 457, '457 kPa'); c(4, p1 * area(.065), 1515, '1515 N'); c(4, 15 * (b - a), 390.6, '390.6'); c(4, F / 1e3, 1.12, '1.12 kN'); c(4, 1515 - 390.6, 1124.4, '1124.4 N')
c(4, 60 * 25 / pi / 1.2, 398, '398 rpm'); F = 80 * 25 * (1 - cos(radians(165))); c(4, F, 3932, '3932 N'); c(4, F * 25 / 1e3, 98.3, '98.3 kW'); c(4, .5 * 80 * 2500 / 1e3, 100, '100 kW')
c(4, 20 * 15, 300, '300 N'); c(4, 1 - cos(radians(60)), .5, '0.50'); c(4, 30, 30, '30 kg/s')
# Unit 5
c(5, 8 * .1 * 10 * 1e-4 / pi / .01 ** 4 / 1e3, 25.5, '25.5 kPa'); V = 1e-4 / pi / 1e-4; c(5, V, .318, '0.318 m/s'); c(5, 870 * V * .02 / .1, 55, 'Re = 55'); c(5, 1.1 ** 4, 1.46, '1.46')
# Unit 6
c(6, 20 * 5 * 1.004e-6 / 1.46e-5, 6.88, '6.88 m/s'); c(6, 1.789e-5 / 1.225 * 1e5, 1.46, '1.460 × 10⁻⁵'); c(6, 30 * 25 ** 3, 468750, '468,750'); c(6, 4.6875, 4.69, '4.69 MW')
# Unit 7
hal = lambda Re, r: (-1.8 * log10((r / 3.7) ** 1.11 + 6.9 / Re)) ** -2  # noqa: E731
V = .01 / area(.08); vh = V * V / 2 / g; Re = rw * V * .08 / mu; f = hal(Re, .045 / 80)
c(7, V, 1.99, '1.99 m/s'); c(7, vh, .202, '0.202 m'); c(7, Re / 1e5, 1.59, '1.59 × 10⁵'); c(7, f, .0193, 'f = 0.0193'); c(7, f * 250 / .08 * vh, 12.2, '12.2 m'); c(7, 6 * vh, 1.2, '1.2 m'); c(7, f * 250 / .08 * vh + 6 * vh, 13.4, '13.4 m')
r = 1.5 ** 2.5; c(7, r, 2.76, '2.76'); c(7, .05 / (1 + r), .0133, '0.0133'); c(7, .05 * r / (1 + r), .0367, '0.0367')
c(7, 4 * .06 / 1.0, .24, '0.24 m'); c(7, ra * 5 * .24 / mua / 1e4, 8.2, '8.2 × 10⁴'); c(7, .019 * 15 / .24 * .5 * ra * 25, 18.2, '18.2 Pa')
c(7, .026 * 3 / .015, 5.2, '= 5.2'); c(7, 17.2 * 2.25 / 2 / g, 1.97, '1.97 m'); c(7, 12 / 17.2, .70, '70%'); c(7, round(10 * 4 / 2 / g, 1), 2.0, '2.0 m')
# the Haaland check against Colebrook quoted in the quiz (2%)
for Re in (5e3, 1e5, 1e7):
    for rr in (1e-5, 1e-3, .03):
        x = hal(Re, rr)
        for _ in range(50):
            x = (-2 * log10(rr / 3.7 + 2.51 / Re / sqrt(x))) ** -2
        assert abs(hal(Re, rr) / x - 1) < .021, (Re, rr, hal(Re, rr) / x)
# Unit 8
k = 7 / .03 ** 2; Q = sqrt(17 / (10000 + k)); c(8, k, 7778, '7778'); c(8, Q, .0309, '0.0309 m³/s'); c(8, 15 + k * Q * Q, 22.4, '22.4 m')
h = (101300 - 2340) / rw / g; c(8, h, 10.11, '10.11 m'); c(8, h - 4.2, 5.91, '5.91 m'); c(8, 30 * .8 ** 3, 15.4, '15.4 kW'); c(8, 15.36 * 5000, 76800, '76,800'); c(8, 120000 - 76800, 43200, '43,200'); c(8, 1 - .64, .36, '36%')
c(8, 1000 * g * .04 * 25 / 14000, .70, '70%'); c(8, .9 ** 3, .729, '0.729')
# Unit 9
Re = ra * 3 * .5 / mua; Cf = 1.328 / sqrt(Re)
c(9, Re / 1e5, 1.03, '1.03 × 10⁵'); c(9, 2500 / sqrt(Re), 7.8, '7.8 mm'); c(9, Cf, .00414, '0.00414'); c(9, Cf * .5 * ra * 9, .023, '0.023 N')
F = .3 * .5 * ra * 900 * 2.2; c(9, F, 364, '364 N'); c(9, F * 30 / 1e3, 10.9, '10.9 kW'); c(9, F * 30 / 6e3, 1.8, '1.8 kW')
c(9, .4 * .5 * 1025 * pi * 25 * 2.5 ** 3 / 1e3, 252, '252 kW'); c(9, 2.5 * (.4 * 1025 / 1.225) ** (1 / 3), 17.4, '= 17.4 m/s'); c(9, (2 * 251572.849 / (1.225 * pi * 25)) ** (1 / 3), 17.4, 'at 17.4 m/s'); c(9, 1.5 ** 3, 3.375, '3.375'); c(9, 1.5 ** 2, 2.25, '2.25')
# Unit 10
A_, P_ = 5.4 * 1.2, 3 + 2.4 * sqrt(5); R = A_ / P_; V = R ** (2 / 3) * .02 / .025
c(10, A_, 6.48, '6.48 m²'); c(10, P_, 8.37, '8.37 m'); c(10, R, .775, '0.775 m'); c(10, V, .675, '0.675 m/s'); c(10, V * A_, 4.37, '4.37 m³/s')
E_ = 2 + 1.5 ** 2 / 2 / g; yc = (9 / g) ** (1 / 3); c(10, 1.5 / sqrt(2 * g), .339, '0.339'); c(10, E_, 2.115, '2.115 m'); c(10, yc, .972, '0.972 m'); c(10, 1.5 * yc, 1.458, '1.458 m'); c(10, E_ - 1.5 * yc, .657, '0.657 m')
Fr = 8 / sqrt(.4 * g); y2 = .2 * (sqrt(1 + 8 * Fr * Fr) - 1); hl = (y2 - .4) ** 3 / (1.6 * y2)
c(10, Fr, 4.04, '4.04'); c(10, y2, 2.09, '2.09 m'); c(10, y2, 2.093, '2.093 m'); c(10, hl, 1.45, '1.45 m'); c(10, 1000 * g * 16 * hl / 1e3, 228, '228 kW')
c(10, 2 / 3 * .62 * 1.5 * sqrt(2 * g) * .2 ** 1.5, .246, '0.246 m³/s'); c(10, 2 ** 1.5, 2.8, '2.8'); c(10, 4 / 6, .67, '0.67 m'); c(10, 2 / sqrt(g), .64, '0.64'); c(10, .5 * (sqrt(73) - 1), 3.8, '3.8')

bad, T = [], {n: repr(v) for n, v in {**A, **B}.items()}


def shown(x, t):
    """True if x, rounded to the digits printed in t, is the number printed in t"""
    m = re.findall(r'[−-]?[\d,]*\.?\d+(?: × 10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)?', t)[-1]
    d = m.split(' × ')[0].replace(',', '').replace('−', '-')
    dec = len(d.split('.')[1]) if '.' in d else 0
    k = 100 if t.endswith('%') else 1
    return abs(x * k - float(d)) <= .5000001 * 10 ** -dec


for u, x, y, t in C:
    x2 = x if ' × 10' not in t else x / 10 ** round(log10(abs(x / float(re.findall(r'([\d.]+) × 10', t)[-1]))))
    if not shown(x2, t.split(' × 10')[0]):
        bad.append(f'Unit {u}: {t}: computed {x:.6g}')
    if t not in T[u]:
        bad.append(f'Unit {u}: "{t}" is not in the text')

# ---------------------------------------------------------------- the built page and banks
norm = lambda t: re.sub(r'\s+', ' ', t).strip()  # noqa: E731
plain = lambda x: norm(html.unescape(re.sub(r'<[^>]+>', '', x)))  # noqa: E731
raw = lambda t: norm(plain(re.sub(r'(?<=[A-Za-zΑ-Ωα-ω)])_\(([^()<>]{1,12})\)', r'\1', t.replace('<', '&lt;'))).replace('_', ''))  # noqa: E731  source text without its subscript marks
page = (ROOT / FL.PAGE).read_text(encoding='utf-8')
PAGE = plain(re.sub(r'<(script|style|template|svg)\b.*?</\1>', '', page[page.index('<main'):], flags=re.S))


def sec(i, end):
    a = page.index(f'id="{i}"')
    return page[a:page.index(end, a)]


def has(where, text, body):
    if raw(text) not in body:
        bad.append(f'{where}: not in the built page: {text[:90]}')


# Lab F, solved here on its own by bisection, not with the formula in fluids.CHECKS()
LAB = next(x for x in FL.LABS if x['id'] == 'labF')
pump, system = (lambda n, q: 40 * (n / 1800) ** 2 - 7000 * q * q), (lambda q: 10 + 5000 * q * q)


def meet(n):
    lo, hi = 0.0, .1
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pump(n, m) > system(m) else (lo, m)
    return lo


want, q1 = [], meet(1800)
P1 = rw * g * q1 * system(q1) / 1e3
q3 = meet(1200)
for case, q, H in [(str(n), meet(n), system(meet(n))) for n in (1800, 1500, 1200)] + [('1800, valve', q3, pump(1800, q3))]:
    P = rw * g * q * H / 1e3
    want.append([case, f'{q:.5f}', f'{H:.3f}', f'{P:.2f}', f'{P / P1:.3f}'])
cells = [[plain(x) for x in re.findall(r'<td>(.*?)</td>', r)] for r in re.findall(r'<tr>(.*?)</tr>', sec('labF', '</tbody>').split('<tbody>')[1])]
for name, got in (('fluids.py', LAB['table'][1]), (FL.PAGE, cells)):
    if got != want:
        bad.append(f'Lab F table in {name}: {got}, computed {want}')
labF = plain(sec('labF', 'crs-planet-s'))
if not .5 * 1800 == 900 or pump(900, 0) != 10 or '900 rpm' not in labF or f'{want[3][3]} kW, about {float(want[3][3]) / float(want[2][3]):.1f} times' not in labF:
    bad.append('Lab F: the 900 rpm limit or the throttling ratio is wrong or missing')
for old in ('0.0417', '0.0333', '0.579', '0.296', '30.0', '20.8'):
    if old in labF:
        bad.append(f'Lab F still shows {old}, a value scaled along the wrong path')

# everything in fluids.py is on the page
n_text = 0
for u in FL.UNITS:
    x = plain(sec(u['id'], '</section></details>'))
    for t in [*u['concepts'], *(c for _, c in u['eqs']), *(y for w in u['worked'] for y in (w['q'], *w['steps'], w['a'])), *(y for p in u['practice'] + u['misc'] for y in p), *u['planet']['text']]:
        has(u['id'], t, x); n_text += 1
    n = int(u['id'][1:]); d = {**A, **B}[n]
    for t in [y for q, h, st, an in d['tryit'] for y in (q, h, *st, an)] + [y for p in d['gloss'] for y in p]:
        has(f'{u["id"]} Try it/glossary', t, x); n_text += 1
    # banks: each question keeps its key, wrong answers and explanation; cards match
    b = json.loads((ROOT / f'assets/courses/fluids/u{n}.en.json').read_text(encoding='utf-8'))
    for (q, key, *wrong, why), z in zip(d['quiz'], b['quiz'], strict=True):
        o = [plain(v) for v in z['opts']]
        if (plain(z['q']), o[z['ok']], sorted(o), plain(z['why'])) != (raw(q), raw(key), sorted(map(raw, (key, *wrong))), raw(why)):
            bad.append(f'u{n}.en.json: question, key or explanation differs: {q[:70]}')
    if [(plain(z['f']), plain(z['b'])) for z in b['cards']] != [(raw(f_), raw(k_)) for f_, k_ in d['cards']]:
        bad.append(f'u{n}.en.json: flashcards differ from the source')
for L in FL.LABS:
    x = plain(sec(L['id'], 'crs-planet-s'))
    for t in [L['goal'], L['eq'][1], *L['steps'], L['note'], *L['calc'], *L['table'][0], *(y for r in L['table'][1] for y in r)]:
        has(L['id'], t, x); n_text += 1
for _, e in FL.EXAMS:
    for q, st, an in e:
        for t in (q, *st, an):
            has('exam', t, PAGE); n_text += 1
for t, m in FL.GLOSSARY:
    has('glossary', m, PAGE); n_text += 1
kx = json.loads((ROOT / re.search(r'name="crs-kx" content="/?([^"]+)"', page)[1]).read_text(encoding='utf-8'))
TEX = {html.unescape(re.search(r'x-tex">(.*?)</annotation>', k, re.S)[1]) for k in kx}
for t in [t for u in FL.UNITS for t, _ in u['eqs']] + [L['eq'][0] for L in FL.LABS] + FL.FORMULAS:
    if t not in TEX:
        bad.append('formula not in the built formula file: ' + t)

# every printed "expression = value", read by ordinary precedence, so a/b × 10ⁿ without parentheses fails
SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-')
UNIT = r'(?<=[\d)⁰¹²³⁴⁵⁶⁷⁸⁹])\s*(?:kg/\(m·s\)|kg/m³|kg/s|m³/s|m²/s|m/s²|m/s|mm/s|s⁻¹|kWh|kW|MW|kPa|Pa|kN|N/m|N|mm|m⁴|m²|m³|L/s|m|rpm|times|W|cm³|g/cm³)(?=$|[\s,.;:)]).*$'
SCALE = {'kW': 1e3, 'MW': 1e6, 'kPa': 1e3, 'kN': 1e3, 'mm': 1e-3, 'mm/s': 1e-3}


def value(e):
    e = re.sub(r'(?<=\d),(?=\d{3})', '', e.strip().replace('−', '-').replace('×', '*').replace('½', '0.5').replace('π', 'pi').replace('√', 'sqrt'))
    e = re.sub(r'(cos) ?(-?[\d.]+)°', r'\1(radians(\2))', e)
    e = re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+', lambda m: '**(' + m[0].translate(SUP) + ')', e).replace('^', '**')
    e = re.sub(r'sqrt([\d.]+)', r'sqrt(\1)', re.sub(r'(\d|\))\s*\(', r'\1*(', e))
    if re.sub(r'\b(pi|sqrt|cos|radians)\b', '', e).strip('0123456789.+-*/() ') or not re.fullmatch(r'(?:pi|sqrt|cos|radians|[\d.+\-*/() ])+', e) or not re.search(r'\d', e):
        return None
    try:
        return float(eval(e, {'__builtins__': {}}, dict(pi=pi, sqrt=sqrt, cos=cos, radians=radians)))  # noqa: S307  own course text, digits and operators only
    except Exception:
        return None


PAIRS = []   # the equations read by steps_in, as printed


def steps_in(text):
    n = 0
    for seg in re.split(r'[;]|, (?=[A-Za-zΑ-Ωα-ω])|\. (?=[A-Z])|: |, so ', text):
        v = []
        for x in re.split(r'\s[=≈]\s', seg):
            x = x.strip().rstrip('.')
            y = re.sub(UNIT, '', x)
            v.append((value(y), y, x[len(y):].split(' ')[1:2]))
        for (a, ea, _), (b, eb, ub) in zip(v, v[1:]):
            if a is None or b is None or not re.search(r'[×/+−√^(]|[²³⁴]', ea):
                continue
            n += 1
            PAIRS.append(f'{ea} = {eb}')
            if ub and ub[0].rstrip(',.)') in SCALE and not .9 < abs(a / b) < 1.1:
                a /= SCALE[ub[0].rstrip(',.)')]
            m = re.search(r'[\d,]*\.?\d+', eb)[0]
            e10 = re.search(r'10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)$', eb)
            tol = .5000001 * 10 ** -(len(m.split('.')[1]) if '.' in m else 0) * (10 ** int(e10[1].translate(SUP)) if e10 else 1)
            if m.endswith('00') and '.' not in m and tol < .005 * abs(b):   # 99,600 and 31,700 are shown to 3 figures
                tol = 50
            if abs(a - b) > tol:
                bad.append(f'printed step: {ea} = {eb}, computed {a:.6g}')
    return n


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from strings(v)
    elif isinstance(o, (list, tuple)):
        for v in o:
            yield from strings(v)


n_steps = sum(steps_in(t) for o in (FL.UNITS, FL.LABS, FL.EXAMS, A, B) for t in strings(o))
rows = FL.CHECKS()
bad += [f'fluids.CHECKS {n}: computed {x:.6g}, printed {y}' for n, x, y in rows if abs(x - y) > .006 * abs(y)]
# Try it 9.3 on each of the six pages: the 252 kW and the wind speed that carries it, solved here from ½ρAV³ = P (Dec 26 2026: 23.6 m/s was
# the wind that carries the whole power of the water stream, not the turbine's 252 kW)
def try93(html_, where):
    x = plain(html_[(i := html_.index('id="u9-try3"')):html_.index('</div>', i)]); out = []
    area_ = pi * 5.0 ** 2; P_ = .40 * .5 * 1025 * area_ * 2.5 ** 3; lo, hi = 1., 60.
    for _ in range(80):
        m_ = (lo + hi) / 2
        lo, hi = (m_, hi) if .5 * 1.225 * area_ * m_ ** 3 < P_ else (lo, m_)
    speeds, powers = re.findall(r'([\d.]+) m/s', x), re.findall(r'([\d.]+) kW', x)
    if speeds != ['2.5', f'{lo:.1f}', f'{lo:.1f}'] or set(powers) != {f'{P_ / 1e3:.0f}'} or len(powers) != 3:
        out.append(f'{where} Try it 9.3: speeds {speeds}, powers {powers}, computed {lo:.1f} m/s and {P_ / 1e3:.0f} kW')
    return out


for lang in ('en', 'fr', 'es', 'ar', 'it', 'he'):
    h_ = (ROOT / ('' if lang == 'en' else lang) / FL.PAGE).read_text(encoding='utf-8')
    bad += try93(h_, lang)
    assert try93(h_.replace('17.4 m/s', '23.6 m/s'), lang) and try93(h_.replace('252 kW', '629 kW'), lang), 'Try it 9.3 check does not catch a planted error'
# ---------------------------------------------------------------- the five translated pages and their banks
from fluids_plus import checks_i18n  # noqa: E402
plain_page = re.sub(r'\s', '', PAGE.replace(',', ''))
EQ = {'page': sorted({q for q in PAIRS if re.sub(r'\s', '', q.replace(',', '')) in plain_page})}   # a quiz-only equation is looked for in its bank
for n, d in {**A, **B}.items():
    PAIRS.clear()
    for z in d['quiz']:
        steps_in(z[-1])
    EQ[n] = sorted(set(PAIRS))
assert len(EQ['page']) > 80 and sum(len(v) for k, v in EQ.items() if k != 'page') >= 30, {k: len(v) for k, v in EQ.items()}
i18n = checks_i18n.run(bad, EQ, want)
print('\n'.join(bad) or f'{len(C)} + {len(rows)} numbers recomputed, {n_steps} printed steps evaluated, Lab F solved, {n_text} texts, Try it 9.3 solved on six pages, 200 keys and 200 flashcards match the built page and banks\n{i18n}')
sys.exit(bool(bad))
