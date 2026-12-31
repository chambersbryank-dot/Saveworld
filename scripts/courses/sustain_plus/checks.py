"""Item-bound verification of Sustainable Aviation (AERO 470), English. Run after build.py; exits 1 on any failure.

    python3 scripts/courses/sustain_plus/checks.py            check the source, the built page and the ten banks
    python3 scripts/courses/sustain_plus/checks.py --table    also print the six-column verification table (VERIFICATION.md)

Nothing here uses the functions in sustain.CHECKS(). Every number is recomputed below and tied to one item by its ID:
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
import sustain as A  # noqa: E402
from sustain_plus.units_1_5 import U as UA  # noqa: E402
from sustain_plus.units_6_10 import U as UB  # noqa: E402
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
G0, EF, GAL, JET, H2, RHO = 9.80665, 9.75, 3.785411784, 43., 120., 70.8
WATER = 18.015 / 2.016   # kg of water from 1 kg of hydrogen, from the molar masses
burn = lambda km, v, c, ld: 1 - exp(-km * 1e3 * c / 3600 / (v * ld))  # noqa: E731
cdi = lambda cl, e, ar: cl * cl / (pi * e * ar)  # noqa: E731
jet = lambda v0, ve: 2 * v0 / (v0 + ve)  # noqa: E731  propulsive efficiency
fly = lambda wh, eta, ld, share: wh * 3600 * eta / G0 * ld * share / 1e3  # noqa: E731  electric range, km
db = lambda x: 10 * log10(x)  # noqa: E731
total = lambda *s_: db(sum(10 ** (x / 10) for x in s_))  # noqa: E731
far = lambda a, b: 2 * db(b / a)  # noqa: E731
grow = lambda g, n: exp(n * log(1 + g))  # noqa: E731
left = lambda *cuts: exp(sum(log(1 - x) for x in cuts))  # noqa: E731  what remains after each saving
twice = lambda g: log(2) / log(1 + g)  # noqa: E731
pc = lambda x: 100 * x  # noqa: E731

# ---------------------------------------------------------------- ledger: examples
v = G('E1.1')[0]; L('E1.1', (v * EF, '48,750 kg'[:6]), (v * EF / 1e3, '(48.75')); L('E1.2', (21.5 * .45359237, '9.75')); L('E1.3', (G('E1.3')[0] * GAL, '= 18,927'), (5000 * GAL, '18,927'))
d, f = G('E1.4')[:2]; L('E1.4', (GAL * d, '= 3.043'), (f / GAL / d, '= 3.20'), (f / GAL / d, '3.20'), (.862 * 44 / 12, 'of 3.16')); e, a, b = G('E1.5'); L('E1.5', (e * a / 1e3, '= 14.6'), (e * (a + b) / 1e3, '= 17.8'), (e * a / 1e3, '14.6'), (e * (a + b) / 1e3, 'and 17.8'))
g_, n, d = G('E2.1'); L('E2.1', (g_ * GAL / n / d, '0.0526')); L('E2.2', (g_ * EF / n / d, '0.135'), (g_ * EF / n / d * 1e3, '(135')); a = G('E2.3')[0]; L('E2.3', (48750 * (1 - a / 100), '36,563'))
s_, m, d, a, b = G('E2.4'); L('E2.4', (m / (s_ * a / 100 * d), '= 0.135'), (m / (s_ * b / 100 * d), '= 0.1625'), (a / b, '= 1.20'), (m / (s_ * a / 100 * d) * 1e3, '135'), (m / (s_ * b / 100 * d) * 1e3, '162.5'), (pc(a / b - 1), '162.5 g: 20')); vol, h, pk = 18927., 34.4, 360000.; L('E2.5', (vol * h / pk, '= 1.81'), (vol * h / pk, '1.81'))
a, b = G('E2.6'); L('E2.6', ((1 - a / 100) * (1 + b / 100), '= 1.05'), (pc((1 - a / 100) * (1 + b / 100) - 1), 'by 5'))
R, V, c, ld = G('E3.1'); L('E3.1', (R * 1e3 * c / 3600 / V / ld, '= 0.1279'), (burn(R, V, c, ld), '0.120')); L('E3.2', (burn(R, V, c, G('E3.2')[0]), '0.103'), (pc(1 - burn(R, V, c, 20) / burn(R, V, c, 17)), '0.103: 14.2')); L('E3.3', (cdi(*G('E3.3')), '0.0104'))
d0, e, cl, a, b = G('E3.4'); w1, w2 = (cl / (d0 + cdi(cl, e, x)) for x in (a, b)); L('E3.4', (d0 + cdi(cl, e, a), '= 0.0284'), (d0 + cdi(cl, e, b), '= 0.0258'), (w1, '= 17.6'), (w2, '= 19.4'), (w1, '17.6'), (w2, 'and 19.4'), (pc(w2 / w1 - 1), 'about 10'))
o, n = burn(R, V, c, 17), burn(R, V, c, 20); L('E3.5', (o, 'fuel: 0.1200'), (n, 'fuel: 0.1030'), (n * 1.04, '= 0.1071'), (1 - n * 1.04 / o, '= 0.108'), (pc(1 - n * 1.04 / o), '10.8'), (pc(1 - n / o), 'of 14.2'))
L('E4.1', (jet(*G('E4.1')), '0.730')); L('E4.2', (jet(230, G('E4.2')[0]), '0.868')); a, ve = G('E4.3'); L('E4.3', (a * jet(230, ve), '0.434')); T_, V, eta, h = G('E4.4'); P_ = T_ * V / 1e3; L('E4.4', (P_, '= 9.2'), (P_ / eta, '= 21.2'), (P_ / eta / h, '= 0.493'), (P_ / eta / h, '0.493'), (P_ / eta / h * 3.6, 'about 1.8'))
T_, V, a, b = G('E4.5'); L('E4.5', (T_ * 1e3 / (a - V), '= 235'), (T_ * 1e3 / (b - V), '= 571'), (T_ * 1e3 / (a - V), '235'), (T_ * 1e3 / (b - V), 'and 571'), ((a - V) / (b - V), 'moves 2.4'))
a, b = G('E5.1'); L('E5.1', (a * b / 100, '25')); a, b = G('E5.2'); L('E5.2', (a * 1e9 * EF * b / 100 / 1e9, 'About 14.6')); L('E5.3', (G('E5.3')[0] * EF * .5, 'About 171')); a, _, b, _ = G('E5.4'); L('E5.4', (b * 1e3 / a, '= 122'), ((b * 1e3 / a) ** (1 / 7), '= 1.99'), (pc((b * 1e3 / a) ** (1 / 7) - 1), 'About 99'))
a, b = G('E5.5'); L('E5.5', (a / b, '= 0.286'), (pc(a / b), '28.6')); a, b, c = G('E5.6'); L('E5.6', (c * b / 100, '= 6.825'), (round(a / (c * b / 1e5), -1), '= 440'), (round(a / (c * b / 1e5), -1), 'About 440'))
L('E6.1', (1e15 * .5, '5 × 10¹⁴')); L('E6.2', (1e15 * (1 - .7), '3 × 10¹⁴')); L('E6.3', (3e14 * 15000, '4.5 × 10¹⁸')); L('E6.4', (WATER, 'makes 8.94'), (.138 * WATER, '= 1.23'), (.138 * WATER, '1.23')); q = 1 / (1 - .7); L('E6.5', (q, '= 3.333'), (q ** (1 / 3), '= 1.494'), (q ** (2 / 3), '= 2.23'), (q ** (1 / 3), 'About 1.5'), (q ** (2 / 3), 'and 2.2'))
a, b, c = G('E6.6')[:3]; L('E6.6', (a * b / 100, '= 150'), (a * b / 100 * c, '= 474'), (a * b / 100 * c, '474'))
a, b = G('E7.1'); L('E7.1', (a * 1e6 / 3600, '= 11,944'), (a * 1e6 / 3600 / b, '47.8')); t, x = G('E7.2'); L('E7.2', (a * 1e6 / 3600 / b * t / x, 'About 18.6')); L('E7.3', (fly(*G('E7.3')), 'About 330'))
m, b, V, ld, eta = G('E7.4'); P_ = m * G0 / ld * V / eta; h = b * 250 / P_; L('E7.4', (h, '= 1.02'), (h * 3.6 * V, 'About 330')); L('E7.5', (h - .5, '= 0.52'), ((h - .5) * 3.6 * V, 'About 168')); a, b = G('E7.6'); L('E7.6', (a / (b / 60), '= 400'), (a / (b / 60), '400'))
L('E8.1', (H2 / JET, '2.79')); L('E8.2', (RHO * H2 / 1e3, '8.50')); L('E8.3', (.8 * JET / (RHO * H2 / 1e3), 'About 4.05')); m = G('E8.4')[0]; h = m * JET / H2; L('E8.4', (h, '= 1792'), (h / RHO, '= 25.3'), (h, '1792'), (h / RHO, 'in 25.3'), (H2 / JET, 'weighs 2.8'), (m / 800, 'in 6.25'))
p, _, q = G('E8.5'); L('E8.5', (p * 86400 / 1e6, '= 43.2'), (p * 86.4 / q, '= 96.9'), (p * 86.4 / q, 'About 97'), (pc(p * 86.4 / q / h), '97 kg, 5.4')); a, b = G('E8.6'); L('E8.6', (a * b, '= 98,560'), (a * b / 1e3, 'About 98.6'))
L('E9.1', (total(80, 80), '83.0')); L('E9.2', (far(1, 2), '6.02')); t, _, m = (10, 1, .1); L('E9.3', (m * t * 60, '= 60'), (m * t * 60, '60'), (round(m * t * 60 * 3.16, -1), 'about 190')); a, b = G('E9.4'); L('E9.4', (10 ** (a / 10) + 10 ** (b / 10), '= 4.16 × 10⁸'), (total(a, b), '= 86.2'), (total(a, b), '86.2'))
l_, a, b = G('E9.5'); L('E9.5', (far(a, b), '= 18.1'), (l_ - far(a, b), '= 81.9'), (l_ - far(a, b), '81.9')); a, b, c = G('E9.6'); L('E9.6', (a * b * c, '= 8,760,000'), (round(a * b * c * 3.16 / 1e3, -2), 'About 27,700'))
L('E10.1', (grow(.03, 24), '2.03')); L('E10.2', (grow(.03, 24) * left(.25), '1.52')); L('E10.3', (grow(.03, 24) * left(.25, .5), '0.762'), (pc(grow(.03, 24) * left(.25, .5)), 'still 76')); q = 1 / left(.25, .5); L('E10.4', (q, '= 2.667'), (exp(log(q) / 24), '= 1.0417'), (pc(exp(log(q) / 24) - 1), 'About 4.2'))
a, n = G('E10.5')[:2]; L('E10.5', (a * n, '= 24,000'), (a * n / 2, '= 12,000'), (a * n, '24,000'), (a * n / 2, 'against 12,000')); a, _, b, p = G('E10.6'); L('E10.6', (a * p / 100, '= 510'), (b - a * p / 100, '= 110'), ((b - a * p / 100) / b, '= 0.177'), (b - a * p / 100, '110'), (pc((b - a * p / 100) / b), 'or 17.7'))
# ---------------------------------------------------------------- practice
L('P1.1', (G('P1.1')[0] * EF, '9750')); L('P1.2', (44 / 12, '= 3.67')); a, d, n = G('P2.1'); L('P2.1', (a * 1e3 / d / n, '162.5')); a, b = G('P2.2'); L('P2.2', (a / b, '0.9')); a, b = G('P2.3'); L('P2.3', (b * (1 - a / 100), '34,125'))
L('P3.1', (cdi(*G('P3.1')), '0.0078')); L('P3.2', (cdi(*G('P3.2')), '0.0049')); b, s_ = G('P3.3'); L('P3.3', (b * b / s_, '10.8')); L('P4.1', (jet(*G('P4.1')), '0.793')); a, b, c = G('P4.2'); L('P4.2', (c * jet(a, b), '0.365')); L('P4.3', (pc(1 - .365 / .434), '15.9'))
a, b = G('P5.1'); L('P5.1', (a * b / 100, '8')); L('P6.3', (pc(1 - 3 / 5), '40')); L('P7.1', (fly(*G('P7.1')), 'About 661')); L('P7.2', (G('P7.2')[0] * 3600, '9 × 10⁵')); L('P8.1', (G('P8.1')[0] * WATER, 'About 894')); L('P8.2', (.8 * JET, '= 34.4'))
L('P9.1', (total(*[70] * 10), '80')); L('P9.2', (far(1, 4), '12.0')); a, b = G('P9.3'); L('P9.3', (2 * a * b * 60, '120')); L('P10.1', (twice(.03), '23.4')); a, b = G('P10.3'); L('P10.3', (b - a, '24'))
# ---------------------------------------------------------------- Try it
a, f = G('T1.1'); L('T1.1', (a * 1e6 * f, '= 19,500,000'), (a * 1e3 * f, '19,500')); a, f, g_ = G('T1.2'); L('T1.2', (a / g_, '= 7926'), (round(a / g_ * f, -2), '= 77,300'), (a / g_ * f / 1e3, 'About 77.3')); L('T1.3', (.86 * 44 / 12, '= 3.15'), (.86 * 44 / 12, 'About 3.15')); a, b = G('T1.4'); L('T1.4', (a / b, '= 0.167'), (pc(a / b), 'About 17'))
n, d, v = G('T2.1'); L('T2.1', (n * d, '= 48,000'), (v / n / d, '= 0.0313'), (v / n / d, '0.0313'), (pc(v / n / d), 'or 3.13')); d, a, n, b, m = G('T2.2'); L('T2.2', (a * 1e3 / n / d, '= 100'), (b * 1e3 / m / d, '= 133'), (a * 1e3 / n / d, 'with 100'), (b * 1e3 / m / d, 'against 133'))
a, b = G('T2.3'); L('T2.3', ((1 - a / 100) * (1 + b / 100), '= 1.04'), (pc((1 - a / 100) * (1 + b / 100) - 1), 'by 4')); a, b = G('T2.4'); L('T2.4', (a / b, '= 0.882'), (1 - a / b, '= 0.118'), (pc(1 - a / b), 'about 12'))
a, s_, b = G('T3.1'); L('T3.1', (a * a / s_, '= 10.0'), (b * b / s_, '= 14.4'), (1 - (a / b) ** 2, '= 0.306'), (pc(1 - (a / b) ** 2), 'about 31')); R, V, c, ld = G('T3.2'); L('T3.2', (c / 3600, '= 1.528 × 10⁻⁴'), (R * 1e3 * c / 3600 / V / ld, '= 0.177'), (burn(R, V, c, ld), '= 0.162'), (burn(R, V, c, ld), '0.162'), (pc(burn(R, V, c, ld)), 'so 16.2'))
d0, e, ar, cl = G('T3.3'); x = cdi(cl, e, ar); L('T3.3', (x, '= 0.0113'), (d0 + x, '= 0.0313'), (cl / (d0 + x), '= 17.6'), (cl / (d0 + x), 'About 17.6')); a, b, x = G('T3.4'); o = 1 - exp(-x); n = 1 - exp(-x / (1 + a / 100)); L('T3.4', (o, '= 0.1131'), (n, '= 0.1080'), (n * (1 + b / 100), '= 0.1091'), (1 - n * (1 + b / 100) / o, '= 0.035'), (pc(1 - n * (1 + b / 100) / o), 'About 3.5'))
T_, V, m, h = G('T4.1'); L('T4.1', (T_ * V / 1e3, '= 6.0'), (m * h, '= 15.05'), (T_ * V / 1e3 / m / h, '= 0.399'), (T_ * V / 1e3 / m / h, '0.399'), (T_ * V / 10 / m / h, 'About 40')); a, b, c = G('T4.2'); L('T4.2', (a * b, '= 0.416'), (a * c, '= 0.447'), (pc(1 - b / c), 'About 7'))
V, eta = G('T4.3'); L('T4.3', (2 / eta - 1, '= 1.222'), (V * (2 / eta - 1), '= 281'), (V * (2 / eta - 1), '281'), (V * (2 / eta - 2), 'only 51')); a, b = G('T4.4'); L('T4.4', (a * b, '= 495'), (a * b + a, '= 540'), (a * b, '495'), (a * b + a, 'and 540'))
v, a, b, f = G('T5.1'); L('T5.1', (v * a * 1e4, '= 2,000,000'), (v * a * 1e2 * b * f, '= 12,675,000'), (round(v * a * b * f / 10, -2), 'About 12,700')); a, b, c = G('T5.2'); L('T5.2', (a * c / 1e4, '= 0.08'), (b * c / 1e4, '= 0.40'), (a * c / 100, '8'), (b * c / 100, 'against 40')); a, _, b = G('T5.3')[:3]; L('T5.3', (b / a, '= 4.9'), (sqrt(b / a), '= 2.21'), (b / a, '4.9'), (sqrt(b / a), 'about 2.2')); a, b = G('T5.4')[0], G('T5.4')[-1]; L('T5.4', (b / a, '= 8333'), (round(b / a, -2), 'About 8300'))
L('T6.1', (2e15 * (1 - .6), '= 8.0 × 10¹⁴'), (8e14 * 8000, '= 6.4 × 10¹⁸'), (2e15 * .4, '8.0 × 10¹⁴'), (2e15 * .4 * 8000, 'and 6.4 × 10¹⁸')); L('T6.2', (2 ** (1 / 3), '= 1.26'), (pc(2 ** (1 / 3) - 1), 'About 26')); a, b, c = G('T6.3'); L('T6.3', (a * b / 1e4, '= 0.096'), (a * b * c / 1e6, '= 0.00144'), (a * b / 100, '9.6'), (a * b * c / 1e4, 'only 0.14')); a, b = G('T6.4')[:2]; L('T6.4', (a * b, '= 632'), (a * b, '632'))
m, b, wh, eta, ld = G('T7.1'); L('T7.1', (wh * 3600, '= 720,000'), (b / m, '= 0.2167'), (fly(wh, eta, ld, b / m), 'About 178')); V, m, ld, eta = G('T7.2'); L('T7.2', (m * G0 / ld, '= 420'), (round(m * G0 / ld * V / eta * 100, -3), '= 21,000'), (m * G0 / ld * V / eta * 100 / 1e3, 'About 21'))
a, t, p, wh = G('T7.3'); L('T7.3', (p * a / 100, '= 2.0'), (p * a / 100 * 1e6 * t / 60, '= 666,667'), (p * a * 1e4 * t / 60 / wh, '= 2667'), (round(p * a * 1e4 * t / 60 / wh, -2), 'About 2700')); a, g_, l_, m, f = G('T7.4')[:5]; L('T7.4', (a / (1 - l_ / 100), '= 326'), (a / (1 - l_ / 100) * g_, '= 114'), (m * f, '= 316'), (a / (1 - l_ / 100) * g_, 'About 114'), (m * f, 'against 316'))
m = G('T8.1')[0]; L('T8.1', (m * JET, '= 51,600'), (m * JET / H2, '= 430'), (m * JET / H2 / RHO, '= 6.07'), (m * JET / H2, '430'), (m * JET / H2 / RHO, 'in 6.07'), (m / 800, 'only 1.5')); a, b = G('T8.2'); L('T8.2', (a / (a + b), '= 0.40'), (a / (a + b), '0.40')); r = (G('T8.3')[0] * 3 / 4 / pi) ** (1 / 3); L('T8.3', (r ** 3, '= 1.552'), (r, '= 1.1577'), (4 * pi * r * r, '= 16.8'), (r, 'Radius 1.16'), (4 * pi * r * r, 'and 16.8'))
a, m, j_, f = G('T8.4'); L('T8.4', (a * m, '= 4300'), (j_ * f, '= 3792'), (a * m, '4300'), (j_ * f, 'against 3792'))
n, _, q, t = G('T9.1'); L('T9.1', (q * t * 60, '= 60'), (n / 2 * q * t * 60, '= 7500'), (n / 2 * q * t * 60, '7500'), (n / 2 * q * t * 60 * 3.16 / 1e3, 'about 23.7')); l_, a, b = G('T9.2'); L('T9.2', (far(a, b), '= 14.0'), (l_ - far(a, b), '= 78.0'), (l_ - far(a, b), '78.0')); a = G('T9.3')[0]; L('T9.3', (db(4), '= 6.02'), (a - db(4), '= 85.0'), (a - db(4), '85.0'))
t, m, n, y = G('T9.4'); L('T9.4', (m * t / 60, '= 120'), (m * t / 60 * n * y, '= 8,760,000'), (round(m * t / 60 * n * y * 3.16 / 1e3, -2), 'About 27,700'))
g_, n, f = G('T10.1')[:3]; q = (1 + g_ / 100) * (1 - f / 100); L('T10.1', (q, '= 1.0096'), (q ** n, '= 1.258'), (pc(q ** n - 1), 'about 26')); a, b, c = G('T10.2'); x = left(a / 100, b / 100, c / 100); L('T10.2', (x, '= 0.354'), (pc(x), '35.4'), (pc(1 - x), 'cuts 64.6'), (a + b + c, 'give 83')); a, b, c = G('T10.3'); L('T10.3', (a * b * 1e6, '= 1,200,000,000'), (a * b * 1e6 / (c * 1e9), '= 0.012'), (a * b / 1e3, '1.2'), (a * b * 1e6 / (c * 1e9) * 100, 'or 1.2'))
a, n, _, h = G('T10.4')[:4]; L('T10.4', (a * n / 2, '= 12,000'), (a * h + a * h / 2, '= 18,000'), (a * n / 2, '12,000'), (a * h * 1.5, 'against 18,000'))
# ---------------------------------------------------------------- exams
L('X1.1', (G('X1.1')[0] * EF, '19,500')); a, n, d = G('X1.2'); L('X1.2', (a * 1e3 / n / d, '130')); L('X1.3', (burn(*G('X1.3')), '0.135')); L('X1.4', (jet(*G('X1.4')), '0.833')); a, b = G('X1.5'); L('X1.5', (a * b / 100, '28'))
L('X2.1', (1e15 * (1 - .6), '4 × 10¹⁴')); L('X2.2', (fly(*G('X2.2')), 'About 396')); L('X2.3', (G('X2.3')[0] / (RHO * H2 / 1e3), '118')); L('X2.4', (total(75, 75, 75), '79.8')); L('X2.5', (grow(.02, 24), '1.61')); L('X2.6', (grow(.02, 24) * left(.25, .5), '0.603'))
# ---------------------------------------------------------------- quiz: value of the right answer, by unit and question number
SPECIAL = {(1, 6): ('44/12', 44 / 12), (3, 2): ('halves it', .5)}
qz = lambda i: G('Q' + i)  # noqa: E731
_t = lambda i, f: f(*qz(i))  # noqa: E731
QZ = {1: {2: _t('1.2', lambda a, b: a * b), 4: _t('1.4', lambda a, b: a / b), 6: 44 / 12, 8: GAL, 9: _t('1.9', lambda a, b: a * b), 12: round(_t('1.12', lambda a, b, *_: a * b), -2), 13: sum(qz('1.13')[:2]), 15: _t('1.15', lambda a, b: a * b / 1e3), 16: 1000, 17: _t('1.17', lambda a, b: pc(b / a - 1))},
      2: {1: _t('2.1', lambda a, b: a * b), 3: _t('2.3', lambda a, b: b / a), 4: _t('2.4', lambda a, b: a * 1e3 / b), 6: _t('2.6', lambda a, b: a * (1 - b / 100)), 9: _t('2.9', lambda a: (1 - a / 100) * 2), 12: _t('2.12', lambda v, n, f, g_: v / n / g_ * f * 1e3), 15: _t('2.15', lambda a, b: pc(1 - b / a)), 17: _t('2.17', lambda v, n, d: v / n / d), 20: _t('2.20', lambda a, b: a * b / 1e3)},
      3: {3: _t('3.3', lambda b, s_: b * b / s_), 5: _t('3.5', lambda a, b: b / a), 6: 1 - exp(-.1), 10: _t('3.10', lambda a, b: pc(1 - a / b)), 11: _t('3.11', lambda a, b: a / b), 12: pc(1 - (1 - exp(-.009)) / (1 - exp(-.01))), 13: _t('3.13', lambda a, b: pc(1 - (1 + a / 100) * (1 - b / 100))), 17: .0104 * 9 / 18},
      4: {2: _t('4.2', lambda a, b: a * b), 3: jet(*qz('4.3')[:2]), 5: qz('4.5')[0], 7: _t('4.7', lambda a, b: pc(1 - a / b)), 10: _t('4.10', lambda a, b: a * b / 1e3), 11: _t('4.11', lambda a, b: a * b), 18: _t('4.18', lambda a, b: a * 1e3 / b), 20: jet(1, 1)},
      5: {3: _t('5.3', lambda a, b: a * b / 100), 10: _t('5.10', lambda a, b, c: a * b / 100 * c), 13: _t('5.13', lambda a, b: pc(a / b)), 14: round(3000 / qz('5.14')[0], -1), 17: _t('5.17', lambda a, b: pc(1 - a * b / 1e4)), 19: _t('5.19', lambda a, b, _: a / b * 1e3)},
      6: {6: 1e15 * .4, 11: _t('6.11', lambda a, b: a * b), 14: (1 / .3) ** (1 / 3), 20: .138 * WATER},
      7: {1: round(JET * 1e6 / 3600, -2), 2: qz('7.2')[0] * 3600, 5: 48 * .35 / .9, 9: _t('7.9', lambda a, b: a / b), 10: _t('7.10', lambda a, b: a * b), 12: _t('7.12', lambda a, b: b / a), 13: _t('7.13', lambda a, b: pc(b / a - 1)), 16: _t('7.16', lambda a, b: a * 1e3 / b), 20: qz('7.20')[0] / .5},
      8: {1: H2 / JET, 3: 20 - 273.15, 5: WATER, 7: _t('8.7', lambda a, b: a / b), 8: _t('8.8', lambda a, b: a / b), 13: _t('8.13', lambda a, b: a / (a + b)), 15: _t('8.15', lambda a, b: a * b)},
      9: {1: total(70, 70), 2: total(*[60] * 10), 3: far(100, 200), 10: _t('9.10', lambda a, b: a * 60 * b), 17: total(80, 60), 18: _t('9.18', lambda a, b: a * b)},
      10: {2: grow(.04, 10), 3: pc(1 - left(.2, .5)), 9: twice(.03), 16: 2 * left(.3, .4), 18: _t('10.18', lambda a, b: b - a)}}
QZ[3][2] = .5
QZ = {n: {j: float(x) for j, x in d.items()} for n, d in QZ.items()}
COARSE = {}
# words, a source's own figure (read on the source page, see VERIFICATION.md), or a number that is part of a name
NO_VALUE = {'P1.3', 'P5.2', 'P10.4', 'Q1.5', 'Q2.7', 'Q5.4', 'Q5.6', 'Q5.7', 'Q6.3', 'Q7.7', 'Q10.6'}
QEXTRA = {'Q1.12': (12000 * 3.16, '= 37,920'), 'Q1.17': (EF / 8.31, '= 1.17'), 'Q1.9': (21.5 * .4536, '= 9.75'), 'Q3.6': (exp(-.1), '1 − 0.9048'), 'Q3.13': (1 - .86 * 1.04, '= 0.106'), 'Q5.14': (3000 / 24.5, '= 122'), 'Q6.14': ((1 / .3) ** (1 / 3), '= 1.49'), 'Q7.1': (JET * 1e6 / 3600, '= 11,944'), 'Q7.5': (48 * .35 / .9, '= 18.7'), 'Q8.2': (RHO * H2 / 1e3, '8.5'),
          'Q8.5': (WATER, '= 8.94'), 'Q8.8': (200 / RHO, '= 2.82'), 'Q9.1': (db(2), 'adds 3'), 'Q9.3': (far(1, 2), '= 6.02'), 'Q9.9': (10 ** 1, 'factor of 10'), 'Q9.17': (pc(10 ** -2), 'only 1'), 'Q10.9': (twice(.03), '= 23.4'), 'Q10.13': (2 * .5, '= 1')}
CARD = {(1, 'EIA factor for jet fuel'): (21.5, '(21.50'), (1, 'CO₂ over carbon'): (44 / 12, '= 3.67'), (1, 'US gallon'): (GAL, '3.785'), (1, '5000 gallons of jet fuel'): (5000 * EF, '48,750'), (1, 'Pounds to kilograms'): (.45359237, '0.4536'), (2, '135 g per passenger-km over 2000 km'): (.135 * 2000, '270'), (2, 'Efficiency up 25%, traffic up 40%'): (.75 * 1.4, '= 1.05'),
        (3, 'Fuel saved on a 3000 km cruise at 230 m/s, with c = 0.6 per hour, when L/D rises from 17 to 20'): (pc(1 - burn(3000, 230, .6, 20) / burn(3000, 230, .6, 17)), 'About 14'), (4, 'η_p at 230 m/s with 300 m/s exhaust'): (jet(230, 300), '0.868'), (4, 'η_p at 230 m/s with 400 m/s exhaust'): (jet(230, 400), '0.730'), (5, '50% blend with a 50% reduction'): (pc(.25), '25'), (6, 'Water from 1 kg of jet fuel'): (.138 * WATER, 'About 1.23'),
        (7, 'Wh to J'): (60 * 60, '3600'), (7, 'Specific energy of jet fuel'): (JET * 1e6 / 3600, 'or 11,944'), (7, 'A battery with 250 Wh/kg, in MJ/kg'): (250 * 3600 / 1e6, '0.9'), (8, 'Hydrogen per kilogram'): (H2 / JET, 'MJ, 2.8'), (8, 'Liquid hydrogen per liter'): (RHO * H2 / 1e3, 'About 8.5'), (8, 'Temperature of liquid hydrogen'): (20 - 273.15, 'About −253'), (8, 'Water from hydrogen'): (WATER, '8.94'), (8, '5000 kg of jet fuel as hydrogen'): (5000 * JET / H2 / RHO, 'in 25.3'),
        (9, 'Two equal sources'): (db(2), '+3'), (9, 'Ten equal sources'): (db(10), '+10'), (9, 'Doubling the distance'): (-far(1, 2), '−6'), (9, '80 dB with 80 dB'): (total(80, 80), '83'), (9, '85 dB with 80 dB'): (total(85, 80), '86.2'), (10, '3% growth for 24 years'): (grow(.03, 24), '2.03'), (10, 'Growth that exactly cancels 25% efficiency and 50% SAF savings in 24 years'): (pc(exp(-log(left(.25, .5)) / 24) - 1), 'About 4.2')}
KXTK = {'v=27': '27 km/h × (1000 m / 1 km) × (1 h / 3600 s) = 7.5 m/s', 'y\\propto': 'y ∝ xⁿ ⇒ y₂/y₁ = (x₂/x₁)ⁿ', '\\begin{gathered}\\ln(ab)': 'ln(ab) = ln a + ln b, ln aʳ = r ln a (a > 0, b > 0), e^(ln x) = x (x > 0)'}   # toolkit formulas and the text line under each
TOOLKIT = {'7.5 m/s': 27 / 3.6, '25 m/s': 90 / 3.6, '3.0 m²': 2.5 * 1.2, '13.86': 20 * log(2), '0.536': log(5) / 3, '= 23.4': twice(.03), '= 3.01': db(2), 'about 3 dB': db(2)}

# ---------------------------------------------------------------- lab tables and sample calculations, every cell
NUM = lambda x, d: f'{x:,.{d}f}'  # noqa: E731
_c = lambda x: NUM(x, 0) if x > 9999 else f'{x:.0f}'  # noqa: E731
LAB = {
    'labA': [[_c(x), _c(x * EF)] for x in (1000, 5000, 20000)],
    'labB': [[str(x), NUM(burn(3000, 230, .6, x), 3)] for x in (15, 17, 20)],
    'labC': [[str(x), NUM(jet(230, x), 3), NUM(jet(230, x) / 2, 3)] for x in (400, 350, 300)],
    'labD': [[f'{x}%', f'{x / 2:.0f}%', f'{1000 * EF * x / 200:.1f}'] for x in (10, 30, 50)],
    'labE': [[str(x), NUM(fly(x, .8, 15, .3), 0)] for x in (250, 400, 500)],
    'labF': [['Growth only', NUM(grow(.03, 24), 2)], ['+ efficiency', NUM(grow(.03, 24) * left(.25), 2)], ['+ SAF', NUM(grow(.03, 24) * left(.25, .5), 3)]]}
L('labA', (5000 * EF, '= 48,750'), (20000 * EF, '= 195,000')); L('labB', (burn(3000, 230, .6, 15), '= 0.135'), (burn(3000, 230, .6, 20), '= 0.103')); L('labC', (jet(230, 350), '= 0.793'), (jet(230, 350) / 2, '= 0.397')); L('labD', (pc(.3 * .5), '= 15'), (1000 * EF * .25, '= 2437.5')); L('labE', (fly(400, .8, 15, .3), '= 529')); L('labF', (grow(.03, 24), '= 2.033'), (grow(.03, 24) * left(.25, .5), '= 0.762'))
L('concepts7', (JET * 1e6 / 3600, '(11,944')); L('concepts8', (H2 / JET, 'MJ/kg, 2.8'), (RHO * H2 / 1e3, 'about 8.5'), (.8 * JET, 'about 34.4'), (WATER, 'about 8.9')); L('concepts9', (db(2), 'are 3'), (far(1, 2), 'about 6')); L('concepts10', (twice(.03), 'about 23'))
L('K', (G0, 'g = 9.80665'), (21.5 * .45359237, '9.75'), (JET, '43'), (H2, '120'), (RHO, '70.8'), (GAL, '3.785411784'))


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
    """the same IDs, from sustain.py and the units files"""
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
ROUNDED = {'77,300', '651,100', '294,200', '330,000', '168,000', '178,000', '396,000', '27,700,000', '440'}
UNIT = r'(?<=[\d)⁰¹²³⁴⁵⁶⁷⁸⁹°])\s*(?:dollars|passenger-km|kWh|GJ|Mt|gal|MW|per kg|dBm|dB|bit/s|kbit/s|Mbit/s|MB|bits|minutes|messages|weeks|requirements|wheels|cables|ms|µs|Hz|h|m²|% |W/\(m²·K\)|W/\(m·K\)|W/\(m²·µm\)|m²·K/W|W/K|K/W|K/s|K/h|J/kg|K⁴|µm|kW/m²|ft/min|MJ/kg|J/kg|Wh/kg|m⁻¹|MJ|N/m²|rad/s|kg/\(m·s\)|kg/m³|kg/s|m³/s²|m²/s²|m²/s|m/s²|km²/s²|km/s|m/s|s⁻¹|N·m·s|N·m|dB·Hz|dBW|dBi|dB|Wh/kg|Wh|W·min|W/m²|MPa|Mb/s|Mb|Hz|Ah|V|kg|kW|kPa|MN|km/h|days|day|min|orbits a day|orbits|AU|years|tonnes|Pa|kN|N/m|N per rotor|N|mm|m²|m³|km|m|times|W|rad|K|°C|°|flops|ppm|steps|h|s|per degree|per radian|kJ|J|L|g|t)(?=$|[\s,.;:)]).*$'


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
            if ub and ub[0].rstrip(',.)') in ('MW', 'MJ', 'GJ') and abs(a / b) > 5e5:
                a /= 1e6
            if ub and ub[0].rstrip(',.)') == 't' and abs(a / b) > 5e5:   # grams worked out, tonnes printed
                a /= 1e6
            if ub and ub[0].rstrip(',.)') == 'mm' and abs(a / b) < 2e-3:   # metres worked out, millimetres printed
                a *= 1e3
            sf = 3 if 'to three figures' in seg_all else 4 if 'to four figures' in seg_all else 0
            num = re.search(r'[\d,]*\.?\d+', eb)[0]; e10 = re.search(r'10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)$', eb)
            tol = .5000001 * 10 ** -(len(num.split('.')[1]) if '.' in num else 0) * (10. ** int(e10[1].translate(SUP)) if e10 else 1)
            if num in ROUNDED:   # printed to fewer figures on purpose: half of the last figure that is not a zero
                tol = .5000001 * 10 ** (len(num.replace(',', '')) - len(num.replace(',', '').rstrip('0')))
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
    w = 1.
    for _ in range(300000):                                                                        # Example 3.1: 10 m at a time, burning fuel in proportion to the drag
        w -= w / 17 * (.6 / 3600) * (10 / 230)
    same('Example 3.1: the cruise flown in 10 m steps, share of weight burned', 1 - w, burn(3000, 230, .6, 17), 1e-6)
    same('Example 4.1: useful power over the kinetic energy given to the air', 230 * (400 - 230) / ((400 ** 2 - 230 ** 2) / 2), jet(230, 400), 1e-12)
    x = t = 0.; e = 1200 * 250 * 3600.
    while e > 0:                                                                                   # Example 7.3: the battery emptied second by second
        e -= 4000 * G0 / 15 * 90 / .8; x += 90; t += 1
    same('Example 7.3: the battery emptied one second at a time, km', x / 1e3, fly(250, .8, 15, .3), 5e-4); same('Example 7.4: hours in the air', t / 3600, 1.02, 3e-3)
    same('Example 1.4: CO₂ per gallon from 86% carbon and 0.804 kg/L, against EIA’s factor, kg', GAL * .804 * .86 * 44.009 / 12.011, EF, .02)
    same('Practice 1.2: CO₂ over carbon from the atomic masses', (12.011 + 2 * 15.999) / 12.011, 44 / 12, 1e-3)
    n_ = 200000; p = q = 0.
    for k in range(n_):                                                                            # Example 9.1: two notes that do not keep step
        a, b = sin(2 * pi * 440 * k / n_), sin(2 * pi * 523 * k / n_ + 1); p += a * a; q += (a + b) ** 2
    same('Example 9.1: two unrelated notes added point by point, dB above one', db(q / p), total(80, 80) - 80, 1e-6)
    same('Example 9.5: the same sound power through spheres of 100 m and 800 m, dB', db((4 * pi * 800 ** 2) / (4 * pi * 100 ** 2)), far(100, 800), 1e-12)
    lo, hi = 0., 60.
    for _ in range(80):
        m_ = (lo + hi) / 2; lo, hi = (m_, hi) if 1.03 ** m_ < 2 else (lo, m_)
    same('Practice 10.1: doubling time found by halving, years', lo, twice(.03), 1e-9)
    lo, hi = 0., 1.
    for _ in range(80):
        m_ = (lo + hi) / 2; y = .75 * .5
        for _ in range(24):
            y *= 1 + m_
        lo, hi = (m_, hi) if y < 1 else (lo, m_)
    same('Example 10.4: the growth rate that keeps emissions level, year by year, %', pc(lo), 4.17, 1e-3)
    lo, hi = 0., 5.
    for _ in range(80):
        m_ = (lo + hi) / 2; y = 24.5
        for _ in range(7):
            y *= 1 + m_
        lo, hi = (m_, hi) if y < 3000 else (lo, m_)
    same('Example 5.4: yearly growth from 24.5 million to 3 billion gallons in 7 steps, %', pc(lo), 98.7, 1e-3)
    N_ = 24000; line = lambda t_: 1000 * (1 - t_ / 24); late = lambda t_: 1000 if t_ < 12 else 1000 * (24 - t_) / 12  # noqa: E731
    same('Example 10.5 and Try it 10.4: area under the straight line, Mt', sum(line((k + .5) * 24 / N_) for k in range(N_)) * 24 / N_, 12000, 1e-9)
    same('Try it 10.4: area under the late cut, Mt', sum(late((k + .5) * 24 / N_) for k in range(N_)) * 24 / N_, 18000, 1e-9)
    r_ = 1.158; N_ = 20000
    same('Try it 8.3: the sphere sliced into 20,000 disks, m³', sum(pi * (r_ ** 2 - (-r_ + (k + .5) * 2 * r_ / N_) ** 2) for k in range(N_)) * 2 * r_ / N_, 6.5, 1e-3)
    same('Example 5.1: fuel mixed gallon by gallon, share of CO₂ left', (50 * 1 + 50 * .5) / 100, 1 - .25, 1e-12)
    return out


HOSTS = {'www.youtube.com', 'nptel.ac.in', 'ocw.mit.edu', 'openstax.org', 'doi.org', 'creativecommons.org', 'www.savingplanets.com', 'www.nasa.gov', 'www.eia.gov', 'afdc.energy.gov', 'www.epa.gov', 'www.easa.europa.eu', 'physics.nist.gov', 'www.osha.gov', 'phet.colorado.edu'}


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
    x = NOCITE(cut(page, 'id="sustain-toolkit"', '<!-- OCW:START -->'))                              # toolkit: each panel's numbers, computed here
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
        bad += [f'subscript in {where}: {m_}' for m_ in re.findall(r'<sub>[^<]*/[^<]*</sub>', x) if m_ != '<sub>2/3</sub>']
    return bad, stats


def mutations(page, banks):
    """each planted error must be caught, and caught in the right item"""
    def one(s, a, b, start):
        i = s.index(start); j = s.index(a, i)
        return s[:j] + b + s[j + len(a):]
    Bk = lambda f: (lambda b: (f(b), b)[1])(copy.deepcopy(banks))  # noqa: E731
    tests = [('wrong total (Example 1.1)', 'E1.1', one(page, '48,750 kg (', '47,850 kg (', 'Example 1.1'), banks),
             ('lifecycle part left out (Example 1.5)', 'E1.5', one(page, '= 17.8 t', '= 14.6 t', 'Example 1.5'), banks),
             ('question changed, answer left (Try it 2.1)', 'T2.1', one(page, '60 passengers', '90 passengers', 'id="u2-try1"'), banks),
             ('sample-value label lost (Example 2.6)', 'E2.6', one(page, ' (sample values)', '', 'Example 2.6'), banks),
             ('changed step, answer left right (Example 3.4)', 'E3.4', one(page, '= 0.0258', '= 0.0285', 'Example 3.4'), banks),
             ('added weight forgotten (Example 3.5)', 'E3.5', one(page, '10.8% in place', '14.2% in place', 'Example 3.5'), banks),
             ('efficiency ratio upside down (Practice 4.3)', 'P4.3', one(page, '15.9%', '18.9%', 'id="u4"'), banks),
             ('X-66 pause lost (Unit 3 concepts)', 'concepts3', one(page, 'weighing a plan to pause it', 'about to fly it', 'id="u3"'), banks),
             ('blend limit condition lost (Unit 5 concepts)', 'concepts5', one(page, ', depending on feedstock and production pathway', '', 'id="u5"'), banks),
             ('power of ten wrong (Example 6.3)', 'E6.3', one(page, '4.5 × 10¹⁸', '4.5 × 10¹⁷', 'Example 6.3'), banks),
             ('no-reserve condition lost (Unit 7 concepts)', 'concepts7', one(page, ' in still air, with no reserve,', '', 'id="u7"'), banks),
             ('reserve not taken off (Example 7.5)', 'E7.5', one(page, 'About 168 km', 'About 330 km', 'Example 7.5'), banks),
             ('NOx from burning hydrogen lost (Unit 8 concepts)', 'concepts8', one(page, 'Burning it in air also makes some NOx.', '', 'id="u8"'), banks),
             ('mass and volume swapped (Example 8.4)', 'E8.4', one(page, '1792 kg in 25.3 m³', '253 kg in 17.92 m³', 'Example 8.4'), banks),
             ('levels added as plain numbers (Example 9.4)', 'E9.4', one(page, '= 86.2 dB', '= 165 dB', 'Example 9.4'), banks),
             ('doubling time as before (Unit 10 concepts)', 'concepts10', one(page, 'about 23 years', 'about 24 years', 'id="u10"'), banks),
             ('savings added in place of multiplied (Try it 10.2)', 'T10.2', one(page, 'so the plan cuts 64.6%', 'so the plan cuts 83%', 'id="u10-try2"'), banks),
             ('swapped lab cells (Lab C)', 'labC-cells', one(page, '<td>0.730</td><td>0.365</td>', '<td>0.365</td><td>0.730</td>', 'id="labC"'), banks),
             ('lab missing from the page (Lab E)', 'not found on the page', page.replace('id="labE"', 'id="labX"'), banks),
             ('dead host in the Sources list', 'link in Sources', one(page, 'https://www.eia.gov/', 'https://www.eia.example/', 'id="sources"'), banks),
             ('toolkit value changed (23.4)', 'toolkit', one(page, '= 23.4', '= 24.3', 'id="sustain-toolkit"'), banks),
             ('changed right answer (Unit 7)', 'Q7.1', page, Bk(lambda b: b[7]['quiz'][0].update(ok=(b[7]['quiz'][0]['ok'] + 1) % 4))),
             ('changed explanation (Unit 4)', 'Q4.17', page, Bk(lambda b: b[4]['quiz'][16].update(why='Water is wet.'))),
             ('wrong flashcard (Unit 9)', 'C9.1', page, Bk(lambda b: b[9]['cards'][0].update(b='n sources add n dB.'))),
             ('formula slot pointed at another formula', 'formula slot', one(page, 'data-kx="0"', 'data-kx="1"', '<main'), banks),
             ('formula slot in a unit pointed at another formula', 'formula slot', one(page, 'data-kx="20"', 'data-kx="21"', '<main'), banks)]
    out = []
    for name, i, p, b in tests:
        got = verify(p, b)[0]
        out.append((name, any(x.startswith(i) for x in got)))
    return out


def main():
    page = (ROOT / A.PAGE).read_text(encoding='utf-8')
    banks = {n: json.loads((ROOT / f'assets/courses/sustain/u{n}.en.json').read_text(encoding='utf-8')) for n in range(1, 11)}
    table = []
    bad, stats = verify(page, banks, table)
    rt = routes(); bad += [f'second route: {n}: {a:.6g} against {b:.6g}' for n, a, b, ok in rt if not ok]
    mu_ = mutations(page, banks) if not bad else []; bad += [f'planted error not caught: {n}' for n, ok in mu_ if not ok]
    legacy = A.CHECKS(); bad += [f'sustain.CHECKS {n}: {x:.6g} against {y}' for n, x, y in legacy if abs(x - y) > .006 * abs(y)]
    if '--table' in sys.argv:
        name = {'E': 'Example', 'P': 'Practice', 'T': 'Try it', 'X': 'Exam', 'Q': 'Quiz', 'C': 'Flashcard', 'l': 'Lab'}
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for i, t, x, ok in table:
            if i == 'K' or i.startswith(('planet', 'concepts', 'misc')):
                print(f'| {A.PAGE} / {"Constants" if i == "K" else "Unit " + re.sub("[a-z]", "", i)} | {"Constants table" if i == "K" else "Key concepts" if i[0] == "c" else "Common misconceptions" if i[0] == "m" else "How this helps save the planet"} | {t} | {x:.6g} | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
                continue
            n = i[1:].split('.')
            sec = f'Lab {i[3]}' if i[0] == 'l' else ('Midterm' if n[0] == '1' else 'Final') if i[0] == 'X' else f'Unit {n[0]}'
            f = f'assets/courses/sustain/u{n[0]}.en.json' if i[0] in 'QC' else A.PAGE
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
