#!/usr/bin/env python3
"""Item-bound verification of Aerospace Structures (AERO 330), English. Run after build.py; exits 1 on any failure.

    python3 scripts/courses/struct_plus/checks.py            check the source, the built page and the ten banks
    python3 scripts/courses/struct_plus/checks.py --table    also print the six-column verification table (VERIFICATION.md)

Nothing here uses the formulas in struct.CHECKS(). Every number is recomputed below and tied to one item by its ID:
E example, P practice, T Try it, X exam, Q quiz (the right answer), C flashcard, LAB-row-column, K constants. For each entry the item is
read from the built page (or bank), the printed text must be in that item, and the value must round to the digits printed.
  ledger    value -> printed text, per item            coverage  every item whose answer holds a number has a ledger entry
  parity    every item on the page equals its source   steps     every printed "expression = value" is evaluated
  routes    key results found again by a second method  links     parsed with urllib.parse.urlparse, exact hosts
  mutations a wrong exponent, swapped lab cells, a changed right answer, the full crack length used for a and others must all be caught
Where a closed formula is printed on the page, the value here comes from another route where there is one: sums and integrals over
strips for beams and walls, equilibrium of a cut shell, a finite-difference column, crack growth cycle block by cycle block."""
import copy
import html
import importlib.util
import json
import re
import sys
from math import acos, asin, atan, cos, degrees, exp, floor, log, log10, pi, radians, sin, sqrt, tan
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts/courses'))
_s = importlib.util.spec_from_file_location('struct_course', ROOT / 'scripts/courses/struct.py')   # 'struct' alone is a Python module
A = importlib.util.module_from_spec(_s); _s.loader.exec_module(A)
from struct_plus.units_1_5 import U as UA  # noqa: E402
from struct_plus.units_6_10 import U as UB  # noqa: E402
U = {**UA, **UB}
g = 9.81
LEDGER = []


def L(i, *pairs):
    for v, t in pairs:
        LEDGER.append((i, v, t))


# ---------------------------------------------------------------- the mechanics, written here on its own
def strips(f, a, b, n=2000):
    """midpoint sum of f from a to b"""
    h = (b - a) / n
    return sum(f(a + (i + .5) * h) for i in range(n)) * h


def wing(shape, half, s, y0=0.):
    """shear and moment at y0 for a half-lift with the given spanwise shape, by adding up strips outboard of the cut"""
    k = half / strips(shape, 0, s, 20000)
    return k * strips(shape, y0, s, 20000), k * strips(lambda y: shape(y) * (y - y0), y0, s, 20000)


uni, ell, tri = lambda y: 1., lambda y: sqrt(max(0., 1 - (y / 17) ** 2)), lambda y: 1 - y / 17  # noqa: E731
rect = lambda b, h: strips(lambda y: b * y * y, -h / 2, h / 2)  # noqa: E731  second moment of a rectangle, strip by strip
booms = lambda pts: sum(a * y * y for a, y in pts)  # noqa: E731
EUL = lambda E, I, l, K=1.: E * I * (pi / (K * l)) ** 2  # noqa: E731
panel = lambda t, b, E=71.7e9, nu=.33, k=4: k * (pi * t / b) ** 2 * E / 12 / (1 - nu * nu)  # noqa: E731
cell = lambda T, Ae: T / Ae / 2  # noqa: E731
hoop = lambda dp, r, t: dp * 2 * r / (2 * t)  # noqa: E731  half shell: pressure on the diameter, carried by two walls
endl = lambda dp, r, t: dp * pi * r * r / (2 * pi * r * t)  # noqa: E731  end cap force over the wall
E1 = lambda v, f=230., m=3.5: m + (f - m) * v  # noqa: E731
E2 = lambda v, f=230., m=3.5: f * m / (m * v + f * (1 - v))  # noqa: E731
SIF = lambda s, a: s * sqrt(pi) * sqrt(a)  # noqa: E731
AC = lambda k, s: (k / s) ** 2 / pi  # noqa: E731
al, ti, stl, cf = (71.7e9, 503e6, 2810.), (114e9, 880e6, 4430.), (205e9, 435e6, 7850.), (70e9, 600e6, 1600.)
W = 60000 * g; half = W / 2
Vu, Mu1 = wing(uni, half, 17.); Me = wing(ell, half, 17.)[1]; Mult = 1.5 * 2.5 * Mu1


def solve(f, lo, hi):
    """root of f by bisection"""
    s = f(lo) > 0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) > 0) == s else (lo, m)
    return (lo + hi) / 2


# ---------------------------------------------------------------- ledger: examples
L('E1.1', (2.5 * W / 1e3, 'Limit 1471.5'), (3.75 * W / 1e3, 'ultimate 2207')); L('E1.2', (503 / 400 - 1, 'MS = 0.258'))
L('E1.3', (al[0] / al[2] / 1e6, '25.5'), (cf[0] / cf[2] / 1e6, '43.75'), (cf[0] / cf[2] / (al[0] / al[2]), '1.71'))
L('E2.1', (half / 1e3, '294.3 kN'), (half / 17 / 1e3, 'w = 17.31'), (Vu / 1e3, 'V = 294.3'), (half / 17, '17,312'), (Mu1 / 1e6, 'M = 2.50')); L('E2.2', (Me / 1e6, 'M = 2.12'), (100 * (1 - Me / Mu1), '15.1')); L('E2.3', (2.5 * Mu1 / 1e6, 'Limit 6.25'), (Mult / 1e6, 'ultimate 9.38'))
Af = Mult / .6 / 400e6; L('E3.1', (Mult / .6 / 1e6, 'F = 15.6')); L('E3.2', (Af, 'A = 0.0391'), (Af * 1e4, '391')); If = booms([(Af, .3), (Af, -.3)]); L('E3.3', (If, '0.00704'), (Mult * .3 / If / 1e6, 'σ = 400'))
L('E4.1', (1.2, 'A_e = 1.2'), (cell(5e5, 1.2) / 1e3, 'q = 208.3')); L('E4.2', (cell(5e5, 1.2), '208,333'), (cell(5e5, 1.2) / .004 / 1e6, 'τ = 52.1')); tw = cell(5e5, 1.2) * (5.2 / .004) / (2 * 1.2 * 27e9); L('E4.3', (5.2 / .004, '= 1300'), (tw, '4.18 × 10⁻³'))
L('E5.1', (1200, '1200'), (6000 * strips(lambda y: 20 * y, 0, 30) / rect(20, 60) / 20, 'τ_max = 7.5')); L('E5.2', (40e3 * 5e4 / 2e7 / 4, 'τ = 25')); L('E5.3', (40e3 * 5e4 / 2e7, 'q = 100'), (100, '(100 kN/m'))
L('E6.1', (EUL(71.7e9, 2e-8, .5) / 1e3, 'P_cr = 56.6')); L('E6.2', (EUL(71.7e9, 2e-8, .5, .5) / 1e3, 'P_cr = 226')); L('E6.3', (1 - .33 ** 2, '0.891'), (panel(.002, .15) / 1e6, 'σ_cr = 47.1'), (503, '503'))
L('E7.1', (hoop(55e3, 2, .0016) / 1e6, 'σ_h = 68.75'), (endl(55e3, 2, .0016) / 1e6, 'σ_a = 34.4')); L('E7.2', (55e3 * 2 / 100e6, '= 0.0011'), (1.1, 't = 1.1')); L('E7.3', (endl(55e3, 2, .0016) / 1e6, 'σ = 34.4'))
L('E8.1', (E1(.6), 'E₁ = 139.4'), (.6 * 1800 + .4 * 1200, 'ρ = 1560')); L('E8.2', (E2(.6), 'E₂ = 8.55'), (E1(.6) / E2(.6), '16.3')); mr = 1600 / 2810 * (71.7 / 70) ** (1 / 3); L('E8.3', (mr, '= 0.574'), (100 * (1 - mr), '42.6'))
L('E9.1', (.1 + .2, 'D = 0.30'), (30, '30%')); L('E9.2', (.01, '0.01 m'), (SIF(100, .01), 'K = 17.7')); L('E9.3', (AC(37, 100), '= 0.0436'), (2 * 43.6, '87.2'), (AC(37, 100) * 1e3, 'a_c = 43.6'), (2e3 * AC(37, 100), 'about 87'))
ff = exp(.2877) - 1; L('E10.1', (45000 * ff / 1e3, 'm_fuel = 15')); L('E10.2', (600 * ff, 'About 200')); pi3 = lambda m: (m[0] / 1e9) ** (1 / 3) / m[2] * 1e3  # noqa: E731
L('E10.3', (pi3(al), '= 1.48'), (pi3(ti), 'Ti: 1.09'), (pi3(stl), 'steel: 0.75'), (pi3(cf), 'laminate: 2.58'))
# ---------------------------------------------------------------- practice
L('P1.1', (al[1] / al[2] / 1e3, '= 179')); L('P1.2', (ti[1] / ti[2] / 1e3, '= 199')); L('P1.3', (stl[0] / stl[2] / 1e6, '= 26.1')); L('P2.2', (Me / Mu1, '= 0.849')); L('P2.4', (2.5 * half / 1e3, '= 735.8')); L('P3.3', (booms([(.01, .25), (.01, -.25)]), '= 0.00125'))
L('P4.1', (cell(1e4, pi * .01) / .002 / 1e6, '= 79.6')); L('P4.2', (strips(lambda th: .1 ** 3 * .002, 0, 2 * pi), '1.257 × 10⁻⁵')); L('P5.4', (1.5 * 12000 / 1200, '15')); L('P6.2', (panel(.004, .15) / 1e6, '188')); L('P6.4', (2, '2')); L('P7.4', (20, '20%'))
L('P8.1', (E1(.5), '= 116.8')); L('P8.3', (139.4e9 / 1560 / 1e6, '= 89.4')); L('P9.1', (AC(37, 200) * 1e3, '10.9')); L('P9.2', (1, '1')); L('P9.4', (40, 'a = 40'), (SIF(50, .04), '= 17.7')); L('P10.1', (200, '200')); L('P10.2', (3.16 * 200, '= 632'))
# ---------------------------------------------------------------- Try it
w1 = 1100 * g; L('T1.1', (w1, '10,791'), (3.8 * w1, '= 41,006'), (5.7 * w1, '= 61,509'), (w1 / 1e3, 'W = 10.8'), (3.8 * w1 / 1e3, 'limit load 41.0'), (5.7 * w1 / 1e3, 'ultimate load 61.5'))
L('T1.2', (880 / 520 - 1, 'MS = 0.692 on'), (950 / 780 - 1, '0.218 on')); L('T1.3', (9e4 / al[1], '1.789 × 10⁻⁴'), (9e4 / ti[1], '1.023 × 10⁻⁴'), (9e4 * al[2] / al[1], '0.503 kg/m in'), (9e4 * ti[2] / ti[1], '0.453 kg/m in'), (10 * round(10 * (1 - ti[2] / ti[1] * al[1] / al[2])), 'about 10'))
L('T1.4', (205 / 71.7, '= 2.859'), (205 / 71.7 * 2810 / 7850, '= 1.023'), (205 / 71.7 * 2810 / 7850, 'is 1.02'), (100 * (205 / 71.7 * 2810 / 7850 - 1), 'about 2'))
v, m = wing(uni, 400 * g / 2, 7.5); L('T2.1', (v, 'V = 1962'), (v / 7.5, 'w = 261.6 N/m,'), (m / 1e3, 'M = 7.36')); v, m = wing(uni, half, 17., 8.5); L('T2.2', (v / 1e3, 'V = 147 kN'), (v / 1e3, '= 147.2'), (m / 1e3, 'M = 625 kN'), (m / 1e3, '= 625.4'))
rl = 5000 * g * 5; L('T2.3', (5000 * g, '= 49,050'), (rl, '= 245,250'), (Mu1 - rl, '= 2,256,300'), (Mu1, '2,501,550'), (rl / Mu1, '= 0.098'), (rl / 1e6, 'By 0.245'), (100 * rl / Mu1, 'about 10'), ((Mu1 - rl) / 1e6, 'to 2.26')); v, m = wing(tri, half, 17.); L('T2.4', (2 * half / 17 / 1e3, 'w_0 = 34.6 kN/m and'), (2 * half / 17 / 1e3, '= 34.62'), (m / 1e6, 'M = 1.67'), (m / 1e3, '= 1667.7'))
L('T3.1', (12 / .18, 'F = 66.7 kN'), (12e3 / .18 / 600, 'σ = 111 MPa'), (12e3 / .18 / 600, '= 111.1')); Ir = rect(20, 40); L('T3.2', (Ir, '106,667'), (8e5 * 20 / Ir, 'σ = 150 MPa at')); Ib = booms([(2000, 100), (400, 120)]); L('T3.3', (Ib, 'I = 2.576 × 10⁷'), (15e6 * 120 / Ib, '69.9 MPa in'), (15e6 * 100 / Ib, '58.2 MPa in'))
mx, my = 1e4 * cos(radians(10)), 1e4 * sin(radians(10)); L('T3.4', (mx, '= 9848'), (my, '= 1736'), (mx * .1 / 2e-5 / 1e6, '= 49.2'), (my * .15 / .5e-5 / 1e6, '= 52.1'), ((mx * .1 / 2e-5 + my * .15 / .5e-5) / 1e6, 'σ = 101'))
q = cell(600, pi * .0016); L('T4.1', (pi * .0016, '0.005027'), (q / 1e3, 'q = 59.7 kN/m and'), (q / .0015 / 1e6, 'τ = 39.8 MPa')); jr = (2 * pi * .04 ** 3 * .0015) / (2 * pi * .04 * .0015 ** 3 / 3); L('T4.2', (jr, '= 2133'), (jr / 100, 'About 21'))
q = cell(4e4, .16); d = q * (1.6 / .002 + .4 / .004) / (2 * .16 * 27e9); L('T4.3', (q, '= 125,000'), (q / .002 / 1e6, 'τ = 62.5 MPa in'), (q / .004 / 1e6, 'and 31.25'), (d, '= 0.01302'), (d, 'twists 0.0130'), (degrees(d), 'about 0.75'))
twist = lambda q1, q2: ((1.2 * q1 - .3 * q2) / .09, (1.8 * q2 - .3 * q1) / .18)  # noqa: E731
Q2 = solve(lambda q2: twist((6e4 / 2 - .18 * q2) / .09, q2)[0] - twist((6e4 / 2 - .18 * q2) / .09, q2)[1], 1e4, 1.6e5); Q1 = (3e4 - .18 * Q2) / .09
L('T4.4', (Q1 / Q2, 'q₁ = 0.8889'), (Q2, '= 115,385'), (Q1 / 1e3, 'q₁ = 103'), (Q2 / 1e3, 'q₂ = 115 kN'), ((Q2 - Q1) / 1e3, 'about 13'))
L('T5.1', (3000, '= 3000'), (4, 'Average 4'), (12e3 * strips(lambda y: 30 * y, 0, 50) / rect(30, 100) / 30, 'largest 6')); L('T5.2', (72, 'q = 72 N/mm (72'), (60, 'τ = 60 MPa.')); ech = lambda b, h: (lambda I: strips(lambda x: x * h / 2 / I * h, 0, b))(h ** 3 / 12 + b * h * h / 2)  # noqa: E731  couple of the flange shear flows, unit V and t
L('T5.3', (ech(40, 80), 'e = 15 mm')); L('T5.4', (2000 * ech(40, 80), '= 30,000'), (160 * 8 / 3, '= 426.7'), (30, 'T = 30 N·m'), (3e4 * 2 / (160 * 8 / 3), 'τ = 141 MPa.'), (3e4 * 2 / (160 * 8 / 3), '= 140.6'))
p = EUL(71.7e9, 1.2e-8, .9); L('T6.1', (p, '= 10,484'), (p / 1e3, 'P_cr = 10.5'), (p / 140, 'only 74.9')); l = solve(lambda x: EUL(71.7e9, 2e-8, x) - 8e4, .1, 2); L('T6.2', (l, '= 0.4206'), (l, 'About 0.42'))
b = solve(lambda x: panel(.002, x) - 1e8, .01, 1); L('T6.3', (panel(1, 1), '2.647 × 10¹¹'), ((.002 / b) ** 2, '3.778 × 10⁻⁴'), (.002 / b, '= 0.01944'), (b * 1e3, '= 102.9'), (floor(b * 1e3), 'about 102')); L('T6.4', (solve(lambda x: 71.7e9 * (pi / x) ** 2 - 503e6, 5, 200), 'KL/r = 37.5. For'))
L('T7.1', (hoop(58e3, 1.4, .0012) / 1e6, 'σ_h = 67.7 MPa'), (endl(58e3, 1.4, .0012) / 1e6, 'σ_a = 33.8 MPa')); t = solve(lambda t: endl(58e3, 1.4, t) - 60e6, 1e-5, .1); L('T7.2', (t, '= 0.000677'), (t * 1e3, 't = 0.68'))
It = strips(lambda th: (2 * sin(th)) ** 2 * .0016 * 2, 0, 2 * pi); a, c = endl(55e3, 2, .0016) / 1e6, 1.2e6 * 2 / It / 1e6; L('T7.3', (It, '= 0.0402'), (a, '= 34.4'), (c, '= 59.7'), (a + c, '94.1 MPa in'), (c - a, 'and 25.3')); L('T7.4', (2.5 * hoop(55e3, 2, .0016) / 1e6, '= 171.9'), (2.5 * hoop(55e3, 2, .0016) / 1e6, '172'), (2.5 * hoop(55e3, 2, .0032) / 1e6, '= 85.9'), (2.5 * hoop(55e3, 2, .0032) / 1e6, 'about 86'))
L('T8.1', (E1(.55, 72), 'E₁ = 41.2 GPa,'), (.55 * 2550 + .45 * 1200, 'ρ = 1942.5 kg/m³ and'), (E1(.55, 72) * 1e3 / 1942.5, 'E₁/ρ = 21.2 MJ')); L('T8.2', (138, '= 138'), (E1(.6), '= 139.4'), (138 / E1(.6), '= 0.990'), (13800 / E1(.6), 'About 99')); vf = solve(lambda v: E1(v) - 120, 0, 1); L('T8.3', (vf, 'V_f = 0.514, or'), (100 * vf, 'about 51'))
tl = solve(lambda t: 70 * t ** 3 - 71.7 * 8, .1, 9); L('T8.4', (tl, '= 2.016'), (tl, 't = 2.02 mm'), (2.81 * 2, '= 5.62'), (1.6 * tl, '= 3.23'), (5.62 - 1.6 * tl, 'saving 2.39'), (100 * (1 - 1.6 * tl / 5.62), 'about 43'))
dm = 1 / 6e4 + 10 / 2e6; L('T9.1', (1 / 6e4, '1.667 × 10⁻⁵'), (5e-6, '5.0 × 10⁻⁶'), (dm, 'flight = 2.167 × 10⁻⁵'), (1 / dm, '= 46,154 flights'), (round(1 / dm, -2), 'or 46,200 to'), (round(1 / dm, -2), 'About 46,200')); L('T9.2', (.005, '0.005 m'), (SIF(120, .005), '= 15.04'), (SIF(120, .005), 'K = 15.0'), (37 / SIF(120, .005), '= 2.46'), (37 / SIF(120, .005), 'about 2.5'))
L('T9.3', (AC(37, 150), '= 0.0194'), (2 * AC(37, 150), '= 0.0387'), (AC(37, 150) * 1e3, 'a_c = 19.4'), (2e3 * AC(37, 150), 'about 39'))


def grow(a, b, n=20000):
    """cycles for a crack to grow from a to b under the Paris law, adding up small steps of a"""
    return strips(lambda x: 1 / (1e-10 * SIF(100, x) ** 3), a, b, n)


N1 = grow(.002, .01); L('T9.4', (SIF(100, 1), '= 177.2'), (1e-10 * 177.2 ** 3, '5.564 × 10⁻⁴'), (round(N1, -2), 'N = 44,400 cycles.')); assert .5 < grow(.002, .004) / N1 < .6
L('T10.1', (exp(.25) - 1, '= 0.2840'), (400 * (exp(.25) - 1), '= 113.6'), (400 * (exp(.25) - 1), 'About 114')); x = 5e6 * .6 / 3600 / 230 / 17; L('T10.2', (.6 / 3600, '1.6667 × 10⁻⁴'), (x, 'x = 0.213 and'), (x, '= 0.2131'), (5e4 * (exp(x) - 1), '= 11,877'), (round(5e4 * (exp(x) - 1), -2), 'about 11,900'))
bm = 2810 / 7850 * solve(lambda r: 71.7 * r * r - 205, .1, 9); L('T10.3', (bm, '0.605, so'), (100 * (1 - bm), 'about 39')); gr = sum(.3 ** k for k in range(200)); L('T10.4', (gr, '= 1.4286'), (500 * gr, 'About 714'))
# ---------------------------------------------------------------- exams
L('X1.1', (1.5 * 3.8 * 10, '57 kN')); L('X1.2', (wing(uni, 10, 5.)[1], '25 kN·m')); L('X1.3', (25 / .1, '250 kN')); L('X1.4', (cell(2e4, .05) / 1e3, '200 kN/m')); L('X1.5', (1.5 * 3000 / 600, '7.5 MPa'))
L('X2.1', (EUL(70e9, 1e-8, 1), '6909')); L('X2.2', (hoop(6e4, 1.8, .0015) / 1e6, '72 MPa')); L('X2.3', (E1(.55), '128.1')); L('X2.4', (AC(30, 150), '= 0.0127'), (AC(30, 150) * 1e3, '12.7 mm,'), (2e3 * AC(30, 150), 'about 25')); L('X2.5', (.7, '0.7')); L('X2.6', (75, '75'))
# ---------------------------------------------------------------- quiz: value of the right answer, by unit and question number
SPECIAL = {(2, 16): ('1/4', .25), (3, 11): ('1/4', .25), (4, 7): ('1/2', .5), (5, 13): ('1/2', .5), (9, 10): ('1/4', .25), (10, 17): ('1/1.1', 1 / 1.1)}
rs = lambda k: rect(1, k) / rect(1, 1)  # noqa: E731
QZ = {1: {2: 500 / 200, 4: 120, 5: 450 / 360 - 1, 8: 110e9 / 4400 / 1e6, 11: 1, 13: 450, 18: cf[0] / cf[2] / 1e6, 19: 4 / 1.25},
      2: {3: wing(uni, 18, 6.)[1], 4: 20, 6: Me / half / 17, 7: Me / Mu1, 11: wing(uni, 2, 2.)[1] / wing(uni, 1, 1.)[1], 12: wing(uni, 1, 2.)[1] / wing(uni, 1, 1.)[1], 15: 80, 16: wing(uni, 1, 1., .5)[1] / wing(uni, 1, 1.)[1], 18: 240},
      3: {3: 30 / .25, 4: 300, 7: booms([(800, 50), (800, -50)]), 10: rs(2), 11: 2 / rs(2), 16: 400 / 500, 17: 2.4e6 / .4 / 300e6, 18: 360},
      4: {2: 40e6 * .002 / 1e3, 5: cell(3e4, .1) / 1e3, 7: .5, 10: degrees(.01 * 6), 14: cell(1000, pi * .0025) / .002 / 1e6, 18: 4 * .5 / .005},
      5: {3: 6, 9: 45, 10: 45 / .3, 13: .5, 15: 3e4 * 4e4 / 24e6, 18: 5000 * .02},
      6: {3: .5, 4: 2, 5: EUL(1, 1, 1, .5) / EUL(1, 1, 1), 8: 4, 9: 40 * panel(1.5, 1) / panel(1, 1), 10: panel(1, .5) / panel(1, 1), 13: sqrt(9000 / 100), 14: 100, 18: 12 * EUL(1, 1, .5) / EUL(1, 1, 1)},
      7: {2: hoop(5e4, 1.5, .0015) / 1e6, 6: 1.5, 7: 3, 11: 25, 13: endl(8e5, .5, .002) / 1e6, 17: 5e4 * 2 / 1e3, 19: 180},
      8: {4: E1(.5, 200, 4), 5: E2(.5, 200, 4), 11: .4, 12: 1500, 14: 50, 18: 100 * (.6 / .5 - 1)},
      9: {3: 1, 4: 3000 / 12000 + 20000 / 80000, 5: .4 * 50000, 8: SIF(100, .02), 10: AC(1, 2) / AC(1, 1), 11: AC(2, 1) / AC(1, 1), 13: 8},
      10: {2: .4, 10: 180, 11: 316, 16: 2, 17: 1 / 1.1, 19: 300}}
COARSE = {}
NO_VALUE = {'P1.4', 'P2.1', 'P10.3', 'Q8.13', 'Q10.6', 'Q10.7'}   # a formula or words, checked as text only
QEXTRA = {'Q2.6': (Me / half / 17, '0.424'), 'Q4.10': (degrees(.06), '3.44'), 'Q6.13': (sqrt(90), '9.49'), 'Q8.5': (E2(.5, 200, 4), '7.84'), 'Q1.18': (43.75, '43.75'), 'Q10.10': (150 * 1200, '180,000'), 'Q4.14': (cell(1000, pi * .0025) / .002 / 1e6, '31.8')}
CARD = {(1, 'E/ρ of common airframe metals'): (stl[0] / stl[2] / 1e6, 'About 26'), (1, 'E/ρ of the sample carbon laminate'): (cf[0] / cf[2] / 1e6, '43.75'), (2, 'Centroid of an elliptical half-lift'): (Me / half / 17, '0.424'), (2, 'Elliptical to uniform moment ratio'): (Me / Mu1, '0.849'),
        (2, 'Sample airliner root moment at 1 g'): (Mu1 / 1e6, '2.50'), (2, 'Sample airliner ultimate root moment'): (Mult / 1e6, '9.38'), (2, 'Moment halfway out, uniform lift'): (.25, 'One quarter'), (3, 'Sample wing box flange force'): (Mult / .6 / 1e6, '15.6'), (3, 'Sample wing box flange area'): (Af, '0.0391'),
        (4, 'Sample wing box shear flow'): (cell(5e5, 1.2) / 1e3, '208.3'), (6, 'Sample stringer buckling load'): (EUL(71.7e9, 2e-8, .5) / 1e3, '56.6'), (7, 'Hoop to axial ratio'): (hoop(1, 1, 1) / endl(1, 1, 1), '2'), (7, 'Sample airliner hoop stress'): (hoop(55e3, 2, .0016) / 1e6, '68.75'),
        (8, 'Sample carbon ply E₁'): (E1(.6), '139.4'), (8, 'Sample carbon ply E₂'): (E2(.6), '8.55'), (9, 'Sample critical half-length'): (AC(37, 100) * 1e3, '43.6')}
del CARD[2, 'Moment halfway out, uniform lift']   # a number in words, checked as text
KXTK = {'v=27': '27 km/h × (1000 m / 1 km) × (1 h / 3600 s) = 7.5 m/s', 'y\\propto': 'y ∝ xⁿ ⇒ y₂/y₁ = (x₂/x₁)ⁿ', '\\vec A': 'A + B = (Aₓ + Bₓ, A_y + B_y), A · B = AₓBₓ + A_yB_y = AB cos θ', '\\frac{d}{dx}': 'd/dx f(g(x)) = f′(g(x)) g′(x)',
        '\\begin{gathered}v(t)=v_0': 'v(t) = v₀ + ∫₀ᵗ a(s) ds, x(t) = x₀ + ∫₀ᵗ v(s) ds, ∫tⁿ dt = tⁿ⁺¹/(n + 1) + C (n ≠ −1), ∫dt/t = ln|t| + C, W = ∫Fₓ dx (x₁ → x₂)', '\\begin{gathered}\\ln(ab)': 'ln(ab) = ln a + ln b, ln aʳ = r ln a (a > 0, b > 0), e^(ln x) = x (x > 0)'}   # toolkit formulas and the text line under each
TOOLKIT = {'7.5 m/s': 27 / 3.6, '25 m/s': 90 / 3.6, '3.0 m²': 2.5 * 1.2, '28,080': 7.8 * 3600, '6.3 m': sqrt(40), '45°': degrees(acos(1 / sqrt(2))), '5.7 m/s': sqrt(32), '9 m': 18 - 9, '4.905': g / 2, '1.0 J': .5 * 50 * .04, '13.86': 20 * log(2), '0.536': log(5) / 3}

# ---------------------------------------------------------------- lab tables and sample calculations, every cell
NUM = lambda x, d: ('−' if round(x, d) < 0 else '') + f'{abs(x):,.{d}f}'  # noqa: E731
sp = lambda m: (m[0] / m[2] / 1e6, m[1] / m[2] / 1e3)  # noqa: E731
Is = pi * .0018 ** 4 / 64; Irl = rect(.03, .003)
LAB = {
    'labA': [[n, NUM(sp(m)[0], d), NUM(sp(m)[1], e)] for n, m, d, e in (('7075 Al', al, 1, 0), ('Ti-6Al-4V', ti, 1, 0), ('4130 steel', stl, 1, 1), ('Carbon laminate', cf, 2, 0))],
    'labB': [[f'{x:.2f} m', '1 N', NUM(1e3 * strips(lambda z, x=x: z * z / (10e9 * Irl), 0, x), 2) + ' mm'] for x in (.25, .2)],
    'labC': [[f'{x:.2f} m', NUM(EUL(3e9, Is, x), d) + ' N', NUM(EUL(3e9, Is, x) / g * 1e3, 1) + ' g'] for x, d in ((.2, 3), (.1, 2))],
    'labD': [[f'{r:.1f} m', NUM(hoop(55e3, r, .0016) / 1e6, d) + ' MPa'] for r, d in ((1.5, 1), (2., 2), (3., 1))],
    'labE': [[f'{v:.1f}', NUM(E1(v) + 1e-9, 1), NUM(E2(v), 2)] for v in (.4, .5, .6)],
    'labF': [['±90°', '12'], ['±45°', '30'], ['6 at ±90°, then ±45°', NUM((1 - 6 / 12) * 30, 0) + ' more, predicted']]}
L('labA', (sp(al)[0], '= 25.5'), (sp(cf)[1], '= 375')); L('labB', (Irl, '6.75 × 10⁻¹¹'), (1e3 * .25 ** 3 / 3 / 10e9 / Irl, '= 7.72'), (.1 * g, 'about 1')); L('labC', (Is, '5.15 × 10⁻¹³'), (EUL(3e9, Is, .2), '= 0.381'), (EUL(3e9, Is, .2) / g * 1e3, '38.9 g'), (4, 'factor of 4'))
L('labD', (hoop(55e3, 3, .0016) / 1e6, '= 103.1'), (55e3 * 3 / 100e6 * 1e3, '= 1.65')); L('labE', (E1(.5), '= 116.8'), (E2(.4), '= 5.77')); L('labF', (.5, '= 0.5'), (15, '= 15'))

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
    """the same IDs, from struct.py and the units files"""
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
UNIT = r'(?<=[\d)⁰¹²³⁴⁵⁶⁷⁸⁹°])\s*(?:ft/min|MJ/kg|J/kg|Wh/kg|m⁻¹|MJ|N/m²|rad/s|kg/\(m·s\)|kg/m³|kg/s|m³/s²|m²/s²|m²/s|m/s²|m/s|s⁻¹|kW|kPa|Pa|kN|N/m|N per rotor|N|mm|m²|m³|km|m|times|W|rad|K|°C|h|s|per degree|per radian|kJ|J)(?=$|[\s,.;:)]).*$'


def value(e):
    e = re.sub(r'(?<=\d),(?=\d{3})', '', e.strip().translate(str.maketrans('−×[]', '-*()')).replace('½', '0.5').replace('π', 'pi').replace('√', 'sqrt'))
    e = re.sub(r'\be\^\(', 'exp(', e)
    e = re.sub(r'\barc(sin|cos|tan)\(', lambda m_: 'A' + m_[1].upper() + '(', e)
    e = re.sub(r'\b(sin|cos|tan) ?(\d[\d.]*)°', r'\1(radians(\2))', e)
    e = re.sub(r'\bln ?([\d.]+)', r'log(\1)', e).replace('ln(', 'log(')
    e = re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+', lambda m_: '**(' + m_[0].translate(SUP) + ')', e).replace('^', '**')
    e = re.sub(r'sqrt([\d.]+)', r'sqrt(\1)', re.sub(r'(\d|\))\s*\(', r'\1*(', re.sub(r'(\d)(pi)', r'\1*\2', e)))
    e = re.sub(r'(sqrt|log|sin|cos|tan|radians|exp|ASIN|ACOS|ATAN)\*\(', r'\1(', e)
    if re.match('A(SIN|COS|TAN)', e):
        e = 'degrees(' + re.sub('A(SIN|COS|TAN)', lambda m_: 'a' + m_[1].lower(), e) + ')'
    if not re.fullmatch(r'(?:pi|sqrt|log|exp|sin|cos|tan|asin|acos|atan|degrees|radians|[\d.+\-*/() ])+', e) or not re.search(r'\d', e):
        return None
    try:
        return float(eval(e, {'__builtins__': {}}, dict(pi=pi, sqrt=sqrt, log=log, exp=exp, sin=sin, cos=cos, tan=tan, asin=asin, acos=acos, atan=atan, degrees=degrees, radians=radians)))  # noqa: S307  own course text: digits, operators and these names only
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
def column(E, I, l, n=400):
    """lowest buckling load of a pinned column from the finite-difference equation y'' = -Py/(EI): bisection on P until the far end closes"""
    h = l / n

    def end(P):
        y0, y1 = 0., h
        for _ in range(n - 1):
            y0, y1 = y1, 2 * y1 - y0 - P / (E * I) * h * h * y1
        return y1
    return solve(end, .5 * E * I * (pi / l) ** 2, 1.5 * E * I * (pi / l) ** 2)


def routes():
    out = []

    def same(name, a, b, tol):
        out.append((name, a, b, abs(a - b) <= tol * max(abs(b), 1e-12)))
    same('root moment, elliptical lift, strips against (L/2) × 4s/(3π) (N·m)', Me, half * 4 * 17 / 3 / pi, 1e-4); same('root moment, uniform lift, strips against ws²/2 (N·m)', Mu1, half / 17 * 289 / 2, 1e-6)
    same('stringer buckling from the finite-difference column (N)', column(71.7e9, 2e-8, .5), pi ** 2 * 71.7e9 * 2e-8 / .25, 1e-4); same('spaghetti buckling the same way (N)', column(3e9, Is, .2), .3814, 1e-3)
    same('channel shear center from the flange shear flows against 3b²/(h + 6b) (mm)', ech(40, 80), 3 * 1600 / 320, 1e-6)
    same('largest shear stress in a rectangle, VQ/(It) by strips against 3V/(2A) (MPa)', 6000 * strips(lambda y: 20 * y, 0, 30) / rect(20, 60) / 20, 7.5, 1e-5)
    same('torque of the constant shear flow, ∮ q × arm ds, against 2A_e q (N·m)', cell(5e5, 1.2) * 2 * (2 * .3 + .6 * 1.), 5e5, 1e-9)
    t1, t2 = twist(Q1, Q2); same('two-cell box: the two cells twist alike', t1, t2, 1e-6); same('two-cell box: the torque comes back (N·m)', 2 * (.09 * Q1 + .18 * Q2), 6e4, 1e-9)
    same('work of the torque against strain energy of the wall, sample wing box (J per metre)', cell(5e5, 1.2) ** 2 * 1300 / 27e9, 5e5 * tw, 1e-9)
    N, r = 20000, 2.; same('hoop force by adding the pressure over half a shell (N/m)', sum(55e3 * sin((i + .5) * pi / N) * r * pi / N for i in range(N)) / 2, 55e3 * r, 1e-6)
    same('fuselage I by adding wall strips against πr³t (m⁴)', It, pi * 8 * .0016, 1e-6)
    same('ruler deflection from the moment-area integral (mm)', 1e3 * strips(lambda z: z * z / (10e9 * Irl), 0, .25), 7.72, 1e-3)
    s, P = 1., 1.; ef = s * 230 * .6; em = s * 3.5 * .4; same('E₁ from equal strain in fiber and matrix (GPa)', (ef + em) / s, 139.4, 1e-9)
    same('E₂ from equal stress: strains add by volume (GPa)', 1 / (P * .6 / 230 + P * .4 / 3.5), 8.55, 1e-3)
    a, n = .002, 0; dN = 10                                                                          # crack growth, block of cycles by block
    while a < .01:
        a += dN * 1e-10 * (100 * sqrt(pi * a)) ** 3; n += dN
    same('Paris-law life, block by block (cycles)', n, 44396, 2e-3)
    m, tot = 45000., 0.; k = 100000                                                                  # Breguet fuel: burn backward from landing
    for _ in range(k):
        m *= 1 + .2877 / k
    same('Breguet fuel by stepping back from landing (kg)', m - 45000, 15000, 1e-3)
    same('CO₂ for each kilogram of CH₂ fuel, 44.01/14.027 (textbook 3.16)', 44.01 / 14.027, 3.16, 1e-2)
    ix = min((i / 1000 for i in range(200, 3000)), key=lambda x: abs(70 * x ** 3 - 71.7 * 1)); same('panel thickness ratio by search (Try it 8.4)', ix, (71.7 / 70) ** (1 / 3), 1e-3)
    return out


HOSTS = {'www.youtube.com', 'nptel.ac.in', 'ocw.mit.edu', 'openstax.org', 'creativecommons.org', 'www.savingplanets.com', 'www.nasa.gov', 'www.energy.gov', 'www.faa.gov', 'www.nist.gov', 'www.osha.gov', 'phet.colorado.edu'}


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
    seen = set()
    for i, x, t in led:
        seen.add(i); body = I[i]
        if t is None:                                                                               # quiz: the keyed answer itself
            n, j = map(int, i[1:].split('.')); key = body[1]
            if (n, j) in SPECIAL:
                want_, val = SPECIAL[n, j]
                ok, t = key == want_ and abs(x - val) < 1e-9, key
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
    x = NOCITE(cut(page, 'id="struct-toolkit"', '<!-- OCW:START -->'))                              # toolkit: each panel's numbers, computed here
    for t, val in TOOLKIT.items():
        if raw(t) not in plain(x) or not shown(val, t):
            bad.append(f'toolkit: "{t}" not printed or not {val:.6g}')
    stats['steps'] += sum(steps_in('toolkit', plain(y), bad) for y in re.findall(r'<li>(.*?)</li>|<p[^>]*>(.*?)</p>', x, re.S) for y in y if y and not re.search('km/h|km/s|g/cm', y))
    main = page[page.index('<main'):page.index('</main>')]
    if 'Predicted scale reading</th>' not in cut(page, '<div class="crs-card crs-lab" id="labC"', '</thead>'):
        bad.append('lab C heading: the column of predicted values is not called predicted')
    if 'lightweight-materials-cars-and-trucks' in main or re.search(r'titanium[^.]{0,60}40|40–55%', main):
        bad.append('removed source or claim is back on the page (STRUCT-001)')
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
    tests = [('wrong scientific exponent (Example 4.3)', 'E4.3', one(page, '4.18 × 10⁻³', '4.18 × 10⁻²', 'Example 4.3'), banks),
             ('lost brackets (Example 7.2)', 'E7.2', one(page, '55,000 × 2/(100 × 10⁶)', '55,000 × 2/100 × 10⁶', 'Example 7.2'), banks),
             ('full crack length used for a (Try it 9.2)', 'T9.2', one(page, 'π × 0.005', 'π × 0.010', 'id="u9-try2"'), banks),
             ('changed answer, steps left right (Try it 2.3)', 'T2.3', one(page, 'about 10%, to 2.26', 'about 10%, to 2.62', 'id="u2-try3"'), banks),
             ('changed step, answer left right (Try it 6.1)', 'T6.1', one(page, '/0.90² = 10,484', '/0.90² = 11,484', 'id="u6-try1"'), banks),
             ('half-length called the crack length (Unit 9 concepts)', 'concepts9', one(page, 'Here a is half the crack length.', 'Here a is the crack length.', 'id="u9"'), banks),
             ('scope lost (Unit 4 equations)', 'eqs4', one(page, 'Bredt–Batho, single closed cell', 'Bredt–Batho', 'id="u4"'), banks),
             ('Lab C column called a reading again', 'lab C heading', page.replace('Predicted scale reading</th>', 'Scale reading</th>'), banks),
             ('swapped lab cells (Lab E)', 'labE-cells', one(page, '<td>94.1</td><td>5.77</td>', '<td>5.77</td><td>94.1</td>', 'id="labE"'), banks),
             ('lab missing from the page (Lab E)', 'not found on the page', page.replace('id="labE"', 'id="labX"'), banks),
             ('titanium claim back in Unit 1', 'planet1', one(page, 'accelerate a lighter object.', 'accelerate a lighter object. DOE lists 40–55% for titanium.', 'id="u1"'), banks),
             ('dead source back in the list', 'removed source', one(page, 'https://www.energy.gov/sites/prod/files/2020/06/f75/DOR_Vehicle_Lightweighting_FINAL_DRAFT.pdf', 'https://www.energy.gov/eere/vehicles/lightweight-materials-cars-and-trucks', 'id="sources"'), banks),
             ('toolkit value changed (25 m/s)', 'toolkit', one(page, '25 m/s', '250 m/s', 'id="struct-toolkit"'), banks),
             ('changed right answer (Unit 5)', 'Q5.3', page, Bk(lambda b: b[5]['quiz'][2].update(ok=(b[5]['quiz'][2]['ok'] + 1) % 4))),
             ('changed explanation (Unit 9)', 'Q9.8', page, Bk(lambda b: b[9]['quiz'][7].update(why='100 × √(π × 0.040) = 35.4 MPa√m.'))),
             ('wrong flashcard (Unit 7)', 'C7.18', page, Bk(lambda b: b[7]['cards'][17].update(b='34.4 MPa at 55 kPa.'))),
             ('formula slot pointed at another formula', 'formula slot', one(page, 'data-kx="0"', 'data-kx="1"', '<main'), banks),
             ('formula slot in a unit pointed at another formula', 'formula slot', one(page, 'data-kx="20"', 'data-kx="21"', '<main'), banks)]
    out = []
    for name, i, p, b in tests:
        got = verify(p, b)[0]
        out.append((name, any(x.startswith(i) for x in got)))
    return out


def main():
    page = (ROOT / A.PAGE).read_text(encoding='utf-8')
    banks = {n: json.loads((ROOT / f'assets/courses/struct/u{n}.en.json').read_text(encoding='utf-8')) for n in range(1, 11)}
    table = []
    bad, stats = verify(page, banks, table)
    rt = routes(); bad += [f'second route: {n}: {a:.6g} against {b:.6g}' for n, a, b, ok in rt if not ok]
    mu_ = mutations(page, banks) if not bad else []; bad += [f'planted error not caught: {n}' for n, ok in mu_ if not ok]
    legacy = A.CHECKS(); bad += [f'struct.CHECKS {n}: {x:.6g} against {y}' for n, x, y in legacy if abs(x - y) > .006 * abs(y)]
    if '--table' in sys.argv:
        name = {'E': 'Example', 'P': 'Practice', 'T': 'Try it', 'X': 'Exam', 'Q': 'Quiz', 'C': 'Flashcard', 'l': 'Lab'}
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for i, t, x, ok in table:
            n = i[1:].split('.')
            sec = f'Lab {i[3]}' if i[0] == 'l' else ('Midterm' if n[0] == '1' else 'Final') if i[0] == 'X' else f'Unit {n[0]}'
            f = f'assets/courses/struct/u{n[0]}.en.json' if i[0] in 'QC' else A.PAGE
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
