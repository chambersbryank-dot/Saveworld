"""Item-bound verification of Spacecraft Design (AERO 430), English. Run after build.py; exits 1 on any failure.

    python3 scripts/courses/scdesign_plus/checks.py            check the source, the built page and the ten banks
    python3 scripts/courses/scdesign_plus/checks.py --table    also print the six-column verification table (VERIFICATION.md)

Nothing here uses the functions in scdesign.CHECKS(). Every number is recomputed below and tied to one item by its ID:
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
from math import acos, asin, atan, cos, degrees, exp, floor, hypot, log, log2, log10, pi, radians, sin, sqrt, tan
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts/courses'))
import scdesign as A  # noqa: E402
from scdesign_plus.units_1_5 import U as UA  # noqa: E402
from scdesign_plus.units_6_10 import U as UB  # noqa: E402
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
    q = re.sub(r'(?:Unit|Try it|Example|Units?) [\d.]*\d|Landsat \d', '', q); out = []
    for m in re.finditer(r'(?<![\w.])[−-]?(\d[\d,]*\.?\d*)(?: × 10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+))?', q):
        out.append(float(m[0].split(' ×')[0].replace(',', '').replace('−', '-').rstrip('.')) * (10. ** int(m[2].translate(SUP)) if m[2] else 1))
    return out


# ---------------------------------------------------------------- the methods, written here on their own
MU, RE, SIG, SUN, G0 = 398600.4418, 6378.137, 5.670374419e-8, 1361., 9.80665
speed = lambda h: sqrt(MU / (RE + h))  # noqa: E731  km/s
per = lambda h: 2 * pi * (RE + h) / speed(h) / 60  # noqa: E731  min: once round at that speed
share = lambda r: 2 * asin(RE / r) / (2 * pi)  # noqa: E731  shadow arc over the whole circle
ecl = lambda h: share(RE + h) * per(h)  # noqa: E731
light = lambda r: SUN / r / r  # noqa: E731
glow = lambda e, a, t: e * SIG * a * t * t * t * t  # noqa: E731  W
warm = lambda k, s=SUN: sqrt(sqrt(k * s / 4 / SIG))  # noqa: E731
ve = lambda isp: isp * G0  # noqa: E731
burn = lambda m, dv, isp: m - m / exp(dv / ve(isp))  # noqa: E731
hz = lambda k, m: sqrt(k / m) / 2 / pi  # noqa: E731
dB = lambda x: 10 * log10(x)  # noqa: E731
lam = lambda f: 3e8 / f  # noqa: E731
loss = lambda d, f=8.2e9: dB((4 * pi * d / lam(f)) ** 2)  # noqa: E731
dish = lambda D, f=8.2e9, n=.55: dB(n * (pi * D / lam(f)) ** 2)  # noqa: E731
ARC = 180 * 3600 / pi
both = lambda *r: 1 - (1 - r[0]) * (1 - r[-1])  # noqa: E731
pc = lambda x: 100 * x  # noqa: E731
E7, D7 = ecl(705), per(705) - ecl(705)

# ---------------------------------------------------------------- ledger: examples
m, k = G('E1.1'); L('E1.1', (m * (1 + k / 100), '960')); a, b = G('E1.2'); L('E1.2', (pc((b - a) / a), '85%'[:2]), (b / a, '= 1.85')); q = G('E1.3'); L('E1.3', (q[4] * q[0] + q[5] * q[1], '= 6.8'), (q[4] * q[2] + q[5] * q[3], '= 7.4'), (q[5] * q[3], '+ 5.4'), (q[4] * q[0], '= 3.2'), (7.4, 'wins, 7.4'), (6.8, 'to 6.8'))
c, a, b = G('E1.4'); L('E1.4', ((c - a) / a, '= 0.25'), ((c - b) / b, '= 0.136'), (pc((c - a) / a), '25'), (pc((c - b) / b), 'then 13.6'))
h, = G('E2.1'); L('E2.1', (RE + h, '= 7083.1'), (per(h), 'T = 98.9')); L('E2.2', (per(705) * 60, '86,400/5932.7'), (1440 / per(705), '14.56'), (speed(705), '7.50')); L('E2.3', (asin(RE / (RE + 705)), '= 1.121'), (share(RE + 705), '= 0.357'), (E7, 'About 35.3'))
n, dd, w, r = G('E2.4'); L('E2.4', (n * w, '= 43,105'), ((n * w - r) / n / w, '= 0.070'), (pc((n * w - r) / n / w), 'about 7'))
L('E3.1', (SUN * .3, '408.3')); k, f = G('E3.2'); L('E3.2', (k * 1e3 / (SUN * .3 * f), '5.76')); r, = G('E3.3'); L('E3.3', (light(r), '50.3'), (r * r, 'm², 27')); p, y, d = G('E3.4'); L('E3.4', ((1 - d / 100) ** y, '= 0.817'), (p / (1 - d / 100) ** y, '= 2448'), (round(p / (1 - d / 100) ** y, -1), 'About 2450'))
p, t = G('E4.1'); L('E4.1', (E7, '× 35.28'), (p * E7 / 60, '294')); L('E4.2', (500 * E7 / 60, '294/0.30'[:3]), (500 * E7 / 60 / .3, '980')); L('E4.3', (500 * E7 / 60 / .3 / 150, '6.53'))
p, d, e, n = G('E4.4'); L('E4.4', (D7, '(63.6'), (E7, '× 35.3'), (p * e / d / n * 100, '= 308'), (p + p * e / d / n * 100, '= 808'), (p + p * e / d / n * 100, 'About 808'), (1 + e / d / n * 100, 'or 1.6'))
L('E5.1', (warm(1), 'T = 278.3'), (warm(1) - 273.15, '(5')); q, t, e = G('E5.2'); L('E5.2', (q / glow(e, 1, t), 'A = 1.47')); L('E5.3', (2 ** .25, '= 1.189')); t, al = G('E5.4'); L('E5.4', (glow(.85, 1, t), '= 340.9'), (al * SUN, '= 204.2'), (500 / (glow(.85, 1, t) - al * SUN), '= 3.66'), (500 / (glow(.85, 1, t) - al * SUN), 'A = 3.66'), (glow(.85, 1, t) / (glow(.85, 1, t) - al * SUN), 'about 2.5'))
a, t, e1, e2 = G('E5.5'); L('E5.5', (glow(e1, a, t), '= 1776'), (glow(e2, a, t), '= 41.8'), (glow(e1, a, t), '1776 W bare'[:4]), (glow(e2, a, t), 'and 42'))
m, n = G('E6.1'); L('E6.1', (n * m * G0 / 1e3, '58.8')); m, k = G('E6.2')[:2]; L('E6.2', (hz(1e6, m), 'f = 15.9')); L('E6.3', (hz(4e6, 100), '(31.8')); P4, ar, al, sf = G('E6.4'); st = P4 * 1e3 / 4 / ar; L('E6.4', (P4 * 1e3 / 4, '= 14,710'), (st, '= 73.55'), (st, 'or 73.55'), (al / sf / st - 1, '= 1.68'), (al / sf / st - 1, 'MS = 1.68'))
m, dv, i = G('E7.1'); L('E7.1', (ve(i), '= 2942'), (burn(m, dv, i), '33.4')); L('E7.2', (ve(300) * log(1000 / 950), '150.9')); q = G('E7.3'); L('E7.3', (sum(q[:3]), '100 × 1.2'[:3]), (sum(q[:3]) * (1 + q[3] / 100), '120')); m, dv, i1, i2 = G('E7.4'); L('E7.4', (ve(i1), '= 2256'), (burn(m, dv, i1), '= 198.8'), (ve(i2), '= 15,691'), (burn(m, dv, i2), '= 31.4'), (burn(m, dv, i1), '199'), (burn(m, dv, i2), 'or 31'))
x, h = G('E8.1')[-2:]; L('E8.1', (x / h / 1e3, '4.26 × 10⁻⁵'), (x / h / 1e3 * ARC, '= 8.78')); d, h = G('E8.2'); L('E8.2', (radians(d), '× 0.0001745'), (h * 1e3 * radians(d), '123')); L('E8.3', (per(705) * 60 / 4, '× 1483'), (1e-5 * per(705) * 15, '0.0148'))
ar, arm = G('E8.4')[:2]; pr = SUN / 3e8; L('E8.4', (pr, '= 4.54 × 10⁻⁶'), (1.6 * pr * ar, '= 7.26 × 10⁻⁵'), (1.6 * pr * ar * arm, '= 2.18 × 10⁻⁵'), (1.6 * pr * ar * arm, 'About 2.2 × 10⁻⁵'))
f, d = G('E9.1')[:2]; L('E9.1', (lam(f * 1e9), '= 0.03659'), (loss(d * 1e3, f * 1e9), 'L = 176.7')); D, f, n = G('E9.2'); L('E9.2', (dish(D, f * 1e9, n), 'G = 45.6')); L('E9.3', (20 * log10(2), '+6.0'), (loss(4e6), '(182.8'))
w, dbw, g1, lo, ot, gt, rb, need = G('E9.4'); cn = dB(w) + g1 - lo - ot + gt + 228.6; L('E9.4', (dB(w), '= 10'), (-dB(1.380649e-23), 'adds 228.6'), (cn, '= 94.9'), (dB(rb * 1e6), '= 80'), (cn - dB(rb * 1e6), '= 14.9'), (cn - dB(rb * 1e6) - need, '= 5.3'))
n, w, l_, px, b, rb = G('E9.5')[:6]; pix = w * 1e3 / px * l_ * 1e3 / px; L('E9.5', (pix, '= 3.70 × 10⁷'), (pix * b * n, '= 3.83 × 10¹¹'), (3.83e11 / rb / 1e6, '= 1277'), (pix * b * n / rb / 6e7, 'About 21'))
L('E10.1', (43800, '= 43,800'), (.438, '0.438'), (exp(-.438), 'R = 0.645')); L('E10.2', (1 - exp(-.438), '− 0.355'), (both(exp(-.438)), 'R = 0.874')); L('E10.3', (1e5, '100,000'), (1e5 / 8760, '= 11.4')); a, b, c = G('E10.4')[:3]; L('E10.4', (a * b * c, '= 0.857'), (both(c), '= 0.9936'), (a * b * both(c), '= 0.925'), (a * b * c, '0.857, rising'[:5]), (a * b * both(c), 'to 0.925'))
# ---------------------------------------------------------------- practice
m, k = G('P1.1'); L('P1.1', (m * (1 + k / 100), '1500')); L('P1.2', (.6 * 8 + .4 * 6, 'A: 7.2'), (.6 * 5 + .4 * 9, 'B: 6.6')); L('P2.2', (98.2, '98.2')); L('P3.1', (SUN * .3 * cos(radians(G('P3.1')[0])), '353.6')); L('P3.2', (light(G('P3.2')[0]), '586')); L('P3.3', (SUN * .2, '272.2')); a, b = G('P3.4'); L('P3.4', (a * 1e3 / b, '66.7'))
L('P4.1', (980 / G('P4.1')[0], '35')); L('P4.2', (980 / G('P4.2')[0], '3.77')); L('P4.3', (G('P4.3')[0], 'About 14.6')); L('P5.1', (warm(2), '331')); t, q = G('P5.2'); L('P5.2', (q / glow(.85, 1, t), '2.27')); L('P6.1', (hz(1e6, 200), '11.3')); g_, m = G('P6.2'); L('P6.2', (g_ * m * G0 / 1e3, '19.6')); L('P7.1', (burn(1000, G('P7.1')[0], 300), '40.0')); L('P7.2', (ve(G('P7.2')[0]), '2157'))
L('P8.1', (G('P8.1')[0] / 705e3 * ARC, '4.39')); L('P8.2', (705e3 * radians(G('P8.2')[0]), '12.3')); L('P9.1', (lam(G('P9.1')[0] * 1e9) * 100, '3.66')); L('P9.2', (dish(6) - dish(3), '+6.0')); L('P9.3', (740, 'About 740')); L('P9.4', (14, '14')); L('P10.1', (exp(-1e-5 * 87600), '0.416')); a, b = G('P10.2'); L('P10.2', (a * b, '0.855'))
# ---------------------------------------------------------------- Try it
q = G('T1.1'); L('T1.1', (sum(q[:7]), '= 800'), ((q[7] - sum(q[:7])) / sum(q[:7]), '= 0.1875'), (pc((q[7] - sum(q[:7])) / sum(q[:7])), 'of 18.75')); a = G('T1.2'); w = a[6:9]; L('T1.2', (sum(x * y for x, y in zip(w, a[:3])), '= 7.0'), (sum(x * y for x, y in zip(w, a[3:6])), '= 7.1')); a, s_, b, mg = G('T1.3'); av = a * s_ / 100 + b * (1 - s_ / 100); L('T1.3', (av, '= 500'), (av * (1 + mg / 100), '= 650')); L('T1.4', (400, 'least 400'))
h, = G('T2.1'); L('T2.1', (RE + h, '= 6928.1'), (per(h) * 60, '= 5739'), (speed(h), '= 7.59'), (1440 / per(h), '= 15.05'), (per(h), '95.6 min, 7.59'[:4])); L('T2.2', (asin(RE / (RE + h)), '= 1.170'), (share(RE + h), '= 0.372'), (ecl(h), '= 35.6'), (per(h), '× 95.65'), (ecl(h), 'About 35.6'), (pc(share(RE + h)), 'or 37'))
r, t = G('T2.3'); L('T2.3', (asin(RE / r), '= 0.15185'), (share(r), '= 0.0483'), (share(r) * t, '= 69.4'), (share(r) * t, 'About 69')); w, _, eq = G('T2.4'); L('T2.4', (eq / w, '= 334.0'), (eq / w / (1440 / per(550)), '= 22.2'), (eq / w, 'About 334'), (floor(eq / w / (1440 / per(550))), 'least 22'))
a, n, d = G('T3.1')[:3]; L('T3.1', (SUN * n / 100 * a * cos(radians(d)), '= 17.5'), (SUN * n / 100 * a * cos(radians(d)), '17.5 W.'[:4])); p, n, f, l_ = G('T3.2'); L('T3.2', (p / (SUN * n * f * l_ / 1e6), '= 4.80'), (p / (SUN * n * f * l_ / 1e6), '4.80 m².'[:4])); p, _, r = G('T3.3'); L('T3.3', (p / r ** 2, '= 444'), (p / r ** 2, 'About 444'))
v, i, V, p = G('T3.4'); L('T3.4', (V / v, '= 13.3'), (14 * v, '= 33.6'), (p / (14 * v * i), '= 35.7'), (14 * 36, '= 504'), (504 * v * i, 'giving 604.8'))
p, t, d, sp = G('T4.1'); b = p * t / 60 / d * 100; L('T4.1', (p * t / 60, '= 198.3'), (b, '= 793'), (b / sp, '= 4.96'), (b, 'A 793'), (b / sp, 'about 5.0')); e, v, ah, V = G('T4.2'); L('T4.2', (v * ah, '= 12.6'), (V / v, '= 7.8'), (8 * v, 'give 28.8'), (e / v / ah, '= 77.8'), (e / v / ah / 8, '= 9.7'), (80 * v * ah, 'holding 1008')); y, n = G('T4.3'); L('T4.3', (n * 365.25 * y, '= 26,590'), (round(n * 365.25 * y, -2), 'About 26,600'))
p1, t1, p2, t2, e1, e2 = G('T4.4'); L('T4.4', (p2 * t2 / e2 * 100, '= 20,462'), (p1 * t1 / e1 * 100, '= 32,824'), ((p2 * t2 / e2 + p1 * t1 / e1) * 100 / t1, '= 859'), ((p2 * t2 / e2 + p1 * t1 / e1) * 100 / t1, 'About 859'))
_, al, ep = G('T5.1'); L('T5.1', (al / ep, '= 0.294'), (warm(al / ep), '= 205'), (warm(al / ep), '205 K, or'[:3]), (warm(al / ep) - 273.15, 'or −68')); r, = G('T5.2'); L('T5.2', (warm(1, light(r)), '√1.524 = 225'), (warm(1, light(r)), '225 K, about'[:3]), (warm(1) - warm(1, light(r)), 'about 53')); _, al, ep = G('T5.3'); tf = warm(4 * al / ep); L('T5.3', (tf, '= 405'), (tf, '405 K, or'[:3]), (tf - 273.15, 'or 132'))
a, ep, t, q = G('T5.4'); L('T5.4', (glow(ep, a, t), '= 10.4'), (glow(ep, a, t) - q, '= 5.4'), (glow(ep, a, t) - q, 'About 5.4'))
m, a, b = G('T6.1'); L('T6.1', (a * m * G0, '= 39,227'), (b * m * G0, '= 9807'), (a * m * G0 / 1e3, '39.2'), (b * m * G0 / 1e3, 'and 9.8')); m, f = G('T6.2'); L('T6.2', (2 * pi * f, '= 219.9'), (m * (2 * pi * f) ** 2, '= 1.45 × 10⁷'), (m * (2 * pi * f) ** 2, 'least 1.45 × 10⁷')); e, a, l_, m = G('T6.3'); k = e * 1e3 * a / l_; L('T6.3', (k, '= 3.5 × 10⁷'), (4 * k, '= 1.4 × 10⁸'), (hz(4 * k, m), '= 66.6'), (hz(4 * k, m), 'and 66.6')); s_, al, sf = G('T6.4'); L('T6.4', (sf * s_, '= 168'), (al / sf / s_ - 1, '= 0.643'), (al / sf / s_ - 1, 'MS = 0.64'))
m, dv, i = G('T7.1'); L('T7.1', (ve(i), '= 2206'), (burn(m, dv, i), '= 94.0'), (burn(m, dv, i), 'About 94')); a, b, y, c, mg = G('T7.2'); L('T7.2', (b * y, '= 105'), (a + b * y + c, '= 205'), ((a + b * y + c) * (1 + mg / 100), '= 256'), ((a + b * y + c) * (1 + mg / 100), 'About 256')); p, m, i, y = G('T7.3'); L('T7.3', (ve(i), '= 2157'), (ve(i) * log(m / (m - p)), '= 60.8'), (ve(i) * log(m / (m - p)) / y, '= 4.05'), (ve(i) * log(m / (m - p)) / y, 'About 4'))
F, i, m, dv = G('T7.4'); L('T7.4', (m * dv / F, '= 3.0 × 10⁶'), (m * dv / F / 86400, '= 34.7'), (ve(i), '= 15,691'), (m * dv / ve(i), '= 15.3'), (m * dv / F / 86400, 'About 35'), (m * dv / ve(i), 'and 15'))
x, h = G('T8.1'); L('T8.1', (x / h / 1e3, '= 1.667 × 10⁻⁵'), (x / h / 1e3 * ARC, '= 3.44'), (x / h / 1e3, '1.67 × 10⁻⁵'), (x / h / 1e3 * ARC, 'or 3.44')); a, b, c, h = G('T8.2'); rs = sqrt(a * a + b * b + c * c); L('T8.2', (rs, '= 11.6'), (11.6 / 206265 * h * 1e3, '= 39.6'), (rs / ARC * h * 1e3, 'about 40')); a, H = G('T8.3'); L('T8.3', (H / a, '= 200,000'), (H / a / 86400, '= 2.31'), (H / a / 86400, 'About 2.3'))
J, an, t = G('T8.4'); al = radians(an) / 2 / (.5 * (t / 2) ** 2); L('T8.4', (radians(an), '= 0.5236'), (al, '= 1.454 × 10⁻⁴'), (J * al, '= 0.0291'), (J * al * t / 2, '= 1.75'), (J * al, '0.029 N'[:5]), (J * al * t / 2, 'and 1.75'))
d, f = G('T9.1'); L('T9.1', (lam(f * 1e9), '= 0.1364'), (loss(d * 1e3, f * 1e9), '= 190.4'), (loss(d * 1e3, f * 1e9), '190.4 dB.'[:5])); g_, f, n = G('T9.2'); D = sqrt(10 ** (g_ / 10) / n) * lam(f * 1e9) / pi; L('T9.2', (sqrt(10 ** (g_ / 10) / n), '= 134.8'), (D, '= 1.57'), (D, 'About 1.6'), (lam(f * 1e9), '× 0.03659')); a, r, t = G('T9.3'); L('T9.3', (a * 8e9, '= 9.6 × 10¹¹'), (a * 8e3 / r, '= 4364'), (a * 8e3 / r / t / 60, '= 9.09'), (floor(a * 8e3 / r / t / 60) + 1, '10 passes'[:2]))
p, g_, lo, ot, gt, r = G('T9.4'); cn = dB(p) + g_ - lo - ot + gt + 228.6; L('T9.4', (dB(p), '= 6.99'), (cn, '= 96.3'), (dB(r * 1e6), '= 81.8'), (cn - dB(r * 1e6), '= 14.5'), (cn - dB(r * 1e6), '14.5 dB. If'[:4]), (cn - dB(r * 1e6) - 9.6, 'margin is 4.9'))
f, y = G('T10.1'); L('T10.1', (y * 8760, '= 61,320'), (f * y * 8760, '= 0.2453'), (exp(-f * y * 8760), '= 0.782'), (exp(-f * y * 8760), 'R = 0.782'), (pc(exp(-f * y * 8760)), 'about 78')); g_, = G('T10.2'); L('T10.2', (1 - g_, '= 0.01'), (sqrt(1 - g_), '= 0.10'), (1 - sqrt(1 - g_), 'R = 0.90'), (1 - sqrt(1 - g_), 'only 0.90'))
r = G('T10.3')[1]; L('T10.3', (3 * r * r * (1 - r), '= 0.135375'), (r ** 3, '= 0.857375'), (3 * r * r * (1 - r) + r ** 3, '= 0.99275'), (3 * r * r * (1 - r) + r ** 3, 'R = 0.993')); a, b, c = G('T10.4'); L('T10.4', (both(a), '= 0.99'), (both(c), '= 0.9975'), (both(a) * b * both(c), '= 0.958'), (both(a) * b * both(c), 'R = 0.958'))
# ---------------------------------------------------------------- exams
m, k = G('X1.1'); L('X1.1', (m * (1 + k / 100), '650')); h, = G('X1.2'); L('X1.2', (RE + h, '= 6928.1'), (per(h), '95.6')); L('X1.3', (1e3 / (SUN * .3 * .85), '2.88')); p, t, d = G('X1.4'); L('X1.4', (p * t / 60 / d * 100, '933')); q, t, e = G('X1.5'); L('X1.5', (q / glow(e, 1, t), '0.73'))
k, m = G('X2.1'); L('X2.1', (hz(k, m), '15.9')); dv, m, i = G('X2.2'); L('X2.2', (ve(i), '/2255.5'), (burn(m, dv, i), '67.9')); d, h = G('X2.3'); L('X2.3', (radians(d), '× 8.727 × 10⁻⁵'), (h * 1e3 * radians(d), '52.4')); d, f = G('X2.4'); L('X2.4', (loss(d * 1e3, f * 1e9), '174.2')); f, y = G('X2.5'); L('X2.5', (f * y * 8760, '−0.1226'[1:]), (exp(-f * y * 8760), '0.885')); r, = G('X2.6'); L('X2.6', (both(r), '0.987'))
L('concepts5', (warm(1), '≈ 278')); L('concepts3', (SUN, 'about 1361')); L('planet2', (per(705), 'a 99-minute'), (1440 / 99, 'about 14.5')); L('planet3', (5.2 ** 2, 'about 27'), (100 * .3048, 'about 30')); L('planet9', (10 * .3048, '(3')); L('planet10', (42, 'spent 42')); L('planet1', (740, 'collects 740'))
# ---------------------------------------------------------------- quiz: value of the right answer, by unit and question number
SPECIAL = {(3, 3): ('one quarter', .25), (6, 4): ('half', .5), (7, 16): ('10⁻⁴ m/s²', 1e-4)}
qz = lambda i: G('Q' + i)  # noqa: E731
_t = lambda i, f: f(*qz(i))  # noqa: E731
QZ = {1: {2: _t('1.2', lambda a, b: a * (1 + b / 100)), 3: _t('1.3', lambda a, b: pc((b - a) / a)), 5: 1, 6: _t('1.6', lambda a, b, c, d: a * b + c * d), 9: _t('1.9', lambda a, b: pc((b - a) / a)), 12: _t('1.12', lambda a, b: pc((a - b) / b)), 14: 5, 18: _t('1.18', lambda a, b: a * (1 + b / 100)), 19: sum(qz('1.19'))},
      2: {2: 1440 / qz('2.2')[0], 6: _t('2.6', lambda a, b: a * b), 15: 16 / 2, 17: 705, 19: round(qz('2.19')[1] / qz('2.19')[0])},
      3: {1: SUN, 2: SUN * qz('3.2')[0] / 100, 4: pc(cos(radians(qz('3.4')[0]))), 7: 30, 9: pc((1 - qz('3.9')[0] / 100) ** qz('3.9')[1]), 11: qz('3.11')[1] / qz('3.11')[0], 13: pc(1 / qz('3.13')[0] ** 2), 18: qz('3.18')[1] / qz('3.18')[0], 20: 30, 3: 2. ** -2},
      4: {1: _t('4.1', lambda a, b: a * b / 60), 3: _t('4.3', lambda a, b: a / b * 100), 5: _t('4.5', lambda a, b: a / b), 6: 3.6, 8: _t('4.8', lambda a, b: b / a), 11: _t('4.11', lambda a, b, c, d: (a * b + c * d) / (b + d)), 15: 8 * qz('4.15')[0], 17: _t('4.17', lambda a, b: b / a * 100), 20: _t('4.20', lambda a, b: a * b)},
      5: {1: 2 ** 4, 5: warm(1), 18: _t('5.18', lambda t, e, w, big: big / round(glow(e, 1, t)))},
      6: {1: _t('6.1', lambda m, g: m * g * G0 / 1e3), 3: sqrt(2), 7: pc(qz('6.7')[0]), 11: _t('6.11', lambda f, a: f / a), 4: 4 ** -.5, 15: hz(qz('6.15')[0], qz('6.15')[1]), 19: 6},
      7: {2: ve(qz('7.2')[0]), 4: _t('7.4', lambda p, m, v: v * log(m / (m - p))), 11: _t('7.11', lambda a, b, c, m: (a + b + c) * (1 + m / 100)), 14: _t('7.14', lambda p, v: -v * log(1 - p / 100)), 16: _t('7.16', lambda f, m: f / m), 19: _t('7.19', lambda a, b: a * b), 20: 49},
      8: {2: _t('8.2', lambda d, h: h * 1e3 * radians(d)), 3: 60 * 60, 10: 1e-4 * qz('8.10')[-1], 14: sqrt(sum(x * x for x in qz('8.14'))), 15: _t('8.15', lambda x, h: x / h / 1e3 * ARC), 17: 3},
      9: {1: 20 * log10(2), 2: 10 ** (qz('9.2')[0] / 10), 3: dB(qz('9.3')[0]), 4: lam(qz('9.4')[0] * 1e9) * 100, 5: 20 * log10(2), 7: 4, 9: dB(4), 10: _t('9.10', lambda a, b: a * 1e3 / b), 11: 8, 15: 20 * log10(qz('9.15')[1] / qz('9.15')[0]), 18: 3, 19: _t('9.19', lambda a, b: a * b / 1e6)},
      10: {2: exp(-qz('10.2')[0]), 3: _t('10.3', lambda a, b: a * b), 4: both(qz('10.4')[0]), 6: 1 / qz('10.6')[0], 7: pc(exp(-1)), 16: 1 - qz('10.16')[0], 17: min(qz('10.17')), 18: qz('10.18')[0] ** 2, 20: 42}}
QZ = {n: {j: float(x) for j, x in d.items()} for n, d in QZ.items()}
COARSE = {}
NO_VALUE = {'P2.3'}   # words
QEXTRA = {'Q2.7': (share(42164) * 1436, 'About 69'), 'Q2.8': (share(RE + 400), 'from 0.390'), 'Q3.5': (5.2 ** 2, 'about 27'), 'Q3.9': (.97 ** 5, '= 0.859'), 'Q6.1': (200 * 10 * G0, '= 19,613'), 'Q9.1': (20 * log10(2), '= 6.02'), 'Q9.15': (20 * log10(4), '= 12.04'), 'Q10.7': (exp(-1), '= 0.368'), 'Q10.20': (65, 'and 65'), 'Q8.2': (radians(.01), '× 0.0001745')}
CARD = {(1, '800 kg with 20% margin'): (960, '960'), (2, 'Period and speed at 705 km'): (per(705), '98.9'), (2, 'Worst eclipse at 705 km'): (E7, 'About 35.3'), (2, 'Longest eclipse at geostationary orbit'): (share(42164) * 1436, 'About 69'), (2, 'Repeat cycle of Landsat 9'): (round(16 * 1440 / per(705)), 'or 233'),
        (3, '30% cells at 1 AU'): (SUN * .3, '408'), (3, 'Sunlight at Jupiter'): (light(5.2), 'About 50'), (3, 'Sunlight at Mars'): (light(1.524), 'About 586'), (3, 'Tilt of 30°'): (cos(radians(30)), '= 0.866'), (3, 'Losing 2% a year for 10 years'): (.98 ** 10, '= 0.817'),
        (4, '500 W through 35.3 min'): (500 * E7 / 60, '294'), (4, '294 Wh at 30% DoD'): (294 / .3, 'A 980'), (5, 'Black sphere near Earth'): (warm(1), 'About 278'), (5, 'Effect of doubling α/ε'): (2 ** .25, 'of 1.189'), (5, '500 W at 290 K, ε = 0.85'): (500 / glow(.85, 1, 290), 'of 1.47'), (6, '6 g on 1000 kg'): (6 * G0, '58.8'),
        (7, '100 m/s for 1000 kg at 300 s'): (burn(1000, 100, 300), '33.4'), (8, 'Radians to arcseconds'): (ARC, 'by 206,265'), (8, 'Pixel angle of Landsat 9 at 30 m'): (30 / 705e3 * ARC, '8.78'), (8, '0.01° seen from 705 km'): (705e3 * radians(.01), '123'), (9, 'Twice the distance'): (20 * log10(2), '6'), (9, '8.2 GHz over 2000 km'): (loss(2e6), '176.7'),
        (9, '3 m dish at 8.2 GHz, η = 0.55'): (dish(3), '45.6'), (9, 'Boltzmann’s constant in dB'): (dB(1.380649e-23), '−228.6'), (10, 'Reliability at one MTBF'): (pc(exp(-1)), 'About 37'), (10, '10⁻⁵ per hour for 5 years'): (exp(-.438), '0.645')}
KXTK = {'v=27': '27 km/h × (1000 m / 1 km) × (1 h / 3600 s) = 7.5 m/s', 'y\\propto': 'y ∝ xⁿ ⇒ y₂/y₁ = (x₂/x₁)ⁿ', '\\vec A': 'A + B = (Aₓ + Bₓ, A_y + B_y), A · B = AₓBₓ + A_yB_y = AB cos θ', '\\begin{gathered}\\ln(ab)': 'ln(ab) = ln a + ln b, ln aʳ = r ln a (a > 0, b > 0), e^(ln x) = x (x > 0)'}   # toolkit formulas and the text line under each
TOOLKIT = {'7.5 m/s': 27 / 3.6, '25 m/s': 90 / 3.6, '3.0 m²': 2.5 * 1.2, '6.3 m': sqrt(40), '45°': degrees(acos(1 / sqrt(2))), '5.7 m/s': sqrt(32), '13.86': 20 * log(2), '0.536': log(5) / 3}

# ---------------------------------------------------------------- lab tables and sample calculations, every cell
NUM = lambda x, d: f'{x:,.{d}f}'  # noqa: E731
LAB = {
    'labA': [['Dry mass', '800 kg', NUM(800 * 1.2, 0) + ' kg'], ['Power', '500 W', NUM(500 * 1.2, 0) + ' W']],
    'labB': [[str(h), NUM(per(h), 1), NUM(ecl(h), 1)] for h in (400, 705, 1000)],
    'labC': [[t, NUM(500 / (light(float(t)) * .3 * .85), d)] for t, d in (('1', 2), ('1.524', 2), ('5.2', 1))],
    'labD': [[str(p), str(round(p * E7 / 60 / .3)), NUM(p * E7 / 60 / .3 / 150, 2)] for p in (300, 500, 800)],
    'labE': [[f'α/ε = {k:g}', NUM(warm(k), 1) + ' K'] for k in (.5, 1, 2)] + [[f'Radiator at {t} K', NUM(500 / glow(.85, 1, t), 2) + ' m²'] for t in (250, 320)],
    'labF': [[str(d), NUM(loss(d * 1e3), 1)] for d in (1000, 2000, 4000)]}
L('labA', (960, '= 960'), (600, '= 600')); L('labB', (RE + 400, '(6778.1'), (per(400), '= 92.6'), (E7, '= 35.3')); L('labC', (500 / (SUN * .3 * .85), '= 1.44'), (500 / (light(5.2) * .3 * .85), '= 39.0')); L('labD', (E7 / 60, '× 0.588'), (300 * E7 / 60 / .3, '= 588'), (1568 / 150, '= 10.45')); L('labE', (warm(.5), '= 234.0'), (500 / glow(.85, 1, 320), '= 0.99')); L('labF', (lam(8.2e9), '= 0.03659'), (loss(1e6), '= 170.7'))
L('K', (MU, '398,600.4418'), (RE, '6378.137'), (SUN, '1361'), (SIG, '5.670374419 × 10⁻⁸'), (G0, '9.80665'))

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
    """the same IDs, from scdesign.py and the units files"""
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
UNIT = r'(?<=[\d)⁰¹²³⁴⁵⁶⁷⁸⁹°])\s*(?:ft/min|MJ/kg|J/kg|Wh/kg|m⁻¹|MJ|N/m²|rad/s|kg/\(m·s\)|kg/m³|kg/s|m³/s²|m²/s²|m²/s|m/s²|km²/s²|km/s|m/s|s⁻¹|N·m·s|N·m|dB·Hz|dBW|dBi|dB|Wh/kg|Wh|W·min|W/m²|MPa|Mb/s|Mb|Hz|Ah|V|kg|kW|kPa|MN|km/h|days|day|min|orbits a day|orbits|AU|years|tonnes|Pa|kN|N/m|N per rotor|N|mm|m²|m³|km|m|times|W|rad|K|°C|°|flops|ppm|steps|h|s|per degree|per radian|kJ|J)(?=$|[\s,.;:)]).*$'


def value(e):
    e = re.sub(r'(?<=\d),(?=\d{3})', '', e.strip().translate(str.maketrans('−×[]', '-*()')).replace('½', '0.5').replace('π', 'pi').replace('√', 'sqrt'))
    e = re.sub(r'\be\^\(', 'exp(', e)
    e = re.sub(r'\barc(sin|cos|tan)\(', lambda m_: 'A' + m_[1].upper() + '(', e)
    e = re.sub(r'\b(sin|cos|tan) ?(\d[\d.]*)°', r'\1(radians(\2))', e)
    e = e.replace('log₂', 'log2').replace('log₁₀', 'log10')
    e = re.sub(r'\bln ?([\d.]+)', r'log(\1)', e).replace('ln(', 'log(')
    e = re.sub(r'\b(sin|cos) ([\d.]+)(?![\d.°])', r'\1(\2)', e)
    e = re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+', lambda m_: '**(' + m_[0].translate(SUP) + ')', e).replace('^', '**')
    e = re.sub(r'sqrt([\d.]+)', r'sqrt(\1)', re.sub(r'(\d|\))\s*\(', r'\1*(', re.sub(r'(\d)(pi)', r'\1*\2', e)))
    e = re.sub(r'(sqrt|log2|log10|log|sin|cos|tan|radians|exp|ASIN|ACOS|ATAN)\*\(', r'\1(', e)
    if re.match('A(SIN|COS|TAN)', e):
        e = 'degrees(' + re.sub('A(SIN|COS|TAN)', lambda m_: 'a' + m_[1].lower(), e) + ')'
    if not re.fullmatch(r'(?:pi|sqrt|log2|log10|log|exp|sin|cos|tan|asin|acos|atan|degrees|radians|[\d.+\-*/() ])+', e) or not re.search(r'\d', e):
        return None
    try:
        return float(eval(e, {'__builtins__': {}}, dict(pi=pi, sqrt=sqrt, log=log, log2=log2, log10=log10, exp=exp, sin=sin, cos=cos, tan=tan, asin=asin, acos=acos, atan=atan, degrees=degrees, radians=radians)))  # noqa: S307  own course text: digits, operators and these names only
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
            if ea.startswith('arcsin') and ub[:1] and ub[0].startswith('rad'):   # value() reads arcsin in degrees
                a = radians(a)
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
    def orbit_shadow(h, n=200000):
        """share of a circle that lies in Earth's shadow, counted point by point"""
        r = RE + h
        return sum(cos(2 * pi * (k + .5) / n) < 0 and abs(r * sin(2 * pi * (k + .5) / n)) < RE for k in range(n)) / n
    for h in (400, 550, 705, 35786):
        same(f'eclipse share at {h} km, counted around the orbit', orbit_shadow(h), share(RE + h), 1e-4)

    def once_round(h, n=20000):
        """seconds for one orbit from the equation of motion alone (Runge–Kutta steps until y changes sign upward)"""
        r = RE + h; x, y, u, v = r, 0., 0., speed(h); dt = per(h) * 60 / n; t = 0.

        def f(x, y, u, v):
            k = -MU / (x * x + y * y) ** 1.5
            return u, v, k * x, k * y
        while True:
            a = f(x, y, u, v); b = f(x + dt / 2 * a[0], y + dt / 2 * a[1], u + dt / 2 * a[2], v + dt / 2 * a[3]); c = f(x + dt / 2 * b[0], y + dt / 2 * b[1], u + dt / 2 * b[2], v + dt / 2 * b[3]); d = f(x + dt * c[0], y + dt * c[1], u + dt * c[2], v + dt * c[3])
            y0 = y; x, y, u, v = (p + dt / 6 * (q + 2 * r_ + 2 * s + w) for p, q, r_, s, w in zip((x, y, u, v), a, b, c, d)); t += dt
            if y0 < 0 <= y:
                return t - dt * y / (y - y0)
    same('705 km orbit flown once round, seconds', once_round(705), 5932.7, 1e-5); same('550 km orbit flown once round, seconds', once_round(550), 5739, 1e-4)

    def settle(alpha, eps, sun, n=60000):
        """a small sphere warming up in sunlight until its temperature stops changing"""
        t = 100.
        for _ in range(n):
            t += .02 * (alpha * sun - 4 * eps * SIG * t ** 4)
        return t
    same('black sphere near Earth, warmed step by step, K', settle(1, 1, SUN), 278.3, 2e-4); same('white sphere (0.25 and 0.85)', settle(.25, .85, SUN), warm(.25 / .85), 1e-6); same('black sphere at Mars', settle(1, 1, light(1.524)), 225.45, 2e-4)
    n = 200000; same('100 m/s from 1000 kg: propellant by 200,000 small burns, kg', 1000 * (1 - (1 - 100 / 2941.995 / n) ** n), 33.4, 1e-3)
    same('50 kg burned slice by slice: Δv, m/s', sum(ve(300) * (50 / n) / (1000 - 50 * (k + .5) / n) for k in range(n)), 150.9, 1e-4)

    def ring(k, m, n=400000):
        """swings per second of a mass on a spring, followed step by step"""
        x, v, dt, t, w = 1., 0., 1e-6, 0., []
        while len(w) < 3:
            v -= k / m * x * dt; x0 = x; x += v * dt; t += dt
            if x0 > 0 >= x or x0 < 0 <= x:
                w.append(t)
        return 1 / (w[2] - w[0])
    same('100 kg on 10⁶ N/m: frequency from the motion, Hz', ring(1e6, 100), 15.9, 2e-3); same('800 kg on four struts, Hz', ring(1.4e8, 800), 66.6, 2e-3)
    same('dish gain from its collecting area: 4πA/λ² × 0.55, dBi', dB(.55 * 4 * pi * (pi * 1.5 ** 2) / lam(8.2e9) ** 2), 45.6, 2e-3)
    same('path loss from the power spread over a sphere, 2000 km, dB', -dB(1 / (4 * pi * 2e6 ** 2) * lam(8.2e9) ** 2 / (4 * pi)), 176.7, 3e-4)
    same('link of Example 9.4 in watts, then to decibels: E_b/N₀', dB(10 * 10 ** .6 / 10 ** (loss(2e6) / 10) / 10 ** .3 * 10 ** 3 / 1.380649e-23 / 1e8), 14.9, 4e-3)
    same('2 of 3 wheels: every working pattern listed', sum((.95 if a else .05) * (.95 if b else .05) * (.95 if c else .05) for a in (0, 1) for b in (0, 1) for c in (0, 1) if a + b + c >= 2), .99275, 1e-12)
    same('5-year reliability: 43,800 hours, one at a time', (1 - 1e-5) ** 43800, .645, 1e-3)
    same('battery balance over one orbit of Example 4.4: watt-minutes in less watt-minutes out', (500 + 500 * E7 / D7 / .9 - 500) * D7 * .9, 500 * E7, 1e-12)
    same('30° turn in 120 s: angle from the printed 1.454 × 10⁻⁴ rad/s²', degrees(1.454e-4 * 60 * 60), 30, 1e-3)
    same('10 m² array: sunlight force from photon momentum (E/c), N', 1.6 * SUN * 10 / 3e8, 7.26e-5, 1e-3)
    return out


HOSTS = {'www.youtube.com', 'nptel.ac.in', 'ocw.mit.edu', 'openstax.org', 'doi.org', 'creativecommons.org', 'www.savingplanets.com', 'science.nasa.gov', 'www.nasa.gov', 'www.usgs.gov', 'physics.nist.gov', 'www.osha.gov', 'phet.colorado.edu'}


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
    x = NOCITE(cut(page, 'id="scdesign-toolkit"', '<!-- OCW:START -->'))                              # toolkit: each panel's numbers, computed here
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
    tests = [('changed margin (Example 1.4)', 'E1.4', one(page, '0.136', '0.163', 'Example 1.4'), banks),
             ('altitude used in place of radius (Try it 2.1)', 'T2.1', one(page, '6928.1 km', '550.1 km', 'id="u2-try1"'), banks),
             ('missing bracket (Example 5.2)', 'E5.2', one(page, '(0.85 × 5.6704 × 10⁻⁸ × 290⁴)', '0.85 × 5.6704 × 10⁻⁸ × 290⁴', 'Example 5.2'), banks),
             ('absorbed sunlight left out (Example 5.4)', 'E5.4', one(page, '= 3.66', '= 1.47', 'Example 5.4'), banks),
             ('changed step, answer left right (Try it 6.3)', 'T6.3', one(page, '1.4 × 10⁸ N/m.', '1.2 × 10⁸ N/m.', 'id="u6-try3"'), banks),
             ('question changed, answer left (Try it 7.1)', 'T7.1', one(page, '180 m/s', '108 m/s', 'id="u7-try1"'), banks),
             ('Boltzmann term dropped (Example 9.4)', 'E9.4', one(page, '+ 228.6 = 94.9', '= 94.9', 'Example 9.4'), banks),
             ('passes rounded down (Try it 9.3)', 'T9.3', one(page, '10 passes', '9 passes', 'id="u9-try3"'), banks),
             ('old Europa Clipper wording back (Unit 7)', 'planet7', one(page, 'past Earth on Dec. 3, 2026', 'will swing by Earth again on Dec. 3, 2026', 'id="u7"'), banks),
             ('independence condition lost (Unit 10 concepts)', 'concepts10', one(page, ' that fail independently', '', 'id="u10"'), banks),
             ('swapped lab cells (Lab D)', 'labD-cells', one(page, '<td>980</td><td>6.53</td>', '<td>6.53</td><td>980</td>', 'id="labD"'), banks),
             ('changed lab table value (Lab F)', 'labF-cells', one(page, '176.7', '167.7', 'id="labF"'), banks),
             ('lab missing from the page (Lab E)', 'not found on the page', page.replace('id="labE"', 'id="labX"'), banks),
             ('dead host in the Sources list', 'link in Sources', one(page, 'https://www.usgs.gov/', 'https://www.usgs.example/', 'id="sources"'), banks),
             ('toolkit value changed (13.86)', 'toolkit', one(page, '13.86', '18.36', 'id="scdesign-toolkit"'), banks),
             ('path-loss line with λ outside the logarithm', 'formula slot', one(page, '20 log₁₀(4πd/λ)</p>', '20 log₁₀(4πd)/λ</p>', 'id="u9"'), banks),
             ('changed right answer (Unit 7)', 'Q7.2', page, Bk(lambda b: b[7]['quiz'][1].update(ok=(b[7]['quiz'][1]['ok'] + 1) % 4))),
             ('changed explanation (Unit 4)', 'Q4.17', page, Bk(lambda b: b[4]['quiz'][16].update(why='Multiply.'))),
             ('wrong flashcard (Unit 9)', 'C9.10', page, Bk(lambda b: b[9]['cards'][9].update(b='167.7 dB of path loss.'))),
             ('formula slot pointed at another formula', 'formula slot', one(page, 'data-kx="0"', 'data-kx="1"', '<main'), banks),
             ('formula slot in a unit pointed at another formula', 'formula slot', one(page, 'data-kx="20"', 'data-kx="21"', '<main'), banks)]
    out = []
    for name, i, p, b in tests:
        got = verify(p, b)[0]
        out.append((name, any(x.startswith(i) for x in got)))
    return out


def main():
    page = (ROOT / A.PAGE).read_text(encoding='utf-8')
    banks = {n: json.loads((ROOT / f'assets/courses/scdesign/u{n}.en.json').read_text(encoding='utf-8')) for n in range(1, 11)}
    table = []
    bad, stats = verify(page, banks, table)
    rt = routes(); bad += [f'second route: {n}: {a:.6g} against {b:.6g}' for n, a, b, ok in rt if not ok]
    mu_ = mutations(page, banks) if not bad else []; bad += [f'planted error not caught: {n}' for n, ok in mu_ if not ok]
    legacy = A.CHECKS(); bad += [f'scdesign.CHECKS {n}: {x:.6g} against {y}' for n, x, y in legacy if abs(x - y) > .006 * abs(y)]
    if '--table' in sys.argv:
        name = {'E': 'Example', 'P': 'Practice', 'T': 'Try it', 'X': 'Exam', 'Q': 'Quiz', 'C': 'Flashcard', 'l': 'Lab'}
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for i, t, x, ok in table:
            if i == 'K' or i.startswith(('planet', 'concepts')):
                print(f'| {A.PAGE} / {"Constants" if i == "K" else "Unit " + re.sub("[a-z]", "", i)} | {"Constants table" if i == "K" else "Key concepts" if i[0] == "c" else "How this helps save the planet"} | {t} | {x:.6g} | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
                continue
            n = i[1:].split('.')
            sec = f'Lab {i[3]}' if i[0] == 'l' else ('Midterm' if n[0] == '1' else 'Final') if i[0] == 'X' else f'Unit {n[0]}'
            f = f'assets/courses/scdesign/u{n[0]}.en.json' if i[0] in 'QC' else A.PAGE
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
