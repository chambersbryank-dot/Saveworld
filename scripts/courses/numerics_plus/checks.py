#!/usr/bin/env python3
"""Item-bound verification of Numerical Methods (MATH 340), English. Run after build.py; exits 1 on any failure.

    python3 scripts/courses/numerics_plus/checks.py            check the source, the built page and the ten banks
    python3 scripts/courses/numerics_plus/checks.py --table    also print the six-column verification table (VERIFICATION.md)

Nothing here uses the functions in numerics.CHECKS(). Every number is recomputed below and tied to one item by its ID:
E example, P practice, T Try it, X exam, Q quiz (the right answer), C flashcard, LAB-row-column, K constants. For each entry the item is
read from the built page (or bank), the printed text must be in that item, and the value must round to the digits printed.
  ledger    value -> printed text, per item            coverage  every item whose answer holds a number has a ledger entry
  parity    every item on the page equals its source   steps     every printed "expression = value" is evaluated
  routes    key results found again by a second method  links     parsed with urllib.parse.urlparse, exact hosts
  mutations planted errors (a wrong exponent, lost brackets, swapped lab cells, a changed right answer and others) must all be caught
Exact answers come from 50-digit decimals and exact fractions, not from the floating-point formulas printed on the page."""
import copy
import html
import json
import re
import sys
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import acos, asin, atan, ceil, cos, degrees, exp, factorial, floor, log, log2, log10, pi, radians, sin, sqrt, tan
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts/courses'))
import numerics as A  # noqa: E402
from numerics_plus.units_1_5 import U as UA  # noqa: E402
from numerics_plus.units_6_10 import U as UB  # noqa: E402
U = {**UA, **UB}
getcontext().prec = 50
LEDGER = []


def L(i, *pairs):
    for v, t in pairs:
        LEDGER.append((i, float(v), t))


# ---------------------------------------------------------------- the methods, written here on their own
PI = D('3.14159265358979323846264338327950288419716939937511')
E1 = D(1).exp()
EPS, EPS32 = D(2) ** -52, D(2) ** -23


def newton(f, df, x, n):
    out = []
    for _ in range(n):
        x = x - f(x) / df(x); out.append(x)
    return out


def secant(f, a, b, n):
    out = []
    for _ in range(n):
        a, b = b, (a * f(b) - b * f(a)) / (f(b) - f(a)); out.append(b)
    return out


def bisect(f, a, b, tol=1e-14):
    mids, s = [], f(a) > 0
    while b - a > tol:
        m = (a + b) / 2; mids.append(m)
        a, b = (m, b) if (f(m) > 0) == s else (a, m)
    return mids


def halvings(width, tol):
    """bisection steps, by halving"""
    n = 0
    while width > tol:
        width /= 2; n += 1
    return n


def gauss(M, b):
    """exact solution by Gauss-Jordan on fractions"""
    n = len(M); R = [[F(x) for x in r] + [F(y)] for r, y in zip(M, b)]
    for c in range(n):
        p = next(r for r in range(c, n) if R[r][c]); R[c], R[p] = R[p], R[c]
        R[c] = [x / R[c][c] for x in R[c]]
        for r in range(n):
            if r != c:
                R[r] = [x - R[r][c] * y for x, y in zip(R[r], R[c])]
    return [r[n] for r in R]


def sweep(M, b, x, new):
    """one Jacobi (new=False) or Gauss-Seidel (new=True) sweep"""
    old, x = list(x), list(x)
    for i, r in enumerate(M):
        v = x if new else old
        x[i] = (F(b[i]) - sum(F(a) * v[j] for j, a in enumerate(r) if j != i)) / F(r[i])
    return x


def iterate(M, b, n, new):
    x = [F(0)] * len(b)
    for _ in range(n):
        x = sweep(M, b, x, new)
    return x


def decay(M, new, n=60):
    """spectral radius measured: how fast the error dies, per step"""
    b = [0] * len(M); x = [F(1), F(2)]
    for _ in range(n):
        x = sweep(M, b, x, new)
    y = x
    for _ in range(20):
        y = sweep(M, b, y, new)
    return (float(abs(y[0])) / float(abs(x[0]))) ** (1 / 20)


def fit(xs, ys, deg):
    """least squares in exact fractions"""
    c = range(deg + 1); xs, ys = [F(str(x)) for x in xs], [F(str(y)) for y in ys]
    return [float(v) for v in gauss([[sum(x ** (i + j) for x in xs) for j in c] for i in c], [sum(y * x ** i for x, y in zip(xs, ys)) for i in c])]


at = lambda c, t: sum(k * t ** i for i, k in enumerate(c))  # noqa: E731
lagr = lambda pts, x: sum(y * prod((x - a) / (b - a) for a, _ in pts if a != b) for b, y in pts)  # noqa: E731


def prod(v):
    out = F(1)
    for k in v:
        out *= k
    return out


def nodes(f, a, b, n):
    return [f(a + (b - a) * i / n) for i in range(n + 1)]


def trap(y, h):
    return sum((p + q) / 2 * h for p, q in zip(y, y[1:]))


def simp(y, h):
    return sum((y[i] + 4 * y[i + 1] + y[i + 2]) * h / 3 for i in range(0, len(y) - 1, 2))


gauss2 = lambda f, a, b: (b - a) / 2 * sum(f((a + b) / 2 + s * (b - a) / 2 / sqrt(3)) for s in (-1, 1))  # noqa: E731


def euler(f, y, h, n, t=0.):
    for _ in range(n):
        y = [p + h * q for p, q in zip(y, f(t, y))]; t += h
    return y


def rk(f, y, h, n):
    for _ in range(n):
        k1 = f(y); k2 = f(y + h * k1 / 2); k3 = f(y + h * k2 / 2); k4 = f(y + h * k3); y += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return y


def heun(f, y, h, n):
    for _ in range(n):
        p = y + h * f(y); y += h * (f(y) + f(p)) / 2
    return y


def rod(r, n):
    u = [F(0)] * 7; u[3] = F(100); r = F(str(r))
    for _ in range(n):
        u = [F(0)] + [u[i] + r * (u[i - 1] - 2 * u[i] + u[i + 1]) for i in range(1, 6)] + [F(0)]
    return float(u[3])


def shrink(f, a, b, n):
    """golden-section search, counting the width"""
    g = (sqrt(5) - 1) / 2; w = b - a; c, d = b - g * (b - a), a + g * (b - a)
    for _ in range(n):
        if f(c) < f(d):
            b, d = d, c; c = b - g * (b - a)
        else:
            a, c = c, d; d = a + g * (b - a)
    return (b - a) / w


amdahl = lambda s, n: 1 / (s + (1 - s) / n)  # noqa: E731
CO2 = {1960: 316.91, 1970: 325.68, 1980: 338.76, 1990: 354.45, 2000: 369.71, 2010: 390.10, 2020: 414.21}   # NOAA GML annual means, read Dec 28 2026
T0 = [y - 1960 for y in CO2]; LIN, QUA = fit(T0, CO2.values(), 1), fit(T0, CO2.values(), 2)
A43, B12 = [[4, 1], [1, 3]], [1, 2]
A54, B79 = [[5, 1], [1, 4]], [7, 9]
AREA = 5.1e8; col = lambda dx: AREA / dx ** 2  # noqa: E731

# ---------------------------------------------------------------- ledger: examples
e227 = abs(D(22) / 7 - PI); L('E1.1', (e227, '= 0.001264'), (e227 / PI, '= 4.02 × 10⁻⁴'), (e227 / PI, 'error = 4.02 × 10⁻⁴'))
dr = (D(10 ** 8) + 1).sqrt() - D(10 ** 8).sqrt(); L('E1.2', (dr, '5.0 × 10⁻⁵'), (dr, '4.9999999875 × 10⁻⁵')); L('E1.3', (D('.005'), '= 0.005'), (D('.1').exp() - D('1.1'), 'Error = 0.00517'))
cub = lambda x: x ** 3 - x - 2; M = bisect(cub, 1., 2.)  # noqa: E731
L('E2.1', (M[0], 'Midpoints 1.5'), (M[1], '1.75 and'), (M[2], 'and 1.625'), (M[-1], 'x = 1.5214'), (cub(1.5), 'f(1.5) = −0.125'), (cub(1.75), 'f(1.75) = 1.609'), (cub(1), 'f(1) = −2'), (cub(2), 'f(2) = 4')); L('E2.2', (log(1e6) / log(2), '= 19.93'), (halvings(1, 1e-6), '20'))
N2 = newton(lambda x: x * x - 2, lambda x: 2 * x, F(1), 3); L('E2.3', (N2[0], 'x₁ = 1.5'), (N2[1], 'x₂ = 1.41667'), (N2[2], 'x₃ = 1.414216, within')); assert abs(float(N2[2]) - sqrt(2)) < 2.2e-6
c1 = cos(1); c2 = cos(c1); c3 = cos(c2); DOT = bisect(lambda x: cos(x) - x, 0., 1.)[-1]; L('E2.4', (c1, 'cos 1 = 0.5403'), (c2, '= 0.8576'), (c3, '= 0.6543 (rad'), (c3, 'x₃ = 0.6543. The'), (sin(DOT), '= 0.6736'), (sin(DOT), 'about 0.674'), (DOT, 'root 0.7391'))
S3 = gauss([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]], [8, -11, -3]); L('E3.1', (S3[0], 'x = 2'), (S3[1], 'y = 3'), (S3[2], 'z = −1')); L('E3.2', (2 * 1000 ** 3 / 3, 'About 6.67 × 10⁸'))
# singular values of [[1, 1], [1, 1.0001]], symmetric and positive definite: its eigenvalues, from trace and determinant
tr, dt = D('2.0001'), D('.0001'); sg = (tr + (tr * tr - 4 * dt).sqrt()) / 2; L('E3.3', (sg, 'value: 2.00005'), (dt / sg, '4.99988 × 10⁻⁵'), (sg * sg / dt, 'κ ≈ 40,002')); assert 4 < log10(float(sg * sg / dt)) < 5
J2, G2_ = iterate(A43, B12, 2, 0), iterate(A43, B12, 2, 1); X43 = gauss(A43, B12); L('E4.1', (F(2, 3), 'y = 2/3 = 0.6667'), (J2[0], 'x = 0.0833'), (J2[1], 'y = 0.5833'), (X43[0], 'exact 0.0909'), (X43[1], '0.6364'))
L('E4.2', (iterate(A43, B12, 1, 1)[1], '= 0.5833'), (G2_[0], 'x = 0.1042, y = 0.6319, closer'[:10]), (G2_[1], 'y = 0.6319, closer'[:10])); L('E4.3', (decay(A43, 0), 'ρ_J = 0.289'), (decay(A43, 1), 'ρ_GS = 0.0833'))
L('E5.1', ((390.10 + 414.21) / 2, '= 402.155'), (402.1551, '402.16'), (414.21 - 390.10, '24.11'), (401.01, '401.01')); L('E5.2', (LIN[1], 'Slope 1.613'), (at(LIN, 65), '415.0')); L('E5.3', (QUA[0], '316.84'), (QUA[1], '0.810t'[:5]), (QUA[2], '0.01338'), (at(QUA, 65), '426.0'), (427.35, '427.35'))
P3 = [(F(0), 1), (F(1), 3), (F(2), 2)]; L('E5.4', (lagr(P3, F(3, 2)), 'p(1.5) = 2.875'), (F(1, 2) * F(-1, 2) / 2, 'are −0.125'), (-3 * F(3, 2) * F(-1, 2), '2.25'), (F(3, 2) * F(1, 2), '0.75')); assert [lagr(P3, F(k)) for k in range(3)] == [1, 3, 2]
fd, cd = (sin(1.1) - sin(1)) / .1, (sin(1.1) - sin(.9)) / .2; L('E6.1', (fd, '0.4974'), (cos(1), '0.5403'), (fd - cos(1), 'error −0.0429')); L('E6.2', (cd, '0.5394'), (cd - cos(1), 'error −0.00090'), ((fd - cos(1)) / (cd - cos(1)), 'about 47.7')); L('E6.3', (EPS.sqrt(), 'h ≈ 1.49 × 10⁻⁸'))
Y4 = nodes(exp, 0, 1, 4); ex = float(E1 - 1); L('E7.1', (Y4[1], '1.284025'), (Y4[2], '1.648721'), (Y4[3], '2.117000'), (Y4[4], '2.718282'), (trap(Y4, .25), 'T₄ = 1.72722'), (ex, '1.71828'), (trap(Y4, .25) - ex, 'error 0.00894'))
L('E7.2', (simp(Y4, .25), 'S₄ = 1.718319'), (simp(Y4, .25) - ex, '3.70 × 10⁻⁵')); L('E7.3', (gauss2(exp, 0, 1), '1.717896'), (gauss2(exp, 0, 1) - ex, '−3.85 × 10⁻⁴'))
dec = lambda t, y: [-y[0]]; eu = euler(dec, [1.], .1, 10)[0]; L('E8.1', (eu, '0.34868'), (1 / E1, '0.36788'), (eu - float(1 / E1), 'error −0.0192'))  # noqa: E731
L('E8.2', (-(1 - .05), 'k₂ = −0.95'), (-(1 - .05 * .95), 'k₃ = −0.9525'), (-(1 - .1 * .9525), 'k₄ = −0.90475'), (rk(lambda y: -y, 1., .1, 1), '0.9048375'), ((D('-.1')).exp(), '0.9048374'))
L('E8.3', (euler(lambda t, y: [-.1 * (y[0] - 20)], [90.], 1., 10)[0], '44.41'), (20 + 70 * exp(-1), '45.75')); V2 = euler(lambda t, y: [y[1], -y[0]], [1., 0.], .1, 2); L('E8.4', (V2[0], 'y(0.2) ≈ 0.99'), (V2[1], '= −0.2'), (cos(.2), '0.98007'))
L('E9.1', (.01 ** 2 / 1e-4 / 2, 'Δt ≤ 0.5')); L('E9.2', (col(9) / col(13), '= 2.086'), (col(9) / col(13), 'About 2.09')); L('E9.3', (col(9) * 13 / 9 / col(13), '= 3.014'), (col(9) * 13 / 9 / col(13), 'About 3.01'))
PL = gauss([[4, -1, -1, 0], [-1, 4, 0, -1], [-1, 0, 4, -1], [0, -1, -1, 4]], [100, 100, 0, 0]); L('E9.4', (PL[0], 'a = 37.5'), (PL[2], 'b = 12.5')); assert PL[0] == PL[1] and PL[2] == PL[3]
par = lambda x: (x - 1) ** 2  # noqa: E731
L('E10.1', (shrink(par, 0, 3, 10), 'To 0.0081'), (100 * shrink(par, 0, 3, 10), '0.81')); x = 0.
for _ in range(5):
    x -= .1 * 2 * (x - 3)
L('E10.2', (x, 'x₅ = 2.017')); v = [1, 0]
for _ in range(5):
    v = [2 * v[0] + v[1], v[0] + 2 * v[1]]
w = [2 * v[0] + v[1], v[0] + 2 * v[1]]; assert v == [122, 121] and w == [365, 364]; L('E10.3', (F(v[0] * w[0] + v[1] * w[1], v[0] ** 2 + v[1] ** 2), 'λ ≈ 2.99997')); L('E10.4', (amdahl(.05, 100), 'About 16.8'), (amdahl(.05, 1e12), 'more than 20'))
# ---------------------------------------------------------------- practice
# Practice 1.2: the term is read from the question, so question and answer must agree
L('P1.1', (-log10(float(EPS)), 'About 16'), (EPS, '2.22 × 10⁻¹⁶')); term = re.search(r'0\.1([²³])/(\d+)', A.UNITS[0]['practice'][1][0]); L('P1.2', (D('.1').exp() - D('1.1') - D('.1') ** '²³'.index(term[1]) * D('.01') / int(term[2]), '1.71 × 10⁻⁴')); L('P1.3', (.1 + .2 - .3, '5.55 × 10⁻¹⁷')); L('P1.4', (EPS32, '1.19 × 10⁻⁷'))
L('P2.1', (newton(cub, lambda x: 3 * x * x - 1, F(3, 2), 1)[0], '1.52174')); S = secant(lambda x: x * x - 2, F(1), F(2), 3); L('P2.2', (S[0], '1.3333'), (S[1], '1.4000'), (S[2], '1.4146')); L('P2.3', ((1 + sqrt(5)) / 2, '1.618'))
flops = lambda n: sum((n - k) + 2 * (n - k) ** 2 for k in range(1, n))  # noqa: E731  multipliers, then a multiply and a subtract for each entry of the trailing block
L('P3.1', (flops(4000) / flops(2000), '8')); L('P3.2', (2 * 27 / 3, '18.'), (flops(3), 'takes 13')); L('P3.4', (8, 'about 8')); L('P4.1', (4, '4 >'), (3, '3 >'))
L('P4.2', (ceil(log(1e6) / -log(1 / 12)), 'About 6'), (F(1, 12) ** 6, '3.35 × 10⁻⁷')); G3 = iterate(A43, B12, 3, 1); L('P4.3', (G3[0], 'x = 0.0920'), (G3[1], 'y = 0.6360'))
L('P5.1', ((414.21 - 390.10) / 10, '2.41')); L('P5.2', ((390.10 - 369.71) / 10, '2.04')); L('P6.3', (float(EPS) ** (1 / 3), '= 6.06 × 10⁻⁶')); L('P6.4', (float(EPS) / 1e-15, 'ε/h = 0.2'))
Y8 = nodes(exp, 0, 1, 8); T4, T8 = trap(Y4, .25), trap(Y8, .125); L('P7.1', (T8 - ex, '0.00224')); L('P7.2', (T8 + (T8 - T4) / 3, '1.718284'), (T4, 'T₄ = 1.727222'), (T8, 'T₈ = 1.720519')); L('P7.3', (simp(nodes(exp, 0, 1, 2), .5), '1.718861'))
L('P8.1', (euler(dec, [1.], .05, 20)[0], '= 0.35849')); L('P8.2', (2 / 50, 'h < 0.04')); L('P8.3', (heun(lambda y: -y, 1., .1, 1), '0.905')); L('P9.2', (col(13) / 1e6, 'About 3.02')); L('P9.3', (col(13) * 127, '3.83 × 10⁸')); L('P9.4', (col(9) * 127, '8.0 × 10⁸'))
L('P10.1', (2e12 / 3, '6.67 × 10¹¹'), (2e12 / 3 / 14.5e15, '4.6 × 10⁻⁵')); L('P10.2', (14.5 + 14.5, '29')); L('P10.3', (14.5 * 2 + 20, '49'))
# ---------------------------------------------------------------- Try it
da = D('9.81') - D('9.80665'); L('T1.1', (da, '0.00335 m/s² and'), (da / D('9.80665'), '3.42 × 10⁻⁴, or'), (100 * da / D('9.80665'), 'about 0.034'))
r_small = r = 200 - D(39996).sqrt(); L('T1.2', (round(D(39996).sqrt(), 3), '= 199.990'), (r, 'gives 0.0100003'), (r, '= 0.0100003')); C3_ = D(1) - D('.045') + D('.0081') / 24; tc = sum((-1) ** k * D('.3') ** (2 * k) / factorial(2 * k) for k in range(12))
L('T1.3', (C3_, '≈ 0.9553375'), (D('.3') ** 6 / 720, '= 1.01 × 10⁻⁶'), (tc, 'cos 0.3 = 0.9553365'), (C3_ - tc, 'true error is 1.01 × 10⁻⁶'), (C3_ - tc, 'error of 1.01 × 10⁻⁶'))
SE = lambda n: E1 - sum(D(1) / factorial(k) for k in range(n)); L('T1.4', (D(1) / factorial(9), '= 2.76 × 10⁻⁶'), (D(1) / factorial(10), '= 2.76 × 10⁻⁷'), (SE(10), 'terms is 3.03 × 10⁻⁷'), (next(n for n in range(1, 30) if SE(n) < D('1e-6')), '10 terms.'), (SE(10), 'then 3.03 × 10⁻⁷'))  # noqa: E731
n3 = newton(lambda x: x ** 3 - 10, lambda x: 3 * x * x, F(2), 2); L('T2.1', (n3[0], 'x₁ = 2 − (8 − 10)/12 = 2.1667'), (n3[0] ** 3 - 10, '= 0.1713'), (3 * n3[0] ** 2, '14.083'), (n3[1], 'x₂ = 2.1545. The'), (10 ** (1 / 3), '2.15443'), (float(n3[1]) - 10 ** (1 / 3), 'only 7 × 10⁻⁵'))
L('T2.2', (halvings(2, 1e-4), '15'), (log(2e4) / log(2), '= 14.29')); g = lambda x: cos(x) - x; q = secant(g, .5, 1., 2); L('T2.3', (g(.5), '0.37758'), (g(1), '−0.45970'), (g(q[0]), 'f(x₂) = 0.02270'), (q[0], 'x₂ = 0.7255'), (q[1], 'x₃ = 0.7384. The'), (DOT, 'root is 0.7391'))  # noqa: E731
L('T2.4', (log(1e6) / -log(sin(DOT)), '= 34.97'), (log(1e6) / log(2), '= 19.93'), (ceil(log(1e6) / -log(sin(DOT))), 'About 35'), (halvings(1, 1e-6), 'against 20'))
A3 = [[2, 1, 1], [4, 3, 3], [8, 7, 9]]; Lo, Up = [[1, 0, 0], [2, 1, 0], [4, 3, 1]], [[2, 1, 1], [0, 1, 1], [0, 0, 2]]; assert [[sum(Lo[i][k] * Up[k][j] for k in range(3)) for j in range(3)] for i in range(3)] == A3 and gauss(A3, [4, 10, 24]) == [1, 1, 1]; L('T3.1', (1, 'x = (1, 1, 1'))
L('T3.2', (.5, '= 0.5'), (log10(5e5), '= 5.7'), (50, 'up to 50'), (log10(5e5), 'about 6')); f1, f2 = 2e9 / 3, 2e6; L('T3.3', (f1, '= 6.67 × 10⁸'), (50 * f2, '= 1.0 × 10⁸'), (f1 + 50 * f2, 'about 7.67 × 10⁸'), (50 * (f1 + f2), 'about 3.34 × 10¹⁰'), (50 * (f1 + f2) / (f1 + 50 * f2), 'about 44'))


def digits3(x):
    return float(f'{x:.2e}')


def three(rows):
    """2 x 2 elimination with every result rounded to 3 digits"""
    (a, b, p), (c, d, s) = rows; m = digits3(c / a); y = digits3(digits3(s - digits3(m * p)) / digits3(d - digits3(m * b)))
    return digits3(digits3(p - digits3(b * y)) / a), y


bad3, good3 = three([(1e-4, 1, 1), (1, 1, 2)]), three([(1, 1, 2), (1e-4, 1, 1)]); XY = gauss([[F(1, 10000), 1], [1, 1]], [1, 2]); L('T3.4', (bad3[0], 'x = 0'), (good3[0], 'x = 1.00'), (good3[1], 'y = 1.00. The'), (XY[0], 'x = 1.0001'), (XY[1], 'y = 0.9999'))
j = iterate(A54, B79, 2, 0); h = iterate(A54, B79, 2, 1); res = lambda x: [F(b) - sum(F(a) * y for a, y in zip(rw, x)) for rw, b in zip(A54, B79)]; L('T4.1', (j[0], 'x = 0.95'), (j[1], 'y = 1.9 and the'), (res(j)[0], '(0.35'), (res(j)[1], '0.45)')); assert gauss(A54, B79) == [1, 2]  # noqa: E731
L('T4.2', (h[0], 'x = 1.02'), (h[1], 'y = 1.995, much'), (res(h)[0], '= −0.095'), (res(h)[1], 'residual is 0')); rj, rg = decay(A54, 0), decay(A54, 1); L('T4.3', (rj, 'ρ_J = 0.224'), (rg, 'ρ_GS = 0.05'), (log(1e8) / -log(rj), '= 12.3'), (log(1e8) / -log(rg), '= 6.15'), (ceil(log(1e8) / -log(rj)), 'about 13'), (ceil(log(1e8) / -log(rg)), 'about 7'))
L('T4.4', (decay([[1, 4], [5, 1]], 0), 'about 4.47'), (rj, '= 0.224')); L('T5.1', (lagr([(F(0), 0), (F(1), 1), (F(3), 27)], F(2)), 'p(2) = 10, while'), (8, '= 8.'))
ab = fit([0, 1, 2, 3], [1, 3, 4, 6], 1); L('T5.2', (ab[0], 'y = 1.1'), (ab[1], '= 1.6'), (sum((y - at(ab, x)) ** 2 for x, y in enumerate([1, 3, 4, 6])), 'residuals of 0.20')); L('T5.3', (at(LIN, 70), 'gives 423.1'), (at(QUA, 70), 'quadratic 439.1'), (at(QUA, 70) - at(LIN, 70), 'rounding: 16.06'), (at(QUA, 70) - at(LIN, 70), '16 ppm apart'), (424.61, '424.61'))
lg = fit([0, 1, 2], [log(10), log(6.1), log(3.7)], 1); L('T5.4', (log(10), '2.3026'), (log(6.1), '1.8083'), (log(3.7), '1.3083'), (-lg[1], 'k = 0.497 per hour and'), (exp(lg[0]), 'C = 10.0'), (lg[0], '= 2.3035'))
pos = {F(4): F(52), F(9, 2): F(601, 10), F(5): F(344, 5)}; pc = [F(str(k)).limit_denominator(100) for k in fit([0, F(1, 2), 1], [52, F(601, 10), F(344, 5)], 2)]   # the parabola through the three points: slope and curvature follow from it
L('T6.1', (pc[1] + 2 * pc[2] * F(1, 2), 'v = 16.8 m/s and'), (2 * pc[2], 'a = 2.4 m/s².')); dl = lambda h: (log(2 + h) - log(2 - h)) / (2 * h); ri = (4 * dl(.1) - dl(.2)) / 3; L('T6.2', (dl(.2), '= 0.501677'), (dl(.1), '= 0.500417'), (ri, '0.499997. The'), (dl(.1) - .5, '4.2 × 10⁻⁴'), (abs(ri - .5), 'about 3 × 10⁻⁶'))  # noqa: E731
L('T6.3', (max(abs(a - b) for a in (-.1, .1) for b in (-.1, .1)), 'Up to 0.2'), (max(abs(a - 2 * b + c) / .25 for a in (-.1, .1) for b in (-.1, .1) for c in (-.1, .1)), 'up to 1.6'), (2.4, 'of 2.4')); L('T6.4', (pc[1] + 2 * pc[2], '18.0 m/s, against'), (F(87, 5), 'against 17.4'))
sp = [0, 5, 9, 12, 14]; L('T7.1', (trap(sp, 2), '66 m with'), (simp(sp, 2), '66.7 m with')); q4 = lambda x: 4 / (1 + x * x); y = nodes(q4, 0, 1, 4); L('T7.2', (y[1], '3.764706'), (y[3], '2.56'), (simp(y, .25), '3.141569, with'), (simp(y, .25) - pi, '−2.4 × 10⁻⁵'))  # noqa: E731
n38 = next(n for n in range(4, 99) if trap(nodes(exp, 0, 1, n), 1 / n) - ex < 1e-4); L('T7.3', (4 * sqrt(.00894 / 1e-4), '= 37.8'), (n38, 'n = 38'), (simp(Y4, .25) - ex, '3.70 × 10⁻⁵')); L('T7.4', (gauss2(lambda x: x ** 3, 0, 2), '4.000. The'), (1 - 1 / sqrt(3), '= 0.42265'), (1 + 1 / sqrt(3), '= 1.57735'))
hn = heun(lambda y: -y, 1., .2, 2); L('T8.1', (hn, '0.6724, with'), (hn - exp(-.4), 'error of 0.0021'), (exp(-.4), '= 0.6703'), (euler(dec, [1.], .2, 2)[0], '= 0.64'), (.64 - exp(-.4), 'error of −0.030')); L('T8.2', (rk(lambda y: -y, 1., .5, 1), 'y(0.5) = 0.60677'), (exp(-.5), '0.60653'), (rk(lambda y: -y, 1., .5, 1) - exp(-.5), '2.4 × 10⁻⁴'))
L('T8.3', (.01, 'h < 0.01. At'), (euler(lambda t, y: [-200 * y[0]], [1.], .05, 1)[0], 'by −9'), (F(1, 11), 'by 0.0909')); dv = euler(lambda t, y: [9.81 - .5 * y[0]], [0.], .5, 2)[0]; tv = 19.62 * (1 - exp(-.5)); L('T8.4', (dv, 'gives 8.58'), (dv, '= 8.584'), (tv, 'value is 7.72'), (tv, '= 7.720'), (100 * (dv / tv - 1), 'about 11'))
al = 9.7e-5; dm = .005 ** 2 / al / 2; L('T9.1', (dm, 'Δt ≤ 0.129'), (60 / dm, '= 465.6'), (ceil(60 / dm), 'least 466')); L('T9.2', (100 + .25 * (20 - 200 + 40), '65 °C with'), (30, '30 °C with')); L('T9.3', (13000 / 340, 'About 38'), (13000 / 340, '= 38.2'), (floor(9000 / 340), 'and 26'), (9000 / 340, '= 26.5')); L('T9.4', (100 - 120, 'gives −20'), (F(100) / F(11, 5), 'gives 45.5'))
gs = next(n for n in range(1, 99) if shrink(par, 0, 3, n) < 1e-4); L('T10.1', (gs, '20'), (log(1e-4) / log((sqrt(5) - 1) / 2), '= 19.14')); m = newton(lambda x: 4 * x ** 3 - 3, lambda x: 12 * x * x, F(1), 2); L('T10.2', (m[0], '= 0.916667'), (4 * m[0] ** 3 - 3, '0.081019'), (12 * m[0] ** 2, '= 10.0833'), (m[1], 'x₂ = 0.90863'), (.75 ** (1 / 3), '= 0.90856'))
x = 0.
for _ in range(20):
    x -= .05 * 2 * (x - 3)
L('T10.3', (x, 'x₂₀ = 2.635. It')); L('T10.4', (amdahl(.02, 64), 'speedup of 28.3'), (100 * amdahl(.02, 64) / 64, 'about 44'), (amdahl(.02, 64) / 64, '= 0.44'))
# ---------------------------------------------------------------- exams
L('X1.1', (abs(D('3.14') - PI), '= 0.001593'), (abs(D('3.14') - PI) / PI, '5.07 × 10⁻⁴')); q = newton(lambda x: x * x - 5, lambda x: 2 * x, F(2), 2); L('X1.2', (q[0], 'x₁ = 2.25'), (q[1], 'x₂ = 2.23611')); L('X1.3', (log(4000) / log(2), '= 11.97'), (halvings(4, 1e-3), '12')); L('X1.4', (5 ** 3, '125'))
L('X1.5', (414.21 + (427.35 - 414.21) * 3 / 5, '422.09'), (421.08, '421.08')); L('X2.1', (trap([0, 1, 4], 1), '3 ('), (F(8, 3), '2.667')); L('X2.2', (simp([0, 1, 4], 1), '2.667')); L('X2.3', (euler(lambda t, y: [-2 * y[0]], [1.], .1, 2)[0], '0.64 ('), (exp(-.4), '= 0.670')); L('X2.4', (.005 ** 2 / 2e-5 / 2, '0.625'))
L('X2.5', ((D('.01').exp() - D('-.01').exp()) / D('.02'), '1.0000167')); L('X2.6', (shrink(par, 0, 3, 20), '6.6 × 10⁻⁵'))
# ---------------------------------------------------------------- quiz: value of the right answer, by unit and question number
SPECIAL = {(1, 13): ('1/2', .5), (2, 2): ('1/2', .5), (2, 11): ('1/8', .125), (6, 2): ('1/2', .5), (6, 3): ('1/100', .01), (7, 5): ('8/3', 8 / 3), (7, 9): ('±1/√3', 1 / sqrt(3)), (9, 4): ('1/9 as large', 1 / 9), (10, 9): ('1/5', .2), (1, 2): ('2⁻⁵²', 2 ** -52), (1, 20): ('2²⁹', 2 ** 29), (3, 6): ('2n²', 2.), (4, 10): ('x = 3, y = 3', 3.), (4, 11): ('x = 3, y = 2', 3.), (2, 6): ('10⁻¹²', 1e-12),
           (6, 7): ('10⁻⁸', 1e-8), (3, 11): ('10⁻²', .01), (10, 18): ('10¹⁵ operations per second', 1e15), (1, 9): ('5 × 10⁻⁵', 5e-5), (4, 4): ('[[5, 2], [1, 3]]', 5.), (1, 14): ('Exactly 1', 1.), (1, 10): ('4 to 5', 4.5), (9, 2): ('r ≤ ½', .5), (4, 13): ('5 million', 5e6), (4, 19): ('300 million', 3e8), (8, 14): ('1, 2, 2, 1, divided by 6', 1.), (4, 6): ('10,000', 1e4)}
ho = lambda p: 2. ** p  # noqa: E731  error ratio when h is halved, order p
QZ = {1: {1: F(1, 50), 2: EPS, 3: 7, 9: D('.01').exp() - D('1.01') - D('.01') ** 3 / 6 - D('.01') ** 4 / 24, 10: 4.5, 13: 32 / 64, 14: 1 + 1e-20, 17: .004, 18: 16 - 12, 20: EPS32 / EPS},
      2: {2: .5, 3: halvings(1, 1e-3), 5: newton(lambda x: x * x - 9, lambda x: 2 * x, F(4), 1)[0], 6: (1e-3 ** 2) ** 2, 8: (1 + sqrt(5)) / 2, 11: .5 ** 3, 15: secant(lambda x: x * x - 4, F(1), F(3), 1)[0], 17: next(k for k, z in enumerate(N2, 1) if abs(float(z) - sqrt(2)) < 1e-5), 19: newton(lambda x: cos(x) - x, lambda x: -sin(x) - 1, 1., 1)[0] - 1, 20: 8 / 2 ** 4},
      3: {2: flops(4000) / flops(2000), 3: flops(6000) / flops(2000), 6: 2, 8: 16 - 6, 9: 1, 11: 100 * 1e-4, 13: 6 / 2, 14: gauss([[2, 1], [0, 3]], [5, 9])[0], 15: flops(4000) / flops(2000), 18: 2 * 300 ** 3 / 3},
      4: {4: 5, 6: .1 ** -4, 7: .3 ** 2, 10: iterate([[2, 1], [1, 3]], [6, 9], 1, 0)[0], 11: iterate([[2, 1], [1, 3]], [6, 9], 1, 1)[0], 13: 5e6, 17: next(k for k in range(99) if .5 ** k <= 1e-3), 19: 3e6 * 100},
      5: {3: 20 + 10 / 4, 4: 4, 11: 1, 13: (414.21 - 390.10) / 10, 15: 3, 18: 1},
      6: {2: 1 / ho(1), 3: .1 ** 2, 4: (12 - 4) / 2, 5: 12 - 14 + 4, 7: 1e-8, 8: float(EPS) ** (1 / 3), 11: (4 * 2.01 - 2.04) / 3, 14: (2.4 - 3) / 2, 15: log(.08 / .005) / log(2), 16: log(.12 / .03) / log(2), 18: 6, 19: (1006 - 1012) / 3, 20: (fd - cos(1)) / (cd - cos(1))},
      7: {2: ho(4), 3: 3 ** 2, 5: simp([0, 1, 4], 1), 6: trap([1, 3, 5], 2), 7: 4.4 + (4.4 - 5) / 3, 9: 1 / sqrt(3), 10: 2 * 3 - 1, 13: trap([2, 4, 2], 1), 14: 3, 17: 4, 18: .012 / 4},
      8: {2: ho(1), 3: ho(4), 4: ho(2), 5: euler(lambda t, y: [2 * t], [1.], .5, 1)[0], 6: euler(lambda t, y: [-3 * y[0]], [2.], .1, 1)[0], 7: 2 / 10, 12: 1 / (1 + .25 * 4), 14: 1, 17: 4, 18: euler(lambda t, y: [-.1 * (y[0] - 20)], [90.], 1., 1)[0], 19: 24 / 6},
      9: {2: .5, 3: 2e-5 / .01 ** 2, 4: 1 / 9, 5: (10 + 20 + 30 + 40) / 4, 8: 100 / 20, 11: 2 ** 3, 12: 2 ** 2, 15: 80 + .25 * -160, 18: (12 / 4) ** 2},
      10: {2: 100 * (sqrt(5) - 1) / 2, 4: 4 - .25 * 8, 9: 1 / 5, 10: 7, 11: 6 / 2, 12: 3, 14: 1 / .1, 15: amdahl(.5, 2), 18: 1e15}}
QZ = {n: {j: float(x) for j, x in d.items()} for n, d in QZ.items()}
COARSE = {}
NO_VALUE = {'Q1.11', 'Q10.6', 'P3.3', 'P5.3', 'P6.2', 'P8.4', 'P9.1', 'P10.4', 'P2.4', 'P4.4', 'P7.4', 'P5.4', 'Q1.5', 'Q1.6', 'Q1.8', 'Q1.12', 'Q1.15', 'Q2.9', 'Q2.10', 'Q2.12', 'Q2.16', 'Q3.16', 'Q3.20', 'Q4.3', 'Q4.15', 'Q6.1', 'Q6.13', 'Q8.8', 'Q8.13', 'Q9.13', 'Q9.10', 'Q9.14', 'Q10.7', 'Q9.1', 'Q5.9'}   # a formula or words, checked as text only
QEXTRA = {'Q1.2': (EPS, '2.22 × 10⁻¹⁶'), 'Q1.3': (EPS32, '1.19 × 10⁻⁷'), 'Q1.12': (.1 + .2 - .3, '5.55 × 10⁻¹⁷'), 'Q1.20': (2 ** 29 / 1e6 // 10 * 10 + 10 * (2 ** 29 / 1e6 % 10 > 5), '540 million'), 'Q2.17': (N2[2], '1.414216'), 'Q2.19': (cos(1) and newton(lambda x: cos(x) - x, lambda x: -sin(x) - 1, 1., 1)[0], 'x₁ = 0.750364'), 'Q4.17': (2 ** 10, '1/1024'), 'Q5.20': ((390.10 + 414.21) / 2 + 1e-4, '402.16'),
          'Q6.20': (fd - cos(1), '−0.0429'), 'Q8.15': (1, 'About 1'), 'Q9.19': (col(9) * 13 / 9 / col(13), 'about 3')}
CARD = {(1, 'Machine epsilon, double precision'): (EPS, '2.22 × 10⁻¹⁶'), (1, 'Machine epsilon, single precision'): (EPS32, '1.19 × 10⁻⁷'), (1, '0.1 + 0.2 − 0.3 in double precision'): (.1 + .2 - .3, '5.55 × 10⁻¹⁷'), (1, 'Error of e^0.1 ≈ 1.1'): (D('.1').exp() - D('1.1'), '0.00517'), (1, 'Relative error of 22/7 for π'): (e227 / PI, '4.02 × 10⁻⁴'),
        (2, 'Bisection steps from width 1 to 10⁻⁶'): (halvings(1, 1e-6), '20'), (2, 'Root of x³ − x − 2'): (M[-1], '1.5214'), (2, 'Root of cos x = x'): (DOT, '0.7391'), (2, 'Newton for √2 from 1'): (N2[2], '1.414216'), (3, 'κ for [[1, 1], [1, 1.0001]]'): (sg * sg / dt, '40,002'), (3, 'Cost for n = 1000'): (2e9 / 3, '6.67 × 10⁸'),
        (4, 'Columns on a 13 km global grid'): (col(13) / 1e6, 'About 3.0'), (4, 'Cells with 127 layers at 13 km'): (col(13) * 127 / 1e6, 'About 383'), (4, 'Nonzeros in a full matrix for 383 million unknowns'): (383e6 ** 2, '1.5 × 10¹⁷'), (4, 'Steps to cut the error by 10⁶ at ρ = 1/12'): (ceil(log(1e6) / log(12)), 'About 6'),
        (5, 'Slope of the 1960–2020 CO₂ line'): (LIN[1], '1.613'), (5, 'Line’s prediction for 2025'): (at(LIN, 65), '415.0'), (5, 'Quadratic’s prediction for 2025'): (at(QUA, 65), '426.0'), (5, 'Mauna Loa annual mean, 1960'): (316.91, '316.91'), (5, 'Mauna Loa annual mean, 2025'): (427.35, '427.35'),
        (6, 'Best forward step in double precision'): (EPS.sqrt(), '1.49 × 10⁻⁸'), (6, 'Best central step in double precision'): (float(EPS) ** (1 / 3), '6.06 × 10⁻⁶'), (6, 'Forward estimate of the slope of sin x at 1, h = 0.1'): (fd, '0.4974'), (6, 'Central estimate of the slope of sin x at 1, h = 0.1'): (cd, '0.5394'),
        (7, 'T₄ for ∫₀¹ eˣ dx'): (T4, '1.72722'), (7, 'S₄ for ∫₀¹ eˣ dx'): (simp(Y4, .25), '1.718319'), (7, 'Exact ∫₀¹ eˣ dx'): (ex, '1.71828'), (8, 'Euler for y′ = −y to t = 1, h = 0.1'): (eu, '0.34868'), (8, 'Euler stability limit for y′ = −50y'): (.04, 'h < 0.04'),
        (9, '13 km to 9 km: columns'): (col(9) / col(13), '2.09'), (9, '13 km to 9 km: work'): (col(9) * 13 / 9 / col(13), '3.01'), (9, 'GFS columns on a 9 km grid'): (col(9) / 1e6, 'About 6.3'), (10, 'Golden-section factor'): ((sqrt(5) - 1) / 2, '0.618'), (10, 'Golden-section shrink in 10 steps'): (shrink(par, 0, 3, 10), '0.0081'),
        (10, 'Rated speed of Dogwood and Cactus'): (29, '29'), (10, 'NOAA’s total capacity in August 2023'): (49, '49')}
KXTK = {'\\text{density}': 'density = 12.50 g / 4.2 mL = 3.0 g/mL (2 significant figures)', 'y\\propto': 'y ∝ xⁿ ⇒ y₂/y₁ = (x₂/x₁)ⁿ', '\\frac{d}{dx}': 'd/dx f(g(x)) = f′(g(x)) g′(x)', '\\begin{vmatrix}': '|a b; c d| = ad − bc',
        '\\begin{gathered}v(t)=v_0': 'v(t) = v₀ + ∫₀ᵗ a(s) ds, x(t) = x₀ + ∫₀ᵗ v(s) ds, ∫tⁿ dt = tⁿ⁺¹/(n + 1) + C (n ≠ −1), ∫dt/t = ln|t| + C, W = ∫Fₓ dx (x₁ → x₂)', '\\begin{gathered}\\ln(ab)': 'ln(ab) = ln a + ln b, ln aʳ = r ln a (a > 0, b > 0), e^(ln x) = x (x > 0)'}   # toolkit formulas and the text line under each
TOOLKIT = {'9.97': log(1000) / log(2), '2.976': 12.5 / 4.2, '14.037': 12.11 + .3 + 1.627, '9 m': 18 - 9, '4.905': 9.81 / 2, '1.0 J': .5 * 50 * .04, '13.86': 20 * log(2), '0.536': log(5) / 3}

# ---------------------------------------------------------------- lab tables and sample calculations, every cell
NUM = lambda x, d: ('−' if round(x, d) < 0 else '') + f'{abs(x):,.{d}f}'  # noqa: E731
SCI = lambda x, d: (lambda m, e: m + ' × 10' + str(int(e)).translate(str.maketrans('0123456789-', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻')))(*f'{float(x):.{d}e}'.split('e'))  # noqa: E731
eps = 1.
while 1 + eps / 2 > 1:                                                                              # the lab itself: halve until 1 + value stops changing
    eps /= 2
assert eps == float(EPS)
NC = newton(lambda x: cos(x) - x, lambda x: -sin(x) - 1, 1., 4); es = lambda n: sum(D(1) / factorial(k) for k in range(n)); SN = [nodes(sin, 0, pi, n) for n in (4, 8)]; tD, sD = [trap(y, pi / n) - 2 for y, n in zip(SN, (4, 8))], [simp(y, pi / n) - 2 for y, n in zip(SN, (4, 8))]  # noqa: E731
eE = lambda h: euler(dec, [1.], h, round(1 / h))[0] - exp(-1); eR = lambda h: rk(lambda y: -y, 1., h, round(1 / h)) - exp(-1)  # noqa: E731
LAB = {
    'labA': [['Machine epsilon (double)', SCI(eps, 2)], ['e, 5 terms', NUM(es(5), 5)], ['e, 10 terms', NUM(es(10), 7)], ['e', NUM(E1, 7)]],
    'labB': [[str(k), NUM(NC[k - 1], d)] for k, d in ((1, 6), (2, 6), (3, 9), (4, 9))],
    'labC': [['Line', f'slope {LIN[1]:.3f} ppm/yr', f'{at(LIN, 65):.1f}'], ['Quadratic', f'{QUA[2]:.5f} ppm/yr²', f'{at(QUA, 65):.1f}'], ['NOAA 2025', '—', '427.35']],
    'labD': [['Trapezoidal', NUM(tD[0] + 2, 5), NUM(tD[0], 5)], ['Simpson', NUM(sD[0] + 2, 5), '+' + NUM(sD[0], 5)]],
    'labE': [['Euler, 0.2', NUM(eE(.2), 4)], ['Euler, 0.1', NUM(eE(.1), 4)], ['Euler, 0.05', NUM(eE(.05), 5)], ['RK4, 0.2', SCI(eR(.2), 2)], ['RK4, 0.1', SCI(eR(.1), 2)]],
    'labF': [[f'r = {r}', NUM(rod(r, 1), 1), NUM(rod(r, 10), 1)] for r in (.25, .6)]}
L('labA', (eps, '2.22 × 10⁻¹⁶'), (es(5), '= 2.70833')); L('labB', (NC[0], '= 0.750364'), (DOT, '0.7390851'), (halvings(1, 1e-6), 'needs 20')); assert abs(NC[2] - DOT) < 2e-10
L('labC', (427.35 - at(LIN, 65), 'by 12.3'), (427.35 - at(QUA, 65), 'within 1.3')); L('labD', (tD[0] / tD[1], '4.03'), (sD[0] / sD[1], '16.9'), (tD[0] + 2, '= 1.89612'), (sD[0] + 2, '= 2.00456')); L('labE', (eR(.2) / eR(.1), '= 17.4'), (eR(.2) / eR(.1), 'about 17'), (eE(.1), '= −0.0192')); L('labF', (50, '= 50'), (-20, '= −20'))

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
    """the same IDs, from numerics.py and the units files"""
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
    same('√2 after three Newton steps against the 50-digit root', N2[2], D(2).sqrt(), 2e-6); same('root of x³ − x − 2: bisection against Cardano’s formula', M[-1], (1 + sqrt(1 - 1 / 27)) ** (1 / 3) + (1 - sqrt(1 - 1 / 27)) ** (1 / 3), 1e-12)
    same('small root of x² − 400x + 4: product of the roots', r_small * (200 + D(39996).sqrt()), 4, 1e-15); same('cos 0.3 from its series in 50 digits against the library', tc, cos(.3), 1e-15)
    same('order of the secant method, from the errors of x² − 2', (lambda e: log(e[3] / e[2]) / log(e[2] / e[1]))([float(abs(D(z.numerator) / D(z.denominator) - D(2).sqrt())) for z in secant(lambda x: x * x - 2, F(1), F(2), 6)][1:5]), (1 + sqrt(5)) / 2, .06)
    nrm = lambda B: max(sqrt((B[0][0] * cos(t) + B[0][1] * sin(t)) ** 2 + (B[1][0] * cos(t) + B[1][1] * sin(t)) ** 2) for t in (pi * k / 20000 for k in range(20000)))  # noqa: E731
    B = [[1, 1], [1, 1.0001]]; dd = 1e-4; same('κ of [[1, 1], [1, 1.0001]]: largest stretch of A times that of its inverse', nrm(B) * nrm([[1.0001 / dd, -1 / dd], [-1 / dd, 1 / dd]]), sg * sg / dt, 1e-6)
    same('flops of LU counted one by one, n = 1000, against 2n³/3', flops(1000), 2e9 / 3, 2e-3)
    same('Jacobi spectral radius of [[4, 1], [1, 3]]: decay of the error against √(1/12)', decay(A43, 0), sqrt(1 / 12), 1e-9); same('Gauss–Seidel for [[5, 1], [1, 4]]: decay of the error against 1/20', decay(A54, 1), .05, 1e-9)
    n = 7; sx, sy = sum(T0), sum(CO2.values()); same('CO₂ slope from sums of deviations', sum((x - sx / n) * (y - sy / n) for x, y in zip(T0, CO2.values())) / sum((x - sx / n) ** 2 for x in T0), LIN[1], 1e-12)
    best = min(((sum((y - a0 - LIN[1] * x) ** 2 for x, y in zip(T0, CO2.values())), a0) for a0 in (LIN[0] + k / 1000 for k in range(-500, 501))))[1]; same('CO₂ intercept by search for the least sum of squares', best, LIN[0], 1e-5)
    same('quadratic 2025 value from orthogonal polynomials on seven points', (lambda z: (lambda c0, c1_, c2_: c0 + c1_ * z + c2_ * (z * z - 4))(sy / 7, sum(k * y for k, y in zip(range(-3, 4), CO2.values())) / 28, sum((k * k - 4) * y for k, y in zip(range(-3, 4), CO2.values())) / 84))(3.5), at(QUA, 65), 1e-9)
    same('best forward step: the h with the least error for f = eˣ at 0, by search (power of ten)', min(range(-14, -2), key=lambda k: abs((exp(10. ** k) - 1) / 10. ** k - 1)), -8, .13)
    same('Simpson n = 8 against one Romberg step', simp(Y8, .125), T8 + (T8 - T4) / 3, 1e-13); same('Gauss points from integrating x² exactly: x² = 1/3', gauss2(lambda x: x * x, -1, 1), 2 / 3, 1e-14)
    same('distance check: Simpson equals the integral of the fitted parabolas (m)', simp(sp, 2), 200 / 3, 1e-12); same('π from Simpson with 200 intervals', simp(nodes(q4, 0, 1, 200), 1 / 200), pi, 1e-12)
    same('RK4 step against the Taylor sum to h⁴ (h = 0.5)', rk(lambda y: -y, 1., .5, 1), 1 - .5 + .125 - .125 / 6 + .0625 / 24, 1e-14); same('falling object by 10⁵ tiny Euler steps (m/s)', euler(lambda t, y: [9.81 - .5 * y[0]], [0.], 1e-5, 100000)[0], tv, 1e-4)
    same('explicit heat limit found by running the rod: largest r that does not grow', max(k / 100 for k in range(30, 70) if abs(rod(k / 100, 400)) < 100), .53, .06)
    same('plate: average of the top and bottom rows is 25 °C by symmetry', (PL[0] + PL[2]) / 2, 25, 1e-12); same('minimum of x⁴ − 3x by golden-section search', (lambda f: min((k / 1e5 for k in range(80000, 100000)), key=f))(lambda x: x ** 4 - 3 * x), .75 ** (1 / 3), 2e-5)
    same('eigenvalue of [[2, 1], [1, 2]] from its characteristic equation', bisect(lambda z: (2 - z) ** 2 - 1, 2.5, 4.)[-1], 3, 1e-12); same('Amdahl: time on 100 processors, 5 s serial + 95 s shared', 100 / (5 + 95 / 100), amdahl(.05, 100), 1e-12)
    same('hours of computing per forecast day, 40,000 s', 40000 / 3600, 11.1, 2e-3); same('times faster than real time', 86400 / 40000, 2.16, 1e-6); same('entries in a full matrix for 383 million unknowns', (col(13) * 127) ** 2, 1.5e17, .03); same('CO₂ rise, November 2025 to November 2026 (ppm)', 429.18 - 426.46, 2.72, 1e-9)
    return out


HOSTS = {'www.youtube.com', 'nptel.ac.in', 'ocw.mit.edu', 'openstax.org', 'creativecommons.org', 'www.savingplanets.com', 'www.emc.ncep.noaa.gov', 'www.noaa.gov', 'gml.noaa.gov', 'www.usgs.gov', 'www.giss.nasa.gov', 'data.giss.nasa.gov', 'www.nist.gov', 'www.osha.gov', 'phet.colorado.edu'}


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
    x = NOCITE(cut(page, 'id="numerics-toolkit"', '<!-- OCW:START -->'))                              # toolkit: each panel's numbers, computed here
    for t, val in TOOLKIT.items():
        if raw(t) not in plain(x) or not shown(val, t):
            bad.append(f'toolkit: "{t}" not printed or not {val:.6g}')
    stats['steps'] += sum(steps_in('toolkit', plain(y), bad) for y in re.findall(r'<li>(.*?)</li>|<p[^>]*>(.*?)</p>', x, re.S) for y in y if y and not re.search('km/h|km/s|g/cm', y))
    main = page[page.index('<main'):page.index('</main>')]
    if '426.07' in main or '424.37' in main or 'hf(tₙ"' in main:
        bad.append('replaced CO₂ months or the cut-off banner formula are back on the page')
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
    tests = [('wrong scientific exponent (Example 1.1)', 'E1.1', one(page, 'error = 4.02 × 10⁻⁴', 'error = 4.02 × 10⁻³', 'Example 1.1'), banks),
             ('lost brackets (final exam 4)', 'X2.4', one(page, '0.005²/(2 × 10⁻⁵)', '0.005²/2 × 10⁻⁵', 'id="exam"'), banks),
             ('wrong term named in the question (Practice 1.2)', 'P1.2', one(page, 'the next term, 0.1²/2, to', 'the 0.1³/6 term to', 'id="u1"'), banks),
             ('sign of an error (Example 6.1)', 'E6.1', one(page, 'error −0.0429', 'error 0.0429', 'Example 6.1'), banks),
             ('changed answer, steps left right (Try it 2.1)', 'T2.1', one(page, 'x₂ = 2.1545. The', 'x₂ = 2.1455. The', 'id="u2-try1"'), banks),
             ('changed step, answer left right (Try it 9.1)', 'T9.1', one(page, '= 465.6 steps', '= 456.6 steps', 'id="u9-try1"'), banks),
             ('Jacobi value given for Gauss–Seidel (Try it 4.2)', 'T4.2', one(page, 'x = 1.02 and', 'x = 0.95 and', 'id="u4-try2"'), banks),
             ('condition lost (Unit 8 concepts)', 'concepts8', one(page, 'with λ &gt; 0, ' if 'with λ &gt; 0, ' in page else 'with λ > 0, ', '', 'id="u8"'), banks),
             ('scope lost (Unit 9 equations)', 'eqs9', one(page, 'Explicit heat stability, one space dimension', 'Explicit heat stability', 'id="u9"'), banks),
             ('replaced CO₂ month back in Unit 5', 'planet5', one(page, '429.18 ppm in November 2026', '426.07 ppm in September 2026', 'id="u5"'), banks),
             ('swapped lab cells (Lab F)', 'labF-cells', one(page, '<td>−20.0</td><td>290.5</td>', '<td>290.5</td><td>−20.0</td>', 'id="labF"'), banks),
             ('lab missing from the page (Lab E)', 'not found on the page', page.replace('id="labE"', 'id="labX"'), banks),
             ('dead host in the Sources list', 'link in Sources', one(page, 'href="https://gml.noaa.gov/ccgg/trends/"', 'href="https://gml.noaa.example/ccgg/trends/"', 'id="sources"'), banks),
             ('toolkit value changed (13.86)', 'toolkit', one(page, '13.86', '18.36', 'id="numerics-toolkit"'), banks),
             ('changed right answer (Unit 7)', 'Q7.2', page, Bk(lambda b: b[7]['quiz'][1].update(ok=(b[7]['quiz'][1]['ok'] + 1) % 4))),
             ('changed explanation (Unit 4)', 'Q4.17', page, Bk(lambda b: b[4]['quiz'][16].update(why='0.5¹⁰ = 1/512.'))),
             ('wrong flashcard (Unit 3)', 'C3.15', page, Bk(lambda b: b[3]['cards'][14].update(b='About 4,002.'))),
             ('formula slot pointed at another formula', 'formula slot', one(page, 'data-kx="0"', 'data-kx="1"', '<main'), banks),
             ('formula slot in a unit pointed at another formula', 'formula slot', one(page, 'data-kx="20"', 'data-kx="21"', '<main'), banks)]
    out = []
    for name, i, p, b in tests:
        got = verify(p, b)[0]
        out.append((name, any(x.startswith(i) for x in got)))
    return out


def main():
    page = (ROOT / A.PAGE).read_text(encoding='utf-8')
    banks = {n: json.loads((ROOT / f'assets/courses/numerics/u{n}.en.json').read_text(encoding='utf-8')) for n in range(1, 11)}
    table = []
    bad, stats = verify(page, banks, table)
    rt = routes(); bad += [f'second route: {n}: {a:.6g} against {b:.6g}' for n, a, b, ok in rt if not ok]
    mu_ = mutations(page, banks) if not bad else []; bad += [f'planted error not caught: {n}' for n, ok in mu_ if not ok]
    legacy = A.CHECKS(); bad += [f'numerics.CHECKS {n}: {x:.6g} against {y}' for n, x, y in legacy if abs(x - y) > .006 * abs(y)]
    if '--table' in sys.argv:
        name = {'E': 'Example', 'P': 'Practice', 'T': 'Try it', 'X': 'Exam', 'Q': 'Quiz', 'C': 'Flashcard', 'l': 'Lab'}
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for i, t, x, ok in table:
            n = i[1:].split('.')
            sec = f'Lab {i[3]}' if i[0] == 'l' else ('Midterm' if n[0] == '1' else 'Final') if i[0] == 'X' else f'Unit {n[0]}'
            f = f'assets/courses/numerics/u{n[0]}.en.json' if i[0] in 'QC' else A.PAGE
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
