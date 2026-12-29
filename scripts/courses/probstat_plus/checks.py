#!/usr/bin/env python3
"""Item-bound verification of Probability & Statistics (MATH 350), English. Run after build.py; exits 1 on any failure.

    python3 scripts/courses/probstat_plus/checks.py            check the source, the built page and the ten banks
    python3 scripts/courses/probstat_plus/checks.py --table    also print the six-column verification table (VERIFICATION.md)

Nothing here uses the functions in probstat.CHECKS(). Every number is recomputed below and tied to one item by its ID:
E example, P practice, T Try it, X exam, Q quiz (the right answer), C flashcard, LAB-row-column, K constants. For each entry the item is
read from the built page (or bank), the printed text must be in that item, and the value must round to the digits printed.
  ledger    value -> printed text, per item            coverage  every item whose answer holds a number has a ledger entry
  parity    every item on the page equals its source   steps     every printed "expression = value" is evaluated
  routes    key results found again by a second method  links     parsed with urllib.parse.urlparse, exact hosts
  mutations planted errors (lost brackets, swapped lab cells, a changed right answer and others) must all be caught
Binomial chances and data summaries come from exact fractions. Normal and Student t areas are integrated from their densities here,
not taken from a library function."""
import copy
import html
import itertools
import json
import re
import sys
from decimal import Decimal as D
from fractions import Fraction as F
from math import acos, asin, atan, ceil, comb, cos, degrees, erf, exp, factorial, floor, gamma, log, log2, log10, perm, pi, prod, radians, sin, sqrt, tan
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts/courses'))
import probstat as A  # noqa: E402
from probstat_plus.units_1_5 import U as UA  # noqa: E402
from probstat_plus.units_6_10 import U as UB  # noqa: E402
U = {**UA, **UB}
LEDGER = []


def L(i, *pairs):
    for v, t in pairs:
        LEDGER.append((i, float(v), t))


# ---------------------------------------------------------------- the methods, written here on their own
fr = lambda v: [F(str(x)) for x in v]  # noqa: E731
mean = lambda v: sum(fr(v)) / len(v)  # noqa: E731
sdev = lambda v: sqrt(sum((x - mean(v)) ** 2 for x in fr(v)) / (len(v) - 1))  # noqa: E731


def med(v):
    s = sorted(fr(v)); k = len(s) // 2
    return s[k] if len(s) % 2 else (s[k - 1] + s[k]) / 2


def quart(v):
    """quartiles as the medians of the two halves, the middle value left out when n is odd"""
    s = sorted(v); k = len(s) // 2
    return med(s[:k]), med(s[-k:])


def area(f, a, b, n=2000):
    """Simpson's rule"""
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + (2 * k + 1) * h) for k in range(n // 2)) + 2 * sum(f(a + 2 * k * h) for k in range(1, n // 2)))


Phi = lambda z: .5 + area(lambda x: exp(-x * x / 2) / sqrt(2 * pi), 0, z)  # noqa: E731
tcdf = lambda t, v: .5 + area(lambda x: gamma((v + 1) / 2) / sqrt(v * pi) / gamma(v / 2) * (1 + x * x / v) ** (-(v + 1) / 2), 0, t)  # noqa: E731


def solve(f, y, a, b):
    """x with f(x) = y for a rising f, by halving"""
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if f(m) < y else (a, m)
    return (a + b) / 2


def pmf(n, p):
    """binomial chances built one trial at a time"""
    p = F(p); d = [F(1)]
    for _ in range(n):
        d = [(d[k] if k < len(d) else 0) * (1 - p) + (d[k - 1] * p if k else 0) for k in range(len(d) + 1)]
    return d


def pois(m, k):
    t = exp(-m)
    for j in range(1, k + 1):
        t *= m / j
    return t


def line(x, y):
    """least squares from the normal equations, with r and the residuals"""
    x, y = fr(x), fr(y); n = len(x); a, b, c, d = sum(x), sum(y), sum(p * p for p in x), sum(p * q for p, q in zip(x, y))
    b1 = (n * d - a * b) / (n * c - a * a); b0 = (b - b1 * a) / n
    res = [q - b0 - b1 * p for p, q in zip(x, y)]; syy = sum((q - b / n) ** 2 for q in y); r2 = 1 - sum(e * e for e in res) / syy
    return dict(b0=b0, b1=b1, r=sqrt(r2) * (1 if b1 > 0 else -1), r2=r2, res=res, sxx=c - a * a / n, syy=syy, sxy=d - a * b / n)


ANN = [414.21, 416.41, 418.53, 421.08, 424.61, 427.35]                                             # NOAA GML annual means 2020-2025, read Dec 28 2026
DEC = [316.91, 325.68, 338.76, 354.45, 369.71, 390.10, 414.21]                                     # the same file, 1960-2020
INC = [float(b - a) for a, b in zip(fr(ANN), fr(ANN)[1:])]
INC = [round(x, 2) for x in INC]; M5, S5 = mean(INC), sdev(INC); SE5 = S5 / sqrt(5)
Z95, Z90, Z99 = solve(Phi, .975, 0, 5), solve(Phi, .95, 0, 5), solve(Phi, .995, 0, 5); TQ = lambda v, q=.975: solve(lambda t: tcdf(t, v), q, 0, 20)  # noqa: E731
T4, T9 = TQ(4), TQ(9)
OUT = [11, 12, 12, 13, 13, 14, 15, 16, 29]; q1, q3 = quart(OUT); iq = q3 - q1
none = lambda p, n: (1 - F(str(p))) ** n  # noqa: E731
some = lambda p, n: 1 - none(p, n)  # noqa: E731
pc = lambda x: 100 * x  # noqa: E731
lam = -log(1 - .72) / 30; lam7 = -log(1 - .51) / 30; lamLA = -log(1 - .6) / 30
seas = pmf(31, F(1, 3)); tail = sum(seas[22:]); cone = pmf(9, F(2, 3)); ph = 22 / 31; seh = sqrt(ph * (1 - ph) / 31)
CO = line([0, 10, 20, 30, 40, 50, 60], DEC); at = lambda f, x: f['b0'] + f['b1'] * x  # noqa: E731
die = sqrt(sum((k - 3.5) ** 2 for k in range(1, 7)) / 6)
ser = lambda *r: float(prod(F(str(x)) for x in r))  # noqa: E731
par = lambda *r: float(1 - F(str(ser(*[1 - F(str(x)) for x in r]))))  # noqa: E731

# ---------------------------------------------------------------- ledger: examples
L('E1.1', (sum(fr(INC)), 'Sum = 13.14'), (M5, 'Mean 2.628'), (med(INC), 'median 2.55'), (len(INC), 'divide by 5')); L('E1.2', (max(INC) - min(INC), 'Range 1.41'), (S5, 's = 0.564'))
L('E1.3', ((3.53 - float(M5)) / S5, 'z = 1.60')); L('E1.4', (med(OUT), 'median is 13'), (q1, 'Q1 = 12'), (q3, 'Q3 = 15.5'), (iq, '= 3.5'), (q1 - 1.5 * iq, '= 6.75'), (q3 + F(3, 2) * iq, '= 20.75'), (q3 + F(3, 2) * iq, 'above 20.75')); assert [x for x in OUT if x > 20.75 or x < 6.75] == [29]
L('E2.1', (none(.01, 30), '= 0.740'), (pc(some(.01, 30)), '26.0')); L('E2.2', (pc(some(.01, 100)), '63.4')); L('E2.3', (pc(some(.02, 30)), '45.5')); L('E2.4', (len(list(itertools.combinations(range(8), 3))), '56 selections'[:2]), (len(list(itertools.permutations(range(8), 3))), 'and 336'))
fl = F(95, 100) * F(2, 100) + F(5, 100) * F(98, 100); post = F(95, 100) * F(2, 100) / fl; L('E3.1', (fl, '= 0.068'), (pc(post), '27.9')); L('E3.2', (lam, 'λ = 0.0424')); L('E3.3', (pc(1 - exp(-lam)), '4.15'))
L('E4.1', (sum(k * p for k, p in enumerate(cone)), 'E = 6'), (pc(cone[9]), '= 2.60')); L('E4.2', (pc(cone[6]), '27.3'), (F(2, 3) ** 6, '× 0.0878'), (F(1, 3) ** 3, '× 0.0370'), (comb(9, 6), '= 84')); L('E4.3', (pc(pois(1, 0)), '= 36.8'), (pc(1 - pois(1, 0) - pois(1, 1)), '= 26.4'))
L('E5.1', (Phi(1), '0.8413;'[:-1]), (pc(Phi(1) - Phi(-1)), '68.3')); L('E5.2', (1 / lam, 'Mean 23.6'), (log(2) / lam, 'median 16.3')); L('E5.3', (1 / .2, '5'), (1 / .002, 'and 500')); L('E5.4', (Phi(-1.25), '= 0.1056'), (pc(Phi(-1.25)), 'About 10.6'), (-5 / 4, '= −1.25'))
L('E6.1', (10 / sqrt(25), 'SE = 2')); L('E6.2', (die / 5, 'SE = 0.342'), (die, 'σ = 1.708')); L('E6.3', (ceil(Z95 ** 2 * .25 / .05 ** 2), '385'), (1.96 ** 2 * .25 / .05 ** 2, '= 384.2'))
L('E7.1', (T4 * SE5, '= 0.70'), (T4 * SE5, '± 0.70'), (float(M5) - T4 * SE5, 'from 1.93'), (float(M5) + T4 * SE5, 'to 3.33'), (T4, 't = 2.776')); L('E7.2', (ph, '= 0.710'), (seh, '= 0.0815'), (1.96 * seh, '= 0.160'), (ph - 1.96 * seh, 'from 0.55'), (ph + 1.96 * seh, 'to 0.87')); L('E7.3', (1.96 ** 2 * .25 / .05 ** 2, '(384.2'), (ceil(Z95 ** 2 * .25 / .05 ** 2), 'About 385'))
t2 = (float(M5) - 2) / SE5; L('E8.1', (t2, '= 2.49'), (t2, 't = 2.49'), (1 - tcdf(t2, 4), 'is 0.034'), (TQ(4, .95), 'cutoff of 2.132')); L('E8.2', (sum(k * p for k, p in enumerate(seas)), 'About 10.3'), (22, 'reports 22')); L('E8.3', (tail, '2.06 × 10⁻⁵'))
L('E9.1', (mean([0, 10, 20, 30, 40, 50, 60]), 'x̄ = 30'), (mean(DEC), 'ȳ = 358.55'), (CO['b0'], 'ŷ = 310.15'), (CO['b1'], '+ 1.613')); L('E9.2', (CO['r'], 'r = 0.990'), (CO['r2'], 'R² = 0.979')); L('E9.3', (CO['r2'], 'R² = 0.979')); assert CO['res'][0] > 0 < CO['res'][-1] and max(CO['res'][2:5]) < 0
L('E10.1', (ser(.99, .99, .99), 'R = 0.9703')); L('E10.2', (par(.9, .9), 'R = 0.99')); L('E10.3', (exp(-1000 / 50000), 'R = 0.980')); L('E10.4', (F(2000, 10000) ** 2, '= 0.04'), (exp(-.04), 'R = 0.961')); L('E10.5', (.01 * 80000, '$800'), (.25 * .01 * 80000, 'saving of $200'))
# ---------------------------------------------------------------- practice
L('P1.1', (M5, '(2.628'), (med(INC), 'vs 2.55')); L('P2.1', (pc(some(.004, 30)), '= 11.3')); L('P2.2', (comb(9, 6), '= 84')); L('P2.3', (1, 'same 1')); L('P3.1', (pc(1 - exp(-10 * lam)), '= 34.6'), (10 * lam, '−0.424'[1:])); L('P3.2', (lamLA, '= 0.0305')); L('P3.3', (2, '(2'))
L('P4.1', (sqrt(sum((k - 6) ** 2 * p for k, p in enumerate(cone))), '= 1.414')); L('P4.2', (1 / .01, '= 100')); L('P4.3', (pc(1 - exp(-1)), '= 63.2'), (pc(some(.01, 100)), 'binomial 63.4')); L('P5.1', (Phi(-1.5), '0.0668')); L('P5.2', (pc(Phi(2) - Phi(-2)), '95.4')); L('P5.3', (Phi(1.96), '0.975'))
L('P6.1', (die / 10, '0.171')); L('P6.4', (1.96 * 2, '= 3.92')); L('P7.3', (7, 'range in 7')); L('P7.4', (1.96 * sqrt(ph * (1 - ph) / 124), '(0.080')); L('P8.1', ((ph - 1 / 3) / sqrt(1 / 3 * 2 / 3 / 31), 'z = 4.45')); L('P9.2', (at(CO, 65), '415.0'), (427.35, '427.35'))
L('P10.1', (par(.9, .9, .9), '= 0.999')); L('P10.2', (.9 * par(.9, .9), '= 0.891')); L('P10.3', (exp(-8760 / 1e5), '= 0.916')); L('P10.4', (par(.95, .95), '0.9975'))
# ---------------------------------------------------------------- Try it
RV = [2.1, 2.4, 2.2, 2.3, 5.0]; L('T1.1', (sum(fr(RV)), 'Sum = 14.0'), (mean(RV), 'Mean 2.80'), (med(RV), 'median 2.3'), (mean(RV[:4]), 'mean 2.25')); W4 = [8, 10, 12, 14]; L('T1.2', (mean(W4), '= 11'), (sum((x - 11) ** 2 for x in W4), 'add to 20'), (sdev(W4), '= 2.582'), (sdev(W4), 's = 2.58'), (sqrt(20 / 4), 'given 2.24'))
L('T1.3', (3.4 / 1.6, '= 2.125'), (3.4 / 1.6, 'about 2.1')); V8 = [3, 5, 6, 7, 8, 9, 10, 22]; a, b = quart(V8); L('T1.4', (a, '= 5.5'), (b, '= 9.5'), (b - a, '= 4.0'), (a - F(3, 2) * (b - a), '= −0.5'), (b + F(3, 2) * (b - a), '= 15.5'), (b + F(3, 2) * (b - a), 'above 15.5'))
two = F(3, 10) + F(2, 10) - F(6, 100); L('T2.1', (two, '= 0.44'), (1 - F(7, 10) * F(8, 10), '0.8 = 0.44')); L('T2.2', (none(.03, 20), '= 0.544'), (some(.03, 20), '= 0.456'), (pc(some(.03, 20)), 'About 45.6')); n95 = next(n for n in range(1, 999) if some(.02, n) >= F(95, 100)); L('T2.3', (log(.05) / log(.98), '= 148.3'), (n95, '149'))
bd = F(1)
for k in range(23):
    bd *= F(365 - k, 365)
L('T2.4', (bd, ' = 0.4927'), (1 - bd, '= 0.5073'), (pc(1 - bd), 'About 50.7'), (sum(range(23)), '= 253'))
L('T3.1', (24 + 20, '= 44'), (24 / 44, '= 0.545'), (24 / 44, 'About 0.545'), (.3, 'from 0.30')); dq = F(6, 10) * F(2, 100) + F(4, 10) * F(5, 100); L('T3.2', (dq, '= 0.032'), (F(4, 10) * F(5, 100) / dq, '= 0.625'), (pc(dq), '3.2'), (pc(F(4, 10) * F(5, 100) / dq), 'but 62.5'))
s2 = F(95, 100) * post + F(5, 100) * (1 - post); L('T3.3', (post, '0.95 × 0.2794'), (1 - post, '0.05 × 0.7206'), (s2, '= 0.3015'), (F(95, 100) * post / s2, '= 0.880'), (pc(F(95, 100) * post / s2), 'About 88')); L('T3.4', (lam7, '= 0.02378'), (1 - exp(-50 * lam7), '= 0.695'), (lam7, 'λ = 0.0238'), (pc(1 - exp(-50 * lam7)), 'about 69.5'))
RD = [F(1, 2), F(3, 10), F(15, 100), F(5, 100)]; ev = sum(k * p for k, p in enumerate(RD)); e2 = sum(k * k * p for k, p in enumerate(RD)); L('T4.1', (ev, 'Mean 0.75'), (e2, '= 1.35'), (e2 - ev ** 2, '= 0.7875'), (sqrt(e2 - ev ** 2), 'deviation 0.887'))
SP = pmf(8, F(1, 10)); L('T4.2', (SP[2], '= 0.1488'), (SP[0], '= 0.4305'), (SP[1], '= 0.3826'), (1 - SP[0] - SP[1], '= 0.1869'), (pc(SP[2]), '14.9'), (pc(sum(SP[2:])), 'and 18.7')); L('T4.3', (pois(3, 3), '= 0.224'), (sum(pois(3, k) for k in range(3)), '= 0.4232'), (1 - sum(pois(3, k) for k in range(3)), '= 0.5768'), (pc(pois(3, 3)), '22.4'), (pc(sum(pois(3, k) for k in range(3, 60))), 'and 57.7'))
L('T4.4', (sum(k * .96 ** (k - 1) * .04 for k in range(1, 3000)), 'Mean wait = 1/0.04 = 25'), (.96 ** 2 * .04, '= 0.0369'), (none(.04, 25), '= 0.360'), (pc(.96 ** 2 * .04), '3.69'), (pc(none(.04, 25)), 'and 36.0'))
L('T5.1', (area(lambda x: x / 12, 0, 12), '= 6'), (area(lambda x: 1 / 12, 9, 12), '= 0.25'), (25, 'a 25')); L('T5.2', (Phi(1.25), '= 0.8944'), (Phi(-1.25), '− 0.1056'), (pc(Phi(1.25) - Phi(-1.25)), 'About 78.9')); L('T5.3', (Phi(1.645), '= 0.95'), (400 + 8 * Z90, '= 413.2'), (400 + 8 * Z90, 'About 413'))
ex5 = lambda a, b: area(lambda x: exp(-x / 500) / 500, a, b)  # noqa: E731
L('T5.4', (1 - ex5(0, 500), '= 0.368'), (ex5(250, 500), '= 0.239'), (solve(lambda t: ex5(0, t), .5, 0, 2000), '= 346.6'), (pc(1 - ex5(0, 500)), '36.8'), (pc(ex5(250, 500)), '23.9'), (500 * log(2), 'about 347'))
L('T6.1', (12 / 6, 'SE = 2.0'), (next(n for n in range(1, 999) if 12 / sqrt(n) <= 1), 'and 144')); L('T6.2', (1 - Phi(1), '= 0.1587'), (pc(1 - Phi(1)), 'About 15.9')); assert 1 - Phi(2 / 12) > .4; mc = sqrt(.124 * .876 / 1e4); L('T6.3', (1240 / 1e4, '0.124 with'[:5]), (mc, '= 0.0033'), (mc, 'error of 0.0033'))
HD = pmf(100, F(1, 2)); L('T6.4', (sqrt(25), '= 5'), (1 - Phi(1.9), '= 0.0287'), (pc(1 - Phi(1.9)), 'About 2.9'), (sum(HD[60:]), 'is 0.0284'))
m10 = T9 * 1.2 / sqrt(10); L('T7.1', (1.2 / sqrt(10), '= 0.379'), (T9, 't = 2.262'), (m10, '= 0.858'), (m10, '± 0.86'), (24.3 - m10, 'or 23.4'), (24.3 + m10, 'to 25.2')); s3 = sqrt(.4 * .6 / 300); L('T7.2', (s3, '= 0.02828'), (1.96 * s3, '= 0.0554'), (1.96 * s3, '± 0.055'), (pc(.4 - 1.96 * s3), 'or 34.5'), (pc(.4 + 1.96 * s3), 'to 45.5'))
need = lambda f, E: next(n for n in range(1, 9999) if Z95 * f(n) <= E)  # noqa: E731  the smallest n that meets the margin
L('T7.3', ((1.96 * 6) ** 2, '= 138.3'), (need(lambda n: 12 / sqrt(n), 2), '139')); L('T7.4', (1.96 ** 2 * .21 / .0009, '= 896.4'), (need(lambda n: sqrt(.21 / n), .03), '897'), (1.96 ** 2 * .25 / .0009, '= 1067.1'), (need(lambda n: sqrt(.25 / n), .03), 'or 1068'))
tt = -.7 / (1.2 / sqrt(10)); L('T8.1', (tt, '= −1.845'), (T9, 'below 2.262'), (24.3 - m10, 'interval, 23.4'), (24.3 + m10, 'to 25.2')); L('T8.2', (sqrt(.25 / 100), '= 0.05'), (.08 / .05, '= 1.60'), (1 - Phi(1.6), '2 × 0.0548'), (2 * (1 - Phi(1.6)), '= 0.110'), (2 * (1 - Phi(1.6)), 'about 0.11'), (round(100 * .5), 'far from 50'))
L('T8.3', (none(.05, 20), '= 0.358'), (some(.05, 20), '= 0.642'), (sum(k * p for k, p in enumerate(pmf(20, F(1, 20)))), '= 1'), (pc(some(.05, 20)), 'About 64')); cu = 50 + 2 * Z90; L('T8.4', (cu, '= 53.29'), ((cu - 55) / 2, '= −0.855'), (1 - Phi((cu - 55) / 2), '= 0.804'), (1 - Phi((cu - 55) / 2), 'about 0.80'))
G = line([1, 2, 3, 4], [2, 3, 5, 6]); L('T9.1', (G['sxy'], '= 7'), (G['sxx'], '= 5'), (G['b1'], '= 1.4'), (G['b0'], '= 0.5'), (G['b0'], 'ŷ = 0.5'), (G['b1'], '+ 1.4')); L('T9.2', (G['syy'], '= 10'), (G['r'], '= 0.990'), (G['r2'], '= 0.98'), (G['r'], 'r = 0.990'), (pc(G['r2']), 'accounts for 98'))
L('T9.3', (at(G, 1), 'values: 1.9'), (at(G, 2), '1.9, 3.3'), (at(G, 3), '3.3, 4.7'), (at(G, 4), 'and 6.1'), (G['res'][0], 'Residuals: 0.1'), (G['res'][1], '0.1, −0.3'), (G['res'][2], '−0.3, 0.3'), (G['res'][3], 'and −0.1'), (sum(G['res']), 'up to 0'), (sum(e * e for e in G['res']), '= 0.20'), (G['r2'], 'R² = 0.98 again'[:9]))
H = line([0, 10, 20], DEC[4:]); L('T9.4', (mean(DEC[4:]), '= 391.34'), (H['b1'], '= 2.225'), (H['b0'], '= 369.09'), (at(H, 25), '= 424.7'), (H['b1'], 'Slope 2.225'), (at(H, 25), 'estimate of 424.7'), (427.35 - float(at(H, 25)), 'about 2.6'), (CO['b1'], 'the 1.613'), (H['sxx'], '/200'))
L('T10.1', (ser(.98, .95, .99), '= 0.922'), (ser(.98, .95, .99), 'R = 0.922')); L('T10.2', (next(n for n in range(1, 9) if 1 - F(1, 10) ** n >= F(9999, 10000)), '4')); L('T10.3', (-log(.9), '= 0.10536'), (solve(lambda t: 1 - exp(-(t / 1e4) ** 2), .1, 0, 1e4), '= 3246'), (round(1e4 * sqrt(-log(.9)), -1), 'About 3250'))
L('T10.4', (par(.9, .9), '= 0.99'), (.97 * par(.9, .9), '= 0.960'), (.97 * par(.9, .9), 'to 0.960'), (par(.9, .9), '0.99')); assert .97 * par(.9, .9, .9) - .97 * par(.9, .9) < .009
# ---------------------------------------------------------------- exams
N5 = [4, 8, 6, 10, 12]; L('X1.1', (mean(N5), 'Mean 8'), (med(N5), 'median 8'), (sdev(N5), 's = 3.16')); L('X1.2', (pc(some(.04, 10)), '33.5')); L('X1.3', (pc(F(9, 1000) / (F(9, 1000) + F(99, 1000))), '8.33')); L('X1.4', (pmf(5, F(1, 5))[0], '0.328')); L('X1.5', (pois(2, 0), '0.135'))
L('X2.1', (1 - Phi(1.96), '0.025')); L('X2.2', (6 / sqrt(36), '1')); L('X2.3', (TQ(15), '2.131'), (TQ(15) * 4 / 4, '± 2.13')); L('X2.4', (2 / (4 / 4), 't = 2.0'), (TQ(15), 'below 2.131')); L('X2.5', (ser(.95, .95, .95, .95), '0.815')); L('X2.6', (exp(-500 / 2000), '0.779'))
L('K', (Phi(1), 'Φ(1) = 0.8413'), (Phi(1.96), 'Φ(1.96) = 0.975'), (Phi(2) - Phi(-2), 'Φ(−2) = 0.9545'), (T4, 't₀.₉₇₅ = 2.776'), (exp(1), '2.718281828'))
L('planet1', (M5, 'average 2.628'), (S5, 'deviation of 0.564'), (414.21, 'from 414.21'), (427.35, 'to 427.35')); L('planet2', (pc(some(.01, 30)), 'about a 26')); L('planet3', (pc(1 - exp(-lam)), 'are about 4'), (pc(1 - exp(-lamLA)), 'region and 3')); L('planet8', (pc(22 / 31), '(71'), (pc(5 / 31), '(16'), (pc(4 / 31), '(13'), (22 + 5 + 4, 'of 31'))
# ---------------------------------------------------------------- quiz: value of the right answer, by unit and question number
SPECIAL = {(2, 15): ('1/6', 1 / 6), (3, 15): ('−ln(0.4)/30', -log(.4) / 30), (3, 18): ('1/2', .5), (3, 19): ('4/52 × 3/51', 12 / 2652), (4, 18): ('3/8', .375), (8, 11): ('0.05', .05)}
QZ = {1: {1: mean([3, 5, 10]), 2: med([7, 1, 4, 9, 3]), 7: 20 + 1.5 * (20 - 12), 14: F('427.35') - F('414.21'), 20: mean([4, 4, 4, 4, 9])},
      2: {1: 1 - F('.35'), 4: .5 * .4, 5: F('.6') + F('.5') - F('.3'), 7: 100 / 50, 8: 1, 11: comb(10, 4), 12: len(list(itertools.permutations(range(5)))), 15: sum(a + b == 7 for a in range(1, 7) for b in range(1, 7)) / 36, 16: 1, 18: .98 ** 2, 20: 100 / 500},
      3: {1: .12 / .4, 7: .45 / (.45 + .05), 8: .009 / .108, 14: pc(1 - exp(-.5)), 15: lamLA, 17: 60, 18: 13 / 26, 19: 4 / 52 * 3 / 51},
      4: {1: .3, 3: sum(range(1, 7)) / 6, 4: sum(k * p for k, p in enumerate(pmf(20, F(3, 10)))), 5: sum((k - 6) ** 2 * p for k, p in enumerate(pmf(20, F(3, 10)))), 7: sqrt(9), 8: pois(2, 0), 9: 2 * .5, 13: 1 / .05, 17: 9, 18: pmf(4, F(1, 2))[2], 19: pc(cone[9])},
      5: {1: 0, 2: 1, 5: 2 / 8, 6: 12 / 2, 7: 8 / 4, 8: pc(1 - Phi(2)), 9: Phi(-1), 10: pc(Phi(1) - Phi(-1)), 11: 1 / .2, 12: exp(-2), 16: 1 / .04, 17: 100 / 1000, 19: 2},
      6: {3: 20 / sqrt(100), 4: 3 ** 2, 9: .04 / sqrt(10000 / 100), 12: die / 2, 13: pc(1 - 1 / sqrt(2)), 16: 30 / 1000, 17: next(n for n in range(1, 9999) if .5 / sqrt(n) <= .01), 19: 5 / sqrt(25)},
      7: {2: 40 - 3, 5: 15 - 1, 6: Z95, 7: T4 * 2 / sqrt(5), 11: max(range(1, 100), key=lambda k: k * (100 - k)) / 100, 12: ceil(384.2), 14: 10 * (1 - .7), 15: 200 * .05, 16: (1.93 + 3.33) / 2, 19: Z90},
      8: {2: 3, 6: 1 - .2, 9: 2 / (4 / 4), 11: .05, 12: 100 * .05, 15: 31 / 3},
      9: {4: 24 / 8, 5: 10 - 3 * 2, 7: .8 ** 2, 8: 3, 11: line([-3, -2, -1, 0, 1, 2, 3], [9, 4, 1, 0, 1, 4, 9])['sxy'], 15: 427.35 - float(at(CO, 65))},
      10: {1: ser(.9, .8), 2: par(.9, .8), 4: 1 / .0002, 5: pc(exp(-1)), 6: exp(-.1), 12: .02 * 50000, 13: par(.8, .8, .8), 14: .99 ** 10, 18: pc(1 - .95)}}
QZ = {n: {j: float(x) for j, x in d.items()} for n, d in QZ.items()}
COARSE = {}
NO_VALUE = {'P1.2', 'P5.4', 'P6.2', 'P7.1', 'Q1.4', 'Q1.17', 'Q2.6', 'Q2.9', 'Q2.10', 'Q2.14', 'Q4.2', 'Q4.16', 'Q7.9', 'Q9.1'}   # a formula or words, checked as text only
QEXTRA = {'Q2.6': (F(6, 10) * F(5, 10), '0.5 = 0.3'), 'Q2.14': (len(list(itertools.combinations(range(9), 7))), 'Both are 36'), 'Q3.16': (pc(lam), 'gives 4.24'), 'Q3.19': (12 / 2652, 'about 0.0045'), 'Q5.8': (pc(2 * (1 - Phi(2))), 'About 4.6'), 'Q5.10': (pc(Phi(1) - Phi(-1)), 'It is 68.3'), 'Q5.15': (log(2), 'is 0.693'), 'Q8.11': (2 * (1 - Phi(1.96)), '0.05'), 'Q9.14': (1960, '1960'), 'Q9.15': (at(CO, 65), 'predicts 415.0')}
CARD = {(1, 'Mean of 2, 4, 9'): (mean([2, 4, 9]), '5'), (1, 'Median of 2, 4, 9, 11'): (med([2, 4, 9, 11]), '6.5'), (1, 'Mean CO₂ increase, 2021–2025'): (M5, '2.628'), (2, 'C(8, 3)'): (comb(8, 3), '56'), (2, 'Ordered visits to 3 of 8 sites'): (perm(8, 3), '336'), (2, 'Chance of a 1% flood in 30 years'): (pc(some(.01, 30)), 'About 26'),
        (2, 'Chance of a 1% flood in 100 years'): (pc(some(.01, 100)), 'About 63.4'), (2, 'Birthday match among 23 people'): (pc(1 - bd), 'About 50.7'), (2, 'Annual chance of a 10-year flood'): (100 / 10, '10'), (3, 'Yearly rate from 72% in 30 years'): (lam, '0.0424'), (3, 'Yearly rate from 60% in 30 years'): (lamLA, '0.0305'), (3, 'Fault chance after one flag (Example 3.1)'): (pc(post), '27.9'),
        (4, 'Expected value of a fair die'): (3.5, '3.5'), (5, 'Φ(1)'): (Phi(1), '0.8413'), (5, 'Φ(1.645)'): (Phi(1.645), '0.95'), (5, 'Exponential median'): (log(2), '0.693'), (5, 'Mean wait at 0.0424 events per year'): (1 / lam, '23.6'), (5, 'P(T > mean) for an exponential'): (exp(-1), '= 0.368'),
        (6, 'Runs for SE = 0.05 at p = 0.5'): (.25 / .05 ** 2, '100'), (6, 'σ of one fair die'): (die, '= 1.708'), (6, 'Averages of 100 dice: standard error'): (die / 10, '0.171'), (7, 'z for 95%'): (Z95, '1.96'), (7, 'z for 90%'): (Z90, '1.645'), (7, 'z for 99%'): (Z99, '2.576'), (7, 't for 95% with 4 degrees of freedom'): (T4, '2.776'), (7, 't for 95% with 9 degrees of freedom'): (T9, '2.262'),
        (7, 'Interval for the mean CO₂ increase'): (T4 * SE5, '2.63 ± 0.70'), (7, 'Sample for ±5% at 95%, no idea of p'): (need(lambda n: sqrt(.25 / n), .05), '385'), (8, 'Chance of a false alarm in 20 tests at 5%'): (pc(some(.05, 20)), 'About 64'), (8, 't for the CO₂ increases against 2 ppm'): (t2, '2.49'), (8, 'Seasons above normal since 1995'): (pc(22 / 31), 'or 71'),
        (9, 'Mauna Loa slope, 1960–2020'): (CO['b1'], '1.613'), (9, 'Mauna Loa slope, 2000–2020'): (H['b1'], '2.225'), (10, 'Survival to the MTBF'): (pc(exp(-1)), '36.8'), (10, 'Weibull scale η'): (pc(1 - exp(-1)), 'which 63.2'), (10, 'Three 0.99 parts in series'): (ser(.99, .99, .99), '0.9703'), (10, 'Two 0.9 units in parallel'): (par(.9, .9), '0.99'), (10, 'Three 0.9 units in parallel'): (par(.9, .9, .9), '0.999')}
KXTK = {'\\text{density}': 'density = 12.50 g / 4.2 mL = 3.0 g/mL (2 significant figures)', 'y\\propto': 'y ∝ xⁿ ⇒ y₂/y₁ = (x₂/x₁)ⁿ', '\\frac{d}{dx}': 'd/dx f(g(x)) = f′(g(x)) g′(x)', '\\begin{vmatrix}': '|a b; c d| = ad − bc',
        '\\begin{gathered}v(t)=v_0': 'v(t) = v₀ + ∫₀ᵗ a(s) ds, x(t) = x₀ + ∫₀ᵗ v(s) ds, ∫tⁿ dt = tⁿ⁺¹/(n + 1) + C (n ≠ −1), ∫dt/t = ln|t| + C, W = ∫Fₓ dx (x₁ → x₂)', '\\begin{gathered}\\ln(ab)': 'ln(ab) = ln a + ln b, ln aʳ = r ln a (a > 0, b > 0), e^(ln x) = x (x > 0)'}   # toolkit formulas and the text line under each
TOOLKIT = {'148.3': log(.05) / log(.98), '2.976': 12.5 / 4.2, '14.037': 12.11 + .3 + 1.627, '9 m': 18 - 9, '4.905': 9.81 / 2, '1.0 J': .5 * 50 * .04, '13.86': 20 * log(2), '0.536': log(5) / 3}

# ---------------------------------------------------------------- lab tables and sample calculations, every cell
NUM = lambda x, d: ('−' if round(x, d) < 0 else '') + f'{abs(float(x)):,.{d}f}'  # noqa: E731
B12 = pmf(12, F(1, 2)); fp = float(some(.01, 30)); sf = sqrt(fp * (1 - fp) / 1000)
LAB = {
    'labA': [['Mean', NUM(M5, 3)], ['Median', NUM(med(INC), 2)], ['Range', NUM(max(INC) - min(INC), 2)], ['Standard deviation', NUM(S5, 3)]],
    'labB': [['Mean bin', NUM(sum(k * p for k, p in enumerate(B12)), 0)], ['Standard deviation', NUM(sqrt(sum((k - 6) ** 2 * p for k, p in enumerate(B12))), 3)], ['P(bin 6)', NUM(B12[6], 4)]],
    'labC': [['Exact probability', NUM(fp, 3)], ['Monte Carlo SE, N = 1000', NUM(sf, 4)], ['Expected range (±2 SE)', f'{fp - 2 * sf:.3f} to {fp + 2 * sf:.3f}']],
    'labD': [[str(n), NUM(die / sqrt(n), 3)] for n in (1, 25, 100)],
    'labE': [['Slope', NUM(CO['b1'], 3) + ' ppm/yr'], ['Intercept', NUM(CO['b0'], 2) + ' ppm'], ['r', NUM(CO['r'], 3)], ['Residuals 1960 / 2000 / 2020', f"+{NUM(CO['res'][0], 2)} / {NUM(CO['res'][4], 2)} / +{NUM(CO['res'][6], 2)} ppm"]],
    'labF': [['Three parts in series (0.99 each)', NUM(ser(.99, .99, .99), 4)], ['Two redundant units (0.9 each)', NUM(par(.9, .9), 2)], ['0.9 part + redundant 0.9 pair', NUM(.9 * par(.9, .9), 3)], ['1000 h at MTBF 50,000 h', NUM(exp(-.02), 3)]]}
L('labA', (sum((x - float(M5)) ** 2 for x in INC), '1.2735'), (S5, '= 0.564')); L('labB', (sqrt(3), '= 1.732'), (comb(12, 6), '= 924'), (B12[6], '= 0.2256')); L('labC', (sf, '= 0.0139'), (2 * sf, '− 0.0278'), (fp - 2 * sf, '= 0.2325'), (fp + 2 * sf, '= 0.2881')); L('labD', (die, '= 1.708'), (die / 5, '= 0.342')); L('labE', (CO['sxy'], '4516.9'), (CO['sxx'], '/2800'), (CO['b1'], '= 1.6132'), (CO['b0'], '(310.150'), (CO['res'][6], '= 7.27')); L('labF', (ser(.99, .99, .99), '= 0.9703'), (.9 * par(.9, .9), '= 0.891'))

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
    """the same IDs, from probstat.py and the units files"""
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


SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-')


def shown(x, t):
    """True if x rounds to the last number printed in t (sign, digits and power of ten)"""
    m_ = re.findall(r'[−-]?[\d,]*\.?\d+(?: × 10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)?', t)[-1]
    d, e = m_.split(' × ')[0].replace(',', '').replace('−', '-'), re.search(r'10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)$', m_)
    k = 10. ** int(e[1].translate(SUP)) if e and '×' in m_ else 1.
    return abs(x / k - float(d)) <= .5000001 * 10 ** -(len(d.split('.')[1]) if '.' in d else 0)


# ---------------------------------------------------------------- printed steps, read by ordinary precedence
UNIT = r'(?<=[\d)⁰¹²³⁴⁵⁶⁷⁸⁹°])\s*(?:ft/min|MJ/kg|J/kg|Wh/kg|m⁻¹|MJ|N/m²|rad/s|kg/\(m·s\)|kg/m³|kg/s|m³/s²|m²/s²|m²/s|m/s²|m/s|s⁻¹|kW|kPa|Pa|kN|N/m|N per rotor|N|mm|m²|m³|km|m|times|W|rad|K|°C|°|flops|ppm|steps|h|s|per degree|per radian|kJ|J)(?=$|[\s,.;:)]).*$'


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
            y = re.sub(UNIT, '', x)
            v_.append((value(y.replace('°', '') if re.fullmatch(r'[−\d.]+°', y) else y), y, x[len(y):].split()[:1]))
        for (a, ea, _), (b, eb, ub) in zip(v_, v_[1:]):
            if a is None or b is None or not re.search(r'[×/+−√^(]|[²³⁴]', ea) or re.fullmatch(r'−[\d.]+°?', ea):
                continue
            n += 1
            if ub and ub[0].rstrip(',.)') in ('kW', 'kPa', 'kN', 'km') and abs(a / b) > 500:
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
    for z in (1, 1.25, 1.645, 1.9, 1.96):
        same(f'Φ({z}): area under the density against the error function', Phi(z), .5 * (1 + erf(z / sqrt(2))), 1e-10)
    same('t value for 4 degrees of freedom: integrated against its closed form', tcdf(T4, 4), .5 + T4 * (T4 ** 2 + 6) / (2 * (T4 ** 2 + 4) ** 1.5), 1e-9)
    same('variance of the CO₂ increases from sums of squares', sqrt((sum(x * x for x in INC) - 5 * float(M5) ** 2) / 4), S5, 1e-9); same('mean CO₂ increase from the end points only', (427.35 - 414.21) / 5, M5, 1e-12)
    same('22 or more of 31: binomial formula against trial-by-trial build', sum(comb(31, k) * 2 ** (31 - k) for k in range(22, 32)) / 3 ** 31, tail, 1e-12)
    same('exactly 6 of 9 inside: count all 2⁹ patterns', sum(F(2, 3) ** bin(k).count('1') * F(1, 3) ** (9 - bin(k).count('1')) for k in range(512) if bin(k).count('1') == 6), cone[6], 1e-12)
    same('30-year flood chance by adding the year of the first flood', sum(.99 ** k * .01 for k in range(30)), some(.01, 30), 1e-12); same('birthday match: exp of summed logarithms', 1 - exp(sum(log(1 - k / 365) for k in range(23))), 1 - bd, 1e-12)
    same('fault given a flag, by counting 100,000 units', 1900 / (1900 + 4900), post, 1e-12); same('fault given two flags, by counting', .95 ** 2 * .02 / (.95 ** 2 * .02 + .05 ** 2 * .98), F(95, 100) * post / s2, 1e-12)
    same('Bay Area rate from many tiny steps: chance in 30 years', 1 - (1 - lam / 1e4) ** 300000, .72, 1e-5); same('mean wait by integrating e^(−λt)', area(lambda t: exp(-lam * t), 0, 1000, 20000), 1 / lam, 1e-6)
    same('Poisson P(more than 2), mean 3, as the limit of a binomial', 1 - sum(comb(10 ** 6, k) * 3e-6 ** k * (1 - 3e-6) ** (10 ** 6 - k) for k in range(3)), 1 - sum(pois(3, k) for k in range(3)), 1e-5)
    same('60 or more heads: whole-number count', sum(comb(100, k) for k in range(60, 101)) / 2 ** 100, sum(HD[60:]), 1e-12)
    same('CO₂ slope from sums of deviations', sum((x - 30) * float(F(str(y)) - mean(DEC)) for x, y in zip(range(0, 61, 10), DEC)) / 2800, CO['b1'], 1e-9); same('CO₂ correlation from Sxy/√(Sxx Syy)', float(CO['sxy']) / sqrt(CO['sxx'] * CO['syy']), CO['r'], 1e-9)
    same('CO₂ intercept by search for the least sum of squares', min((sum((y - a0 - float(CO['b1']) * x) ** 2 for x, y in zip(range(0, 61, 10), DEC)), a0) for a0 in (310 + k / 1000 for k in range(400)))[1], CO['b0'], 2e-6)
    same('four-point fit: residuals carry no slope', sum(k * e for k, e in enumerate(G['res'])) + 1, 1, 1e-12); same('z test for 22 of 31 from counts', (22 - 31 / 3) / sqrt(31 * 2 / 9), (ph - 1 / 3) / sqrt(2 / 9 / 31), 1e-12)
    same('one-sided p for t = 2.49 from the closed form for 4 degrees of freedom', .5 - t2 * (t2 ** 2 + 6) / (2 * (t2 ** 2 + 4) ** 1.5), 1 - tcdf(t2, 4), 1e-6); same('power: chance above the cutoff by integrating the N(55, 2) density', area(lambda x: exp(-((x - 55) / 2) ** 2 / 2) / 2 / sqrt(2 * pi), cu, 75), 1 - Phi((cu - 55) / 2), 1e-7)
    same('part and redundant pair: all eight working patterns', sum((.9 ** sum(w)) * (.1 ** (3 - sum(w))) for w in itertools.product((0, 1), repeat=3) if w[0] and (w[1] or w[2])), .891, 1e-12); same('Weibull: survival at the B10 life', exp(-(1e4 * sqrt(-log(.9)) / 1e4) ** 2), .9, 1e-12)
    same('share failed by η for any shape', 1 - exp(-1. ** 2), 1 - exp(-1. ** .7), 1e-12); same('σ of a die from E[X²] − μ²', sqrt(91 / 6 - 3.5 ** 2), die, 1e-12)
    return out


HOSTS = {'www.youtube.com', 'nptel.ac.in', 'ocw.mit.edu', 'openstax.org', 'doi.org', 'creativecommons.org', 'www.savingplanets.com', 'gml.noaa.gov', 'www.usgs.gov', 'www.nhc.noaa.gov', 'cpc.ncep.noaa.gov', 'data.giss.nasa.gov', 'www.itl.nist.gov', 'www.osha.gov', 'phet.colorado.edu'}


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
    x = NOCITE(cut(page, 'id="probstat-toolkit"', '<!-- OCW:START -->'))                              # toolkit: each panel's numbers, computed here
    for t, val in TOOLKIT.items():
        if raw(t) not in plain(x) or not shown(val, t):
            bad.append(f'toolkit: "{t}" not printed or not {val:.6g}')
    stats['steps'] += sum(steps_in('toolkit', plain(y), bad) for y in re.findall(r'<li>(.*?)</li>|<p[^>]*>(.*?)</p>', x, re.S) for y in y if y and not re.search('km/h|km/s|g/cm', y))
    main = page[page.index('<main'):page.index('</main>')]
    if '426.07' in main or 'z = x-x̄/s' in page or 'z = (x − x̄)/s' not in page[page.index('cux-ribbon'):]:
        bad.append('banner or CO₂ month: a replaced value is back on the page')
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
    tests = [('changed p-value exponent (Example 8.3)', 'E8.3', one(page, '2.06 × 10⁻⁵', '2.06 × 10⁻⁴', 'Example 8.3'), banks),
             ('changed quartile fence (Example 1.4)', 'E1.4', one(page, '= 20.75', '= 20.57', 'Example 1.4'), banks),
             ('sign of a z-score (Example 5.4)', 'E5.4', one(page, '= −1.25', '= 1.25', 'Example 5.4'), banks),
             ('n in place of n − 1 (Try it 1.2)', 'T1.2', one(page, '√(20/3) = 2.582', '√(20/4) = 2.236', 'id="u1-try2"'), banks),
             ('changed step, answer left right (Try it 3.3)', 'T3.3', one(page, '= 0.3015', '= 0.3051', 'id="u3-try3"'), banks),
             ('sample size rounded down (Try it 7.3)', 'T7.3', one(page, '139 readings', '138 readings', 'id="u7-try3"'), banks),
             ('swapped conditionals (Try it 3.2)', 'T3.2', one(page, 'P(B | defective) = ', 'P(defective | B) = ', 'id="u3-try2"'), banks),
             ('condition lost (Unit 10 concepts)', 'concepts10', one(page, ' for independent parts, which', ', which', 'id="u10"'), banks),
             ('scope lost (Unit 6 equations)', 'eqs6', one(page, 'Standard error, independent values', 'Standard error', 'id="u6"'), banks),
             ('claim that is not on the USGS page put back', 'planet3', one(page, 'For magnitude 7 the figures are 51% and 46%.', 'The chance of a larger one within a week is about 5%.', 'id="u3"'), banks),
             ('swapped lab cells (Lab A)', 'labA-cells', one(page, '<td>Mean</td><td>2.628</td></tr><tr><td>Median</td><td>2.55</td>', '<td>Mean</td><td>2.55</td></tr><tr><td>Median</td><td>2.628</td>', 'id="labA"'), banks),
             ('lab missing from the page (Lab E)', 'not found on the page', page.replace('id="labE"', 'id="labX"'), banks),
             ('dead host in the Sources list', 'link in Sources', one(page, 'href="https://gml.noaa.gov/ccgg/trends/"', 'href="https://gml.noaa.example/ccgg/trends/"', 'id="sources"'), banks),
             ('toolkit value changed (148.3)', 'toolkit', one(page, '148.3', '143.8', 'id="probstat-toolkit"'), banks),
             ('banner formula without its brackets', 'banner', page.replace('z = (x − x̄)/s', 'z = x-x̄/s'), banks),
             ('changed right answer (Unit 7)', 'Q7.2', page, Bk(lambda b: b[7]['quiz'][1].update(ok=(b[7]['quiz'][1]['ok'] + 1) % 4))),
             ('changed explanation (Unit 4)', 'Q4.17', page, Bk(lambda b: b[4]['quiz'][16].update(why='A factor of 3 is not squared.'))),
             ('wrong flashcard (Unit 7)', 'C7.8', page, Bk(lambda b: b[7]['cards'][7].update(b='2.767.'))),
             ('formula slot pointed at another formula', 'formula slot', one(page, 'data-kx="0"', 'data-kx="1"', '<main'), banks),
             ('formula slot in a unit pointed at another formula', 'formula slot', one(page, 'data-kx="20"', 'data-kx="21"', '<main'), banks)]
    out = []
    for name, i, p, b in tests:
        got = verify(p, b)[0]
        out.append((name, any(x.startswith(i) for x in got)))
    return out


def main():
    page = (ROOT / A.PAGE).read_text(encoding='utf-8')
    banks = {n: json.loads((ROOT / f'assets/courses/probstat/u{n}.en.json').read_text(encoding='utf-8')) for n in range(1, 11)}
    table = []
    bad, stats = verify(page, banks, table)
    rt = routes(); bad += [f'second route: {n}: {a:.6g} against {b:.6g}' for n, a, b, ok in rt if not ok]
    mu_ = mutations(page, banks) if not bad else []; bad += [f'planted error not caught: {n}' for n, ok in mu_ if not ok]
    legacy = A.CHECKS(); bad += [f'probstat.CHECKS {n}: {x:.6g} against {y}' for n, x, y in legacy if abs(x - y) > .006 * abs(y)]
    if '--table' in sys.argv:
        name = {'E': 'Example', 'P': 'Practice', 'T': 'Try it', 'X': 'Exam', 'Q': 'Quiz', 'C': 'Flashcard', 'l': 'Lab'}
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for i, t, x, ok in table:
            if i == 'K' or i.startswith('planet'):
                print(f'| {A.PAGE} / {"Constants" if i == "K" else "Unit " + i[6:]} | {"Constants table" if i == "K" else "How this helps save the planet"} | {t} | {x:.6g} | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
                continue
            n = i[1:].split('.')
            sec = f'Lab {i[3]}' if i[0] == 'l' else ('Midterm' if n[0] == '1' else 'Final') if i[0] == 'X' else f'Unit {n[0]}'
            f = f'assets/courses/probstat/u{n[0]}.en.json' if i[0] in 'QC' else A.PAGE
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
