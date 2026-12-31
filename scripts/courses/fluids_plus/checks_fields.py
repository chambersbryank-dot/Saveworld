"""Part of checks.py (FLUIDS-001, FLUIDS-002l and n): each recomputed value against the exact field it is printed in, on the six pages
and in the sixty banks, and planted errors that must be caught.
Fields: T8.2a = Try it 8.2, answer (q question, h hint, s1.. steps, a answer); E worked example; P practice (q, a); X1 midterm, X2 final;
Q8.6k / w = quiz question 8.6, right answer / explanation; C9.13 = back of flashcard 9.13; Lab tables by row and column."""
import copy
import html
import importlib.util
import json
import re
from math import cos, log10, pi, radians, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LANGS = ('en', 'fr', 'es', 'ar', 'it', 'he')
PAGE = 'Fluid_Mechanics.html'
RPM = {'fr': 'tr/min', 'it': 'giri/min', 'he': 'סל״ד'}
SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-')
G, RW, MU, RA, MUA = 9.81, 998, 1.002e-3, 1.225, 1.789e-5


def text(h):
    h = re.sub(r'<sup class="crs-cite">.*?</sup>', '', h, flags=re.S)
    return re.sub(r'\s+', ' ', re.sub('[\u200e\u200f\u2066-\u2069]', '', html.unescape(re.sub(r'<[^>]+>', '', h)))).strip()


def flat(t, lang='en'):
    """spaces and thousands separators out, one word for rpm: the printed value reads the same in the six languages"""
    t = re.sub(r'(?<=\d)[,\u00a0\u202f](?=\d{3}(?!\d))', '', t).replace(RPM.get(lang, 'rpm'), 'rpm')
    return re.sub(r'\s', '', t).replace('_', '')


def number(tok):
    """(value, half a unit in the last printed digit) of the last number in tok, with its sign and signed power of ten"""
    m = re.findall(r'([−-]?)(\d[\d,]*\.?\d*)(?:\s*×\s*10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+))?', tok)[-1]
    d = m[1].replace(',', '')
    e = 10.0 ** int(m[2].translate(SUP)) if m[2] else 1.0
    half = .5000001 * 10 ** -(len(d.split('.')[1]) if '.' in d else 0)
    if d in ('49800', '99600', '149400', '31700'):   # Reynolds numbers printed to the nearest hundred
        half = 50
    return (-1 if m[0] else 1) * float(d) * e, half * e


def exact(x, tok):
    v, h = number(tok)
    return abs(x - v) <= h * (1 + 1e-9)


# ---------------------------------------------------------------- reading a page
def lis(x):
    return [text(v) for v in re.findall(r'<li>(.*?)</li>', x, re.S)]


def cut(s, a, b):
    i = s.index(a)
    return s[i:s.index(b, i + len(a))]


def read(page, banks):
    F = {}

    def card(key, x):
        F[key + 'q'] = text(re.search(r'<p class="crs-q"><strong>.*?</strong>(.*?)</p>', x, re.S)[1])
        for j, v in enumerate(lis(x[x.rindex('<ol>'):]), 1):
            F[f'{key}s{j}'] = v
        F[key + 'a'] = text(re.search(r'<p class="crs-ans"><strong>.*?</strong>(.*?)</p>', x, re.S)[1])
    for n in range(1, 11):
        u = cut(page, f'<section class="crs-unit" id="u{n}"', '</section></details>')
        for j, x in enumerate(re.findall(r'<div class="crs-card crs-worked">.*?</details>', u, re.S), 1):
            card(f'E{n}.{j}', x)
        for j, x in enumerate(re.findall(rf'<div id="u{n}-try\d" class="crs-card crs-worked crs-tryit">.*?</details></div>', u, re.S), 1):
            card(f'T{n}.{j}', x)
            F[f'T{n}.{j}h'] = text(re.search(r'</summary><p>(.*?)</p>', x, re.S)[1])
        for j, (q, a) in enumerate(re.findall(r'<li><p>(.*?)</p>.*?</summary><p>(.*?)</p>', u[u.index('<ol class="crs-prac">'):], re.S), 1):
            F[f'P{n}.{j}q'], F[f'P{n}.{j}a'] = text(q), text(a)
        F[f'K{n}'] = ' '.join(lis(cut(u, '<ul class="crs-key">', '</ul>')))
        for j, z in enumerate(banks[n]['quiz'], 1):
            F[f'Q{n}.{j}q'], F[f'Q{n}.{j}k'], F[f'Q{n}.{j}w'] = text(z['q']), text(z['opts'][z['ok']]), text(z['why'])
        for j, z in enumerate(banks[n]['cards'], 1):
            F[f'C{n}.{j}'] = text(z['b'])
    ex = cut(page, '<section id="exam"', '</section>')
    for k, o in enumerate(re.findall(r'<ol class="crs-prac">(.*?)</details></li></ol>', ex, re.S), 1):
        for j, a in enumerate(re.findall(r'<p class="crs-ans"><strong>.*?</strong>(.*?)</p>', o + '', re.S), 1):
            F[f'X{k}.{j}a'] = text(a)
    for x in 'ABCDEF':
        L = cut(page, f'id="lab{x}"', 'crs-planet-s')
        for r, row in enumerate(re.findall(r'<tr>(.*?)</tr>', cut(L, '<tbody>', '</tbody>'), re.S), 1):
            for c, v in enumerate(re.findall(r'<td>(.*?)</td>', row, re.S), 1):
                F[f'L{x}.{r}.{c}'] = text(v)
        F[f'L{x}n'] = text(re.search(r'<p class="crs-note">(.*?)</p>', L, re.S)[1])
        for j, v in enumerate(lis(re.findall(r'<ol>.*?</ol>', L, re.S)[1]), 1):
            F[f'L{x}s{j}'] = v
    return F


# ---------------------------------------------------------------- the values, computed here
V = []   # field, computed value in the printed unit, printed value


def v(field, *pairs):
    V.extend((field, x, t) for x, t in pairs)


hal = lambda Re, r: (-1.8 * log10((r / 3.7) ** 1.11 + 6.9 / Re)) ** -2  # noqa: E731
area = lambda d: pi * d * d / 4  # noqa: E731
stokes = lambda d: (2500 - RW) * G * d * d / (18 * MU)  # noqa: E731
v('E1.1s1', (2 / .001, '2000 s⁻¹')); v('E1.1a', (MU * 2 / .001, '2.00 Pa')); v('E1.2a', (4 * .0728 / (RW * G * .001) * 1e3, '29.7 mm')); v('E1.3a', (MU / RW, '1.004 × 10⁻⁶ m²/s'))
v('P1.1a', (1025 / RW, '= 1.027')); v('P1.2a', (4 * .0728 / (RW * G * .0005) * 1e3, '59.5 mm')); v('P1.3a', (MU / MUA, '= 56.0')); v('P1.4a', (917 / 1025 * 100, '89.5%'))
v('E2.1a', (RW * G * 10 / 1e3, '97.9 kPa')); Fg = RW * G * 1.5 * 6 / 1e3; v('E2.2s2', (Fg, '88.1 kN')); v('E2.2s3', (2 * 27 / 12, '4.5 m⁴')); v('E2.2a', (Fg, '88.1 kN'), (1.5 + 4.5 / 9, '2.0 m'))
v('E2.3s2', (12600 * G * .1, '= 12,361 Pa')); v('E2.3a', (12600 * G * .1 / 1e3, '12.4 kPa')); v('P2.1a', (1000 * G * .002, '19.6 N')); v('P2.2a', (101.3 + RW * G * 10 / 1e3, '199.2 kPa'))
v('E3.1a', (sqrt(2 * G * 5), '9.90 m/s')); v('E3.2a', (.9 * 1000 * G * 5000 / 1e6, '44.1 MW')); v('E3.3a', (1000 * G * .05 * 25 / .75 / 1e3, '16.4 kW'))
v('P3.1a', (.0004 / area(.02), '1.27 m/s'), (.0004 / area(.01), '5.09 m/s')); v('P3.2a', (200000 / 1000 / G, '20.4 m'))
Fj = 1000 * area(.05) * 400; v('E4.1s1', (area(.05), '1.963 × 10⁻³ m²')); v('E4.1a', (Fj, '785 N')); v('E4.2a', (Fj * 1.5, '1178 N'))
Fp = 1000 * .01 * 15 * (1 - cos(radians(165))); one_ = .01 * 15 / 30   # one bucket alone meets A(V − U) = Q(V − U)/V
v('E4.3s1', (Fp, '= 294.9 N')); v('E4.3s3', (one_, '0.005 m³/s'), (1000 * one_ * 15 * (1 - cos(radians(165))), '147.4 N')); v('E4.3a', (Fp, '294.9 N'), (Fp * 15 / 1e3, '4.42 kW'), (.5 * 1000 * .01 * 900 / 1e3, '4.5 kW'))
Qt = pi * .002 ** 4 * 100 / (8 * MU); Vt = Qt / (pi * .002 ** 2)
v('E5.1s1', (Qt, '6.27 × 10⁻⁷ m³/s')); v('E5.1a', (Qt, '6.27 × 10⁻⁷ m³/s'), (Vt, '0.0499 m/s'), (2 * Vt, '0.0998 m/s'), (RW * Vt * .004 / MU, 'Re = 199')); v('E5.2a', (MU / .002, '0.501 Pa'))
v('E6.2a', (10 / sqrt(20), '2.24 m/s')); v('E6.3a', (20 ** 3, '× 8000'), (20 ** 3.5, '× 35,777'))
Re7 = RW * 2 * .05 / MU; f7 = hal(Re7, .0009); h7 = lambda V_: hal(RW * V_ * .05 / MU, .0009) * 2000 * V_ * V_ / 2 / G  # noqa: E731
v('E7.1s1', (Re7, '= 99,600')); v('E7.1a', (Re7, '9.96 × 10⁴'), (f7, 'f = 0.0216')); v('E7.2a', (h7(2), '8.82 m')); v('E7.3a', (64 / 1500, 'f = 0.0427'), (.5 * 4 / 2 / G, '0.102 m')); v('P7.1a', (4 * .02 / .6, '0.133 m'))
v('E8.1a', (sqrt(30 / 12000), '0.05 m³/s'), (10 + 5000 * 30 / 12000, '22.5 m')); v('E8.2a', (1000 * G * .05 * 22.5 / .75 / 1e3, '14.7 kW'))
v('E8.3a', (.05 * 5 / 6, '0.0417 m³/s'), (30 * 25 / 36, '20.8 m'), ((5 / 6) ** 3 * 100, '57.9%')); v('P8.3a', (.8 ** 3 * 100, '51.2%'))
v('E9.1s1', (RA * 20 * .22 / MUA, '= 3.01 × 10⁵')); v('E9.1a', (RA * 20 * .22 / MUA, '3.01 × 10⁵'), (.47 * .5 * RA * 400 * pi * .11 ** 2, '4.38 N'))
v('E9.2s2', (RW * stokes(50e-6) * 50e-6 / MU, '= 0.102')); v('E9.2a', (stokes(50e-6) * 1e3, '2.04 mm/s'))
Pw = .5 * RA * pi * 2500 * 1000 / 1e6; v('E9.3s1', (pi * 2500, '= 7854 m²')); v('E9.3a', (Pw, '4.81 MW'), (Pw * 16 / 27, '2.85 MW')); v('K9', (16 / 27 * 100, '≈ 59.3%'))
Vm = .5 ** (2 / 3) * .001 ** .5 / .013; Fr = 6 / sqrt(G * .5); y2 = .25 * (sqrt(1 + 8 * Fr * Fr) - 1)
v('E10.1a', (Vm, '1.53 m/s'), (2 * Vm, '3.06 m³/s')); v('E10.2s1', (Fr, '= 2.71')); v('E10.2a', (Fr, 'Fr = 2.71'), (y2, '1.68 m'), ((y2 - .5) ** 3 / (2 * y2), '0.491 m')); v('E10.3a', ((4 / G) ** (1 / 3), '0.742 m'))
v('P10.1a', (3 / sqrt(G), '0.958')); v('P10.2a', (1 + 9 / 2 / G, '1.459 m')); v('P10.3a', (2 / 1.53, '1.31 m'))
v('X1.1a', (MU / .0005, '2.00 Pa')); v('X1.2a', (1025 * G * 25 / 1e3, '251.4 kPa')); v('X1.3a', (.88 * 1000 * G * 800 / 1e6, '6.91 MW')); v('X1.4a', (500, '500 N')); v('X1.5a', (2 * Qt, '1.25 × 10⁻⁶ m³/s'))
v('X2.1a', (2, '2 m/s')); v('X2.2a', (.02 * 2000 * 2.25 / 2 / G, '4.59 m')); v('X2.3a', (25 * 1.5625, '39.1 m')); v('X2.4a', (.5 * RA * pi * 1600 * 512 / 1e6, '1.58 MW')); v('X2.5a', (4 / sqrt(G * .4), '2.02')); v('X2.6a', ((9 / G) ** (1 / 3), '0.972 m'))
v('LEn', (RW * stokes(50e-6) * 50e-6 / MU, 'Re = 0.102'), (RW * stokes(100e-6) * 100e-6 / MU, 'Re = 0.81'), (RW * stokes(200e-6) * 200e-6 / MU, 'Re = 6.5'))
v('LCs1', (.0004 / area(.016), '= 1.99 m/s')); v('LCs2', (RW * .0004 / area(.016) * .016 / MU, '= 31,700')); v('LDs1', (h7(2), '= 8.82 m')); v('LDs2', (h7(3) / h7(1), '= 8.0')); v('LEs1', (stokes(50e-6) * 1e3, '= 2.04 mm/s'))
v('LAs1', (80, '= 80 cm³')); v('LAs2', (2.5, '= 2.50 g/cm³'), (2500, '= 2500 kg/m³')); v('LBs1', (sqrt(2 * G * .2), '= 1.98 m/s')); v('LBs2', (2 * sqrt(.06), '= 0.49 m'))
# answers and keys printed with fewer digits than the working, and exact ratios
v('T8.2a', ((101300 - 2340) / RW / G - 4.2, '= 5.9 m'), ((101300 - 2340) / RW / G - 8.2, '1.9 m')); v('T8.3a', (4000 / .8, '5000')); v('T3.2a', (sqrt(40 / (1 - 1 / 16)) * area(.05) * 1e3, '12.8 L/s'))
v('T4.3a', (25, 'U = 25 m/s')); v('T5.2a', (8, '8.0 m/s²'), (16, '16 m/s²')); v('T6.2a', (20 * 5, '100 m/s')); v('T6.3a', (30 * 25 ** 3 / 1e3, '469 kN'), (10 / 5, '= 2.0 m/s')); v('E5.3a', (2 * 2, '(4, 4)'))
v('Q2.7k', (4, '4')); v('Q2.9k', (20 - 12, '8 N')); v('Q2.9w', (20 - 12, '= 8 N')); v('Q2.10k', (.7, '0.70')); v('Q3.1k', (2 * 4, '8.0 m/s')); v('Q3.6k', (sqrt(4), '2'))
v('Q4.7k', (30 - 10, '20 m/s')); v('Q4.7w', (30 - 10, '= 20 m/s')); v('Q4.12k', (2 ** 2, '4')); v('Q5.14k', ((1.1 ** 4 - 1) * 100, '46%')); v('Q5.20k', (2 ** 4, '16'))
v('Q6.2k', (7 - 3, '4')); v('Q6.10k', (10, '10')); v('Q6.18k', (sqrt(25), '5')); v('Q7.1k', (.1 * .01 / 1e-6, '= 1000')); v('Q7.2k', (64 / 800, '0.080')); v('Q7.2w', (64 / 800, '= 0.080')); v('Q7.7k', (2 ** 2, '4')); v('Q7.8k', (2 ** 5, '32')); v('Q7.8w', (2 ** 5, '= 32'))
v('Q8.2w', (1000 * G * .04 * 25 / 1e3, '= 9.81 kW'), (1000 * G * .04 * 25 / 14e3, '= 0.70')); v('Q8.6k', (1.2, '1.2')); v('Q8.8k', (.9 ** 3 * 100, '73%')); v('Q9.9k', (2 ** 3, '8')); v('Q9.13k', (3 ** 2, '9')); v('Q9.14k', (1.5 ** 3, '3.4'))
v('Q10.17w', (sqrt(73), '8.54')); v('Q10.20w', (2 ** 1.5, '= 2.83')); v('C9.17', (16 / 27 * 100, '59.3%')); v('C10.8', (1.5, '1.5')); v('P4.2a', (2 ** 2, '4')); v('P7.2a', (2 ** 2, '4')); v('P9.1a', (2 ** 3, '8')); v('P6.3a', (10, '10'))
v('T3.4a', (12 + 4, '= 16 m')); v('Q7.15k', (2 * 20, '40 m'))
v('T10.2s4', (2 + 2.25 / 2 / G - 1.5 * (9 / G) ** (1 / 3), '= 0.657 m'), (2 + 2.25 / 2 / G, '2.115')); v('T10.2s2', (2 + 2.25 / 2 / G, '= 2.115 m'))
# every cell of the data tables, computed row by row (Lab F is solved in checks.py): row -> (computed, printed)
CELL = {'LA': {(3, 2): (80, '80 cm³'), (4, 2): (2500, '2500 kg/m³')}, 'LB': {(2, 2): (sqrt(2 * G * .2), '1.98 m/s'), (4, 2): (2 * sqrt(.06), '0.49 m')},
        'LC': {(2, 2): (.4, '0.4 L/s'), (4, 2): (.0004 / area(.016), '1.99 m/s'), (5, 2): (RW * .0004 / area(.016) * .016 / MU, '31,700')},
        'LD': {(V_, c): z for V_, row in ((1, ('49,800', '0.0235', '2.39')), (2, ('99,600', '0.0216', '8.82')), (3, ('149,400', '0.0209', '19.2')))
               for c, z in enumerate(((V_, str(V_)), (RW * V_ * .05 / MU, row[0]), (hal(RW * V_ * .05 / MU, .0009), row[1]), (h7(V_), row[2])), 1)},
        'LE': {(r, c): z for r, d, row in ((1, 50, ('2.04 mm/s', '0.102')), (2, 100, ('8.17 mm/s', '0.81')))
               for c, z in enumerate(((d, f'{d} µm'), (stokes(d * 1e-6) * 1e3, row[0]), (RW * stokes(d * 1e-6) * d * 1e-6 / MU, row[1])), 1)}}
# where each value of checks.py is printed: unit -> printed text -> fields
WHERE = {
    1: {'F = 30 N': 'T1.1a', '3.77 m/s': 'T1.2s1', '1885 Pa': 'T1.2s2', '0.01508': 'T1.2s3', '28.4 N': 'T1.2s4',
        '107 W': 'T1.2a', 'h = −4.6 mm': 'T1.3a', '60 Pa': 'Q1.3k Q1.3w', '848 kg/m³': 'Q1.5k Q1.5w', '291 Pa': 'Q1.16k Q1.16w'},
    2: {'32.1 kPa': 'T2.1a', '36.7 kN': 'T2.2s2 T2.2a', '2.65 m': 'T2.2a', '24.0 kPa': 'T2.3a', '1.46 m': 'T2.4s1 T2.4a',
        '0.49 m': 'T2.4a', '1.95 m': 'T2.4a', '39.2 kPa': 'Q2.1k Q2.1w', '1.36 m': 'Q2.14k Q2.14w', '5000 N': 'Q2.17k Q2.17w',
        '−46 kPa': 'Q2.20k Q2.20w'},
    3: {'28.6 m/s': 'T3.1a', '6.53 m/s': 'T3.2s3', '0.0128 m³/s': 'T3.2a', '106 kW': 'T3.3a', '4.83 kW': 'T3.4s2 T3.4a',
        '24.1 kWh': 'T3.4s3 T3.4a', '7.9 m/s': 'Q3.5k Q3.5w', '1.77 MW': 'Q3.11k Q3.11w', '0.82 m': 'Q3.13k Q3.13w', '15.3 m': 'Q3.17k Q3.17w'},
    4: {'3.82 m/s': 'T4.1s1', '1178 N': 'T4.1s2', '114.6 N': 'T4.1s3', '1.83 kN': 'T4.1a', '4.52 m/s': 'T4.2s1',
        '30.56 m/s': 'T4.2s1', '457 kPa': 'T4.2a', '1515 N': 'T4.2s3', '390.6': 'T4.2s4', '1.12 kN': 'T4.2a',
        '1124.4 N': 'T4.2s4', '398 rpm': 'T4.3s2 T4.3a', '3932 N': 'T4.3s3', '98.3 kW': 'T4.3a', '100 kW': 'T4.3a',
        '300 N': 'Q4.3k Q4.3w', '0.50': 'Q4.13k Q4.13w', '30 kg/s': 'Q4.18k Q4.18w'},
    5: {'25.5 kPa': 'T5.3s1 T5.3a', '0.318 m/s': 'T5.3s2', 'Re = 55': 'T5.3a', '1.46': 'Q5.14w'},
    6: {'6.88 m/s': 'T6.2a', '1.460 × 10⁻⁵': 'T6.2q T6.2s2', '468,750': 'T6.3s2 T6.3s3', '4.69 MW': 'T6.3a'},
    7: {'1.99 m/s': 'T7.1s1', '0.202 m': 'T7.1s1', '1.59 × 10⁵': 'T7.1s2', 'f = 0.0193': 'T7.1s3', '12.2 m': 'T7.1s4',
        '1.2 m': 'T7.1s5', '13.4 m': 'T7.1a', '2.76': 'T7.2s2 T7.2s3', '0.0133': 'T7.2a', '0.0367': 'T7.2a',
        '0.24 m': 'T7.3s1 T7.3a', '8.2 × 10⁴': 'T7.3s2 T7.3a', '18.2 Pa': 'T7.3a', '= 5.2': 'T7.4s1', '1.97 m': 'T7.4s3 T7.4a',
        '70%': 'T7.4a', '2.0 m': 'Q7.10q Q7.10k Q7.10w'},
    8: {'7778': 'T8.1s1 T8.1s2 T8.1s4', '0.0309 m³/s': 'T8.1s3 T8.1a', '22.4 m': 'T8.1a', '10.11 m': 'T8.2s1', '5.91 m': 'T8.2s2',
        '15.4 kW': 'T8.3s1 T8.3a', '76,800': 'T8.3s3', '43,200': 'T8.3a', '36%': 'T8.3a', '70%': 'Q8.2k',
        '0.729': 'Q8.8w'},
    9: {'1.03 × 10⁵': 'T9.1s1 T9.1s2 T9.1s3', '7.8 mm': 'T9.1s2 T9.1a', '0.00414': 'T9.1s3 T9.1s4', '0.023 N': 'T9.1a', '364 N': 'T9.2s1 T9.2a',
        '10.9 kW': 'T9.2s2 T9.2a', '1.8 kW': 'T9.2a', '252 kW': 'T9.3s2 T9.3a', '= 17.4 m/s': 'T9.3s3', '17.4 m/s': 'T9.3s3 T9.3a',
        '3.375': 'Q9.14w', '2.25': 'Q9.20k Q9.20w'},
    10: {'6.48 m²': 'T10.1s1', '8.37 m': 'T10.1s2', '0.775 m': 'T10.1s2', '0.675 m/s': 'T10.1s3 T10.1a', '4.37 m³/s': 'T10.1a',
        '0.339': 'T10.2s1 T10.2a', '2.115 m': 'T10.2s2', '2.11 m': 'T10.2a', '0.972 m': 'T10.2s3 T10.2a', '1.458 m': 'T10.2s3',
        '0.657 m': 'T10.2s4 T10.2a', '4.04': 'T10.3s1', '2.09 m': 'T10.3a', '2.093 m': 'T10.3s2', '1.45 m': 'T10.3s3 T10.3a',
        '228 kW': 'T10.3a', '0.246 m³/s': 'T10.4s2 T10.4a', '2.8': 'T10.4a Q10.20k', '0.67 m': 'Q10.2k Q10.2w', '0.64': 'Q10.5k Q10.5w',
        '3.8': 'Q10.17k Q10.17w'},
}
TRY93 = 'V_air = 2.5 × (0.40 × 1025/1.225)^(1/3) = 17.4 m/s'
# words that must stand with the Betz limit (Unit 9 text), in each language
OPEN = {'en': 'unconfined', 'fr': 'non confiné', 'es': 'sin confinar', 'ar': 'غير محصور', 'it': 'non confinata', 'he': 'לא תחום'}


def run(pages, banks, C, BIND, slots):
    """list of faults. pages: language -> html; banks: language -> unit -> bank; C: checks.py's values; BIND: their fields"""
    bad = []
    for lang in pages:
        try:
            F = {k: flat(x, lang) for k, x in read(pages[lang], banks[lang]).items()}
        except (ValueError, TypeError, IndexError, AttributeError) as e:
            bad.append(f'{lang}: page structure: {e!r}'); continue
        no = lambda m, lang=lang: bad.append(f'{lang} {m}')  # noqa: E731

        def at(field, tok):
            t = flat(tok)
            if not re.search(r'(?<![\d.])' + re.escape(t) + r'(?![\d])' if t[0].isdigit() else re.escape(t) + r'(?!\d)', F.get(field, '')):
                no(f'{field}: {tok} is not printed there')
        for field, x, tok in V:
            if not exact(x, tok):
                no(f'{field}: {tok}, computed {x:.6g}')
            at(field, tok)
        for (u, _, _, tok), fields in zip(C, BIND, strict=True):
            for field in fields.split():
                at(field, tok)
        for lab, cells in CELL.items():
            for (r, c), (x, tok) in cells.items():
                got = F.get(f'{lab}.{r}.{c}', '')
                if not exact(x, tok) or (got.split('(')[0] if lab == 'LE' and c == 1 else got) != flat(tok):
                    no(f'{lab} row {r} column {c}: {got}, computed {x:.6g}')
        # Try it 9.3, solved here by bisection from ½ρAV³ = P
        P = .40 * .5 * 1025 * pi * 25 * 2.5 ** 3; lo, hi = 1., 60.
        for _ in range(80):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if .5 * RA * pi * 25 * m ** 3 < P else (lo, m)
        t = ''.join(F.get(k, '') for k in ('T9.3q', 'T9.3h', 'T9.3s1', 'T9.3s2', 'T9.3s3', 'T9.3a'))
        if F.get('T9.3s3', '').rstrip('.') != flat(TRY93) or re.findall(r'([\d.]+)m/s', t) != ['2.5', f'{lo:.1f}', f'{lo:.1f}'] or re.findall(r'(\d+)kW', t) != [f'{P / 1e3:.0f}'] * 2 or '0.593' in t:
            no(f'T9.3: the wind equation, the speeds or the powers are not {TRY93}, {lo:.1f} m/s, {P / 1e3:.0f} kW')
        a = pages[lang].index('<section class="crs-unit" id="u9"')
        k = text(pages[lang][a:pages[lang].index('</section></details>', a)]).count(OPEN[lang])
        if k < 4:   # key concept, equation caption, misconception and glossary
            no(f'Unit 9: the Betz limit stands without its scope ("{OPEN[lang]}" {k} times)')
        bad += [f'{lang} {m}' for m in slots(pages[lang], lang)]
    return bad


def mutations(pages, banks, C, BIND, slots):
    """each planted error must be caught, in the right field"""
    out = []

    def page(name, lang, start, a, b, want):
        p = pages[lang]; i = p.index(a, p.index(start))
        out.append((f'{name} ({lang})', want, {lang: p[:i] + b + p[i + len(a):]}, {lang: banks[lang]}))

    def bank(name, lang, f, want):
        z = copy.deepcopy(banks[lang]); f(z); out.append((f'{name} ({lang})', want, {lang: pages[lang]}, {lang: z}))
    for lang in pages:
        page('0.40 lost from the wind equation, answer kept', lang, 'id="u9-try3"', '(0.40 × 1025/1.225)', '(1025/1.225)', 'T9.3')
        page('Lab D row 1 head loss swapped with row 2', lang, 'id="labD"', '<td>2.39</td>', '<td>8.82</td>', 'LD row 1')
        page('negative exponent changed', lang, 'id="u1"', '1.004 × 10⁻⁶', '1.004 × 10⁻⁵', 'E1.3a')
        page('formula slot pointed at another formula', lang, 'id="u4"', 'data-kx="', 'data-kx="1', 'formula')
    page('answer changed, step left right', 'en', 'id="u8-try2"', 'NPSH<sub>A</sub> = 5.9 m,', 'NPSH<sub>A</sub> = 59 m,', 'T8.2a')
    page('pressure step left right, answer ten times too large', 'en', 'id="u2"', '12.4 kPa', '124 kPa', 'E2.3a')
    page('minus sign of an exponent lost', 'fr', 'id="u5"', '6.27 × 10⁻⁷', '6.27 × 10⁷', 'E5.1')
    page('Lab E rows swapped, first cell', 'he', 'id="labE"', '2.04 mm/s', '8.17 mm/s', 'LE row 1')
    page('toolkit or lab formula slot repeated', 'en', 'id="labE"', 'data-kx="', 'data-kx="0" data-x="', 'formula')
    bank('changed right answer', 'en', lambda z: z[8]['quiz'][1].update(ok=(z[8]['quiz'][1]['ok'] + 1) % 4), 'Q8.2')
    bank('exponent in an Arabic explanation', 'ar', lambda z: z[8]['quiz'][7].update(why=z[8]['quiz'][7]['why'].replace('0.729', '0.792')), 'Q8.8w')
    for lang in ('en', 'it'):
        out.append((f'scope taken away from the Betz limit ({lang})', 'Betz', {lang: pages[lang].replace(OPEN[lang], '')}, {lang: banks[lang]}))
    return [(n, any(w in m for m in run(p, b, C, BIND, slots))) for n, w, p, b in out]


def make_slots(units, labs, formulas, panels, swaps):
    """formula slots: the TeX behind every data-kx, in page order, and the line of plain text under it"""
    spec = importlib.util.spec_from_file_location('tex_plain_mod', ROOT / 'scripts/tex-plain.py')
    tp = importlib.util.module_from_spec(spec); spec.loader.exec_module(tp)

    def slots(page, lang):
        kx = json.loads((ROOT / re.search(r'name="crs-kx" content="(?:\.\./|/)?([^"]+)"', page)[1]).read_text(encoding='utf-8'))
        T = [html.unescape(re.search(r'x-tex">(.*?)</annotation>', k, re.S)[1]) for k in kx]
        get = lambda x: [T[int(i)] if int(i) < len(T) else '?' for i in re.findall(r'data-kx="(\d+)"', x)]  # noqa: E731
        fix = (lambda t: t) if lang == 'en' else (lambda t: swaps.get(t, t))
        want = [(f'u{u["id"][1:]}', cut(page, f'<section class="crs-unit" id="{u["id"]}"', '</section></details>'), [t for t, _ in u['eqs']]) for u in units]
        want += [(L['id'], cut(page, f'id="{L["id"]}"', 'crs-planet-s'), [L['eq'][0]]) for L in labs]
        want += [('formula sheet', cut(page, '<section id="formulas">', '</section>'), formulas), ('toolkit', cut(page, 'id="fluids-toolkit"', '<!-- OCW:START -->'), panels)]
        out = [f'formula slots of {n}: {[x for x in get(p) if x not in map(fix, w)][:2] or "order or number"} differ from the source' for n, p, w in want if get(p) != [fix(t) for t in w]]
        for i, line in re.findall(r'data-kx="(\d+)"[^>]*></template></div><p class="crs-eqtext" dir="ltr">(.*?)</p>', page, re.S):
            t = T[int(i)] if int(i) < len(T) else '?'
            bare = lambda x: re.sub(r'[_(){}\s]', '', x)  # noqa: E731  subscript marks and their brackets
            if t not in panels and bare(text(line)) != bare(text(html.escape(tp.tex_plain(t), quote=False))):
                out.append(f'formula slot {i}: {t} stands above "{text(line)}"')
        return out
    return slots


def table(C, planted):
    """VERIFICATION.md: the ledger rows, every value and every planted error, in the agreement's six columns"""
    head = '| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|'
    kind = {'E': 'Example', 'T': 'Try it', 'P': 'Practice', 'Q': 'Quiz question', 'C': 'Flashcard', 'X': 'Exam set', 'K': 'Key concepts, Unit', 'L': 'Lab'}
    f = lambda k: f'{kind[k[0]]} {k[1:]}'  # noqa: E731
    o = ['# Fluid Mechanics (ENGR 330): verification table', '', 'Made by `python3 scripts/courses/fluids_plus/checks.py --table`. "Pass" is the builder\'s own check; the independent review is separate.', '',
         '## 1. Ledger rows', '', '| Ledger ID | File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |', '|---|---|---|---|---|---|---|',
         (Path(__file__).parent / 'ledger_rows.md').read_text(encoding='utf-8').strip(), '',
         '## 2. Values (each found in its field on the six pages or in the six banks)', '', head]
    o += [f'| Fluid_Mechanics.html or bank, Unit {u} | {", ".join(map(f, WHERE[u][t].split()))} | {t} | {x * (100 if t.endswith("%") else 1):.6g} | Pass | None |' for u, x, _, t in C]
    o += [f'| Fluid_Mechanics.html or bank | {f(k)} | {t} | {x:.6g} | Pass | None |' for k, x, t in V]
    o += [f'| Fluid_Mechanics.html | {f(k)}, row {r}, column {c} | {t} | {x:.6g} | Pass | None |' for k, d in CELL.items() for (r, c), (x, t) in d.items()]
    o += ['', '## 3. Planted errors', '', head] + [f'| checks_fields.py | {n} | must be caught | caught | Pass | None |' for n, ok in planted if ok]
    (Path(__file__).parent / 'VERIFICATION.md').write_text('\n'.join(o) + '\n', encoding='utf-8')
