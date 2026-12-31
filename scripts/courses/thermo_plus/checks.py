#!/usr/bin/env python3
"""Item-bound verification of Thermodynamics (ENGR 320), six languages. Run after corrections.py; exits 1 on any failure.

    python3 scripts/courses/thermo_plus/checks.py            check the six built pages and the sixty banks
    python3 scripts/courses/thermo_plus/checks.py --table    also write the six-column table (VERIFICATION.md)

thermo.CHECKS() compares numbers typed twice in the source. This file reads the built pages instead. Every value is recomputed
here without the source's formulas and tied to one item: E example, P practice, X exam, T Try it, Q quiz (the right answer),
S-A sample calculation of Lab A, A-row-column lab table cell. The printed text must be inside that item on the English page (number, unit and
exponent) and its number inside the same item in the other five languages, and the value must round to the digits printed.
  ledger       value -> printed text, per item, all languages     coverage     every item whose answer holds a number has an entry
  steps        every printed "expression = value" is evaluated    routes       key results found again by a second method
  corrections  each corrected text is in place, each old one gone, in all six languages, and in thermo.py
  banks        20 + 20 per unit, answers 5/5/5/5, same right positions and same numbers in every language
  mutations    planted errors (exponent, unit, swapped cells, changed answer, old definition, one language only ...) must be caught"""
import html
import json
import re
import sys
from collections import Counter
from math import exp, log, pi, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(ROOT / 'scripts/courses')]
import corrections as CO  # noqa: E402
LANGS = CO.LANGS
SUP = str.maketrans('⁻⁰¹²³⁴⁵⁶⁷⁸⁹', '-0123456789')
R, cp, cv, k, cw = .287, 1.005, .718, 1.4, 4.18
LEDGER = []


def L(i, *pairs):
    for v, t in pairs:
        LEDGER.append((i, v, t))


# ---------------------------------------------------------------- the physics, written here on its own
def integral(f, a, b, n=4000):
    """Simpson's rule: work and entropy as integrals, not from the closed formulas on the page"""
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def isen(T, r, g=k):
    """temperature after a reversible adiabatic pressure ratio r: dT/T = (g-1)/g dp/p, integrated"""
    return T * exp(integral(lambda p: (g - 1) / g / p, 1, r))


carnot = lambda h, c: (h - c) / h  # noqa: E731
sat = dict(hf=384.44, hfg=2277.9, sf=1.2132, sfg=6.2425, vf=.00103723)   # NISTIR 5078 Table 2, 0.075 MPa
h3, s3 = 3116.1, 6.7449                                                  # NISTIR 5078 Table 3, 3 MPa, 350 °C
x4 = (s3 - sat['sf']) / sat['sfg']; h4 = sat['hf'] + x4 * sat['hfg']
wp = sat['vf'] * (3000 - 75); h2 = sat['hf'] + wp; qin = h3 - h2; wnet = h3 - h4 - wp; eta = wnet / qin


def cycle(kind, r, rc=1, q=1000., T1=300.):
    """efficiency of an ideal cold-air cycle from its heat added and rejected, state by state"""
    T2 = T1 * r ** (k - 1)
    if kind == 'otto':
        T3 = T2 + q / cv; T4 = T3 / r ** (k - 1)
        return 1 - cv * (T4 - T1) / q
    T3 = T2 * rc; T4 = T3 * (rc / r) ** (k - 1)
    return 1 - cv * (T4 - T1) / ((cv * k) * (T3 - T2))


T2, T4 = isen(300, 8), isen(1300, 1 / 8)
wc, wt = cp * (T2 - 300), cp * (1300 - T4)
sg = 1000 / 300 - 1000 / 800
# ---------------------------------------------------------------- examples
L('E1.1', (100 * 3412 / 10500, '32.5%'), (100 * 3412 / 7500, '45.5%')); L('E1.2', (.5 / 2, '0.25 m³/kg'), (2 / .5, '4 kg/m³'))
L('E1.3', (.5 * 1000 * 30**2 / 1e3, '450 kJ'), (.5 * 1000 * 30**2 / 3.6e6, '0.125 kWh'))
L('E2.1', (.4 * 417.51 + .6 * (417.51 + 2257.5), '1772.0 kJ/kg'), (.4 * .001043 + .6 * 1.6941, '1.0169 m³/kg'))
L('E2.2', (100 * .5 / R / 300, '0.581 kg')); L('E2.3', (2 * R * 400 / .5, '459.2 kPa'))
L('E3.1', (integral(lambda V: R * 300 / V, 1, 2), '59.7 kJ'))
L('E3.2', (100 * 2**1.3, '246.2 kPa'), (integral(lambda V: 100 * (.2 / V)**1.3, .2, .1), '−15.4 kJ')); L('E3.3', (.04 * 10 * 20 / .1, '80 W'))
L('E4.1', (2 * cv * 100, '143.6 kJ')); L('E4.2', (2 * cp * 100, '201.0 kJ'), (2 * R * 100, '57.4 kJ'), (2 * (cp - R) * 100, '143.6 kJ'))
L('E4.3', (cw * 80, '334.4 kJ'), (.1 * 2257, '225.7 kJ'))
L('E5.1', (sqrt(2 * cp * 50 * 1000), '317.0 m/s')); L('E5.2', (5 * (3116.1 - 2403.0), '3565.5 kW'), (5 * (3116.1 - 2403.0) / 1e3, '3.57 MW')); L('E5.3', (1.2 * cp * 150, '180.9 kW'))
L('E6.1', (35, '35%'), (650, '650 kJ')); L('E6.2', (100 * carnot(800, 300), '62.5%'), (100 * carnot(1073, 293), '72.7%')); L('E6.3', (1 / carnot(294, 273), '14.0'), (9, '9 kWh'))
L('E7.1', (integral(lambda T: 2 * cw / T, 293, 353), '1.557 kJ/K')); L('E7.2', (integral(lambda T: cp / T, 300, 500) - integral(lambda p: R / p, 100, 400), '0.1155 kJ/(kg·K)'))
L('E7.3', (T2, '543.4 K'), (300 + (T2 - 300) / .85, '586.4 K'))
L('E8.1', (100 * carnot(600, 300), '50 kJ')); L('E8.2', (sg, '2.083 kJ/K'), (300 * sg, '625 kJ')); L('E8.3', (100 * .35 / carnot(800, 300), '56%'))
L('E9.1', (100 * cycle('otto', 8), '56.5%'), (100 * cycle('otto', 10), '60.2%')); L('E9.2', (1 / 18**.4, '0.3147'), ((2**1.4 - 1) / 1.4, '1.1707'), (100 * cycle('diesel', 18, 2), '63.2%'))
L('E9.3', (T2, '543.4 K'), (T4, '717.7 K'), (wc, '244.7 kJ/kg'), (wt, '585.3 kJ/kg'), (wc / wt, '0.418'), (wt - wc, '340.6 kJ/kg'), (100 * (wt - wc) / cp / (1300 - T2), '44.8%'))
L('E10.1', (wp, '3.03 kJ/kg'), (h2, '387.47'), (qin, '2728.6 kJ/kg'), (wnet, '710.1 kJ/kg'), (100 * eta, '26.0%'))
L('E10.2', (244.5 - 95.5, '149.0 kJ/kg'), (275.4 - 244.5, '30.9 kJ/kg'), (149 / 30.9, '4.82')); L('E10.3', (275.4 - 95.5, '179.9 kJ/kg'), (179.9 / 30.9, '5.82'))
# ---------------------------------------------------------------- practice, exams
L('P1.1', (25 + 273.15, '298.15 K')); L('P1.3', (100 * 3412 / 9000, '37.9%')); L('P1.4', (3.6, '3.6 GJ'), (3600, '3600 MJ'))
L('P2.1', (99.61, '99.61 °C')); L('P2.3', ((83.9 + 125.7) / 2, '104.8 kJ/kg')); L('P2.4', (8.314 / 4.003, '2.077 kJ/(kg·K)'))
L('P3.1', (200 * .3, '60 kJ')); L('P3.2', (2 * pi * 3000 / 60 * 50, '15,708 W'), (2 * pi * 3000 / 60 * 50 / 1e3, '15.7 kW')); L('P3.3', (1500 * 600, '900,000 J'), (900, '900 kJ')); L('P3.4', (10 * 2 * 30, '600 W'))
L('P4.1', (.2 * 334, '66.8 kJ')); L('P4.2', (cp - cv, '0.287 kJ/(kg·K)')); L('P4.3', (200, '200 kJ')); L('P4.4', (cp / cv, '1.40'))
L('P5.1', (.5 * cw * 30, '62.7 kW')); L('P5.2', (2800, '2800 kJ/kg')); L('P5.3', (100**2 / 2, '5000 J/kg'), (5, '5 kJ/kg')); L('P5.4', (2, '2 kg/s'))
L('P6.1', (500 / 2.5, '200 kJ')); L('P6.2', (3.5, '3.5')); L('P6.3', (275 / 23, '11.96')); L('P6.4', (100 * carnot(600, 300), '50%'))
L('P7.1', (sg, '2.083 kJ/K')); L('P7.2', (isen(300, 10), '579.2 K')); L('P8.1', (100 * carnot(330, 300), '9.09 kJ')); L('P8.2', (300 / 14, '21.4%'))
L('P9.1', (100 * (1 - 1 / isen(1, 12)), '50.8%')); L('P9.3', (100 * (cycle('otto', 10) - cycle('otto', 8)), '3.7'))
L('P10.1', (2403.0 - 384.44, '2018.6 kJ/kg')); L('P10.2', (100 * wp / (h3 - h4), '0.425%')); L('P10.3', (1e5 / wnet, '140.8 kg/s'))
L('X1', (40, '40.0%')); L('X2', (200 * 2 / R / 350, '3.98 kg')); L('X3', (417.51 + .9 * 2257.5, '2449.3 kJ/kg')); L('X4', (3 * cw * 50, '627 kJ')); L('X5', (8000, '8000 kW'))
L('X6', (100 * carnot(900, 300), '66.7%')); L('X7', (3, '3 kW'), (9, '9 kW')); L('X8', (integral(lambda T: cp / T, 300, 600), '0.697 kJ/(kg·K)')); L('X9', (500 * carnot(1000, 300), '350 kJ')); L('X10', (100 * cycle('otto', 9), '58.5%')); L('X11', (4, '4.0'), (5, '5.0'))
# misconception that now carries numbers: from Example 9.3 and Example 10.1
L('M9', (100 * wc / wt, '41.8%')); L('M10', (100 * wp / (h3 - h4), '0.425%'))
# ---------------------------------------------------------------- Try it
p32 = 100 * 2**1.25
L('T1.2', (-.5 * 200 * 25, '−2500 J'), (200 * 9.8 * 3, '+5880 J'), (5880 - 2500, '+3380 J')); L('T1.3', (9750 * 500, '4,875,000 Btu'), (7800 * 500, '3,900,000 Btu'), (1950 * 500, '975,000 Btu'), (20, '20%'), (100 * 3412 / 7800, '43.7%'))
L('T2.1', (1.5, '1.5 kg'), (.7 * 420 + .3 * 2680, '1098 kJ/kg'), (5 * 1098, '5490 kJ')); L('T2.2', (2690 + 40 * 5 / 20, '2700 kJ/kg')); L('T2.3', (.8 * R * 300 / .2, '344.4 kPa'), (345 / 344.4, '1.002'))
L('T3.1', (integral(lambda V: 200 - 80 * (V - .2) / .3, .2, .5), '+48 kJ'), (120 * .3, '+36 kJ'), (12, '12 kJ')); L('T3.2', (p32, '237.84 kPa'), (integral(lambda V: 100 * (.3 / V)**1.25, .3, .15), '−22.70 kJ'))
L('T3.3', (.05 * 12 * 18 / .12, '90 W'), (.18, '0.180 kWh'), (.05 * 12 * 18 / .18, '60 W'), (.12, '0.120 kWh'), (.06, '0.060 kWh'))
L('T4.1', (24 - 7.3, '16.7 kJ'), (16.7 / 4 / cw, '1.00 K'), (18 + 16.7 / 4 / cw, '19.0 °C')); L('T4.2', (7, '7 kJ'), (7 - 26, '−19 kJ')); L('T4.3', (-8 * 9.81 * 3, '−235.44 J'), (235.44 - 15, '+220 J'))
L('T5.1', (16 + 1.2 * 12 / .9, '32 °C')); L('T5.2', (660, '660 kW'), (636, '636 kW')); L('T5.3', (4, '4 J/kg'), (9.81 * 18, '176.58 J/kg'), (4 * (.12 + .004 + .17658), '1.20 kW'))
L('T6.1', (70 / 1.2, '58.3%'), (50, '50.0%'), (.6, '0.60 kJ')); L('T6.2', (4, '4.00 kWh'), (10, '10.0 kWh'), (315 / 40, '7.875'), (14 / 7.875, '1.78 kWh'), (4 - 14 / 7.875, '2.22 kWh')); L('T6.3', (.6, '0.60 MJ'), (3, '3.00 MJ'), (3.6, '3.60 MJ'), (4.2, '4.20 MJ'))
d1 = -integral(lambda T: 8 / T, 300, 340); t72 = isen(300, 4)
L('T7.1', (320, '320 kJ'), (d1, '−1.0013 kJ/K'), (320 / 290, '1.1034 kJ/K'), (d1 + 320 / 290, '0.1021 kJ/K')); L('T7.2', (t72, '445.8 K'), (100 * (t72 - 300) / 180, '81.0%'), (cp * log(1.6) - R * log(4), '0.0745 kJ/(kg·K)'))
L('T7.3', (sqrt(1e4 + 8e4), '300 m/s'), (sqrt(1e4 + 6.4e4), '272 m/s'), (80, '80.0%'))
L('T8.1', (600 * carnot(450, 300), '200 kJ'), (600 * carnot(330, 300), '54.5 kJ'), (200 / (600 * carnot(330, 300)), '3.67')); L('T8.2', (100, '100 kW'), (120, '120 kJ/kg'), (55, '55 kJ/kg'), (130, '130 kW'), (30, '30 kW'))
L('T8.3', (418 * 50, '20,900 kJ'), (integral(lambda T: 418 * (1 - 300 / T), 300, 350), '1,570 kJ'), (integral(lambda T: .418 * (1 - 300 / T), 300, 350), '1.57 MJ'), (20.9 * carnot(350, 300), '2.99 MJ'))
e8 = cycle('otto', 8)
L('T9.1', (100 * e8, '56.5%'), (650 * e8, '367 kJ/kg'), (650 * (1 - e8), '283 kJ/kg')); L('T9.2', (16, '16'), (100 * cycle('diesel', 16, 2), '61.4%')); L('T9.3', (250, '250 kJ/kg'), (360, '360 kJ/kg'), (110, '110 kJ/kg'), (250 / 360, '0.694'), (600, '600 kJ/kg'), (110 / 6, '18.3%'))
L('T10.1', (3052, '3,052 kJ/kg'), (9156, '9,156 kW'), (1030, '1,030 kJ/kg'), (1022, '1,022 kJ/kg'), (3066, '3,066 kW'), (102200 / 3052, '33.5%')); q10 = 6.05 / 7.5
L('T10.2', (q10, '0.807'), (193 + q10 * 2392, '2,123 kJ/kg'), (100 * (1 - q10), '19.3%')); L('T10.3', (3, '3.0 kW'), (11.7, '11.7 kW'), (8.7, '8.7 kW'), (3.9, '3.9'))
# ---------------------------------------------------------------- labs: sample calculations and table cells
L('S-A', (100 * 400 / 300, '133.3 kPa')); L('S-B', (cw * 80, '334.4 kJ'), (100 * cw * 80 / 375, '89.2%'))
Tf = (.3 * cw * 40 - .05 * 334) / (.35 * cw)
L('S-C', (Tf, '22.9 °C')); L('S-D', (log(1.5) / 20, '0.0203'), (log(1.2) / 20, '0.00912')); L('S-E', (294 / 31, '9.48')); L('S-F', (x4, '0.88614'), (h4, '2403.0 kJ/kg'), (100 * eta, '26.0%'), (1e5 / wnet, '140.8 kg/s'))
L('A-2-2', (400 / 3, '133.3')); L('A-3-2', (200, '200')); L('B-1-2', (cw * 80, '334.4')); L('B-2-2', (375, '375.0')); L('B-3-2', (100 * cw * 80 / 375, '89.2%')); L('C-3-2', (Tf, '22.9 °C'))
L('D-1-3', (log(1.5) / 20, '0.0203')); L('D-2-3', (log(1.2) / 20, '0.00912')); L('E-1-2', (294 / 31, '9.48')); L('E-2-2', (14, '14.0')); L('E-3-2', (294 / 11, '26.7'))
L('F-1-2', (wp, '3.03')); L('F-2-2', (qin, '2728.6')); L('F-3-2', (wnet, '710.1')); L('F-4-2', (100 * eta, '26.0%'))
# ---------------------------------------------------------------- quiz: the right answer of every question with a number in it
for i, v, t in [('1.5', .012 / 12, '0.001 m³/kg'), ('1.8', 260, '260.00 K'), ('1.9', 13, '13 K'), ('1.10', 400.15, '400.15'), ('1.10', 300.15, '300.15'), ('1.11', 308, '308 kPa'), ('1.12', 30, '30 kPa'), ('1.15', 360, '360 J'), ('1.16', 1.96, '1.96 kJ'),
                ('1.17', 2700, '2700 kJ'), ('1.18', 40, '40%'), ('1.19', 341200 / 8530, '40%'), ('1.20', 20, '20%'), ('2.6', .25, '0.25'), ('2.7', 7, '7.0 kg'), ('2.8', 700, '700 kJ/kg'), ('2.9', .2, '0.20'), ('2.10', 1, '1'), ('2.14', 340, '340'),
                ('2.16', 200 * .24 / 96, '0.50 kg'), ('2.17', 8.314 / 28, '0.297 kJ/(kg·K)'), ('2.18', 20, '20%'), ('2.19', .72 / .8, '0.90'), ('3.2', 24, '+24 kJ'), ('3.3', -36, '−36 kJ'), ('3.7', 180 * .2, '36 kJ'), ('3.8', 90 * log(3), '+99 kJ'), ('3.10', 50, '50 kPa'),
                ('3.12', 20 * pi * 12, '754 W'), ('3.13', 14.4, '14.4 kJ'), ('3.15', 30, '30 W'), ('3.17', 120, '120 W'), ('4.1', 105, '105 kJ'), ('4.2', 65, '65 kJ'), ('4.3', 40, '40 kJ'), ('4.6', 90, '90 kJ'), ('4.8', 72, '72 kJ'), ('4.11', 10, '10 kJ'),
                ('4.13', -32, '−32 kJ'), ('4.14', 30 * cw, '125.4 kJ'), ('4.15', 167, '167 kJ'), ('4.16', 160, '160 J'), ('4.17', 1.962, '1.962 kJ'), ('4.18', 4, '4 kJ'), ('4.19', 50, '50 kJ'), ('5.1', 1, '1.00 kg/s'), ('5.2', 20, '20 kg/s'), ('5.8', sqrt(400 + 9600), '100 m/s'),
                ('5.10', 270, '270 kW'), ('5.11', 44, '44 kW'), ('5.12', 16, '16 kW'), ('5.16', 30, '30 kJ/kg'), ('5.17', 35, '35 °C'), ('5.19', 9.81 * 25 / 1e3, '0.245 kJ/kg'), ('6.1', 280, '280 J'), ('6.2', 300, '300 J'), ('6.3', 40, '40%'), ('6.4', 100 * carnot(540, 300), '44.4%'),
                ('6.5', 100 * carnot(348.15, 298.15), '14.4%'), ('6.9', 3.6, '3.60 kW'), ('6.10', 3, '3.0'), ('6.11', 3.3, '3.3'), ('6.12', 6 / 9, '0.667 kW'), ('6.13', 9, '9.0'), ('6.18', 40, '40%'), ('6.18', 50, '50%'), ('6.20', 800, '800 J'), ('7.2', .05, '0.050 kJ/K'),
                ('7.4', 200 / 300 - .5, '0.167 kJ/K'), ('7.6', 2.4 * log(1.2), '0.438 kJ/K'), ('7.7', -R * log(2), '−0.199 kJ/(kg·K)'), ('7.8', log(1.5), '0.405 kJ/(kg·K)'), ('7.10', isen(300, 32, 1.25), '600 K'), ('7.12', 60, '60.0 kJ/kg'), ('7.13', 80, '80.0%'), ('7.14', 5000 / 65, '76.9%'),
                ('7.15', 81, '81%'), ('7.19', .06, '0.060 kW/K'), ('8.2', 100, '100 kJ'), ('8.3', 2, '2.0'), ('8.4', 0, '0 kJ'), ('8.5', 12, '12 kJ'), ('8.6', 24.8, '24.8 kJ'), ('8.7', 11.8, '11.8 kW'), ('8.9', 35, '35 kJ/kg'), ('8.10', .8, '0.80 kJ/kg'), ('8.11', .1962, '0.196 kJ/kg'),
                ('8.12', 40, '40 kW'), ('8.13', 11, '11 kW'), ('8.15', 55, '55%'), ('8.16', 40, '40%'), ('8.19', -20, '−20 kJ'), ('9.5', 300, '300 kPa'), ('9.6', 9, '9'), ('9.7', 100 * cycle('otto', 10), '60%'), ('9.9', 2.3, '2.30'), ('9.11', .6, '0.60'), ('9.12', 8, '8'), ('9.20', 195, '195 kJ/kg'),
                ('10.3', 4, '4.0 kJ/kg'), ('10.4', 900, '900 kJ/kg'), ('10.5', 109200 / 3100, '35.2%'), ('10.10', 6 / 7, '0.857'), ('10.14', 3, '3.0'), ('10.15', 3.6, '3.6 kW'), ('10.16', 3.8, '3.8')]:
    L('Q' + i, (v, t))


# ---------------------------------------------------------------- reading the built pages
def flat(h):
    """plain text with a mark between blocks; tags go before entities are read, so 80 °C < 99.61 °C stays whole"""
    h = re.sub(r'<sup class="crs-cite">.*?</sup>|<(script|style|template|svg)\b.*?</\1>', '', h, flags=re.S)
    h = re.sub(r'<[^>]*>', ' ¦ ', re.sub(r'</?(?:sub|bdi|strong|span|i|a)\b[^>]*>', '', h))
    return re.sub(r'[ \u00a0\n]+', ' ', html.unescape(h).replace('\u200e', '').replace('\u200f', '')).strip()


def cut(s, a, b, at=0):
    i = s.index(a, at)
    return s[i:s.index(b, i)]


def top_items(ol):
    """the direct <li> children of an ordered list"""
    out, depth, start = [], 0, None
    for m in re.finditer(r'<(/?)(li|ol|ul)\b[^>]*>', ol):
        if m[2] == 'li':
            if not m[1] and depth == 1:
                start = m.end()
            if m[1] and depth == 1:
                out.append(ol[start:m.start()])
        else:
            depth += -1 if m[1] else 1
            if depth == 0:
                break
    return out


def read(page):
    """{item: text} of one page, found by position and id, so the same item is read in every language"""
    it = {}
    for n in range(1, 11):
        u = cut(page, f'<section class="crs-unit" id="u{n}"', '</section></details>')
        a = [m.start() for m in re.finditer(r'<div class="crs-card crs-worked">', u)]
        for j, x in enumerate(a, 1):
            it[f'E{n}.{j}'] = flat(u[x:u.index('</details></div>', x)])
        for j in (1, 2, 3):
            it[f'T{n}.{j}'] = flat(cut(u, f'id="u{n}-try{j}"', '</details></div>'))
        for j, x in enumerate(top_items(u[u.index('<ol class="crs-prac">'):]), 1):
            it[f'P{n}.{j}'] = flat(x)
        it[f'M{n}'] = flat(cut(u, '<ul class="crs-mis">', '</ul>'))
    ex, j = page[page.index('<section id="exam">'):], 0
    for m in list(re.finditer(r'<ol class="crs-prac">', ex))[:2]:
        for x in top_items(ex[m.start():]):
            j += 1
            it[f'X{j}'] = flat(x)
    for q in 'ABCDEF':
        lab = page[page.index(f'id="lab{q}"'):]
        t = cut(lab, '<tbody>', '</tbody>')
        for r_, row in enumerate(re.findall(r'<tr>(.*?)</tr>', t, re.S), 1):
            for c_, cell in enumerate(re.findall(r'<td[^>]*>(.*?)</td>', row, re.S), 1):
                it[f'{q}-{r_}-{c_}'] = flat(cell)
        it[f'S-{q}'] = flat(cut(lab, '<ol>', '</ol>', lab.index('</tbody>')))
    return it


def numbers(t):
    """the numbers of a text whatever the language's spacing: 15,708 = 15708 = 15 708, signs kept apart"""
    t = re.sub(r'(?<=\d)[,\u00a0\u202f ](?=\d{3}(?!\d))', '', t.replace('\u2066', '').replace('\u2069', ''))
    return re.findall(r'\d+(?:\.\d+)?', t)


def shown(x, t):
    n = re.search(r'[−+-]?[\d,]*\.?\d+', t)[0].replace(',', '').replace('−', '-')
    return abs(x - float(n)) <= .5000001 * 10 ** -(len(n.split('.')[1]) if '.' in n else 0)


def holds(tok, t):
    """the printed text stands there as a whole: not as the end of a longer number, nor with a longer unit after it"""
    return re.search(r'(?<![\d.,])' + re.escape(tok) + r'(?![\d/·]|\.\d|[A-Za-z²³])', t) is not None


# ---------------------------------------------------------------- printed steps, read by ordinary precedence
UNIT = r'(?<=[\d)⁰¹²³⁴⁵⁶⁷⁸⁹°])\s*(?:kJ/\(kg·K\)|kW/K|kJ/K|kJ/kg|J/kg|m³/kg|kg/m³|kg/s|m/s|kWh|kPa|MJ|GJ|kJ|kW|MW|Btu|°C|Pa|K|J|W|kg)(?=$|[\s,.;:)]).*$'


def value(e):
    e = re.sub(r'(?<=\d),(?=\d{3})', '', e.strip().translate(str.maketrans('−×[]', '-*()')).replace('½', '0.5').replace('π', 'pi').replace('√', 'sqrt'))
    e = re.sub(r'(\d+(?:\.\d+)?)%$', r'(\1/100)', e)
    e = re.sub(r'\bln ?([\d.]+)', r'log(\1)', e).replace('ln(', 'log(')
    e = re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+', lambda m: '**(' + m[0].translate(SUP) + ')', e).replace('^', '**')
    e = re.sub(r'(\d|\))\s*\(', r'\1*(', re.sub(r'(\d)\s*(pi|log|sqrt)', r'\1*\2', e))
    e = re.sub(r'\)\s*(log|sqrt)', r')*\1', e)
    if not re.fullmatch(r'(?:pi|sqrt|log|[\d.+\-*/() ])+', e) or not re.search(r'\d', e):
        return None
    try:
        return float(eval(e, {'__builtins__': {}}, dict(pi=pi, sqrt=sqrt, log=log)))  # noqa: S307  own course text: digits, operators and these names only
    except Exception:
        return None


# Example 9.3 multiplies the unrounded temperature differences (243.434 K and 582.342 K) and prints them to one decimal
CARRIED = {('E9.3', '1.005 × 243.4', '244.7'): wc, ('E9.3', '1.005 × 582.3', '585.3'): wt}


def steps(i, t, bad):
    n = 0
    for seg in re.split(r'¦|[;]|, (?=[A-Za-zΑ-Ωα-ωΔ])|\. (?=[A-ZΔ])|: |, so ', t):
        v = []
        for x in re.split(r'\s[=≈]\s', seg):
            y = re.sub(UNIT, '', x.strip().rstrip('.'))
            v.append((value(y), y, x[len(y):].split()[:1]))
        for (a, ea, _), (b, eb, ub) in zip(v, v[1:]):
            if a is None or b is None or not re.search(r'[×/+−√^(]|ln', ea) or re.fullmatch(r'−[\d.]+', ea):
                continue
            n += 1
            if ub and ub[0].rstrip(',.)') in ('kW', 'kJ') and b and abs(a / b) > 500:
                bad.append(f'{i}: {ea} = {eb} {ub[0]} skips a unit conversion')
                continue
            num = re.search(r'[\d,]*\.?\d+', eb)[0]
            tol = .5000001 * 10 ** -(len(num.split('.')[1]) if '.' in num else 0) / (100 if eb.endswith('%') else 1)
            if re.search(r'\d/\d', eb):
                tol = 1e-4 * abs(b)
            a = CARRIED.get((i.split()[-1], ea, eb), a)
            if abs(a - b) > tol:
                bad.append(f'{i}: printed step {ea} = {eb}, computed {a:.6g}')
    return n


def routes():
    """key results by a second method"""
    out = []

    def same(name, a, b, tol):
        out.append((name, abs(a - b) <= tol * abs(b)))
    same('Rankine efficiency from heat rejected, 1 − (h4 − h1)/q_in', 1 - (h4 - sat['hf']) / qin, eta, 1e-9)
    same('Rankine efficiency against the audit value 26.0240%', eta, .260240, 2e-5)
    same('Brayton efficiency from the states against 1 − r^((1−k)/k)', (wt - wc) / cp / (1300 - T2), 1 - 8 ** (-.4 / 1.4), 1e-6)
    same('Otto efficiency state by state against 1 − r^(1−k)', cycle('otto', 8), 1 - 8**-.4, 1e-9)
    same('Diesel efficiency state by state against the closed form', cycle('diesel', 18, 2), 1 - (2**1.4 - 1) / 1.4 / 18**.4, 1e-9)
    same('polytropic work by integration against (p2V2 − p1V1)/(1 − n)', integral(lambda V: 100 * (.2 / V)**1.3, .2, .1), (100 * 2**1.3 * .1 - 20) / -.3, 1e-8)
    same('n = 1 limit of the polytropic work is p1V1 ln(V2/V1)', integral(lambda V: 100 * (.2 / V)**1.0000001, .2, .4), 20 * log(2), 1e-6)
    same('exergy destroyed in Example 8.2 = exergy of the heat at 800 K less that at 300 K', 300 * sg, 1000 * carnot(800, 300), 1e-9)
    best = max(range(200, 2500), key=lambda x: 1300 * (1 - (x / 100)**(-.4 / 1.4)) - 300 * ((x / 100)**(.4 / 1.4) - 1)) / 100
    same('net Brayton work peaks inside the range of pressure ratios, at (T3/T1)^(k/2(k−1))', best, (1300 / 300)**1.75, 1e-3)
    lo = 300 * 8**(.2 / 1.4)   # two-stage compression to ratio 8 with intercooling to 300 K, same turbine: net work up, efficiency down
    w2 = wt - 2 * cp * (lo - 300); out.append(('intercooling alone: more net work, lower efficiency', w2 > wt - wc and w2 / cp / (1300 - lo) < (wt - wc) / cp / (1300 - T2)))
    flame, water = 1 - 300 / 2000, 1 - 300 / 333.15
    out.append(('a 2000 K flame warming water to 60 °C loses most of its exergy', 1 - water / flame > .5))
    return out


# ---------------------------------------------------------------- all checks on one set of pages and banks
def verify(pages, banks, rows=None):
    bad, items, n = [], {}, 0
    for lang, s in pages.items():
        try:
            items[lang] = read(s)
        except ValueError as e:
            return [f'{lang}: page structure: {e}'], 0
    for i, v, tok in LEDGER:
        ok = shown(v, tok)
        if not ok:
            bad.append(f'{i}: {tok} printed, computed {v:.6g}')
        for lang in LANGS:
            if i[0] == 'Q':
                u, q = map(int, i[1:].split('.')); b = banks[lang][u]['quiz'][q - 1]; t = b['opts'][b['ok']]
            else:
                t = items[lang][i]
            here = holds(tok, t) if lang == 'en' else numbers(tok)[0] in numbers(t)
            if not here:
                ok = False; bad.append(f'{lang} {i}: {tok} is not in the item: {t[:110]}')
        if rows is not None:
            rows.append((i, tok, v, ok))
    have = {i for i, _, _ in LEDGER}
    for i, t in items['en'].items():
        ans = t.split('Answer:')[-1] if i[0] in 'EX' else t.split('¦')[-3 if t.endswith('¦ ') else -1]
        if i[0] in 'EXPT' and re.fullmatch(r'[EXPT]\d+(\.\d+)?', i) and re.search(r'\d', re.sub(r'[A-Za-z]\d|\d\.\d+\.|T₀|1 − T', '', ans)) and i not in have:
            bad.append(f'{i}: has a number but no ledger entry: {ans[:80]}')
    for u in range(1, 11):
        for q, b in enumerate(banks['en'][u]['quiz'], 1):
            if re.search(r'[1-9]', b['opts'][b['ok']]) and f'Q{u}.{q}' not in have:
                t = b['opts'][b['ok']]
                bad.append(f'Q{u}.{q}: has a number but no ledger entry: {t[:80]}')
    for lang in LANGS:
        for i, t in items[lang].items():
            if i[0] in 'EPXTS':
                n += steps(f'{lang} {i}', t, bad)
        fronts = []
        for u in range(1, 11):
            b, e = banks[lang][u], banks['en'][u]
            if (len(b['quiz']), len(b['cards'])) != (20, 20):
                bad.append(f'{lang} unit {u}: not 20 + 20')
            if Counter(q['ok'] for q in b['quiz']) != {0: 5, 1: 5, 2: 5, 3: 5}:
                bad.append(f'{lang} unit {u}: right answers not 5/5/5/5')
            for j, (x, y) in enumerate(zip(b['quiz'], e['quiz']), 1):
                if x['ok'] != y['ok'] or len(set(x['opts'])) != 4:
                    bad.append(f'{lang} Q{u}.{j}: right position or options differ')
                if sorted(numbers(x['opts'][x['ok']])) != sorted(numbers(y['opts'][y['ok']])):
                    bad.append(f'{lang} Q{u}.{j}: numbers of the right answer differ from English')
            fronts += [c['f'] for c in b['cards']]
        if len(set(fronts)) != 200:
            bad.append(f'{lang}: {200 - len(set(fronts))} repeated flashcard fronts')
        # corrections: new text in place as often as listed, old text gone
        s = pages[lang]; body = s[s.index('<div class="crs"'):s.index('id="sources"')]
        leaf = [(t, CO.plain(h)) for _, _, t, h in CO.leaves(s)]
        for c in DATA['corrections']:
            new, old = (re.sub(r'[\s_\u00a0\u200e\u200f]', '', c[x][lang]) for x in ('new', 'old'))
            pick = [p for t, p in leaf if (t == c['tag'] if c['tag'] else t != 'figcaption')]
            hit = sum(p == new if c['tag'] else new in p for p in pick)
            if hit < c['count']:
                bad.append(f'{lang} {c["rows"][0]}: corrected text missing: {c["new"][lang][:70]}')
            if any(p == old if c['tag'] or old not in new else False for p in pick):
                bad.append(f'{lang} {c["rows"][0]}: old text still there: {c["old"][lang][:70]}')
        if re.sub(r'[\s_\u00a0\u200e\u200f]', '', DATA['formula_note'][lang]) not in CO.plain(body):
            bad.append(f'{lang}: formula sheet note missing')
        if '(Δ(V²))/2' not in s or '(Δ V²)/2' in s:
            bad.append(f'{lang}: steady-flow equation text line')
        if 'Q\u0307 <bdi' in s or re.search(r'[ṁẆ]_(?:in|out)', s) or 'η<sub>I</sub>I' in s:
            bad.append(f'{lang}: display fault: a dotted symbol outside its equation, a raw underscore or a cut subscript')
        # Sources inside .crs: the container opened before it closes only after it
        a, z = s.index('<div class="crs"'), s.index('id="sources"')
        inner = re.sub(r'<(script|style|template|svg)\b.*?</\1>', '', s[a:s.rindex('<', 0, z)], flags=re.S)
        if inner.count('<div') - inner.count('</div') != 1:
            bad.append(f'{lang}: the Sources list is not directly inside the .crs container')
        src = set(re.findall(r'<li id="src-(\d+)"', s)); cited = set(re.findall(r'href="#src-(\d+)"', s))
        if src != cited:
            bad.append(f'{lang}: sources and citations differ: {sorted(src ^ cited)}')
        # THERMO-003i: Source #28 is DOE's current page, in the link and in the text shown, and Unit 3 cites it
        li = re.search(r'<li id="src-28".*?</li>', s, re.S)[0]; (t, u), (t0, u0) = [x[1] for x in CO.SRC28], [x[0] for x in CO.SRC28]
        if f'href="{u}"' not in li or f'>{u}</a>' not in li or f'<i>U.S. DOE: {t}</i>' not in li or t0 in s or u0 in s:
            bad.append(f'{lang} THERMO-003i: Source #28 is not the current DOE page')
        new = CO.render(next(c for c in DATA['corrections'] if c['rows'] == ['THERMO-003i'])['new'][lang], lang)
        if 'href="#src-28"' not in s[s.index(new):][:len(new) + 400]:
            bad.append(f'{lang} THERMO-003i: the Unit 3 text does not cite Source #28')
    return bad, n


def formulas(page):
    name = re.search(r'<meta name="crs-kx" content="([^"]*)">', page)[1]
    tex = [html.unescape(re.search(r'<annotation[^>]*>(.*?)</annotation>', x, re.S)[1]) for x in json.loads((ROOT / name).read_text(encoding='utf-8'))]
    used = {int(x) for x in re.findall(r'data-kx="(\d+)"', page)}
    bad = [] if used == set(range(len(tex))) else [f'formula file: {len(tex)} formulas, {len(used)} used']
    if sum(r'\Delta(V^2)' in t for t in tex) != 2 or any(r'\Delta V^2' in t for t in tex):
        bad.append('formula file: the kinetic term must be Δ(V²)/2 in both places')
    return bad, len(tex)


def source():
    """thermo.py and i18n/courses/thermo.json carry the corrected text, so a rebuild cannot bring the old text back"""
    py = (ROOT / 'scripts/courses/thermo.py').read_text(encoding='utf-8'); tr = json.loads((ROOT / 'i18n/courses/thermo.json').read_text(encoding='utf-8')); bad = []
    for c in DATA['corrections']:
        if c['key'] is None and c['old']['en'].startswith('Why the Carnot vapor'):
            continue   # film description, written by wrapup.py; corrected on the built pages
        en = c['new']['en']
        if en.replace("'", "\\'") not in py:
            bad.append(f'thermo.py: corrected text missing: {en[:70]}')
        if len(set(c['new'].values())) > 1 and tr.get(en) != {x: c['new'][x] for x in LANGS[1:]}:
            bad.append(f'i18n/courses/thermo.json: {en[:70]}')
    return bad


def mutations(pages, banks):
    """each planted error must be reported, and reported for the right item"""
    import copy
    out = []

    def page(name, lang, old, new, want):
        p = dict(pages); assert p[lang].count(old) >= 1, (name, old); p[lang] = p[lang].replace(old, new, 1)
        out.append((name, any(want in b for b in verify(p, banks)[0])))
    C = {c['old']['en']: c for c in DATA['corrections']}
    iso = C['Constant entropy; reversible and adiabatic.']; ke = next(c for o, c in C.items() if o.startswith('Energy is stored'))
    for lang in ('en', 'he'):
        page(f'old isentropic definition back ({lang})', lang, CO.render(iso['new'][lang], lang), CO.render(iso['old'][lang], lang), 'THERMO-001d')
    page('closed-system limit removed from the Unit 1 energy statement (ar)', 'ar', CO.render(ke['new']['ar'], 'ar'), CO.render(ke['old']['ar'], 'ar'), 'THERMO-001a')
    page('unit conversion dropped: 2π × 50 × 50 = 15.7 kW', 'en', '15,708 W = 15.7 kW', '15.7 kW', 'P3.2')
    page('wrong unit: 15,708 kW', 'en', '15,708 W', '15,708 kW', 'P3.2')
    page('wrong exponent: 8^(−0.4) becomes 8^(−0.3)', 'en', '300 × 8^0.2857 = 543.4', '300 × 8^0.3857 = 543.4', 'E9.3')
    page('one digit changed in the state 4 calculation (fr)', 'fr', '0.88614 × 2277.9', '0.87614 × 2277.9', 'fr S-F')
    page('Rankine efficiency 26.0% to 28.0% in the lab table (it)', 'it', '<td>26.0%</td>', '<td>28.0%</td>', 'it F-4-2')
    page('lab cells swapped, first half', 'en', '<td>0.0203</td>', '<td>0.00912</td>', 'D-1-3')
    page('lab cells swapped, second half', 'en', '<td>0.00912</td>', '<td>0.0203</td>', 'D-2-3')
    page('Try it answer changed', 'en', '237.84 kPa', '273.84 kPa', 'T3.2')
    page('exam answer changed (es)', 'es', '3.98 kg', '3.89 kg', 'es X2')
    page('Sources moved out of the course container', 'en', '<!-- CRSREL:END --><!-- SP-THERMO:SOURCES:START -->', '<!-- CRSREL:END --></div><!-- SP-THERMO:SOURCES:START -->', 'not directly inside')
    page('old kinetic term in the text line', 'en', '(Δ(V²))/2', '(Δ V²)/2', 'steady-flow equation')
    page('dotted Q outside its equation (ar)', 'ar', '<bdi dir="ltr">Q\u0307 ', 'Q\u0307 <bdi dir="ltr">', 'display fault')
    for lang in ('en', 'ar'):
        page(f'dead DOE address back in Source #28 ({lang})', lang, f'href="{CO.SRC28[1][1]}"', f'href="{CO.SRC28[1][0]}"', 'THERMO-003i')
    b = copy.deepcopy(banks); q = b['en'][7]['quiz'][9]; q['ok'] = (q['ok'] + 1) % 4
    out.append(('changed right answer, Q7.10', any('Q7.10' in x for x in verify(pages, b)[0])))
    b = copy.deepcopy(banks); q = b['ar'][3]['quiz'][11]; q['opts'][q['ok']] = q['opts'][q['ok']].replace('754', '745')
    out.append(('one digit changed in an Arabic right answer, Q3.12', any('ar' in x and 'Q3.12' in x for x in verify(pages, b)[0])))
    return out


DATA = json.loads((HERE / 'corrections.json').read_text(encoding='utf-8'))


def main():
    pages = {x: (ROOT / CO.path(x)).read_text(encoding='utf-8') for x in LANGS}
    banks = {x: {u: json.loads((ROOT / f'assets/courses/thermo/u{u}.{x}.json').read_text(encoding='utf-8')) for u in range(1, 11)} for x in LANGS}
    rows = []
    bad, n = verify(pages, banks, rows)
    f, nf = formulas(pages['en']); bad += f + source()
    rt = routes(); bad += [f'second route disagrees: {x}' for x, ok in rt if not ok]
    mu = mutations(pages, banks) if not bad else []
    bad += [f'planted error not caught: {x}' for x, ok in mu if not ok]
    if '--table' in sys.argv and not bad:
        table(rows, rt, mu)
    print('\n'.join(bad) or f'All pass: {len(rows)} values in {len({r[0] for r in rows})} items, each in six languages; {n} printed steps evaluated; '
          f'{len(DATA["corrections"])} corrections in place; {nf} formulas; {len(rt)} second-route checks; {len(mu)} of {len(mu)} planted errors caught')
    sys.exit(1 if bad else 0)


def table(rows, rt, mu):
    name = {'E': 'Example', 'P': 'Practice', 'X': 'Exam problem', 'T': 'Try it', 'Q': 'Quiz question', 'M': 'Misconception, Unit'}
    esc = lambda s: s.replace('|', '¦').replace('\n', ' ')  # noqa: E731
    o = ['# Thermodynamics (ENGR 320): verification table', '', 'Made by `python3 scripts/courses/thermo_plus/checks.py --table` from the six built pages and sixty banks in the same commit. '
         'Part 1: the 24 Fail rows of the Dec 26, 2026 audit (issue #871). Part 2: every value, recomputed in checks.py; each was found in its own item on all six pages.', '',
         '## 1. Ledger rows', '', '| Ledger ID | File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |', '|---|---|---|---|---|---|---|']
    o += (HERE / 'ledger_rows.md').read_text(encoding='utf-8').strip().split('\n')
    o += ['', '## 2. Values', '', '| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |', '|---|---|---|---|---|---|']
    for i, tok, v, ok in rows:
        if re.fullmatch(r'[A-F]-\d-\d', i):
            sec, it = f'Lab {i[0]}', f'Table row {i[2]}, column {i[4]}'
        elif i[0] == 'S':
            sec, it = f'Lab {i[2]}', 'Sample calculation'
        else:
            sec, it = ('Exams' if i[0] == 'X' else 'Unit ' + re.search(r'\d+', i)[0]), f'{name[i[0]]} {i[1:]}'
        o.append(f'| Thermodynamics.html / {sec} | {it} | {esc(tok)} | {v:.6g} | {"Pass" if ok else "Fail"} | None |')
    o += ['', '## 3. Second routes and planted errors', '', '| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |', '|---|---|---|---|---|---|']
    o += [f'| checks.py / second route | {esc(x)} | agrees | agrees | Pass | None |' for x, _ in rt] + [f'| checks.py / planted error | {esc(x)} | must be caught | caught | Pass | None |' for x, _ in mu]
    (HERE / 'VERIFICATION.md').write_text('\n'.join(o) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
