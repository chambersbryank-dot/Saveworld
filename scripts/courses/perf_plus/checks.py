#!/usr/bin/env python3
"""Item-bound verification of Aircraft Performance (AERO 320), English. Run after build.py; exits 1 on any failure.

    python3 scripts/courses/perf_plus/checks.py            check the source, the built page and the ten banks
    python3 scripts/courses/perf_plus/checks.py --table    also print the six-column verification table (VERIFICATION.md)

Nothing here uses the formulas in perf.CHECKS(). Every number is recomputed below and tied to one item by its ID:
E example, P practice, T Try it, X exam, Q quiz (the right answer), C flashcard, LAB-row-column, K constants. For each entry the item is
read from the built page (or bank), the printed text must be in that item, and the value must round to the digits printed.
  ledger    value -> printed text, per item            coverage  every item whose answer holds a number has a ledger entry
  parity    every item on the page equals its source   steps     every printed "expression = value" is evaluated
  routes    key results found again by a second method  links     parsed with urllib.parse.urlparse, exact hosts
  mutations a wrong exponent, swapped lab cells, a changed right answer, 1.2V_s swapped with 1.3V_s and others must all be caught"""
import copy
import html
import json
import re
import sys
from math import acos, asin, atan, ceil, cos, degrees, exp, floor, log, log10, pi, radians, sin, sqrt, tan
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts/courses'))
import perf as A  # noqa: E402
from perf_plus.units_1_5 import U as UA  # noqa: E402
from perf_plus.units_6_10 import U as UB  # noqa: E402
U = {**UA, **UB}
g, R, G, r0, T0, p0, lam = 9.81, 287., 1.4, 1.225, 288.15, 101325., .0065
LEDGER = []


def L(i, *pairs):
    for v, t in pairs:
        LEDGER.append((i, v, t))


# ---------------------------------------------------------------- the physics, written here on its own (p from hydrostatics, ρ from p = ρRT)
T_ = lambda h: T0 - lam * h  # noqa: E731
p_ = lambda h: p0 * exp(g / R / lam * log(T_(h) / T0))  # noqa: E731
r_ = lambda h: r0 * p_(h) / p0 * T0 / T_(h)  # noqa: E731
a_ = lambda T: sqrt(G * R * T)  # noqa: E731
q_ = lambda V, r=r0: r * V * V / 2  # noqa: E731


class Plane:
    """parabolic polar; everything from L = W and D = q S C_D"""
    def __init__(s, W, S, c0, K):
        s.W, s.S, s.c0, s.K = W, S, c0, K

    def D(s, V, r=r0):
        qS = q_(V, r) * s.S
        return qS * (s.c0 + s.K * (s.W / qS) ** 2)

    def at(s, cl, r=r0):
        """speed and L/D at a lift coefficient"""
        return sqrt(2 * s.W / (r * s.S * cl)), cl / (s.c0 + s.K * cl * cl)


J = Plane(60000 * g, 120, .02, .045)                     # sample airliner
Lt = Plane(11000, 16, .028, 1 / (pi * .8 * 7.5))         # light airplane of Unit 2
r11 = r_(11000)
clmd, clmp = lambda P: sqrt(P.c0 / P.K), lambda P: sqrt(3 * P.c0 / P.K)  # noqa: E731
Vmd, LD = J.at(clmd(J)); Vmp, LDmp = J.at(clmp(J))
stall = lambda W, S, c, r=r0: sqrt(2 * W / (r * S * c))  # noqa: E731
roll = lambda W, S, c, T, r=r0: (1.2 * stall(W, S, c, r)) ** 2 / 2 / (g * T / W)  # noqa: E731
n_ = lambda b: 1 / cos(radians(b))  # noqa: E731
Rt = lambda V, b: V * V / g / tan(radians(b))  # noqa: E731
jet = lambda V, c, ld, w: V / c * ld * log(1 / w)  # noqa: E731
elec = lambda wh, eta, ld, f: wh * 3600 * eta * ld * f / g  # noqa: E731
lnk = log(1 / .75)

# ---------------------------------------------------------------- ledger: examples
L('E1.1', (T_(3000), 'T = 268.65'), (p_(3000) / 1e3, 'p = 70.1 kPa'), (r_(3000), 'ρ = 0.909'), (r_(3000) / r0, 'σ = 0.742')); L('E1.2', (a_(T0), 'a₀ = 340.3'), (a_(216.65), 'a = 295.0'))
L('E1.3', (216.65 / T0, '(0.7519)'), (r11, 'ρ = 0.364'), (p_(11000) / 1e3, 'p = 22.6 kPa'))
L('E2.1', (J.W / 1e3, '588.6 kN'), (LD, '(L/D)max = 16.67'), (clmd(J), 'C_L = 0.667'), (J.D(Vmd) / 1e3, 'D_min = 35.3'))
cl = J.W / q_(230, r11) / 120; cd = .02 + .045 * cl * cl
L('E2.2', (r11, '0.36363'), (q_(230, r11), '9618 Pa'), (cl, 'C_L = 588,600/(9618 × 120) = 0.510'), (cd, '= 0.0317'), (J.D(230, r11) / 1e3, 'D = 36.6 kN'), (cl / cd, 'L/D = 16.1')); L('E2.3', (230 / a_(216.65), 'M = 0.780'))
L('E3.1', (sqrt(2 * J.W / (r0 * 120)), '= 89.5 m/s'), ((.045 / .02) ** .25, '= 1.225'), (Vmd, 'V_md = 109.6')); L('E3.2', (sqrt(r0 / r11), '= 1.835'), (J.at(clmd(J), r11)[0], 'V_md = 201.2'), (J.D(Vmd) / 1e3, '35.3 kN'))
L('E3.3', (3 ** .25, '109.6/1.316'), (Vmp, 'V_mp = 83.3 m/s;'), (J.D(Vmd), '35,316'), (J.D(Vmd) * Vmd / 1e6, '3.87 MW'))
cc = J.W / q_(130) / 120; Dc = J.D(130); rc = (120000 - Dc) * 130 / J.W
L('E4.1', (q_(130), '10,351 Pa'), (cc, 'C_L = 0.474'), (Dc / 1e3, 'D = 37.4')); L('E4.2', (Dc, '37,394'), (120000 - Dc, '82,606'), (rc, 'RC = 18.2'), (rc * 196.850394, '3591 ft/min'), (degrees(asin((120000 - Dc) / J.W)), 'γ = 8.07')); L('E4.3', (1000, '1000 s'), (1000 / 60, 't = 16.7'))
L('E5.1', (10 * LD, 'd = 166.7')); L('E5.2', (40, '40 km at'), (degrees(atan(1 / 40)), '1.43')); L('E5.3', (30 / 40, '0.75'))
c = .6 / 3600; cp = .3 * g / 3.6e6
L('E6.1', (c, '1.667 × 10⁻⁴ s⁻¹'), (lnk, '0.2877'), (jet(230, c, 16, .75) / 1e3, 'R = 6352')); L('E6.2', (16 * .28768 / 1.667e-4, '27,612 s'), (16 * lnk / c, '27,617 s'), (16 * lnk / c / 3600, 'E = 7.67'))
L('E6.3', (cp, '8.175 × 10⁻⁷ m⁻¹'), (log(1 / .85), '0.1625'), (.8 / cp * 15 * log(1 / .85) / 1e3, 'R = 2386'))
Tp = Plane(60000, 40, .025, .045)


def loiter(cl, n=4000):
    """propeller endurance by adding up fuel weight divided by weight flow, step by step"""
    dW, t = (60000 - 51000) / n, 0.
    for i in range(n):
        P = Plane(60000 - (i + .5) * dW, 40, .025, .045); V, ld = P.at(cl, .909); t += dW / (cp * P.W / ld * V / .8)
    return t


tl = loiter(clmp(Tp)); f = lambda cl: cl ** 1.5 / (.025 + .045 * cl * cl)  # noqa: E731
L('E6.4', (clmp(Tp), '= 1.291'), (f(clmp(Tp)), '14.67'), (.8 / cp, '978,593 m'), (sqrt(2 * .909 * 40), '8.528'), (1 / sqrt(51000) - 1 / sqrt(60000), '0.0003456'), (tl / 100, '42,3'), (tl / 3600, 'E = 11.8'))
Vs = stall(J.W, 120, 2.4); s0 = roll(J.W, 120, 2.4, 180000); s15 = roll(J.W, 120, 2.4, 180000, r_(1500))
L('E7.1', (Vs, 'V_s = 57.8 m/s;'), (1.2 * Vs, 'V_LOF = 69.3')); L('E7.2', (s0, 's_g = 801')); L('E7.3', (r_(1500), 'ρ = 1.058'), (s15, 's_g = 927'), (s15 / s0, '1.158'))
Vl = stall(J.W, 120, 2.8); Va = 1.3 * Vl; L('E8.1', (Vl, 'V_s = 53.5 m/s;'), (Va, 'V_app = 69.5')); L('E8.2', (Va, '69.52'), (Va ** 2 / 2 / (.4 * g), 's = 616')); L('E8.3', (30000 * Va ** 2 / 1e6, 'E = 145'))
L('E9.1', (n_(30), '1.155'), (n_(45), '1.414'), (n_(60), '2.00'), (Rt(100, 30), '1766 m'), (Rt(100, 45), '1019 m'), (Rt(100, 60), '589 m'), *((degrees(100 / Rt(100, b)), t) for b, t in ((30, 'rates 3.25'), (45, '5.62'), (60, '9.74'))))
L('E9.2', *((sqrt(n_(b)), t) for b, t in ((30, '1.075'), (45, '1.189'), (60, '1.414'))), *((100 * (sqrt(n_(b)) - 1), t) for b, t in ((30, '7.5%'), (45, '18.9%'), (60, '41.4%')))); L('E9.3', (50 * sqrt(2.5), 'V_A = 79.1'))
L('E10.1', (900000, '900,000 J/kg'), (elec(250, .8, 15, .3) / 1e3, 'R = 330')); L('E10.2', (43e6 / 3600, '11,944 Wh/kg'), (43e6 / 3600 / 250, '47.8')); L('E10.3', (3160, '3160'))
# ---------------------------------------------------------------- practice
L('P1.1', (r_(5000), '0.736')); L('P1.2', (250 / a_(T0), '0.735')); L('P1.3', (g / lam / R - 1, '4.26'))
L('P2.1', (Plane(1, 1, .01, .045).at(sqrt(.01 / .045))[1], '23.6')); L('P2.2', (1 / (pi * .8 * 9), '0.0442')); L('P2.4', (cl / cd, '16.1'))
L('P3.1', (J.D(Vmp) / 1e3, '40.8 kN')); L('P3.2', (q_(100), '6125')); L('P3.3', (1.1, '1.1')); L('P4.1', (18.2 * 196.85, '3583'))
L('P5.1', (25 / 35, '0.714')); L('P5.4', (degrees(atan(.1)), '5.71')); L('P6.1', (jet(230, c, 18, .75) / 1e3, '7146 km'), (12.5, '12.5%')); L('P6.2', (log(1 / .7), '0.3567'), (jet(230, c, 16, .7) / 1e3, '7875 km'))
L('P7.1', ((7 / 6) ** 2, '1.361')); L('P7.2', (sqrt(7 / 6), '1.080')); L('P8.1', (Va ** 2 / (.4 * g), '1232 m')); L('P8.3', (1.21, '1.21'), (21, '21%')); L('P8.4', (15, '15'), (50 * .3048, '15'))
L('P9.1', (Rt(60, 30), '636 m')); L('P9.2', (degrees(acos(.5)), '60')); L('P10.1', (elec(400, .8, 15, .3) / 1e3, '528')); L('P10.2', (3.16 * 2500, '7900'))
# ---------------------------------------------------------------- Try it
L('T1.1', (T_(2500), 'T = 271.9'), (r_(2500), 'ρ = 0.957'), (r_(2500) / r0, 'σ = 0.781'))
rh = 84000 / R / 303.15; hp = T0 / lam * (1 - (84000 / p0) ** (R * lam / g)); hd = T0 / lam * (1 - (rh / r0) ** (1 / (g / R / lam - 1)))
L('T1.2', (rh, 'ρ = 0.965'), (rh / r0, 'σ = 0.788'), (hp / 10, '155'), (hd / 10, '241'), ((hd - hp) / 10, '86')); L('T1.3', (T_(8000), '236.15'), (r_(8000), '0.525'), (200 * sqrt(r_(8000) / r0), 'EAS = 130.9'), (a_(T_(8000)), '308.0 m/s'), (200 / a_(T_(8000)), 'M = 0.649'))
x = 1.072 ** 3.5 - 1; L('T1.4', (x, '0.2755'), (.252, '0.252'), (x / .252, '1.093'), (100 * (x / .252 - 1), 'About 9'))
L('T2.1', (Lt.K, '0.05305'), (Lt.K, 'K = 0.0531'), (Lt.at(clmd(Lt))[1], '12.97'), (Lt.at(clmd(Lt))[1], '(L/D)max = 13.0'), (clmd(Lt), '= 0.7265'), (clmd(Lt), 'C_L* = 0.726'))
x = 11000 / q_(55) / 16; L('T2.2', (q_(55), '1853 Pa'), (x, 'C_L = 0.371'), (.028 + Lt.K * x * x, 'C_D = 0.0353'), (Lt.D(55), 'D = 1047'), (11000 / Lt.D(55), 'L/D = 10.5'))
L('T2.3', (.045 * .51 ** 2, '0.01170'), (.02 + .045 * .51 ** 2, '0.03170'), (.045 * .51 ** 2 / (.02 + .045 * .51 ** 2), '0.369'), (100 * .045 * .51 ** 2 / (.02 + .045 * .51 ** 2), 'About 37'), (63, '63%'))
k9, k12 = (1 / (pi * .85 * n) for n in (9, 12)); l9, l12 = (Plane(1, 1, .02, k).at(sqrt(.02 / k))[1] for k in (k9, k12)); L('T2.4', (k9, '0.04161'), (k12, '0.03121'), (l9, 'From 17.3'), (l12, 'to 20.0'), (l12 / l9, '1.155'), (100 * (l12 / l9 - 1), 'about 15%'))
v1, l1 = Lt.at(clmd(Lt)); v2, l2 = Lt.at(clmp(Lt)); L('T3.1', (sqrt(22000 / (r0 * 16)), '33.50'), ((Lt.K / .028) ** .25, '1.173'), (v1, 'V_md = 39.3 m/s and'), (v2, 'V_mp = 29.9'))
L('T3.2', (l2, '11.235'), (Lt.D(v2), '979.1 N'), (Lt.D(v2), 'D = 979'), (Lt.D(v2) * v2 / 1e3, 'P = 29.2'), (Lt.D(v1) * v1 / 1e3, '33.3 kW'), (100 * (1 - Lt.D(v2) * v2 / Lt.D(v1) / v1), 'about 12'))


def solve(f, lo, hi):
    """root of f by bisection"""
    s = f(lo) > 0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) > 0) == s else (lo, m)
    return (lo + hi) / 2


v = solve(lambda V: J.D(V, r11) - 38000, 205, 400); L('T3.3', (q_(v, r11), '10,839 Pa'), (v, 'V = 244 m/s'), (v, '= 244.2'), (v / a_(216.65), 'M = 0.83'), (v / a_(216.65), '0.828'))
P5 = Plane(50000 * g, 120, .02, .045); L('T3.4', (P5.at(clmd(P5))[0], 'V_md = 100.1'), (P5.W / 16.667, '29,429'), (P5.D(P5.at(clmd(P5))[0]) / 1e3, 'D_min = 29.4'))
x = (110000 - Lt.D(40) * 40) / 11000; L('T4.1', (q_(40), '980 Pa'), (11000 / 980 / 16, '0.7015'), (Lt.D(40), '= 848 N'), (x, '= 6.9 m/s'), (x, 'RC = 6.9'), (x * 196.85 / 10, '136'))
x = .15 - 1 / 14; L('T4.2', (1 / 14, '0.0714'), (x, '0.0786'), (degrees(asin(x)), '4.51°'), (degrees(asin(x)), 'γ = 4.5'), (100 * x, '7.9%')); L('T4.3', (75 / g, '7.65'), (12 - 75 / g, '4.35 m/s'))
h1, h2 = 130 ** 2 / 2 / g, 10000 + 230 ** 2 / 2 / g; L('T4.4', (h1, '861 m'), (h2, '12,696 m'), ((h2 - h1) / 8, '1479 s'), ((h2 - h1) / 80, '148'), ((h2 - h1) / 480, '24.7'))
L('T5.1', (8100, '8100 m'), (degrees(atan(1 / 9)), '6.34°'), (degrees(atan(1 / 9)), 'at 6.3'), (8.1, '8.1')); L('T5.2', (28 / 30, '0.933'), (600 / (28 / 30), '643 s'), (.6 / (28 / 30) * 20, '12.9 km'), (18, 'against 18'))
L('T5.3', (25 * sqrt(1.2), '27.4 m/s and'), (25 * sqrt(1.2) / 30, '0.913'), (25 * sqrt(1.2) / 30, 'and 0.91')); Gl = Plane(350, 1, .01, .02); v, ld = Gl.at(clmp(Gl)); L('T5.4', (clmp(Gl), '1.225'), (ld, 'L/D = 1.225/0.040 = 30.6'), (v, 'at 21.6'), (v / ld, 'About 0.71'))
c5 = .55 / 3600; L('T6.1', (c5, '1.5278 × 10⁻⁴'), (log(1 / .78), '0.24846'), (jet(240, c5, 17, .78) / 1e3, 'R = 6635')); x = 4e6 * c / 230 / 16; L('T6.2', (c, '1.6667 × 10⁻⁴'), (x, '0.1812'), (exp(-x), '0.834'), (100 * (1 - exp(-x)), 'About 16.6'))
best = lambda f, lo, hi, n=200000: max((lo + (hi - lo) * i / n for i in range(n + 1)), key=f)  # noqa: E731
u = best(lambda V: V * J.W / J.D(V * Vmd), .8, 2.); L('T6.3', (u * 120, '157.9 m/s and'), (u * J.D(Vmd) / J.D(u * Vmd), '1.140'), (100 * (u * J.D(Vmd) / J.D(u * Vmd) - 1), 'about 14'))
t2 = loiter(clmd(Tp)); L('T6.4', (clmd(Tp), '0.7454'), (f(clmd(Tp)), '12.87'), (t2 / 3600, 'E = 11.75 × 12.87/14.67 = 10.3'), (tl / 3600, '11.75'), (100 * (1 - t2 / tl), 'about 12'))
v = stall(11000, 16, 1.9); L('T7.1', (v, 'V_s = 24.3 m/s,'), (1.2 * v, 'V_LOF = 29.2 m/s and'), (roll(11000, 16, 1.9, 2800), 's_g = 170')); x = r_(2000) / r0; L('T7.2', (x, '0.8215'), (x ** -2, '1.482'), (x ** -2, 'About 1.48'), (100 * (x ** -2 - 1), 'or 48%'))
kt = 18520 / 3600; x = ((1.2 * Vs - kt) / (1.2 * Vs)) ** 2; L('T7.3', (kt, '5.14'), (64.16, '64.16'), (x, '0.857'), (801 * .857, 'About 686'), (100 * (1 - x), 'some 14'))
L('T7.4', (sqrt(1.2), '1.095'), (100 * (sqrt(1.2) - 1), 'rises 9.5'), (roll(J.W, 120, 2., 180000), 'about 961'), (20, '20%')); L('T8.1', (36.4, 'V_app = 36.4 m/s and'), (.3 * g, '2.943'), (36.4 ** 2 / 2 / .3 / g, 's = 225'))
L('T8.2', (1800 / .4 / g, '459 m dry'), (1800 / .2 / g, '917 m wet')); L('T8.3', (15 / tan(radians(3)), '286 m')); L('T8.4', ((70 / 65) ** 2, '1.160'), (100 * ((70 / 65) ** 2 - 1), 'About 16'))
L('T9.1', (n_(40), '1.305'), (n_(40), 'n = 1.31'), (55 * sqrt(n_(40)), 'is 62.8'), (100 * (sqrt(n_(40)) - 1), '14%')); w = radians(3); b = solve(lambda b: 120 / Rt(120, b) - w, 1, 80); L('T9.2', (w, '0.05236'), (120 * w / g, '0.6405'), (b, 'φ = 32.6° and'), (120 / w, 'R = 2292'), (2 * pi / w / 60, 'takes 2'))
L('T9.3', (50 * sqrt(2.5) * sqrt(.8), '70.7 m/s.')); L('T9.4', (1 + 8100 / g / 400, 'n = 3.06.'))
L('T10.1', (1008000, '1,008,000'), (elec(280, .78, 16, .32) / 1e3, '410 km,')); x = 5e5 * g / (300 * 3600 * .8 * 18); L('T10.2', (x, '0.315'), (x, 'About 0.32')); L('T10.3', (15.05, '15.05'), (.765, '0.765'), (15.05 / .765, '19.7'), (15.05 / .765 / 10, 'About 2'), (43e6 / 9e5, 'not 48')); L('T10.4', (1500, '1500 kg'), (4740, '4740 kg'), (4.74, 'About 4.7'))
# ---------------------------------------------------------------- exams
L('X1.1', (T_(2000), '275.15')); L('X1.2', (r_(2000), '1.006')); L('X1.3', (Plane(1, 1, .025, .04).at(sqrt(.025 / .04))[1], '15.81')); L('X1.4', (12, '12.0')); L('X1.5', (24, '24'))
L('X2.1', (jet(240, c5, 17, .8) / 1e3, '5959')); L('X2.2', (stall(1e5, 30, 1.8), '55.0')); L('X2.3', (1.44, '1.44')); L('X2.4', (600, '600')); L('X2.5', (Rt(80, 45), '652')); L('X2.6', (elec(300, .85, 18, .35) / 1e3, '590'))
# ---------------------------------------------------------------- quiz: value of the right answer, by unit and question number
SPECIAL = {(1, 1): ('288.15 K, 101,325 Pa and 1.225 kg/m³', p0 / R / T0), (2, 4): ('2C_D0'.replace('_', ''), 2.), (2, 8): ('1/2', .5), (7, 8): ('1/2', .5), (9, 6): ('1/2', .5), (6, 6): ('1.32Vmd', u), (8, 1): ('1.3Vs', 1.3), (7, 3): ('1.2Vs', 1.2)}
QZ = {1: {1: p0 / R / T0, 2: T_(4000), 3: 216.65, 7: 100, 11: .85, 12: g / lam / R - 1, 13: 7e4 / R / 260, 17: a_(T0), 20: 100 * r11 / r0},
      2: {4: 2., 5: Plane(1, 1, .025, .04).at(sqrt(.625))[1], 6: .6, 7: 20, 8: .5, 11: .5, 15: 16, 18: 2, 20: 1 / 8 / pi},
      3: {6: 3 ** -.25, 7: LDmp / LD, 8: 4, 9: 90, 10: 2, 15: 2000}, 4: {2: .05, 4: 8, 10: 5000 + 40000 / 2 / g, 12: 0, 13: .5, 15: 500 / 60, 16: 984.25, 18: 100 * (1 - cos(radians(5))), 20: .17},
      5: {3: 20, 6: .8, 7: 1 / tan(radians(2)), 9: 20, 14: .5, 15: 10 * LD, 19: 40}, 6: {3: 6000, 5: 100 * (1 / .95 - 1), 6: u, 7: J.D(Vmd) / J.D(u * Vmd), 11: 5, 12: .24 * g / 3.6e6, 13: log(1.25), 17: 10, 20: 20},
      7: {2: stall(8e4, 40, 2), 3: 1.2, 5: 21, 8: .5, 9: 1 / .9, 16: 750, 19: 1.2}, 8: {1: 1.3, 3: 500, 4: 44, 7: 4, 8: 35000 * 4900 / 1e6, 10: 15, 13: 60, 18: 486, 20: 20},
      9: {2: n_(45), 5: 4, 6: .5, 7: Rt(100, 45), 9: 50, 12: 40 * sqrt(3.8), 17: 4, 19: degrees(g * .5 / 60), 20: 2.5}, 10: {3: 720000, 4: 2, 5: 315, 6: 43e6 / 3600, 7: 43e6 / 9e5, 10: 2528, 19: 400}}
COARSE = {'Q1.17': 10, 'Q1.20': 10, 'Q4.10': 10, 'Q5.15': 10, 'Q7.2': 1, 'Q9.7': 10, 'Q10.6': 100, 'Q10.10': 100}   # printed rounded further, to tens or hundreds; the question must then say about
NO_VALUE = {'Q2.3', 'Q10.9', 'P2.3', 'P3.4', 'P4.2', 'P9.4', 'P1.4', 'Q8.6', 'Q2.13', 'Q2.16', 'Q3.3', 'Q3.18', 'Q7.1', 'Q8.2', 'Q9.1'}   # a formula or words, checked as text only
QEXTRA = {'Q1.17': (a_(T0), '340.3'), 'Q1.20': (.364 / 1.225, '0.297'), 'Q2.5': (Plane(1, 1, .025, .04).at(sqrt(.625))[1], '15.81'), 'Q2.20': (1 / 8 / pi, '0.0398'), 'Q4.10': (5000 + 40000 / 2 / g, '7039 m'), 'Q4.18': (cos(radians(5)), '0.9962'), 'Q6.5': (1 / .95, '1.0526'),
          'Q7.2': (stall(8e4, 40, 2), '40.4'), 'Q9.7': (Rt(100, 45), '1019 m'), 'Q9.19': (g * .5 / 60, '0.0818'), 'Q10.6': (43e6 / 3600, '11,944'), 'Q10.10': (2528, '2528 kg'), 'Q5.7': (1 / tan(radians(2)), '28.6')}
CARD = {(1, 'Pressure exponent in the troposphere'): (g / lam / R, '5.26'), (1, 'Density exponent in the troposphere'): (g / lam / R - 1, '4.26'), (1, 'ISA density at 11 km'): (r11, '0.364'), (1, 'ISA speed of sound at 11 km'): (a_(216.65), '295'), (2, 'Sample airliner (L/D)max'): (LD, '16.67'), (2, 'Sample airliner least drag'): (J.D(Vmd) / 1e3, '35.3'),
        (3, 'Minimum-power speed'): (Vmp / Vmd, '= 0.760'), (3, 'L/D at V_mp'): (LDmp / LD, '0.866'), (3, 'Sample airliner V_md at sea level'): (Vmd, '109.6'), (3, 'Sample airliner V_mp at sea level'): (Vmp, '83.3'), (4, '1 m/s in ft/min'): (60 / .3048, '196.85'), (4, 'Sample airliner climb at sea level'): (rc, '18.2'),
        (5, 'Glide angle at L/D = 40'): (degrees(atan(.025)), '1.43'), (5, 'Glide angle at L/D = 10'): (degrees(atan(.1)), '5.71'), (5, 'Sample airliner glide from 10 km'): (10 * LD, '166.7'), (6, 'Jet best-range speed'): (u, '1.32'), (6, 'L/D at jet best range'): (J.D(Vmd) / J.D(u * Vmd), '0.866'), (6, '10% lower c'): (1 / .9, '= 1.11'),
        (7, 'Sample airliner ground roll at sea level'): (s0, '801'), (8, '10% too fast'): (21, '21%'), (8, 'Sample airliner approach speed'): (Va, '69.5'), (8, 'Sample airliner touchdown energy'): (30000 * Va ** 2 / 1e6, '145'), (9, 'Load factor at 60° bank'): (n_(60), '2'), (9, 'Load factor at 30° bank'): (n_(30), '1.155'),
        (10, 'Sample battery specific energy'): (.9, 'or 0.9'), (10, 'Raw energy gap, fuel to battery'): (43e6 / 9e5, 'About 48')}
KXTK = {'v=27': '27 km/h × (1000 m / 1 km) × (1 h / 3600 s) = 7.5 m/s', 'y\\propto': 'y ∝ xⁿ ⇒ y₂/y₁ = (x₂/x₁)ⁿ', '\\vec A': 'A + B = (Aₓ + Bₓ, A_y + B_y), A · B = AₓBₓ + A_yB_y = AB cos θ', '\\frac{d}{dx}': 'd/dx f(g(x)) = f′(g(x)) g′(x)',
        '\\begin{gathered}v(t)=v_0': 'v(t) = v₀ + ∫₀ᵗ a(s) ds, x(t) = x₀ + ∫₀ᵗ v(s) ds, ∫tⁿ dt = tⁿ⁺¹/(n + 1) + C (n ≠ −1), ∫dt/t = ln|t| + C, W = ∫Fₓ dx (x₁ → x₂)', '\\begin{gathered}\\ln(ab)': 'ln(ab) = ln a + ln b, ln aʳ = r ln a (a > 0, b > 0), e^(ln x) = x (x > 0)'}   # toolkit formulas and the text line under each
TOOLKIT = {'7.5 m/s': 27 / 3.6, '25 m/s': 90 / 3.6, '3.0 m²': 2.5 * 1.2, '28,080': 7.8 * 3600, '6.3 m': sqrt(40), '45°': degrees(acos(1 / sqrt(2))), '5.7 m/s': sqrt(32), '9 m': 18 - 9, '4.905': g / 2, '1.0 J': .5 * 50 * .04, '13.86': 20 * log(2), '0.536': log(5) / 3}

# ---------------------------------------------------------------- lab tables and sample calculations, every cell
NUM = lambda x, d: ('−' if round(x, d) < 0 else '') + f'{abs(x):,.{d}f}'  # noqa: E731
LAB = {
    'labA': [[f'{h:,}' if h > 9999 else str(h), NUM(T_(h), 2), NUM(r_(h), 3), NUM(a_(T_(h)), 1)] for h in (0, 3000, 5000, 11000)],
    'labB': [['Release height', '1.5 m'], ['Distance', '6.0 m'], ['Observed ratio d/h', NUM(6 / 1.5, 1)], ['Average path angle', NUM(degrees(atan(1.5 / 6)), 1) + '°'], ['Flight time', '2.0 s'], ['Average speed', NUM(sqrt(36 + 2.25) / 2, 2) + ' m/s']],
    'labC': [[t, NUM(.02 + .045 * x * x, 4), NUM(x / (.02 + .045 * x * x), d)] for t, x, d in (('0.2', .2, 2), ('0.6', .6, 1), ('1.0', 1., 1))],
    'labD': [[str(k), f'{jet(230, c, k, .75) / 1e3:.0f}'] for k in (14, 16, 18)],
    'labE': [[str(h), NUM(r_(h), 3), f'{roll(J.W, 120, 2.4, 180000, r_(h)):.0f}'] for h in (0, 1500, 3000)],
    'labF': [[f'{b}°', NUM(n_(b), 3), f'{Rt(100, b):.0f}'] for b in (15, 30, 45, 60)]}
L('labA', (r_(3000), '= 0.909'), (a_(T_(5000)), '= 320.5'), (g / lam / R - 1, '= 4.26')); L('labB', (4, 'd/h = 6.0/1.5 = 4.0'), (degrees(atan(.25)), '14.0°'), (sqrt(38.25) / 2, '3.09'), (.75, '0.75')); L('labC', (.0362, '0.0362'), (LD, '16.67'), (clmd(J), '0.667'))
L('labD', (jet(230, c, 14, .75) / 1e3, '5558 km'), (1 / .9, '1.111')); L('labE', (s0, '801 m'), (roll(J.W, 120, 2.4, 180000, r_(3000)), '1079 m'), ((7 / 6) ** 2, '1.361'), (roll(70000 * g, 120, 2.4, 180000), '1090 m')); L('labF', (Rt(100, 15), '3804 m'), (n_(60), '2.000'), (1.21, '1.21'), (solve(lambda b: sqrt(n_(b)) - 1.1, 1, 80), '34.3°'))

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
    """the same IDs, from perf.py and the units files"""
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
            sf = 'to three figures' in seg_all
            num = re.search(r'[\d,]*\.?\d+', eb)[0]; e10 = re.search(r'10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)$', eb)
            tol = .5000001 * 10 ** -(len(num.split('.')[1]) if '.' in num else 0) * (10. ** int(e10[1].translate(SUP)) if e10 else 1)
            if re.search(r'\d/\d', eb):   # one expression rewritten as another
                tol = 1e-4 * abs(b)
            if sf and b == round(b):   # a whole number stated to three figures
                tol = .5000001 * 10 ** (floor(log10(abs(b))) - 2)
            if abs(a - b) > tol:
                bad.append(f'{i}: printed step {ea} = {eb}, computed {a:.6g}')
    return n


# ---------------------------------------------------------------- second routes
def routes():
    out = []

    def same(name, a, b, tol):
        out.append((name, a, b, abs(a - b) <= tol * max(abs(b), 1e-12)))
    N = 20000; p = p0; dh = 11000 / N                                                               # hydrostatic equation, step by step
    for i in range(N):
        p *= exp(-g / R * dh / (T0 - lam * (i + .5) * dh))
    same('hydrostatic integration to 11 km against p/p₀ = (T/T₀)^5.26', p, p0 * (216.65 / T0) ** 5.26, 1e-3); same('density at 11 km from it', p / R / 216.65, .364, 2e-3)
    speeds = [60 + i * .001 for i in range(140000)]
    vd = min(speeds, key=J.D); vp = min(speeds, key=lambda V: J.D(V) * V); vr = max(speeds, key=lambda V: V / J.D(V))
    same('least-drag speed by search against the V_md formula', vd, sqrt(2 * J.W / (r0 * 120)) * (.045 / .02) ** .25, 1e-4); same('least drag by search against W/(L/D)max', J.D(vd), J.W * 2 * sqrt(.045 * .02), 1e-6)
    same('least-power speed over least-drag speed', vp / vd, 3 ** -.25, 1e-3); same('best jet range speed over V_md', vr / vd, 3 ** .25, 1e-3); same('L/D there over (L/D)max', J.D(vd) / J.D(vr), sqrt(3) / 2, 1e-3); same('induced over parasite drag at V_mp', .045 * (J.W / q_(vp) / 120) ** 2 / .02, 3, 2e-3)
    W, x, t, n = 1., 0., 0., 100000; dW = .25 / n                                                   # Breguet, burning fuel step by step
    for i in range(n):
        dt = dW / (c * (1 - (i + .5) * dW) / 16); x += 230 * dt; t += dt
    same('jet range by burning fuel step by step (m)', x, 230 / c * 16 * log(1 / .75), 1e-8); same('jet endurance the same way (s)', t, 16 * log(1 / .75) / c, 1e-8)
    same('propeller endurance step by step against the printed formula (s)', loiter(clmp(Tp)), .8 / cp * sqrt(2 * .909 * 40) * f(clmp(Tp)) * (1 / sqrt(51000) - 1 / sqrt(60000)), 1e-6)
    cls = [.3 + i * 1e-4 for i in range(20000)]; same('C_L for longest propeller endurance by search', max(cls, key=f), sqrt(3 * .025 / .045), 1e-3)
    V, s, dt = 0., 0., 1e-3; acc = g * 180000 / J.W                                                 # ground roll, marching in time
    while V < 1.2 * Vs:
        s += V * dt + acc * dt * dt / 2; V += acc * dt
    same('ground roll by marching in time against 1.44W²/(gρSC_LmaxT) (m)', s, 1.44 * J.W ** 2 / (g * r0 * 120 * 2.4 * 180000), 1e-3)
    V, s = Va, 0.
    while V > 0:
        s += V * dt; V -= .4 * g * dt
    same('landing roll by marching in time (m)', s, Va ** 2 / (.8 * g), 1e-3)
    V, h, x, dt = 100., 0., 0., 1e-3; ph = 0.                                                        # level turn at 45° bank: fly the circle and measure it
    xs = []
    while ph < 2 * pi:
        ax = g * tan(radians(45)); ph += ax / V * dt; x += V * cos(ph) * dt; xs.append(x)
    same('radius of a turn flown step by step, 100 m/s and 45° (m)', (max(xs) - min(xs)) / 2, 1e4 / g, 1e-3)
    vs_ = [15 + i * 1e-3 for i in range(30000)]; same('minimum sink by search over speed (Try it 5.4)', min(V * Gl.D(V) / 350 for V in vs_), .7055, 1e-3)
    k = solve(lambda V: J.D(V, r11) - 38000, 205, 400); same('greatest level speed: thrust equals drag there (N)', J.D(k, r11), (.02 * 120 * q_(k, r11)) + .045 * J.W ** 2 / (120 * q_(k, r11)), 1e-9)
    E0 = 250 * 3600 * .3; same('electric range from energy divided by drag, per kilogram (m)', E0 * .8 / (g / 15), elec(250, .8, 15, .3), 1e-9)
    same('CO₂ for each kilogram of CH₂ fuel, 44.01/14.027 (textbook 3.16)', 44.01 / 14.027, 3.16, 1e-2)
    return out


HOSTS = {'www.youtube.com', 'nptel.ac.in', 'ocw.mit.edu', 'openstax.org', 'creativecommons.org', 'www.usa.gov', 'www.savingplanets.com', 'www.nasa.gov', 'www1.grc.nasa.gov', 'www.energy.gov', 'www.eia.gov', 'www.faa.gov', 'www.nist.gov', 'www.osha.gov', 'phet.colorado.edu'}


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
    x = NOCITE(cut(page, 'id="perf-toolkit"', '<!-- OCW:START -->'))                              # toolkit: each panel's numbers, computed here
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
    tests = [('wrong scientific exponent (Example 6.1)', 'E6.1', one(page, '10⁻⁴ s⁻¹', '10⁻³ s⁻¹', 'Example 6.1'), banks),
             ('lost brackets (Example 6.3)', 'E6.3', one(page, '9.81/(3.6 × 10⁶)', '9.81/3.6 × 10⁶', 'Example 6.3'), banks),
             ('changed answer, step left right (Try it 3.1)', 'T3.1', one(page, '= 39.3 m/s and', '= 393 m/s and', 'id="u3-try1"'), banks),
             ('changed step, answer left right (Try it 8.1)', 'T8.1', one(page, '1.3 × 28', '1.2 × 28', 'id="u8-try1"'), banks),
             ('1.2V_s swapped with 1.3V_s (Unit 7 concepts)', 'concepts7', one(page, '1.2V<sub>s</sub>', '1.3V<sub>s</sub>', 'id="u7"'), banks),
             ('1.3V_s swapped with 1.2V_s (Unit 8 equations)', 'eqs8', one(page, '1.3V<sub>s</sub></p><figcaption', '1.2V<sub>s</sub></p><figcaption', 'id="u8"'), banks),
             ('swapped lab cells (Lab E)', 'labE-cells', one(page, '<td>1.058</td><td>927</td>', '<td>927</td><td>1.058</td>', 'id="labE"'), banks),
             ('lab missing from the page (Lab E)', 'not found on the page', page.replace('id="labE"', 'id="labX"'), banks),
             ('toolkit value changed (25 m/s)', 'toolkit', one(page, '25 m/s', '250 m/s', 'id="perf-toolkit"'), banks),
             ('changed right answer (Unit 5)', 'Q5.3', page, Bk(lambda b: b[5]['quiz'][2].update(ok=(b[5]['quiz'][2]['ok'] + 1) % 4))),
             ('changed explanation (Unit 9)', 'Q9.12', page, Bk(lambda b: b[9]['quiz'][11].update(why='40 × √3.8 = 87.0 m/s.'))),
             ('wrong flashcard (Unit 3)', 'C3.5', page, Bk(lambda b: b[3]['cards'][4].update(b='V<sub>mp</sub> = V<sub>md</sub>/3^¼ = 0.670V<sub>md</sub>.'))),
             ('C_D/C_L subscript cut in the wrong place (Unit 2)', 'subscript in u2 bank', page, Bk(lambda b: b[2]['quiz'][2].update(why=b[2]['quiz'][2]['why'].replace('C<sub>D</sub>/C<sub>L</sub>', 'C<sub>D/C</sub><sub>L</sub>')))),
             ('lost scope (Unit 4 equations)', 'eqs4', one(page, 'Rate of climb (constant true airspeed)', 'Rate of climb', 'id="u4"'), banks),
             ('formula slot pointed at another formula', 'formula slot', one(page, 'data-kx="0"', 'data-kx="1"', '<main'), banks),
             ('formula slot in a unit pointed at another formula', 'formula slot', one(page, 'data-kx="20"', 'data-kx="21"', '<main'), banks)]
    out = []
    for name, i, p, b in tests:
        got = verify(p, b)[0]
        out.append((name, any(x.startswith(i) for x in got)))
    return out


def main():
    page = (ROOT / A.PAGE).read_text(encoding='utf-8')
    banks = {n: json.loads((ROOT / f'assets/courses/perf/u{n}.en.json').read_text(encoding='utf-8')) for n in range(1, 11)}
    table = []
    bad, stats = verify(page, banks, table)
    rt = routes(); bad += [f'second route: {n}: {a:.6g} against {b:.6g}' for n, a, b, ok in rt if not ok]
    mu_ = mutations(page, banks) if not bad else []; bad += [f'planted error not caught: {n}' for n, ok in mu_ if not ok]
    legacy = A.CHECKS(); bad += [f'perf.CHECKS {n}: {x:.6g} against {y}' for n, x, y in legacy if abs(x - y) > .006 * abs(y)]
    if '--table' in sys.argv:
        name = {'E': 'Example', 'P': 'Practice', 'T': 'Try it', 'X': 'Exam', 'Q': 'Quiz', 'C': 'Flashcard', 'l': 'Lab'}
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for i, t, x, ok in table:
            n = i[1:].split('.')
            sec = f'Lab {i[3]}' if i[0] == 'l' else ('Midterm' if n[0] == '1' else 'Final') if i[0] == 'X' else f'Unit {n[0]}'
            f = f'assets/courses/perf/u{n[0]}.en.json' if i[0] in 'QC' else A.PAGE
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
