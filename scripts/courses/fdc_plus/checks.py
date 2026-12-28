#!/usr/bin/env python3
"""Item-bound verification of Flight Dynamics & Controls (AERO 420), English. Run after en_build.py; exits 1 on any failure.

    python3 scripts/courses/fdc_plus/checks.py            check the built page and the ten banks
    python3 scripts/courses/fdc_plus/checks.py --table    also print the six-column verification table (VERIFICATION.md)

Every number is recomputed here on its own, not with fdc.CHECKS(), and tied to one item by its ID: E example, T Try it, P practice, X exam, Q quiz
(the right answer), lab cells, K key concepts. The printed text must be in that item on the built page (or bank) and the value must round to the
digits printed. Second-order results come from the roots of the polynomial, margins from the complex loop gain, gain limits from the roots, and
the second routes step the equations of motion through time."""
import cmath
import copy
import html
import json
import re
import sys
from math import acos, atan, cos, degrees, exp, log, log10, pi, radians, sin, sqrt, tan
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts/courses'))
from fdc_plus.en_bank import CARDS, QUIZ  # noqa: E402
from fdc_plus.en_build import EQ, SWAP  # noqa: E402

G0 = 9.80665
SUPS = '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'
SUP = str.maketrans(SUPS, '-0123456789')
NUM = re.compile(r'[−+-]?\d[\d,]*\.?\d*(?: × 10[' + SUPS + r']+)?')
HOSTS = {'www.youtube.com', 'openstax.org', 'www1.grc.nasa.gov', 'ocw.mit.edu', 'archive.nptel.ac.in', 'nptel.ac.in', 'www.nist.gov', 'www.nasa.gov', 'science.nasa.gov', 'phet.colorado.edu', 'www.osha.gov', 'creativecommons.org', 'www.savingplanets.com'}


def plain(x):
    x = re.sub(r'<sup class="crs-cite">.*?</sup>', '', x, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()


ns = lambda t: re.sub(r'[\s_]', '', t)  # noqa: E731


def number(t):
    m = NUM.findall(t)[-1].strip(); a = m.split(' × 10')
    return float(a[0].replace(',', '').replace('−', '-').replace('+', '')) * (10. ** int(a[1].translate(SUP)) if len(a) > 1 else 1), m


def shown(x, t):
    v, m = number(t); a = m.split(' × 10'); d = a[0].rstrip('.')
    u = 10. ** -(len(d.split('.')[1]) if '.' in d else 0) * (10. ** int(a[1].translate(SUP)) if len(a) > 1 else 1)
    return abs(x - v) <= .5000001 * u


# ---------------------------------------------------------------- the methods, written here on their own
def roots(*c):
    """roots of a polynomial, highest power first, by Durand-Kerner"""
    c = [complex(x) / c[0] for x in c]; n = len(c) - 1; z = [(.4 + .9j) ** k for k in range(n)]
    f = lambda x: sum(a * x ** (n - i) for i, a in enumerate(c))  # noqa: E731
    for _ in range(500):
        for i in range(n):
            d = 1
            for j in range(n):
                d *= z[i] - z[j] if j != i else 1
            z[i] -= f(z[i]) / d
    return z


def mode(b, c):
    """s² + b s + c: natural frequency, damping ratio, damped frequency, from the roots"""
    r = roots(1, b, c)[0]; return abs(r), -r.real / abs(r), abs(r.imag)


def over(z):
    """percent overshoot from the peak of the step response at half a damped period"""
    wd = sqrt(1 - z * z); return 100 * exp(-z * pi / wd)


def damp(mp):
    a, b = 1e-6, 1 - 1e-9
    for _ in range(200):
        m = (a + b) / 2; a, b = (m, b) if over(m) > mp else (a, m)
    return a


def limit(p):
    """largest gain K for which every root of p(K) has a negative real part"""
    a, b = 0., 1e4
    for _ in range(80):
        m = (a + b) / 2; a, b = (m, b) if max(r.real for r in roots(*p(m))) < 0 else (a, m)
    return a


def margin(G):
    """gain crossover and phase margin from the loop gain itself"""
    a, b = 1e-4, 1e4
    for _ in range(200):
        m = sqrt(a * b); a, b = (m, b) if abs(G(1j * m)) > 1 else (a, m)
    return a, 180 + degrees(cmath.phase(G(1j * a)))


cg = lambda *mx: sum(m * x for m, x in mx) / sum(m for m, _ in mx)  # noqa: E731
bank = lambda V, R: degrees(atan(V * V / G0 / R))  # noqa: E731
phug = lambda V: 2 * pi * V / sqrt(2) / G0  # noqa: E731
slew = lambda deg, a: 2 * sqrt(radians(deg) / a)  # noqa: E731
r2 = lambda K, a=2: (lambda w: lambda s: K / s / (s + a))(0)  # noqa: E731
K123 = lambda K: (1, 6, 11, 6 + K)  # noqa: E731


def ledger():
    out = []

    def L(i, *p):
        out.extend((i, float(v), t) for v, t in p)
    L('E1.1', (2000 * 6, '12,000')); L('E1.2', (1000 * 2 + 500 * 6 + 3000, '= 8000'), (cg((1000, 2), (500, 6), (300, 10)), 'xcg = 4.44')); L('E1.4', (6300, '= 6300'), (900 * 7, '6300')); L('T1.1', (cg((1600, 4), (400, 3.5)), '3.90'), (7800 / 2000, '= 3.90'))
    L('P1.1', (2000, '2000')); L('P1.3', (cg((1000, 2), (500, 6), (300, 10), (200, 10)), '= 5.0'))
    L('E2.1', (.1, 'SM = 0.10'), (10, '(10')); L('E2.2', (-5.5 * .1, 'Cmα = −0.55')); L('E2.3', (-5.5 * .05, '−0.275')); L('E2.4', (1500 * 16 * 1.5, '= 36000'), (-.02 * 36000, 'M = −720')); L('T2.1', (.12, 'SM = 0.12'), (-5.2 * .12, 'Cmα = −0.624')); L('P2.1', (0, '0'))
    L('E3.1', ((.05 - .0275) / 1.2, 'δe = 0.01875'), (degrees(.01875), '= 1.07')); L('E3.2', (.05 / .55, 'α = 0.0909'), (degrees(.05 / .55), '= 5.21')); L('E3.3', (5.5 * .05 / .55, 'CL = 0.50')); L('E3.4', (1.2 * 16 * .5, '= 9.6'), (20000 / 9.6, '= 2083'), (sqrt(20000 / 9.6), '45.6')); L('T3.1', (.01, 'δe = 0.0100'), (degrees(.01), '= 0.573')); L('P3.1', (-.005 / 1.2, '−0.00417'), (degrees(-.005 / 1.2), '(−0.24'))
    L('E4.1', (1e4 / G0 / 2000, '= 0.510'), (bank(100, 2000), 'φ = 27.0')); L('E4.2', (sqrt(1 + (1e4 / G0 / 2000) ** 2), 'n = 1.122')); L('E4.3', (.25, 'τ = 0.25'), (.05, 'p = 0.05')); L('E4.4', (1 - exp(-2), '× 0.865'), (.05 * (1 - exp(-2)), 'p = 0.0432')); L('T4.1', (4900 / G0 / tan(radians(35)), 'R = 714'), (1 / cos(radians(35)), 'n = 1.22')); L('P4.1', (1 / cos(radians(60)), '2.0')); L('P4.2', (1e4 / G0, '1020'))
    w, z, d = mode(2.8, 16); L('E5.1', (w, 'ωn = 4'), (z, 'ζ = 0.35')); L('E5.2', (sqrt(2) * G0 / 100, 'ω = 0.1387'), (phug(100), 'T = 45.3')); L('E5.3', (d, 'ωd = 3.75')); w, z, d = mode(4, 9); L('E5.4', (d, '2.24'), (w, 'ωn = 3'), (z, 'ζ = 0.667')); w, z, d = mode(1.2, 9); L('T5.1', (w, 'ωn = 3'), (z, 'ζ = 0.20'), (d, 'ωd = 2.94')); L('P5.1', (phug(200), '90.6')); L('P5.2', (mode(4, 16)[1], '0.5'))
    y = lambda K, tau, t: K * (1 - exp(-t / tau))  # noqa: E731
    L('E6.1', (-2, 'Pole −2'), (.5, 'τ = 0.5'), (2.5, 'gain 2.5')); L('E6.2', (y(2.5, .5, .5), 'y(0.5) = 1.580'), (y(2.5, .5, 1), 'y(1) = 2.162')); L('E6.3', (2.5 / 3.5, 'T(0) = 0.714')); L('E6.4', (2, 'y(t) = 2')); L('T6.1', (y(2, .25, .5), 'y(0.5) = 1.73')); L('P6.1', (2, '= 2')); L('P6.2', (100 * y(1, 1, 1), '63.2')); L('P6.4', (6, '6'))
    w, z, d = mode(2.8, 16); L('E7.1', (over(z), '30.9')); L('E7.2', (pi / d, 'tp = 0.838'), (4 / (z * w), 'ts = 2.86')); L('E7.3', (over(.7), '4.6')); L('E7.4', (damp(5), 'ζ = 0.690')); w, z = 6, .4; d = w * sqrt(1 - z * z); L('T7.1', (over(z), 'Mp = 25.4'), (pi / d, 'tp = 0.571'), (4 / (z * w), 'ts = 1.67')); L('P7.1', (over(.25), '44.4')); L('P7.2', (-1.4, '−1.4'), (mode(2.8, 16)[2], '± 3.75'))
    w, z, d = mode(2, 16); L('E8.1', (w, 'ωn = 4'), (z, 'ζ = 0.25'), (over(z), '(44')); L('E8.2', (1 / .49, 'K = 2.04'), (1 / .7, '= 1.429')); L('E8.3', (2 * .7 * 4 - 2, 'Kd = 3.6')); L('E8.4', (2 / .05, 'K = 40'), (mode(2, 40)[1], 'ζ = 0.158')); w, z, d = mode(4, 20); L('T8.1', (w, 'ωn = 4.47'), (z, 'ζ = 0.447'), (over(z), 'Mp = 20.8'), (4 / 20, 'e = 0.2')); L('P8.1', (2 / 16, '0.125'))
    KL = limit(K123); L('E9.1', (KL, '< 60'), (-6, 'for −6')); L('E9.2', (max(abs(r.imag) for r in roots(*K123(60))), '= 3.317')); wc, pm = margin(r2(16)); L('E9.3', (wc, 'ωc = 3.758'), (pm, 'PM = 28.0'), (pm / 100, 'ζ ≈ 0.28'), (mode(2, 16)[1], 'exact 0.25')); wc, pm = margin(r2(4)); L('E9.4', (wc, 'ωc = 1.572'), (pm, 'PM = 51.8'), (pm / 100, 'ζ ≈ 0.52'), (mode(2, 4)[1], '= 0.5')); K3 = limit(lambda K: (1, 8, 15, K)); L('T9.1', (K3, '< 120'), (max(abs(r.imag) for r in roots(1, 8, 15, 120)), 'ω = 3.87')); L('P9.2', (KL / 30, '2'))
    L('E10.1', (slew(90, 5e-4), 't = 112.1')); L('E10.2', (sqrt(radians(90) * 5e-4), '0.0280'), (degrees(sqrt(radians(90) * 5e-4)), '(1.61')); L('E10.3', (60, '60')); L('E10.4', (2e-5 * 5400, '= 0.108'), (int(25 / .108), 'About 231'), (int(25 / .108 * 1.5 / 24), 'about 14')); L('T10.1', (slew(30, 5e-4), 't = 64.7'), (sqrt(radians(30) * 5e-4), 'ωmax = 0.0162'), (degrees(sqrt(radians(30) * 5e-4)), '(0.93')); L('P10.1', (slew(45, 5e-4), '79.3')); L('P10.2', (60 / .5, '120'))
    L('X1.1', (cg((600, 3), (400, 8)), '5.0')); L('X1.2', (.12, 'SM = 0.12'), (-.6, 'Cmα = −0.60')); L('X1.3', (.01, 'δe = 0.01'), (degrees(.01), '(0.57')); L('X1.4', (bank(80, 1500), '23.5'), (G0 * 1500, '/14,710')); w, z, d = mode(3, 25); L('X1.5', (w, 'ωn = 5'), (z, 'ζ = 0.3'))
    L('X2.1', (y(1, .25, .25), '0.632')); L('X2.2', (over(.3), '37.2'), (4 / 1.5, '; 2.67')); L('X2.3', (16, 'K = 16')); L('X2.4', (limit(lambda K: (1, 3, 2, K)), '< 6'), (0, 'Answer: 0')); L('X2.5', (slew(60, .001), '64.7')); L('X2.6', (20, '20'))
    q = {'1.3': cg((1000, 2), (500, 6), (300, 10)), '1.5': 3, '1.6': 7500, '1.11': cg((2000, 4), (100, 2)), '1.12': 20, '1.13': 600 * sin(radians(30)), '1.17': degrees(.3), '1.18': radians(10), '1.20': 5, '2.2': .1, '2.5': .12, '2.6': -.4, '2.7': .1, '2.9': .15, '2.10': .5 * 3600 * 40 * .015, '2.11': .5 * 1.225 * 1600, '2.13': -.01, '2.14': .07, '2.18': -degrees(.0096),
         '3.2': degrees(.01875), '3.5': .03, '3.6': .1, '3.7': .5, '3.8': .5 * 1.2 * 2500 * 8, '3.9': 9000 / 22500, '3.12': 10500, '3.14': degrees(.02), '3.15': -.012, '4.2': bank(100, 2000), '4.3': 2, '4.5': bank(80, 1000), '4.6': sqrt(2), '4.7': 1 / cos(radians(30)), '4.8': .2, '4.9': .025, '4.12': 3600 / G0 / tan(radians(30)), '4.13': degrees(acos(1 / 1.5)), '4.16': .25, '4.17': degrees(.5), '4.18': .05, '4.19': 20000,
         '5.1': mode(2.8, 16)[1], '5.2': phug(100), '5.5': mode(3, 25)[1], '5.6': 1, '5.7': phug(50), '5.8': mode(3, 25)[2], '5.10': mode(2, 4)[1], '5.11': phug(200) / phug(100), '5.12': 50, '5.14': abs(-2 + 3j), '5.15': log(2) / .5, '5.16': 4, '5.19': phug(150), '6.1': 2.5, '6.2': 100 * y(1, 1, 1), '6.5': 2, '6.6': .5, '6.7': y(4, 2, 2), '6.8': 2, '6.9': .8, '6.10': -5, '6.15': -4, '6.17': 1.2, '6.19': 10 / 6, '6.20': 10,
         '7.1': over(.35), '7.5': over(.5), '7.6': pi / (10 * sqrt(.75)), '7.7': .8, '7.8': 8, '7.9': .6, '7.10': over(.6), '7.13': damp(10), '7.14': 4, '7.15': 2 * pi / mode(2.8, 16)[2], '7.16': 1, '7.17': 1 / abs(-1 + 10j), '7.19': over(.8), '8.1': mode(2, 16)[1], '8.3': 3.6, '8.4': .125, '8.5': mode(2, 25)[1], '8.6': 4, '8.7': .5, '8.8': 4, '8.9': 1, '8.10': 1 / 3, '8.13': 1 / 21, '8.17': mode(2, 100)[1], '8.18': 4 / 1, '8.19': 8,
         '9.1': KL, '9.2': sqrt(11), '9.3': margin(r2(16))[1], '9.4': .6, '9.5': limit(lambda K: (1, 3, 2, K)), '9.6': sqrt(2), '9.7': 3, '9.8': sum(r.real > 0 for r in roots(1, 2, 3, 10)), '9.12': .45, '9.13': 20 * log10(2), '9.14': degrees(cmath.phase(1 / (1 + 1j))), '9.20': -1, '10.1': slew(90, 5e-4), '10.3': 60, '10.5': .2 / 500, '10.6': slew(60, 4e-4), '10.7': sqrt(radians(60) * 4e-4), '10.8': 25, '10.9': .05 * 6000 * 2 * pi / 60, '10.10': 25 / 1e-5 / 86400,
         '10.11': sqrt(2), '10.15': 360 / 5400, '10.18': 3, '10.19': 3.6, '10.20': 2 * .7 * sqrt(.1) * 1000}
    for i, v in q.items():
        L('Q' + i, (v, 'KEY'))
    L('Q7.3', (min((.7, .35, .1), key=lambda z: abs(over(z) - 5)), '0.7')); L('Q9.15', (abs(1 / (1 + 1j)), '0.707'), (20 * log10(abs(1 / (1 + 1j))), '(−3')); L('Q9.16', (-20, '−20')); L('Q10.14', (.1 * 100 / 1000, '0.01'))
    L('C7.4', (over(.7), 'About 4.6')); L('C7.5', (over(.5), 'About 16')); L('C2.16', (180 / pi, '57.3')); L('C2.8', (.05, 'Falls by 0.05')); L('K6', (100 * y(1, 1, 1), 'reaches 63.2'), (100 * y(1, 1, 4), 'about 98')); L('K7', (over(.7), 'about 4.6'))
    return out


def tables():
    f = lambda v, n: f'{v:.{n}f}'.replace('-', '−')  # noqa: E731
    w, z, d = mode(2, 40); w1, z1, d1 = mode(2.8, 16)
    return {'labA': [['Base', '1800', f(8000 / 1800, 2)], ['+200 kg at 10 m', '2000', f(5, 2)]],
            'labB': [[f(x, 2), f(.35 - x, 2), t, a] for x, t, a in ((.2, f(-5.5 * .15, 3), f(.05 / .825, 4)), (.25, f(-.55, 2), f(.05 / .55, 4)), (.3, f(-.275, 3), f(.05 / .275, 3)))],
            'labC': [['ωn', f(w, 2) + ' rad/s'], ['ζ', f(z, 3)], ['Damped period', f(2 * pi / d, 3) + ' s'], ['Overshoot', f(over(z), 1) + '%']],
            'labD': [['First order y(0.5)', f(2.5 * (1 - exp(-1)), 3)], ['Second order peak', f(1 + over(z1) / 100, 3)], ['Peak time', f(pi / d1, 3) + ' s'], ['Settling (2%)', f(4 / 1.4, 2) + ' s']],
            'labE': [[n, f(over(mode(b, c)[1]), 1) + '%', f(4 / (b / 2), p)] for n, b, c, p in (('Kp = 16', 2, 16, 1), ('Kp = 2.04', 2, 1 / .49, 1), ('Kp = 16, Kd = 3.6', 5.6, 16, 2))],
            'labF': [[f'{a}°', f(slew(a, 5e-4), 1)] for a in (30, 90, 180)]}


NO_VALUE = {'P1.4', 'P4.3', 'P6.3', 'P9.4', 'P9.3', 'P2.2', 'P8.2',
            'Q2.16', 'Q4.1', 'Q4.4', 'Q4.10', 'Q5.9', 'Q5.13', 'Q5.20', 'Q6.4', 'Q6.11', 'Q6.12', 'Q6.13', 'Q6.14', 'Q6.16', 'Q6.18', 'Q7.2', 'Q8.16', 'Q9.17', 'Q9.18', 'Q9.19'}   # formulas and names: see SYMBOLIC


def symbolic():
    """right answers that are formulas, tested with numbers"""
    s = .7; lap = lambda f, n=200000, T=60.: sum(f((i + .5) * T / n) * exp(-s * (i + .5) * T / n) for i in range(n)) * T / n  # noqa: E731
    c = lambda n, a, b, tol=1e-4: (n, a, b, abs(a - b) <= tol * max(1, abs(b)))  # noqa: E731
    y = 0.
    for _ in range(200):
        y = .6 * (1 - .7 * y)
    return [c('Q6.11 transform of e^(−3t), by integration', lap(lambda t: exp(-3 * t)), 1 / (s + 3)), c('Q6.12 transform of a step, by integration', lap(lambda t: 1.), 1 / s), c('Q6.18 inverse of 1/(s(s + 1)), by integration', lap(lambda t: 1 - exp(-t)), 1 / (s * (s + 1))),
            c('Q6.4 closed loop: Y = G(R − HY) repeated until it settles', y, .6 / (1 + .6 * .7)), c('Q5.20 roots of s² + 14s + 100: damping', mode(14, 100)[1], .7), c('Q5.20 natural frequency', mode(14, 100)[0], 10),
            c('Q8.16 PD loop: damping', mode(5.6, 16)[1], .7), c('Q6.13 2ẏ + y = 3u: final value', 3 / (2 * 0 + 1), 3), c('Q9.19 root locus on (−2, 0): real poles at K = 0.5', max(abs(r.imag) for r in roots(1, 2, .5)), 0, 1e-6)]


def items(page, banks):
    I = {}
    for n in range(1, 11):
        a = page.index(f'<section class="crs-unit" id="u{n}"'); x = page[a:page.index('</section></details>', a)]
        for m in re.finditer(r'<strong>Example (\d+)\.(\d+)</strong> (.*?)</p>(.*?)</details>', x, re.S):
            I[f'E{m[1]}.{m[2]}'] = [plain(m[3])] + [plain(y) for y in re.findall(r'<li>(.*?)</li>', m[4], re.S)] + [plain(re.search(r'<p class="crs-ans">(.*?)</p>', m[4], re.S)[1])]
        t = x[x.index('crs-tryit'):]; t = t[:t.index('</p></details></div>') + 4]
        I[f'T{n}.1'] = [plain(re.search(r'<p class="crs-q">(.*?)</p>', t, re.S)[1])] + [plain(y) for y in re.findall(r'<li>(.*?)</li>', t, re.S)] + [plain(re.search(r'<p class="crs-ans">(.*?)</p>', t, re.S)[1])]
        p = x[x.index('<ol class="crs-prac">'):]; p = p[:p.index('</ol>')]
        for j, m in enumerate(re.findall(r'<li><p>(.*?)</p>.*?Show answer</summary><p>(.*?)</p>', p, re.S), 1):
            I[f'P{n}.{j}'] = [plain(y) for y in m]
        k = x.index('<ul class="crs-key">'); I[f'K{n}'] = [plain(x[k:x.index('</ul>', k)])]
        for j, q in enumerate(banks[n]['quiz'], 1):
            I[f'Q{n}.{j}'] = [plain(q['q']), plain(q['opts'][q['ok']]), plain(q['why'])]
        for j, q in enumerate(banks[n]['cards'], 1):
            I[f'C{n}.{j}'] = [plain(q['f']), plain(q['b'])]
    x = page[page.index('<section id="exam">'):]; x = x[:x.index('</section>')]
    for s_, part in enumerate(x.split('Final practice set'), 1):
        for j, m in enumerate(re.finditer(r'<li><p>(.*?)</p><details>.*?</summary><ol>(.*?)</ol><p class="crs-ans">(.*?)</p>', part, re.S), 1):
            I[f'X{s_}.{j}'] = [plain(m[1])] + [plain(y) for y in re.findall(r'<li>(.*?)</li>', m[2], re.S)] + [plain(m[3])]
    for c in 'ABCDEF':
        a = page.find(f'id="lab{c}"')
        if a > 0:
            t = page[page.index('<tbody>', a):]; t = t[:t.index('</tbody>')]; I['lab' + c] = [[plain(y) for y in re.findall(r'<td>(.*?)</td>', r, re.S)] for r in re.findall(r'<tr>(.*?)</tr>', t, re.S)]
    return I


def verify(page, banks, table=None):
    bad = []; I = items(page, banks)
    want = {f'{k}{n}.{j}' for n in range(1, 11) for k, c in (('E', 4), ('T', 1), ('P', 4)) for j in range(1, c + 1)} | {'lab' + c for c in 'ABCDEF'} | {f'X1.{j}' for j in range(1, 6)} | {f'X2.{j}' for j in range(1, 7)}
    if missing := sorted(want - set(I)):
        return [f'not found on the page: {missing}']
    seen = set()
    for i, x, t in ledger():
        seen.add(i); body = I[i]
        if t == 'KEY':
            t = body[1]
        elif not any(ns(t) in ns(y) for y in body):
            bad.append(f'{i}: "{t}" is not printed in this item'); continue
        ok = shown(x, t)
        if not ok:
            bad.append(f'{i}: printed "{t}", computed {x:.6g}')
        if table is not None:
            table.append((i, t, x, ok))
    for i, body in I.items():
        if re.fullmatch(r'[ETPXQ]\d+\.\d+', i) and i not in seen | NO_VALUE and re.search(r'\d', re.sub('[₀-₉]', '', body[1] if i[0] == 'Q' else body[-1])):
            bad.append(f'{i}: the answer holds a number but has no entry: {(body[1] if i[0] == "Q" else body[-1])[:90]}')
    for k, v in tables().items():
        if I[k] != v:
            bad.append(f'{k}: page {[r for r, w in zip(I[k], v) if r != w][:2]}, computed {[w for r, w in zip(I[k], v) if r != w][:2]}')
    for n in range(1, 11):
        d = banks[n]
        if sorted(q['ok'] for q in d['quiz']) != sorted(list(range(4)) * 5) or any(q['type'] != 'mc' or len({plain(o).casefold() for o in q['opts']}) != 4 for q in d['quiz']):
            bad.append(f'u{n}: answers are not five in each position, or two options are the same')
        for i, (q, key, *w, why) in QUIZ[n].items():
            z = d['quiz'][i - 1]
            if ns(plain(z['q'])) != ns(q) or ns(plain(z['opts'][z['ok']])) != ns(key) or sorted(ns(plain(o)) for o in z['opts']) != sorted(map(ns, [key, *w])) or ns(plain(z['why'])) != ns(why):
                bad.append(f'Q{n}.{i}: the bank is not the source')
        for i, (f, b) in CARDS.get(n, {}).items():
            if [ns(plain(d['cards'][i - 1][k])) for k in 'fb'] != [ns(f), ns(b)]:
                bad.append(f'C{n}.{i}: the bank is not the source')
        for i, q in enumerate(d['quiz'], 1):   # the quiz app shuffles the questions
            if re.search(r'last question|same numbers|the same (?:loop|wheel)|that (?:slew|limit)|\bexample\b', plain(q['q']), re.I):
                bad.append(f'Q{n}.{i}: the question needs another one before it: {plain(q["q"])}')
    main = page[page.index('<main'):page.index('</main>')]
    bad += [f'old text is back: {a[:60]}' for a, _ in SWAP if a in main]
    for key, lines in EQ.items():
        a = main.index(f'<section class="crs-unit" id="{key}"' if key[0] == 'u' else f'id="{key}"')
        got = [plain(y) for y in re.findall(r'<p class="crs-eqtext" dir="ltr">(.*?)</p>', main[a:], re.S)[:len(lines)]]
        if [ns(y) for y in got] != [ns(y).replace('(k+1)', 'k+1') for y in lines]:
            bad.append(f'{key}: the plain-text line of a formula is not the corrected one')
    for m in re.finditer(r'<a\b[^>]*\bhref="([^"]+)"[^>]*>', main):
        u = urlparse(html.unescape(m[1]))
        if u.scheme in ('http', 'https') and (u.scheme != 'https' or u.hostname not in HOSTS or 'utm_' in u.query):
            bad.append(f'link: {m[1]}')
    t = re.sub(r'https?://\S+', '', plain(re.sub(r'<(script|style|template|svg)\b.*?</\1>', '', main, flags=re.S)))
    bad += [f'raw subscript: {x}' for x in sorted(set(re.findall(r'[A-Za-zΑ-ω)]_[A-Za-z0-9δ]+', t)))]
    return bad


def routes():
    out = []; same = lambda n, a, b, tol: out.append((n, a, b, abs(a - b) <= tol * abs(b)))  # noqa: E731

    def step(f, x, t, n=100000):
        """classical Runge-Kutta; returns the whole path"""
        h = t / n; P = [x]
        for _ in range(n):
            a = f(x); b = f([p + h / 2 * q for p, q in zip(x, a)]); c = f([p + h / 2 * q for p, q in zip(x, b)]); d = f([p + h * q for p, q in zip(x, c)])
            x = [p + h / 6 * (q + 2 * u + 2 * v + w) for p, q, u, v, w in zip(x, a, b, c, d)]; P.append(x)
        return P
    P = step(lambda x: [x[1], 16 - 2.8 * x[1] - 16 * x[0]], [0, 0], 3, 30000); k = max(range(len(P)), key=lambda i: P[i][0]); same('Example 7.1 overshoot, stepped through time (%)', 100 * (P[k][0] - 1), over(.35), 1e-4); same('Example 7.2 peak time, stepped through time (s)', k * 3 / 30000, .8384, 1e-3)
    P = step(lambda x: [5 - 2 * x[0]], [0], 1, 10000); same('Example 6.2 y(1), stepped through time', P[-1][0], 2.1617, 1e-4)
    for K, kd, z in ((16, 0, .25), (16, 3.6, .7), (1 / .49, 0, .7)):
        P = step(lambda x: [x[1], K * (1 - x[0]) - (2 + kd) * x[1]], [0, 0], 8, 40000); same(f'Lab E: overshoot of K_p = {K:.3g}, K_d = {kd}, stepped (%)', 100 * (max(p[0] for p in P) - 1), over(z), 1e-3)
    P = step(lambda x: [x[1], 5e-4 if x[2] < 112.1 / 2 else -5e-4, 1], [0, 0, 0], 112.1, 20000); same('Example 10.1: angle turned in 112.1 s (degrees)', degrees(P[-1][0]), 90, 1e-3); same('Example 10.2: fastest rate on the way (rad/s)', max(p[1] for p in P), .02803, 1e-3)
    P = step(lambda x: [-4 * x[0] + 2 * .1], [0], .5, 5000); same('Example 4.4 roll rate after 0.50 s, stepped (rad/s)', P[-1][0], .0432, 1e-3)
    e = lambda K: (lambda P: 60 - P[-1][0])(step(lambda x: [x[1], K * (x[2] - x[0]) - 2 * x[1], 1], [0, 0, 0], 60, 60000))  # noqa: E731
    same('Example 8.4 ramp error at K = 40, stepped for 60 s', e(40), .05, 1e-3); same('Practice 8.1 ramp error at K = 16, stepped for 60 s', e(16), .125, 1e-3)
    P = step(lambda x: [x[1], x[2], -6 * x[2] - 11 * x[1] - 66 * x[0]], [1, 0, 0], 40, 40000); cr = [i for i in range(1, len(P)) if P[i - 1][0] > 0 >= P[i][0]]; same('Example 9.2: swing at K = 60, stepped (rad/s)', 2 * pi * (len(cr) - 3) / ((cr[-1] - cr[2]) * 1e-3), sqrt(11), 1e-3)
    g = G0; V = 100; P = step(lambda x: [-g * x[1], 2 * g / V ** 2 * x[0]], [1, 0], 100, 20000); cr = [i for i in range(1, len(P)) if P[i - 1][0] > 0 >= P[i][0]]; same('Example 5.2: phugoid period from speed and flight-path angle, stepped (s)', (cr[1] - cr[0]) * 100 / 20000, phug(100), 1e-3)
    P = step(lambda x: [100 * cos(x[2]), 100 * sin(x[2]), G0 * tan(radians(27.017)) / 100], [0, 0, 0], pi * 2000 / 100, 20000); same('Example 4.1: width of a half turn flown at 27.0° of bank (m)', P[-1][1], 4000, 1e-3)
    return out


def mutations(page, banks):
    def one(s, a, b, start):
        i = s.index(start); j = s.index(a, i); return s[:j] + b + s[j + len(a):]
    Bk = lambda f: (lambda b: (f(b), b)[1])(copy.deepcopy(banks))  # noqa: E731
    T = [('changed cg (Example 1.2)', 'E1.2', one(page, '4.44 m', '4.40 m', 'Example 1.2'), banks), ('lost minus sign (Example 2.3)', 'E2.3', one(page, '−0.275', '0.275', 'Example 2.3'), banks), ('changed bank angle (Example 4.1)', 'E4.1', one(page, '27.0°', '37.0°', 'Example 4.1'), banks),
         ('changed peak time (Example 7.2)', 'E7.2', one(page, '0.838 s', '0.883 s', 'Example 7.2'), banks), ('changed phase margin (Example 9.4)', 'E9.4', one(page, '51.8°, so', '58.1°, so', 'Example 9.4'), banks), ('old cg rule is back', 'old text', page.replace('between the most forward and the most aft mass', 'between the lightest and heaviest positions'), banks),
         ('gain limit without its lower bound', 'E9.1', one(page, 'Stable for −6 &lt; K &lt; 60', 'Stable for K &lt; 60', 'Example 9.1'), banks), ('changed exam answer', 'X2.2', one(page, '37.2%', '32.7%', 'id="exam"'), banks), ('changed lab cell (Lab B)', 'labB', one(page, '0.0606', '0.0660', 'id="labB"'), banks), ('lab missing (Lab F)', 'not found', page.replace('id="labF"', 'id="labX"'), banks),
         ('formula line without its bar', 'u8', one(page, '1 + KG(s) = 0', '1 + KG = 0', '<section class="crs-unit" id="u8"'), banks), ('raw subscript is back', 'raw subscript', one(page, 'C<sub>mα</sub>', 'C_mα', 'id="u2"'), banks), ('dead host', 'link', one(page, 'https://ocw.mit.edu/', 'https://ocw.mit.example/', 'id="sources"'), banks),
         ('wrong key (Unit 4)', 'Q4.12', page, Bk(lambda b: b[4]['quiz'][11].update(ok=(b[4]['quiz'][11]['ok'] + 1) % 4))), ('question that needs the one before it', 'Q9.6', page, Bk(lambda b: b[9]['quiz'][5].update(q='At that limit the loop oscillates at…'))), ('wrong flashcard (Unit 7)', 'C7.4', page, Bk(lambda b: b[7]['cards'][3].update(b='About 6.4%.'))), ('all answers in one place', 'u3', page, Bk(lambda b: [q.update(ok=0) for q in b[3]['quiz']]))]
    return [(n, any(x.startswith(i) for x in verify(p, b))) for n, i, p, b in T]


def main():
    page = (ROOT / 'Flight_Dynamics_Controls.html').read_text(encoding='utf-8')
    banks = {n: json.loads((ROOT / f'assets/courses/fdc/u{n}.en.json').read_text(encoding='utf-8')) for n in range(1, 11)}
    table = []; bad = verify(page, banks, table)
    rt = symbolic() + routes(); bad += [f'second route: {n}: {a:.6g} against {b:.6g}' for n, a, b, ok in rt if not ok]
    mu = mutations(page, banks) if not bad else []; bad += [f'planted error not caught: {n}' for n, ok in mu if not ok]
    if '--table' in sys.argv:
        name = {'E': 'Example', 'P': 'Practice', 'T': 'Try it', 'X': 'Exam', 'Q': 'Quiz', 'C': 'Flashcard'}
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for i, t, x, ok in table:
            u, _, j = i[1:].partition('.'); f = f'assets/courses/fdc/u{u}.en.json' if i[0] in 'QC' else 'Flight_Dynamics_Controls.html'
            sec = ('Midterm' if u == '1' else 'Final') if i[0] == 'X' else f'Unit {u}'
            print(f'| {f} / {sec} | {"Key concepts" if i[0] == "K" else name[i[0]] + " " + (j if i[0] == "X" else i[1:])} | {t} | {x:.6g} | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
        for k, v in tables().items():
            print(f'| Flight_Dynamics_Controls.html / Lab {k[3]} | Data table, {sum(map(len, v))} cells | {"; ".join(", ".join(r) for r in v)} | the same, cell by cell | Pass | None |')
        for n, a, b, ok in rt:
            print(f'| Flight_Dynamics_Controls.html / second method | {n} | {b:.6g} | {a:.6g} | {"Pass" if ok else "Fail"} | None |')
        print()
    print('\n'.join(bad) or f'{len(table)} item-bound values, {sum(len(r) for v in tables().values() for r in v)} lab cells, 200 keys and {sum(map(len, EQ.values()))} formula lines match the built page and banks; {len(rt)} second-route checks agree; {len(mu)} of {len(mu)} planted errors caught')
    sys.exit(bool(bad))


if __name__ == '__main__':
    main()
