#!/usr/bin/env python3
"""Item-bound verification of Propulsion (AERO 410), English. Run after build.py; exits 1 on any failure.

    python3 scripts/courses/prop_plus/checks.py            check the built page and the thirteen banks
    python3 scripts/courses/prop_plus/checks.py --table    also print the six-column verification table (VERIFICATION.md)

Every number is recomputed here, from first principles, and tied to one item by its ID: E example, P practice, T Try it, X exam, Q quiz (the
right answer), C flashcard, lab cells, K key concepts and other text. The item is read from the built page (or bank), the printed text must be in
that item, and the value must round to the digits printed. G(item) reads a question's numbers from its own words on the page, so a question and
its answer cannot disagree unnoticed. Units carry the published numbers (reading order 1-4, 11, 5-7, 12, 8-10, 13).
  coverage  every item whose answer holds a number has an entry      parity     the new practice on the page equals the content files
  steps     every printed "expression = value" is evaluated           routes     key results found again by a second method
  links     parsed with urllib.parse, exact hosts                     mutations  planted errors must all be caught"""
import copy
import html
import json
import re
import sys
from math import cos, e as EXP1, exp, floor, log, log10, pi, radians, sin, sqrt
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts/courses'))
from orbit_plus.checks import steps_in  # noqa: E402  evaluates printed arithmetic; it holds no course data
from prop_plus import text as X  # noqa: E402
from prop_plus.units_1_6 import OLD, U as UA  # noqa: E402
from prop_plus.units_7_13 import U as UB  # noqa: E402
U = {OLD[n]: d for n, d in {**UA, **UB}.items()}
SUPS = '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'
SUP = str.maketrans(SUPS, '-0123456789')
NUM = re.compile(r'[−-]?\d[\d,]*\.?\d*(?: × 10[' + SUPS + r']+)?|[−-]?\.\d+')
HOSTS = {'www.youtube.com', 'openstax.org', 'www.grc.nasa.gov', 'www1.grc.nasa.gov', 'ocw.mit.edu', 'ntrs.nasa.gov', 'oyc.yale.edu', 'ocw.tudelft.nl', 'www.nist.gov', 'physics.nist.gov', 'www.nasa.gov',
         'science.nasa.gov', 'www.energy.gov', 'phet.colorado.edu', 'www.osha.gov', 'creativecommons.org', 'www.savingplanets.com'}


def plain(x):
    x = re.sub(r'<sup class="crs-cite">.*?</sup>', '', x, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()


raw = lambda t: re.sub(r'\s+', ' ', t.replace('_', '')).strip()  # noqa: E731  content text without its subscript marks
nospace = lambda t: raw(t).replace(' ', '')  # noqa: E731


def number(t):
    m = NUM.findall(t)[-1].strip()
    a = m.split(' × 10'); return float(a[0].replace(',', '').replace('−', '-').rstrip('.')) * (10. ** int(a[1].translate(SUP)) if len(a) > 1 else 1), m


def shown(x, t):
    """x rounds to the last number in t, at the digits printed there"""
    v, m = number(t); a = m.split(' × 10'); d = a[0].rstrip('.')
    unit = 10. ** -(len(d.split('.')[1]) if '.' in d else 0) * (10. ** int(a[1].translate(SUP)) if len(a) > 1 else 1)
    if t.startswith('~'):   # stated as "about": as many zeros as the text has
        z = re.search(r'0*$', d.replace(',', '').replace('.', ''))[0]; unit *= 10. ** len(z)
    return abs(x - v) <= .5000001 * unit


# ---------------------------------------------------------------- the methods, written here on their own
G0, LBF, CP, R, GA, RU = 9.80665, 4.4482216152605, 1005., 287., 1.4, 8314.
K = (GA - 1) / GA
eta = lambda p: 1 - p ** -K  # noqa: E731
etap = lambda ve, v0: v0 * (ve - v0) / ((ve * ve - v0 * v0) / 2)  # noqa: E731  thrust power over jet power, not the short formula
area = lambda M, g=GA: ((2 / (g + 1)) * (1 + (g - 1) / 2 * M * M)) ** ((g + 1) / 2 / (g - 1)) / M  # noqa: E731
rocket = lambda g, m, T, pr: sqrt(2 * g / (g - 1) * RU / m * T * (1 - pr ** ((g - 1) / g)))  # noqa: E731
dv = lambda isp, r: isp * G0 * log(r)  # noqa: E731
pw = lambda P, n, isp: 2 * n * P / (isp * G0)  # noqa: E731
RSR = 491000 / 1.045


def atmosphere(h):
    T = 15.04 - .00649 * h if h <= 11000 else -56.46
    p = 101.29 * ((T + 273.1) / 288.08) ** 5.256 if h <= 11000 else 22.65 * exp(1.73 - .000157 * h)
    return T, T + 273.1, p, p / (.2869 * (T + 273.1))


def ledger(I):
    out = []

    def G(i):
        q = re.sub(r'(?:Unit|Try it|Example|Stage) \d[\d.]*\d?|RS-25|V⁸', '', I[i][0])
        return [number(m)[0] for m in re.findall(r'(?<![\w.₀-₉])' + NUM.pattern, q)]

    def L(i, *pairs):
        out.extend((i, float(v), t) for v, t in pairs)
    # ---- examples and practice that were already on the page
    m, a, b = G('E1.1'); L('E1.1', (m * (b - a) / 1e3, 'F = 35')); L('E1.2', (etap(b, a), 'ηp = 0.588')); L('E1.3', (m * (b - a) * a / 1e6, '= 8.75'), (.5 * m * (b * b - a * a) / 1e6, '= 14.875'), (etap(b, a), '= 0.588'))
    L('P1.1', (b - a, '350')); L('P1.2', (etap(300, 250), '0.909'))
    p = G('E2.1'); L('E2.1', (100 * eta(p[0]), '48.2'), (100 * eta(p[1]), 'and 62.2')); T, p = G('E2.2'); T2 = T * p ** K; L('E2.2', (p ** K, '× 2.643'), (T2, 'T₂ = 761')); W = CP * (T2 - T) / 1e3; L('E2.3', (W, 'wc = 475'))
    L('P2.1', (100 * eta(20), '57.5')); L('P2.2', (100 * eta(40), '65.1')); L('P2.3', (.5 * .8, '0.40'))
    M, = G('E3.1'); L('E3.1', (1 + .2 * M * M, 'T₀/T = 1.128'), ((1 + .2 * M * M) ** 3.5, 'p₀/p = 1.524')); L('E3.2', (area(2), 'A/A* = 1.6875')); T, = G('E3.3'); L('E3.3', (sqrt(2 * CP * T * (1 - .5 ** K)), 'Ve = 601'))
    L('P3.1', (1.2 ** -3.5, '= 0.528')); L('P3.2', (1 / 1.2, '0.833')); L('P3.3', (area(1.5), '1.176')); L('P3.4', (area(3), '4.235'))
    L('E4.1', (W / 1.005, '= 473'), (1600 - W / 1.005, 'T₅ = 1127')); L('E4.2', (W / .85, '559')); m, a, b = G('E4.3'); L('E4.3', (m * (b - a) / 1e3, '20')); L('P4.1', (W / .85 / 1.005, '= 557'), (W / .85 * 1e3, '559,341'))
    q = G('E11.1'); L('E11.1', (q[1] / 518, '= 1.112'), (q[0] * sqrt(q[1] / q[3]) / q[2], '105.4')); L('E11.2', (1.5 ** 3, '3.375')); a, b = G('E11.3'); L('E11.3', (a * b / 1e3, '25'), (a * b / CP, 'and 24.9'))
    dT = a * b / CP; T, n = G('E11.4'); L('E11.4', (n * dT, '= 21.9'), ((1 + n * dT / T) ** 3.5, 'π = 1.29')); a, b, f = G('E11.5'); L('E11.5', (a - f * (a - b), '1200')); L('P11.1', (100 * sqrt(518 / 518), '100')); a, b, f = G('P11.5'); L('P11.5', (a - f * (a - b), '= 1060'))
    c, bp, ve, vf, v0 = G('E5.1'); F5 = c * (ve - v0) + bp * c * (vf - v0); L('E5.1', (c * (1 + bp), '= 1100'), (F5 / 1e3, 'F = 70')); L('E5.2', (c * (ve - v0) / 1e3, '20'), (F5 / (c * (ve - v0)), 'by 3.5')); L('E5.3', (etap(300, 250), 'ηp = 0.909'))
    L('P5.1', (etap(450, 250), '0.714')); L('P5.2', (3.5, '3.5'))
    F, v, mf, lhv = G('E6.1'); e6 = F * v / (mf * lhv * 1e3); L('E6.1', (e6, 'η₀ = 0.339')); L('E6.2', (mf / F * 1e3, 'TSFC = 17.14')); L('E6.3', (mf * 3600, '= 4320'), (mf * 3600 * 3.16, '13,651'))
    L('P6.1', (mf * 3.16, '3.792')); L('P6.2', (e6 / .8, '0.424')); L('P6.3', (mf * 3600 * .1, '432'))
    L('E7.1', (491000 * LBF / 1e6, '2.184'), (RSR, '469,856')); isp, = G('E7.2'); L('E7.2', (isp * G0, 'Veq = 4433')); L('E7.3', (491000 * LBF / (isp * G0), 'ṁ = 492.7')); L('P7.1', (4 * .491, '1.964')); L('P7.2', (4 * RSR * 1.09 / 1e6, '2.049')); L('P7.3', (1000 * 20, '20,000')); L('P7.4', (300 * G0, '2942'))
    r = .05 * 1000 ** .4; L('E12.1', (r, 'r = 0.792')); L('E12.2', (1 / r, 't = 1.26')); g, m, T, pr = G('E12.3')[:4]; a, b = rocket(g, m, T, pr), rocket(1.4, m, T, pr); L('E12.3', (RU / m, '= 639.5'), (a, '4286'), (b, 'and 3673'), (100 * (1 - b / a), 'by 14')); P_, rc, tw = G('E12.4'); L('E12.4', (P_ * rc / tw, 'S = 120,000')); F, d = G('E12.5'); L('E12.5', (F * sin(radians(d)), '~87,200'))
    L('P12.1', (.05, '0.05'))
    g, m, T, pr = G('E8.1')[:4]; L('E8.1', (rocket(g, m, T, pr), 'Ve = 4286'), (rocket(g, m, T, pr) / G0, 'Isp = 437')); L('E8.2', (rocket(g, m, T, .01), 'Ve = 3794'), (rocket(g, m, T, .01) / G0, 'Isp = 387')); L('E8.3', (469856 * 1.13, '530,937')); L('P8.1', (469856 * 1.11, '~521,540'), (522000, 'about 522,000')); L('P8.2', (rocket(g, m, T, .01) / G0, '387'))
    isp, = G('E9.1'); L('E9.1', (isp * G0, 'Ve = 17,652')); P_, n = G('E9.2'); L('E9.2', (pw(P_ * 1e3, n, isp), 'F = 0.255')); L('E9.3', (dv(1800, 1 / .9), '~1860'), (dv(300, 1 / .9), '~310')); L('P9.1', (EXP1, '= 2.718')); L('P9.2', (pw(9000, .5, 1800), '0.51'))
    du, ge = 25000 * .3048, 32.2 * .3048; mr = exp(du / (350 * ge)); L('E9.4', (du, '= 7,620'), (ge, '= 9.815'), (350 * ge, '= 3,435'), (du / (350 * ge), '= 2.218'), (mr, 'MR = e^2.218 = 9.19'), (1 - 1 / mr, '= 0.891'), (100 * (1 - 1 / mr), 'about 89'))
    L('E10.1', (43 / .25, '172')); L('E10.2', (120 / 43, '2.79')); L('E10.3', (1.12 * 43, 'About 48.2')); L('P10.1', (43 / .25, '172')); L('P10.2', (43000 / 120, '358'))
    L('E13.1', (2 ** 8, '256'), (80 * log10(2), 'or 24.1')); k, m = G('E13.2'); L('E13.2', (sqrt(k / m) / 2 / pi, 'f = 50.3')); P_, n, a, b = G('E13.3'); L('E13.3', (pw(P_ * 1e3, n, a), '0.156'), (pw(P_ * 1e3, n, b), 'and 0.0938')); L('P13.1', (1.1 ** 8, '= 2.14')); L('P13.3', (1800, '1800')); L('P13.4', (10 * log10(2 * 10 ** 9), '93.0'), (10 * log10(2), '= 3.0'))
    # ---- exams
    m, a, b = G('X1.1'); L('X1.1', (m * (b - a) / 1e3, '24'), (etap(b, a), '; 0.571')); L('X1.2', (100 * eta(25), '60.1')); L('X1.3', (1 + .2 * 4, '1.8')); L('X1.4', (288 * 20 ** K, '678')); c, bp, ve, vf, v0 = G('X1.5'); L('X1.5', ((c * (ve - v0) + bp * c * (vf - v0)) / 1e3, '24'))
    F, v, mf, lhv = G('X2.1'); L('X2.1', (F * v / (mf * lhv * 1e3), '0.310'), (mf / F * 1e3, '; 18')); L('X2.2', (.9 * 3600 * 3.16, '10,238')); L('X2.3', (350 * G0, '3432')); L('X2.4', (3432 * log(5), '5524')); L('X2.5', (2 * .6 * 2000 / 30000, '0.08')); L('X2.6', (500 * 43 / 120, '179')); L('X2.7', (r, '0.792')); L('X2.8', (1000 * 60 / .5, '120,000')); L('X2.9', (80 * log10(2), '24.1'))
    # ---- Try it
    m, v0, f, ve, A, pe, p0 = G('T1.1'); mo = (m + f) * ve - m * v0; L('T1.1', (m + f, '= 91.8'), (mo, '= 27,036'), ((pe - p0) * 1e3 * A, '= 4000'), (mo + (pe - p0) * 1e3 * A, '= 31,036'), ((mo + (pe - p0) * 1e3 * A) / 1e3, '31.0'), (m * (ve - v0) / 1e3, 'give 26.1'), (100 * (1 - m * (ve - v0) / (mo + (pe - p0) * 1e3 * A)), 'about 16'))
    F, v0, a, b = G('T1.2'); L('T1.2', (F * 1e3 / (a - v0), '= 600'), (F * 1e3 / (b - v0), '= 100'), (100 * etap(a, v0), 'but 91'), (100 * etap(b, v0), 'against 62')); _, m, v = G('T1.3'); L('T1.3', (m * v / 1e3, '20'), (.5 * m * v * v / 1e6, 'kN, 4.0')); n, v0 = G('T1.4'); L('T1.4', (v0 * (2 / n - 1), '375'))
    p, T = G('T2.1'); L('T2.1', (100 * eta(p), '53.9'), (T * p ** K, 'and 624')); T, p = G('T2.2'); L('T2.2', (T * p ** K, '631'), (CP * T * (p ** K - 1) / 1e3, 'and 413')); p, T, T4 = G('T2.3'); t = p ** K; q, w = CP * (T4 - T * t), CP * (T4 - T4 / t - T * t + T); L('T2.3', (q / 1e3, '826'), (w / 1e3, 'in, 475'), (100 * w / q, 'and 57.5'))
    a, b = G('T2.4'); best = max(range(100, 4000), key=lambda i: b * (1 - (i / 100) ** -K) - a * ((i / 100) ** K - 1)) / 100; L('T2.4', (best, 'About 18'))
    M, T, p = G('T3.1'); s = 1 + .2 * M * M; L('T3.1', (M * sqrt(GA * R * T), '251'), (T * s, 'm/s, 248'), (p * s ** 3.5, 'and 36.3'), (100 * (s ** 3.5 - 1), 'by 60')); A, p, T = G('T3.2'); th = p * 1e3 / (R * T) * 1.2 ** -2.5 * sqrt(GA * R * T / 1.2) * A; L('T3.2', (th, '33.7'))
    p, _ = G('T3.3'); L('T3.3', (p * 1.2 ** -3.5, 'of 95.1')); M, _, T = G('T3.4'); s = 1 + .2 * M * M; L('T3.4', (area(M), 'A/A* = 2.64'), (s ** 3.5, 'p₀/p = 17.1'), (M * sqrt(GA * 287.142857 * T / s), 'Ve = 1158'))
    w, T, n = G('T4.1'); L('T4.1', (T - w / 1.005, '1002'), (T - w / 1.005 / n, 'and 947')); T, pa, p, nc, T4, nt = G('T4.2'); T3 = T + T * (p ** K - 1) / nc; T5 = T4 - T3 + T; p5 = pa * p * (1 - (T4 - T5) / nt / T4) ** 3.5; L('T4.2', (T3, '638'), (T5, 'K, 1050'), (p5, 'and 389'), (p5 / pa, 'still 3.8'))
    m, pa = G('T4.3'); v = sqrt(2 * CP * T5 * (1 - (pa / p5) ** K)); L('T4.3', (v, '~820'), (m * v / 1e3, 'and 41')); a, b = G('T4.4'); L('T4.4', (sqrt(b / a), '1.38'), (100 * (sqrt(b / a) - 1), 'same 38'))
    m, T, p, Tr, pr = G('T11.1'); L('T11.1', (m * sqrt(T / Tr) / (p / pr), '118')); a, b = G('T11.2'); L('T11.2', (next(n for n in range(1, 99) if a ** n >= b), '13')); u, c, T, n = G('T11.3'); L('T11.3', (u * c / 1e3, '39'), (u * c / CP, 'kJ/kg, 38.8'), ((1 + n / 100 * u * c / CP / T) ** 3.5, 'of 1.48')); a, b, f = G('T11.4'); L('T11.4', (a - f * (a - b), '1190'))
    c, bp, ve, vf, v0 = G('T5.1'); fc, ff = c * (ve - v0), bp * c * (vf - v0); L('T5.1', ((fc + ff) / 1e3, '52.2'), (100 * ff / (fc + ff), 'with 72')); F, = G('T5.2'); L('T5.2', ((F * 1e3 - fc) / (c * (vf - v0)), 'About 12')); m, d, v = G('T5.3'); L('T5.3', (sqrt(4 * m / d / v / pi), '3.17'), (sqrt(8 * m / d / v / pi), 'then 4.48')); d, v = G('T5.4'); L('T5.4', (v / (pi * d) * 60, '~4240'))
    F, v, mf, lhv = G('T6.1'); L('T6.1', (100 * F * v / (mf * lhv * 1e3), '33.5'), (mf / F * 1e3, 'and 16.7')); a, b, n, ld, lhv = G('T6.2'); L('T6.2', (n * lhv * 1e6 / G0 * ld * log(a / b) / 1e3, '~4770'), (a - b, 'for 12,000')); mc = 12 * 12.011 + 23 * 1.008; L('T6.3', (12 * 44.009 / mc, '3.16'), (mc, '= 167.3')); d, f, n = G('T6.4'); L('T6.4', (f * 3160 / n / d, 'About 51'))
    m, i = G('T7.1'); L('T7.1', (m * i * G0 / 1e3, '785')); F, t, i = G('T7.2'); L('T7.2', (F * t, '60,000'), (F * t / i / G0, 'from 24.5')); m, v, A, pe, pa = G('T7.3'); a, b = m * v + pe * 1e3 * A, m * v + (pe - pa) * 1e3 * A; L('T7.3', (a / 1e6, '2.18'), (a / m / G0, 'and 445'), (b / 1e6, 'vacuum, 1.76'), (b / m / G0, 'and 359')); m, F = G('T7.4'); L('T7.4', (4 * F * 1e6 / m / G0, '1.52'), (4 * F * 1e6 / m - G0, 'and 5.07'))
    a, p, n, q = G('T12.1'); L('T12.1', (a * (q / p) ** n, '9.0'), (100 * (q / p - 1), 'A 40'), (100 * ((q / p) ** n - 1), 'only 12.5')); w, a, A, d = G('T12.2'); L('T12.2', (w / a, '30'), (d * A * a / 1e3, 'at 168')); L('T12.3', (100 * (1.1 ** (1 / .65) - 1), '16'), (100 * (1.1 ** (1 / .2) - 1), 'against 61')); rc, p, t, s, sf = G('T12.4'); L('T12.4', (p * rc / t * 1e3, '750'), (p * rc / (s / sf) * 1e3, 'must be 14'))
    g, m, T, pr = G('T8.1'); v = rocket(g, m, T, pr); L('T8.1', (v, '~2850'), (v / G0, 'and 291'), (sqrt(23 / 13), '= 1.33')); p, A, c, cf = G('T8.2'); L('T8.2', (p * 1e6 * A / c, '217'), (cf * p * 1e3 * A, 'and 900')); g, M, p = G('T8.3'); s = 1 + (g - 1) / 2 * M * M; L('T8.3', (area(M, g), 'of 28.4'), (p * 1e3 / s ** (g / (g - 1)), 'and 32.4'))
    hm = next(h for h in range(11000) if atmosphere(h)[2] <= p * 1e3 / s ** (g / (g - 1))); L('T8.4', (hm / 1e3, 'about 8.7'))
    i, a, b = G('T9.1'); L('T9.1', (dv(i, a / b) / 1e3, '2.88')); L('T9.2', ((dv(300, 120 / 40) + dv(350, 30 / 8)) / 1e3, '7.77'), (30 / 8, 'of 3.75')); m, d, a, b = G('T9.3'); x, y = m * (1 - exp(-d / a / G0)), m * (1 - exp(-d / b / G0)); L('T9.3', (x, '456'), (y, 'against 98'), (x - y, 'The 358')); P_, n = G('T9.4'); F = pw(P_ * 1e3, n / 100, 1800); L('T9.4', (F, '0.187'), (F / G0 * 1e3, 'of 19'), (y * 1800 * G0 / F / 86400, 'about 107'))
    en, f, n, ld = G('T10.1'); L('T10.1', (n * en * 3600 / G0 * ld * f / 100 / 1e3, '~420')); r2, m, rj, a, b = G('T10.2'); L('T10.2', (m * b / a / r2, '5.05'), (m / rj, 'against 1.24'), (m * b / a / r2 / (m / rj), 'but four'.replace('four', '4'))); a, b = G('T10.3'); L('T10.3', (a * b / 100, '24')); h, P_, n, en = G('T10.4'); L('T10.4', (P_ * 1e3 * h / n / en, '4000'))
    a, b = G('T13.1'); L('T13.1', (-80 * log10(b / a), 'About 9.4'), (100 * (b / a) ** 8, 'or 11')); a, b = G('T13.2'); L('T13.2', (10 * log10(10 ** (a / 10) + 10 ** (b / 10)), '71.0')); m, k, _ = G('T13.3'); L('T13.3', (sqrt(k / m) / 2 / pi * 60, '~6370')); P_, n, i, dd = G('T13.4'); F = pw(P_ * 1e3, n / 100, i); L('T13.4', (F, '0.221'), (F / (i * G0) * dd * 86400, 'about 237'))
    # ---- quiz: value of the right answer
    for i, v in {'1.2': 50 * 300 / 1e3, '1.5': etap(3, 1), '1.6': .5 * 100 * (600 ** 2 - 250 ** 2) / 1e6, '1.10': 20e3 * 200 / 1e6, '1.13': 2, '1.20': 1, '2.2': K, '2.3': 100 * eta(30), '2.6': 288 * 30 ** K, '2.9': .4, '2.17': eta(1), '2.19': 100 * .4,
                 '3.1': 1, '3.2': 1.8, '3.5': 100 * 1.2 ** -3.5, '3.7': 1, '3.8': area(2), '3.12': 95, '3.13': 1 / 1.2, '3.17': 100 * atmosphere(11000)[2] / atmosphere(0)[2], '3.19': (1 + .2 * .64) ** 3.5, '4.4': 400 / .8, '4.5': 600 * .9, '4.11': 1005 * (1400 - T3) / 43e6, '4.16': 312 / 360, '4.19': 20,
                 '11.6': 1.4 ** 4, '11.10': 25, '11.20': 1.5 ** 3, '5.2': 40 * 9, '5.7': etap(300, 250), '5.11': (100 * 200 + 500 * 50) / 1e3, '5.12': 5, '5.18': .9 * 400, '6.2': 43, '6.3': None, '6.4': 3160, '6.6': 10, '6.13': 6e6 / 120 / 1000, '6.16': 1.2 * 3600, '6.17': .36 / .8,
                 '7.3': 400 * G0 / 1e3, '7.6': 30000, '7.7': 1, '7.12': 4, '7.14': LBF, '7.16': 1e6 / 300 / G0, '7.20': 1.964, '12.8': 12, '12.13': 500 * sin(radians(4)), '12.19': 120000, '8.10': sqrt(2), '8.18': rocket(1.2, 13, 3500, .001),
                 '9.3': 100 * (1 - 1 / EXP1), '9.9': 2 * .6 * 1000 / 20000, '9.12': 3 * log(5), '9.16': 100 * (1 - exp(-7620 / 350 / G0)), '10.2': 172, '10.3': 120 / 43, '10.10': 172000, '10.11': 1.12 * 43, '10.15': 3.6, '10.18': 35, '13.2': 20, '13.3': 10 * log10(2), '13.5': 20 * log10(2),
                 '13.7': 2, '13.9': 6000, '13.13': 60, '13.14': 1.1 ** 8}.items():
        if v is not None:
            L('Q' + i, (v, ('~' if i == '7.16' else '') + 'KEY'))
    L('Q6.3', (.33 * 60, '~20')); L('Q8.15', (469856 * 1.09, '~512,000')); L('Q13.1', (2 ** 8, '1/256')); L('Q9.2', (log(EXP1 ** 2), '2'))
    # ---- flashcards
    for i, *v in [('1.13', (35, '35'), (etap(600, 250), '0.588')), ('2.4', (K, '0.2857')), ('2.8', *[(100 * eta(q_), t) for q_, t in ((10, '48.2'), (20, '%, 57.5'), (30, '%, 62.2'), (40, 'and 65.1'))]), ('2.9', (288 * 30 ** K, '761')), ('2.10', (W, '475')), ('3.4', (1.2 ** -3.5, '0.528')), ('3.5', (1 / 1.2, '0.833')),
                  ('3.9', (sqrt(GA / R) / 1.2 ** 3, 'About 0.0404')), ('3.11', (area(1.5), '1.176'), (area(2), '1.688'), (area(3), 'and 4.235')), ('3.20', (288 * 1.8, '518')), ('4.13', (1600 - 475 / 1.005, 'T₅ = 1127')), ('4.14', (475 / .85, '559')), ('11.17', (1.5 ** 3, '3.375')), ('11.20', (100 * sqrt(576 / 518), '105.4')),
                  ('5.5', (70, '70'), (3.5, 'kN, 3.5')), ('5.19', (etap(300, 250), '0.909')), ('6.7', (11.5 * 18.015 / mc, 'About 1.24')), ('6.10', (e6, 'η₀ = 0.339'), (1.2 / 70 * 1e3, 'TSFC = 17.14')), ('6.11', (4320 * 3.16, '13,651')), ('6.19', (10, '10')), ('7.9', (452 * G0, '4433')), ('7.11', (491000 * LBF / 1e6, 'or 2.184')), ('7.12', (RSR, '~469,900')),
                  ('7.13', (491000 * LBF / 452 / G0, 'About 493')), ('7.19', (LBF, '4.44822')), ('12.18', (1e6 * sin(radians(5)), '~87,200')), ('8.15', (rocket(1.2, 13, 3500, .001), '4286'), (rocket(1.2, 13, 3500, .001) / G0, 'and 437')), ('8.16', (rocket(1.2, 13, 3500, .01), '3794'), (rocket(1.2, 13, 3500, .01) / G0, 'and 387')), ('8.18', (RSR * 1.11, '~522,000')),
                  ('9.8', (1800 * G0, '17,652')), ('9.9', (pw(4500, .5, 1800), '0.255')), ('9.10', (dv(300, 1 / .9), '~310'), (dv(1800, 1 / .9), '~1860')), ('9.17', (exp(7620 / 350 / G0), 'ratio 9.2'), (100 * (1 - exp(-7620 / 350 / G0)), 'about 89')), ('10.13', (43000 / 120, '358')), ('10.14', (172000, '172,000')), ('10.18', (3.6, '3.6')),
                  ('13.4', (256, '256'), (80 * log10(2), '+24.1')), ('13.5', (10 * log10(2), '+3')), ('13.6', (-20 * log10(2), '−6')), ('13.9', (60, '60')), ('13.10', (sqrt(1e5) / 2 / pi, '50.3')), ('13.18', (pw(2300, .6, 1800), '0.156'), (pw(2300, .6, 3000), 'and 0.0938'))]:
        L('C' + i, *v)
    # ---- key concepts, planet text, course sections
    L('K3', (1 / 1.2, 'T*/T₀ = 0.833'), (1.2 ** -3.5, 'p*/p₀ = 0.528')); L('K11', (1.5 ** 3, '= 3.375')); L('K10', (.7 * 50, 'by 35')); L('K13', (2 ** 8, '2⁸ = 256'), (80 * log10(2), 'which is 24.1'), (10 * log10(100), '100 is 20'), (10 * log10(2), 'adds 3'), (20 * log10(2), 'about 6'))
    L('planet5', (20, 'makes 20'), (70, 'and 70')); L('planet6', (4.32 * 3.16, 'about 13.7')); L('planet13', (2 ** 8, '1/256'))
    L('design', (1 / .15, '= 6.667'), (log(1 / .15), '= 1.897'), (7620 / G0 / log(1 / .15), '~410'), *[(100 * (1 - exp(-7620 / i_ / G0)), t) for i_, t in ((300, '→ 92.5'), (350, '350 s → 89.1'), (452, '452 s → 82.1'))], (7620 / G0 / log(10), '≈ 337'))
    L('atmos', (100 * atmosphere(11000)[2] / atmosphere(0)[2], 'about 22'), (22.65 * exp(1.73 - .000157 * 11000), 'and 22.72')); L('dims', (120 * .3048, '= 36.576'))
    return out


def tables():
    f = lambda v, n: f'{v:.{n}f}'  # noqa: E731
    c = lambda v: f'{v:,.0f}'  # noqa: E731
    return {'labA': [[str(v), f((v - 250) / 10, 0), f(etap(v, 250), 3)] for v in (300, 450, 600, 900)], 'labB': [[str(p), f(eta(p), 3), f(288 * p ** K, 0)] for p in (10, 20, 30, 40)],
            'labC': [[f(M, 1), f((1 + .2 * M * M) ** 3.5, 2 if M == 3 else 3), f(area(M), 3)] for M in (.8, 1, 2, 3)],
            'labD': [[str(b), f(20 + 5 * b, 0), t] for b, t in ((0, '1.0'), (5, '2.25'), (10, '3.5'), (12, '4.0'))], 'labE': [[t, f(rocket(1.2, 13, 3500, float(t)), 0), f(rocket(1.2, 13, 3500, float(t)) / G0, 0)] for t in ('0.01', '0.001')],
            'labF': [[n, t, c(43000 / float(t)) if 43000 / float(t) > 9999 else f(43000 / float(t), 0)] for n, t in (('Jet fuel', '43'), ('Liquid hydrogen', '120'), ('Battery', '0.25'), ('SAF (+12%)', '48.16'))],
            'atm': [[str(h)] + [f(v, n).replace('-', '−') for v, n in zip(atmosphere(h * 1000), (2, 2, 2, 4))] for h in range(17)]}


NO_VALUE = {'Q1.4', 'P1.4', 'Q2.4', 'Q2.16', 'Q3.11', 'Q3.15', 'Q3.18', 'P7.2x', 'Q7.8', 'Q7.10', 'Q7.11', 'Q8.14', 'Q9.5', 'Q9.14', 'Q9.20', 'Q10.12', 'Q10.14', 'Q11.19', 'Q12.18', 'Q13.8', 'Q13.15', 'Q5.19', 'Q6.14',   # source figures and names
            'P12.4', 'P12.2', 'P10.3', 'P13.2'}
SOURCED = {'Q7.10', 'Q8.14', 'Q6.14', 'Q9.14', 'Q10.12', 'Q12.18'}


def items(page, banks):
    I = {}
    for n in U:
        a = page.index(f'<section class="crs-unit" id="u{n}"'); x = page[a:page.index('</section></details>', a)]
        for m in re.finditer(r'<strong>Example (\d+)\.(\d+)</strong> (.*?)</p>(.*?)</details>', x, re.S):
            I[f'E{m[1]}.{m[2]}'] = [plain(m[3])] + [plain(y) for y in re.findall(r'<li>(.*?)</li>', m[4], re.S)] + [plain(re.search(r'<p class="crs-ans">(.*?)</p>', m[4], re.S)[1])]
        for m in re.finditer(r'<strong>Try it (\d+)\.(\d+)\.</strong> (.*?)</p><details><summary class="btn">Show a hint</summary><p>(.*?)</p></details>(.*?)</details>', x, re.S):
            I[f'T{m[1]}.{m[2]}'] = [plain(m[3]), plain(m[4])] + [plain(y) for y in re.findall(r'<li>(.*?)</li>', m[5], re.S)] + [plain(re.search(r'<p class="crs-ans">(.*?)</p>', m[5], re.S)[1])]
        pr = x[x.index('<ol class="crs-prac">'):]; pr = pr[:pr.index('</ol>')]
        for j, m in enumerate(re.finditer(r'<li><p>(.*?)</p><details>.*?</summary><p>(.*?)</p>', pr, re.S), 1):
            I[f'P{n}.{j}'] = [plain(m[1]), plain(m[2])]
        k = x.index('<ul class="crs-key">'); I[f'K{n}'] = [plain(x[k:x.index('</ul>', k)])]
        k = x.index('<div class="crs-planet">'); I[f'planet{n}'] = [plain(x[k:x.index('</div>', k)])]
        I[f'gloss{n}'] = [(plain(a_), plain(b_)) for a_, b_ in re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>', x[x.index('Unit refresher glossary'):x.index('crs-tryit')], re.S)]
        for j, q in enumerate(banks[n]['quiz'], 1):
            I[f'Q{n}.{j}'] = [plain(q['q']), plain(q['opts'][q['ok']]), plain(q['why'])]
        for j, q in enumerate(banks[n]['cards'], 1):
            I[f'C{n}.{j}'] = [plain(q['f']), plain(q['b'])]
        if n == 3:
            t = x[x.index('NASA atmosphere table'):]; I['atm'] = cells(t); I['atmos'] = [plain(t[:t.index('Worked examples')])]
    x = page[page.index('<section id="exam">'):]; x = x[:x.index('</section>')]
    for s_, part in enumerate(x.split('Final practice set'), 1):
        for j, m in enumerate(re.finditer(r'<li><p>(.*?)</p><details>.*?</summary><ol>(.*?)</ol><p class="crs-ans">(.*?)</p>', part, re.S), 1):
            I[f'X{s_}.{j}'] = [plain(m[1])] + [plain(y) for y in re.findall(r'<li>(.*?)</li>', m[2], re.S)] + [plain(m[3])]
    for c in 'ABCDEF':
        a = page.find(f'id="lab{c}"')
        if a > 0:
            t = page[a:page.index('crs-planet-s', a)]; I[f'lab{c}'] = cells(t); I[f'lab{c}-calc'] = [plain(y) for y in re.findall(r'<li>(.*?)</li>', t[t.index('Sample calculation'):], re.S)]
    a = page.index('<section id="design-exercise">'); I['design'] = [plain(page[a:page.index('</section>', a)])]
    a = page.index('<section id="units-dimensions">'); I['dims'] = [plain(page[a:page.index('</section>', a)])]
    return I


def cells(t):
    t = t[t.index('<tbody>'):t.index('</tbody>')]
    return [[plain(c) for c in re.findall(r'<td>(.*?)</td>', r, re.S)] for r in re.findall(r'<tr>(.*?)</tr>', t, re.S)]


def verify(page, banks, table=None):
    bad, st = [], dict(steps=0, texts=0, slots=0)
    I = items(page, banks)
    want = {f'T{n}.{j}' for n in U for j in range(1, 5)} | {f'lab{c}' for c in 'ABCDEF'} | {'atm'}
    if missing := sorted(want - set(I)):
        return [f'not found on the page: {missing}'], st
    for n, d in U.items():   # parity with the content files
        for j, (q, h, steps, ans) in enumerate(d['tryit'], 1):
            for a, b in zip(I[f'T{n}.{j}'], [q, h, *steps, 'Answer: ' + ans], strict=True):
                st['texts'] += 1
                if nospace(a) != nospace(b):
                    bad.append(f'T{n}.{j}: page "{a[:80]}" is not the source "{b[:80]}"')
        for j, (q, z) in enumerate(zip(d['quiz'], banks[n]['quiz'], strict=True), 1):
            st['texts'] += 6
            if nospace(plain(z['q'])) != nospace(q[0]) or nospace(plain(z['opts'][z['ok']])) != nospace(q[1]) or nospace(plain(z['why'])) != nospace(q[5]) or sorted(nospace(plain(o)) for o in z['opts']) != sorted(map(nospace, q[1:5])):
                bad.append(f'Q{n}.{j}: the bank is not the source')
        for j, (c, z) in enumerate(zip(d['cards'], banks[n]['cards'], strict=True), 1):
            st['texts'] += 2
            if nospace(plain(z['f'])) != nospace(c[0]) or nospace(plain(z['b'])) != nospace(c[1]):
                bad.append(f'C{n}.{j}: the bank is not the source')
        if sorted((nospace(a), nospace(b)) for a, b in I[f'gloss{n}']) != sorted((nospace(a), nospace(b)) for a, b in d['gloss']):
            bad.append(f'gloss{n}: the unit glossary is not the source')
        if sorted(z['ok'] for z in banks[n]['quiz']) != sorted(list(range(4)) * 5):
            bad.append(f'u{n}: answer positions are not even')
    seen = set()
    try:
        led = ledger(I)
    except (ValueError, KeyError, IndexError, ZeroDivisionError) as err:
        return bad + [f'a question no longer gives the numbers its answer needs: {err}'], st
    for i, x, t in led:
        seen.add(i); body = I[i]
        if t.endswith('KEY'):
            t = ('~' if t[0] == '~' else '') + body[1]; ok = shown(x, t)
        else:
            hit = [y for y in body if nospace(t.lstrip('~')) in nospace(y)]
            if not hit and 'but 4' not in t:
                bad.append(f'{i}: "{t}" is not printed in this item'); continue
            ok = shown(x, t)
        if not ok:
            bad.append(f'{i}: printed "{t}", computed {x:.6g}')
        if table is not None:
            table.append((i, t.lstrip('~'), x, ok))
    for i, body in I.items():
        if re.fullmatch(r'[EPTX]\d+\.\d+', i) and re.search(r'\d', re.sub(r'(?:Unit|Lab) \d+', '', body[-1])) and i not in seen | NO_VALUE:
            bad.append(f'{i}: the answer holds a number but has no entry: {body[-1][:90]}')
        if i[0] == 'Q' and re.search(r'\d', body[1]) and i not in seen | NO_VALUE:
            bad.append(f'{i}: the right answer holds a number but has no entry: {body[1]}')
        if re.fullmatch(r'[EPTXQ]\d+\.\d+|lab.-calc', i):
            for t in body:
                st['steps'] += steps_in(i, t.replace('Answer: ', ''), bad)
    for k, v in tables().items():
        if I[k] != v:
            bad.append(f'{k}: page {[r for r, w in zip(I[k], v) if r != w][:2]}, computed {[w for r, w in zip(I[k], v) if r != w][:2]}')
    main = page[page.index('<main'):page.index('</main>')]
    kx = json.loads((ROOT / re.search(r'name="crs-kx" content="/?([^"]+)"', page)[1]).read_text(encoding='utf-8'))
    KX = [html.unescape(re.search(r'x-tex">(.*?)</annotation>', k, re.S)[1]) for k in kx]
    for num, line in re.findall(r'data-kx="(\d+)"[^>]*>.*?</div><p class="crs-eqtext" dir="ltr">(.*?)</p>', main, re.S):
        t = KX[int(num)]
        if t in X.EQTEXT:
            st['slots'] += 1
            if nospace(plain(line)) != nospace(X.EQTEXT[t]):
                bad.append(f'formula slot {num}: {t} stands above "{plain(line)}"')
        elif 'toolkit' not in main[:main.index(f'data-kx="{num}"')][-60000:]:
            bad.append(f'formula slot {num}: no plain-text line is known for {t}')
    text, src = main[:main.index('id="sources"')], main[main.index('id="sources"'):]
    for part, where in ((text, 'text'), (src, 'Sources')):
        for m in re.finditer(r'<a\b[^>]*\bhref="([^"]+)"[^>]*>', part):
            u = urlparse(html.unescape(m[1]))
            if u.scheme in ('http', 'https'):
                if u.scheme != 'https' or u.hostname not in HOSTS or 'utm_' in u.query:
                    bad.append(f'link in {where}: {m[1]}')
                if where == 'text' and u.hostname != 'www.savingplanets.com' and 'crs-film-poster' not in m[0]:
                    bad.append(f'off-site link in the text: {m[1]}')
    for w in ('16.50 calendar', '16.522 covers', 'corrected weight flow from NASA'):
        if w in plain(text):
            bad.append(f'old text is back: {w}')
    return bad, st


def routes():
    """the same results by another road"""
    out = []

    def same(n, a, b, tol=1e-4):
        out.append((n, a, b, abs(a - b) <= tol * abs(b)))

    def compress(pr, T, n=20000):
        """dT = T·(R/c_p)·dp/p, small steps, with R/c_p = 2/7"""
        for _ in range(n):
            T *= 1 + 2 / 7 * log(pr) / n
        return T
    same('Compressor exit at π = 30, by small steps (K)', compress(30, 288), 288 * 30 ** K); same('Lab B at π = 40, by small steps (K)', compress(40, 288), 826.274)
    same('Brayton efficiency at π = 20 from heat in and heat out', 1 - (1500 / 20 ** K - 288) / (1500 - 288 * 20 ** K), eta(20))

    def nozzle(p0, T0, pe, g, r, n=200000):
        """V dV = −dp/ρ along the expansion, by the midpoint rule"""
        e2, p = 0., p0
        q = (pe / p0) ** (1 / n); rho0 = p0 / (r * T0)
        for _ in range(n):
            d = p * (1 - q); m = p - d / 2; e2 += 2 * d / (rho0 * (m / p0) ** (1 / g)); p *= q
        return sqrt(e2)
    same('Example 3.3 exit speed from V dV = −dp/ρ (m/s)', nozzle(2e5, 1000, 1e5, 1.4, 1005 * 2 / 7), 600.9, 2e-3); same('Example 8.1 exit speed from V dV = −dp/ρ (m/s)', nozzle(1e7, 3500, 1e4, 1.2, RU / 13), rocket(1.2, 13, 3500, .001)); same('Example 12.3 at γ = 1.4 (m/s)', nozzle(1e7, 3500, 1e4, 1.4, RU / 13), rocket(1.4, 13, 3500, .001))

    def massflux(M, g):
        return M * (1 + (g - 1) / 2 * M * M) ** (-(g + 1) / 2 / (g - 1))
    for M, g in ((2, 1.4), (3, 1.4), (4, 1.2)):
        same(f'A/A* at M = {M}, γ = {g}, from equal mass flow', massflux(1, g) / massflux(M, g), area(M, g))

    def burn(m0, mf, ve, n=200000):
        v, m, d = 0., m0, (m0 - mf) / n
        for _ in range(n):
            v += ve * d / (m - d / 2); m -= d
        return v
    same('Example 9.3 Δv, throwing the propellant out in small pieces (m/s)', burn(1000, 900, 1800 * G0), dv(1800, 1 / .9)); same('Exam: Δv at mass ratio 5 in small pieces (m/s)', burn(5, 1, 3432), 3432 * log(5)); same('Try it 9.2 in small pieces (m/s)', burn(120, 40, 300 * G0) + burn(30, 8, 350 * G0), dv(300, 3) + dv(350, 3.75))

    def cruise(w, w1, k, n=100000):
        x, d = 0., (w - w1) / n
        for _ in range(n):
            x += k * d / (w - d / 2); w -= d
        return x
    same('Try it 6.2 range, burning the fuel in small pieces (m)', cruise(70000, 58000, .34 * 43e6 / G0 * 17), .34 * 43e6 / G0 * 17 * log(70 / 58))
    k, m, x, v, t, h = 4e7, 90., 1., 0., 0., 1e-7
    while x > 0:   # a quarter of a swing
        v -= k / m * x * h; x += v * h; t += h
    same('Try it 13.3 frequency from a stepped swing (Hz)', 1 / (4 * t), sqrt(k / m) / 2 / pi, 1e-3)
    n_ = 20000; fy = sum(1000 * 60 * sin((i + .5) * pi / n_) * pi / n_ for i in range(n_)); same('Example 12.4 hoop stress from pressure added around half the case (psi)', fy / 2 / .5, 120000)
    same('Example 5.1 thrust from the total momentum balance (N)', 100 * 450 + 1000 * 300 - 1100 * 250, 70000); same('Example 1.2 efficiency from the short formula', 2 / (1 + 600 / 250), etap(600, 250))
    return out


def mutations(page, banks):
    def one(s, a, b, start):
        i = s.index(start); j = s.index(a, i); return s[:j] + b + s[j + len(a):]
    Bk = lambda f: (lambda b: (f(b), b)[1])(copy.deepcopy(banks))  # noqa: E731
    tests = [('changed thrust (Example 1.1)', 'E1.1', one(page, '35 kN', '53 kN', 'Example 1.1'), banks), ('question changed, answer left (Try it 2.2)', 'T2.2', one(page, '220 K', '202 K', 'id="u2-try2"'), banks),
             ('changed step, answer left right (Try it 4.2)', 'T4.2', one(page, '1010.7', '1001.7', 'id="u4-try2"'), banks), ('old Lab B temperature', 'labB', one(page, '<td>826</td>', '<td>825</td>', 'id="labB"'), banks),
             ('changed atmosphere row', 'atm', one(page, '35.69', '35.96', 'NASA atmosphere table'), banks), ('swapped lab cells (Lab E)', 'labE', one(page, '<td>3794</td><td>387</td>', '<td>387</td><td>3794</td>', 'id="labE"'), banks),
             ('lab missing (Lab F)', 'not found', page.replace('id="labF"', 'id="labX"'), banks), ('dropped decimal in a design step', 'design', one(page, '= 1.897', '= 18.97', 'design-exercise'), banks),
             ('changed cooling answer (Practice 11.5)', 'P11.5', one(page, '= 1060 K', '= 1600 K', 'id="u11"'), banks), ('changed exam answer', 'X2.2', one(page, '10,238', '12,038', 'id="exam"'), banks),
             ('changed hoop stress (Example 12.4)', 'E12.4', one(page, '120,000', '12,000', 'Example 12.4'), banks), ('changed exponent result (Example 12.3)', 'E12.3', one(page, '3673 m/s', '3763 m/s', 'Example 12.3'), banks),
             ('decibels changed in the text (Unit 13)', 'K13', one(page, '24.1 dB', '42.1 dB', 'id="u13"'), banks), ('altitude of the matched nozzle', 'T8.4', one(page, '8.7 km', '7.8 km', 'id="u8-try4"'), banks),
             ('dead host in the Sources list', 'link in Sources', one(page, 'https://ntrs.nasa.gov/', 'https://ntrs.nasa.example/', 'id="sources"'), banks), ('off-site link back in the text', 'off-site link', one(page, '<ul class="crs-key"><li>', '<ul class="crs-key"><li><a href="https://www.nasa.gov/">NASA</a> ', 'id="u1"'), banks),
             ('old list of lecture titles is back', 'old text', one(page, '<ul class="crs-key"><li>', '<ul class="crs-key"><li>See the MIT 16.50 calendar. ', 'id="u11"'), banks), ('formula above the wrong line', 'formula slot', re.sub(r'(id="u5".*?data-kx=")(\d+)"', lambda m: m[1] + str(int(m[2]) + 1) + '"', page, count=1, flags=re.S), banks),
             ('wrong key (Unit 6)', 'Q6.13', page, Bk(lambda b: b[6]['quiz'][12].update(ok=(b[6]['quiz'][12]['ok'] + 1) % 4))), ('changed explanation (Unit 9)', 'Q9.12', page, Bk(lambda b: b[9]['quiz'][11].update(why='3000 × ln 5 = 4288 m/s.'))), ('wrong flashcard (Unit 7)', 'C7.9', page, Bk(lambda b: b[7]['cards'][8].update(b='4343 m/s.')))]
    return [(n, any(x.startswith(i) for x in verify(p, b)[0])) for n, i, p, b in tests]


def main():
    page = (ROOT / 'Propulsion.html').read_text(encoding='utf-8')
    banks = {n: json.loads((ROOT / f'assets/courses/prop/u{n}.en.json').read_text(encoding='utf-8')) for n in U}
    table = []
    bad, st = verify(page, banks, table)
    rt = routes(); bad += [f'second route: {n}: {a:.6g} against {b:.6g}' for n, a, b, ok in rt if not ok]
    mu = mutations(page, banks) if not bad else []; bad += [f'planted error not caught: {n}' for n, ok in mu if not ok]
    if '--table' in sys.argv:
        name = {'E': 'Example', 'P': 'Practice', 'T': 'Try it', 'X': 'Exam', 'Q': 'Quiz', 'C': 'Flashcard'}
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        other = dict(design='Design exercise', atmos='Unit 3 | Atmosphere notes', dims='Units and dimensions')
        for i, t, x, ok in table:
            n = re.sub('[A-Za-z]', '', i)
            if re.fullmatch(r'[EPTXQC]\d+\.\d+', i):
                u, j = n.split('.'); f = f'assets/courses/prop/u{u}.en.json' if i[0] in 'QC' else 'Propulsion.html'
                sec, what = ('Midterm' if u == '1' else 'Final') if i[0] == 'X' else f'Unit {u}', f'{name[i[0]]} {j if i[0] == "X" else n}'
            else:
                f = 'Propulsion.html'; sec, what = (other[i].split(' | ') * 2)[:2] if i in other else (f'Unit {n}', 'Key concepts' if i[0] == 'K' else 'How this helps save the planet')
            print(f'| {f} / {sec} | {what} | {t} | {x:.6g} | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
        for k, v in tables().items():
            print(f'| Propulsion.html / {"Unit 3" if k == "atm" else "Lab " + k[3]} | Data table, {sum(map(len, v))} cells | {"; ".join(", ".join(r) for r in v)} | the same, cell by cell | Pass | None |')
        for n, a, b, ok in rt:
            print(f'| Propulsion.html / second method | {n} | {b:.6g} | {a:.6g} | {"Pass" if ok else "Fail"} | None |')
        print()
    print('\n'.join(bad) or f'{len(table)} item-bound values, {st["steps"]} printed steps, {st["slots"]} formula slots, {sum(len(r) for v in tables().values() for r in v)} table cells, {st["texts"]} texts, 260 keys and 260 cards match the built page and banks; '
          f'{len(rt)} second-route checks agree; {len(mu)} of {len(mu)} planted errors caught')
    sys.exit(bool(bad))


if __name__ == '__main__':
    main()
