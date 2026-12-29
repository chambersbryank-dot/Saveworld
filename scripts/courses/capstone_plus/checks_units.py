#!/usr/bin/env python3
"""Checks Capstone Units 2 to 6, labs A to E and the midterm set as published. Works every number out again from the printed inputs.
Reads the page, the question banks and the two workbooks. Does not import the builder, its text or the workbook code.
    python3 scripts/courses/capstone_plus/checks_units.py [--table]"""
import html
import json
import re
import sys
from math import acos, asin, cos, degrees, exp, log10, pi, radians, sin, sqrt, tan
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[3]
g, rho, mu, R, SB = 9.80665, 1.225, 398600.4418, 6378.137, 5.670374419e-8


def text(s, a, b):
    x = s[s.index(a):]; x = x[:x.index(b)]
    x = re.sub(r'<(script|style|svg|math|template)\b.*?</\1>', '', x, flags=re.S)
    x = re.sub(r'<sup class="[^"]*ref[^"]*".*?</sup>', '', x, flags=re.S)
    x = re.sub(r'<(?:/?(?:sub|strong|em|bdi|span|a|sup)\b[^>]*)>', '', x)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ¶ ', x)).replace('\u2011', '-').replace('\u00a0', ' '))


def fly(m=4.35, V=18., S=.45, c0=.05, AR=10, e=.8, eta=.5, pa=25., E=156.):
    W = m * g; q = rho * V * V / 2; CL = W / q / S; CD = c0 + CL * CL / (pi * AR * e); D = W * CD / CL; P = D * V / eta + pa
    return dict(W=W, CL=CL, CD=CD, LD=CL / CD, D=D, P=P, t=E / P * 60, climb=(D * V + W * 2.5) / eta + pa)


need = lambda V: (25300 / V / 60 + 6) / .8  # noqa: E731
T = lambda h: 2 * pi * sqrt((R + h) ** 3 / mu) / 60  # noqa: E731
f = asin(R / (R + 520)) / pi
life = lambda h, m=4.30, A=.034: 63822 * m / (6.967e-13 * exp(-(h - 500) / 63.822) * 2.2 * A * sqrt(mu * 1e9 * (R + h) * 1e3)) / 86400 / 365.25  # noqa: E731
F0 = fly()
kb = g * 18 * (40 / 60) / (8 * .5 * 120); b0 = 25 * (40 / 60) / 120
size = lambda t: (.8 + b0 * t / 40) / (1 - .53 - kb * t / 40)  # noqa: E731
r1 = 4.35 * (.53 + kb) + .8 + b0; r2 = r1 * (.53 + kb) + .8 + b0; r3 = r2 * (.53 + kb) + .8 + b0
hover = F0['W'] ** 1.5 / (.5 * sqrt(2 * rho * 4 * pi * .1905 ** 2))
sun = 1361 * .28 * 21 * 30.15e-4; load = 7 / .85
solar = lambda a: sun * .85 * cos(radians(a)) * (1 - f) * .94  # noqa: E731
Ec, Es, Er = F0['climb'] * 40 / 3600, F0['P'] * 25300 / 18 / 3600, F0['P'] * 320 / 3600
tw = 12000 / 13 + 10500 / 23 + 2800 / sqrt(299); calm = Ec + Es + Er; windy = Ec + Er + F0['P'] * tw / 3600
slant = sqrt((R * sin(radians(10))) ** 2 + 2 * R * 520 + 520 ** 2) - R * sin(radians(10)); lam = 299792458 / 2.25e9
loss = lambda d: 20 * log10(4 * pi * d * 1e3 / lam)  # noqa: E731
cn = 0 - 1 + 3 - loss(slant) - 3 + 3 + 228.6; lm = lambda b: cn - 10 * log10(b) - 5  # noqa: E731
wait = 40075 / (1440 / T(520)) / (2 * 520 * tan(radians(25)))
M = 4 * 5 * g / 2 * 4 / (3 * pi) * sqrt(4.5) / 2
tube = lambda o, i, n=4: M * n / 4 * 1000 * o / 2 / (pi / 64 * (o ** 4 - i ** 4))  # noqa: E731
peak = 3 * sqrt(pi / 2 * 150 * 10 * .16) * g; br = lambda t: 6 * peak / 2 * 20 / (60 * t * t)  # noqa: E731
qs = 1361 * .6 * .034; ir = 237 * .8 * .034; qh = qs * 1.3 + ir + load; qc = ir + load; steady = lambda q: (q / (.8 * SB * .156)) ** .25  # noqa: E731
Tn = steady(qh)
for _ in range(int(f * T(520) * 60)):
    Tn += (qc - .8 * SB * .156 * Tn ** 4) / 3870
amp = F0['P'] / 22.2

# (unit, words on the page with the number in [ ], value worked out here)
C = [
 (2, 'hovering takes [527] W', hover), (2, 'then lasts [17] minutes', 156 / (hover + 25) * 60), (2, 'sends [23] Mbit a day', 9600 * 2400 / 1e6), (2, 'Twenty pictures are [197] Mbit', 20 * 640 ** 2 * 24 / 1e6),
 (2, 'counts for more than [36]%', 100 * (8.125 - 5.875) / (8.125 - 5.875 + 4)), (2, '√(750² + 300²) = [808] m', sqrt(750 ** 2 + 300 ** 2)), (2, '√(375² + 300²) = [480] m', sqrt(375 ** 2 + 300 ** 2)), (2, 'A wins, [7.5] to', .3 * 9 + .2 * 5 + .2 * 8 + .2 * 7 + .1 * 8),
 (2, 'A wins, 7.5 to [6.5]', .3 * 6 + .2 * 9 + .2 * 5 + .2 * 7 + .1 * 5), (2, 'Weighted score ¶ ¶ ¶ 1.00 ¶ ¶ ¶ [7.2]', .25 * 6 + .3 * 8 + .2 * 7 + .15 * 8 + .1 * 7), (2, '7.2 ¶ ¶ ¶ [5.7]', .25 * 9 + .3 * 4 + .2 * 5 + .15 * 5 + .1 * 5), (2, '1.225 × [0.456])', 4 * pi * .1905 ** 2),
 (2, 'About [208],000 bit/s', 300e6 / 1440 / 1e3), (2, 'Pictures: 23.04/9.83 = [2.3]', 23.04 / 9.8304), (2, 'the strip is only [36] km wide|The strip is only [36] km wide', 640 * .5 * 15 / .135 / 1e3), (2, '1 − w). ¶ ¶ w = 2.25/[6.25]', 6.25), (2, '2^1.5 = [2.83]', 2 ** 1.5),
 (3, 'needs [0.245] kg of battery', kb), (3, 'avionics need [0.139] kg more', b0), (3, '1 ¶ ¶ 4.350 ¶ ¶ [1.205]', 4.35 * kb + b0), (3, '1.205 ¶ ¶ [4.311]', r1), (3, '[1.196] ¶ ¶ 4.281', r1 * kb + b0), (3, '1.196 ¶ ¶ [4.281]', r2), (3, '1.188 ¶ ¶ [4.257]', r3), (3, 'loop settles at [4.18] kg', size(40)),
 (3, 'Settled ¶ ¶ 4.176 ¶ ¶ [1.163]', size(40) * kb + b0), (3, 'That is a margin of [19.7]%', 100 * (5 / size(40) - 1)), (3, 'The extra [0.09] kg', 1.30 - (4.35 * kb + b0)), (3, 'budget covers it with [7.9]% to spare', 100 * (1.3 / (4.35 * kb + b0) - 1)),
 (3, '500 km ¶ ¶ [55.6] m', 500e3 * 15e-6 / .135), (3, '55.6 m ¶ ¶ [3.2] years', life(500)), (3, '3.2 years ¶ ¶ [1.6] years', life(500) / 2), (3, '1.6 years ¶ ¶ [6.4] years', life(500) * 2), (3, '520 km ¶ ¶ [57.8] m', 520e3 * 15e-6 / .135), (3, '57.8 m ¶ ¶ [4.4] years', life(520)), (3, '4.4 years ¶ ¶ [2.2] years', life(520) / 2),
 (3, '2.2 years ¶ ¶ [8.7] years', life(520) * 2), (3, '550 km ¶ ¶ [61.1] m', 550e3 * 15e-6 / .135), (3, '61.1 m ¶ ¶ [7.0] years', life(550)), (3, '7.0 years ¶ ¶ [3.5] years', life(550) / 2), (3, '3.5 years ¶ ¶ [13.9] years', life(550) * 2), (3, '6.7 years become [3.8] years', (life(520) * 2 - 2) * .034 / .06),
 (3, 'Margin ¶ ¶ ¶ [13.2]%', 100 * (3 / 2.65 - 1)), (3, '57.8 m, margin [3.8]%', 100 * (60 / 57.7778 - 1)), (3, '648 ¶ ¶ [599]', 2e6 / 57.7778 ** 2), (3, '94.6 min ¶ ¶ [95.0] min', T(520)), (3, '5.6 days ¶ ¶ [5.5] days', wait), (3, '/398,600) = [5,702] s', T(520) * 60), (3, 'About [9.9] kg', size(60)),
 (3, 'At about [77] minutes', 40 * .47 / kb), (3, 'About [6.1] years', life(520, 6.0)), (3, 'S-2 fails at once, with [66.7] m', 600e3 * 15e-6 / .135), (3, 'air density of [5.093] × 10', 6.967 * exp(-20 / 63.822)), (3, '√(3.986 × 10¹⁴ × 6.898 × 10⁶) = [5.244] × 10', sqrt(mu * 1e9 * 6898137) / 1e10), (3, ') = [1.374] × 10⁸ s', life(520) * 86400 * 365.25 / 1e8),
 (4, 'takes at least [0.428] m²', 5 * g / (rho / 2 * 144 * 1.3)), (4, 'with a span of [2.12] m', sqrt(4.5)), (4, 'Stall speed: [10.9] m/s', sqrt(2 * 4.35 * g / (rho * .45 * 1.3))), (4, '4.35 kg and [11.7] m/s', sqrt(2 * 5 * g / (rho * .45 * 1.3))), (4, '21 cells with [0.0633] m²', 21 * 30.15e-4), (4, '28% efficiency give [24.1] W', sun),
 (4, 'W = m g ¶ ¶ [42.7] N', F0['W']), (4, '½ρV²S) ¶ ¶ [0.478]', F0['CL']), (4, '(π AR e) ¶ ¶ [0.0591]', F0['CD']), (4, 'CL/CD ¶ ¶ [8.09]', F0['LD']), (4, 'D = W/(L/D) ¶ ¶ [5.28] N', F0['D']), (4, '+ 25 W ¶ ¶ [215] W', F0['P']), (4, 'E = 156 Wh ¶ ¶ [43.5] min', F0['t']), (4, '[37.6]%, or', 100 * f), (4, '37.6%, or [35.7] min', f * T(520)),
 (4, '× 0.85 ¶ ¶ [20.5] W', sun * .85), (4, '× cos 30° ¶ ¶ [17.8] W', sun * .85 * cos(radians(30))), (4, '× (1 − f) ¶ ¶ [11.1] W', solar(30) / .94), (4, '× 0.94 ¶ ¶ [10.4] W', solar(30)), (4, 'The margin is [8.9]%', 100 * (F0['t'] / 40 - 1)), (4, 'upward, it takes [428] W', F0['climb']), (4, 'power board ¶ ¶ [8.24] W', load), (4, 'The margin is [26.6]%', 100 * (solar(30) / load - 1)),
 (4, '15 m/s ¶ ¶ [153] W', fly(V=15)['P']), (4, '153 W ¶ ¶ [61.2] min', fly(V=15)['t']), (4, '61.2 min ¶ ¶ [42.6] min', need(15)), (4, '43.5 min ¶ ¶ [36.8] min', need(18)), (4, '21 m/s ¶ ¶ [305] W', fly(V=21)['P']), (4, '305 W ¶ ¶ [30.7] min', fly(V=21)['t']), (4, '30.7 min ¶ ¶ [32.6] min', need(21)), (4, 'at 5.0 kg, which is [17.5] m/s', 1.5 * sqrt(2 * 5 * g / (rho * .45 * 1.3))),
 (4, '0° ¶ ¶ [12.0] W', solar(0)), (4, '12.0 W ¶ ¶ [46]%', 100 * (solar(0) / load - 1)), (4, '45° ¶ ¶ [8.5] W', solar(45)), (4, '8.5 W ¶ ¶ [3]%', 100 * (solar(45) / load - 1)), (4, '60° ¶ ¶ [6.0] W', solar(60)), (4, '6.0 W ¶ ¶ [−27]%', 100 * (solar(60) / load - 1)),
 (4, 'Usable energy of the battery ¶ ¶ [39.2] min', fly(E=140.4)['t']), (4, '39.2 min ¶ ¶ [−2.0]%', 100 * (fly(E=140.4)['t'] / 40 - 1)), (4, 'motor and propeller ¶ ¶ [39.7] min', fly(eta=.45)['t']), (4, '39.7 min ¶ ¶ [−0.9]%', 100 * (fly(eta=.45)['t'] / 40 - 1)), (4, 'Drag coefficient CD0 ¶ ¶ [40.5] min', fly(c0=.055)['t']), (4, '40.5 min ¶ ¶ [1.3]%', 100 * (fly(c0=.055)['t'] / 40 - 1)),
 (4, 'Mass ¶ ¶ [42.3] min', fly(m=4.785)['t']), (4, '42.3 min ¶ ¶ [5.9]%', 100 * (fly(m=4.785)['t'] / 40 - 1)), (4, 'Avionics power ¶ ¶ [43.0] min', fly(pa=27.5)['t']), (4, '43.0 min ¶ ¶ [7.6]%', 100 * (fly(pa=27.5)['t'] / 40 - 1)), (4, 'Efficiency of the cells ¶ ¶ [13.9]%', 100 * (.9 * solar(30) / load - 1)), (4, 'used by all parts ¶ ¶ [15.1]%', 100 * (solar(30) / load / 1.1 - 1)),
 (4, 'orbit in shadow ¶ ¶ [19.0]%', 100 * (solar(30) * (1 - 1.1 * f) / (1 - f) / load - 1)), (4, 'instead of 30°) ¶ ¶ [22.6]%', 100 * (solar(33) / load - 1)), (4, 'model then gives [47.1] minutes', fly(c0=.045)['t']), (4, 'a margin of [17.7]%', 100 * (fly(c0=.045)['t'] / 40 - 1)), (4, 'from 26.6% to [32.3]%', 100 * (solar(30) / (6.7 / .85) - 1)),
 (4, '[12.4] m/s. That is above', sqrt(2 * 5 * g / (rho * .4 * 1.3))), (4, '140.4/236 = [35.7] min', 140.4 / (F0['D'] * 18 / .45 + 25) * 60), (4, '10.3/0.405 = [25.4]', load * 1.25 / (solar(45) / 21)),
 (5, '428 W ¶ ¶ [4.8] Wh', Ec), (5, '215 W ¶ ¶ [83.9] Wh', Es), (5, '215 W ¶ ¶ [19.1] Wh', Er), (5, '29.4 min ¶ ¶ ¶ ¶ ¶ [107.8] Wh|29.4 min ¶ ¶ ¶ ¶ [107.8] Wh', calm), (5, 'so [31]% is left', 100 * (1 - calm / 156)), (5, 'lines ¶ ¶ [115.9] Wh', windy), (5, '156 Wh ¶ ¶ [26]%', 100 * (1 - windy / 156)), (5, '140.4 Wh ¶ ¶ [17]%', 100 * (1 - windy / 140.4)),
 (5, 'gave at least [145] Wh', windy / .8), (5, 'across it at [17.3] m/s', sqrt(299)), (5, 'That takes [25.7] minutes', tw / 60), (5, 'has to last [39.6] minutes', (tw / 60 + 6) / .8), (5, 'or [4.90] Wh', load * f * T(520) / 60), (5, 'uses [16]% of it', 100 * load * f * T(520) / 60 / 30), (5, 'about [11],000 shadows', 1440 / T(520) * 730.5 / 1e3),
 (5, 'as well ¶ ¶ [6.66] Wh', load * f * T(520) / 60 + 15 * .1 / .85), (5, '6.66 Wh ¶ ¶ [22]%', (load * f * T(520) / 60 + 15 * .1 / .85) / .3), (5, 'in [2.0] hours, or about', (1 - load * f * T(520) / 1800 - .3) * 30 / load), (5, 'covers [97.5] m', 100 * 3.9e-6 / .016 * 4000), (5, 'every [19.5] m', 19.5), (5, 'every [1.08] seconds', 19.5 / 18), (5, 'and [1,170] in all', 78 * 15), (5, 'they fill [14] GB', 1170 * 12 / 1e3),
 (5, 'Twenty pictures are [196.6] Mbit', 20 * 640 ** 2 * 24 / 1e6), (5, 'repeats: [256] Mbit', 1.3 * 196.608), (5, 'bring down [369] Mbit', .512 * 720), (5, 'a margin of [44]%', 100 * (.512 * 720 / (1.3 * 196.608) - 1)), (5, 'lost, [184] Mbit', .512 * 360), (5, 'arrive and [71] Mbit wait', 1.3 * 196.608 - .512 * 360), (5, 'next day has [113] Mbit', .512 * 720 - 1.3 * 196.608),
 (5, '√2) = [7.2] cm', 20 / 1.96 / sqrt(2)), (5, 'horizon, [1,744] km', slant), (5, 'at 2.25 GHz ¶ ¶ [−164.3] dB', -loss(slant)), (5, 'density ¶ ¶ ¶ ¶ [66.3] dBHz|density ¶ ¶ ¶ [66.3] dBHz', cn), (5, '512,000 bit/s ¶ ¶ [−57.1] dB', -10 * log10(512000)), (5, 'Link margin ¶ ¶ ¶ [4.2] dB', lm(512000)), (5, 'only [1.3] dB would', lm(1e6)), (5, '5.5/0.4 = [13.6] days', wait / .4),
 (5, 'Over 30 days, [94]% of', 100 * (1 - .6 ** (30 / wait))), (5, 'would be only [153.8] dB', loss(520)), (5, '= [24.9] cm', 1.96 * sqrt(2) * 9), (5, '10^(6/10) = [3.98]', 10 ** .6), (5, 'Left: 1 − 115.2/156 = [26]%', 100 * (1 - (calm + 15 * 29.4259 / 60) / 156)),
 (6, 'The lift is then [196] N', 20 * g), (6, 'or [98] N for each', 10 * g), (6, 'bending moment is [44.1] N·m', M), (6, 'the stress is [265] MPa', tube(16, 14)), (6, 'push of [19.4] times', peak / 3 / g), (6, 'that, [58.2] times', peak / g), (6, 'or [571] N', peak), (6, 'The stress is [143] MPa', br(2)), (6, '265.3) − 1 = [0.26]', 500 / 1.5 / tube(16, 14) - 1),
 (6, 'Margins: [0.55] against', 276 / 1.25 / br(2) - 1), (6, 'yielding and [0.55] against', 310 / 1.4 / br(2) - 1), (6, '5 times the weight ¶ ¶ [332] MPa', tube(16, 14, 5)), (6, '332 MPa ¶ ¶ [0.01]', 500 / 1.5 / tube(16, 14, 5) - 1), (6, '[356] MPa', tube(14, 12)), (6, '356 MPa ¶ ¶ [−0.06]', 500 / 1.5 / tube(14, 12) - 1), (6, 'save only about [21] grams', pi / 4 * (16 ** 2 - 14 ** 2 - 14 ** 2 + 12 ** 2) * 1.6e-3 * 2121.32),
 (6, 'wing tip is [11] cm', 100 * (10 * g / (sqrt(4.5) / 2)) * (sqrt(4.5) / 2) ** 4 / (8 * 100e9 * pi / 64 * (16 ** 4 - 14 ** 4) * 1e-12)), (6, '3.0 mm ¶ ¶ [63] MPa', br(3)), (6, '63 MPa ¶ ¶ [2.48]', 276 / 1.25 / br(3) - 1), (6, '1.5 mm ¶ ¶ [254] MPa', br(1.5)), (6, '254 MPa ¶ ¶ [−0.13]', 276 / 1.25 / br(1.5) - 1),
 (6, 'battery gives [9.7] A', amp), (6, 'That makes [5.6] W', amp ** 2 * .06), (6, 'warm by [7.6] °C', amp ** 2 * .06 * 1765.56 / 1300), (6, 'it reaches [43] °C', 35 + amp ** 2 * .06 * 1765.56 / 1300), (6, '0.034 m² ¶ ¶ [27.8] W', qs), (6, '(30% of that) ¶ ¶ [8.3] W', .3 * qs), (6, '0.8 × 0.034 m² ¶ ¶ [6.4] W', ir), (6, '[50.8] W', qh), (6, 'settles at [291] K', steady(qh)), (6, '291 K, or [18] °C', steady(qh) - 273.15),
 (6, 'cools by about [17] °C', steady(qh) - Tn), (6, '17 °C, to [1] °C', Tn - 273.15), (6, '77,300/3,870 = [20] °C', (qh - qc) * f * T(520) * 60 / 3870), (6, 'I = π(18⁴ − 16⁴)/64 = [1,936] mm', pi / 64 * (18 ** 4 - 16 ** 4)), (6, '[0.62], for only', 500 / 1.5 / tube(18, 16) - 1), (6, 'gives up to [61] minutes', fly(V=15)['t']), (6, '2^(1/4) = [1.19]', 2 ** .25),
 ('lab', '4.30 ¶ ¶ [16.3]%', 100 * .7 / 4.3), ('lab', '4.35 ¶ ¶ [14.9]%', 100 * .65 / 4.35), ('lab', '4.60 ¶ ¶ [8.7]%', 100 * .4 / 4.6), ('lab', '4.80 ¶ ¶ [4.2]%', 100 * .2 / 4.8), ('lab', '50% ¶ ¶ [6.6]', 2.5 + 8.125 / 2), ('lab', '6.6 ¶ ¶ [7.4]', 4.5 + 5.875 / 2), ('lab', '36% ¶ ¶ [7.0]', .36 * 5 + .64 * 8.125), ('lab', '30 min ¶ ¶ [3.16] kg', size(30)), ('lab', '50 min ¶ ¶ [5.95] kg', size(50)),
 ('lab', '3 ¶ ¶ [553] Mbit', .512 * 1080), ('exam', '(5.0 − 4.5)/4.5. ¶ ¶ ¶ Answer: [11.1]%', 100 * .5 / 4.5), ('exam', '1.2/0.24. ¶ ¶ ¶ Answer: [5.0] kg', 1.2 / .24), ('exam', 'At least [0.44] m²', 4 * g / (rho / 2 * 121 * 1.2)), ('exam', 'Answer: [96.7] minutes', T(600)), ('exam', '(360 − 300)/300. ¶ ¶ ¶ Answer: [20]%', 20.), ('exam', '100/0.80. ¶ ¶ ¶ Answer: [125] Wh', 125.)]

# workbook: sheet, label, value (percent as a fraction)
BOOK = {'Drone': [('Sizing', 'Total when the loop has settled', size(40)), ('Sizing', 'Battery needed at the mass of the budget', 4.35 * kb + b0), ('Performance', 'Battery time', F0['t']), ('Performance', 'Electric power, climb', F0['climb']), ('Performance', 'Mass', fly(m=4.785)['t']), ('Energy and data', 'Battery left at landing', 1 - calm / 156),
                  ('Energy and data', 'Battery left, wind and weak battery', 1 - windy / 140.4), ('Energy and data', 'Go only if the battery gives at least', windy / .8), ('Energy and data', 'Pictures in one flight', 1170), ('Structure and heat', 'Margin of safety', 500 / 1.5 / tube(16, 14) - 1), ('Structure and heat', 'Warming if no heat escapes', amp ** 2 * .06 * 1765.556 / 1300)],
        'Satellite': [('Sizing', 'Time in orbit, average air', life(520)), ('Sizing', 'Time after the mission, thin air, panels turned', (life(520) * 2 - 2) * .034 / .06), ('Performance', 'Power margin', solar(30) / load - 1), ('Performance', 'Angle', solar(33) / load - 1), ('Energy and data', 'Link margin', lm(512000)), ('Energy and data', 'Margin on data', .512 * 720 / (1.3 * 196.608) - 1),
                      ('Energy and data', 'Average wait for a clear picture', wait / .4), ('Structure and heat', 'Margin of safety', 276 / 1.25 / br(2) - 1), ('Structure and heat', 'Temperature in long sunshine', steady(qh) - 273.15), ('Structure and heat', 'At the end of the shadow', Tn - 273.15)]}


def run(parts, rows=None):
    bad = []
    for u, words, val in C:
        hit = None
        for w in words.split('|'):
            a, num, b = re.match(r'(.*)\[(.*?)\](.*)$', w, re.S).groups()
            # any space or cell mark may differ in number between browsers of the markup
            pat = re.sub(r'(?:\\ )?(?:¶(?:\\ )?)+', r'[ ¶]*', re.escape(a)) + r'(−?[\d,]+(?:\.\d+)?)' + re.sub(r'(?:\\ )?(?:¶(?:\\ )?)+', r'[ ¶]*', re.escape(b))
            found = [m[1] for m in re.finditer(pat, parts[u])]
            if num in found:
                hit = num
                break
            hit = hit or (found[0] if found else None)
        if hit is None:
            bad.append((u, words, 'not found')); continue
        x = float(hit.replace(',', '').replace('−', '-')); d = len(hit.split('.')[1]) if '.' in hit else 0
        ok = abs(x - val) <= .5 * 10 ** -d * 1.0001 + 1e-9
        if not ok:
            bad.append((u, words, hit, round(val, d + 2)))
        if rows is not None:
            rows.append((u, words.split('|')[0].replace('[', '').replace(']', '').replace('¶', '').replace('|', '/'), hit, f'{val:,.{d}f}', 'Pass' if ok else 'Fail'))
    return bad


def main():
    s = (ROOT / 'Capstone_Design.html').read_text(encoding='utf-8')
    parts = {n: text(s, f'<section class="crs-unit" id="u{n}"', '</section></details>') for n in range(2, 7)}
    parts['lab'] = text(s, 'id="labA"', 'id="labF"'); parts['exam'] = text(s, '<section id="exam"', 'Final practice set')
    rows = []
    bad = run(parts, rows)
    for b, items in BOOK.items():
        w = load_workbook(ROOT / f'assets/courses/capstone/Capstone_Workbook_{b}.xlsx', data_only=True)
        for sh, label, val in items:
            got = [r[1] for r in w[sh].iter_rows(min_row=5, values_only=True) if r[0] == label]
            ok = any(isinstance(x, (int, float)) and abs(x - val) <= max(2e-3 * abs(val), .02 if 'shadow' in label else 0) for x in got)
            rows.append((f'{b} workbook', f'{sh}: {label}', f'{got[-1]:.4g}' if got else '-', f'{val:.4g}', 'Pass' if ok else 'Fail'))
            if not ok:
                bad.append((b, sh, label, got, val))
    n = 0
    for u in range(1, 7):
        d = json.loads((ROOT / f'assets/courses/capstone/u{u}.en.json').read_text(encoding='utf-8'))
        for q in d['quiz']:
            n += 1
            if len(set(q['opts'])) != 4 or re.search(r'\b(first|second|third|last) (option|answer|choice)|of the above|option [ABCD]\b', q['why'] + q['q'], re.I):
                bad.append((u, q['q']))
    # planted errors: each of these must be caught
    plant = [(3, '4.18 kg', '4.28 kg'), (4, '43.5 min', '48.5 min'), (4, '−2.0%', '2.0%'), (5, '107.8 Wh', '117.8 Wh'), (5, '4.2 dB', '5.2 dB'), (5, '94% of', '84% of'), (6, '265 MPa', '256 MPa'), (6, '571 N', '517 N'), (2, '527 W', '572 W'), ('lab', '5.95 kg', '5.59 kg'), ('exam', '96.7', '97.6'), (6, '291 K', '219 K')]
    caught = 0
    for u, a, b in plant:
        assert a in parts[u], (u, a)
        caught += len(run({**parts, u: parts[u].replace(a, b)})) > len(run(parts))
    if '--table' in sys.argv:
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for u, w, p, v, st in rows:
            print(f'| {"Unit " + str(u) if isinstance(u, int) else u} | {w.strip()} | {p} | {v} | {st} | {"None" if st == "Pass" else "See above"} |')
        return
    for b in bad:
        print('PROBLEM', b)
    print(f'{len(rows)} values, {n} questions in six banks: {len(bad)} problems; {caught} of {len(plant)} planted errors caught')
    sys.exit(bool(bad) or caught < len(plant))


if __name__ == '__main__':
    main()
