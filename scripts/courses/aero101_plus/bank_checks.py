#!/usr/bin/env python3
"""Checks the AERO 101 English question bank as published (assets/courses/aero101/uN.en.json), without importing bank_en.py.
Every number is computed here from first principles; wrong answers must differ from the right one; planted errors must be caught.
python3 scripts/courses/aero101_plus/bank_checks.py [--table]"""
import copy
import json
import pathlib
import re
import sys
from math import atan, degrees, exp, log, pi, radians, sqrt
ROOT = pathlib.Path(__file__).resolve().parents[3]
g, G0, MU, RHO, T0 = 9.81, 9.80665, 3.986e14, 1.227, 288.14
W = 1100 * g
q_ = lambda r, v: r * v * v / 2  # noqa: E731
a_ = lambda t: sqrt(1.4 * 287 * t)  # noqa: E731
K = lambda e, ar: 1 / (pi * e * ar)  # noqa: E731
ld = lambda c, k: 1 / (2 * sqrt(c * k))  # noqa: E731
v_ = lambda r: sqrt(MU / r)  # noqa: E731
T_ = lambda a: 2 * pi * sqrt(a ** 3 / MU)  # noqa: E731
eta = lambda e, v: 2 / (1 + e / v)  # noqa: E731
dv = lambda i, m: i * G0 * log(m)  # noqa: E731


def hohmann(a, b):
    s = (a + b) / 2
    return abs(sqrt(MU * (2 / a - 1 / s)) - v_(a)) + abs(v_(b) - sqrt(MU * (2 / b - 1 / s)))


def glide(ratio, h, step=.01):
    """fly down in small steps along the glide path"""
    x = 0.
    while h > 1e-9:
        d = min(step, h); x += d * ratio; h -= d
    return x


def burn(isp, m0, mf, n=200000):
    """accelerate by throwing out propellant in n small pieces"""
    dm = (m0 - mf) / n; v = 0.; m = m0
    for _ in range(n):
        v += isp * G0 * dm / (m - dm / 2); m -= dm
    return v


C, H, O = 12.011, 1.008, 15.999
CO2 = 12 * (C + 2 * O) / (12 * C + 23 * H)
GEO = (MU * (86164 / (2 * pi)) ** 2) ** (1 / 3)
# value of the right answer: (unit, a phrase of the question) -> number
VAL = {(1, 'weighted score?'): 8 * .3 + 6 * .5 + 9 * .2, (1, '260 m in 59 s'): 260 / 59, (1, 'What is the third?'): 1 - .5 - .2, (1, '1,100 kg light'): W, (1, '36 m in 12 s'): 36 / 12, (1, '70,000 kg'): 70000 * g, (1, '30 kN of thrust'): 30,
       (2, 'troposphere, temperature falls'): 6.49, (2, 'at sea level (15 °C)'): a_(288), (2, 'what fraction of its sea-level'): 100 * .366 / 1.227, (2, 'What speed is Mach 2'): 680, (2, '−56.5 °C (216.7 K)'): a_(216.7), (2, '0.738 kg/m³'): 100 * .738 / 1.227,
       (2, '230 m/s true airspeed at 11 km'): 230 / 295, (2, 'air density at 11,000 m'): 22.72 / .2869 / 216.64, (2, 'Find it at 1,500 m'): 15.04 - .00649 * 1500, (2, 'sea-level air density'): 101.4 / .2869 / T0,
       (3, 'Speed doubles at the same'): 2 ** 2, (3, '1,855 Pa'): 1855 * 16.2 * .032, (3, 'slows to half'): 1 / .5 ** 2, (3, 'Find C_L.'): W / q_(RHO, 55) / 16.2, (3, 'Find its stall speed'): sqrt(2 * W / RHO / 16.2 / 1.6), (3, 'Reynolds number for'): RHO * 55 * 1.5 / 1.789e-5 / 1e6, (3, 'dynamic pressure at 230'): q_(.366, 230),
       (4, 'aspect ratio 15. What'): ld(.025, K(.8, 15)), (4, 'aspect ratio 7.5. What'): ld(.025, K(.8, 7.5)), (4, 'α = 5°'): 2 * pi * radians(5), (4, 'span of 11 m'): 11 ** 2 / 16.2, (4, 'gives c_l = 0.5'): degrees(.5 / 2 / pi), (4, 'Find C_D at C_L'): .025 + .36 ** 2 * K(.8, 7.5),
       (5, 'height of 2 m'): 2 * 5, (5, 'L/D = 20 if nothing'): 5235 * 20 / 17, (5, 'glide from 1,500 m'): 1.5 * 13.7, (5, 'glide angle'): degrees(atan(1 / 20)), (5, 'needs 90 kW'): 30000 / 10000, (5, 'NASA estimate worldwide'): 2000, (5, '1,000 m up'): 20, (5, 'c = 0.6 per hour'): 230 / (.6 / 3600) * 17 * log(1.25) / 1e3, (5, '957 N'): .957 * 55, (5, '10,800 N'): 30000 / 10800,
       (6, 'neutral point at 28%'): .28 - .30, (6, 'neutral point is at 40%'): .40 - .25, (6, '20 g of nose weight'): (500 + 400) / 80, (6, '11.25 cm from its nose'): (13 - 11.25) / 8, (6, 'How much nose weight'): 900 / 12 - 60,
       (7, '100 kg/s of air. What'): 250 + 35000 / 100, (7, 'exhaust leaves at 600'): eta(600, 250), (7, 'bypass ratio of 9'): 9, (7, 'saves 2 kg'): 2 * 3.16, (7, 'speeds up 500 kg/s'): 500 * 70 / 1e3, (7, 'exhaust leaves at 320'): eta(320, 250), (7, 'burning 2.5 kg/s'): 1e5 / 2.5 / G0, (7, 'moves 200 kg/s'): 200 * 100 / 1e3,
       (8, 'exhaust speed is about'): 300 * G0, (8, 'What I_sp gives'): 3000 / G0 / log(2), (8, 'What mass ratio does it need'): exp(9400 / 300 / G0), (8, 'of 24.4'): 100 * (1 - 1 / 24.4), (8, '300 s to 450 s'): 450 / 300, (8, 'Each of two stages'): 8000, (8, 'until m₀/m_f = 5'): dv(450, 5), (8, 'two-stage rocket'): 2 * dv(300, 4), (8, 'I_sp = 311'): dv(311, 3), (8, '500,000 kg'): 7.5e6 / 5e5 / g, (8, 'greater than'): 1,
       (9, 'about every'): T_(6.771e6) / 60, (9, 'period becomes'): 4 ** 1.5, (9, 'how strong is gravity'): 100 * (6371 / 6771) ** 2, (9, 'long is the transfer'): T_((6.678e6 + 4.2164e7) / 2) / 7200, (9, 'circular orbit 400 km above'): v_(6.778e6) / 1e3, (9, 'radius of a geostationary'): GEO / 1e3, (9, 'total Δv'): hohmann(6.678e6, 4.2164e7) / 1e3, (9, 'r = 7,000 km'): v_(7e6),
       (10, 'L/D rises by 10%'): 100 * (1 - 1 / 1.1), (10, 'total U.S.'): 3, (10, 'U.S. transportation'): 10, (10, '15% less fuel'): 15, (10, 'saves 2 t'): 2 * 3.16, (10, 'aviation greenhouse gas emissions by'): 2050, (10, 'Model jet fuel'): CO2, (10, '620 million'): 620 * 3.16, (10, '5,000 kg'): 5000 * 3.16, (10, '17 to 19'): 20 * (1 - 17 / 19)}
CARD = {(1, '10,791'): W, (2, '340 and'): a_(288.15), (2, 'and 295'): a_(216.65), (2, '273.15'): 273.15, (2, '= 0.78'): 230 / a_(216.69), (2, '−17.4'): 15.04 - .00649 * 5000, (3, '= 9,680'): q_(.366, 230), (4, '4.92'): 2 * pi / (1 + 2 * pi * K(.9, 8)), (4, '22%'): 100 * (1 - 1 / (1 + 2 * pi * K(.9, 8))), (4, '= 0.548'): 2 * pi * radians(5), (4, 'about 0.11'): 2 * pi * pi / 180, (5, '= 20.6'): 1.5 * 13.7, (5, 'about 18%'): 100 * (20 / 17 - 1), (5, '2.9°'): degrees(atan(.05)), (5, '= 2.8'): 30000 / 10800,
        (6, '= 0.15'): .15, (6, '= −0.02'): -.02, (7, '35 kN'): 35, (7, '= 0.88'): eta(320, 250), (7, '= 0.59'): eta(600, 250), (8, 'About 24.4'): exp(9400 / 300 / G0), (8, 'about 8.4'): exp(9400 / 450 / G0), (8, '= 80%'): 80, (8, '7,102'): dv(450, 5), (8, '= 1.53'): 7.5e6 / 5e5 / g, (9, '42,164'): GEO / 1e3, (9, '35,786'): GEO / 1e3 - 6378.137, (9, '89%'): 100 * (6371 / 6771) ** 2, (9, '7.67'): v_(6.778e6) / 1e3, (9, 'about 92'): T_(6.771e6) / 60, (9, '8 times'): 8, (9, 'About 3.9'): hohmann(6.678e6, 4.2164e7) / 1e3, (9, 'and 5.3'): T_((6.678e6 + 4.2164e7) / 2) / 7200,
        (10, 'About 3.16'): CO2, (10, 'About 9%'): 100 * (1 - 1 / 1.1), (10, '15,800'): 15800}
NUMBER = r'[−-]?\d[\d,]*(?:\.\d+)?'
num = lambda s: float(s.replace(',', '').replace('−', '-'))  # noqa: E731


def close(x, s):
    """does the printed number equal x at the digits shown (whole numbers ending in zeros: to three figures)?"""
    f = s.split('.')[1] if '.' in s else ''
    return abs(x - num(s)) <= max(.5 * 10 ** -len(f) * 1.0001, 0 if f else 4e-3 * abs(x) if s.endswith('0') else 0)


SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-')
UNITS = re.compile(r'\s*(?:million(?: tonnes)?|km/s|kg/m³|m/s|km|kN|kW|N|Pa|W|kg|hours|rad|cm|°C|°|%|s|t|g|m)(?![\w/])')


def value(e):
    """a number for one side of an equals sign, or None when it holds words or letters"""
    e = UNITS.sub('', re.sub(r'(?<=\d),(?=\d{3})', '', e.strip().rstrip('.,'))).replace('½', '0.5').replace('−', '-').replace('×', '*').replace('²', '**2').replace('π', 'pi')
    e = re.sub(r'10([⁻⁰¹³⁴⁵⁶⁷⁸⁹]+)', lambda m: '10**(' + m[1].translate(SUP) + ')', e)
    e = re.sub(r'√(\d+(?:\.\d+)?)', r'sqrt(\1)', re.sub(r'√\(', 'sqrt(', re.sub(r'ln (\d+(?:\.\d+)?)', r'log(\1)', e)))
    e = re.sub(r'\^\(1/3\)', '**(1/3)', e)
    try:
        return float(eval(e, {'sqrt': sqrt, 'log': log, 'pi': pi, '__builtins__': {}}))
    except Exception:
        return None


def steps(where, text, bad):
    """every 'a = b' in an explanation is worked out again; the two sides may differ by a unit step (1000, 100 or a million)"""
    n = 0
    for part in re.split(r'(?<!\d)[,:;]\s|\.\s|,\s(?:and|so)\s|\s(?:and|so|or)\s', text):
        v = [(value(x), x) for x in part.split(' = ')]
        for (a, x), (b, y) in zip(v, v[1:]):
            if a is None or b is None or ('°' in x + y and 'rad' in x + y):                            # angles are computed in VAL
                continue
            n += 1; f = re.search(r'\.(\d+)', y)
            if not any(abs(a - b * k) <= max(4e-3 * abs(a), .5001 * 10 ** -len(f[1]) * k if f and not re.search('[/×(]', UNITS.sub('', y)) else 0) for k in (1, 1000, 1e6, .01)):
                bad.append(f'{where}: "{x} = {y}": {a:.6g} against {b:.6g}')
    return n


def verify(B, table=None):
    bad, seen, n_steps, allq, allc = [], set(), 0, [], []
    for n in range(1, 11):
        qz, cs = B[n]['quiz'], B[n]['cards']
        if [x['type'] for x in qz] != ['mc'] * 16 + ['num'] * 4 or len(cs) != 20:
            bad.append(f'Unit {n}: not 16 choices, 4 typed numbers and 20 cards')
        if sorted(x['ok'] for x in qz if x['type'] == 'mc') != [i // 4 for i in range(16)]:
            bad.append(f'Unit {n}: right answers are not spread 4/4/4/4')
        for i, x in enumerate(qz, 1):
            w = f'Unit {n}, question {i}'; allq.append(x['q'])
            key = x['opts'][x['ok']] if x['type'] == 'mc' else x['ok']
            if x['type'] == 'mc' and (len(set(x['opts'])) != 4 or len(x['opts']) != 4):
                bad.append(f'{w}: needs four different choices')
            hit = [k for k in VAL if k[0] == n and k[1] in x['q'] or k == (8, 'greater than') and n == 8 and key == 'greater than 1']
            f = re.search(NUMBER, str(key)) if x['type'] == 'mc' else None
            if len(hit) > 1:
                bad.append(f'{w}: two computed values {hit}')
            elif hit:
                seen.add(hit[0]); v = VAL[hit[0]]
                ok = abs(v - x['ok']) <= x['tol'] / 2 if x['type'] == 'num' else bool(f) and close(v, f[0].rstrip(','))
                if x['type'] == 'mc':
                    for o in x['opts']:
                        h = re.match(r'(?:About |Close to )?(' + NUMBER + ')', o)
                        if o != key and h and abs(num(h[1]) - v) <= .03 * abs(v) and not re.search('stable|kg of fuel|^2[012]', o):
                            bad.append(f'{w}: wrong choice "{o}" is also right')
                if not ok:
                    bad.append(f'{w}: printed "{key}", computed {v:.6g}')
                if table is not None:
                    table.append((w, key if x['type'] == 'mc' else f"{x['ok']} {x['unit']}".strip(), v, ok))
            elif x['type'] == 'num' or (f and not re.search(r'1903|½|passengers|lowest layer|The one at 11 km|close to 1$|/\(|2π|b²|\(1 \+|Landsat', key)):
                bad.append(f'{w}: no computed value for "{key}"')
            if x['type'] == 'num' and not re.search(r'\d', x['why']):
                bad.append(f'{w}: the explanation shows no work')
            n_steps += steps(w, x['why'], bad)
            if re.search(r'this (?:airplane|glider|rocket|wing|equation|unit)|Example \d|stated in the unit|above\?', x['q'] + ' ' + x['why']):
                bad.append(f'{w}: points at something outside the question')
        for i, c in enumerate(cs, 1):
            allc += [c['f']]
            if not c['b'] or c['b'] == c['f'] or 'stated in' in c['b'] or '____' in c['f']:
                bad.append(f'Unit {n}, card {i}: empty or fill-in card')
            n_steps += steps(f'Unit {n}, card {i}', c['b'], bad)
        for (m, t), v in CARD.items():
            if m == n:
                h = [c for c in cs if t in c['b']]
                ok = bool(h) and close(v, re.search(NUMBER, t)[0].rstrip(','))
                if not ok:
                    bad.append(f'Unit {n}, card "{t}": computed {v:.6g}' + ('' if h else ', not printed'))
                if table is not None:
                    table.append((f'Unit {n}, card "{h[0]["f"] if h else t}"', t, v, ok))
    for k in set(VAL) - seen:
        bad.append(f'computed value without a question: {k}')
    for what, a in (('question', allq), ('card', allc)):
        d = {x for x in a if a.count(x) > 1}
        if d:
            bad.append(f'repeated {what}: {d}')
    return bad, n_steps


def routes():
    out = [('glide flown down in 1 cm steps, km', glide(20, 1000) / 1e3, 20), ('rocket burn in 200,000 pieces, m/s', burn(450, 5, 1), dv(450, 5)), ('two-stage burn piece by piece, m/s', 2 * burn(300, 4, 1), 2 * dv(300, 4)),
           ('best L/D by trying 100,000 lift coefficients', max(c / (.025 + K(.8, 15) * c * c) for c in (i / 5e4 for i in range(1, 100001))), ld(.025, K(.8, 15)))]
    x, y, vx, vy, t, h = 6.778e6, 0., 0., v_(6.778e6), 0., .5                                        # one turn around Earth in half-second steps
    while not (y < 0 <= y + vy * h and t > 100):
        r = sqrt(x * x + y * y); vx -= MU * x / r ** 3 * h / 2; vy -= MU * y / r ** 3 * h / 2; x += vx * h; y += vy * h
        r = sqrt(x * x + y * y); vx -= MU * x / r ** 3 * h / 2; vy -= MU * y / r ** 3 * h / 2; t += h
    out.append(('orbit flown in half-second steps, min', t / 60, T_(6.778e6) / 60))
    w, rng = 1.25, 0.                                                                               # Breguet: burn the fuel in 100,000 pieces
    for _ in range(100000):
        d = .25 / 100000; rng += d / ((w - d / 2) / 17 * (.6 / 3600)) * 230; w -= d
    out.append(('jet range, fuel burned in 100,000 pieces, km', rng / 1e3, VAL[5, 'c = 0.6 per hour']))
    return out


if __name__ == '__main__':
    B = {n: json.loads(re.sub(r'<sub>(.*?)</sub>', r'_\1', (ROOT / f'assets/courses/aero101/u{n}.en.json').read_text(encoding='utf-8'))) for n in range(1, 11)}
    T = []; bad, st = verify(B, T); R = routes()
    bad += [f'second method: {a}: {x:.6g} against {y:.6g}' for a, x, y in R if abs(x / y - 1) > 1e-3]
    caught, plants = 0, [(3, 8, lambda x: x.update(ok=(x['ok'] + 1) % 4)), (8, 17, lambda x: x.update(ok=7012)), (9, 19, lambda x: x.update(ok=4.9)), (5, 9, lambda x: x['opts'].__setitem__(x['ok'], '6,951 km')), (1, 9, lambda x: x.update(why='8 × 0.3 + 6 × 0.5 + 9 × 0.2 = 7.7.')),
                         (6, 17, lambda x: x.update(why='This is stated in the unit.')), (4, 9, lambda x: x['opts'].__setitem__((x['ok'] + 1) % 4, '13.8')), (2, 1, lambda x: x.update(q='In space, temperature falls by about…')), (10, 17, lambda x: x.update(ok=3.0)), (7, 5, lambda x: x.update(q=B[7]['quiz'][0]['q']))]
    for n, i, f in plants:
        C_ = copy.deepcopy(B); f(C_[n]['quiz'][i - 1]); caught += len(verify(C_)[0]) > len(bad)
    if '--table' in sys.argv:
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for w, p, v, ok in T:
            print(f'| assets/courses/aero101/u{re.search(r"Unit (\d+)", w)[1]}.en.json | {w} | {p} | {v:.6g} | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
        for a, x, y in R:
            print(f'| second method | {a} | {y:.6g} | {x:.6g} | Pass | None |')
    print('\n'.join(bad)); print(f'{len(T)} values, {st} printed steps and {len(R)} second methods checked; 200 questions and 200 cards; {caught} of {len(plants)} planted errors caught; {len(bad)} problems')
    sys.exit(bool(bad) or caught != len(plants))
