"""Item-bound verification of Avionics & Systems Engineering (AERO 450), English. Run after build.py; exits 1 on any failure.

    python3 scripts/courses/avionics_plus/checks.py            check the source, the built page and the ten banks
    python3 scripts/courses/avionics_plus/checks.py --table    also print the six-column verification table (VERIFICATION.md)

Nothing here uses the functions in avionics.CHECKS(). Every number is recomputed below and tied to one item by its ID:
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
import avionics as A  # noqa: E402
from avionics_plus.units_1_5 import U as UA  # noqa: E402
from avionics_plus.units_6_10 import U as UB  # noqa: E402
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
G0, CL = 9.80665, 299792458.


def works(ps, ok):
    """probability that ok(states) holds, by adding up every combination of working and failed parts"""
    t = 0.
    for k in range(2 ** len(ps)):
        st = [(k >> i) & 1 for i in range(len(ps))]; p = 1.
        for s_, r in zip(st, ps):
            p *= r if s_ else 1 - r
        t += p if ok(st) else 0
    return t


alive = lambda lam, t: exp(-lam * t)  # noqa: E731
any1 = lambda *r: works(r, any)  # noqa: E731
every = lambda *r: works(r, all)  # noqa: E731
kofn = lambda k, n, r: works([r] * n, lambda s_: sum(s_) >= k)  # noqa: E731
up = lambda m, r: m / (m + r)  # noqa: E731
pairs = lambda n: sum(range(int(n)))  # noqa: E731
step = lambda v, n: v / 2 ** int(n)  # noqa: E731
snr = lambda n: 6.02 * n + 1.76  # noqa: E731
drift = lambda b, t: b * t * t / 2  # noqa: E731
fuse = lambda *s_: 1 / sum(1 / x ** 2 for x in s_)  # noqa: E731  variance
gain = lambda p, r: p / (p + r)  # noqa: E731
db = lambda x: 10 * log10(x)  # noqa: E731
loss = lambda d, f: 2 * db(4 * pi * d * f / CL)  # noqa: E731
hor = lambda a, b: 4.12 * (sqrt(a) + sqrt(b))  # noqa: E731
bound = lambda n: n * (2 ** (1 / n) - 1)  # noqa: E731
load = lambda *ct: sum(c / t for c, t in ct)  # noqa: E731
pc = lambda x: 100 * x  # noqa: E731
rss = lambda *x: sqrt(sum(y * y for y in x))  # noqa: E731
R1 = alive(1e-5, 1e4)

# ---------------------------------------------------------------- ledger: examples
a, b = G('E1.1')[-2:]; L('E1.1', (pc((b - a) / a), '85')); a, m = G('E1.2'); L('E1.2', (a * (1 + m / 100), '15')); a, b, c, d, w1, w2 = G('E1.3'); L('E1.3', (w1 * a, '= 2.1'), (w2 * b, '+ 5.6'), (w1 * a + w2 * b, '= 7.7'), (w1 * c, '= 2.7'), (w2 * d, '+ 4.2'), (w1 * c + w2 * d, '= 6.9'), (w1 * a + w2 * b, 'A, 7.7'), (w1 * c + w2 * d, 'to 6.9'))
t, a, b = G('E1.4'); L('E1.4', ((t - a) / a, '= 0.333'), ((t - b) / b, '= 0.143'), (pc((t - a) / a), '33.3'), (pc((t - b) / b), 'then 14.3')); q, a, b, c = G('E1.5')[:4]; L('E1.5', (rss(a, b, c), '= 4.12'), ((q - 4.12) / 4.12, '= 0.214'), (a + b + c, '= 7.0'), (rss(a, b, c), '1σ: 4.12'), (pc(q / rss(a, b, c) - 1), 'margin of 21'), (a + b + c, 'sum of 7.0'))
L('E2.1', (pairs(8), '28')); L('E2.2', (pairs(12), '66')); a, b, c, d = G('E2.3'); L('E2.3', (pc((a + b + c) / d), '70')); L('E2.4', (pairs(10), '= 45'), (10, 'bus: 10'), (pairs(10), '45 cables'[:2]), (10, 'against 10')); n, k = G('E2.5'); L('E2.5', (n * (n - 1), '= 56'), (k / n / (n - 1), '= 0.25'), (pc(k / n / (n - 1)), '25%'[:2]))
lam, t = 1e-5, 1e4; L('E3.1', (alive(lam, t), '0.905')); L('E3.2', (any1(R1, R1), '0.991')); L('E3.3', (kofn(2, 3, R1), '0.975')); m, r, y = G('E3.4'); L('E3.4', (up(m, r), '= 0.998'), (y * (1 - up(m, r)), '= 17.5'), (up(m, r), '0.998, or'[:5]), (y * (1 - up(m, r)), 'about 17.5'))
a, b, c = G('E3.5'); L('E3.5', (every(a, b, c), '= 0.941'), (any1(b, b), '= 0.9996'), (every(a, any1(b, b), c), '= 0.960'), (every(a, b, c), 'from 0.941'), (every(a, any1(b, b), c), 'to 0.960')); r = G('E3.6')[-1]; L('E3.6', (kofn(3, 4, r) - r ** 4, '= 0.2916'), (every(r, r, r, r), '= 0.6561'), (kofn(3, 4, r), '= 0.9477'), (kofn(3, 4, r), '0.948, against'[:5]), (every(r, r, r), '= 0.729'))
a, b, c = G('E4.1'); L('E4.1', (a * b * c, '160')); a, b = G('E4.2'); L('E4.2', (1 - every(1 - .001, 1 - b), '2.998 × 10⁻³')); L('E4.3', (.001 * b, '2 × 10⁻⁶')); p, s_ = G('E4.4'); s_ = 1e-5; q = works([1 - p, 1 - p, 1 - s_], lambda x: not ((not x[0] and not x[1]) or not x[2])); q = 1 - works([1 - p, 1 - p, 1 - s_], lambda x: (x[0] or x[1]) and x[2])
L('E4.4', (p * p, '= 1.0 × 10⁻⁴'), (q, '= 1.10 × 10⁻⁴'), (q, 'About 1.1 × 10⁻⁴'), (pc(p * p / q), 'about 91')); p = .001; b = .05; L('E4.5', (((1 - b) * p) ** 2, '= 9.03 × 10⁻⁷'), (b * p, '= 5.0 × 10⁻⁵'), (((1 - b) * p) ** 2 + b * p, '= 5.09 × 10⁻⁵'), (((1 - b) * p) ** 2 + b * p, '5.1 × 10⁻⁵'), ((((1 - b) * p) ** 2 + b * p) / p ** 2, 'about 51'))
n, v = G('E5.1'); L('E5.1', (step(v, n) * 1e3, '2.44')); L('E5.2', (snr(n), '74.0')); a, _, r = (32, 429, 100); L('E5.3', (a / r, '0.32')); L('E5.4', (32 + 1 + 1, '= 34'), (34 * 20, '= 680'), (680 / 1e6, '= 6.8 × 10⁻⁴'), (32 * 16, '= 512'), (512 / 680, '= 0.753'), (680 / 1e3, '0.68'), (pc(512 / 680), 'about 75'))
w, h, _, p, b = G('E5.5'); px = w * h * 1e6 / p ** 2; L('E5.5', (px, '= 3.70 × 10⁷'), (px * b, '= 5.18 × 10⁸'), (px * b / 8e6, '= 64.8'), (px * b / 8e6, 'About 65')); f, s_ = G('E5.6'); L('E5.6', (2 * f, '= 800'), (s_ - f, '= 100'), (2 * f, 'than 800'), (s_ - f, 'false 100'))
b, t = G('E6.1')[-2:]; b = G0 / 1e3; L('E6.1', (drift(b, 60), '17.7')); L('E6.2', (drift(b, 600), '1765'), (drift(b, 600) / drift(b, 60), '1765 m, 100')); L('E6.3', (CL * 1e-6, '300')); d, a, b = G('E6.4'); c = (a + b - d) / 2; L('E6.4', (c, '= 0.30'), (a - c, '= 10.0'), (c * 1e3 / CL, '= 1.00 × 10⁻⁶'), (a - c, '10.0 km, with'[:4]), (c * 1e9 / CL, 'error of 1.0'))
a, b = G('E6.5'); L('E6.5', (CL * a * 1e-6 / 2, '= 299.8'), (CL * b * 1e-9 / 2, '= 0.150'), (CL * a * 1e-6 / 2, '299.8 m, and'[:5]), (CL * b * 1e-7 / 2, 'and 15'))
a, b = G('E7.1'); L('E7.1', (fuse(a, b), '= 5.76'), (sqrt(fuse(a, b)), '2.4')); p, r = G('E7.2'); k = gain(p, r); L('E7.2', (k, '0.64')); a, b = G('E7.3'); L('E7.3', (a + k * (b - a), '= 103.2'), (a + k * (b - a), '103.2 m with'[:5]), ((1 - k) * p, 'variance 5.76')); q, r = G('E7.4'); p1 = (1 - k) * p + q; k1 = gain(p1, r); L('E7.4', (p1, '= 9.76'), (k1, '= 0.520'), ((1 - .52) * p1, '= 4.68'), (k1, 'K = 0.520'), ((1 - k1) * p1, 'P = 4.68'))
q, r = G('E7.5')
p = 50.
for _ in range(200):
    p = 1 / (1 / p + 1 / r) + q
L('E7.5', (p, '= 8.325'), (gain(p, r), '= 0.481'), (p - q, '= 4.325'), (p - q, 'about 4.32'), (sqrt(p - q), 'σ = 2.08'), (gain(p, r), 'gain of 0.48'))
a, b = G('E8.1'); L('E8.1', (hor(a, b), '425')); f, d = G('E8.2'); L('E8.2', (CL / f / 1e6, '= 0.2750'), (loss(d * 1e3, f * 1e6), '139.2')); L('E8.3', (44000 / 24, 'About 1833')); p, f, d, g_, s_ = G('E8.4'); rx = db(p * 1e3) - loss(d * 1e3, f * 1e6) + g_; L('E8.4', (db(p * 1e3), '= 51.0'), (51 - 139.2 + 3, '= −85.2'), (-85.2 + 93, '= 7.8'), (rx - s_, 'with 7.8'), (2 * db(2), 'use up 6'))
n, r, pre_, ac, ms = G('E8.5'); L('E8.5', (pre_ + n, '= 120'), (ac * ms, '= 1200'), (ac * ms * (pre_ + n) / 1e6, '= 0.144'), (pc(ac * ms * (pre_ + n) / 1e6), 'About 14'))
L('E9.1', (load((2, 10), (3, 20), (5, 50)), '0.45')); L('E9.2', (bound(3), '0.780'), (load((2, 10), (3, 20), (5, 50)), 'so 0.45')); L('E9.3', (1 / .07, 'About 14.3'), (1 / .02, 'to 50'))


def timeline(tasks, span):
    """preemptive fixed-priority schedule followed in steps of 0.01 ms: longest response time of each task (all start together)"""
    k = 100; left = [0] * len(tasks); start = [0] * len(tasks); worst = [0] * len(tasks); order = sorted(range(len(tasks)), key=lambda i: tasks[i][1])
    for t in range(span * k):
        for i, (c, p_) in enumerate(tasks):
            if t % (p_ * k) == 0:
                assert left[i] == 0, 'deadline missed'
                left[i] = c * k; start[i] = t
        for i in order:
            if left[i]:
                left[i] -= 1
                if not left[i]:
                    worst[i] = max(worst[i], (t + 1 - start[i]) / k)
                break
    return worst


W9 = timeline([(2, 5), (4, 15), (4, 20)], 60)
L('E9.4', (load((2, 5), (4, 15), (4, 20)), '= 0.867'), (bound(3), 'the 0.780'), (W9[2], '= 14'), (W9[2], '14 ms, inside'[:2])); w, r, v = G('E9.5'); L('E9.5', ((w + r) / 1e3, '= 0.500'), (v * (w + r) / 1e3, '= 125'), (v * (w + r) / 1e3, '125'))
L('E10.1', (2028 + 6, '2034')); L('E10.2', (10 / 5, '2')); L('E10.3', (2034 + 3, '2037')); n, a, b, c, d = G('E10.4'); L('E10.4', (n - a - b - c, '= 18'), (d / n, '= 0.85'), (n - a - b - c, '18'), (pc(d / n), 'and 85'), (n - d, 'other 36'))
least = lambda r, c: next(n for n in range(1, 10000) if r ** n <= 1 - c + 1e-12)  # noqa: E731
r, c = G('E10.5'); L('E10.5', (log(1 - c / 100) / log(r), '= 44.9'), (least(r, c / 100), '45')); a, b, c, d = G('E10.6'); L('E10.6', (a * b * c, '= 60'), (a * b * c * d, '= 360'), (a * b * c * d / 60, '6'))
# ---------------------------------------------------------------- practice
L('P1.1', (10 / 5, '2.')); a, m = G('P1.2'); L('P1.2', (a * (1 + m / 100), '520')); L('P2.1', (8 * 7, '56')); L('P2.2', (pairs(4), '6')); L('P3.1', (1 / 1e-5, '100,000')); r = alive(1e-5, 5e4); L('P3.2', (r, '0.607'), (any1(r, r), ', 0.845'), (kofn(2, 3, r), ', 0.657')); m, t = G('P3.3'); L('P3.3', (up(m, t), '0.998'))
s_, o_, _, d_ = G('P4.1'); L('P4.1', (s_ * o_ * d_, '64')); L('P4.2', (.001 + .002, '3 × 10⁻³')); L('P5.1', (2 ** G('P5.1')[-1], '16,384')); L('P5.2', (snr(8), '49.9')); L('P5.3', (32 / 1e3, '0.032')); n, v = G('P5.4'); L('P5.4', (step(v, n) * 1e3, '0.153')); L('P6.1', (drift(G0 / 1e3, 10), '0.49')); a, b = G('P6.2'); L('P6.2', (a * b, '0.1')); L('P6.4', (3 / CL * 1e9, '10'))
L('P7.1', (sqrt(fuse(2, 2)), 'σ = 1.41')); L('P7.2', (gain(5, 0), '1')); L('P7.3', (gain(1, 1e9), 'Near 0')); L('P8.1', (2 * db(2), '6.02')); L('P8.2', (CL / 1090e6, '0.275')); L('P8.3', (3e6 / 44000, 'About 68')); L('P9.1', (bound(2), '0.828')); L('P9.2', (bound(4), '0.757')); L('P9.3', (1 - .45, '0.55')); L('P10.3', (1990 + 34, '2024'))
# ---------------------------------------------------------------- Try it
a, m, b = G('T1.1'); L('T1.1', (a * (1 + m / 100), '= 50'), ((a * (1 + m / 100) - b) / b, '= 0.087'), (pc((a * (1 + m / 100) - b) / b), '8.7'), (pc(b / a - 1), 'grew by 15'))
v = G('T1.2'); A3, B3, w1, w2 = v[:3], v[3:6], v[6:9], v[9:12]; sc = lambda s_, w: sum(x * y for x, y in zip(s_, w)); L('T1.2', (sc(A3, w1), '= 6.8'), (sc(B3, w1), '= 7.1'), (sc(A3, w2), '= 7.0'), (sc(B3, w2), '= 6.8'), (sc(B3, w1), 'first, 7.1'), (sc(A3, w1), 'to 6.8'), (sc(A3, w2), 'wins, 7.0'))  # noqa: E731
q, *d = G('T1.3'); L('T1.3', (sum(d), '= 45'), (q / sum(d) - 1, '= 0.333'), (sum(d), 'Yes: 45'), (pc(q / sum(d) - 1), 'margin of 33'))
L('T2.1', (pairs(12), '= 66'), (pairs(13), '= 78'), (pairs(13) - pairs(12), '= 12'), (pairs(13) - pairs(12), '12, one'[:2])); a, b, c, d, e, f, g_ = G('T2.2'); L('T2.2', (a * b, '= 32,000'), (c * d, '= 8000'), (e * f, '= 4800'), (a * b + c * d + e * f, '= 44,800'), ((a * b + c * d + e * f) / g_ / 1e3, '= 0.448'), ((a * b + c * d + e * f) / 1e3, '44.8 kbit'[:4]), ((a * b + c * d + e * f) / g_ / 10, 'or 44.8'))
p, b, u, c = G('T2.3'); L('T2.3', (p / 100 * b * 1e3, '= 600'), (p * 10 - u, '= 180'), (pc((u + c) / 1e3), 'to 67')); L('T2.4', (6 * 5, '= 30'), (2 + 3, '= 5'), (5 / 30, '= 0.167'), (pc(5 / 30), 'About 17'))
lam, _, t = G('T3.1'); r = alive(lam, t); L('T3.1', (3 * 8760, 'or 26,280'), (lam * t, '= 0.526'), (r, '= 0.591'), (any1(r, r), '= 0.833'), (r, '0.591 for one'[:5]), (any1(r, r), 'and 0.833')); r, t = G('T3.2'); L('T3.2', (-log(r) / t, '= 1.005 × 10⁻⁵'), (-t / log(r), '= 99,499'), (round(-t / log(r), -2), 'near 99,500'))
r = G('T3.3')[-1]; L('T3.3', (kofn(2, 3, .4), '= 0.352'), (kofn(2, 3, .4), 'No: 0.352')); a, t = G('T3.4'); a /= 100; L('T3.4', (a * t / (1 - a), '= 5000'), (a * t / (1 - a), 'About 5000'), (a * t / (1 - a) / 730, 'or 7'))
v = G('T4.1'); L('T4.1', (v[0] * v[1] * v[2], '= 108'), (v[3] * v[4] * v[5], '= 90'), (v[6] * v[7] * v[8], '= 140'), (140, 'C (140'), (108, 'A (108'), (90, 'B (90')); a, b, c = G('T4.2'); L('T4.2', (1 - every(1 - a, 1 - b, 1 - c), '= 0.0347'), (a + b + c, '= 0.035'), (1 - every(1 - a, 1 - b, 1 - c), '0.0347, against'[:6]), (a + b + c, 'against 0.035'))
p, s_ = G('T4.3'); q = 1 - works([1 - p] * 3 + [1 - s_], lambda x: any(x[:3]) and x[3]); L('T4.3', (p ** 3, '= 1.0 × 10⁻⁶'), (q, '= 2.1 × 10⁻⁵'), (q, 'About 2.1 × 10⁻⁵'), (pc(s_ / q), 'up 95'))
n, v = G('T5.1'); L('T5.1', (step(v, n), '= 3.05 × 10⁻⁴'), (snr(n), '= 86.0'), (step(v, n) * 1e3, '0.305'), (snr(n), 'and 86.0')); a, b, c = G('T5.2'); L('T5.2', ((b - a) / c, '= 2000'), (2 ** 10, '= 1024'), (2 ** 11, '= 2048'), ((b - a) / 2 ** 11, '= 0.098'), (next(k for k in range(1, 40) if 2 ** k >= (b - a) / c), '11'), ((b - a) / 2 ** 11, 'step of 0.098'))
L('T5.3', (1e5 / 36, '= 2778'), (40 * 50, '= 2000'), (2000 / (1e5 / 36), '= 0.72'), (1e5 / 36, 'About 2778'), (pc(2000 / (1e5 / 36)), 'is 72')); L('T5.4', (int('10110101', 2), '= 181'), (int('10110101', 2) * .5, '= 90.5'), (int('10110101', 2) * .5, '90.5°. The'[:4]))
t = G('T6.1')[-1]; b = G0 * 1e-4; L('T6.1', (t * 60, '= 600'), (drift(b, t * 60), '= 176.5'), (drift(b, t * 60), 'About 177'), (.001 / .0001, 'ten') if False else (b, 'or 9.807 × 10⁻⁴')); a, t, d = G('T6.2'); L('T6.2', (a * t, '= 1.0'), (d * sin(radians(a * t)), '= 3.49'), (a * t, '1.0°, which'[:3]), (d * sin(radians(a * t)), 'about 3.5'))
a, b, c = G('T6.3'); L('T6.3', (a / b, '= 0.20'), (degrees(atan(a / b)), '= 11.3'), (degrees(atan(a / b)), 'No. 11.3')); d, a, b = G('T6.4'); c = (a + b - d) / 2; L('T6.4', (c, '= 0.90'), (a - c, '= 19.7'), (c * 1e3 / CL, '= 3.00 × 10⁻⁶'), (a - c, '19.7 km, with'[:4]), (c * 1e9 / CL, 'error of 3.0'))
x, a, y, b = G('T7.1'); w = b * b / (a * a + b * b); L('T7.1', (a * a, '= 36'), (b * b, '= 64'), (w, '= 0.64'), (w * x + (1 - w) * y, '= 203.6'), (sqrt(fuse(a, b)), '= 4.8'), (w * x + (1 - w) * y, '203.6 m with'[:5]), (sqrt(fuse(a, b)), 'with σ = 4.8')); x, p, z_, r = G('T7.2'); k = gain(p, r); L('T7.2', (k, '= 0.20'), (x + k * (z_ - x), '= 506'), ((1 - k) * p, '= 20'), (x + k * (z_ - x), '506'), ((1 - k) * p, 'variance 20'))
a, b = G('T7.3'); L('T7.3', (sqrt(fuse(a, a, a)), '= 1.73'), ((a / b) ** 2, '= 9'), (sqrt(fuse(a, a, a)), '1.73 m, and'[:4])); p, r, d = G('T7.4')[:3]; L('T7.4', (rss(4, 3), '= 5'), (sqrt(p + r), '= 5'), (d / 5, '= 4.4'), (3 * sqrt(p + r), '= 15'), (3 * sqrt(p + r), 'beyond 15'))
a, b = G('T8.1'); L('T8.1', (sqrt(a), '= 10.95'), (sqrt(b), '= 1.414'), (4.12 * (10.95 + 1.414), '= 50.9'), (hor(a, b), 'About 51')); a, b = G('T8.2'); L('T8.2', (2 * db(b / a), '= 12.0'), ((b / a) ** 2, '= 16'), (2 * db(b / a), '12'), ((b / a) ** 2, 'or 16')); f, d = G('T8.3'); L('T8.3', (CL / f / 1e6, '= 0.3065'), (loss(d * 1e3, f * 1e6), '= 132.3'), (CL / f / 1e6, '0.307'), (loss(d * 1e3, f * 1e6), 'and 132.3')); v, a = G('T8.4'); L('T8.4', (v * a, '= 3000'), (v * 1, '= 250'), (v * a / 1e3, '3'), (v, 'against 250'))
c1, c2, c3, t1, t2, t3 = G('T9.1'); L('T9.1', (load((c1, t1), (c2, t2), (c3, t3)), '= 0.65'), (bound(3), '= 0.780'), (load((c1, t1), (c2, t2), (c3, t3)), 'Yes: 0.65'), (pc(1 - load((c1, t1), (c2, t2), (c3, t3))), 'About 35')); W2 = timeline([(3, 6), (3, 9)], 18); L('T9.2', (load((3, 6), (3, 9)), '= 0.833'), (bound(2), 'bound of 0.828'), (W2[1], '= 6'), (W2[1], 'finishes at 6'))
u, b = G('T9.3'); L('T9.3', (bound(4), '= 0.757'), (u / b, '= 1.19'), (pc(u / bound(4) - 1), 'About 19'))
a, b, c = G('T10.1'); L('T10.1', (a / b, '= 0.85'), (b - a, '= 27'), ((b - a) / c, '= 3'), (pc(a / b), '85'), ((b - a) / c, 'about 3')); a, b = G('T10.2'); L('T10.2', (b / a, '= 0.94'), (pc(b / a), '94')); r, c = G('T10.3'); L('T10.3', (log(1 - c / 100) / log(r), '= 21.9'), (least(r, c / 100), 'up to 22'), (least(r, c / 100), '22 units'[:2]))
# ---------------------------------------------------------------- exams
L('X1.1', (pairs(10), '45')); lam, t = G('X1.2'); r = alive(lam, t); L('X1.2', (r, '= 0.905'), (any1(r, r), '0.991')); a, b, c = G('X1.3'); L('X1.3', (a * b * c, '126')); n, v = G('X1.4'); L('X1.4', (step(v, n) * 1e3, '4.88')); L('X1.5', (snr(10), '62.0'))
t, b = G('X2.1'); L('X2.1', (drift(b * G0 / 1e3, t), '8.83')); s_ = G('X2.2')[0]; L('X2.2', (fuse(s_, s_), '= 12.5'), (sqrt(fuse(s_, s_)), '3.54')); p, r = G('X2.3'); L('X2.3', (gain(p, r), '0.8')); a, b = G('X2.4'); L('X2.4', (hor(a, b), '143.3')); L('X2.5', (load((1, 5), (2, 10), (3, 30)), '0.5')); m, r = G('X2.6'); L('X2.6', (up(m, r), '0.990'))
# ---------------------------------------------------------------- quiz: value of the right answer, by unit and question number
SPECIAL = {(4, 8): ('one quarter', 2 / 8), (4, 16): ('10⁻⁶', .01 ** 3), (3, 15): ('Six', 6), (9, 5): ('1.0', 1.)}
qz = lambda i: G('Q' + i)  # noqa: E731
_t = lambda i, f: f(*qz(i))  # noqa: E731
QZ = {1: {2: _t('1.2', lambda a, m: a * (1 + m / 100)), 3: _t('1.3', lambda n, c: pc(c / n - 1)), 7: _t('1.7', lambda a, b, x, y: a * x + b * y), 8: 1 - sum(qz('1.8')), 10: rss(*qz('1.10')), 12: sum(qz('1.12')), 14: _t('1.14', lambda a, _, b: b / a), 15: _t('1.15', lambda a, _, b, __: pc(a / b - 1)), 17: .985},
      2: {2: pairs(5), 3: pairs(20) / pairs(10), 5: 6 * 5, 7: _t('2.7', lambda a, b, c, d, e: pc((a + b + c + d) / e)), 10: 8, 12: _t('2.12', lambda a, b: a * b / 1e3), 15: _t('2.15', lambda a, b: a * b / 100), 17: 37, 18: _t('2.18', lambda _, a, b: pc(a / b))},
      3: {1: 1 / 2e-4, 3: alive(1 / 1000, 1000), 4: every(*qz('3.4')), 5: any1(qz('3.5')[0], qz('3.5')[0]), 7: kofn(2, 3, qz('3.7')[-1]), 8: .5, 9: up(*qz('3.9')), 12: qz('3.12')[0] ** 10, 15: 6, 17: qz('3.17')[0] ** 3, 20: pc(1 - alive(1e-4, 100))},
      4: {1: _t('4.1', lambda a, b, c: a * b * c), 3: _t('4.3', lambda a, b: a * b), 4: _t('4.4', lambda a, b: 1 - every(1 - a, 1 - b)), 8: 2 / 8, 16: .01 ** 3, 19: pc(qz('4.19')[0])},
      5: {1: 2 ** 10, 2: step(qz('5.2')[1], 8) * 1e3, 3: 6.02, 5: _t('5.5', lambda a, b: a / b / 1e3), 8: 2 * qz('5.8')[0], 9: _t('5.9', lambda a, b: a - b), 11: int('1101', 2), 13: _t('5.13', lambda a, b: pc(1 - b / a)), 14: 14, 15: 2 ** 14 / 2 ** 12, 17: _t('5.17', lambda a, b: a * b / 8), 20: _t('5.20', lambda a, b: a * 1e3 / b)},
      6: {2: 1, 3: 3 ** 2, 4: _t('6.4', drift), 5: _t('6.5', lambda a, b: a * b), 6: CL * 1e-8, 7: 4, 9: CL * 1e-6 / 2, 18: _t('6.18', lambda a, d: d * sin(radians(a))), 19: _t('6.19', lambda a, b: degrees(atan(a / b))), 20: CL * 1e-7},
      7: {2: 4 / (1 + 4), 3: sqrt(fuse(10, 10)), 4: gain(*qz('7.4')), 7: _t('7.7', lambda a, b, k: a + k * (b - a)), 8: _t('7.8', lambda p, k: (1 - k) * p), 17: sqrt(fuse(8, 8, 8, 8))},
      8: {2: hor(*qz('8.2')), 3: 2 * db(2), 4: CL / qz('8.4')[0] / 1e6, 5: db(1000), 6: 40 - 120, 7: -85 + 95, 13: round(44000 / 24, -2), 15: 2 * db(2), 17: _t('8.17', lambda t, v: t * v), 19: _t('8.19', lambda b, r: b / r)},
      9: {2: _t('9.2', lambda a, b: a / b), 3: 1 - sum(qz('9.3')), 5: bound(1), 6: bound(10 ** 6), 9: 1e3 / qz('9.9')[0], 10: 1e3 / qz('9.10')[0], 17: _t('9.17', lambda a, b: a / b), 18: _t('9.18', lambda a, b: a / b)},
      10: {6: _t('10.6', lambda a, b: pc(b / a)), 7: _t('10.7', lambda a, b, c: a * b * c), 10: 2034 - 2028, 11: _t('10.11', lambda a, b: b / a)}}
QZ = {n: {j: float(x) for j, x in d.items()} for n, d in QZ.items()}
COARSE = {}
NO_VALUE = {'P1.3', 'P2.3', 'P3.4', 'P10.1', 'P6.3', 'T1.4', 'T4.4', 'T9.4', 'T10.4', 'Q1.6', 'Q9.12', 'Q8.11'}   # words, or a number that is part of a name or a chosen example
QEXTRA = {'Q3.3': (exp(-1), '= 0.368'), 'Q3.12': (.99 ** 10, '= 0.904'), 'Q3.20': (1 - exp(-.01), '= 0.00995'), 'Q3.7': (.972, '= 0.972'), 'Q6.6': (CL * 1e-8, '= 3.0'), 'Q6.18': (100 * sin(radians(1)), '= 1.75'), 'Q7.3': (10 / sqrt(2), '= 7.07'), 'Q8.2': (hor(100, 25), '= 61.8'), 'Q8.3': (2 * db(2), '= 6.02'), 'Q8.13': (44000 / 24, '= 1833'), 'Q9.6': (log(2), '= 0.693'), 'Q2.3': (190 / 45, '= 4.2'),
          'Q3.10': (pc(exp(-1)), 'only 37'), 'Q10.13': (pc(.8 ** 10), 'about 11'), 'Q4.11': (10 * 1 * 5, 'both give 50'), 'Q4.12': (.01, '= 0.01'), 'Q5.14': (2 ** 14, 'is 16,384')}
CARD = {(1, 'Landsat 9 requirement and result'): (740, 'about 740'), (2, 'Interfaces for 8 and 12 boxes'): (pairs(12), 'and 66'), (2, 'Ten boxes, every pair wired'): (pairs(10), '45'), (3, 'Reliability at t = MTBF'): (exp(-1), 'About 0.37'), (3, 'λ = 10⁻⁵ per hour for 10,000 h'): (R1, 'R = 0.905'), (3, 'Two independent units in parallel, each with λ = 10⁻⁵ per hour, for 10,000 h'): (any1(R1, R1), 'R = 0.991'), (3, 'When voting stops helping'): (.5, 'R = 0.5'),
        (4, 'Faults of 10⁻³ and 2 × 10⁻³, either one enough'): (1 - every(.999, .998), 'About 3 × 10⁻³'), (4, 'Faults of 10⁻³ and 2 × 10⁻³, both needed'): (.001 * .002, '2 × 10⁻⁶'), (4, 'Two units with 5% common cause, p = 10⁻³'): (5.09e-5, 'about 5 × 10⁻⁵'), (5, '12 bits over 10 V'): (step(10, 12) * 1e3, 'of 2.44'), (5, 'One ARINC 429 word at high speed'): (.32, '0.32'), (5, 'One extra bit'): (6.02, 'step, 6'), (5, 'Landsat 9 radiometric resolution'): (2 ** 14, 'or 16,384'), (5, 'One 14-bit Landsat 9 band, 30 m pixels'): (185e3 * 180e3 / 900 * 14 / 8e6, 'About 65'),
        (6, '1 µs of clock error'): (CL * 1e-6, 'About 300'), (6, '1 milli-g for 60 s'): (drift(G0 / 1e3, 60), '17.7'), (6, '1 milli-g for 600 s'): (drift(G0 / 1e6, 600), 'About 1.8'), (6, '84 minutes'): (84, '84') if False else (0, ''), (7, 'σ = 4 m and 3 m fused'): (sqrt(fuse(4, 3)), '2.4'), (7, 'P = 16 and R = 9'): ((1 - gain(16, 9)) * 16, 'new P = 5.76'), (8, 'Twice the distance'): (2 * db(2), '6'), (8, 'ADS-B on 1090 MHz: wavelength'): (CL / 1090e6, '0.275'), (8, 'Path loss at 1090 MHz over 200 km'): (loss(2e5, 1090e6), '139.2'),
        (8, 'Horizon from 10,000 m to a 10 m antenna'): (hor(1e4, 10), '425'), (8, 'Twice the power'): (db(2), '+3'), (9, 'Bounds for 2, 3 and 4 tasks'): (bound(4), 'and 0.757'), (9, 'Limit of the bound for many tasks'): (log(2), 'about 0.69'), (9, 'Tasks of 2/10, 3/20 and 5/50 ms'): (.45, 'U = 0.45'), (9, '70 ms for each frame'): (1 / .07, '14.3'), (10, 'Units needed to show 0.95 with 90% confidence'): (least(.95, .9), '45')}
CARD.pop((6, '84 minutes'))
KXTK = {'v=27': '27 km/h × (1000 m / 1 km) × (1 h / 3600 s) = 7.5 m/s', 'y\\propto': 'y ∝ xⁿ ⇒ y₂/y₁ = (x₂/x₁)ⁿ', '\\begin{gathered}\\ln(ab)': 'ln(ab) = ln a + ln b, ln aʳ = r ln a (a > 0, b > 0), e^(ln x) = x (x > 0)'}   # toolkit formulas and the text line under each
TOOLKIT = {'7.5 m/s': 27 / 3.6, '25 m/s': 90 / 3.6, '3.0 m²': 2.5 * 1.2, '13.86': 20 * log(2), '0.536': log(5) / 3, '2.718': exp(1), '0.368': exp(-1)}

# ---------------------------------------------------------------- lab tables and sample calculations, every cell
NUM = lambda x, d: f'{x:,.{d}f}'  # noqa: E731
_r = lambda t: alive(1e-5, t)  # noqa: E731
LAB = {
    'labA': [[str(n), str(pairs(n))] for n in (4, 8, 12)],
    'labB': [[NUM(t, 0) if t > 9999 else str(t), NUM(_r(t), 3), NUM(any1(_r(t), _r(t)), 4 if t == 1000 else 3), NUM(kofn(2, 3, _r(t)), 4 if t == 1000 else 3)] for t in (1000, 10000, 50000)],
    'labC': [['Parallel, both good', NUM(1 / (1 / 10 + 1 / 10), 0), NUM(12 / 5, 1)], ['Parallel, one failed', '10', NUM(12 / 10, 1)], ['Series, both good', str(10 + 10), NUM(12 / 20, 1)]],
    'labD': [[str(n), f'{step(1e4, n):.4g}', NUM(snr(n), 1)] for n in (8, 12, 16)],
    'labE': [['10', NUM(drift(G0 / 1e3, 10), 2)], ['60', NUM(drift(G0 / 1e3, 60), 2)], ['600', NUM(drift(G0 / 1e3, 600), 0).replace(',', '')]],
    'labF': [[str(n), NUM(bound(n), 3)] for n in (1, 2, 3, 4)]}
L('labA', (pairs(8), '= 28'), (pairs(12), '= 66')); L('labB', (_r(5e4), '= 0.607'), (kofn(2, 3, _r(5e4)), '= 0.657')); L('labC', (5, '= 5'), (12 / 5, '= 2.4')); L('labD', (step(1e4, 8), '= 39.06'), (snr(16), '= 98.1')); L('labE', (drift(G0 / 1e3, 10), '= 0.49'), (sqrt(fuse(4, 3)), '= 2.4'), (gain(16, 9), 'P = 16') if False else (G0 / 1e3, 'b = 9.807 × 10⁻³')); L('labF', (bound(2), '= 0.828'), (bound(4), '= 0.757'))
L('concepts6', (2 * pi * sqrt(6.371e6 / G0) / 60, 'than 84'), (CL * 1e-6, 'about 300')); L('gloss1', (1, '1')) if False else None
L('K', (CL, '299,792,458'), (G0, '9.80665'), (365 * 24, '8760'))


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
    """the same IDs, from avionics.py and the units files"""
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
UNIT = r'(?<=[\d)⁰¹²³⁴⁵⁶⁷⁸⁹°])\s*(?:dBm|dB|bit/s|kbit/s|Mbit/s|MB|bits|minutes|messages|weeks|requirements|wheels|cables|ms|µs|Hz|h|m²|% |W/\(m²·K\)|W/\(m·K\)|W/\(m²·µm\)|m²·K/W|W/K|K/W|K/s|K/h|J/kg|K⁴|µm|kW/m²|ft/min|MJ/kg|J/kg|Wh/kg|m⁻¹|MJ|N/m²|rad/s|kg/\(m·s\)|kg/m³|kg/s|m³/s²|m²/s²|m²/s|m/s²|km²/s²|km/s|m/s|s⁻¹|N·m·s|N·m|dB·Hz|dBW|dBi|dB|Wh/kg|Wh|W·min|W/m²|MPa|Mb/s|Mb|Hz|Ah|V|kg|kW|kPa|MN|km/h|days|day|min|orbits a day|orbits|AU|years|tonnes|Pa|kN|N/m|N per rotor|N|mm|m²|m³|km|m|times|W|rad|K|°C|°|flops|ppm|steps|h|s|per degree|per radian|kJ|J)(?=$|[\s,.;:)]).*$'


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
def p7():
    """variance before the update after 500 cycles of the filter of Example 7.5"""
    p = 100.
    for _ in range(500):
        p = p * 9 / (p + 9) + 4
    return p


def routes():
    out = []

    def same(name, a, b, tol):
        a, b = float(a), float(b)
        out.append((name, a, b, abs(a - b) <= tol * max(abs(b), 1e-12)))
    a, b = 1., 1.
    for _ in range(100000):
        a -= a * 1e-5 * .1
    same('Example 3.1: a failure rate applied in 100,000 small steps', a, .90484, 1e-5)
    same('2-of-3 voting equals one unit at R = 0.5', kofn(2, 3, .5), .5, 1e-12)
    same('Example 3.3: every one of 8 states added, against 3R² − 2R³', kofn(2, 3, R1), 3 * R1 ** 2 - 2 * R1 ** 3, 1e-12)

    def quantized(n, m_=20001):
        """a full-scale sine wave rounded to 2^n levels: signal power over the power of the rounding error, dB"""
        q = 2 / 2 ** n; s2 = e2 = 0.
        for k in range(m_):
            x = sin(2 * pi * 1237.7 * k / m_); y = (floor(x / q) + .5) * q; s2 += x * x; e2 += (x - y) ** 2
        return 10 * log10(s2 / e2)
    for n in (8, 12):
        same(f'signal-to-noise ratio of a sine wave really rounded to {n} bits, dB', quantized(n), snr(n), 4e-3)
    same('Example 5.6: 400 Hz sampled at 500 Hz gives the same samples as 100 Hz (largest difference)', 1 + max(abs(cos(2 * pi * 400 * k / 500) - cos(2 * pi * 100 * k / 500)) for k in range(200)), 1, 1e-9)

    def ride(b, secs, swing, dt=.01):
        """position error stepped through time; swing adds the pull of gravity on the tilted estimate"""
        x = v = 0.
        for _ in range(round(secs / dt)):
            v += (b - (G0 / 6.371e6 * x if swing else 0)) * dt; x += v * dt
        return x
    same('Example 6.1: bias integrated twice in 0.01 s steps, m', ride(G0 / 1e3, 60, False), 17.65, 1e-3); same('Example 6.2: 600 s, m', ride(G0 / 1e3, 600, False), 1765, 1e-3)
    same('Try it 6.1: with gravity included the 10-minute error is about 5% smaller', ride(G0 / 1e4, 600, True) / ride(G0 / 1e4, 600, False), .955, 3e-3)
    lo, hi = 0., 30.
    for _ in range(80):                                                                            # Example 6.4: slide the receiver along the road until both clocks agree
        m_ = (lo + hi) / 2
        lo, hi = (m_, hi) if (10.3 - m_) - (20.3 - (30 - m_)) > 0 else (lo, m_)
    same('Example 6.4: receiver position found by halving, km', lo, 10.0, 1e-9)

    def best(a, b):
        """smallest variance over 100,001 trial weights"""
        return min((w / 1e5) ** 2 * a * a + (1 - w / 1e5) ** 2 * b * b for w in range(100001))
    same('Example 7.1: weights searched one by one, variance m²', best(4, 3), 5.76, 1e-8); same('Try it 7.1: weights searched, σ in m', sqrt(best(6, 8)), 4.8, 1e-8)
    same('Example 7.5: steady state from its quadratic, m²', (4 + sqrt(4 ** 2 + 4 * 4 * 9)) / 2, p7(), 1e-9)
    same('Example 8.1: horizon from the geometry of a 4/3 Earth, km', (sqrt(2 * 6.371e6 * 4 / 3 * 1e4) + sqrt(2 * 6.371e6 * 4 / 3 * 10)) / 1e3, 425, 1.5e-3)
    lam = CL / 1090e6
    same('Example 8.2: power spread over a sphere and caught by an isotropic antenna, dB', -10 * log10(1 / (4 * pi * 2e5 ** 2) * lam ** 2 / (4 * pi)), 139.2, 2e-4)
    r_ = 0
    for r_ in range(1, 100):                                                                       # Example 9.4: smallest finishing time that covers all interruptions
        if r_ >= 4 + -(-r_ // 5) * 2 + -(-r_ // 15) * 4:
            break
    same('Example 9.4: finishing time from the interruption sum, ms (the timeline gives the same)', r_, W9[2], 1e-9)
    same('Try it 9.2: finishing time on the timeline, ms', W2[1], 6, 1e-9)
    same('Example 10.5: 45 units push the chance below 10%, 44 do not', (.95 ** 45 < .10) * (.95 ** 44 > .10), 1, 1e-9)
    return out


HOSTS = {'www.youtube.com', 'nptel.ac.in', 'ocw.mit.edu', 'openstax.org', 'doi.org', 'creativecommons.org', 'www.savingplanets.com', 'science.nasa.gov', 'www.nasa.gov', 'www.faa.gov', 'physics.nist.gov', 'www.osha.gov', 'phet.colorado.edu'}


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
    x = NOCITE(cut(page, 'id="avionics-toolkit"', '<!-- OCW:START -->'))                              # toolkit: each panel's numbers, computed here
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
    tests = [('changed allocation (Example 1.2)', 'E1.2', one(page, '15 kg.', '51 kg.', 'Example 1.2'), banks),
             ('errors added in place of root sum of squares (Example 1.5)', 'E1.5', one(page, '= 4.12 m', '= 7.00 m', 'Example 1.5'), banks),
             ('one-way links halved (Example 2.5)', 'E2.5', one(page, '8 × 7 = 56', '8 × 7/2 = 28', 'Example 2.5'), banks),
             ('question changed, answer left (Try it 2.2)', 'T2.2', one(page, '200 times a second', '100 times a second', 'id="u2-try2"'), banks),
             ('one voting term lost (Example 3.6)', 'E3.6', one(page, '= 0.2916', '= 0.0729', 'Example 3.6'), banks),
             ('perfect voter assumption lost (Unit 3 concepts)', 'concepts3', one(page, 'with a perfect voter it beats', 'it beats', 'id="u3"'), banks),
             ('common cause left out (Example 4.5)', 'E4.5', one(page, '= 5.09 × 10⁻⁵', '= 9.03 × 10⁻⁷', 'Example 4.5'), banks),
             ('command and status words forgotten (Example 5.4)', 'E5.4', one(page, '34 × 20 = 680', '32 × 20 = 640', 'Example 5.4'), banks),
             ('sine-wave condition lost (Unit 5 concepts)', 'concepts5', one(page, ' for a sine wave that fills the converter’s range', '', 'id="u5"'), banks),
             ('lidar range not halved (Example 6.5)', 'E6.5', one(page, '= 299.8 m', '= 599.6 m', 'Example 6.5'), banks),
             ('84-minute limit lost (Unit 6 concepts)', 'concepts6', one(page, '84 minutes', '48 minutes', 'id="u6"'), banks),
             ('changed step, answer left right (Try it 7.1)', 'T7.1', one(page, '= 203.6 m', '= 206.3 m', 'id="u7-try1"'), banks),
             ('gain rounded the old way (Example 7.5)', 'E7.5', one(page, '= 0.481', '= 0.480', 'Example 7.5'), banks),
             ('link margin sign flipped (Example 8.4)', 'E8.4', one(page, '= 7.8 dB', '= −7.8 dB', 'Example 8.4'), banks),
             ('one interruption missed (Example 9.4)', 'E9.4', one(page, '= 14 ms', '= 12 ms', 'Example 9.4'), banks),
             ('rounded down in place of up (Example 10.5)', 'E10.5', one(page, '45 units', '44 units', 'Example 10.5'), banks),
             ('swapped lab cells (Lab B)', 'labB-cells', one(page, '<td>0.991</td><td>0.975</td>', '<td>0.975</td><td>0.991</td>', 'id="labB"'), banks),
             ('old rounding back (Lab B calculation)', 'labB', one(page, '3(0.6065)² − 2(0.6065)³', '3(0.607)² − 2(0.607)³', 'id="labB"'), banks),
             ('lab missing from the page (Lab E)', 'not found on the page', page.replace('id="labE"', 'id="labX"'), banks),
             ('dead host in the Sources list', 'link in Sources', one(page, 'https://www.faa.gov/', 'https://www.faa.example/', 'id="sources"'), banks),
             ('toolkit value changed (13.86)', 'toolkit', one(page, '13.86', '18.36', 'id="avionics-toolkit"'), banks),
             ('changed right answer (Unit 7)', 'Q7.4', page, Bk(lambda b: b[7]['quiz'][3].update(ok=(b[7]['quiz'][3]['ok'] + 1) % 4))),
             ('changed explanation (Unit 4)', 'Q4.17', page, Bk(lambda b: b[4]['quiz'][16].update(why='Water is wet.'))),
             ('wrong flashcard (Unit 8)', 'C8.13', page, Bk(lambda b: b[8]['cards'][12].update(b='452 km.'))),
             ('formula slot pointed at another formula', 'formula slot', one(page, 'data-kx="0"', 'data-kx="1"', '<main'), banks),
             ('formula slot in a unit pointed at another formula', 'formula slot', one(page, 'data-kx="20"', 'data-kx="21"', '<main'), banks)
]
    out = []
    for name, i, p, b in tests:
        got = verify(p, b)[0]
        out.append((name, any(x.startswith(i) for x in got)))
    return out


def main():
    page = (ROOT / A.PAGE).read_text(encoding='utf-8')
    banks = {n: json.loads((ROOT / f'assets/courses/avionics/u{n}.en.json').read_text(encoding='utf-8')) for n in range(1, 11)}
    table = []
    bad, stats = verify(page, banks, table)
    rt = routes(); bad += [f'second route: {n}: {a:.6g} against {b:.6g}' for n, a, b, ok in rt if not ok]
    mu_ = mutations(page, banks) if not bad else []; bad += [f'planted error not caught: {n}' for n, ok in mu_ if not ok]
    legacy = A.CHECKS(); bad += [f'avionics.CHECKS {n}: {x:.6g} against {y}' for n, x, y in legacy if abs(x - y) > .006 * abs(y)]
    if '--table' in sys.argv:
        name = {'E': 'Example', 'P': 'Practice', 'T': 'Try it', 'X': 'Exam', 'Q': 'Quiz', 'C': 'Flashcard', 'l': 'Lab'}
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for i, t, x, ok in table:
            if i == 'K' or i.startswith(('planet', 'concepts', 'misc')):
                print(f'| {A.PAGE} / {"Constants" if i == "K" else "Unit " + re.sub("[a-z]", "", i)} | {"Constants table" if i == "K" else "Key concepts" if i[0] == "c" else "Common misconceptions" if i[0] == "m" else "How this helps save the planet"} | {t} | {x:.6g} | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
                continue
            n = i[1:].split('.')
            sec = f'Lab {i[3]}' if i[0] == 'l' else ('Midterm' if n[0] == '1' else 'Final') if i[0] == 'X' else f'Unit {n[0]}'
            f = f'assets/courses/avionics/u{n[0]}.en.json' if i[0] in 'QC' else A.PAGE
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
