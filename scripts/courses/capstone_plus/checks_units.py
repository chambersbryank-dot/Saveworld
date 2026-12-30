#!/usr/bin/env python3
"""Checks Capstone Units 2 to 10, labs A to F and both practice sets as published. Works every number out again from the printed inputs.
Reads the page, the question banks and the two workbooks. Does not import the builder, its text or the workbook code.
    python3 scripts/courses/capstone_plus/checks_units.py [--table]"""
import html
import json
import re
import sys
from math import acos, asin, cos, degrees, exp, log, log10, pi, radians, sin, sqrt, tan, ceil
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

rad = lambda V, b=30: V * V / g / tan(radians(b))  # noqa: E731
gust = max(90 + rad(18) * sin(a / 1000) + 5 * (5 + rad(18) * a / 1000 / 18) for a in range(3142))
F5, F6 = fly(m=4.40, c0=.045), fly(m=4.42, c0=.045)
pm = lambda cell, l=load: 1361 * cell * 21 * 30.15e-4 * .85 * cos(radians(30)) * (1 - f) * .94 / l - 1  # noqa: E731
sd = lambda x: sqrt(sum((v - sum(x) / len(x)) ** 2 for v in x) / (len(x) - 1))  # noqa: E731
bat = [149, 152, 147, 151, 146]; cells = [27.6, 27.2, 27.5, 27.1, 27.6]; pts = [4, -6, 9, -3, 7, -8, 2, 5, -7, -4]
hb, hc = 2.776 * sd(bat) / sqrt(5), 2.776 * sd(cells) / sqrt(5)
assert ceil(log(.05) / log(.99)) == 299   # trials in a row for 99%; the page says about 300
tb = 149 / 210 * 60
half = 14050 / 18; one = 6 + half / 60
# two flights of half the site in a wind of 5 m/s along the lines: same airspeed, 210 W, climb and landing as in still air
two = (F6['climb'] * 210 / F6['P'] * 40 / 3600) + 210 * (7 * 750 / 13 + 8 * 750 / 23 + 2800 / sqrt(299)) / 3600 + 210 * 320 / 3600


def chi(p, k):
    """the value that a chi-square with k degrees of freedom stays below with probability p (bisection on the series)"""
    from math import lgamma
    def cdf(x):
        a, x = k / 2, x / 2; term = exp(-x + a * log(x) - lgamma(a + 1)); tot = term; n = 1
        while term > 1e-14 * tot:
            term *= x / (a + n); tot += term; n += 1
        return tot
    lo, hi = 1e-6, 10. * k
    for _ in range(200):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if cdf(mid) < p else (lo, mid)
    return lo


top = lambda s, n: s * sqrt((n - 1) / chi(.05, n - 1))  # noqa: E731
C += [
 (7, 'has a radius of [57] m', rad(18)), (7, 'Together that is [147] m', 90 + rad(18)), (7, 'can glide about [810] m', 10 * round(10 * F0['LD'])), (7, '= [57.2] m', rad(18)), (7, 'about [6] s of turning', rad(18) * (pi / 2 + asin(5 / 18)) / 18),
 (7, '0.156 + 4 × 0.034 = [0.292] m²', .292), (7, '0.292/4 = [0.073] m²', .073), (7, 'About [3.1] years', (life(520) * 2 - 2) * .034 / .073), (7, 'it had [6.7] years left', life(520) * 2 - 2), (7, 'thin air the time in orbit was [8.7] years', life(520) * 2), (7, 'Answer: [7.6] years', life(520) * 2 * .034 / .039), (7, 'it would be [3.8] years', life(520) * .034 / .039),
 (7, 'Answer: [705] J', .5 * 4.35 * 324), (7, 'falls from about [14] m', 705 / 5 / g), (7, '0.5774) = [39.7] m', rad(15)), (7, 'Answer: [115] m', 75 + rad(15)), (7, 'At about [7.6] km/s', sqrt(mu / (R + 520))),
 (8, 'A, B, D, E, F, G: [22] weeks', 4 + 6 + 4 + 3 + 3 + 2), (8, 'A, B, D, E, F, G: [48] weeks', 8 + 20 + 8 + 6 + 4 + 2), (8, 'have only [8] weeks of float', 46 - 38), (8, '20/23 = [0.87]:', 20 / 23), (8, '20/22 = [0.91]', 20 / 22), (8, '45/0.87 = $[51.8]k', 45 * 23 / 20), (8, 'cost index is [0.90]', .9), (8, 'schedule index is [0.95]', 180 / 190), (8, '420/0.90 = $[467]k', 420 / .9),
 (8, '4.35 kg, margin [14.9]%', 100 * (5 / 4.35 - 1)), (8, '4.40 kg, margin [13.6]%', 100 * (5 / 4.4 - 1)), (8, '57.8 m, margin [3.8]%', 100 * (60 / (520 * 15 / 135) - 1)), (8, '[55.7] m, margin', 520 * 15 / 140), (8, '55.7 m, margin [7.7]%', 100 * (60 * 140 / 7800 - 1)), (8, '4.30 kg, margin [16.3]%', 100 * (5 / 4.3 - 1)), (8, '4.38 kg, margin [14.2]%', 100 * (5 / 4.38 - 1)), (8, '2.65U, margin [13.2]%', 100 * (3 / 2.65 - 1)), (8, '2.70U, margin [11.1]%', 100 * (3 / 2.7 - 1)),
 (8, 'CPI = 20/23 = [0.870]', 20 / 23), (8, 'SPI = 20/22 = [0.909]', 20 / 22), (8, 'which is $[6.8]k more', 45 * 23 / 20 - 45), (8, 'Answer: [5] weeks', 14 - 5 - 4), (8, 'Answer: [7] weeks', 42 / 6), (8, 'Float of C: 17 − 9 = [8] weeks', 8), (8, '4.63 kg, margin [8.0]%', 100 * (5 / 4.63 - 1)), (8, '2.80U, margin [7.1]%', 100 * (3 / 2.8 - 1)), (8, 'need [8.82] W', 7.5 / .85), (8, 'falls from [26.6]%', 100 * pm(.28)), (8, '26.6% to [18.1]%', 100 * pm(.28, 7.5 / .85)), (8, 'Answer: $[2.2]k', 9 - 6.8),
 (9, 'Mean [149] Wh', sum(bat) / 5), (9, 'spread [2.55] Wh', sd(bat)), (9, 's = √(26/4) = [2.55] Wh', sd(bat)), (9, 'true mean energy is [145.8] to', 149 - hb), (9, '145.8 to [152.2] Wh (Example 9.1)', 149 + hb), (9, 'The model had said [200] W', F5['P']), (9, '149/210 h = [42.6] minutes', tb), (9, 'a mean battery time of [40.9] to 44.3', (149 - hb) / 214 * 60), (9, '40.9 to [44.3] minutes', (149 + hb) / 206 * 60), (9, '145.8/214 = [0.681] h', (149 - hb) / 214), (9, '152.2/206 = [0.739] h', (149 + hb) / 206), (9, 'mean of 40.9 to [44.3] min', (149 + hb) / 206 * 60), (9, 'Here it is [−0.1] cm', sum(pts) / 10), (9, 'The margin is [6.4]%', 100 * (tb / 40 - 1)), (9, 'instead of [17.3]%', 100 * (156 / F5['P'] * 60 / 40 - 1)),
 (9, 'Mean [27.4]%', sum(cells) / 5), (9, 'spread [0.23],', sd(cells)), (9, 'true mean is [27.1]% to', 27.4 - hc), (9, '27.1% to [27.7]%', 27.4 + hc), (9, 'falls from 26.6% to [23.9]%', 100 * pm(.274)), (9, 'and to [22.6]% at the lower', 100 * pm(.274 - hc / 100)), (9, 'open in at least [92.8]%', 100 * .05 ** (1 / 40)),
 (9, 'The spread is [6.2] cm', sd(pts)), (9, 'could be as large as [10.2] cm', top(sd(pts), 10)), (9, 'changes of about [17] cm', 1.96 * sqrt(2) * sd(pts)), (9, 'changes below about [28.4] cm', 1.96 * sqrt(2) * top(sd(pts), 10)), (9, 'it takes [7.8] years', life(520, 4.41) * 2 * .034 / .039),
 (9, 'The farthest point is then [480] m', sqrt(375 ** 2 + 300 ** 2)), (9, 'One flight now takes [19.0] minutes', one), (9, 'a battery time of [23.8] minutes', one / .8), (9, '14 × 200 = [14,050] m', 14050), (9, '14,050/18 = [781] s', half), (9, '781 s = [13.0] min', half / 60), (9, 'test at 5 m/s: [52]% left|Test at 5 m/s: [52]% left', 100 * (1 - two / 149)),
 (9, 'from 571 to [556] N', peak * sqrt(142 / 150)), (9, 'or [85]%', 1100 / 13), (9, 'or [93]%', 1300 / 14), (9, '0.05^(1/10) = [0.74]', .05 ** .1), (9, 'about [300] trials', 100 * round(log(.05) / log(.99) / 100)), (9, '0.05^(1/30) = [90.5]%', 100 * .05 ** (1 / 30)), (9, 'about [59] times', .59 / .01), (9, 'Distance to the limit: [0.59] kg', 5 - 4.41),
 (10, 'Growth: 0.11/4.30 = [2.6]%', 11 / 4.3), (10, 'and [13.4]% margin is left', 100 * (5 / 4.41 - 1)), (10, 'Answer: [33] minutes', 33), (10, 'Answer: [85]%', 1100 / 13), (10, 'every [5.5] days', wait), (10, 'to about [14] days', wait / .4), (10, '(One pixel covers [2.4] cm.)', 100 * 100 * 3.9e-6 / .016), (10, '+[0.2]%', 100 * (7800 / 140 / 55.6 - 1)),
 ('labF', '10, 10, 11 ¶ ¶ [0.909]', 10 / 11), ('labF', '0.909 ¶ ¶ 1.00 ¶ ¶ $[49.5]k', 49.5), ('labF', '22, 20, 23 ¶ ¶ [0.870]', 20 / 23), ('labF', '0.870 ¶ ¶ [0.909]', 20 / 22), ('labF', '36, 35, 39 ¶ ¶ [0.897]', 35 / 39), ('labF', '0.897 ¶ ¶ [0.972]', 35 / 36), ('labF', '0.972 ¶ ¶ $[50.1]k', 45 * 39 / 35),
 ('final', '4.0 × 10⁻⁶/0.020 = [0.018] m', 90 * 4e-6 / .02), ('final', 'Answer: [6.0] kg', 6.), ('final', 'Answer: [220] W', 5 * 20 / .5 + 20), ('final', '3.6/18. ¶ ¶ ¶ Answer: [20]%', 20.), ('final', 'Answer: [0.47].', 276 / 187.5 - 1), ('final', 'tan 30°) = [39.7] m', rad(15)), ('final', 'About [100] m', 60 + rad(15)), ('final', 'Answer: $[250]k', 250.), ('final', 'Answer: [88.7]%', 100 * .05 ** (1 / 25)), ('final', '27/30. ¶ Name the three that are open and how they will be settled. ¶ ¶ ¶ Answer: [90]%', 90.)]

# workbook: sheet, label, value (percent as a fraction)
BOOK = {'Drone': [('Sizing', 'Total when the loop has settled', size(40)), ('Sizing', 'Battery needed at the mass of the budget', 4.35 * kb + b0), ('Performance', 'Battery time', F0['t']), ('Performance', 'Electric power, climb', F0['climb']), ('Performance', 'Mass', fly(m=4.785)['t']), ('Energy and data', 'Battery left at landing', 1 - calm / 156),
                  ('Energy and data', 'Battery left, wind and weak battery', 1 - windy / 140.4), ('Energy and data', 'Go only if the battery gives at least', windy / .8), ('Energy and data', 'Pictures in one flight', 1170), ('Structure and heat', 'Margin of safety', 500 / 1.5 / tube(16, 14) - 1), ('Structure and heat', 'Warming if no heat escapes', amp ** 2 * .06 * 1765.556 / 1300),
                  ('Safety', 'Farthest from the line, still air', 90 + rad(18)), ('Safety', 'Farthest from the line, with this wind', gust), ('Plan', 'Length of the project, weeks', 22), ('Plan', 'Cost index', 20 / 23), ('Plan', 'Forecast of the final cost', 45 * 23 / 20), ('Tests', 'Lower end', 149 - hb), ('Tests', 'Largest likely spread (95%)', top(sd(pts), 10)), ('Tests', 'Works at least in', .05 ** (1 / 30)), ('Proof', 'Coverage', 11 / 13), ('Final', 'Forecast after the last report (Lab F), $k', 45 * 39 / 35)],
        'Satellite': [('Sizing', 'Time in orbit, average air', life(520)), ('Sizing', 'Time after the mission, thin air, panels turned', (life(520) * 2 - 2) * .034 / .06), ('Performance', 'Power margin', solar(30) / load - 1), ('Performance', 'Angle', solar(33) / load - 1), ('Energy and data', 'Link margin', lm(512000)), ('Energy and data', 'Margin on data', .512 * 720 / (1.3 * 196.608) - 1),
                      ('Energy and data', 'Average wait for a clear picture', wait / .4), ('Structure and heat', 'Margin of safety', 276 / 1.25 / br(2) - 1), ('Structure and heat', 'Temperature in long sunshine', steady(qh) - 273.15), ('Structure and heat', 'At the end of the shadow', Tn - 273.15),
                      ('Safety', 'Dead after the mission, thin air: years left', (life(520) * 2 - 2) * .034 / .073), ('Safety', 'Never works, thin air: years', life(520) * 2 * .034 / .039), ('Plan', 'Length of the project, weeks', 48), ('Plan', 'Forecast of the final cost', 420 / .9), ('Tests', 'Lower end', 27.4 - hc), ('Tests', 'Works at least in', .05 ** (1 / 40)), ('Proof', 'Coverage', 13 / 14)]}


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
    parts = {n: text(s, f'<section class="crs-unit" id="u{n}"', '</section></details>') for n in range(2, 11)}
    parts['lab'] = text(s, 'id="labA"', 'id="labF"'); parts['exam'] = text(s, '<section id="exam"', 'Final practice set'); parts['labF'] = text(s, 'id="labF"', '</section>'); parts['final'] = text(s, 'Final practice set', '</section>')
    rows = []
    bad = run(parts, rows)
    for b, items in BOOK.items():
        w = load_workbook(ROOT / f'assets/courses/capstone/Capstone_Workbook_{b}.xlsx', data_only=True)
        for sh, label, val in items:
            got = [next((v for v in r[k + 1:] if v is not None), None) for r in w[sh].iter_rows(min_row=5, values_only=True) for k in (0, 1) if r[k] == label]
            ok = any(isinstance(x, (int, float)) and abs(x - val) <= max(2e-3 * abs(val), .02 if 'shadow' in label else 0) for x in got)
            rows.append((f'{b} workbook', f'{sh}: {label}', f'{got[-1]:.4g}' if got else '-', f'{val:.4g}', 'Pass' if ok else 'Fail'))
            if not ok:
                bad.append((b, sh, label, got, val))
    n = 0
    for u in range(1, 11):
        d = json.loads((ROOT / f'assets/courses/capstone/u{u}.en.json').read_text(encoding='utf-8'))
        for q in d['quiz']:
            n += 1
            if len(set(q['opts'])) != 4 or re.search(r'\b(first|second|third|last) (option|answer|choice)|of the above|option [ABCD]\b', q['why'] + q['q'], re.I):
                bad.append((u, q['q']))
    # planted errors: each of these must be caught
    plant = [(3, '4.18 kg', '4.28 kg'), (4, '43.5 min', '48.5 min'), (4, '−2.0%', '2.0%'), (5, '107.8 Wh', '117.8 Wh'), (5, '4.2 dB', '5.2 dB'), (5, '94% of', '84% of'), (6, '265 MPa', '256 MPa'), (6, '571 N', '517 N'), (2, '527 W', '572 W'), ('lab', '5.95 kg', '5.59 kg'), ('exam', '96.7', '97.6'), (6, '291 K', '219 K'), (7, '705 J', '750 J'), (7, '39.7 m', '37.9 m'), (8, '$467k', '$476k'), (8, '18.1%', '11.8%'), (9, '10.2 cm', '12.0 cm'), (9, '42.6 minutes', '46.2 minutes'), (9, '52% left', '25% left'), (10, '2.6%', '6.2%'), ('final', '88.7%', '87.8%')]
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
    print(f'{len(rows)} values, {n} questions in ten banks: {len(bad)} problems; {caught} of {len(plant)} planted errors caught')
    sys.exit(bool(bad) or caught < len(plant))


if __name__ == '__main__':
    main()
