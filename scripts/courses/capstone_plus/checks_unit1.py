#!/usr/bin/env python3
"""Checks the Capstone Unit 1 sample as published: the page, the question bank and the two workbooks. Works every number out again from the
printed inputs and does not import unit1.py, unit1_text.py, build_unit1.py or workbooks.py.
    python3 scripts/courses/capstone_plus/checks_unit1.py [--table]"""
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(sys.argv[sys.argv.index('--root') + 1]) if '--root' in sys.argv else Path(__file__).resolve().parents[3]
sys.path = [p for p in sys.path if not p.endswith('scripts/courses')]
from math import atan, ceil, cos, degrees, pi, radians, sqrt, tan  # noqa: E402

from openpyxl import load_workbook  # noqa: E402

BOOKS = {'Drone': 'Capstone_Workbook_Drone.xlsx', 'Satellite': 'Capstone_Workbook_Satellite.xlsx'}
bad, rows = [], []


def text():
    s = (ROOT / 'Capstone_Design.html').read_text(encoding='utf-8').replace('&#8209;', '-')
    a = s.index('<section class="crs-unit" id="u1"'); x = s[a:s.index('</section></details>', a)]
    x = re.sub(r'<(script|style|svg|template|sup)\b.*?</\1>', '', x, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'</(?:p|li|td|th|h\d|summary)>', ' ¶ ', x).replace('<sub>', '_'))), s


def clean(t):
    return re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', t))


def value(item, printed, exact, digits, where):
    """printed text on the page against the value worked out here, rounded to the printed digits"""
    got = f'{float(exact):,.{digits}f}'
    ok = printed.format(got) in PAGE
    rows.append((where, item, printed.format(got) if ok else 'not found', got, ok))
    if not ok:
        bad.append(f'{where}: {item}: {printed.format(got)!r} is not on the page')


raw, FULL = text()
PAGE = clean(raw)
# drone
g = Q(100) * Q(39, 10**7) / Q(16, 1000)                       # m
value('drone: ground covered by one pixel, m', '= {} m', g, 4, 'Example 1.1')
value('drone: the same, cm', '{} cm per pixel', g * 100, 1, 'Example 1.1')
value('drone: margin on 3.0 cm, %', 'met with {}% margin', (3 - g * 100) / (g * 100) * 100, 0, 'Example 1.1')
sw = g * 6000
value('drone: picture width, m', 'a picture {} m wide', sw, 0, 'Example 1.1')
value('drone: exact picture width, m', 'Pictures are {} m wide', sw, 2, 'Example 1.2')
sp = sw * Q(3, 10)
value('drone: distance between lines, m', '(1 − 0.70) = {} m', sp, 1, 'Example 1.2')
value('drone: gaps before rounding', '600/43.9 = {}', 600 / sp, 1, 'Example 1.2')
n = ceil(600 / sp) + 1
value('drone: survey lines', 'so {} lines', n, 0, 'Example 1.2')
route = n * 1500 + (n - 1) * 200
value('drone: path, m', '14 × 200 = {} m', route, 0, 'Example 1.2')
value('drone: survey time, s', '/18 = {} s', Q(route, 18), 0, 'Example 1.2')
t = Q(route, 18 * 60)
value('drone: survey time, min', '{} minutes on the lines', t, 1, 'Example 1.2')
value('drone: flight, min', '23.4 + 6 = {} min', t + 6, 1, 'Example 1.3')
need = (t + 6) / Q(8, 10)
value('drone: battery time, min', '/0.80 = {} min', need, 1, 'Example 1.3')
value('drone: margin on 40 min, %', 'That is {}% more', (40 - need) / need * 100, 1, 'Example 1.3')
wind = max(8 * 1500 / 13 + 7 * 1500 / 23 + 14 * 200 / sqrt(18**2 - 5**2), 15 * 1500 / sqrt(18**2 - 5**2) + 14 * 200 / 13)    # along the lines, or across them
value('drone: battery time in a 5 m/s wind, min', 'grows to {} min', (wind / 60 + 6) / 0.8, 1, 'D-5')
if (wind / 60 + 6) / 0.8 > 40:
    bad.append('D-5 asks for more than D-4 gives')
value('drone: farthest corner, m', '= {} m away', sqrt(750**2 + 600**2), 0, 'Step 6, drone')
value('400 ft in m', 'which is {} m', 400 * Q(3048, 10000), 1, 'D-6')
value('55 lb in kg', '55 lb ({} kg)', 55 * Q(45359237, 10**8), 1, 'D-7')
# satellite
G = Q(500000) * Q(15, 10**6) / Q(135, 1000)
value('satellite: ground covered by one pixel, m', '= {} m', G, 1, 'Example 1.4')
value('satellite: picture width, km', '= {} km', G * 640 / 1000, 1, 'Example 1.4')
value('satellite: pixels on 200 ha', '55.56² = {}', 2000000 / G**2, 0, 'Example 1.4')
value('satellite: exact pixels on 200 ha', 'Pixels on a 200 ha scar ¶ {}', 2000000 / G**2, 0, 'Step 5, satellite')
value('satellite: margin on 60 m, %', 'met with {}% margin', (60 - G) / G * 100, 1, 'Example 1.4')
T = 2 * pi * sqrt((6378.137 + 500)**3 / 398600.4418) / 60
value('satellite: period, min', 'circles Earth in {} minutes', T, 1, 'Example 1.5')
value('satellite: orbits a day', '1,440/94.6 = {}', 1440 / T, 1, 'Example 1.5')
apart = 40075 / (1440 / T)
value('satellite: distance between day passes, km', '40,075/15.2 = {} km', apart, 0, 'Example 1.5')
reach = 1000 * tan(radians(25))
value('satellite: reach, km', 'tan 25° = {} km', reach, 0, 'Example 1.5')
value('satellite: days to fill the gap', '= {}.', apart / reach, 1, 'Example 1.5')
value('satellite: pixel at 25°, m', 'stretches to about {} m', float(G) / cos(radians(25))**2, 0, 'Step 6, satellite')
value('satellite: one picture, Mbit', '12 bits: {} Mbit', Q(640**2 * 2 * 12, 10**6), 2, 'Step 5, satellite')
value('satellite: data a day, Mbit', '{} Mbit', Q(640**2 * 2 * 12 * 20, 10**6), 0, 'Step 5, satellite')
value('500 acres in ha', '500 acres ({} ha)', 500 * 0.40468564224, 0, 'S-1')
# both, try it, practice
value('drone mass, kg', 'Total ¶ {} kg', Q('1.70') + Q('0.55') + Q('1.30') + Q('0.50') + Q('0.30'), 2, 'Step 7, drone')
value('satellite mass, kg', 'Total ¶ {} kg', Q('0.75') + Q('1.15') + Q('1.00') + Q('0.35') + Q('0.20') + Q('0.65') + Q('0.20'), 2, 'Step 7, satellite')
value('drone margin, %', '{}% for the drone', (5 - Q('4.35')) / Q('4.35') * 100, 1, 'Example 1.6')
value('satellite margin, %', '{}% for the satellite', (5 - Q('4.30')) / Q('4.30') * 100, 1, 'Example 1.6')
value('height for 2.0 cm, m', 'At most {} m', Q(2, 100) * Q(16, 1000) / Q(39, 10**7), 0, 'Try it 1.1')
value('margin before, %', '/0.90 = {}%', (Q('1.10') - Q('0.90')) / Q('0.90') * 100, 1, 'Try it 1.3')
value('margin after, %', '/1.02 = {}%', (Q('1.10') - Q('1.02')) / Q('1.02') * 100, 1, 'Try it 1.3')
value('practice: ground sample distance, m', '/0.100 = {} m', Q(400000) * Q(5, 10**6) / Q(1, 10), 0, 'Practice 2')
value('practice: battery minutes', '(1 − 0.25) = {} minutes', 24 / Q(3, 4), 0, 'Practice 3')
value('practice: margin, %', '/2.00 = {}%', (Q('2.40') - 2) / 2 * 100, 0, 'Practice 4')
# a second way for the two results that carry the designs
fov = 2 * degrees(atan(6000 * 3.9e-6 / 2 / 0.016))
if abs(2 * 100 * tan(radians(fov / 2)) - float(sw)) > 1e-6:
    bad.append('drone picture width by the view angle')
speed = sqrt(398600.4418 / 6878.137)                          # km/s
if abs(2 * pi * 6878.137 / speed / 60 - T) > 1e-9:
    bad.append('satellite period by the orbital speed')

# requirements: 12 for each project, "shall" once, a number or a named standard, source, reason and a known check; no word that cannot be checked
req = re.findall(r'<tr><td>([DS]-\d+)</td>(.*?)</tr>', FULL.split('id="u2"')[0], re.S)
for no, r in req:
    q, rest = re.findall(r'<td>(.*?)</td>', r, re.S)
    q = clean(q).strip()
    m = re.fullmatch(r'<strong>(.*?)\.</strong> (.+?)<br><strong>Check:</strong> (\w+)', rest.strip(), re.S)
    s, why, how = m.groups() if m else ('', '', '')
    if q.count(' shall ') != 1 or not (re.search(r'\d', q) or 'whole flight' in q) or not s or not why or how not in ('test', 'analysis', 'inspection', 'demonstration'):
        bad.append(f'{no}: {q}')
    if re.search(r'\b(easy|easily|fast|quickly|robust|sufficient|adequate|appropriate|lightweight|flexible|maximi[sz]e|minimi[sz]e|etc)\b|shall not', q):
        bad.append(f'{no}: a word that cannot be checked: {q}')
    if re.fullmatch(r'[DS]-\d+', s) and s not in {a for a, _ in req}:
        bad.append(f'{no}: unknown source {s}')
if [len([1 for a, _ in req if a[0] == k]) for k in 'DS'] != [12, 12]:
    bad.append(f'{len(req)} requirements')

# the bank: the numeric questions again, and the rules of every bank
bank = json.loads((ROOT / 'assets/courses/capstone/u1.en.json').read_text(encoding='utf-8'))
KEY = {'An allocation is 6.0 kg': ('20%', (6 - 5) / 5 * 100, '%'), 'A part has a margin of 10%': ('3.3 kg', 3 * 1.1, ''), 'A camera 100 m up': ('2.0 cm', 100 * 4e-6 / 0.02 * 100, ''),
       'A flight takes 30 minutes': ('40 minutes', 30 / 0.75, ''), 'A survey site is 400 m': ('9', 400 / 50 + 1, '')}
for q in bank['quiz']:
    if len({o.casefold() for o in q['opts']}) != 4:
        bad.append('options: ' + q['q'])
    for k, (want, v, _) in KEY.items():
        if q['q'].startswith(k):
            ok = q['opts'][q['ok']] == want and abs(float(re.match(r'[\d.]+', want)[0]) - v) < 1e-9
            rows.append(('u1.en.json', q['q'][:60], q['opts'][q['ok']], f'{v:g}', ok))
            if not ok:
                bad.append('answer: ' + q['q'])
if len(bank['quiz']) != 20 or len(bank['cards']) != 20 or len({c['f'] for c in bank['cards']}) != 20 or [sum(q['ok'] == i for q in bank['quiz']) for i in range(4)] != [5] * 4:
    bad.append('bank size or answer positions')


# the workbooks: same values as the page, no error, and a changed requirement reaches the sentence, the results and the margin
def recalc(path, edits):
    with tempfile.TemporaryDirectory() as d:
        w = load_workbook(path)
        for sh, ref, v in edits:
            w[sh][ref] = v
        w.save(Path(d) / 'a.xlsx')
        subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx:Calc MS Excel 2007 XML', '--outdir', f'{d}/o', f'{d}/a.xlsx'], check=True, capture_output=True)
        return load_workbook(f'{d}/o/a.xlsx', data_only=True)


def cell(w, label, sheet='First numbers'):
    return next(r[1] for r in w[sheet].iter_rows() if r[0].value == label)


for name, f in BOOKS.items():
    path = ROOT / 'assets/courses/capstone' / f
    w = load_workbook(path, data_only=True)
    err = [x.coordinate for ws in w for r in ws.iter_rows() for x in r if isinstance(x.value, str) and re.match(r'#|Err:', x.value)]
    page = {a: clean(re.findall(r'<td>(.*?)</td>', r, re.S)[0]).strip() for a, r in req if a[0] == name[0]}
    book = {r[0].value: r[1].value for r in w['Requirements'].iter_rows(min_row=5, max_row=22) if r[0].value}
    want = ({'Ground covered by one pixel': float(g) * 100, 'Survey lines': n, 'Path with turns': route / 1000, 'Battery time with reserve': float(need)} if name == 'Drone' else
            {'Ground covered by one pixel': float(G), 'Time for one orbit': T, 'Best time between two chances': apart / reach, 'Data each day': 196.608})
    ok = not err and page == book and all(abs(cell(w, k).value - v) < 1e-6 * max(1, v) for k, v in want.items()) and w['Requirements']['C25'].value == 0
    rows.append((f, 'results and 12 requirements against the page', 'same', 'same' if ok else 'different', ok))
    if not ok:
        bad.append(f'{f}: {err} {[k for k in page if page[k] != book.get(k)]}')
    src = load_workbook(path)
    if name == 'Drone':
        need_ref, mass = cell(src, 'Flight time on one charge, at least').coordinate, ('Mass budget', 'B4', 4.0)
        v = recalc(path, [('First numbers', need_ref, 30), mass])
        R = {r[0].value: r[1].value for r in v['Requirements'].iter_rows(min_row=5, max_row=22)}
        good = 'at least 30 min' in R['D-4'] and '4.0 kg or less' in R['D-7'] and abs(cell(v, 'Margin on the flight time').value - (30 - float(need)) / float(need)) < 1e-9 and abs(v['Mass budget']['B20'].value - (4 - 4.35) / 4.35) < 1e-9
    else:
        need_ref, h = cell(src, 'Longest wait between two chances').coordinate, cell(src, 'Height of the orbit').coordinate
        v = recalc(path, [('First numbers', need_ref, 5), ('First numbers', h, 600), ('Mass budget', 'B4', 4.5)])
        R = {r[0].value: r[1].value for r in v['Requirements'].iter_rows(min_row=5, max_row=22)}
        T6 = 2 * pi * sqrt((6378.137 + 600)**3 / 398600.4418) / 60
        vis = 40075 / (1440 / T6) / (1200 * tan(radians(25)))
        good = 'every 5 days' in R['S-4'] and '4.5 kg or less' in R['S-6'] and abs(cell(v, 'Margin on the wait').value - (5 - vis) / vis) < 1e-9 and abs(cell(v, 'Ground covered by one pixel').value - 600e3 * 15e-6 / 0.135) < 1e-9
    v2 = recalc(path, [('Requirements', 'B7', 'The thing should be fast and robust.')])
    good = good and v2['Requirements']['F7'].value == 'missing' and v2['Requirements']['G7'].value == 'look again' and v2['Requirements']['C25'].value == 2
    rows.append((f, 'a changed requirement reaches the sentences, results and margins; a poor requirement is flagged', 'follows', 'follows' if good else 'does not', good))
    if not good:
        bad.append(f'{f}: a change does not carry through')

PLANTS = [('page', 'a wrong battery time', '/0.80 = 36.8 min', '/0.80 = 38.6 min'), ('page', 'a wrong orbit time', 'circles Earth in 94.6 minutes', 'circles Earth in 96.4 minutes'),
          ('page', 'a wrong mass margin', '16.3% for the satellite', '14.0% for the satellite'), ('page', 'a requirement without a number', 'at least 100 m (TBR) from', 'away from'),
          ('page', 'a requirement with a word nobody can check', 'mass of 5.0 kg or less', 'robust mass of 5.0 kg or less'), ('page', 'a requirement that differs from the workbook', 'orbit for at least 2 years', 'orbit for at least 3 years'),
          ('bank', 'a wrong answer marked right', '"20%"', '"21%"'), ('bank', 'a repeated answer choice', None, None), ('book', 'a wrong input in a workbook', None, None)]


def plant(kind, a, b):
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); out = d / 'assets/courses/capstone'; shutil.copytree(ROOT / 'assets/courses/capstone', out)
        page_, bank_ = FULL, (ROOT / 'assets/courses/capstone/u1.en.json').read_text(encoding='utf-8')
        if kind == 'page':
            assert a in page_, a
            page_ = page_.replace(a, b)
        elif a:
            assert a in bank_, a
            bank_ = bank_.replace(a, b)
        elif kind == 'bank':
            j = json.loads(bank_); j['quiz'][0]['opts'][1] = j['quiz'][0]['opts'][0]; bank_ = json.dumps(j, ensure_ascii=False)
        else:
            w = recalc(out / BOOKS['Drone'], [('First numbers', cell(load_workbook(out / BOOKS['Drone']), 'Battery left at landing').coordinate, 0.3)]); w.save(out / BOOKS['Drone'])
        (d / 'Capstone_Design.html').write_text(page_, encoding='utf-8'); (out / 'u1.en.json').write_text(bank_, encoding='utf-8')
        r = subprocess.run([sys.executable, __file__, '--root', str(d)], capture_output=True, text=True)
        return 'PROBLEM' in r.stdout or r.returncode != 0


caught = 0
if '--root' not in sys.argv and not bad:
    for kind, name, a, b in PLANTS:
        if plant(kind, a, b):
            caught += 1
        else:
            bad.append(f'planted error not caught: {name}')
if '--table' in sys.argv:
    print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
    for a, b, c, d, ok in rows:
        print(f'| {a} | {b} | {c.replace("|", "/")} | {d} | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
for b in bad:
    print('PROBLEM', b)
print(f'{len(rows)} values and tests, {len(req)} requirements, {len(bank["quiz"])} questions, {len(bank["cards"])} cards: {len(bad)} problems; {caught} of {len(PLANTS)} planted errors caught')
sys.exit(bool(bad))
