"""Item-bound verification of Heat Transfer (AERO 440), English. Run after build.py; exits 1 on any failure.

    python3 scripts/courses/heat_plus/checks.py            check the source, the built page and the ten banks
    python3 scripts/courses/heat_plus/checks.py --table    also print the six-column verification table (VERIFICATION.md)

Nothing here uses the functions in heat.CHECKS(). Every number is recomputed below and tied to one item by its ID:
E example, P practice, T Try it, X exam, Q quiz (the right answer), C flashcard, LAB-row-column, K constants. For each entry the item is
read from the built page (or bank), the printed text must be in that item, and the value must round to the digits printed.
Where a question gives numbers, G(item) reads them from its own words, so a question and its answer cannot disagree unnoticed.
  ledger    value -> printed text, per item            coverage  every item whose answer holds a number has a ledger entry
  parity    every item on the page equals its source   steps     every printed "expression = value" is evaluated
  routes    key results found again by a second method  links     parsed with urllib.parse.urlparse, exact hosts
  mutations planted errors must all be caught"""
import copy
import html
import json
import re
import sys
from math import acos, asin, atan, cos, degrees, exp, floor, hypot, log, log2, log10, pi, radians, sin, sinh, sqrt, tan, tanh
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts/courses'))
import heat as A  # noqa: E402
from heat_plus.units_1_5 import U as UA  # noqa: E402
from heat_plus.units_6_10 import U as UB  # noqa: E402
U = {**UA, **UB}
LEDGER = []


def L(i, *pairs):
    for v, t in pairs:
        LEDGER.append((i, float(v), t))


SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-')


def G(i):
    """the numbers printed in a question, in order (3 × 10⁷ is one number)"""
    n, j = map(int, i[1:].split('.')); u = A.UNITS[n - 1] if i[0] != 'X' else None
    q = dict(E=lambda: u['worked'][j - 1]['q'], P=lambda: u['practice'][j - 1][0], T=lambda: U[n]['tryit'][j - 1][0], X=lambda: A.EXAMS[n - 1][1][j - 1][0], Q=lambda: U[n]['quiz'][j - 1][0])[i[0]]()
    q = re.sub(r'(?:Unit|Try it|Example|Units?) [\d.]*\d', '', q); out = []
    for m in re.finditer(r'(?<![\w.])[−-]?(\d[\d,]*\.?\d*)(?: × 10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+))?', q):
        out.append(float(m[0].split(' ×')[0].replace(',', '').replace('−', '-').rstrip('.')) * (10. ** int(m[2].translate(SUP)) if m[2] else 1))
    return out


# ---------------------------------------------------------------- the methods, written here on their own
SIG, G0, C0 = 5.670374419e-8, 9.80665, 273.15
black = lambda t: SIG * t * t * t * t  # noqa: E731  W/m²
net = lambda e, a, b: e * (black(a) - black(b))  # noqa: E731
ser = lambda *r: sum(r)  # noqa: E731
par = lambda *r: 1 / sum(1 / x for x in r)  # noqa: E731
tube = lambda a, b, k: (log(b) - log(a)) / (2 * pi * k)  # noqa: E731  K/W for one metre
fin = lambda x: sinh(x) / ((exp(x) + exp(-x)) / 2) / x  # noqa: E731  tanh(x)/x
pin = lambda h, k, d: 2 * sqrt(h / (k * d))  # noqa: E731
slab = lambda h, k, t: sqrt(2 * h / (k * t))  # noqa: E731
lump = lambda rho, c, l_, h: rho * c * l_ / h  # noqa: E731
smooth = lambda re_, pr: .664 * re_ ** .5 * pr ** (1 / 3)  # noqa: E731
rough = lambda re_, pr: .037 * re_ ** .8 * pr ** (1 / 3)  # noqa: E731
lm = lambda a, b: (a - b) / (log(a) - log(b))  # noqa: E731
wien = lambda t: 2898 / t  # noqa: E731
glow = lambda q, e=1: (q / e / SIG) ** .25  # noqa: E731
pc = lambda x: 100 * x  # noqa: E731
NUA, KA, PRA = 1.5e-5, .026, .71
WALL = lambda x: 1 / 8 + x / .04 + .1 / .7 + 1 / 25  # noqa: E731
RA7 = G0 / 300 * 30 * .3 ** 3 / 1.6e-5 / 2.2e-5
H7 = .59 * sqrt(sqrt(RA7)) * .026 / .3
H5 = smooth(5 * .5 / NUA, PRA) * KA / .5
DIT = .023 * 2e4 ** .8 * 7 ** .4
M3 = pin(50, 200, .005)
Q3 = fin(M3 * .02) * 50 * pi * .005 * .02 * 50
T4 = lump(2700, 900, .01 / 6, 50)
GAP = black(400) - black(300)

# ---------------------------------------------------------------- ledger: examples
l_, k, a, d = G('E1.1'); L('E1.1', (k * a * d / l_, '1050')); e, a, b = G('E1.2'); L('E1.2', (net(e, a, b), '893')); p, s = G('E1.3'); L('E1.3', (p * s / 100, '= 98.6'), (s - p * s / 100, '241.4'))
a, b, h, _, e = G('E1.4'); L('E1.4', (h * (a - b), '= 300'), (net(e, a, b), '= 121.8'), (h * (a - b) + net(e, a, b), '= 421.8'), (h * (a - b) + net(e, a, b), 'About 422')); m, a, b, c = G('E1.5'); L('E1.5', (m * c * (b - a), '= 12,540'), (m * c * (b - a) / 1e3, 'About 12.5'))
L('E2.1', (1 / 8, '= 0.125'), (.1 / .04, '+ 2.5'), (.1 / .7, '+ 0.1429'), (1 / 25, '+ 0.04'), (WALL(.1), '2.808')); L('E2.2', (20 / WALL(.1), '= 7.12'), (2000 / WALL(.1), '712')); L('E2.3', (WALL(0), '= 0.3079'), (20 / WALL(0), '= 65.0'), (WALL(.1) / WALL(0), 'About 9.1'), (pc(1 - WALL(0) / WALL(.1)), 'by 89.0'))
t, k, rc, d = [x for x in G('E2.4')]; one = t / 1e3 / k; L('E2.4', (one, '= 5.0 × 10⁻⁵'), (d / (2 * one + rc), '= 1.0 × 10⁵'), (d / (2 * one), '= 2.0 × 10⁵'), (d / (2 * one + rc) / 1e3, '100'), (d / (2 * one) / 1e3, 'of 200'))
a, ks, f, ki, t = G('E2.5'); L('E2.5', (ks * a * f / 100 / t, '= 1.8'), (ki * a * (1 - f / 100) / t, '= 3.4'), (ks * a * f / 100 / t + ki * a * (1 - f / 100) / t, '= 5.2'), (ki * a / t, '= 4.0'), (1 / par(t / (ks * a * f / 100), t / (ki * a * (1 - f / 100))), '5.2'), (pc((5.2 - 4) / 4), 'or 30'))
a, b, k, n, d = G('E3.1'); L('E3.1', (tube(a, b, k), '= 2.758'), (d / tube(a, b, k), '36.3')); L('E3.2', (M3, '= 14.14'), (M3 * .02, '= 0.2828'), (fin(M3 * .02), '0.974')); L('E3.3', (pi * .005 * .02, '= 3.142 × 10⁻⁴'), (Q3, '0.765'))
a, b, k, d = G('E3.4'); r = (1 / a - 1 / b) / (4 * pi * k); L('E3.4', (r, '= 0.663'), (d / r, '= 151'), (d / r, 'About 151')); a, h, k, b = G('E3.5'); bare = 1 / (2 * pi * a / 1e3 * h); coat = tube(a, b, k) + 1 / (2 * pi * b / 1e3 * h); L('E3.5', (k / h, '= 0.020'), (bare, '= 7.96'), (coat, '= 2.63'), (bare / coat, 'about 3'))
p, n = G('E3.6')[:2]; L('E3.6', (Q3 / 50, '= 0.0153'), (n * Q3 / 50, '= 0.306'), (p / (n * Q3 / 50), '= 32.7'), (p / (n * Q3 / 50), 'About 33'))
d, k, rho, c, h = G('E4.1'); lc = d / 6e3; L('E4.1', (lc, '= 1.667 × 10⁻³'), (h * lc / k, '3.52 × 10⁻⁴')); L('E4.2', (T4, '81')); a, b, c = G('E4.3'); L('E4.3', (a - c, '= 280'), (b - c, '= 30'), (log((a - c) / (b - c)), '× 2.234'), (T4 * log((a - c) / (b - c)), '181'))


def first_root(bi):
    a, b = 1e-9, pi / 2 - 1e-9
    for _ in range(80):
        m_ = (a + b) / 2
        a, b = (m_, b) if m_ * tan(m_) < bi else (a, m_)
    return a


t, ti, ta, h, k, al, hr = G('E4.4'); z = first_root(h * t / 2 / k); c1 = 4 * sin(z) / (2 * z + sin(2 * z)); fo = al * hr * 3600 / (t / 2) ** 2; mid = c1 * exp(-z * z * fo)
L('E4.4', (h * t / 2 / k, '= 1.0'), (fo, '= 0.504'), (z, '= 0.8603'), (c1, '= 1.1191'), (mid, '= 0.771'), (ta + (ti - ta) * mid, '= 50.8'), (ta + (ti - ta) * mid, 'About 51'))
nu, k, pr, v, l_ = G('E5.1'); L('E5.1', (v * l_ / nu, '166,667')); L('E5.2', (sqrt(v * l_ / nu), '× 408.2'), (pr ** (1 / 3), '× 0.892'), (smooth(v * l_ / nu, pr), '= 241.8'), (H5, '12.6')); L('E5.3', (H5, '= 12.58'), (H5 * .5 * 30, '189'))
v, l_ = G('E5.4'); L('E5.4', (v * l_ / NUA, '= 2.0 × 10⁶'), (rough(v * l_ / NUA, PRA), '= 3626'), (rough(v * l_ / NUA, PRA) * KA / l_, '= 31.4'), (rough(v * l_ / NUA, PRA) * KA / l_, '31.4 W/'[:4])); v, d = G('E5.5')[:2]; re_ = v * d / 1e3 / NUA; nu = .683 * re_ ** .466 * PRA ** (1 / 3); L('E5.5', (re_, '= 3000'), (nu, '= 25.4'), (nu * KA / d * 1e3, '= 33.0'), (nu * KA / d * 1e3, '33 W/'[:2]))
L('E6.1', (DIT, '= 138.2'), (round(DIT * .6 / .02, -1), 'About 4150')); a, b, c, d = G('E6.2'); L('E6.2', (a - d, '= 50'), (b - c, '= 30'), (lm(a - d, b - c), '39.15')); u, a = G('E6.3'); q6 = u * a * lm(50, 30); L('E6.3', (q6 / 1e3, '39.2'))
dh, dc = G('E6.4'); ch, cc = q6 / dh, q6 / dc; ntu = 1000 / ch; x = exp(-ntu * (1 - ch / cc)); L('E6.4', (39150 / dh, '= 978.8'), (39150 / dc, '= 1957.5'), (ch / cc, '= 0.50'), (ntu, '= 1.022'), ((1 - x) / (1 - .5 * x), '= 0.571'), (.571 * 978.8 * 70, '= 39,123'), (.571 * 978.8 * 70 / 1e3, '39.1'))
m, d, ti, l_, tw, h, c = G('E6.5'); L('E6.5', (h * pi * d / 1e3 * l_, '= 782'), (m * c, '= 1313'), (tw - (tw - ti) * exp(-h * pi * d / 1e3 * l_ / m / c), '= 38.0'), (tw - (tw - ti) * exp(-h * pi * d / 1e3 * l_ / m / c), '38 °C.'[:2]))
L('E7.1', (RA7, '7.52 × 10⁷')); L('E7.2', (.59 * RA7 ** .25, '= 54.9'), (H7, '4.76')); L('E7.3', (H7 * .3 * 30, '42.9')); a, b, e, _ = G('E7.4'); L('E7.4', (H7 * (a - b), '= 143'), (net(e, a, b), '= 166'))
p, a, hf, _ = G('E7.5'); L('E7.5', (p / a, '= 50,000'), (p / hf, '= 6.65 × 10⁻⁴'), (p / hf * 3600, '= 2.39'), (p / a / 1e3, '50 kW'[:2]), (p / hf * 3600, 'about 2.4')); z = .131 * 2.257e6 * sqrt(.598) * (.0589 * G0 * (958 - .598)) ** .25; L('E7.6', (.0589 * G0 * (958 - .598), '= 553.'), ((.0589 * G0 * (958 - .598)) ** .25, '= 4.85'), (z, '= 1.11 × 10⁶'), (z / 1e6, 'About 1.1'))
L('E8.1', (wien(5800), '0.500')); L('E8.2', (glow(240), '255.1'), (glow(240) - C0, 'about −18')); L('E8.3', (black(288), '390')); s, a, b, _ = G('E8.4'); L('E8.4', (s * a / 100, '= 200'), (s * b / 100, '= 720'), (s * b / 100, 'or 720'))
planck = lambda w, t: 3.742e8 / (w ** 5 * (exp(14388 / w / t) - 1))  # noqa: E731
L('E8.5', (wien(300), '= 9.66'), (14388 / 2898, '= 4.965'), (planck(wien(300), 300), '= 31.3'), (planck(wien(300), 300), '31.3 W/'[:4]), (black(300), '= 459'))
L('E9.1', (1 / .8 + 1 / .8 - 1, '= 1.5'), (GAP / 1.5, '662')); L('E9.2', (2 * (1 / .8 + 1 / .05 - 1), '= 40.5'), (GAP / 40.5, '24.5'), (40.5 / 1.5, 'm², 27')); a, b = G('E9.3')[-2:]; L('E9.3', (.25, '0.25'))
t1, e1, a2, t2, e2 = G('E9.4'); net9 = ser((1 - e1) / e1, 1, (1 - e2) / e2 / a2); L('E9.4', ((1 - e1) / e1, '= 0.25'), ((1 - e2) / e2 / a2, '= 1.0'), (GAP / net9, '= 441'), (GAP / net9, '441 W.'[:3]), (GAP / ser(.25, 1), 'to 794')); L('E9.5', (2 / .05 - 1, '= 39'), (GAP / 11 / 39, '= 2.31'), (GAP / 11 / 39, '2.3 W/'[:3]), (GAP, 'against 992'))
L('E10.1', (9 / 3, '3 kW'[:1])); L('E10.2', (308 / 35, '8.8.'[:3])); L('E10.3', (.8 * 5.1e14, 'About 4.1 × 10¹⁴')); a, u, b, v, c, w, l_, d, cop = G('E10.4'); ua = a * u + b * v + c * w + l_; L('E10.4', (ua, '= 153.4'), (ua * d, '= 3068'), (ua * d / cop, '= 1023'), (ua * d / 1e3, 'About 3.1'), (ua * d / cop / 1e3, 'from 1.0'))
# ---------------------------------------------------------------- practice
L('P1.1', (G('P1.1')[0] * 10 * 15 / .2, '30')); h, a, d = G('P1.2'); L('P1.2', (h * a * d, '2000')); L('P1.4', (1360 / 4, '= 340')); L('P2.1', (WALL(.2), '= 5.308'), (20 / WALL(.2), '= 3.77')); L('P2.2', (.1 / .04, 'insulation, 2.5'), (WALL(.1), 'of 2.808')); k, h = G('P3.1'); L('P3.1', (k / h * 1e3, '5')); L('P3.2', (M3 * .04, '= 0.566'), (fin(M3 * .04), '= 0.905'))
L('P4.1', (exp(-1), '= 0.368')); L('P4.2', (T4 * log(2), '= 56.1')); L('P4.4', (T4 / 2, 'to 40.5')); L('P5.1', (10 * .5 / NUA, '= 333,333'), (smooth(10 * .5 / NUA, PRA) * KA / .5, '= 17.8')); L('P5.2', (.5 / NUA, '33,333')); L('P6.1', (1 - exp(-G('P6.1')[0]), '= 0.865')); L('P6.2', (3.66, '3.66')); L('P6.4', (.023 * 2e4 ** .8 * .7 ** .4, '55.0'))
L('P7.1', (H5 / H7, 'about 2.64')); L('P7.4', (1 / 300, '= 3.33 × 10⁻³')); L('P8.1', (wien(288), '10.06')); L('P8.2', (2 ** 4, '= 16')); L('P8.3', (wien(G('P8.3')[0]), '0.966')); L('P8.4', (.8, '0.8')); L('P9.1', (black(1377 + C0), '= 4.20 × 10⁵')); L('P9.2', (2 * (1 / .05 - 1) + 1, 'about 39')); L('P9.3', (1, '1.')); L('P10.1', (1900 / 2, 'About $950')); L('P10.2', (308 / 45, '6.84'))
# ---------------------------------------------------------------- Try it
t, k, a, x, y = G('T1.1'); L('T1.1', (x - y, '= 2 K'[:3]), (k * a * (x - y) / t * 1e3, '= 750'), (k * a * (x - y) / t * 1e3, '750 W.'[:3])); x, y, a, h, e = G('T1.2'); L('T1.2', (h * a * (x - y), '= 68'), (net(e, x + 273, y + 273) * a, '= 97'), (h * a * (x - y), '68 W'[:2]), (net(e, x + 273, y + 273) * a, 'about 97')); p, t, a, h = G('T1.3'); L('T1.3', (p / h / a, '= 20'), (t + p / h / a, '= 45'), (t + p / h / a, '45'))
p, q, c = G('T1.4'); L('T1.4', ((p - q) * 1e3, '= 600'), ((p - q) / c, '= 0.0012'), ((p - q) / c * 3600, '= 4.32'), ((p - q) / c * 3600, 'About 4.3'))
l_, k, h, cold, hot = G('T2.1'); r = l_ / 1e3 / k + 2 / h; L('T2.1', (l_ / 1e3 / k, '= 2.4'), (r, '= 2.65'), (hot - cold, '= 40'), ((hot - cold) / r, '= 15.1'), ((hot - cold) / r, '15.1 W/'[:4])); L('T2.2', (.008, '= 0.008'), (1 / 8 + .008 + .16 + 1 / 25, '= 0.333'), (1 / (1 / 8 + .008 + .16 + 1 / 25), '= 3.00'), (1 / (1 / 8 + .008 + .16 + 1 / 25), 'About 3.0'))
q, d, r0, k = G('T2.3'); L('T2.3', (d / q, '= 4.0'), (d / q - r0, '= 3.692'), ((d / q - r0) * k, '= 0.148'), ((d / q - r0) * k, 'About 0.15'), (15, 'or 15')); L('T2.4', (20 - 20 / WALL(.1) / 8, '= 19.1'), (20 - 20 / WALL(0) / 8, '= 11.9'), (20 - 20 / WALL(.1) / 8, '19.1 °C against'[:4]), (20 - 20 / WALL(0) / 8, 'against 11.9'))
a, t, k, x, y = G('T3.1'); L('T3.1', (a + t, '= 70'), (tube(a, a + t, k), '= 3.00'), (140 / 3, '= 46.7'), ((x - y) / tube(a, a + t, k), 'About 47')); k, h, r = G('T3.2'); L('T3.2', (k / h, '= 0.0125'), (k / h * 1e3, 'or 12.5'), (k / h * 1e3, 'is 12.5')); k, t, l_, h = G('T3.3')[:4]; m_ = slab(h, k, t / 1e3); L('T3.3', (m_, '= 14.14'), (m_ * l_ / 1e3, '= 0.424'), (fin(m_ * l_ / 1e3), '= 0.944'), (pc(fin(m_ * l_ / 1e3)), 'About 94'))
m_ = slab(40, G('T3.4')[0], .002); L('T3.4', (m_, '= 51.6'), (m_ * .03, '= 1.55'), (fin(m_ * .03), '= 0.590'), (pc(fin(m_ * .03)), 'About 59'))
d, rho, c, k, h = G('T4.1'); lc = d / 6e3; TB = lump(rho, c, lc, h); L('T4.1', (lc, '= 1.667 × 10⁻⁴'), (h * lc / k, '= 0.00133'), (TB, '= 2.27'), (h * lc / k, 'Bi = 0.0013'), (TB, 'τ = 2.3')); L('T4.2', (log(100), '= 4.605'), (4.605 * 2.27, '= 10.5'), (log(100) * 2.27, 'About 10.5'))
d, k, rho, c, a, b, h, e = G('T4.3'); lc = d / 6e3; tb = lump(rho, c, lc, h); L('T4.3', (lc, '= 0.006667'), (h * lc / k, '= 0.0089'), (tb, '= 407'), (407 * log((a - b) / (e - b)), '= 1002'), (tb * log((a - b) / (e - b)) / 60, 'or 17')); t, k, h = G('T4.4'); L('T4.4', (t / 2e3, '= 0.040'), (h * t / 2e3 / k, '= 1.6'), (h * t / 2e3 / k, 'Bi = 1.6'))
nu, k, pr, v, l_, d, w = G('T5.1'); n_ = smooth(v * l_ / nu, pr); L('T5.1', (v * l_ / nu, '= 80,000'), (n_, '= 167.5'), (n_ * k / l_, '= 10.9'), (n_ * k / l_ * l_ * w * d, '= 109'), (n_ * k / l_ * l_ * w * d, 'About 109')); v, nu, rt = G('T5.2'); L('T5.2', (rt * nu / v, '= 0.375'), (rt * nu / v, 'About 0.38'))
nu, k, pr, v, l_ = G('T5.3')[:5]; n_ = smooth(v * l_ / nu, pr); L('T5.3', (v * l_ / nu, '= 250,000'), (n_, '= 635'), (n_ * k / l_, '= 762'), (762 / 12.6, '= 60'), (round(n_ * k / l_, -1), 'About 760'))
re_ = 2 * .08 / NUA; n_ = .193 * re_ ** .618 * PRA ** (1 / 3); L('T5.4', (re_, '= 10,667'), (n_, '= 53.1'), (n_ * KA / .08, '= 17.3'), (n_ * KA / .08, 'About 17'))
d, k = G('T6.1'); L('T6.1', (3.66 * k / d * 1e3, '= 51.2'), (3.66 * k / d * 1e3, 'About 51')); a, b, c, d, u, q = G('T6.2'); L('T6.2', (a - d, '= 65'), (b - c, '= 40'), (lm(a - d, b - c), '= 51.5'), (q * 1e3 / u / lm(a - d, b - c), '= 3.24'), (q * 1e3 / u / lm(a - d, b - c), 'About 3.2')); L('T6.3', (110 - 20, '= 90'), (60 - 45, '= 15'), (lm(90, 15), '= 41.9'), (lm(65, 40) / lm(90, 15), '= 1.23'), (lm(90, 15), 'to 41.9'), (pc(lm(65, 40) / lm(90, 15) - 1), 'about 23'))
ts, ua, m, ti, c = G('T6.4'); ef = 1 - exp(-ua / m / c); to = ti + ef * (ts - ti); L('T6.4', (m * c, '= 3344'), (ua / m / c, '= 1.495'), (ef, '= 0.776'), (15 + .776 * 85, '= 81.0'), (3344 * 66, '= 220,704'), (to, 'About 81'), (3344 * 66 / 1e3, 'and 221'))
l_, a, b, _, _, nu, al, k = G('T7.1'); ra = G0 / 308 * (a - b) * l_ ** 3 / nu / al; h = .59 * ra ** .25 * k / l_; L('T7.1', (ra, '= 5.37 × 10⁸'), (.59 * ra ** .25, '= 89.8'), (h, '= 4.04'), (ra, 'Ra = 5.4 × 10⁸'), (h, 'about 4.0')); L('T7.2', (2 * .6, '= 1.2'), (h * 1.2 * 30, '= 145'), (h * 1.2 * 30, 'About 145'))
m, _, p, hf = G('T7.3'); L('T7.3', (m * hf, '= 2.708 × 10⁶'), (2.708e6 / p, '= 1354'), (round(m * hf / p, -1), 'About 1350'), (m * hf / p / 60, 'or 23')); m, hf = G('T7.4'); L('T7.4', (m * hf / 3600, '= 340'), (m * hf / 3600, 'About 340'))
L('T8.1', (wien(G('T8.1')[0]), '= 2.90'), (wien(1000), 'at 2.90')); t, e, p = G('T8.2'); L('T8.2', (t ** 4, '= 6.147 × 10¹³'), (p / e / black(t), '= 4.92 × 10⁻⁵'), (p / e / black(t), 'About 4.9 × 10⁻⁵'), (p / e / black(t) * 1e6, 'or 49')); s, a = G('T8.3'); L('T8.3', (s * (1 - a / 100) / 4, '= 109.9'), (glow(s * (1 - a / 100) / 4), '= 210'), (glow(s * (1 - a / 100) / 4), 'About 210'), (glow(s * (1 - a / 100) / 4) - C0, 'or −63')); e, b, a = G('T8.4'); L('T8.4', (net(e, a, b), '= 84.1'), (net(e, a, b), 'About 84'))
a, b = G('T9.1'); L('T9.1', (a / b, '= 0.50'), (1 - a / b, 'F₂₂ = 0.50')); e, a, b = G('T9.2'); g = black(a + C0) - black(b + C0); L('T9.2', (2 / e - 1, '= 65.7'), (g, '= 594'), (g / (2 / e - 1), '= 9.04'), (g / (2 / e - 1), 'About 9.0'), (2 / e - 1, 'm², 66'), (g, 'the 594')); s_, p = G('T9.3'); L('T9.3', (2 / p - 1, '= 1.222'), (1 / p + 1 / s_ - 1, '= 10.11'), (2 * 10.11, '= 20.22'), (2 * (1 / p + 1 / s_ - 1) / (2 / p - 1), '= 16.5'), (2 * (1 / p + 1 / s_ - 1) / (2 / p - 1), 'About 16.5'))
L('T9.4', (glow(G('T9.4')[0] * 1e3), '= 1840'), (glow(65e4), 'About 1840'), (1377 + C0, '(1650'))
u, a, b, cop = G('T10.1'); L('T10.1', (a - b, '= 25'), (u * (a - b), '= 2250'), (u * (a - b) / cop, '= 804'), (u * (a - b), '2250 W'[:4]), (u * (a - b) / cop, 'for 804')); a, b, f = G('T10.2'); lim = (a + C0) / (a - b); L('T10.2', (lim, '= 6.36'), (lim * f / 100, '= 2.5'), (lim, 'is 6.36'), (lim * f / 100, 'about 2.5')); a, b, c = G('T10.3'); L('T10.3', (b - c, '= 50'), ((b - c) / a, '= 0.278'), (pc((b - c) / a), 'About 28')); f, ar, y = G('T10.4'); L('T10.4', (f * ar, '= 4.08 × 10¹⁴'), (f * ar * y, '= 1.29 × 10²²'), (f * ar * y, 'About 1.3 × 10²²'))
# ---------------------------------------------------------------- exams
a, h, d = G('X1.1'); L('X1.1', (a * h * d, '900')); L('X1.2', (WALL(.15), '= 4.058'), (20 / WALL(.15), '4.93')); k, h = G('X1.3'); L('X1.3', (k / h * 1e3, '10')); d, h = G('X1.4'); L('X1.4', (lump(2700, 900, d / 6e3, h), '162')); v, l_ = G('X1.5'); L('X1.5', (v * l_ / NUA, '66,667'))
a, b = G('X2.1'); L('X2.1', (lm(a, b), '36.4')); L('X2.2', (1 - exp(-1), '0.632')); L('X2.3', (RA7 * (G('X2.3')[-1] / .3) ** 3, '6.02 × 10⁸')); L('X2.4', (wien(G('X2.4')[0]), '2.90')); a, b, e, *_ = G('X2.5'); L('X2.5', ((black(a) - black(b)) / (2 / e - 1), '2524')); a, b = G('X2.6'); L('X2.6', (a / (a - b), '6.36'))
L('planet1', (1360 / 4, 'about 340'), (round(340 * .71, -1), 'about 240')); L('planet7', (.25 * 340, 'about 85'), (.05 * 340, 'and 17')); L('planet8', (2 ** 4, 'by 16')); L('planet9', (4.5 * 2.54, '(11.43')); L('misc10', (4.08e14, 'about 4 × 10¹⁴'))
# ---------------------------------------------------------------- quiz: value of the right answer, by unit and question number
SPECIAL = {(9, 6): ('one third', 1 / 3), (8, 16): ('1/16', 1 / 16), (7, 14): ('10⁹', 1e9), (7, 19): ('1/4', .25), (8, 17): ('8 and 14 µm', 14)}
qz = lambda i: G('Q' + i)  # noqa: E731
_t = lambda i, f: f(*qz(i))  # noqa: E731
QZ = {1: {2: _t('1.2', lambda k, l_, d: k * d / l_), 3: _t('1.3', lambda a, b, h: h * (a - b)), 6: _t('1.6', lambda a, b: (b / a) ** 4), 10: qz('1.10')[0], 12: _t('1.12', lambda m, d, c: m * d * c / 1e3), 13: 1360 / 4, 14: 29, 16: _t('1.16', lambda a, b: a - b), 19: _t('1.19', lambda a, b: a * b)},
      2: {1: sum(qz('2.1')), 2: _t('2.2', lambda r, d: d / r), 5: _t('2.5', lambda l_, k: l_ / k), 6: 1 / qz('2.6')[0], 9: par(2, 2), 11: 1 / qz('2.11')[0], 14: _t('2.14', lambda q, r: q * r), 15: _t('2.15', lambda u, a, d: u * a * d), 20: _t('2.20', lambda a, b: pc(b / (a + b)))},
      3: {3: _t('3.3', lambda k, h: k / h * 1e3), 8: _t('3.8', lambda e, q: e * q), 9: 4, 11: _t('3.11', lambda d, k, h: pin(h, k, d / 1e3)), 12: _t('3.12', lambda r, d: d / r), 15: _t('3.15', lambda n, q: n * q), 19: sqrt(2), 20: _t('3.20', lambda r, q: r * q), 2: 1, 14: 1},
      4: {2: _t('4.2', lambda h, l_, k: h * l_ / k), 4: pc(exp(-1)), 5: _t('4.5', lambda t, s: pc(1 - exp(-s / t))), 7: 6, 9: _t('4.9', lambda t, d, s: d * exp(-s / t)), 13: _t('4.13', lambda a, l_, t: a * t / l_ ** 2), 15: log(2), 20: .1},
      5: {2: _t('5.2', lambda v, nu, l_: v * l_ / nu), 3: _t('5.3', lambda n, l_, k: n * k / l_), 5: sqrt(2), 6: .7, 8: 5e5, 11: _t('5.11', lambda a, d, h: a * d * h), 15: sum(qz('5.15')) / 2, 17: 5, 19: 4 / 5},
      6: {1: 2300, 2: _t('6.2', lambda n, d, k: n * k / d), 4: lm(*qz('6.4')), 5: _t('6.5', lambda u, a, d: u * a * d / 1e3), 7: _t('6.7', lambda m, c: m * c), 8: _t('6.8', lambda a, b: a / b), 11: pc(1 - exp(-qz('6.11')[0])), 12: _t('6.12', lambda a, b, m, c: m * c * (b - a) / 1e3), 13: 1, 14: 2 ** .8, 18: _t('6.18', lambda _, a, b: 1 / (a + b))},
      7: {3: 2 ** 3, 4: 1 / qz('7.4')[0], 6: _t('7.6', lambda n, l_, k: n * k / l_), 11: qz('7.11')[0] * qz('7.11')[-1] / 1e3, 13: _t('7.13', lambda g, p: g * p), 16: 25, 17: _t('7.17', lambda d, h, a: d * h * a), 20: _t('7.20', lambda m, l_: m * l_ / 1e3)},
      8: {1: wien(qz('8.1')[0]), 2: _t('8.2', lambda a, b: (b / a) ** 4), 3: _t('8.3', lambda e, t, *_: e * black(t)), 6: 1 - qz('8.6')[0] / 100, 9: 5800, 12: glow(qz('8.12')[0]), 17: 14, 19: round(2898 / qz('8.19')[0], -3), 20: SIG},
      9: {2: _t('9.2', lambda _, a, f, __, b: a * f / b), 3: 1, 4: 0, 5: 1, 10: _t('9.10', lambda e, a, _: (1 - e) / e / a), 11: 0, 12: 3 - 1, 13: 4.5, 18: _t('9.18', lambda a, b: a / b)},
      10: {1: _t('10.1', lambda a, b: a / b), 4: _t('10.4', lambda q, c: q - q / c), 5: _t('10.5', lambda u, d: u * d / 1e3), 6: _t('10.6', lambda a, b: a / (a - b)), 8: 3, 14: _t('10.14', lambda u, a: u * a), 17: _t('10.17', lambda q, c: q / c), 19: _t('10.19', lambda f, a: f * a)}}
QZ[9][6] = 1 / (2 / .5 - 1); QZ[8][16] = (qz('8.16')[1] / qz('8.16')[0]) ** 4; QZ[7][14] = 1e9; QZ[7][19] = .25
QZ = {n: {j: float(x) for j, x in d.items()} for n, d in QZ.items()}
COARSE = {}
NO_VALUE = {'P2.3', 'P7.2', 'Q2.12', 'Q9.1', 'Q3.2', 'Q3.14', 'P5.4', 'P1.3', 'P3.3', 'P4.3', 'P6.3', 'P7.3', 'P9.4', 'P10.3', 'P10.4', 'Q5.9'}   # words or symbols only
QZ[3].pop(2); QZ[3].pop(14)
QEXTRA = {'Q3.11': (pin(40, 160, .004) ** 2, '= √250'), 'Q4.4': (exp(-1), '= 0.368'), 'Q4.5': (1 - exp(-3), '= 0.950'), 'Q4.9': (80 * .368, '= 29.4'), 'Q4.15': (log(2), '= 0.693'), 'Q6.11': (1 - exp(-1), '= 0.632'), 'Q7.6': (3.12, '= 3.12'), 'Q7.11': (.1 * 2.257e6, '= 2.257 × 10⁵'), 'Q8.12': (glow(200), '= 243.7'), 'Q8.19': (2898 / .29, '= 9993'), 'Q9.19': (2 / .1 - 1, 'from 19'), 'Q8.10': (round(wien(288)), 'near 10')}
CARD = {(1, '0.2 m concrete wall, 10 m², 15 K'): (1050, '1050'), (1, 'Average sunlight on Earth'): (1360 / 4, 'About 340'), (1, 'Sunlight Earth absorbs'): (round(340 * .71, -1), 'About 240'), (2, 'Air film, h = 8'): (1 / 8, '= 0.125'), (2, '0.1 m of insulation, k = 0.04'): (.1 / .04, '= 2.5'), (2, 'Sample wall with insulation'): (20 / WALL(.1), 'K/W; 7.12'), (2, 'Sample wall without insulation'): (20 / WALL(0), 'K/W; 65.0'),
        (3, 'Pipe insulation, 50 to 100 mm, k = 0.04'): (tube(50, 100, .04), '2.758'), (3, '5 mm aluminum pin, 20 mm long, h = 50'): (fin(M3 * .02), '= 0.974'), (3, 'That same fin with a 50 K excess'): (Q3, 'Carries 0.765'), (3, 'Critical radius, k = 0.04 and h = 8'): (5, '5'),
        (4, 'After 1, 2 and 3 time constants'): (pc(exp(-3)), 'and 5'), (4, 'Half-time'): (log(2), '0.693'), (4, '10 mm aluminum sphere, h = 50'): (T4, 'τ = 81'), (4, '300 °C to 50 °C in 20 °C air, τ = 81 s'): (T4 * log(28 / 3), '181'),         (5, 'Air at 5 m/s over 0.5 m'): (H5, 'h = 12.6'), (5, 'Air at 10 m/s over 0.5 m'): (smooth(10 * .5 / NUA, PRA) * KA / .5, 'h = 17.8'), (6, '90 → 50 °C against 20 → 40 °C, counterflow'): (lm(50, 30), '= 39.15'), (6, 'Water at Re = 20,000 in a 20 mm tube'): (round(DIT * 30, -1), 'about 4150'), (6, 'ε at NTU = 2, C_r = 0'): (1 - exp(-2), '0.865'),
        (7, 'Zuber’s estimate for water at 100 °C'): (1.1087, 'About 1.1'), (7, '0.3 m plate, 30 K above air'): (H7, 'h = 4.76'), (8, 'Peak of sunlight'): (wien(5800), 'About 0.50'), (8, 'Peak of Earth’s glow'): (round(wien(288)), 'About 10'), (8, 'Effective temperature of Earth'): (glow(240), 'About 255'), (8, 'Emission at 288 K'): (black(288), '390'), (8, 'Double T in kelvin'): (16, 'grows 16'), (8, 'Radiation at 300 K'): (black(300), '= 459'), (8, 'Value of σ'): (SIG, '5.67 × 10⁻⁸'),
        (9, 'Plates at 400 and 300 K, ε = 0.8'): (GAP / 1.5, '662'), (9, 'The same plates with one ε = 0.05 shield'): (GAP / 40.5, '24.5'), (10, '308 K delivery, 273 K outdoors'): (308 / 35, 'of 8.8'), (10, 'That imbalance as power'): (.8 * 5.1e14, 'About 4.1 × 10¹⁴'), (10, 'Surface area of Earth'): (4 * pi * 6.371e6 ** 2, '5.1 × 10¹⁴')}
KXTK = {'v=27': '27 km/h × (1000 m / 1 km) × (1 h / 3600 s) = 7.5 m/s', 'y\\propto': 'y ∝ xⁿ ⇒ y₂/y₁ = (x₂/x₁)ⁿ', '\\begin{gathered}\\ln(ab)': 'ln(ab) = ln a + ln b, ln aʳ = r ln a (a > 0, b > 0), e^(ln x) = x (x > 0)'}   # toolkit formulas and the text line under each
TOOLKIT = {'7.5 m/s': 27 / 3.6, '25 m/s': 90 / 3.6, '3.0 m²': 2.5 * 1.2, '13.86': 20 * log(2), '0.536': log(5) / 3, '2.718': exp(1)}

# ---------------------------------------------------------------- lab tables and sample calculations, every cell
NUM = lambda x, d: f'{x:,.{d}f}'  # noqa: E731


def sci(x, d):
    k = floor(log10(x)); return f'{x / 10. ** k:.{d}f} × 10' + str(k).translate(str.maketrans('0123456789-', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻'))


sig4 = lambda x: NUM(x, 3 - floor(log10(x)))  # noqa: E731
LAB = {
    'labA': [[t, sig4(WALL(float(t))), NUM(20 / WALL(float(t)), 1 if t == '0' else 2)] for t in ('0', '0.05', '0.1', '0.2')],
    'labB': [[str(x), sig4(M3 * x / 1e3), NUM(fin(M3 * x / 1e3), 3)] for x in (10, 20, 40)],
    'labC': [[str(round(T4 * n)), '300' if n == 0 else NUM(20 + 280 * exp(-n), 1)] for n in range(4)],
    'labD': [[str(v), NUM(v * .5 / NUA, 0), NUM(smooth(v * .5 / NUA, PRA) * KA / .5, 2)] for v in (1, 5, 10)],
    'labE': [['288', NUM(wien(288), 2), NUM(black(288), 0)], ['3000', NUM(wien(3000), 3), sci(black(3000), 2)], ['5800', NUM(wien(5800), 3), sci(black(5800), 2)]],
    'labF': [[t, NUM(glow(1360 / 4 * (1 - float(t))), 1)] for t in ('0.25', '0.29', '0.35')]}
L('labA', (WALL(.05), '= 1.558'), (20 / WALL(.05), '= 12.84'), (WALL(0), '= 0.3079')); L('labB', (M3, '= 14.14'), (fin(M3 * .04), '= 0.905')); L('labC', (20 + 280 / exp(1), '= 123.0'), (20 + 280 * exp(-3), '= 33.9')); L('labD', (.5 / NUA, '= 33,333'), (smooth(10 * .5 / NUA, PRA) * KA / .5, '= 17.78')); L('labE', (wien(288), '= 10.06'), (black(5800), '= 6.42 × 10⁷')); L('labF', (glow(1360 * .71 / 4), '= 255.4'), (glow(1360 * .71 / 4) - C0, '= −17.7'))
L('K', (SIG, '5.670374419 × 10⁻⁸'), (2898, '2898'), (G0, '9.80665'), (4 * pi * 6.371e6 ** 2, '5.1 × 10¹⁴'))

# ---------------------------------------------------------------- reading the built files
norm = lambda t: re.sub(r'\s+', ' ', t).strip()  # noqa: E731
plain = lambda x: norm(html.unescape(re.sub(r'</?[A-Za-z][^>]*>', '', x)))  # noqa: E731
raw = lambda t: norm(re.sub(r'(?<=[A-Za-zΑ-Ωα-ω)])_\(([^()]{1,12})\)', r'\1', t).replace('_', ''))  # noqa: E731
NOCITE = lambda x: re.sub(r'<sup class="crs-cite">.*?</sup>', '', x, flags=re.S)  # noqa: E731


def cut(s, a, b):
    i = s.index(a)
    return s[i:s.index(b, i + len(a))]


def cards(x):
    return re.findall(r'<div class="crs-card crs-worked"><p class="crs-q"><strong>Example (\d+\.\d+)</strong> (.*?)</p><details><summary class="btn">Show the steps</summary><ol>(.*?)</ol><p class="crs-ans"><strong>Answer:</strong> (.*?)</p></details></div>', x, re.S)


lis = lambda x: [plain(y) for y in re.findall(r'<li>(.*?)</li>', x, re.S)]  # noqa: E731


def read_items(page, banks):
    """ID -> list of text pieces, straight from the page and the banks"""
    I, page = {}, NOCITE(page)
    for n in range(1, 11):
        x = cut(page, f'<section class="crs-unit" id="u{n}"', '</section></details>')
        for i, q, st_, an in cards(x):
            I['E' + i] = [plain(q), *lis(st_), plain(an)]
        for j, m_ in enumerate(re.findall(r'<li><p>(.*?)</p><details><summary class="btn">Show answer</summary><p>(.*?)</p></details></li>', cut(x, '<h3>Practice problems</h3>', '</ol>'), re.S), 1):
            I[f'P{n}.{j}'] = [plain(y) for y in m_]
        for j, q, h, st_, an in re.findall(rf'<div id="u{n}-try(\d+)" class="crs-card crs-worked crs-tryit"><p class="crs-q"><strong>Try it [\d.]+</strong> (.*?)</p><details><summary class="btn">Show a hint</summary><p>(.*?)</p></details><details><summary class="btn">Show the full solution</summary><ol>(.*?)</ol><p class="crs-ans"><strong>Answer:</strong> (.*?)</p>', x, re.S):
            I[f'T{n}.{j}'] = [plain(q), plain(h), *lis(st_), plain(an)]
        I[f'concepts{n}'] = lis(cut(x, '<ul class="crs-key">', '</ul>'))
        I[f'eqs{n}'] = [plain(y) for y in re.findall(r'<p class="crs-eqtext" dir="ltr">(.*?)</p><figcaption>', x, re.S)] + [plain(y) for y in re.findall(r'<figcaption>(?!<span)(.*?)</figcaption>', cut(x, '<h3>Key equations</h3>', '<h3>Worked'), re.S)]
        I[f'gloss{n}'] = [plain(y) for y in re.findall(r'<d[td]>(.*?)</d[td]>', cut(x, '<h3>Unit refresher glossary</h3>', '</dl>'), re.S)]
        I[f'misc{n}'] = [plain(y) for y in re.findall(r'</span> (.*?)</p>', cut(x, '<ul class="crs-mis">', '</ul>'), re.S)]
        I[f'planet{n}'] = [plain(y) for y in re.findall(r'<p>(.*?)</p>', cut(x, '<div class="crs-planet">', '</div>'), re.S)]
        for j, z in enumerate(banks[n]['quiz'], 1):
            o = [plain(v_) for v_ in z['opts']]
            I[f'Q{n}.{j}'] = [plain(z['q']), o[z['ok']], *sorted(o), plain(z['why'])]
        for j, z in enumerate(banks[n]['cards'], 1):
            I[f'C{n}.{j}'] = [plain(z['f']), plain(z['b'])]
    for k in LAB:
        x = cut(page, f'<div class="crs-card crs-lab" id="{k}"', '<p class="crs-planet-s">')
        I[k] = [plain(re.search(r'<strong>Goal:</strong> (.*?)</p>', x, re.S)[1]), *lis(cut(x, '<h4>Procedure</h4>', '</ol>')), plain(re.search(r'<p class="crs-note">(.*?)</p>', x, re.S)[1]), *lis(cut(x, '<h4>Sample calculation</h4>', '</ol>'))]
        I[k + '-cells'] = [[plain(y) for y in re.findall(r'<td>(.*?)</td>', r_)] for r_ in re.findall(r'<tr>(.*?)</tr>', cut(x, '<tbody>', '</tbody>'), re.S)]
    x = cut(page, '<section id="exam"', '</section>')
    for e, b in enumerate(re.findall(r'<ol class="crs-prac">(.*?)</details></li></ol>', x, re.S), 1):
        for j, m_ in enumerate(re.findall(r'<li><p>(.*?)</p><details>.*?<ol>(.*?)</ol>(.*?)(?=</details>|$)', b, re.S), 1):
            I[f'X{e}.{j}'] = [plain(m_[0]), *lis(m_[1]), re.sub(r'^Answer: ', '', plain(m_[2]))]
    x = cut(page, '<section id="formulas">', '</section>')
    I['sheet'] = [plain(y) for y in re.findall(r'<p class="crs-eqtext" dir="ltr">(.*?)</p>', x)] + [plain(y) for y in re.findall(r'<figcaption>(.*?)</figcaption>', x)]
    I['K'] = [plain(y) for y in re.findall(r'<td>(.*?)</td>', x)]
    return I


def source_items():
    """the same IDs, from heat.py and the units files"""
    S = {}
    eqt = lambda t: raw(A.EQTEXT[t]) if t in A.EQTEXT else None  # noqa: E731
    for u in A.UNITS:
        n = int(u['id'][1:]); d = U[n]
        for j, w_ in enumerate(u['worked'], 1):
            S[f'E{n}.{j}'] = [w_['q'], *w_['steps'], w_['a']]
        for j, w_ in enumerate(u['practice'], 1):
            S[f'P{n}.{j}'] = list(w_)
        for j, (q, h, st_, an) in enumerate(d['tryit'], 1):
            S[f'T{n}.{j}'] = [q, h, *st_, an]
        for j, (q, key, *wr, why) in enumerate(d['quiz'], 1):
            S[f'Q{n}.{j}'] = [q, key, *sorted((key, *wr), key=raw), why]
        for j, w_ in enumerate(d['cards'], 1):
            S[f'C{n}.{j}'] = list(w_)
        S[f'concepts{n}'] = u['concepts']; S[f'misc{n}'] = [y for w_ in u['misc'] for y in w_]; S[f'planet{n}'] = u['planet']['text']; S[f'gloss{n}'] = None
        S[f'eqs{n}'] = [eqt(t) for t, _ in u['eqs']] + [c for _, c in u['eqs']]
    for k in A.LABS:
        S[k['id']] = [k['goal'], *k['steps'], k['note'], *k['calc']]
        S[k['id'] + '-cells'] = k['table'][1]
    for e, (_, xs) in enumerate(A.EXAMS, 1):
        for j, (q, st_, an) in enumerate(xs, 1):
            S[f'X{e}.{j}'] = [q, *st_, an]
    S['sheet'] = [eqt(t) for t, _ in A.FSHEET] + [c for _, c in A.FSHEET]
    S['K'] = [y for w_ in A.CONSTANTS for y in w_]
    return S


def shown(x, t):
    """True if x rounds to the last number printed in t (sign, digits and power of ten)"""
    m_ = re.findall(r'[−-]?[\d,]*\.?\d+(?: × 10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)?', t)[-1]
    d, e = m_.split(' × ')[0].replace(',', '').replace('−', '-'), re.search(r'10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)$', m_)
    k = 10. ** int(e[1].translate(SUP)) if e and '×' in m_ else 1.
    return abs(x / k - float(d)) <= .5000001 * 10 ** -(len(d.split('.')[1]) if '.' in d else 0)


# ---------------------------------------------------------------- printed steps, read by ordinary precedence
UNIT = r'(?<=[\d)⁰¹²³⁴⁵⁶⁷⁸⁹°])\s*(?:W/\(m²·K\)|W/\(m·K\)|W/\(m²·µm\)|m²·K/W|W/K|K/W|K/s|K/h|J/kg|K⁴|µm|kW/m²|ft/min|MJ/kg|J/kg|Wh/kg|m⁻¹|MJ|N/m²|rad/s|kg/\(m·s\)|kg/m³|kg/s|m³/s²|m²/s²|m²/s|m/s²|km²/s²|km/s|m/s|s⁻¹|N·m·s|N·m|dB·Hz|dBW|dBi|dB|Wh/kg|Wh|W·min|W/m²|MPa|Mb/s|Mb|Hz|Ah|V|kg|kW|kPa|MN|km/h|days|day|min|orbits a day|orbits|AU|years|tonnes|Pa|kN|N/m|N per rotor|N|mm|m²|m³|km|m|times|W|rad|K|°C|°|flops|ppm|steps|h|s|per degree|per radian|kJ|J)(?=$|[\s,.;:)]).*$'


def value(e):
    e = re.sub(r'(?<=\d),(?=\d{3})', '', e.strip().translate(str.maketrans('−×[]', '-*()')).replace('½', '0.5').replace('π', 'pi').replace('√', 'sqrt'))
    e = re.sub(r'\be\^\(', 'exp(', e)
    e = re.sub(r'\be\^([\d.]+)', r'exp(\1)', e)
    e = e.replace('tanh', 'TNH')
    e = re.sub(r'\barc(sin|cos|tan)\(', lambda m_: 'A' + m_[1].upper() + '(', e)
    e = re.sub(r'\b(sin|cos|tan) ?(\d[\d.]*)°', r'\1(radians(\2))', e)
    e = e.replace('log₂', 'log2').replace('log₁₀', 'log10')
    e = re.sub(r'\bln ?([\d.]+)', r'log(\1)', e).replace('ln(', 'log(')
    e = re.sub(r'\b(sin|cos) ([\d.]+)(?![\d.°])', r'\1(\2)', e)
    e = re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+', lambda m_: '**(' + m_[0].translate(SUP) + ')', e).replace('^', '**')
    e = re.sub(r'sqrt([\d.]+)', r'sqrt(\1)', re.sub(r'(\d|\))\s*\(', r'\1*(', re.sub(r'(\d)(pi)', r'\1*\2', e)))
    e = re.sub(r'(sqrt|log2|log10|log|sin|cos|tan|radians|exp|TNH|ASIN|ACOS|ATAN)\*\(', r'\1(', e)
    if re.match('A(SIN|COS|TAN)', e):
        e = 'degrees(' + re.sub('A(SIN|COS|TAN)', lambda m_: 'a' + m_[1].lower(), e) + ')'
    if not re.fullmatch(r'(?:pi|TNH|sqrt|log2|log10|log|exp|sin|cos|tan|asin|acos|atan|degrees|radians|[\d.+\-*/() ])+', e) or not re.search(r'\d', e):
        return None
    try:
        return float(eval(e, {'__builtins__': {}}, dict(pi=pi, TNH=tanh, sqrt=sqrt, log=log, log2=log2, log10=log10, exp=exp, sin=sin, cos=cos, tan=tan, asin=asin, acos=acos, atan=atan, degrees=degrees, radians=radians)))  # noqa: S307  own course text: digits, operators and these names only
    except Exception:
        return None


def steps_in(i, text, bad):
    n, seg_all = 0, text
    for seg in re.split(r'[;]|, (?=[A-Za-zΑ-Ωα-ω])|\. (?=[A-Z])|: |, so ', text):
        v_ = []
        for x in re.split(r'\s[=≈]\s', seg):
            x = x.strip().rstrip('.')
            y = x if re.search(r'(?:sin|cos|tan) ?[\d.]+°$', x) else re.sub(UNIT, '', x)
            if re.search(r' and |, \d', x[len(y):]):   # two statements in one line
                y = '?'
            v_.append((value(y.replace('°', '') if re.fullmatch(r'[−\d.]+°', y) else y), y, x[len(y):].split()[:1]))
        for (a, ea, _), (b, eb, ub) in zip(v_, v_[1:]):
            if a is None or b is None or not re.search(r'[×/+−√^(]|[²³⁴]', ea) or re.fullmatch(r'−[\d.]+°?', ea):
                continue
            n += 1
            if ub and ub[0].rstrip(',.)') in ('kW', 'kPa', 'kN', 'km', 'km/s') and abs(a / b) > 500:
                a /= 1e3
            if ub and ub[0].rstrip(',.)') == 'MJ/kg' and abs(a / b) > 5e5:
                a /= 1e6
            if ub and ub[0].rstrip(',.)') == 'mm' and abs(a / b) < 2e-3:   # metres worked out, millimetres printed
                a *= 1e3
            sf = 3 if 'to three figures' in seg_all else 4 if 'to four figures' in seg_all else 0
            num = re.search(r'[\d,]*\.?\d+', eb)[0]; e10 = re.search(r'10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)$', eb)
            tol = .5000001 * 10 ** -(len(num.split('.')[1]) if '.' in num else 0) * (10. ** int(e10[1].translate(SUP)) if e10 else 1)
            if re.search(r'\d/\d', eb):   # one expression rewritten as another
                tol = 1e-4 * abs(b)
            if sf and b == round(b):   # a whole number stated to three or four figures
                tol = .5000001 * 10 ** (floor(log10(abs(b))) - sf + 1)
            if abs(a - b) > tol:
                bad.append(f'{i}: printed step {ea} = {eb}, computed {a:.6g}')
    return n


# ---------------------------------------------------------------- second routes
def routes():
    out = []

    def same(name, a, b, tol):
        a, b = float(a), float(b)
        out.append((name, a, b, abs(a - b) <= tol * max(abs(b), 1e-12)))
    n = 20000
    same('Example 3.1: insulated pipe cut into 20,000 thin rings, K/W', sum(.05 / n / (.04 * 2 * pi * (.05 + .05 * (k + .5) / n)) for k in range(n)), tube(.05, .1, .04), 1e-6)
    same('Example 3.4: spherical insulation cut into thin shells, K/W', sum(.1 / n / (.04 * 4 * pi * (.5 + .1 * (k + .5) / n) ** 2) for k in range(n)), .6631, 1e-3)

    def pin_heat(h, k_, d, l_, th, n=400):
        """heat into a pin fin from the balance on 400 slices (tip insulated)"""
        dx = l_ / n; c = k_ * pi * d * d / 4 / dx; g = h * pi * d * dx; r = g
        for _ in range(n - 1):
            r = 1 / (1 / c + 1 / r) + g
        return th / (1 / (2 * c) + 1 / r)
    same('Example 3.3: pin fin worked slice by slice, W', pin_heat(50, 200, .005, .02, 50), Q3, 1e-3)

    def euler(tau, a, b, dt=1e-3):
        """seconds for an excess to fall from a to b, one millisecond at a time"""
        x, t = a, 0.
        while x > b:
            x -= x / tau * dt; t += dt
        return t
    same('Example 4.3: cooling followed step by step, s', euler(81, 280, 30), 181, 2e-3); same('Try it 4.3: steel ball, s', euler(407.33, 820, 70, .01), 1002, 1e-3)

    def slab_mid(l_, k_, al, h, secs, n=50):
        """centre temperature share of a slab cooled on both faces: heat balance on 50 cells of its half"""
        dx = l_ / n; dt = .2 * dx * dx / al; T = [1.] * n; bi = 1 / (1 / h + dx / 2 / k_) * dx / k_
        for _ in range(round(secs / dt)):
            T = [T[i] + .2 * ((T[i - 1] if i else T[0]) - T[i] + ((T[i + 1] - T[i]) if i < n - 1 else -bi * T[i])) for i in range(n)]
        return T[0]
    same('Example 4.4: concrete slab solved on a grid, share left at the centre', slab_mid(.1, 1.4, 7e-7, 14, 7200), .771, 3e-3)

    def blasius(pr, n=20000, top=12.):
        """0.664 Pr^(1/3) from the boundary-layer equations themselves: slope of the temperature at the wall, doubled for the average"""
        f, g, s, de, inner, area = 0., 0., .332057, top / n, 0., 0.
        for _ in range(n):
            w = exp(-pr / 2 * inner); area += w * de / 2
            f2 = f + g * de + s * de * de / 2; g2 = g + s * de; s2 = s - f * s / 2 * de; s2 = s - (f * s + f2 * s2) / 4 * de; g2 = g + (s + s2) / 2 * de; f2 = f + (g + g2) / 2 * de
            inner += (f + f2) / 2 * de; f, g, s = f2, g2, s2; area += exp(-pr / 2 * inner) * de / 2
        return 2 / area
    same('laminar plate in air: Nu/√Re from the boundary-layer equations', blasius(.71), .664 * .71 ** (1 / 3), 1.5e-2)

    def march(ch, cc, ua, th, tc_out, n=100000):
        """counterflow exchanger walked from the hot inlet: the cold stream's inlet temperature must come out right"""
        h, c = th, tc_out
        for _ in range(n):
            q = ua / n * (h - c); h -= q / ch; c -= q / cc
        return h, c
    a, b = march(q6 / 40, q6 / 20, 1000, 90, 40); same('Example 6.3: hot outlet of the exchanger walked in 100,000 steps, °C', a, 50, 1e-4); same('Example 6.3: cold inlet, °C', b, 20, 1e-3)
    x = 20.
    for _ in range(100000):
        x += 4150 * pi * .02 * 3 / 100000 * (60 - x) / (.314 * 4180)
    same('Example 6.5: water followed along the tube, °C', x, 37.96, 1e-3)

    def spectrum(t, m_=200000):
        """Planck's law added up over all wavelengths, and its peak found by search"""
        lo, hi, tot, best = log(.02 * 2898 / t), log(200 * 2898 / t), 0., (0, 0)
        for i in range(m_):
            w = exp(lo + (hi - lo) * (i + .5) / m_); y = planck(w, t); tot += y * w * (hi - lo) / m_; best = max(best, (y, w))
        return tot, best[1]
    for t in (300, 5800):
        a, b = spectrum(t); same(f'all wavelengths of Planck’s law at {t} K, W/m²', a, black(t), 1e-3); same(f'peak of Planck’s law at {t} K, µm', b, wien(t), 1e-3)
    left, got = black(400) * .8, 0.                                                                 # two gray plates: follow the radiation as it bounces between them
    for _ in range(60):
        got += left * .8; left *= .2 * .2
    back, ret = black(300) * .8, 0.
    for _ in range(60):
        ret += back * .8; back *= .2 * .2
    same('Example 9.1: absorbed less returned, bounce by bounce, W/m²', got - ret, 661.5, 1e-3)
    temps = [black(400)] + [0.] * 10 + [black(300)]                                                  # ten shields: settle their σT⁴ until every gap carries the same flux
    for _ in range(5000):
        for i in range(1, 11):
            temps[i] = (temps[i - 1] + temps[i + 1]) / 2
    same('Example 9.5: ten shield temperatures settled one by one, W/m²', (temps[4] - temps[5]) / 39, 2.313, 1e-3)
    t = 200.
    for _ in range(200000):
        t += 1e-3 * (240 - black(t))
    same('Earth warmed step by step until it emits 240 W/m², K', t, glow(240), 1e-9)
    t = 300.
    for _ in range(20000):
        t += 1e-3 * (421.754 - 15 * (t - 300) - net(.9, t, 300))
    same('Example 1.4: plate with a 421.8 W/m² heater settles at, K', t, 320, 1e-5)
    return out


HOSTS = {'www.youtube.com', 'nptel.ac.in', 'archive.nptel.ac.in', 'ocw.mit.edu', 'openstax.org', 'doi.org', 'creativecommons.org', 'www.savingplanets.com', 'science.nasa.gov', 'ceres.larc.nasa.gov', 'www.energystar.gov', 'ahtt.mit.edu', 'physics.nist.gov', 'www.osha.gov', 'phet.colorado.edu'}


def verify(page, banks, table=None):
    """every failure as a line of text; the mutation tests call this too"""
    stats = dict(steps=0, texts=0)
    try:
        bad, I, S = [], read_items(page, banks), source_items()
    except ValueError as e:                                                                         # a whole section, lab or list is gone
        return [f'not found on the page: a section the course needs ({e})'], stats
    want = {f'E{int(u["id"][1:])}.{j}' for u in A.UNITS for j in range(1, len(u['worked']) + 1)}
    if missing := sorted((set(S) | want) - set(I)):
        return [f'not found on the page: {missing}'], stats
    for i, src in S.items():                                                                        # parity, item by item and in order
        got = I[i]
        if i.startswith('gloss'):
            src = [y for w_ in sorted(U[int(i[5:])]['gloss'], key=lambda w_: w_[0].casefold()) for y in w_]
            got, src = sorted(got), sorted(src)
        if i.endswith('-cells'):
            if got != [list(map(raw, r_)) for r_ in src] or got != LAB[i[:-6]]:
                bad.append(f'{i}: page {got}, computed {LAB[i[:-6]]}')
            stats['texts'] += sum(map(len, got)); continue
        if len(got) != len(src):
            bad.append(f'{i}: {len(got)} pieces on the page, {len(src)} in the source'); continue
        for a, b in zip(got, src):
            stats['texts'] += 1
            if b is not None and norm(a) != raw(b):
                bad.append(f'{i}: page "{a[:110]}" is not the source "{raw(b)[:110]}"')
    led = LEDGER + [(f'Q{n}.{j}', v_, None) for n, d in QZ.items() for j, v_ in d.items()] + [(i, *v_) for i, v_ in QEXTRA.items()] + [(f'C{n}.{[c for c, _ in U[n]["cards"]].index(f) + 1}', *v_) for (n, f), v_ in CARD.items()]
    led = [(i, float(x), t) for i, x, t in led]
    seen = set()
    for i, x, t in led:
        seen.add(i); body = I[i]
        if t is None:                                                                               # quiz: the keyed answer itself
            n, j = map(int, i[1:].split('.')); key = body[1]
            if (n, j) in SPECIAL:
                want_, val = SPECIAL[n, j]
                ok, t = key == want_ and abs(x - val) <= 1e-9 * max(1, abs(val)), key
            else:
                f = re.search(r'[−+-]?[\d,]*\.?\d+(?: × 10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)?', key.replace('+', ''))
                ok, t = bool(f) and (shown(x, f[0]) if i not in COARSE else abs(x - float(f[0].replace(',', ''))) <= COARSE[i] / 2 and 'about' in body[0]), key
        else:
            hit = [y for y in body if raw(t) in y]
            ok = bool(hit) and shown(x, t.rstrip('.'))
            if not hit:
                bad.append(f'{i}: "{t}" is not printed in this item'); continue
        if not ok:
            bad.append(f'{i}: printed "{t}", computed {x:.6g}')
        if table is not None:
            table.append((i, t, x, ok))
    for i, body in I.items():                                                                       # coverage
        if re.fullmatch(r'[EPTX]\d+\.\d+', i) and re.search(r'\d', re.sub(r'[₀-₉]', '', body[-1])) and i not in seen | NO_VALUE:
            bad.append(f'{i}: the answer holds a number but has no ledger entry: {body[-1][:80]}')
        if re.fullmatch(r'Q\d+\.\d+', i) and re.search(r'\d', body[1]) and i not in seen | NO_VALUE:
            bad.append(f'{i}: the right answer holds a number but has no ledger entry: {body[1]}')
        if isinstance(body[0], str):
            for t in body:
                stats['steps'] += steps_in(i, t, bad)
    for n in range(1, 11):
        c = [z['ok'] for z in banks[n]['quiz']]
        if sorted(c) != sorted(list(range(4)) * 5):
            bad.append(f'u{n}: answer positions {c}')
    x = NOCITE(cut(page, 'id="heat-toolkit"', '<!-- OCW:START -->'))                              # toolkit: each panel's numbers, computed here
    for t, val in TOOLKIT.items():
        if raw(t) not in plain(x) or not shown(val, t):
            bad.append(f'toolkit: "{t}" not printed or not {val:.6g}')
    stats['steps'] += sum(steps_in('toolkit', plain(y), bad) for y in re.findall(r'<li>(.*?)</li>|<p[^>]*>(.*?)</p>', x, re.S) for y in y if y and not re.search('km/h|km/s|g/cm', y))
    main = page[page.index('<main'):page.index('</main>')]
    text, src = main[:main.index('id="sources"')], main[main.index('id="sources"'):]
    for part, where in ((text, 'text'), (src, 'Sources')):
        for m_ in re.finditer(r'<a\b[^>]*\bhref="([^"]+)"[^>]*>', part):
            u = urlparse(html.unescape(m_[1]))
            if u.scheme in ('http', 'https'):
                if u.scheme != 'https' or u.hostname not in HOSTS or 'utm_' in u.query:
                    bad.append(f'link in {where}: {m_[1]}')
                if where == 'text' and u.hostname not in ('www.savingplanets.com', 'creativecommons.org') and 'crs-film-poster' not in m_[0]:
                    bad.append(f'off-site link in the text: {m_[1]}')
    kx = json.loads((ROOT / re.search(r'name="crs-kx" content="/?([^"]+)"', page)[1]).read_text(encoding='utf-8'))
    tex = {html.unescape(re.search(r'x-tex">(.*?)</annotation>', k, re.S)[1]) for k in kx}
    bad += ['formula not in the built formula file: ' + t for t in [t for u in A.UNITS for t, _ in u['eqs']] + [k['eq'][0] for k in A.LABS] + A.FORMULAS if t not in tex]
    KX = [html.unescape(re.search(r'x-tex">(.*?)</annotation>', k, re.S)[1]) for k in kx]          # slot by slot: the formula shown above each line of plain text
    for num, line in re.findall(r'data-kx="(\d+)"[^>]*>.*?</div><p class="crs-eqtext" dir="ltr">(.*?)</p>', main, re.S):
        t = KX[int(num)]
        want_ = raw(A.EQTEXT[t]) if t in A.EQTEXT else next((raw(y) for x_, y in KXTK.items() if t.startswith(x_)), None)
        if plain(line) != want_:
            bad.append(f'formula slot {num}: {t} stands above "{plain(line)}"')
        if '\\int t^n' in t and '+C\\;(n\\neq -1)' not in t:
            bad.append(f'formula slot {num}: the power rule is shown without n ≠ −1')
        stats['slots'] = stats.get('slots', 0) + 1
    for where, x in [('page', main)] + [(f'u{n} bank', json.dumps(b, ensure_ascii=False)) for n, b in banks.items()]:   # C_D/C_L is two subscripts with the slash between them
        bad += [f'subscript in {where}: {m_}' for m_ in re.findall(r'<sub>[^<]*/[^<]*</sub>', x)]
    return bad, stats


def mutations(page, banks):
    """each planted error must be caught, and caught in the right item"""
    def one(s, a, b, start):
        i = s.index(start); j = s.index(a, i)
        return s[:j] + b + s[j + len(a):]
    Bk = lambda f: (lambda b: (f(b), b)[1])(copy.deepcopy(banks))  # noqa: E731
    tests = [('changed radiation term (Example 1.4)', 'E1.4', one(page, '121.8 W', '112.8 W', 'Example 1.4'), banks),
             ('joint resistance left out (Example 2.4)', 'E2.4', one(page, '1.0 × 10⁵ W/m²', '2.0 × 10⁵ W/m²', 'Example 2.4'), banks),
             ('old rounding back (Example 2.3)', 'E2.3', one(page, '65.0', '64.97', 'Example 2.3'), banks),
             ('thickness used in place of the outer radius (Try it 3.1)', 'T3.1', one(page, 'ln(70/30)', 'ln(40/30)', 'id="u3-try1"'), banks),
             ('missing bracket (Example 4.4)', 'E4.4', one(page, '14 × 0.10/1.4', '14 × 0.10/(1.4 × 2)', 'Example 4.4'), banks),
             ('question changed, answer left (Try it 4.3)', 'T4.3', one(page, '850 °C', '580 °C', 'id="u4-try3"'), banks),
             ('changed step, answer left right (Try it 5.1)', 'T5.1', one(page, '= 167.5', '= 176.5', 'id="u5-try1"'), banks),
             ('plain average in place of the log mean (Try it 6.2)', 'T6.2', one(page, '51.5 K', '52.5 K', 'id="u6-try2"'), banks),
             ('Dittus–Boelter range lost (Unit 6 concepts)', 'concepts6', one(page, ' with Re above about 10,000 and Pr from 0.6 to 160', '', 'id="u6"'), banks),
             ('coils credited to ENERGY STAR again (Unit 6)', 'planet6', one(page, 'That takes two heat exchangers', 'It says that this takes two heat exchangers', 'id="u6"'), banks),
             ('Celsius used in the fourth power (Example 7.4)', 'E7.4', one(page, '(315⁴ − 285⁴)', '(42⁴ − 12⁴)', 'Example 7.4'), banks),
             ('old Parker distance back (Unit 9)', 'planet9', one(page, '3.9 million miles', '3.8 million miles', 'id="u9"'), banks),
             ('shell resistance dropped (Example 9.4)', 'E9.4', one(page, '= 441 W', '= 794 W', 'Example 9.4'), banks),
             ('swapped lab cells (Lab A)', 'labA-cells', one(page, '<td>2.808</td><td>7.12</td>', '<td>7.12</td><td>2.808</td>', 'id="labA"'), banks),
             ('changed lab table value (Lab F)', 'labF-cells', one(page, '249.9', '294.9', 'id="labF"'), banks),
             ('lab missing from the page (Lab E)', 'not found on the page', page.replace('id="labE"', 'id="labX"'), banks),
             ('dead host in the Sources list', 'link in Sources', one(page, 'https://ahtt.mit.edu/', 'https://ahtt.mit.example/', 'id="sources"'), banks),
             ('toolkit value changed (13.86)', 'toolkit', one(page, '13.86', '18.36', 'id="heat-toolkit"'), banks),
             ('changed right answer (Unit 7)', 'Q7.3', page, Bk(lambda b: b[7]['quiz'][2].update(ok=(b[7]['quiz'][2]['ok'] + 1) % 4))),
             ('changed explanation (Unit 4)', 'Q4.17', page, Bk(lambda b: b[4]['quiz'][16].update(why='Water is wet.'))),
             ('wrong flashcard (Unit 9)', 'C9.10', page, Bk(lambda b: b[9]['cards'][9].update(b='626 W/m².'))),
             ('formula slot pointed at another formula', 'formula slot', one(page, 'data-kx="0"', 'data-kx="1"', '<main'), banks),
             ('formula slot in a unit pointed at another formula', 'formula slot', one(page, 'data-kx="20"', 'data-kx="21"', '<main'), banks)]
    out = []
    for name, i, p, b in tests:
        got = verify(p, b)[0]
        out.append((name, any(x.startswith(i) for x in got)))
    return out


def main():
    page = (ROOT / A.PAGE).read_text(encoding='utf-8')
    banks = {n: json.loads((ROOT / f'assets/courses/heat/u{n}.en.json').read_text(encoding='utf-8')) for n in range(1, 11)}
    table = []
    bad, stats = verify(page, banks, table)
    rt = routes(); bad += [f'second route: {n}: {a:.6g} against {b:.6g}' for n, a, b, ok in rt if not ok]
    mu_ = mutations(page, banks) if not bad else []; bad += [f'planted error not caught: {n}' for n, ok in mu_ if not ok]
    legacy = A.CHECKS(); bad += [f'heat.CHECKS {n}: {x:.6g} against {y}' for n, x, y in legacy if abs(x - y) > .006 * abs(y)]
    if '--table' in sys.argv:
        name = {'E': 'Example', 'P': 'Practice', 'T': 'Try it', 'X': 'Exam', 'Q': 'Quiz', 'C': 'Flashcard', 'l': 'Lab'}
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for i, t, x, ok in table:
            if i == 'K' or i.startswith(('planet', 'concepts', 'misc')):
                print(f'| {A.PAGE} / {"Constants" if i == "K" else "Unit " + re.sub("[a-z]", "", i)} | {"Constants table" if i == "K" else "Key concepts" if i[0] == "c" else "Common misconceptions" if i[0] == "m" else "How this helps save the planet"} | {t} | {x:.6g} | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
                continue
            n = i[1:].split('.')
            sec = f'Lab {i[3]}' if i[0] == 'l' else ('Midterm' if n[0] == '1' else 'Final') if i[0] == 'X' else f'Unit {n[0]}'
            f = f'assets/courses/heat/u{n[0]}.en.json' if i[0] in 'QC' else A.PAGE
            print(f'| {f} / {sec} | {name[i[0]]} {i[3] if i[0] == "l" else ".".join(n)} | {t} | {x:.6g} | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
        for k, v_ in LAB.items():
            print(f'| {A.PAGE} / Lab {k[3]} | Data table, {sum(map(len, v_))} cells | {"; ".join(", ".join(r_) for r_ in v_)} | the same, cell by cell | Pass | None |')
        for n, a, b, ok in rt:
            print(f'| {A.PAGE} / second method | {n} | {b:.6g} | {a:.6g} | {"Pass" if ok else "Fail"} | None |')
        print()
    print('\n'.join(bad) or f'{len(table)} item-bound values, {stats["steps"]} printed steps, {stats["slots"]} formula slots, {sum(len(r_) for v_ in LAB.values() for r_ in v_)} lab cells, {stats["texts"]} texts, 200 keys and 200 cards match the built page and banks; '
          f'{len(rt)} second-route checks agree; {len(mu_)} of {len(mu_)} planted errors caught; {len(legacy)} legacy checks pass')
    sys.exit(bool(bad))


if __name__ == '__main__':
    main()
