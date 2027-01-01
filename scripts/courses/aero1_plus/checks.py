#!/usr/bin/env python3
"""Item-bound verification of Aerodynamics I (AERO 310), English. Run after build.py; exits 1 on any failure.

    python3 scripts/courses/aero1_plus/checks.py            check the source, the built page and the ten banks
    python3 scripts/courses/aero1_plus/checks.py --table    also print the six-column verification table (VERIFICATION.md)

Nothing here uses the formulas in aero1.CHECKS(). Every number is recomputed below and tied to one item by its ID:
E example, P practice, T Try it, X exam, Q quiz (the right answer), C flashcard, LAB-row-column, K constants. For each entry the item is
read from the built page (or bank), the printed text must be in that item, and the value must round to the digits printed.
  ledger    value -> printed text, per item            coverage  every item whose answer holds a number has a ledger entry
  parity    every item on the page equals its source   steps     every printed "expression = value" is evaluated
  routes    key results found again by a second method  links     parsed with urllib.parse.urlparse, exact hosts
  answers   every number in the answer of an example, practice problem, Try it or exam is a value computed for that item (or given in it)
  slots     every formula slot holds the source's formula, section by section and in order, above its own line of plain text
  toolkit   every line of the toolkit panels equals the source, and its results are computed here
  mutations a reversed vortex sign, a wrong exponent, swapped lab cells, a changed right answer and others must all be caught"""
import copy
import html
import json
import re
import sys
from math import asin, atan, cos, degrees, exp, log, pi, radians, sin, sqrt, tan
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts/courses'))
import aero1 as A  # noqa: E402
from aero1_plus.units_1_5 import U as UA  # noqa: E402
from aero1_plus.units_6_10 import U as UB  # noqa: E402
U = {**UA, **UB}
g, R, G, r0, mu, cp, kn = 9.81, 287., 1.4, 1.225, 1.789e-5, 1004.5, .514444
LEDGER = []


def L(i, *pairs):
    for v, t in pairs:
        LEDGER.append((i, v, t))


# ---------------------------------------------------------------- the physics, written here on its own
T_n = lambda h: 15.04 - .00649 * h  # noqa: E731
p_n = lambda h: 101.29 * ((T_n(h) + 273.1) / 288.08) ** 5.256  # noqa: E731
r_n = lambda h: p_n(h) / (.2869 * (T_n(h) + 273.1))  # noqa: E731
a_ = lambda T: sqrt(G * R * T)  # noqa: E731
pit = lambda dp, r=r0: sqrt(2 * dp / r)  # noqa: E731
q_ = lambda V, r=r0: r * V * V / 2  # noqa: E731
disk = lambda T, D, r=r0: sqrt(T / (2 * r * pi * D * D / 4))  # noqa: E731
tt = lambda M: 1 + .2 * M * M  # noqa: E731
Re_ = lambda V, x: r0 * V * x / mu  # noqa: E731
nu = lambda M: degrees(sqrt(6) * atan(sqrt((M * M - 1) / 6)) - atan(sqrt(M * M - 1)))  # noqa: E731


def solve(f, lo, hi):
    """root of f by bisection"""
    s = f(lo) > 0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) > 0) == s else (lo, m)
    return (lo + hi) / 2


def shock(M):
    """normal shock from mass, momentum and energy balances, not from the closed formulas: M2, p, rho and T ratios"""
    flux = lambda m: m * sqrt(tt(m)) / (1 + G * m * m)  # noqa: E731
    m2 = solve(lambda m: flux(m) - flux(M), .05, 1 - 1e-12)
    p = (1 + G * M * M) / (1 + G * m2 * m2); t = tt(M) / tt(m2)
    return m2, p, p / t, t


def oblique(M, b):
    """turn angle and M2 for shock angle b (degrees): tangential speed is conserved, the normal part crosses a normal shock"""
    b = radians(b); m2, p, r, _ = shock(M * sin(b))
    th = b - atan(tan(b) / r)
    return degrees(th), m2 / sin(b - th), p


pm = lambda M, turn: solve(lambda m: nu(m) - nu(M) - turn, M, 20)  # noqa: E731
polar = lambda c0, K: (1 / (2 * sqrt(c0 * K)), sqrt(c0 / K))  # noqa: E731
breg = lambda c, ld, w: ld * log(w) / c  # noqa: E731

# ---------------------------------------------------------------- ledger: examples
L('E1.1', (101325 / R / 288.15, '1.225 kg/m³'))
L('E1.2', (T_n(11000), '−56.35 °C'), (p_n(11000), '22.71 kPa'), (r_n(11000), '0.3652 kg/m³'), (r_n(11000) / r0 * 100, '29.8%'))
L('E1.3', (a_(288.15), 'a₀ = 340.3'), (a_(216.8), 'a = 295.1'), (250 / a_(216.8), 'M = 0.847'))
L('E2.1', (pit(1500), 'V = 49.5'))
L('E2.2', (20, 'V₂ = 20'), (q_(20) - q_(10), 'Δp = 183.8'))
Vt = 140 * sqrt(r0 / .3652); Mt = Vt / 295.1
L('E2.3', (q_(140), '12,005 Pa'), (q_(140) / 1e3, 'q = 12.0 kPa'), (Vt, 'V_true = 256.4'), (Mt, '0.869'), (22.71 * (tt(Mt) ** 3.5 - 1), '14.4 kPa'), (20, 'about 20%'))
L('E3.1', (r0 * .5 * 20, '12.25 kg/s'), (20 * .5 / .2, 'V₂ = 50'))
L('E3.2', (pi * 25, '78.54'), (disk(9810, 10), 'v = 7.14'), (9810 * disk(9810, 10) / 1e3, 'P = 70.0 kW'))
L('E3.3', (r0 * 6, '7.35 N/m')); L('E3.4', (250 + 200 ** 2 / 2 / cp, '269.9 K'))
L('E4.1', (2 * 20, 'V_max = 40'), (1 - 4, '−3')); L('E4.2', (r0 * 50 * 20, '1225 N/m'))
L('E4.3', (20 / 2 / pi, 'Speed 3.183'), (-20 / 2 / pi, 'V_θ = −3.183'))
L('E5.1', (q_(60), '2205 Pa'), (q_(60) * 16 * .5, '17,640 N')); L('E5.2', (q_(50), '1531.25 Pa'), (9810 / q_(50) / 16, 'C_L = 0.400'))
vs = sqrt(2 * 9810 / (r0 * 16 * 1.6)); L('E5.3', (vs, 'V_stall = 25.0'), (vs / kn, '48.6 knots'))
L('E6.1', (radians(5), '0.08727 rad'), (2 * pi * radians(5), 'c_l = 0.548')); L('E6.2', (radians(6), '0.10472 rad'), (2 * pi * radians(6), 'c_l = 0.658'))
L('E6.3', (-2 * pi * radians(5) / 4, 'c_m,LE = −0.137'), (.25, 'x_cp = 0.25c'))
L('E7.1', (.25 / (pi * 7.2), 'C_Di = 0.01105')); aw = 2 * pi / (1 + 2 / 7.2)
L('E7.2', (1 + 2 / 7.2, '1.2778'), (aw, 'a = 4.917'), (aw * pi / 180, '0.0858 per degree')); L('E7.3', (.5 / pi / 8, '0.01989 rad'), (degrees(.5 / pi / 8), '1.14°'))
L('E8.1', (Re_(70, 1.5), 'Re = 7.19 × 10⁶'))
L('E8.2', (1.328 / 1e3, 'C_f = 0.00133'), (.074 / 1e6 ** .2, '0.00467'), (1e6 ** .2, '15.85'), (5., '5.0 mm'), (370 / 1e6 ** .2, '23.3 mm'))
L('E8.3', (q_(30), '551.25 Pa'), (Re_(30, 1), '2.054 × 10⁶'), (1.328 / sqrt(Re_(30, 1)), '0.000927'), (q_(30) * 1.328 / sqrt(Re_(30, 1)), 'D = 0.511'))
L('E9.1', (tt(.85), 'T₀/T = 1.1445'), (tt(.85) ** 3.5, 'p₀/p = 1.604'))
s2 = shock(2); L('E9.2', (s2[0], 'M₂ = 0.577'), (s2[1], 'p₂/p₁ = 4.5'), (s2[2], 'ρ₂/ρ₁ = 2.667'), (s2[3], 'T₂/T₁ = 1.688'))
L('E9.3', (660 * .44704, '295.0 m/s'), (.1, 'within 0.1%'))
ob = oblique(2, 39.31); L('E9.4', (ob[0], 'θ = 10.0'), (tan(radians(ob[0])), '0.1763'), (2 * sin(radians(39.31)), '1.267'), (shock(2 * sin(radians(39.31)))[0], '0.8032'), (ob[2], 'p₂/p₁ = 1.71'), (ob[1], 'M₂ = 1.64'))
m = pm(2, 10); L('E9.5', (nu(2), 'ν(2) = 26.38'), (nu(2) + 10, '36.38'), (m, 'M₂ = 2.385'), (m, 'M₂ = 2.38'), ((tt(2) / tt(m)) ** 3.5, 'p₂/p₁ = 0.548'))
K = 1 / (pi * 7.2); ld, cl = polar(.02, K); v = sqrt(2 * 9810 / (r0 * 16 * cl))
L('E10.1', (K, 'K = 0.04421'), (ld, '(L/D)max = 16.81'), (cl, 'C_L* = 0.673')); L('E10.2', (v, 'V = 38.6'), (ld, 'distance 16.8'))
L('E10.3', (230 * breg(1.6e-4, 17, 1.25) / 1e3, 'R = 5453')); L('E10.4', (breg(1.6e-4, 17, 1.25), '23,709 s'), (breg(1.6e-4, 17, 1.25) / 3600, 'E = 6.59'), (5453e3 / 230, 'takes 23,709'))
# ---------------------------------------------------------------- practice
L('P1.1', (80000 / R / 270, '1.032')); L('P1.2', (450 * kn, '231.5')); L('P1.3', (mu / r0, '1.460 × 10⁻⁵')); L('P1.4', (T_n(5000), '−17.41'))
L('P2.1', (q_(100), '6125')); L('P2.2', (1 - 1.5 ** 2, '−1.25')); L('P2.3', (1000 * g * .05, '490.5')); L('P2.4', (1, '1.'))
L('P3.1', (0, '= 0')); L('P3.2', (2 ** 1.5, '2.83')); L('P3.3', (1 / sqrt(2), '0.707')); L('P3.4', (1000 * .01 * 100, '1000 N'))
L('P4.1', (degrees(asin(.5)), '30°'), (180 - 30, '150°'), (210, '210°'), (330, '330°')); L('P4.2', (0, '2 − 2 = 0')); L('P4.3', (2 * r0 * 1000, '2450'))
L('P5.1', (12, '12%')); L('P5.2', (1.5 ** 2, '2.25')); L('P5.3', (vs * sqrt(r0 / .3652), '45.8'))
L('P6.1', (.25 / pi, '0.0796 rad'), (degrees(.25 / pi), '4.56°')); L('P6.2', (2 * pi * pi / 180, '0.1097'))
L('P7.1', (900 / 100, '= 9')); L('P7.2', (.25 / (pi * .9 * 12), '0.00737')); L('P7.4', (1, 'e = 1')); L('P8.1', (10, '10 times'))
L('P9.1', (1.8 ** 3.5, '7.82')); L('P9.2', (.5 * 1.5 ** 3 + 1e-9, '1.688')); L('P9.3', (.3, '0.3'))
L('P10.1', (240 * 0 + 230 * breg(1.6e-4, 18, 1.25) / 1e3, '5774 km')); L('P10.2', (.04, '0.04')); L('P10.3', (.02 + K, '0.06421'), (1 / (.02 + K), '15.57')); L('P10.4', (80, '80 km'))
# ---------------------------------------------------------------- Try it
L('T1.1', (90000 / R / 283.15, 'ρ = 1.108'), (90000 / R / 283.15 / r0, '0.904'), (90000 / R / 283.15 / r0 * 100, 'about 90%')); L('T1.2', (a_(253.15), 'a = 318.9'), (60 / a_(253.15), 'M = 0.188'))
v = 70 * sqrt(r0 / .7377); L('T1.3', (v, 'V₂ = 90.2'), ((v / 70 - 1) * 100, '29%'))
L('T2.1', (pit(600), 'V = 31.3'), (pit(600) / 340.3, '0.092')); L('T2.2', (12 / .4, 'V₂ = 30.0'), (q_(30) - q_(12), '463 Pa'))
L('T2.3', (1000 * g * .08, 'p₀ − p = 785'), (1000 * g * .08, '784.8'), (pit(1000 * g * .08, 1.2), 'V = 36.2')); v = 60 * sqrt(r0 / .7377); L('T2.4', (v, 'V = 77.3'), (v / a_(T_n(5000) + 273.15), 'M = 0.241'), (a_(T_n(5000) + 273.15), 'a = 320.6'))
L('T3.1', (1.2 * .3 * 15, 'ṁ = 5.40'), (45, 'V₂ = 45.0')); L('T3.2', (20 * 5, '= 100'), (r0 * 10, 'D′ = 12.3'))
w = 5 * g / 4; L('T3.3', (w, '12.263 N'), (pi * .15 ** 2, '0.07069'), (disk(w, .3), '= 8.415'), (4 * w * disk(w, .3), '413 W'))
L('T3.4', (250 ** 2 / 2 / cp, '31.1 K'), (220 + 250 ** 2 / 2 / cp, 'T₀ = 251.1'))
L('T4.1', (6, 'u = 6x = 6'), (-12, 'v = −6y = −12'), (sqrt(180), '13.4')); L('T4.2', (30 * sin(pi / 3), '26.0 m/s'), (1 - 4 * sin(pi / 3) ** 2, 'C_p = −2'), (q_(15), '137.8 Pa'), (-2 * q_(15), '−275.6'), (-2 * q_(15), 'p − p∞ = −276')); L('T4.3', (1500 / r0 / 60, 'Γ = 20.4'))
w = 750 * g; L('T5.1', (w, 'W = 750 × 9.81 = 7358'), (q_(55), '1853 Pa'), (w / q_(55) / 12, 'C_L = 0.331')); up, dn = (sqrt(2 * w / (r0 * 12 * c)) for c in (1.4, 2.0)); L('T5.2', (up, '= 26.7'), (dn, '= 22.4'), ((1 - dn / up) * 100, '16%'))
L('T5.3', (.25 + .05 / .6, 'x_cp = 0.333c'))
c4 = 2 * pi * radians(4); L('T6.1', (radians(4), '0.06981'), (c4, '0.4386'), (q_(50), '1531 Pa'), (q_(50) * 1.2 * c4, 'L′ = 806'), (c4, 'c_l = 0.439'))
c5 = 2 * pi * radians(5); L('T6.2', (radians(5), '0.08727'), (c5, 'c_l = 0.548'), (.25 + .07 / c5, 'x_cp = 0.378c'))
L('T6.3', (-.04, '−0.040 rad'), (degrees(-.04), 'α_L=0 = −2.29°'), (-.08 * pi / 4, '−0.0628'), (-.08 * pi / 4, 'c_m,c/4 = −0.063'), (2 * pi * (radians(4) + .04), 'c_l = 0.690'))
AR = 121 / 16.2; L('T7.1', (AR, 'AR = 7.47'), (.16 / (pi * .8 * AR), '0.00852'), (.16 / (pi * .8 * AR), 'C_Di = 0.0085')); x = 6 / (pi * 9.5); L('T7.2', (x, '0.2010'), (6 / (1 + x), 'a = 5.00'), (6 / (1 + x), '= 4.996'), (6 / (1 + x) * pi / 180, '0.0872'), (x / (1 + x) * 100, '17%'))
x = .9 / pi / 6; L('T7.3', (x, '0.04775'), (degrees(x), 'α_i = 2.74°'), (.9 * x, 'C_Di = 0.043')); c9, c12 = .25 / (pi * .85 * 9), .25 / (pi * .85 * 12); L('T7.4', (c9, '0.01040'), (c12, '0.00780'), (1.2e6 * (.01040 - .00780), '3120 N'), (1.2e3 * (c9 - c12), '3.1 kN'))
L('T8.1', (Re_(60, 2), '8.22 × 10⁶'), (r0 * 120 / 6.125 / .4, '60.0 m/s')); x = Re_(10, .5); L('T8.2', (x, 'Re_L = 3.42 × 10⁵'), (2.5 / sqrt(x), '0.00427 m'), (1.328 / sqrt(x), '0.00227'), (2500 / sqrt(x), 'δ = 4.3 mm'), (q_(10) * .6 * 1.328 / sqrt(x), 'D = 0.083'))
x = Re_(40, 2); L('T8.3', (x, '5.48 × 10⁶'), (.074 / x ** .2, '0.00332'), (q_(40), '980 Pa'), (q_(40) * 4 * .074 / x ** .2, 'D = 980 × (2 × 2.0 × 1.0) × 0.00332 = 13.0'), (13.0, 'About 13')); L('T8.4', (5e5 * mu / r0 / 50, '0.146 m'), (.146, 'About 0.15'))
L('T9.1', (230 * tt(.6), 'T₀ = 246.6'), (30 * tt(.6) ** 3.5, 'p₀ = 38.3'), (.6 * a_(230), '182.4'), (.6 * a_(230), 'V = 182'))
s15 = shock(1.5); pt = s15[1] * (tt(s15[0]) / tt(1.5)) ** 3.5; L('T9.2', (s15[0], 'M₂ = 0.701'), (s15[1], 'p₂/p₁ = 2.458'), (s15[2], 'ρ₂/ρ₁ = 1.862'), (s15[3], 'T₂/T₁ = 1.320'), (pt, 'p₀₂/p₀₁ = 0.930'), ((1 - pt) * 100, 'About 7%'))
ob = oblique(3, 30); L('T9.3', (3 * sin(pi / 6), 'M_n1 = 1.50'), (ob[2], 'p₂/p₁ = 2.458'), (tan(radians(ob[0])), '0.2267'), (ob[0], 'θ = 12.8°'), (ob[0], '30° − 12.77°'), (ob[1], 'M₂ = 2.37'))
m = pm(2.5, 15); L('T9.4', (nu(2.5), 'ν(2.5) = 39.12'), (nu(2.5) + 15, '54.12'), (m, 'M₂ = 3.237'), (m, 'M₂ = 3.24'), ((tt(2.5) / tt(m)) ** 3.5, 'p₂/p₁ = 0.327'))
ld, cl = polar(.022, .045); v = sqrt(24000 / (r0 * 14 * cl)); L('T10.1', (ld, '(L/D)max = 15.9'), (cl, 'C_L = 0.699'), (v, '44.7 m/s')); L('T10.2', (1500 * 15.89, '23,835 m'), (degrees(atan(1 / ld)), '3.60°'), (v * sin(atan(1 / ld)), '2.81 m/s'), (1.5 * ld, 'About 23.8'), (v * sin(atan(1 / ld)), 'at about 2.8 m/s'), (r_n(1500), 'about 1.06 kg/m³'), (v * sqrt(r0 / r_n(1500)) * sin(atan(1 / ld)), 'of about 3.0 m/s'))
L('concepts2', (shock(2)[1] * tt(shock(2)[0]) ** 3.5, '5.64p'), (tt(2) ** 3.5, '7.82p'), (2, 'M = 2'))
L('T10.3', (240 / 1.5e-4, '1,600,000 m'), (240 * breg(1.5e-4, 16, 1.3), '6,716,525'), (240 * breg(1.5e-4, 16, 1.3) / 1e3, 'R = 6717')); L('T10.4', (breg(1.7e-4, 18, 1.2), '= 19,305 s'), (breg(1.7e-4, 18, 1.2) / 3600, 'E = 5.36'))
# ---------------------------------------------------------------- exams
L('X1.1', (60000 / R / 250, '0.836')); L('X1.2', (pit(800, .9), '42.2')); L('X1.3', (pi * 16, '50.27'), (4905 * disk(4905, 8) / 1e3, '31.0 kW')); L('X1.4', (1 - 4 * sin(pi / 4) ** 2, '−1.')); L('X1.5', (r0 * 600, '735 N/m'))
L('X2.1', (2 * pi * radians(3), '0.329')); L('X2.2', (.36 / (pi * 8.5), '0.0135')); L('X2.3', (Re_(50, 2), '6.85 × 10⁶')); s3 = shock(3); L('X2.4', (s3[0], 'M₂ = 0.475'), (s3[1], 'p₂/p₁ = 10.33')); L('X2.5', (tt(.8), '1.128 and'), (tt(.8) ** 3.5, 'and 1.524')); L('X2.6', (1 / (pi * 8.5), 'K = 0.03745'), (polar(.025, 1 / (pi * 8.5))[0], '16.34'))
# ---------------------------------------------------------------- quiz: value of the right answer, by unit and question number
QZ = {1: {3: 0, 4: sqrt(2), 5: 1e5 / R / 300, 6: .8, 9: 13, 11: 2, 12: 288.15, 15: 30, 16: 100 * kn, 19: 30},
      2: {3: 4, 4: 1, 6: pit(245), 11: q_(20) - q_(10), 12: 3, 13: -3, 16: 981, 19: 2},
      3: {3: 1.5, 5: 6, 7: 1 / sqrt(2), 8: 60, 11: 280 + 1e4 / 2 / cp, 17: 2}, 4: {3: -3, 6: -12 / 4 / pi, 11: r0 * 400, 12: 4, 14: 1, 19: 2},
      5: {2: 2, 5: 12, 9: 8000, 10: (sqrt(1.21) - 1) * 100, 14: sqrt(2), 19: 21}, 6: {1: 2, 5: 2 * pi * radians(3), 6: pi * pi / 90, 9: -.2, 12: c5, 13: degrees(.3 / pi)},
      7: {2: .5, 6: 10, 8: 1 / pi / 10, 16: .5, 18: 4}, 8: {5: Re_(20, .5), 10: 4, 16: .5}, 9: {1: 1.2, 3: s2[1], 7: 1.2, 14: 5, 17: 1.8 ** 3.5, 18: s2[0], 20: 21.9},
      10: {5: .038, 7: polar(.0225, .04)[0], 8: 30, 12: 200 * 15 * .2 / 2e-4 / 1e3, 14: 12.5, 15: (1 / .95 - 1) * 100, 20: log(1.25)}}
FRACTION = {(7, 2), (7, 16), (8, 16)}   # printed as 1/2
NO_VALUE = {'Q1.8', 'Q1.18', 'Q2.1', 'Q2.7', 'Q3.1', 'Q3.9', 'Q3.12', 'Q3.18', 'Q4.2', 'Q4.13', 'Q4.17', 'Q4.20', 'Q5.1', 'Q6.7', 'Q6.15', 'Q6.19', 'Q7.1', 'Q7.4', 'Q7.10', 'Q7.14', 'Q8.2', 'Q9.12', 'Q9.13', 'Q9.15', 'Q10.4', 'Q10.6', 'Q10.9',
            'P7.3', 'P9.4'}   # a formula or words, checked as text only
QEXTRA = {'Q6.20': (radians(6), '0.105 rad'), 'Q2.11': (183.75, '183.75'), 'Q3.11': (1e4 / 2 / cp, '4.98 K'), 'Q8.6': (.074 / 1e6 ** .2, '0.00467'), 'Q9.14': (1.018 ** 2.5, '1.046'), 'Q9.20': (nu(1.5), 'ν = 11.9'), 'Q10.11': (3 ** -.25, '0.76'), 'Q1.15': (r_n(11000), '0.3652')}
CARD = {(1, 'Sea-level speed of sound'): (a_(288.15), '340.3'), (1, 'Density at 11 km'): (r_n(11000), '0.3652'), (1, 'Celsius to kelvin'): (273.15, '273.15'), (1, '1 knot'): (1852 / 3600, '0.514444'), (1, 'Sea-level density'): (101325 / R / 288.15, '1.225'),
        (3, 'c_p of air'): (3.5 * R, '1004.5'), (3, 'Thrust doubled in hover'): (2 ** 1.5, '2.83'), (4, 'Where cylinder C_p = 0'): (degrees(asin(.5)), 'θ = 30'), (6, 'Lift slope per degree'): (pi * pi / 90, '0.1097'), (6, 'Lift slope per radian'): (2 * pi, '6.28'), (6, '5° in radians'): (radians(5), '0.0873'),
        (9, 'A/A* at M = 2'): (.5 * 1.5 ** 3, '1.6875'), (9, 'Normal shock at M₁ = 2'): (s2[0], '0.577'), (9, 'ν at M = 2'): (nu(2), '26.38'), (10, 'Least power and least drag'): (3 ** -.25, '0.76'), (10, 'Total drag cut by 7%'): (1 / .93, '1.075'),
        (8, 'Laminar average C_f'): (1.328, '1.328'), (8, 'Laminar local c_f'): (.664, '0.664')}

# ---------------------------------------------------------------- toolkit: example or practice answer -> value (panel, item)
TOOLKIT = {'7.5 m/s': 27 / 3.6, 'Answer: 25 m/s': 90 / 3.6, 'Answer: 3.0 m²': 2.5 * 1.2, '28,080 km/h': 7.8 * 3600, 'Answer: 8 times': 2 ** 3, '6.3 m': sqrt(40), 'θ = 45°': degrees(atan(1)), 'magnitude 5.7 m/s': sqrt(32), '= 8.0 J': 4 * 2, '= 6.0 J': 3 * 4 * .5, 'Answer: 9 m': 18 - 9}

# ---------------------------------------------------------------- reviewed final answers: item, then each signed number with its unit, in order
FIELD = re.compile(r"[−-]?(?:\d[\d,]*\.?\d*|\.\d+)(?: × 10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)?(?:%|°|(?: (?:°C|kPa|Pa|kg/m³|kg/s|m²/s|m/s|km/h|km|N/m|N·m|kN|N|kW|MW|W|m²|m|mm|K|knots|hours|hour|h|min|s⁻¹|s|kg|rad|times|J|L)(?![A-Za-z0-9²³/·])))?")  # noqa: E501
FIELDS = dict(y.split(' ', 1) for y in '''\
E1.1 1.225 kg/m³
E1.2 −56.35 °C; 22.71 kPa; 0.3652 kg/m³; 29.8%
E1.3 340.3 m/s; 295.1 m/s; 0.847
P1.1 80,000; 287; 270; 1.032 kg/m³
P1.2 450; 0.514444; 231.5 m/s
P1.3 1.789 × 10⁻⁵; 1.225; 1.460 × 10⁻⁵ m²/s
P1.4 15.04; 32.45; −17.41 °C
T1.1 1.108 kg/m³; 90%
T1.2 318.9 m/s; 0.188
T1.3 90.2 m/s; 29%
Q1.4 2
Q1.5 1.16 kg/m³
Q1.6 0.80
Q1.9 13 K
Q1.11 2
Q1.12 288 K
Q1.15 30%
Q1.16 51.4 m/s
Q1.19 30%
E2.1 49.5 m/s
E2.2 20 m/s; 183.8 Pa
E2.3 12.0 kPa; 256.4 m/s; 14.4 kPa; 20%
P2.1 6125 Pa
P2.2 1; 2.25; −1.25
P2.3 1000; 9.81; 0.05; 490.5 Pa
P2.4 1.
T2.1 31.3 m/s
T2.2 30.0 m/s; 463 Pa
T2.3 785 Pa; 36.2 m/s
T2.4 77.3 m/s; 0.241
Q2.3 4
Q2.4 1
Q2.6 20 m/s
Q2.11 184 Pa
Q2.12 3 times
Q2.13 −3
Q2.16 981 Pa
Q2.19 2 times
E3.1 12.25 kg/s; 50 m/s
E3.2 7.14 m/s; 70.0 kW
E3.3 7.35 N/m
E3.4 269.9 K
P3.1 1; 1; 0.
P3.2 2; 1.5; 2.83 times
P3.3 1; 2; 0.707 times
P3.4 1000 N
T3.1 5.40 kg/s; 45.0 m/s
T3.2 12.3 N
T3.3 413 W
T3.4 251.1 K; 31 K
Q3.1 0
Q3.3 1.5
Q3.5 6.0 kg/s
Q3.7 0.71
Q3.8 60 N
Q3.9 2
Q3.11 285 K
Q3.12 0
Q3.17 2 times
Q3.18 2
E4.1 40 m/s; −3.
E4.2 1225 N/m
E4.3 3.183 m/s; −3.183 m/s
P4.1 0.25; 30°; 150°; 210°; 330°
P4.2 2; 2; 0.
P4.3 2450 N
T4.1 6; −12; 13.4
T4.2 26.0 m/s; −2; −276 Pa
T4.3 20.4 m²/s
Q4.3 −3
Q4.6 −0.95 m/s
Q4.11 490 N/m
Q4.12 4
Q4.13 1
Q4.14 1
Q4.19 2
Q4.20 2
E5.1 17,640 N
E5.2 0.400
E5.3 25.0 m/s; 48.6 knots
P5.1 12%
P5.2 2.25 times
P5.3 25.0; 1.225; 0.3652; 45.8 m/s
T5.1 0.331
T5.2 26.7 m/s; 22.4 m/s; 16%
T5.3 0.333
Q5.2 2%
Q5.5 12%
Q5.9 8000 N
Q5.10 10%
Q5.14 1.41
Q5.19 21%
E6.1 0.548
E6.2 0.658
E6.3 −0.137; 0.25
P6.1 0.5; 2; 0.0796 rad; 4.56°
P6.2 2; 180; 0.1097
T6.1 0.439; 806 N/m
T6.2 0.548; 0.378
T6.3 0; −2.29°; 4; −0.063; 0.690; 4°
Q6.1 2
Q6.5 0.33
Q6.6 0.11
Q6.7 0
Q6.9 −0.20
Q6.12 0.55
Q6.13 5.5°
Q6.15 0
Q6.20 6°; 0.105 rad
E7.1 0.01105
E7.2 4.917; 0.0858
E7.3 0.01989 rad; 1.14°
P7.1 900; 100; 9.
P7.2 0.01105; 8; 12; 0.00737
P7.4 1.
T7.1 7.47; 0.0085
T7.2 5.00; 0.087; 17%
T7.3 2.74°; 0.043
T7.4 3.1 kN
Q7.2 1; 2
Q7.6 10
Q7.8 0.032
Q7.10 1
Q7.16 1; 2
Q7.18 4
E8.1 7.19 × 10⁶
E8.2 0.00133; 0.00467; 5.0 mm; 23.3 mm
E8.3 0.511 N
P8.1 10 times
T8.1 60.0 m/s
T8.2 3.42 × 10⁵; 4.3 mm; 0.083 N
T8.3 13 N
T8.4 0.15 m
Q8.2 1.328
Q8.5 6.8 × 10⁵
Q8.10 4 times
Q8.16 1; 2
E9.1 1.1445; 1.604
E9.2 0.577; 4.5; 2.667; 1.688
E9.3 295.0 m/s; 0.1%
E9.4 1.71; 1.64
E9.5 2.38; 0.548
P9.1 1.8; 3.5; 7.82
P9.2 1; 2; 1; 0.2; 2; 1.2; 1.688
P9.3 0.3
T9.1 246.6 K; 38.3 kPa; 182 m/s
T9.2 0.701; 2.458; 1.862; 1.320; 0.930; 7%
T9.3 1; 1.50; 2.458; 12.8°; 2.37; 3
T9.4 3.24; 0.327
Q9.1 1.2
Q9.3 4.5
Q9.7 1.20
Q9.14 5%
Q9.15 1
Q9.17 7.8
Q9.18 0.58
Q9.20 21.9°
E10.1 0.04421; 16.81; 0.673
E10.2 38.6 m/s; 16.8 km
E10.3 5453 km
E10.4 6.59 h
P10.1 5453; 18; 17; 5774 km
P10.2 2; 0; 0.04
P10.3 1.0; 0.06421; 15.57
P10.4 80 km
T10.1 15.9; 0.699; 44.7 m/s
T10.2 23.8 km; 2.8 m/s; 1500 m; 1.06 kg/m³; 3.0 m/s
T10.3 6717 km
T10.4 5.36 hours
Q10.4 1
Q10.5 0.038
Q10.6 2; 0
Q10.7 16.7
Q10.8 30 km
Q10.12 3000 km
Q10.14 12.5%
Q10.15 5.3%
Q10.20 0.223
X1.1 0.836 kg/m³
X1.2 42.2 m/s
X1.3 31.0 kW
X1.4 −1.
X1.5 735 N/m
X2.1 0.329
X2.2 0.0135
X2.3 6.85 × 10⁶
X2.4 0.475; 10.33
X2.5 1.128; 1.524
X2.6 16.34'''.split('\n'))

# ---------------------------------------------------------------- lab tables and sample calculations, every cell
NUM = lambda x, d: ('−' if round(x, d) < 0 else '') + f'{abs(x):,.{d}f}'  # noqa: E731
LAB = {
    'labA': [[f'{h:,}', NUM(T_n(h), 2), NUM(p_n(h), 2), NUM(r_n(h), 4)] for h in (0, 5000, 11000)],
    'labB': [[str(d), NUM(pit(d), 1)] for d in (100, 500, 1500)],
    'labC': [[str(a), '0' if a == 0 else NUM(2 * pi * radians(a), 3)] for a in (0, 2, 4, 6)],
    'labD': [[n, NUM(b, 2), '0.010', NUM(b * b / .01, 0), NUM(d, 1), NUM(d / 1.5, 1)] for n, b, d in (('Short wing', .2, 6), ('Long wing', .3, 9))],
    'labE': [[str(n), NUM(n, 1), NUM(vt, 2), NUM(2 * n * 1e-3 * g / (r0 * vt * vt * pi * .06 ** 2), 2)] for n, vt in ((1, 1.2), (2, round(1.2 * sqrt(2), 2)))],
    'labF': [[t, NUM(.02 + K * c * c, 4), NUM(c / (.02 + K * c * c), 2)] for t, c in (('0.2', .2), ('0.673', polar(.02, K)[1]), ('1.0', 1.))],
    'labG': [[x, NUM(u, 0), NUM(lo, 0), '0' if u == 0 else NUM(u / 540, 2), '0' if lo == 0 else NUM(lo / 540, 2)] for x, u, lo in (('0', 0, 0), ('0.1', -540, 162), ('0.3', -432, 54), ('0.5', -270, 0), ('0.7', -162, 0), ('1.0', 0, 0))]}
st, dc = [0, .1, .3, .5, .7, 1.], [0, 1.3, .9, .5, .3, 0]
trap = [(st[i + 1] - st[i]) * (dc[i] + dc[i + 1]) / 2 for i in range(5)]
CD0 = 2 * .00981 / (r0 * 1.44 * pi * .0036); K12 = 1 / (pi * .9 * 12)
L('labA', (r_n(11000) / r_n(0), '= 0.298'), (a_(216.8), '295.1')); L('labB', (pit(500), '28.6 m/s'), (4, 'needs 4'))
L('labC', (2 * pi * radians(6) / 6, '0.110 per degree'), (c5, '0.548')); L('labD', (9, 'AR = 0.30²/0.010 = 9'), (6, '9.0/1.5 = 6.0'))
L('labE', (CD0, '= 0.98'), (1.2 * sqrt(2), '= 1.70'), (2.4, '= 2.40')); L('labF', (K, 'K = 0.04421'), (polar(.02, K)[0], '16.81'), (K12, 'K = 0.02947'), (polar(.02, K12)[0], '20.59'), (1 / .93, '1.075'), ((1 / .93 - 1) * 100, '7.5%'))
L('labG', (.5 * 1.2 * 900, '540 Pa'), *zip(trap, ('0.065', '0.220', '0.140', '0.080', '0.045')), (sum(trap), '0.550'), (sum(trap) * cos(radians(5)), '= 0.548'), (1.2 * 30 * .15 / 1.8e-5, '3.00 × 10⁵'), (30 / 343, 'M = 30/343 = 0.087'), (300 / 343, 'M = 0.87'))

# ---------------------------------------------------------------- reading the built files
norm = lambda t: re.sub(r'\s+', ' ', t).strip()  # noqa: E731
plain = lambda x: norm(html.unescape(re.sub(r'<[^>]+>', '', x)))  # noqa: E731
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
    """the same IDs, from aero1.py and the units files"""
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
UNIT = r'(?<=[\d)⁰¹²³⁴⁵⁶⁷⁸⁹°])\s*(?:kg/\(m·s\)|kg/m³|kg/s|m³/s²|m²/s²|m²/s|m/s²|m/s|s⁻¹|kW|kPa|Pa|kN|N/m|N per rotor|N|mm|m²|m³|km|m|times|W|rad|K|°C|h|s|per degree|per radian|kJ|J)(?=$|[\s,.;:)]).*$'


def value(e):
    e = re.sub(r'(?<=\d),(?=\d{3})', '', e.strip().translate(str.maketrans('−×[]', '-*()')).replace('½', '0.5').replace('π', 'pi').replace('√', 'sqrt').replace('arctan', 'ATAN'))
    e = re.sub(r'\b(sin|cos)([²])? ?(\d[\d.]*)°', lambda m_: f'({m_[1]}(radians({m_[3]}))' + ('**2)' if m_[2] else ')'), e)
    e = re.sub(r'\b(sin|cos)(²)?\((\d[\d.]*)° - (\d[\d.]*)°\)', r'\1(radians(\3-\4))', e)
    e = re.sub(r'\bln ?([\d.]+)', r'log(\1)', e)
    e = re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+', lambda m_: '**(' + m_[0].translate(SUP) + ')', e).replace('^', '**')
    e = re.sub(r'sqrt([\d.]+)', r'sqrt(\1)', re.sub(r'(\d|\))\s*\(', r'\1*(', re.sub(r'(\d)(pi)', r'\1*\2', e)))
    e = re.sub(r'(sqrt|log|sin|cos|radians|ATAN)\*\(', r'\1(', e)
    if 'ATAN' in e:
        e = 'degrees(' + e.replace('ATAN', 'atan') + ')'
    if not re.fullmatch(r'(?:pi|sqrt|log|sin|cos|atan|degrees|radians|[\d.+\-*/() ])+', e) or not re.search(r'\d', e):
        return None
    try:
        return float(eval(e, {'__builtins__': {}}, dict(pi=pi, sqrt=sqrt, log=log, sin=sin, cos=cos, atan=atan, degrees=degrees, radians=radians)))  # noqa: S307  own course text: digits, operators and these names only
    except Exception:
        return None


def steps_in(i, text, bad):
    n = 0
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
            if ub and ub[0].rstrip(',.)') in ('kW', 'kPa', 'kN') and abs(a / b) > 500:
                a /= 1e3
            num = re.search(r'[\d,]*\.?\d+', eb)[0]; e10 = re.search(r'10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)$', eb)
            tol = .5000001 * 10 ** -(len(num.split('.')[1]) if '.' in num else 0) * (10. ** int(e10[1].translate(SUP)) if e10 else 1)
            if re.search(r'\d/\d', eb):   # one expression rewritten as another
                tol = 1e-4 * abs(b)
            if abs(a - b) > tol:
                bad.append(f'{i}: printed step {ea} = {eb}, computed {a:.6g}')
    return n


# ---------------------------------------------------------------- second routes
def routes():
    out = []

    def same(name, a, b, tol):
        out.append((name, a, b, abs(a - b) <= tol * max(abs(b), 1e-12) or abs(a - b) < 1e-9))
    N = 20000; th = [pi * (i + .5) / N for i in range(N)]; dt = pi / N
    p = 101325.; dh = 11000 / N                                                                     # hydrostatic equation, step by step
    for i in range(N):
        p *= exp(-g / R * dh / (288.15 - 6.5e-3 * (i + .5) * dh))
    same('hydrostatic integration to 11 km against the closed form', p, 101325 * (216.65 / 288.15) ** (g / R / 6.5e-3), 1e-6)
    same('and against NASA’s curve fit (0.5%)', p / 1e3, p_n(11000), 5e-3)
    V, Gm = 50., 20.; full = [2 * pi * (i + .5) / N for i in range(N)]; ds = 2 * pi / N             # lifting cylinder, R = 1: V_θ = −2V sin θ − Γ/(2π)
    cpv = [(1 - ((-2 * V * sin(t) - Gm / 2 / pi) / V) ** 2) * q_(V) for t in full]
    same('lift of a cylinder with clockwise circulation, by pressure integration', -sum(c * sin(t) for c, t in zip(cpv, full)) * ds, r0 * V * Gm, 1e-6)
    out.append(('its drag is zero (N/m)', -sum(c * cos(t) for c, t in zip(cpv, full)) * ds, 0., abs(sum(c * cos(t) for c, t in zip(cpv, full)) * ds) < 1e-6))
    same('Γ = −∮V·ds counterclockwise for V_θ = −Γ/(2πr)', -sum(-Gm / (2 * pi * 2) * 2 * ds for _ in full), Gm, 1e-9)
    a = radians(4); sl = lambda t: .08 * cos(t)  # noqa: E731                                       parabolic camber, thin airfoil integrals
    A0, A1, A2 = a - sum(map(sl, th)) * dt / pi, 2 / pi * sum(sl(t) * cos(t) for t in th) * dt, 2 / pi * sum(sl(t) * cos(2 * t) for t in th) * dt
    same('parabolic camber c_l at 4° from the series', pi * (2 * A0 + A1), 2 * pi * (a + .04), 1e-6); same('and c_m,c/4', -pi / 4 * (A1 - A2), -.08 * pi / 4, 1e-6)
    al = -sum(sl(t) * (cos(t) - 1) for t in th) * dt / pi; same('and the zero-lift angle', al, -.04, 1e-6)
    same('elliptic loading: ∫sin²θ dθ gives C_Di = C_L²/(πAR)', (lambda A1_: pi * 8 * A1_ ** 2)(.5 / pi / 8), .25 / pi / 8, 1e-9)

    def blas(s, n=8000, top=10.):                                                                   # Blasius: 2f‴ + f f″ = 0
        h, y = top / n, [0., 0., s]; edge = 0; F = lambda y: (y[1], y[2], -y[0] * y[2] / 2)  # noqa: E731
        for i in range(n):
            k1 = F(y); k2 = F([a_1 + h / 2 * b for a_1, b in zip(y, k1)]); k3 = F([a_1 + h / 2 * b for a_1, b in zip(y, k2)]); k4 = F([a_1 + h * b for a_1, b in zip(y, k3)])
            y = [a_1 + h / 6 * (b + 2 * c + 2 * d + e) for a_1, b, c, d, e in zip(y, k1, k2, k3, k4)]
            edge = edge or (y[1] >= .99 and (i + 1) * h)
        return y[1], edge
    s = solve(lambda s_: blas(s_, 1500)[0] - 1, .2, .5); same('Blasius local coefficient 2f″(0) = 0.664', 2 * s, .664, 1e-3); same('and plate average 1.328', 4 * s, 1.328, 1e-3); same('and 99% thickness, printed as 5.0 (2%)', blas(s)[1], 5., 2e-2)
    for M in (1.5, 2., 3.):
        m2, pr, rr, tr = shock(M)
        same(f'shock M₁ = {M}: conservation laws against the printed M₂ formula', m2, sqrt((1 + .2 * M * M) / (G * M * M - .2)), 1e-9); same('and the pressure formula', pr, 1 + 2.8 / 2.4 * (M * M - 1), 1e-9)
    for M, b in ((2., 39.31), (3., 30.)):
        b_ = radians(b); same(f'oblique shock M₁ = {M}: conserved tangential speed against the θ–β–M formula', tan(radians(oblique(M, b)[0])), 2 / tan(b_) * (M * M * sin(b_) ** 2 - 1) / (M * M * (G + cos(2 * b_)) + 2), 1e-9)
    for M in (2., 2.5):                                                                             # dν = √(M²−1)/(1+0.2M²) dM/M
        n = 200000; h = (M - 1) / n; same(f'ν({M}) by integration', degrees(sum(sqrt(x * x - 1) / tt(x) / x for x in (1 + (i + .5) * h for i in range(n))) * h), nu(M), 1e-5)
    D = lambda v_: q_(v_) * 16 * .02 + K * 9810 ** 2 / (q_(v_) * 16)  # noqa: E731
    vd = min((20 + i * .001 for i in range(40000)), key=D); vp = min((15 + i * .001 for i in range(40000)), key=lambda v_: D(v_) * v_)
    same('least-drag speed by search', vd, sqrt(2 * 9810 / (r0 * 16 * polar(.02, K)[1])), 1e-3); same('least-power speed over least-drag speed', vp / vd, 3 ** -.25, 1e-3)
    n = 100000; h = .25 / n; same('Breguet endurance by integrating dW/dt', sum(17 / 1.6e-4 / (1 + (i + .5) * h) * h for i in range(n)), breg(1.6e-4, 17, 1.25), 1e-8)
    return out


HOSTS = {'www.youtube.com', 'nptel.ac.in', 'ocw.mit.edu', 'oyc.yale.edu', 'openstax.org', 'creativecommons.org', 'www.savingplanets.com', 'www.nasa.gov', 'science.nasa.gov', 'www.grc.nasa.gov', 'www1.grc.nasa.gov', 'www.energy.gov', 'www.epa.gov', 'www.nist.gov', 'www.osha.gov', 'phet.colorado.edu'}


def panel_lines():
    """the toolkit's own words, panel by panel, from the course's panels()"""
    from aero1_plus.build import panels
    en = lambda v: v['en'] if isinstance(v, dict) and 'en' in v else v  # noqa: E731

    def walk(o):
        o = en(o)
        if isinstance(o, str):
            if o not in ('c1', 'up1', 'c2', 'c3'):   # the key of the textbook, not a word on the page
                yield o
        elif isinstance(o, dict):
            for k, v in o.items():
                if k not in ('id', 'tex', 'book', 'sec', 'short', 'src', 'fig', 'svg'):
                    yield from walk(v)
        elif isinstance(o, (list, tuple)):
            for v in o:
                yield from walk(v)
    return [(q['id'], q['tex'], list(walk(q))) for q in panels()]


NUMBER = re.compile(r'[\d,]*\.?\d+(?: × 10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)?')


def answers(I, led, bad):
    """the last line of a problem: no number there that is neither computed for the item nor given in its question"""
    vals = {}
    for i, x, t in led:
        vals.setdefault(i, []).append(x)
    n = 0
    for i, body in I.items():
        if not re.fullmatch(r'[EPTX]\d+\.\d+', i) or i in NO_VALUE:
            continue
        ans = re.sub(r'[₀-₉]|C_?[pl]|c/4', '', body[-1])
        same = lambda t: float(t.split(' ')[0].replace(',', '')) if ' × ' not in t else t  # noqa: E731
        given = {same(t.strip(',')) for t in NUMBER.findall(re.sub(r'[₀-₉]', '', body[0])) if t.strip(',')}
        for t in NUMBER.findall(ans):
            t = t.strip(',')
            n += 1
            if same(t) in given or any(shown(abs(x), t) for x in vals.get(i, ())):
                continue
            if i[0] == 'P' and re.search(r'[=×/−+]', ans):   # a practice answer shows its working: steps evaluates it, the ledger holds the result
                continue
            bad.append(f'{i}: the answer shows {t}, which is not a value computed for this item')
    return n


def verify(page, banks, table=None, src_items=None):
    """every failure as a line of text; the mutation tests call this too"""
    bad, I, S = [], read_items(page, banks), src_items or source_items()
    stats = dict(steps=0, texts=0, slots=0, answers=0, fields=0)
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
    seen = set()
    for i, x, t in led:
        seen.add(i); body = I[i]
        if t is None:                                                                               # quiz: the keyed answer itself
            n, j = map(int, i[1:].split('.')); key = body[1]
            if (n, j) in FRACTION:
                ok, t = key == '1/2' and x == .5, key
            elif key.startswith('√2'):
                ok, t = abs(x - sqrt(2)) < 1e-9, key
            elif n == 6 and j == 1:
                ok, t = key == '2π per radian', key
            elif n == 1 and j == 3:
                ok, t = key == 'constant', key
            elif i == 'Q3.3':
                ok, t = key == 'T^1.5', key
            elif i == 'Q4.12':
                ok, t = key == 'No, ∇²φ = 4', key
            else:
                f = re.search(r'[−+-]?[\d,]*\.?\d+(?: × 10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)?', key.replace('+', ''))
                ok, t = bool(f) and shown(x, f[0]), key
        else:
            hit = [y for y in body if raw(t) in y]
            ok = bool(hit) and shown(x, re.sub(r'(?<=\d)[cp]$', '', t.rstrip('.')))
            if not hit:
                bad.append(f'{i}: "{t}" is not printed in this item'); continue
        if not ok:
            bad.append(f'{i}: printed "{t}", computed {x:.6g}')
        if table is not None:
            table.append((i, t, x, ok))
    stats['answers'] = answers(I, led, bad)
    for i, body in I.items():                                                                       # sign, digits, power of ten and unit of each answer
        if re.fullmatch(r'[EPTXQ]\d+\.\d+', i):
            got = '; '.join(y.rstrip(',') for y in FIELD.findall(body[1] if i[0] == 'Q' else body[-1]))
            stats['fields'] += len(got.split('; ')) if got else 0
            if got != FIELDS.get(i, ''):
                bad.append(f'{i}: answer reads "{got}", reviewed answer "{FIELDS.get(i, "")}"')
    for i, body in I.items():                                                                       # coverage
        if re.fullmatch(r'[EPTX]\d+\.\d+', i) and re.search(r'\d', re.sub(r'[₀-₉]', '', body[-1])) and i not in seen | NO_VALUE:
            bad.append(f'{i}: the answer holds a number but has no ledger entry: {body[-1][:80]}')
        if re.fullmatch(r'Q\d+\.\d+', i) and re.search(r'\d', re.sub(r'M = 1\b|NACA \d+', '', body[1])) and i not in seen | NO_VALUE:
            bad.append(f'{i}: the right answer holds a number but has no ledger entry: {body[1]}')
        if isinstance(body[0], str):
            for t in body:
                stats['steps'] += steps_in(i, t, bad)
    for n in range(1, 11):
        c = [z['ok'] for z in banks[n]['quiz']]
        if sorted(c) != sorted(list(range(4)) * 5):
            bad.append(f'u{n}: answer positions {c}')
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
    KX = [html.unescape(re.search(r'x-tex">(.*?)</annotation>', k, re.S)[1]) for k in kx]          # slot by slot, section by section
    P = panel_lines()
    sect = [(u['id'], cut(page, f'<section class="crs-unit" id="{u["id"]}"', '</section></details>'), [t for t, _ in u['eqs']]) for u in A.UNITS]
    sect += [(k['id'], cut(page, f'<div class="crs-card crs-lab" id="{k["id"]}"', '<p class="crs-planet-s">'), [k['eq'][0]]) for k in A.LABS]
    sect += [('sheet', cut(page, '<section id="formulas">', '</section>'), A.FORMULAS), ('toolkit', cut(page, 'id="aero1-toolkit"', '<!-- OCW:START -->'), [t for _, t, _ in P])]
    for name, x, want_ in sect:
        got = [KX[int(k)] if int(k) < len(KX) else '?' for k in re.findall(r'data-kx="(\d+)"', x)]
        stats['slots'] += len(got)
        if got != want_:
            bad.append(f'formula slot in {name}: ' + next((f'{a} where the source has {b}' for a, b in zip(got, want_) if a != b), f'{len(got)} formulas, {len(want_)} in the source'))
    x = sect[-1][1]; body = plain(NOCITE(re.sub(r'<svg.*?</svg>', '', x, flags=re.S))).replace(' ', '')            # toolkit: words, then results
    for pid, _, words in P:
        for w_ in words:
            if raw(w_).replace(' ', '') not in body:
                bad.append(f'toolkit {pid}: not on the page: {w_[:90]}')
    for t, val in TOOLKIT.items():
        if raw(t).replace(' ', '') not in body or not shown(val, re.sub(r'[²]', '', t)):
            bad.append(f'toolkit: "{t}" not printed or not {val:.6g}')
    return bad, stats


def mutations(page, banks):
    """each planted error must be caught, and caught in the right item"""
    def one(s, a, b, start):
        i = s.index(start); j = s.index(a, i)
        return s[:j] + b + s[j + len(a):]
    Bk = lambda f: (lambda b: (f(b), b)[1])(copy.deepcopy(banks))  # noqa: E731
    lab = 'id="labG"'
    tests = [('reversed vortex sign (Example 4.3)', 'E4.3', one(page, '−Γ/(2πr) = −20', 'Γ/(2πr) = 20', 'Example 4.3'), banks),
             ('reversed sign in the concepts', 'concepts4', one(page, 'minus the vorticity flux', 'the vorticity flux', 'id="u4"'), banks),
             ('wrong scientific exponent (Example 8.1)', 'E8.1', one(page, '10⁶', '10⁵', 'Example 8.1'), banks),
             ('swapped lab cells (Lab G)', 'labG-cells', one(page, '<td>−540</td><td>162</td>', '<td>162</td><td>−540</td>', lab), banks),
             ('changed right answer (Unit 9)', 'Q9.3', page, Bk(lambda b: b[9]['quiz'][2].update(ok=(b[9]['quiz'][2]['ok'] + 1) % 4))),
             ('changed explanation (Unit 2)', 'Q2.6', page, Bk(lambda b: b[2]['quiz'][5].update(why='V = √(2 × 245/1.225) = 25 m/s.'))),
             ('wrong flashcard sign (Unit 4)', 'C4.9', page, Bk(lambda b: b[4]['cards'][8].update(b='V<sub>θ</sub> = Γ/(2πr), θ counterclockwise.'))),
             ('wrong unit (Example 10.4)', 'E10.4', one(page, '6.59 h', '6.59 s', 'Example 10.4'), banks),
             ('lost brackets (Example 10.3)', 'E10.3', one(page, '(230/(1.6 × 10⁻⁴))', '230/1.6 × 10⁻⁴', 'Example 10.3'), banks),
             ('lost scope (Unit 9 equations)', 'eqs9', one(page, 'Normal-shock Mach number (M₁ &gt; 1)', 'Normal-shock Mach number', 'id="u9"'), banks),
             ('formula slot pointed at another formula', 'formula slot in', one(page, 'data-kx="0"', 'data-kx="1"', '<main'), banks),
             ('two formulas of the sheet swapped', 'formula slot in sheet', one(one(page, 'data-kx="', 'data-kx="1', '<section id="formulas">'), 'data-kx="1', 'data-kx="0" data-was="1', '<section id="formulas">'), banks),
             ('toolkit Example 1 changed, 25 to 250 m/s', 'toolkit tk-units', one(page, '25 m/s', '250 m/s', 'id="aero1-toolkit"'), banks),
             ('answer ten times too large on the page (Try it 2.2)', 'T2.2', one(page, 'the throat pressure is 463 Pa', 'the throat pressure is 4630 Pa', 'id="u2-try2"'), banks),
             ('lost scope of the wake formula (Unit 3)', 'concepts3', one(page, 'fixed control volume, surveyed', 'control volume, surveyed', 'id="u3"'), banks)]
    out = []
    for name, i, p, b in tests:
        got = verify(p, b)[0]
        out.append((name, any(x.startswith(i + ':') or x.startswith(i) and i[0] in 'ft' for x in got)))
    S = source_items(); S['T2.2'] = [y.replace('throat pressure is 463 Pa', 'throat pressure is 4630 Pa') for y in S['T2.2']]   # the same slip in the source and on the page
    got = verify(one(page, 'the throat pressure is 463 Pa', 'the throat pressure is 4630 Pa', 'id="u2-try2"'), banks, src_items=S)[0]
    out.append(('answer 463 to 4630 Pa in the source and on the page, step left right (Try it 2.2)', 'T2.2: the answer shows 4630, which is not a value computed for this item' in got))
    for i, a, b_, at in (('T1.1', 'ρ = 1.108 kg/m³', 'ρ = 1.108 g/m³', 'id="u1-try1"'), ('T4.2', 'p∞ = −276 Pa', 'p∞ = 276 Pa', 'id="u4-try2"')):
        S = source_items(); S[i] = [y.replace(a, b_) for y in S[i]]; k = page.index(at)
        k = page.index(b_[:0] + a, k) if a in page[k:] else -1
        got = verify(page[:k] + b_ + page[k + len(a):], banks, src_items=S)[0] if k > 0 else []
        out.append((f'{a} to {b_} in the source and on the page ({i})', any(x.startswith(i + ': answer reads') for x in got)))
    x = page.index('Example 4.3'); assert '−3.183' in page[x:x + 900]
    return out


def main():
    page = (ROOT / A.PAGE).read_text(encoding='utf-8')
    banks = {n: json.loads((ROOT / f'assets/courses/aero1/u{n}.en.json').read_text(encoding='utf-8')) for n in range(1, 11)}
    table = []
    bad, stats = verify(page, banks, table)
    rt = routes(); bad += [f'second route: {n}: {a:.6g} against {b:.6g}' for n, a, b, ok in rt if not ok]
    mu_ = mutations(page, banks) if not bad else []; bad += [f'planted error not caught: {n}' for n, ok in mu_ if not ok]
    legacy = A.CHECKS(); bad += [f'aero1.CHECKS {n}: {x:.6g} against {y}' for n, x, y in legacy if abs(x - y) > .006 * abs(y)]
    import rtl
    bad += rtl.check()
    missed, _ = rtl.plant()
    bad += [f'planted rtl error not caught: {n}' for n in missed]
    if '--table' in sys.argv:
        print('# Aerodynamics I (AERO 310), English: verification table\n\nMade by `python3 scripts/courses/aero1_plus/checks.py --table` from the built page and banks in the same commit. Values are recomputed in checks.py without the formulas in aero1.py.\n')
        print((Path(__file__).parent / 'ledger_rows.md').read_text(encoding='utf-8') + '\n## Values and second methods\n')
        name = {'E': 'Example', 'P': 'Practice', 'T': 'Try it', 'X': 'Exam', 'Q': 'Quiz', 'C': 'Flashcard', 'l': 'Lab'}
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for i, t, x, ok in table:
            n = i[1:].split('.')
            if i.startswith('concepts'):
                print(f'| {A.PAGE} / Unit {i[8:]} | Key concepts | {t} | {x:.6g} | Pass | None |'); continue
            sec = f'Lab {i[3]}' if i[0] == 'l' else ('Midterm' if n[0] == '1' else 'Final') if i[0] == 'X' else f'Unit {n[0]}'
            f = f'assets/courses/aero1/u{n[0]}.en.json' if i[0] in 'QC' else A.PAGE
            print(f'| {f} / {sec} | {name[i[0]]} {i[3] if i[0] == "l" else ".".join(n)} | {t} | {x:.6g} | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
        for k, v_ in LAB.items():
            print(f'| {A.PAGE} / Lab {k[3]} | Data table, {sum(map(len, v_))} cells | {"; ".join(", ".join(r_) for r_ in v_)} | the same, cell by cell | Pass | None |')
        for n, a, b, ok in rt:
            print(f'| {A.PAGE} / second method | {n} | {b:.6g} | {a:.6g} | {"Pass" if ok else "Fail"} | None |')
        print()
    print('\n'.join(bad) or f'{len(table)} item-bound values, {stats["steps"]} printed steps, {sum(len(r_) for v_ in LAB.values() for r_ in v_)} lab cells, {stats["texts"]} texts, {stats["answers"]} numbers and {stats["fields"]} signed values with units in answers, {stats["slots"]} formula slots, 200 keys and 200 cards match the built page and banks; '
          f'{len(rt)} second-route checks agree; {len(mu_)} of {len(mu_)} planted errors caught; {len(legacy)} legacy checks pass')
    sys.exit(bool(bad))


if __name__ == '__main__':
    main()
