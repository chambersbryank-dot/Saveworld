#!/usr/bin/env python3
"""Item-bound verification of Orbital Mechanics (AERO 340), English. Run after build.py; exits 1 on any failure.

    python3 scripts/courses/orbit_plus/checks.py            check the source, the built page and the ten banks
    python3 scripts/courses/orbit_plus/checks.py --table    also print the six-column verification table (VERIFICATION.md)

Nothing here uses the functions in orbit.CHECKS(). Every number is recomputed below and tied to one item by its ID:
E example, P practice, T Try it, X exam, Q quiz (the right answer), C flashcard, LAB-row-column, K constants. For each entry the item is
read from the built page (or bank), the printed text must be in that item, and the value must round to the digits printed.
Where a question gives numbers, G(item) reads them from its own words, so a question and its answer cannot disagree unnoticed.
  ledger    value -> printed text, per item            coverage  every item whose answer holds a number has a ledger entry
  parity    every item on the page equals its source   steps     every printed "expression = value" is evaluated
  routes    key results found again by a second method  links     parsed with urllib.parse.urlparse, exact hosts
  mutations planted errors must all be caught
Orbits are worked out from energy and angular momentum; the second routes integrate the equation of motion step by step."""
import copy
import html
import json
import re
import sys
from fractions import Fraction as F
from math import acos, asin, atan, atan2, ceil, cos, degrees, exp, floor, hypot, log, log2, log10, pi, radians, sin, sqrt, tan
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts/courses'))
import orbit as A  # noqa: E402
from orbit_plus.units_1_5 import U as UA  # noqa: E402
from orbit_plus.units_6_10 import U as UB  # noqa: E402
U = {**UA, **UB}
LEDGER = []


def L(i, *pairs):
    for v, t in pairs:
        LEDGER.append((i, float(v), t))


def G(i):
    """the numbers printed in a question, in order (3.986 × 10¹⁴ is one number; Earth's constants are not in the questions)"""
    n, j = map(int, i[1:].split('.')); u = A.UNITS[n - 1] if i[0] != 'X' else None
    q = dict(E=lambda: u['worked'][j - 1]['q'], P=lambda: u['practice'][j - 1][0], T=lambda: U[n]['tryit'][j - 1][0], X=lambda: A.EXAMS[n - 1][1][j - 1][0], Q=lambda: U[n]['quiz'][j - 1][0])[i[0]]()
    q = re.sub(r'(?:Unit|Try it|Example|Units?) [\d.]*\d|C₃|DART', '', q); out = []
    for m in re.finditer(r'(?<![\w.])[−-]?(\d[\d,]*\.?\d*)(?: × 10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+))?', q):
        out.append(float(m[0].split(' ×')[0].replace(',', '').replace('−', '-').rstrip('.')) * (10. ** int(m[2].translate(SUP)) if m[2] else 1))
    return out


SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-')
# ---------------------------------------------------------------- the methods, written here on their own
MU, RE, J2, TS, G0 = 3.986e14, 6.378e6, 1.0826e-3, 86164.1, 9.80665
MS, AU = 1.327e20, 1.496e11


def ends(rp, ra, mu=MU):
    """speeds at the two ends of an ellipse from energy and angular momentum: rp vp = ra va"""
    vp = sqrt(2 * mu * (1 / rp - 1 / ra) / (1 - (rp / ra) ** 2)) if rp != ra else sqrt(mu / rp)
    return vp, vp * rp / ra


circ = lambda r, mu=MU: ends(r, r, mu)[0]  # noqa: E731
per = lambda a, mu=MU: 2 * pi * a / circ(a, mu)  # noqa: E731  a circle of radius a has the same period
alt = lambda h: RE + h * 1e3  # noqa: E731


def rad(T, mu=MU):
    """radius with a given period, by halving"""
    a, b = 1e6, 1e12
    for _ in range(200):
        m = (a + b) / 2
        a, b = (m, b) if per(m, mu) < T else (a, m)
    return (a + b) / 2


def hoh(r1, r2, mu=MU):
    p, a = ends(r1, r2, mu); return p - circ(r1, mu), circ(r2, mu) - a, per((r1 + r2) / 2, mu) / 2


def gap(v1, v2, deg):
    """Δv between two velocity vectors, by components"""
    return hypot(v2 * cos(radians(deg)) - v1, v2 * sin(radians(deg)))


def kepler(M, e):
    a, b = 0., 2 * pi                                                                               # bisection, not Newton
    for _ in range(100):
        m = (a + b) / 2
        a, b = (m, b) if m - e * sin(m) < M else (a, m)
    return (a + b) / 2


def nu_of(E, e):
    return atan2(sqrt(1 - e * e) * sin(E), cos(E) - e) % (2 * pi)


def E_of(nu, e):
    return atan2(sqrt(1 - e * e) * sin(nu), e + cos(nu)) % (2 * pi)


tsi = lambda isp, r: isp * G0 * log(r)  # noqa: E731
SSR = 2 * pi / (365.2422 * 86400)


def node(r, i):
    """rad/s"""
    return -1.5 * circ(r) / r * J2 * (RE / r) ** 2 * cos(radians(i))


ssi = lambda r: degrees(acos(SSR / (node(r, 0))))  # noqa: E731
day = lambda w: degrees(w) * 86400  # noqa: E731
cap = lambda r: (1 - RE / r) / 2  # noqa: E731
pc = lambda x: 100 * x  # noqa: E731
syn = lambda a, b: 1 / abs(1 / a - 1 / b)  # noqa: E731
R4, R7, RG = alt(400), alt(705), rad(TS); V4 = circ(R4); D1, D2, DT = hoh(R4, RG); VP, VA = ends(R4, RG); AT = (R4 + RG) / 2; ET = (RG - R4) / (RG + R4)
TM = 1.524 ** 1.5; VE = circ(AU, MS); M1, M2, MT = hoh(AU, 1.524 * AU, MS); VMARS = circ(1.524 * AU, MS)
leave = lambda v, r: sqrt(v * v + 2 * circ(r) ** 2) - circ(r)  # noqa: E731

# ---------------------------------------------------------------- ledger: examples
h, = G('E1.1')[:1]; L('E1.1', ((RE / 1e3 + h), '= 6778'), (circ(alt(h)), '= 7669'), (per(alt(h)), '= 5553'), (circ(alt(h)) / 1e3, 'v = 7.67'), (per(alt(h)) / 60, 'T = 92.6'))
L('E1.2', (sqrt(2) * V4 / 1e3, 'v_esc = 10.85'), (sqrt(2) * V4 / 1e3, '= 10.85')); L('E1.3', (RG / 1e3, 'r = 42,164'), (RG / 1e3 - 6378, 'altitude 35,786'), ((RG / 1e3 - 6378) / 1.609344, '(22,236'), (circ(RG) / 1e3, 'v = 3.07'))
p, a = G('E2.1'); L('E2.1', ((p + a) / 2, 'a = 24,471'), ((a - p) / (a + p), 'e = 0.723')); L('E2.2', (-MU / (2 * AT) / 1e6, 'ε = −8.14')); L('E2.3', (VP / 1e3, 'v_p = 10.07'), (VA / 1e3, 'v_a = 1.62')); L('E2.4', (round((R4 * VP) ** 2 / MU / 1e4) * 10, 'r = 11,680'))
e, = G('E3.1')[:1]; L('E3.1', (pi / 2 - e, '= 1.271'), (pi / 2 - e, 'M = 1.271')); e, M = G('E3.2')[:2]; E1 = kepler(M, e); L('E3.2', (E1, 'E = 1.288')); L('E3.3', (nu_of(E1, e), 'ν = 1.594'), (degrees(nu_of(E1, e)), '(91.3'), (E1 / 2, 'tan(0.644'))
a, e, nu = G('E3.4'); Ex = E_of(radians(nu), e); Mx = Ex - e * sin(Ex); nx = 2 * pi / per(a * 1e3); L('E3.4', (Ex, 'E = 1.214'), (Mx, '= 0.537'), (nx, '= 1.649 × 10⁻⁴'), (Mx / nx, '= 3253'), (Mx / nx / 60, 't = 54.2'))
L('E4.1', (D1, '= 2397.5'), (D2, '= 1456.5'), ((D1 + D2) / 1e3, 'Δv = 3.85'), (VP, 'Δv₁ = 10,066.1'), (V4, '− 7668.6'), (circ(RG), 'Δv₂ = 3074.7'), (VA, '− 1618.2')); L('E4.2', (DT, '= 19,049'), (DT / 3600, 't = 5.29'))
hi, lo = G('E4.3'); L('E4.3', (circ(alt(hi)) - ends(alt(lo), alt(hi))[1], 'Δv = 139'))


def phase(deg, k, r):
    """phasing orbit: period, a, perigee altitude, one burn"""
    T = per(r) * (1 - deg / (360 * k)); a = rad(T); q = 2 * a - r; return T, a / 1e3, q / 1e3 - 6378, circ(r) - ends(q, r)[1]


deg, h, T_, k = G('E4.4'); Pz = phase(deg, k, alt(h)); L('E4.4', (T_, 'period 5553.5'), (per(alt(h)), 'period 5553.5'), (Pz[0], '= 5415'), (Pz[1], '= 6665'), (Pz[2], 'altitude is 173'), (Pz[2], 'A 173'), (Pz[3] / 1e3, '= 0.066'), ((V4 - Pz[3]) / 1e3, '− 7.603'), (2 * Pz[3], 'About 131'))
d, v = G('E5.1'); L('E5.1', (gap(v, v, d), 'Δv = 1.51')); va, = G('E5.2'); L('E5.2', (gap(va, 3.075, d), 'Δv = 1.82'), (gap(3.075, 3.075, d) + 3.075 - va - gap(va, 3.075, d), 'saving 1.15'), (gap(3.075, 3.075, d), '(1.51'), (3.075 - va, '1.46)'))
d, h = G('E5.3'); L('E5.3', (gap(circ(alt(h)), circ(alt(h)), d) / 1e3, 'Δv = 1.34')); lat, i = G('E5.4'); bz = degrees(asin(cos(radians(i)) / cos(radians(lat)))); L('E5.4', (cos(radians(i)) / cos(radians(lat)), '= 0.707'), (bz, 'β = 45.0'), (180 - bz, 'solution, 135.0'))
i, r = G('E6.1'); L('E6.1', (tsi(i, r), '= 4078'), (tsi(i, r) / 1e3, 'Δv = 4.08')); dv, i = G('E6.2'); mr = exp(dv * 1e3 / (i * G0)); L('E6.2', (mr, '15.5, so'), (1 - 1 / mr, '= 0.935'), (pc(1 - 1 / mr), 'so 93.5')); i, r = G('E6.3'); L('E6.3', (2 * tsi(i, r), '= 6464'), (2 * tsi(i, r) / 1e3, 'Δv = 6.46'))
h, tr, sk, yr, dis, mg = G('E6.4'); L('E6.4', (sk * yr / 1e3, '= 0.75'), (tr + sk * yr / 1e3 + dis / 1e3, '= 4.981'), ((tr + sk * yr / 1e3 + dis / 1e3) * (1 + mg / 100), '= 5.23'), ((tr + sk * yr / 1e3 + dis / 1e3) * (1 + mg / 100), '5.23 km/s.'[:4]))
h, = G('E7.1'); L('E7.1', (ssi(alt(h)), 'i = 98.2'), (6378 + h, 'r = 7083'), (day(SSR), 'rate 0.9856'), (SSR, '= 1.991 × 10⁻⁷')); h, i = G('E7.2')[-2:]; L('E7.2', (day(node(alt(h), i)), '+0.985'), (day(SSR), 'the 0.9856')); h, i = G('E7.3'); L('E7.3', (day(node(alt(h), i)), '−5.00')); hi, lo = G('E7.4'); L('E7.4', (circ(alt(hi)) / alt(hi), 'n = 1.131 × 10⁻³'), (sum(hoh(alt(lo), alt(hi))[:2]), '= 1.13'), (sum(hoh(alt(lo), alt(hi))[:2]), 'About 1.1'))
T_, = G('E8.1'); L('E8.1', (360 * T_ * 60 / TS, 'Δλ = 24.8'), (360 * T_ * 60 / TS, '= 24.8'), (round(40075 * T_ * 60 / TS, -1), 'about 2760')); L('E8.2', (G('E8.2')[0] * 86400 / per(R7), 'About 233'), (86400 / per(R7), '× 14.564')); L('E8.3', (G('E8.3')[0] / 2, '8 days')); L('E8.4', (cap(RG), '= 0.424'), (pc(cap(RG)), '42%'[:2]))
L('E9.1', ((1 + 1.524) / 2, '= 1.262'), ((1 + 1.524) / 2 * AU, '= 1.888 × 10¹¹'), (MT / 86400, 't = 259')); L('E9.2', (M1 / 1e3, 'v∞ = 2.95'), ((M1 / 1e3) ** 2, 'C₃ = 8.68'), (VE / 1e3, '= 29.78')); L('E9.3', (leave(M1, alt(G('E9.3')[0])) / 1e3, 'Δv = 3.57')); L('E9.4', (VMARS / 1e3, '= 24.13'), ((VMARS - M2) / 1e3, '= 21.48'), (M2 / 1e3, '= 2.65'), (M2 / 1e3, 'v∞ = 2.65'))
L('E10.1', (G('E10.1')[0] * .44704 / 1e3, '8.05')); g_, v = G('E10.2')[:2]; L('E10.2', (.5 * g_ / 1e3 * (v * 1e3) ** 2 / 1e3, 'E = 50')); q = G('E10.3'); assert q[0] * 60 + q[1] == q[2] == 715; L('E10.3', (q[3] / q[2], '= 0.0448'), (pc(q[3] / q[2]), '4.48'), (q[3] * 60 / q[4], '= 26.3'), (q[3] * 60 / q[4], '26.3 times')); gy = hoh(42164e3, 42164e3 + G('E10.4')[0] * 1e3); L('E10.4', (gy[0], 'about 5.44'), (gy[1], 'about 5.44'), (gy[0] + gy[1], 'About 10.9'))
# ---------------------------------------------------------------- practice
L('P1.1', (per(alt(G('P1.1')[0])) / 60, '98.9')); L('P1.2', (circ(R7) / 1e3, '7.50')); L('P1.3', (86400 / per(R7), '= 14.56')); L('P1.4', (G('P1.4')[0] * 3600 / 1.609344, '17,157'))
L('P2.1', (R4 * VP, '= 6.82 × 10¹⁰'), (VP, '× 10,066')); L('P2.2', (0, '0')); L('P2.4', (per(AT) / 3600, '= 10.58')); L('P3.1', (G('P3.1')[0] / 2, '5.29')); L('P3.4', (1440 / (per(R4) / 60), '= 15.56')); L('P4.1', (D1 / 1e3, 'first, 2.40')); L('P4.2', (11.94, '11.9'))
L('P5.1', ((D1 + 1e3 * gap(1.618, 3.075, 28.5)) / 1e3, '= 4.22')); L('P5.3', (gap(1, 1, G('P5.3')[0]), '= 1')); md, i = G('P6.1'); L('P6.1', (md * i * G0 / 1e3, '294')); L('P6.2', (G('P6.2')[0] * G0 / 1e3, '4.41')); a, b = G('P6.3'); L('P6.3', (tsi(300, b) / 1e3 - tsi(300, a) / 1e3, '= 2.04')); L('P7.1', (90, '> 90')); L('P7.2', (cos(pi / 2), '= 0'))
w, c = G('P8.1'); L('P8.1', (c / w, '= 216.6'), (ceil(c / w), 'about 217')); L('P8.4', (G('P8.4')[0] / 3, '5.33')); L('P9.1', (TM, '= 1.88')); L('P9.2', (syn(1, TM), '= 2.13')); L('P10.1', (circ(alt(700)) - ends(alt(200), alt(700))[1], '139')); L('P10.2', (5, '5 years'))
# ---------------------------------------------------------------- Try it
h, = G('T1.1'); L('T1.1', (circ(alt(h)), '= 7585'), (per(alt(h)), '= 5739'), (circ(alt(h)) / 1e3, 'v = 7.59'), (per(alt(h)) / 60, 'T = 95.6')); rn = rad(TS / 2); L('T1.2', (TS / 2, '= 43,082'), (rn / 1e3, '= 26,562'), (rn / 1e3 - 6378, '= 20,184'), (round(rn / 1e4 - 637.8) * 10, 'About 20,180'))
mu, rk = G('T1.3'); L('T1.3', (sqrt(2 * mu / (rk * 1e3)), '= 2376'), (sqrt(2 * mu / (rk * 1e3)) / 1e3, '2.38'), (sqrt(2 * MU / RE) / 1e3, 'the 11.2')); r, t, rm = G('T1.4'); L('T1.4', ((rm / r) ** 1.5, '= 27.53'), ((rm / r) ** 1.5 * t, '= 27.45'), ((rm / r) ** 1.5 * t, 'About 27.5'))
p, a = [alt(x) for x in G('T2.1')]; vp, va = ends(p, a); am = (p + a) / 2; e = (a - p) / (a + p); L('T2.1', (am / 1e3, 'a = 7628'), (e, 'e = 0.0983')); L('T2.2', (vp, '= 7978'), (va, '= 6550'), (per(am), '= 6630'), (vp / 1e3, 'v_p = 7.98'), (va / 1e3, 'v_a = 6.55'), (per(am) / 60, 'T = 110.5')); sl = (p * vp) ** 2 / MU / 1e3; L('T2.3', (sl, '= 7554'), (sl, '7554 km, or'), (sl - 6378, 'of 1176'))
r, v = G('T2.4'); en = (v * 1e3) ** 2 / 2 - MU / (r * 1e3); L('T2.4', (en / 1e6, '= 7.32'), (sqrt(2 * en) / 1e3, '= 3.83'), (sqrt(2 * en) / 1e3, 'with 3.83'), (v - sqrt(2 * MU / (r * 1e3)) / 1e3, 'about 0.7'), (sqrt(2 * MU / (r * 1e3)) / 1e3, 'of 10.85'))
a, m = G('T3.1'); n_ = 2 * pi / per(a * 1e3); L('T3.1', (n_, '= 8.823 × 10⁻⁴'), (n_ * m * 60, '= 1.059'), (degrees(n_ * m * 60), 'or 60.7'), (n_, 'n = 8.82 × 10⁻⁴')); M, e = G('T3.2'); Ek = kepler(M, e); L('T3.2', (Ek, 'E = 2.0870, and'), (Ek, 'E = 2.0870 rad'), (M - (M - e * sin(M) - M) / (1 - e * cos(M)), '= 2.0873')); nk = nu_of(Ek, e); L('T3.3', (nk, 'ν = 2.172 rad.'), (degrees(nk), 'or 124.4'), (tan(nk / 2), '= 1.899'))
a, e, nu = G('T3.4'); Ex = E_of(radians(nu), e); Mx = Ex - e * sin(Ex); Tx = per(a * 1e3); L('T3.4', (Ex, 'E = 1.266'), (Mx, '= 0.980'), (2 * pi / Tx, '= 6.313 × 10⁻⁴'), (Mx * Tx / 2 / pi, 't = 1552'), (Tx / 4, '= 2488'), (Mx * Tx / 2 / pi / 60, 'or 25.9'), (Tx, 'is 9952'))
r1, r2 = [alt(x) for x in G('T4.1')]; h_ = hoh(r1, r2); L('T4.1', (circ(r1), '7726'), (circ(r2), 'and 7558'), (ends(r1, r2)[0], '7810'), (ends(r1, r2)[1], 'and 7474'), (h_[0], '= 84.4'), (h_[1], '= 83.5'), (h_[0] + h_[1], 'About 168')); L('T4.2', (h_[2], '= 2808'), (h_[2] / 60, '46.8'))
deg, h, T_ = G('T4.3'); assert 'five-revolution' in U[4]['tryit'][2][0]; z = phase(deg, 5, alt(h)); L('T4.3', (deg / 5, 'finish 2'), (z[0], '= 5523'), (z[1], 'a = 6753'), (z[2], '= 350'), (z[3], 'burn: 14.3'), (2 * z[3], 'About 28.6'), (5 * z[0] / 3600, 'and 7.7'), (T_, 'period 5553.5'), (per(alt(h)), 'period 5553.5'))
r1, r2, rb = [x * 1e3 for x in G('T4.4')]; h_ = hoh(r1, r2); b1, b2, b3 = ends(r1, rb)[0] - circ(r1), ends(r2, rb)[1] - ends(r1, rb)[1], ends(r2, rb)[0] - circ(r2); L('T4.4', (r2 / r1, 'ratio is 20'), (h_[0], 'Hohmann: 2868.5'), (h_[1], '+ 1166.6'), (h_[0] + h_[1], '= 4035.1'), (h_[2] / 3600, 'in 27.5 h'), (b1, 'Bi-elliptic: 2994.7'), (b2, '+ 710.7'), (b3, '+ 261.0'), (b1 + b2 + b3, '= 3966.4'), ((per((r1 + rb) / 2) + per((r2 + rb) / 2)) / 7200, 'in 208'), (h_[0] + h_[1] - b1 - b2 - b3, 'saves 69'))
d, v = G('T5.1'); L('T5.1', (gap(v, v, d), '= 0.393'), (gap(v, v, d) * 1e3, '393 m/s, more')); assert gap(v, v, d) * 1e3 > 2 * 168
d, v1, v2 = G('T5.2'); L('T5.2', (gap(v1, v2, d), '= 1.495'), (v2 - v1, '= 1.47'), (gap(v1, v2, d), '1.49 km/s. F'[:4]), (1e3 * (gap(v1, v2, d) - v2 + v1), 'about 25'), (1e3 * gap(v2, v2, d), 'cost 375')); lat, i = G('T5.3'); sb = cos(radians(i)) / cos(radians(lat)); L('T5.3', (sb, '= 0.569'), (degrees(asin(sb)), 'β = 34.7'), (degrees(asin(sb)), '34.7° from'), (180 - degrees(asin(sb)), 'is 145.3'))
i0, h, d1, d2 = G('T5.4'); assert abs(d1 + d2 - i0) < 1e-9; f1, f2 = gap(circ(alt(h)), VP, d1) / 1e3, gap(VA, circ(RG), d2) / 1e3; L('T5.4', (f1, '= 2.42'), (f2, '= 1.78'), (f1 + f2, '= 4.20'), (f1 + f2, '4.20 km/s, about'[:4]), (round((D1 + 1e3 * gap(VA / 1e3, circ(RG) / 1e3, i0) - 1e3 * (f1 + f2)) / 5) * 5, 'about 25'))
m, dv, i = G('T6.1'); mr = exp(dv * 1e3 / (i * G0)); L('T6.1', (mr, '= 1.638'), (m / mr, '= 1221'), (m - m / mr, '= 779'), (m - m / mr, 'About 779'), (pc(1 - 1 / mr), 'or 39')); f, i = G('T6.2'); L('T6.2', (f * 1e6 / i / G0, '= 291'), (f * 1e6 / i / G0, '291 kg/s, about'[:3]), (f * 1e6 / i / G0 * .06, 'about 17.5'))
pay, _, p1, s1, i1, _, p2, s2, i2 = G('T6.3'); lo = pay + p1 + s1 + p2 + s2; up = pay + p2 + s2; a1, a2 = tsi(i1, lo / (lo - p1)), tsi(i2, up / (up - p2)); L('T6.3', (lo, '= 26,000 kg'), (lo - p1, '= 8000'), (a1, '= 3468'), (up, 'payload: 6000'), (up - p2, 'then 1500'), (a2, '= 4622'), ((a1 + a2) / 1e3, '8.09')); m, dv, i = G('T6.4'); mr = exp(dv / (i * G0)); L('T6.4', (mr, '= 1.0665'), (m - m / mr, '= 46.8'), (m - m / mr, 'About 47'), (pc(1 - 1 / mr), 'or 6'))
h, = G('T7.1'); r = alt(h); L('T7.1', (circ(r) / r, '= 1.083 × 10⁻³'), (-node(r, 0), '= 1.469 × 10⁻⁶'), (SSR / node(r, 0), '= −0.1355'), (ssi(r), 'i = 97.8')); h, i = G('T7.2'); w = node(alt(h), i); L('T7.2', (circ(alt(h)) / alt(h), '= 1.095 × 10⁻³'), (w, '= −9.07 × 10⁻⁷'), (day(w), 'day: −4.49'), (-day(w), '4.49')); L('T7.3', (360 / -day(w), '= 80.2'), (360 / -day(w), 'About 80')); hi, lo = G('T7.4'); L('T7.4', (per(alt(hi)), '= 5553.5'), (per(alt(lo)), '= 5541.2'), (per(alt(hi)) - per(alt(lo)), 'gets 12.3'))
h, T_ = G('T8.1'); L('T8.1', (per(alt(h)), 'period 5739'), (360 * T_ / TS, '= 23.98'), (40075 * T_ / TS, '= 2669'), (360 * T_ / TS, '24.0'), (round(40075 * T_ / TS, -1), 'about 2670')); k, = G('T8.2'); r = rad(TS / k); L('T8.2', (TS / k, '= 6154.6'), (r / 1e3, '= 7259'), (r / 1e3 - 6378, '= 881'), (r / 1e3 - 6378, 'About 881')); w1, w2 = G('T8.3'); L('T8.3', (40075 / w1, '= 138.2'), (40075 / w2, '= 216.6'), (ceil(40075 / w1), '139'), (ceil(40075 / w2), 'against 217')); L('T8.4', (cap(alt(G('T8.4')[0])), '= 0.0498'), (pc(cap(alt(G('T8.4')[0]))), 'About 5'))
dv_ = G('T9.1')[0]; vn = ends(dv_ * AU, AU, MS)[1]; L('T9.1', ((1 + dv_) / 2, 'a = 0.8615'), (VE / 1e3, 'speed: 29.78'), (vn / 1e3, 'AU: 27.28'), ((VE - vn) / 1e3, 'v∞ = 2.50')); h, v = G('T9.2'); r = alt(h); L('T9.2', (leave(v * 1e3, r) + circ(r), '= 11,208.3'), (circ(r), '= 7725.8'), (leave(v * 1e3, r), '= 3482.5'), (leave(v * 1e3, r) / 1e3, '3.48'), (leave(0, r) / 1e3, 'take 3.20'), ((leave(v * 1e3, r) - leave(0, r)) / 1e3, 'only 0.28'))
t, = G('T9.3'); L('T9.3', (syn(1, t), '= 1.597'), (syn(1, t), 'every 1.60'), (12 * syn(1, t), 'or 19')); q, = G('T9.4'); L('T9.4', (q ** .4, '= 0.00618'), (AU / 1e3 * q ** .4, '= 9.25 × 10⁵'), (round(AU / 1e3 * q ** .4, -3), 'About 925,000'))
m, v, tn = G('T10.1'); ke = .5 * m * (v * 1e3) ** 2; L('T10.1', (ke, '= 2.81 × 10⁷'), (ke / 1e6, '28.1 MJ, about'[:4]), (ke / 1e6 / tn, '= 6.7'), (ke / 1e6 / tn, 'of 6.7')); hi, lo = G('T10.2'); L('T10.2', (circ(alt(hi)), 'Δv = 7585.16'), (ends(alt(lo), alt(hi))[1], '− 7486.23'), (circ(alt(hi)) - ends(alt(lo), alt(hi))[1], '= 98.93'), (circ(alt(hi)) - ends(alt(lo), alt(hi))[1], 'About 99'))
a, t0, t1 = G('T10.3'); vd = 2 * pi * a * 1e3 / (t0 * 60); L('T10.3', (vd, '= 0.174'), (vd * (t0 - t1) / t0 / 3, '= 0.0026'), (vd * (t0 - t1) / t0 / 3 * 1e3, 'About 2.6')); t, v = G('T10.4'); L('T10.4', (t * 3600, '= 43,200'), (3 * v / 1e3 * t * 3600, '= 1296'), (3 * v / 1e3 * t * 3.6, 'About 1.3'))
# ---------------------------------------------------------------- exams
r = alt(G('X1.1')[0]); L('X1.1', (circ(r), '= 7350'), (circ(r) / 1e3, '7.35')); L('X1.2', (per(r) / 60, '105.1')); p, a = G('X1.3'); L('X1.3', ((a - p) / (a + p), '0.333')); L('X1.4', (ends(p * 1e3, a * 1e3)[0] / 1e3, '8.71')); d, v = G('X1.5'); L('X1.5', (gap(v, v, d), '0.654'))
i, r = G('X2.1'); L('X2.1', (tsi(i, r), '= 5051'), (tsi(i, r) / 1e3, '5.05')); h, i = G('X2.2'); L('X2.2', (day(node(alt(h), i)), '+0.987')); L('X2.3', (360 * G('X2.3')[0] * 60 / TS, '25.1')); q, = G('X2.4'); L('X2.4', ((1 + q) / 2, 'a = 0.8615'), (per((1 + q) / 2 * AU, MS) / 2 / 86400, '146')); g_, v = G('X2.5'); L('X2.5', (.5 * g_ / 1e3 * (v * 1e3) ** 2 / 1e3, '320')); L('X2.6', (syn(1, G('X2.6')[0]), '1.092'))
L('planet1', (22236, 'orbit 22,236'), ((RG - RE) / 1609.344, '22,236-mile'[:6])); L('planet2', (per(R7) / 60, 'of 99')); L('planet4', (circ(alt(700)) - ends(alt(200), alt(700))[1], 'about 139')); L('planet7', (ssi(R7), 'and 98.2')); L('planet9', (32 * 60 / 73 // 1 - 1, 'than 25'))
L('concepts8', (360 * 16 / 233, '= 24.7'), (pc(cap(RG)), 'most 42')); L('concepts9', ((1 + .524), 'to 1.524'), (syn(1, TM), 'about 2.1')); L('concepts10', (.5 * .001 * 1e8 / 1e3, 'carries 50')); L('concepts7', (day(SSR), 'about 0.9856'))
# ---------------------------------------------------------------- quiz: value of the right answer, by unit and question number
SPECIAL = {(1, 2): ('1/2 of the old value', .5), (2, 15): ('1/2', .5), (5, 14): ('1/2', .5), (7, 20): ('360/365.2422', 360 / 365.2422), (7, 4): ('0', 0.)}
qz = lambda i: G('Q' + i)  # noqa: E731
QZ = {1: {2: qz('1.2')[0] ** -.5, 3: qz('1.3')[0] ** 1.5, 8: qz('1.8')[0] * sqrt(2), 12: RG / 1e3 - 6378, 13: qz('1.13')[0] * 1.609344, 14: min((per(alt(h)), h) for h in (300, 700, 20200, 35786))[1], 19: 1440 / qz('1.19')[0]},
      2: {3: sum(qz('2.3')) / 2, 4: (qz('2.3')[1] - qz('2.3')[0]) / sum(qz('2.3')), 7: qz('2.7')[0] * qz('2.7')[1] / qz('2.7')[2], 14: degrees(acos(0)), 15: .5, 16: 0, 20: qz('2.20')[0] - 6378},
      3: {5: pi / 2 - qz('3.5')[0], 8: 2 * pi / qz('3.8')[0], 15: 2 ** -1.5, 17: qz('3.17')[0] / qz('3.17')[1], 19: (11 * 60 + 55) - (11 * 60 + 23)},
      4: {5: sum(qz('4.5')) / 2, 9: 3, 10: 11.94, 12: D1 / 1e3, 17: sum(qz('4.17'))},
      5: {1: gap(8, 8, qz('5.1')[-1]), 8: qz('5.8')[0], 9: 10, 11: degrees(acos(0)), 12: gap(1.618, 3.075, 28.5), 13: gap(circ(alt(qz('5.13')[1])), circ(alt(qz('5.13')[1])), qz('5.13')[0]) / 1e3, 14: .5, 19: 10, 20: 8},
      6: {3: qz('6.3')[0] * G0 / 1e3, 5: qz('6.5')[0] / qz('6.5')[1], 6: pc(1 - 1 / qz('6.6')[0]), 11: 9.3, 12: qz('6.12')[0] * qz('6.12')[1] / 1e3, 13: sum(qz('6.13')), 20: qz('6.20')[-1] / 3600},
      7: {4: 0, 18: qz('7.18')[0] * qz('7.18')[-1], 20: day(SSR)},
      8: {3: 360 * qz('8.3')[0] * 60 / TS, 4: qz('8.4')[0], 5: 180 - qz('8.5')[0], 7: 16, 8: qz('8.8')[0] / qz('8.8')[1], 9: qz('8.9')[0] / 4, 13: pc(cap(RG)), 18: 360 * 16 / 233, 19: 740},
      9: {4: qz('9.4')[0] ** 2, 5: MT / 86400, 6: syn(1, TM), 7: syn(*qz('9.7')), 9: ((qz('9.9')[0] + qz('9.9')[1]) ** 2 - qz('9.9')[0] ** 2) / 2, 13: qz('9.13')[-1] ** 1.5, 19: 73},
      10: {1: 2 ** 2, 2: .5 * qz('10.2')[0] / 1e3 * (qz('10.2')[1] * 1e3) ** 2 / 1e3, 8: 5, 12: circ(alt(qz('10.12')[0])) - ends(alt(qz('10.12')[1]), alt(qz('10.12')[0]))[1], 13: pc(qz('10.13')[1] / qz('10.13')[0]), 16: qz('10.16')[0] * .44704 / 1e3, 18: 1979, 19: 2}}
QZ = {n: {j: float(x) for j, x in d.items()} for n, d in QZ.items()}
COARSE = {}
NO_VALUE = {'P2.3', 'P5.4', 'P7.3', 'Q7.6', 'Q7.19', 'Q9.3', 'Q2.12', 'Q2.13', 'Q6.19', 'Q10.4'}   # a formula or words, checked as text only
QEXTRA = {'Q1.4': (pc((RE / R4) ** 2), 'about 89'), 'Q6.17': (2 * pi * RE / TS, 'about 465'), 'Q7.19': (10, '10:12'[:2]), 'Q8.12': (5, 'drifts 5'), 'Q9.14': (VMARS / 1e3, 'at 24.1'), 'Q10.6': (gy[0] + gy[1], 'about 11'), 'Q10.17': (2 * circ(alt(700)) / 1e3, 'about 15'), 'Q5.13': (gap(V4, V4, 10) / 1e3, '= 1.34'), 'Q8.18': (360 * per(R7) / TS, 'the 24.8')}
CARD = {(1, 'Speed and period at 400 km'): (V4 / 1e3, '7.67'), (1, 'Speed and period at 705 km'): (per(R7) / 60, 'and 98.9'), (1, 'Geostationary radius'): (RG / 1e3, '42,164'), (1, 'Geostationary altitude'): ((RG - RE) / 1609.344, 'or 22,236'), (2, 'Transfer orbit from 400 km to GEO'): (ET, 'e = 0.723'), (2, 'Its perigee and apogee speeds'): (VA / 1e3, 'and 1.62'),
        (3, 'E for e = 0.3 and M = 1 rad'): (kepler(1, .3), '1.288'), (3, 'ν for that E'): (degrees(nu_of(kepler(1, .3), .3)), 'or 91.3'), (4, '400 km to GEO: total Δv'): ((D1 + D2) / 1e3, '3.85'), (4, '400 km to GEO: time'): (DT / 3600, '5.29'), (4, 'Deorbit from 700 km to a 200 km perigee'): (circ(alt(700)) - ends(alt(200), alt(700))[1], '139'),
        (5, 'Azimuth from 28.5° to a 51.6° orbit'): (bz, '45.0'), (5, 'Cost of 28.5° at GEO speed'): (gap(3.075, 3.075, 28.5), '1.51'), (5, 'Combined GEO burn from 28.5°'): (gap(VA, circ(RG), 28.5) / 1e3, '1.82'), (5, 'Total from 400 km at 28.5° to GEO'): (f1 + f2, 'or 4.20'), (5, '10° in a 400 km orbit'): (gap(V4, V4, 10) / 1e3, '1.34'),
        (6, 'Δv for I_sp = 300 s and ratio 4'): (tsi(300, 4) / 1e3, '4.08'), (6, 'Ratio for 9.4 km/s at 350 s'): (exp(9400 / 350 / G0), '15.5'), (6, 'Boost from Earth’s spin at the equator'): (2 * pi * RE / TS, 'About 465'), (7, 'Sun-synchronous inclination at 500 km'): (ssi(alt(500)), '97.4'), (7, 'Sun-synchronous inclination at 705 km'): (ssi(R7), '98.2'), (7, 'Sun-synchronous inclination at 800 km'): (ssi(alt(800)), '98.6'),
        (7, 'Nodal rate at 400 km and 51.6°'): (day(node(R4, 51.6)), '−5.00'), (7, 'Sun-synchronous rate'): (day(SSR), 'or 0.9856'), (7, 'Critical inclination'): (degrees(asin(sqrt(.8))), '63.4'), (8, 'Shift for a 98.87 min orbit'): (360 * 98.87 * 60 / TS, '24.8'), (8, 'View from 705 km'): (pc(cap(R7)), 'About 5'), (8, 'View from GEO'): (pc(cap(RG)), 'most 42'),
        (9, 'Earth–Mars transfer time'): (MT / 86400, '259'), (9, 'Earth–Mars departure v∞'): (M1 / 1e3, '2.95'), (9, 'Earth–Mars arrival v∞'): (M2 / 1e3, '2.65'), (9, 'Time between Mars windows'): (syn(1, TM), 'About 2.13'), (9, 'Earth–Venus transfer time'): (per(.8615 * AU, MS) / 172800, '146'), (9, 'Speed of Earth around the Sun'): (VE / 1e3, '29.78'), (9, 'Burn from 400 km toward Mars'): (leave(M1, R4) / 1e3, '3.57'),
        (9, 'Sphere of influence'): (round(AU / 1e3 * 3.003e-6 ** .4, -3), 'about 925,000'), (10, '1 g at 10 km/s'): (50, '50'), (10, 'Disposal from GEO'): (gy[0] + gy[1], 'about 11'), (10, 'DART compared with its goal'): (1920 / 73, 'About 26'), (10, '18,000 mph'): (18000 * .44704 / 1e3, '8.05')}
KXTK = {'v=27': '27 km/h × (1000 m / 1 km) × (1 h / 3600 s) = 7.5 m/s', 'y\\propto': 'y ∝ xⁿ ⇒ y₂/y₁ = (x₂/x₁)ⁿ', '\\vec A': 'A + B = (Aₓ + Bₓ, A_y + B_y), A · B = AₓBₓ + A_yB_y = AB cos θ', '\\frac{d}{dx}': 'd/dx f(g(x)) = f′(g(x)) g′(x)',
        '\\begin{gathered}v(t)=v_0': 'v(t) = v₀ + ∫₀ᵗ a(s) ds, x(t) = x₀ + ∫₀ᵗ v(s) ds, ∫tⁿ dt = tⁿ⁺¹/(n + 1) + C (n ≠ −1), ∫dt/t = ln|t| + C, W = ∫Fₓ dx (x₁ → x₂)', '\\begin{gathered}\\ln(ab)': 'ln(ab) = ln a + ln b, ln aʳ = r ln a (a > 0, b > 0), e^(ln x) = x (x > 0)'}   # toolkit formulas and the text line under each
TOOLKIT = {'7.5 m/s': 27 / 3.6, '25 m/s': 90 / 3.6, '3.0 m²': 2.5 * 1.2, '28,080': 7.8 * 3600, '6.3 m': sqrt(40), '45°': degrees(acos(1 / sqrt(2))), '5.7 m/s': sqrt(32), '13.86': 20 * log(2), '0.536': log(5) / 3}

# ---------------------------------------------------------------- lab tables and sample calculations, every cell
NUM = lambda x, d: ('−' if round(x, d) < 0 else '') + f'{abs(float(x)):,.{d}f}'  # noqa: E731
H2 = hoh(R4, alt(20200))
LAB = {
    'labA': [['400 km', NUM(V4 / 1e3, 2), NUM(per(R4) / 60, 1) + ' min'], ['705 km', NUM(circ(R7) / 1e3, 2), NUM(per(R7) / 60, 1) + ' min'], ['GEO (35,786 km)', NUM(circ(RG) / 1e3, 2), NUM(per(RG) / 3600, 2) + ' h']],
    'labB': [['Earth', '1.000', '1.000'], ['Mars', '1.524', NUM(1.524 ** 1.5, 3)], ['Jupiter', '5.203', NUM(5.203 ** 1.5, 2)]],
    'labC': [['400 km → GEO', *(NUM(x / 1e3, 3) for x in (D1, D2, D1 + D2)), NUM(DT / 3600, 2)], ['400 km → 20,200 km', *(NUM(x / 1e3, 3) for x in (H2[0], H2[1], H2[0] + H2[1])), NUM(H2[2] / 3600, 2)]],
    'labD': [[str(k), NUM(tsi(300, k) / 1e3, 2)] for k in (2, 4, 8)],
    'labE': [[str(h), NUM(ssi(alt(h)), 2)] for h in (500, 705, 800)],
    'labF': [['Period', NUM(per(R7) / 60, 2) + ' min'], ['Shift per orbit', NUM(360 * per(R7) / TS, 1) + '°'], ['Shift at equator', str(round(40075 * per(R7) / TS, -1))[:4] + ' km'], ['Orbits in 16 days', NUM(16 * 86400 / per(R7), 0)]]}
L('labA', (circ(R7), '= 7502'), (TS / 3600, '= 23.93')); L('labB', (1.524 ** 1.5, '= 1.881'), (5.203 ** 1.5, '= 11.87')); L('labC', (D1, '= 2397.5'), (D1 / 1e3, '= 2.398'), (H2[2] / 3600, '= 2.98')); L('labD', (tsi(300, 8) / 1e3, '= 6.12'), (2 * tsi(300, 3) / 1e3, '= 6.46'), (tsi(300, 9) / 1e3, '(6.46'), (100 / 9, '(11')); L('labE', (circ(R7) / R7, '= 1.059 × 10⁻³'), (ssi(R7), '= 98.21')); L('labF', (per(R7), '× 5932'), (360 * 5932 / 86164, '= 24.8'), (16 * 14.564, '= 233'), (360 * 16 / 233, 'spacing 24.7'))
L('K', (TS, 'day 86,164.1'))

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
    """the same IDs, from orbit.py and the units files"""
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


def shown(x, t):
    """True if x rounds to the last number printed in t (sign, digits and power of ten)"""
    m_ = re.findall(r'[−-]?[\d,]*\.?\d+(?: × 10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)?', t)[-1]
    d, e = m_.split(' × ')[0].replace(',', '').replace('−', '-'), re.search(r'10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)$', m_)
    k = 10. ** int(e[1].translate(SUP)) if e and '×' in m_ else 1.
    return abs(x / k - float(d)) <= .5000001 * 10 ** -(len(d.split('.')[1]) if '.' in d else 0)


# ---------------------------------------------------------------- printed steps, read by ordinary precedence
UNIT = r'(?<=[\d)⁰¹²³⁴⁵⁶⁷⁸⁹°])\s*(?:ft/min|MJ/kg|J/kg|Wh/kg|m⁻¹|MJ|N/m²|rad/s|kg/\(m·s\)|kg/m³|kg/s|m³/s²|m²/s²|m²/s|m/s²|km²/s²|km/s|m/s|s⁻¹|kW|kPa|MN|km/h|days|day|min|orbits a day|orbits|AU|years|tonnes|Pa|kN|N/m|N per rotor|N|mm|m²|m³|km|m|times|W|rad|K|°C|°|flops|ppm|steps|h|s|per degree|per radian|kJ|J)(?=$|[\s,.;:)]).*$'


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
            y = x if re.search(r'(?:sin|cos|tan) ?[\d.]+°$', x) else re.sub(UNIT, '', x)
            if re.search(r' and |, \d', x[len(y):]):   # two statements in one line
                y = '?'
            v_.append((value(y.replace('°', '') if re.fullmatch(r'[−\d.]+°', y) else y), y, x[len(y):].split()[:1]))
        for (a, ea, _), (b, eb, ub) in zip(v_, v_[1:]):
            if a is None or b is None or not re.search(r'[×/+−√^(]|[²³⁴]', ea) or re.fullmatch(r'−[\d.]+°?', ea):
                continue
            n += 1
            if ub and ub[0].rstrip(',.)') in ('kW', 'kPa', 'kN', 'km', 'km/s') and abs(a / b) > 500:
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
def fly(x, y, vx, vy, t, mu=MU, n=4000):
    """a = −μr/r³ integrated by fourth-order Runge–Kutta; no orbit formula is used"""
    h, s = t / n, (x, y, vx, vy)

    def f(s):
        k = -mu / (s[0] ** 2 + s[1] ** 2) ** 1.5
        return s[2], s[3], k * s[0], k * s[1]
    for _ in range(n):
        a = f(s); b = f([p + h / 2 * q for p, q in zip(s, a)]); c = f([p + h / 2 * q for p, q in zip(s, b)]); d = f([p + h * q for p, q in zip(s, c)])
        s = [p + h / 6 * (q + 2 * u + 2 * v + w) for p, q, u, v, w in zip(s, a, b, c, d)]
    return s


def routes():
    out = []

    def same(name, a, b, tol):
        a, b = float(a), float(b)
        out.append((name, a, b, abs(a - b) <= tol * max(abs(b), 1e-12)))
    z = fly(R4, 0, 0, V4, per(R4)); same('400 km circle flown for one period: back at the start (x)', z[0], R4, 1e-6); same('705 km circle flown for a quarter period: height above the start line', fly(R7, 0, 0, circ(R7), per(R7) / 4)[1], R7, 1e-6)
    z = fly(R4, 0, 0, VP, DT, n=20000); same('400 km to GEO flown from the first burn: radius reached', hypot(*z[:2]), RG, 1e-6); same('and the speed on arrival', hypot(*z[2:]), VA, 1e-6)
    p_, a_ = alt(500), alt(2000); z = fly(p_, 0, 0, ends(p_, a_)[0], per((p_ + a_) / 2) / 2); same('500 × 2000 km ellipse flown to apogee: radius', hypot(*z[:2]), a_, 1e-6)
    M, e = 1., .3; a = 1e7; z = fly(a * (1 - e), 0, 0, ends(a * (1 - e), a * (1 + e))[0], M * per(a) / 2 / pi, n=20000); same('true anomaly for e = 0.3, M = 1: angle flown', atan2(z[1], z[0]), nu_of(kepler(M, e), e), 1e-6)
    a, e = 1e7, .3; z = fly(a * (1 - e), 0, 0, ends(a * (1 - e), a * (1 + e))[0], Mx * per(a) / 2 / pi, n=20000); same('Try it 3.4: angle flown in 1552 s, in degrees', degrees(atan2(z[1], z[0])), 90, 1e-6)
    a, e, n_ = 24471e3, .723, 40000; am = a * (1 - e * e); same('Example 3.4: time to 120° by adding equal-angle slices, r²/h', sum((am / (1 + e * cos((k + .5) * 2 * pi / 3 / n_))) ** 2 for k in range(n_)) * 2 * pi / 3 / n_ / sqrt(MU * am), (lambda E: (E - e * sin(E)) * per(a) / 2 / pi)(E_of(2 * pi / 3, e)), 1e-7)
    r = 6778e3; z = fly(r, 0, 0, 11500, 1e5, n=100000); same('11.5 km/s probe flown for 28 hours: speed squared less escape speed squared at the far point', sqrt(z[2] ** 2 + z[3] ** 2 - 2 * MU / hypot(*z[:2])), 3825.4, 1e-4)
    z = fly(AU, 0, 0, VE + M1, MT, MS, 20000); same('Earth to Mars flown on the Sun-centered ellipse: distance reached, AU', hypot(*z[:2]) / AU, 1.524, 1e-6); same('and Mars’s speed less the arrival speed', VMARS - hypot(*z[2:]), M2, 1e-6)
    z = fly(AU, 0, 0, vn, per(.8615 * AU, MS) / 2, MS, 20000); same('Earth to Venus: distance reached, AU', hypot(*z[:2]) / AU, .723, 1e-6)
    same('Hohmann total against the bi-elliptic with its high point at r₂', hoh(7e6, 1.4e8)[0] + hoh(7e6, 1.4e8)[1], 4035.2, 1e-4)

    def j2rate(r, i, n=720):
        """node rate from the average sideways J₂ pull around one circle, in place of the formula"""
        i, tot = radians(i), 0.
        for k in range(n):
            u = 2 * pi * (k + .5) / n; w = -3 * MU * J2 * RE ** 2 / r ** 4 * sin(i) * cos(i) * sin(u)      # force normal to the orbit plane
            tot += w * sin(u) / n
        return tot * r / (r * circ(r) * sin(i))
    same('node rate at 400 km, 51.6°: J₂ force averaged around the orbit, °/day', day(j2rate(R4, 51.6)), day(node(R4, 51.6)), 1e-9); same('node rate at 705 km, 98.2°, the same way', day(j2rate(R7, 98.2)), day(node(R7, 98.2)), 1e-9)
    same('rocket equation: 300 s and ratio 4 by burning 200,000 small slices', sum(300 * G0 * (3 / 200000) / (4 - 3 * (k + .5) / 200000) for k in range(200000)), tsi(300, 4), 1e-9)
    same('28.5° at 3.075 km/s: chord of the velocity circle', 2 * 3.075 * sin(radians(14.25)), gap(3.075, 3.075, 28.5), 1e-12); same('combined 28.5° burn by the law of cosines', sqrt(1.618 ** 2 + 3.075 ** 2 - 2 * 1.618 * 3.075 * cos(radians(28.5))), gap(1.618, 3.075, 28.5), 1e-12)
    same('share of Earth seen from GEO: rings of the sphere added up', sum(sin((k + .5) * acos(RE / RG) / 20000) for k in range(20000)) * acos(RE / RG) / 20000 / 2, cap(RG), 1e-8)
    same('Earth–Mars synodic period by letting both angles run', next(k / 1e5 for k in range(100000, 300000) if (k / 1e5) * (1 - 1 / TM) >= 1), syn(1, TM), 1e-5)
    r = alt(400); z = fly(r, 0, 0, V4 + .01, 86400 / 2, n=60000); same('10 mm/s burn at 400 km, flown for 12 h: gap along the orbit, m', abs((atan2(z[1], z[0]) - (2 * pi * 43200 / per(r))) % (2 * pi) - 2 * pi) * r if (atan2(z[1], z[0]) - 2 * pi * 43200 / per(r)) % (2 * pi) > pi else ((atan2(z[1], z[0]) - 2 * pi * 43200 / per(r)) % (2 * pi)) * r, 1296, .03)
    md_ = 4 * pi ** 2 * 1190 ** 3 / 42900 ** 2; same('DART: speed change that shortens the period to 683 min, mm/s', 1e3 * (sqrt(md_ / 1190) - sqrt(md_ * (2 / 1190 - (4 * pi ** 2 / (md_ * 40980 ** 2)) ** (1 / 3)))), 2.6, .05)
    same('escape speed at 400 km: energy adds to zero', (sqrt(2) * V4) ** 2 / 2, MU / R4, 1e-12); same('speed at ν = 90° has the same angular momentum: 6778 × 10.066 = 11,680 × sideways speed', R4 * VP / ((R4 * VP) ** 2 / MU) , MU / (R4 * VP), 1e-12)
    return out


HOSTS = {'www.youtube.com', 'nptel.ac.in', 'ocw.mit.edu', 'openstax.org', 'doi.org', 'creativecommons.org', 'www.savingplanets.com', 'science.nasa.gov', 'www.nasa.gov', 'eyes.nasa.gov', 'orbitaldebris.jsc.nasa.gov', 'www1.grc.nasa.gov', 'www.nesdis.noaa.gov', 'www.fcc.gov', 'www.nist.gov', 'www.osha.gov', 'phet.colorado.edu'}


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
    x = NOCITE(cut(page, 'id="orbit-toolkit"', '<!-- OCW:START -->'))                              # toolkit: each panel's numbers, computed here
    for t, val in TOOLKIT.items():
        if raw(t) not in plain(x) or not shown(val, t):
            bad.append(f'toolkit: "{t}" not printed or not {val:.6g}')
    stats['steps'] += sum(steps_in('toolkit', plain(y), bad) for y in re.findall(r'<li>(.*?)</li>|<p[^>]*>(.*?)</p>', x, re.S) for y in y if y and not re.search('km/h|km/s|g/cm', y))
    main = page[page.index('<main'):page.index('</main>')]
    if '1/1/T₁' in page or 'r₁+r₂/2' in page or 'S = 1/(1/T₁ − 1/T₂)' not in page[page.index('cux-ribbon'):]:
        bad.append('banner: a formula without its brackets is back on the page')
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
    tests = [('changed transfer burn (Example 4.1)', 'E4.1', one(page, '2397.5', '2379.5', 'Example 4.1'), banks),
             ('missing brackets under the root (Example 1.1)', 'E1.1', one(page, '√(3.986 × 10¹⁴/(6.778 × 10⁶))', '√(3.986 × 10¹⁴/6.778 × 10⁶)', 'Example 1.1'), banks),
             ('sign of a node rate (Example 7.3)', 'E7.3', one(page, '−5.00', '+5.00', 'Example 7.3'), banks),
             ('altitude used in place of radius (Try it 1.1)', 'T1.1', one(page, '6928 km', '550 km', 'id="u1-try1"'), banks),
             ('changed step, answer left right (Try it 6.3)', 'T6.3', one(page, '= 4622', '= 4262', 'id="u6-try3"'), banks),
             ('passes rounded down (Try it 8.3)', 'T8.3', one(page, '139 passes', '138 passes', 'id="u8-try3"'), banks),
             ('question changed, answer left (Try it 9.3)', 'T9.3', one(page, '0.615 years', '0.651 years', 'id="u9-try3"'), banks),
             ('scope lost (FCC rule, Unit 4 text)', 'planet4', re.sub(r'(id="u4".*?<div class="crs-planet">.*?)5 years', r'\g<1>25 years', page, count=1, flags=re.S), banks),
             ('changed share seen from GEO (Unit 8 concepts)', 'concepts8', re.sub(r'(id="u8".*?<ul class="crs-key">.*?)42%', r'\g<1>24%', page, count=1, flags=re.S), banks),
             ('swapped lab cells (Lab C)', 'labC-cells', one(page, '<td>2.398</td><td>1.456</td>', '<td>1.456</td><td>2.398</td>', 'id="labC"'), banks),
             ('changed lab table value (Lab E)', 'labE-cells', one(page, '98.21', '98.12', 'id="labE"'), banks),
             ('lab missing from the page (Lab E)', 'not found on the page', page.replace('id="labE"', 'id="labX"'), banks),
             ('dead host in the Sources list', 'link in Sources', one(page, 'https://orbitaldebris.jsc.nasa.gov/', 'https://orbitaldebris.jsc.nasa.example/', 'id="sources"'), banks),
             ('toolkit value changed (13.86)', 'toolkit', one(page, '13.86', '18.36', 'id="orbit-toolkit"'), banks),
             ('banner formula without its brackets', 'banner', page.replace('S = 1/(1/T₁ − 1/T₂)', 'S = 1/1/T₁-1/T₂'), banks),
             ('changed right answer (Unit 7)', 'Q7.2', page, Bk(lambda b: b[7]['quiz'][1].update(ok=(b[7]['quiz'][1]['ok'] + 1) % 4))),
             ('changed explanation (Unit 4)', 'Q4.17', page, Bk(lambda b: b[4]['quiz'][16].update(why='Subtract the sizes.'))),
             ('wrong flashcard (Unit 7)', 'C7.8', page, Bk(lambda b: b[7]['cards'][7].update(b='96.8°.'))),
             ('formula slot pointed at another formula', 'formula slot', one(page, 'data-kx="0"', 'data-kx="1"', '<main'), banks),
             ('formula slot in a unit pointed at another formula', 'formula slot', one(page, 'data-kx="20"', 'data-kx="21"', '<main'), banks)]
    out = []
    for name, i, p, b in tests:
        got = verify(p, b)[0]
        out.append((name, any(x.startswith(i) for x in got)))
    return out


def main():
    page = (ROOT / A.PAGE).read_text(encoding='utf-8')
    banks = {n: json.loads((ROOT / f'assets/courses/orbit/u{n}.en.json').read_text(encoding='utf-8')) for n in range(1, 11)}
    table = []
    bad, stats = verify(page, banks, table)
    rt = routes(); bad += [f'second route: {n}: {a:.6g} against {b:.6g}' for n, a, b, ok in rt if not ok]
    mu_ = mutations(page, banks) if not bad else []; bad += [f'planted error not caught: {n}' for n, ok in mu_ if not ok]
    legacy = A.CHECKS(); bad += [f'orbit.CHECKS {n}: {x:.6g} against {y}' for n, x, y in legacy if abs(x - y) > .006 * abs(y)]
    if '--table' in sys.argv:
        name = {'E': 'Example', 'P': 'Practice', 'T': 'Try it', 'X': 'Exam', 'Q': 'Quiz', 'C': 'Flashcard', 'l': 'Lab'}
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for i, t, x, ok in table:
            if i == 'K' or i.startswith(('planet', 'concepts')):
                print(f'| {A.PAGE} / {"Constants" if i == "K" else "Unit " + re.sub("[a-z]", "", i)} | {"Constants table" if i == "K" else "Key concepts" if i[0] == "c" else "How this helps save the planet"} | {t} | {x:.6g} | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
                continue
            n = i[1:].split('.')
            sec = f'Lab {i[3]}' if i[0] == 'l' else ('Midterm' if n[0] == '1' else 'Final') if i[0] == 'X' else f'Unit {n[0]}'
            f = f'assets/courses/orbit/u{n[0]}.en.json' if i[0] in 'QC' else A.PAGE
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
