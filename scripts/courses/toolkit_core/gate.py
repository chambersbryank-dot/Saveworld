#!/usr/bin/env python3
"""TOOLKIT-001 regression gate for the four general toolkit panels. Run it before review of every course build or translation that has one of them.

    NODE_PATH=<folder with katex> python3 scripts/courses/toolkit_core/gate.py            check, exit 1 on any problem
    ... gate.py --table            the same, with the six-column table
    ... gate.py --write-inventory  after a page or language is added on purpose

1 science    each statement, number and condition of the four source panels is worked out again here
2 pages      every published panel, in every language, reads as the source plus this course's own paragraph; formula, text line under it, and
             left-to-right marks included; pages are found by reading them, and one that is not in inventory.json is a failure
3 builders   the panels each course builder really hands to the page, after its own changes
4 old lines  none of the withdrawn statements stands anywhere in a course page
5 plants     damaged copies must be caught"""
import json
import math
import re
import subprocess
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
import toolkit_core as K  # noqa: E402

INV = K.HERE / 'inventory.json'
rows, bad = [], []


def row(where, item, pub, calc, ok):
    rows.append((where, item, str(pub), str(calc), bool(ok)))
    if not ok:
        bad.append(f'{where}: {item}: {pub} / {calc}')
    return bool(ok)


def integral(f, a, b, n=2000):   # Simpson
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + (2 * i + 1) * h) for i in range(n // 2)) + 2 * sum(f(a + 2 * i * h) for i in range(1, n // 2)))


def text(p, lang):
    """all words and formulas of a source panel in one language"""
    return '\n'.join(str(K.L(v, lang)) for v in K.texts(p, None).values())


# what each language must say: conditions that made the old lines wrong when they were missing
NEED = {
    'tk-explog': ['x > 0', 'a > 0', 'b > 0', 'ln(a/b) = ln a − ln b', 'x ≠ 0', 'y > 0', 'x² = |x|²', '2 ln|x| + ½ ln y', 'A = ±e^C', 'y = 0', 'y′ = ky'],
    'tk-prop': ['½ρAv³', 'g = GM/r²', 'T ≈ 2π√(L/g)', 'T = 2π√(m/k)', 'P ∝ A ∝ r²', 'g ∝ 1/r²'],
    'tk-antideriv': ['v(t) = v₀ + ∫₀ᵗ a(s) ds', 'x(t) = x₀ + ∫₀ᵗ v(s) ds', 'Δx', 'W = ∫F·dr', '+½kx²', '−½kx²', 'n = −1', 't > 0', '∫dt/t = ln|t| + C', '9 m', '1.0 J'],
    'tk-heat': ['q = mcΔT', 'ΔT = T₂ − T₁', 'q = m∫c dT', 'q₁ + q₂ = 0', '+10.5 kJ', '0.44 J/(g·°C)', '4.78 °C', 'q = −200 J', '1.5 J/(g·°C)', '30.0 °C']}
WORDS = {   # conditions said in words: en fr es ar it he
    'tk-prop': [('fixed air density', 'masse volumique de l’air ρ et aire A fixes', 'densidad del aire ρ y área A fijas', 'ثبات كثافة الهواء', 'densità dell’aria ρ e area A fisse', 'צפיפות האוויר ρ והשטח A קבועים'),
                ('same power coefficient', 'même coefficient de puissance', 'mismo coeficiente de potencia', 'وبمعامل القدرة نفسه', 'stesso coefficiente di potenza', 'אותו מקדם הספק'),
                ('small swings', 'petites oscillations', 'oscilaciones pequeñas', 'التأرجحات الصغيرة', 'piccole oscillazioni', 'בתנודות קטנות'),
                ('ideal spring', 'ressort idéal', 'resorte ideal', 'نابض مثالي', 'molla ideale', 'קפיץ אידיאלי'),
                ('Outside a spherical body', 'l’extérieur d’un corps sphérique', 'Fuera de un cuerpo esférico', 'خارج جسم كروي', 'l’esterno di un corpo sferico', 'מחוץ לגוף כדורי')],
    'tk-antideriv': [('signed area', 'aire algébrique', 'área con signo', 'المساحة ذات الإشارة', 'area con segno', 'השטח המסומן'), ('natural length', 'longueur naturelle', 'longitud natural', 'طوله الطبيعي', 'lunghezza naturale', 'מאורכו הטבעי')],
    'tk-heat': [('no change of phase', 'Sans changement d’état', 'Sin cambio de fase', 'من دون تغيّر في الطور', 'Senza cambiamento di fase', 'בלי שינוי פאזה'),
                ('taken up by the cup', 'absorbée par le gobelet', 'absorbe el vaso', 'يمتصه الكأس', 'assorbito dal bicchiere', 'שהכוס קולטת')]}
# withdrawn statements, as they stood in one of the six languages; none may come back
OLD = ['2 ln x + ½ ln y', 'P ∝ area ∝ r²', 'q_lost = −q_gained', 'v = v₀ + ∫a dt', 'W = ∫F dx', 'wind power ∝ v³, gravity', 'puissance du vent ∝ v³, gravité', 'potencia del viento ∝ v³, gravedad', 'قدرة الرياح ∝ v³، والجاذبية',
       'potenza del vento ∝ v³, gravità', 'הספק הרוח ∝ v³, כבידה', 'ln|t| + C holds']


def science(src):
    p = src['tk-explog']; f = lambda x, y: 2 * math.log(abs(x)) + .5 * math.log(y)  # noqa: E731
    for x, y, want in ((-1, 1, 0), (-2, 4, math.log(8)), (2, 4, math.log(8)), (0.3, 7, None)):
        row('tk-explog', f'ln(x²√y) at x = {x}, y = {y}', K.L(p['practice'][1][2], 'en'), f'{f(x, y):.6f}', abs(math.log(x * x * math.sqrt(y)) - f(x, y)) < 1e-12 and (want is None or abs(f(x, y) - want) < 1e-12))
    out = 0
    for x, y in ((0, 1), (1, 0), (1, -4)):
        try:
            f(x, y)
        except ValueError:
            out += 1
    row('tk-explog', 'x = 0, y = 0 and y < 0 have no value', 'x ≠ 0, y > 0', f'{out} of 3 refused', out == 3)
    row('tk-explog', '100e^(0.05t) = 200', K.L(p['examples'][0]['a'], 'en'), f'{20 * math.log(2):.2f}', f'{20 * math.log(2):.2f}' in K.L(p['examples'][0]['a'], 'en'))
    row('tk-explog', 'e^(3x) = 5', K.L(p['practice'][0][2], 'en'), f'{math.log(5) / 3:.3f}', f'{math.log(5) / 3:.3f}' in K.L(p['practice'][0][2], 'en'))
    p = src['tk-prop']
    wind = lambda v, r, rho=1.2, cp=.4: cp * .5 * rho * math.pi * r * r * v**3  # noqa: E731
    for item, pub, val in (('wind speed 5 to 10 m/s, same air and area', p['examples'][0]['a'], ('8', wind(10, 1) / wind(5, 1))), ('gravity one quarter', p['examples'][1]['a'], ('2R', math.sqrt(4))),
                           ('pendulum four times longer', p['practice'][0][2], ('= 2', (2 * math.pi * math.sqrt(4 / 9.81)) / (2 * math.pi * math.sqrt(1 / 9.81)))),
                           ('turbine radius doubled', p['practice'][2][2], ('4', wind(5, 2) / wind(5, 1))), ('mass on a spring times four', p['practice'][3][2], ('= 2', math.sqrt(4 / 9) / math.sqrt(1 / 9)))):
        s = K.L(pub, 'en'); row('tk-prop', item, s, f'{val[1]:g}', val[0] in s and abs(val[1] - float(re.search(r'\d', val[0])[0])) < 1e-9)
    row('tk-prop', 'the factor 4 needs the same air and wind', 'stated', f'{wind(5, 2, rho=.6) / wind(5, 1):g} in air half as dense', wind(5, 2, rho=.6) / wind(5, 1) != 4)
    row('tk-prop', 'the pendulum law fails for wide swings', 'small swings', '18% longer at 90°', abs(2 / math.pi * integral(lambda u: 1 / math.sqrt(1 - .5 * math.sin(u)**2), 0, math.pi / 2) - 1.18034) < 1e-4)
    p = src['tk-antideriv']
    row('tk-antideriv', 'displacement for v = 4t − t², 0 to 3 s', p['examples'][1]['a'], f'{integral(lambda t: 4 * t - t * t, 0, 3):.6f}', p['examples'][1]['a'] == '9 m' and abs(integral(lambda t: 4 * t - t * t, 0, 3) - 9) < 1e-9)
    row('tk-antideriv', 'the start x₀ is not part of the displacement', 'Δx', 'x(3) − x(0) = 9 for any x₀', (5 + 9) - 5 == 9 and p['examples'][1]['steps'][0].startswith('Δx'))
    row('tk-antideriv', 'stretching a spring, k = 50 N/m, 0.20 m', p['practice'][2][2], f'{integral(lambda x: 50 * x, 0, .2):.4f} J', '1.0 J' in p['practice'][2][2] and abs(integral(lambda x: 50 * x, 0, .2) - 1) < 1e-9)
    row('tk-antideriv', 'work done by the spring itself', '−½kx²', f'{integral(lambda x: -50 * x, 0, .2):.4f} J', abs(integral(lambda x: -50 * x, 0, .2) + 1) < 1e-9)
    for n in (2, -2, .5, -.5):
        row('tk-antideriv', f'power rule, n = {n}, 1 to 3', 'tⁿ⁺¹/(n + 1)', f'{(3**(n + 1) - 1) / (n + 1):.6f}', abs(integral(lambda t: t**n, 1, 3) - (3**(n + 1) - 1) / (n + 1)) < 1e-8)
    row('tk-antideriv', '∫dt/t from −3 to −1', 'ln|t|', f'{-math.log(3):.6f}', abs(integral(lambda t: 1 / t, -3, -1) + math.log(3)) < 1e-8)
    row('tk-antideriv', '∫₀² (3t² + 1) dt', p['practice'][3][2], f'{integral(lambda t: 3 * t * t + 1, 0, 2):g}', p['practice'][3][2].endswith('= 10'))
    p = src['tk-heat']; en = lambda x: K.L(x, 'en')  # noqa: E731
    for item, pub, val in (('250.0 g of water, 20.0 to 30.0 °C', en(p['examples'][0]['a']), ('10.5 kJ', 250 * 4.184 * 10 / 1000, 1)), ('metal in water', en(p['examples'][1]['a']), ('0.44 ', 100 * 4.184 * 2 / (25 * 76), 2)),
                           ('500 J into 25.0 g of water', en(p['practice'][0][2]), ('4.78 ', 500 / (25 * 4.184), 2)), ('200 J released', en(p['practice'][1][2]), ('−200', -200, 0)),
                           ('1500 J into 50.0 g of metal', en(p['practice'][2][2]), ('1.5 ', 1500 / (50 * 20), 1)), ('4.184 kJ into 100.0 g of water', en(p['practice'][3][2]), ('30.0 ', 20 + 4184 / (100 * 4.184), 1))):
        row('tk-heat', item, pub, f'{val[1]:.6g}', val[0] in pub and f'{val[1]:.{val[2]}f}'.replace('-', '−') == val[0].split()[0])
    row('tk-heat', 'q₁ + q₂ for the metal example', '0', '0', abs(25 * (836.8 / 1900) * (24 - 100) + 100 * 4.184 * 2) < 1e-9)
    cup = 100 * 4.184 * 2 + 40 * 2   # a cup that takes 40 J per degree
    row('tk-heat', 'a cup that takes up heat changes the answer', 'add a term', f'{cup / 1900:.2f} instead of 0.44', f'{cup / 1900:.2f}' != '0.44')
    for i in K.IDS:
        for n, g in enumerate(K.LANGS):
            t = text(src[i], g).replace('\u200f', '').replace('\u00a0', ' ')
            miss = [x for x in NEED[i] if x not in t] + [w[n] for w in WORDS.get(i, []) if w[n] not in t]
            row(i, f'conditions and results in {g}', f'{len(NEED[i]) + len(WORDS.get(i, []))} lines', 'missing: ' + '; '.join(miss) if miss else 'all there', not miss)


def inventory(pg):
    return {p: {g: list(ids) for g, ids in v.items()} for p, v in sorted(pg.items())}


def page_problems(s, page, lang, src):
    """problems of one inlined page"""
    import tplus
    out = [f'{pid} {n}: {(a or "")[:90]!r} / {(b or "")[:90]!r}' for pid in K.IDS if (page, pid) not in K.OTHER and K.span(s, pid) for n, a, b in K.compare(s, page, lang, pid, src)]
    own = K.norm(' '.join(s[slice(*K.span(s, i))] for i in K.IDS if (page, i) not in K.OTHER and K.span(s, i)))
    out += [f'withdrawn line: {x}' for x in OLD if x in own] + [f'withdrawn line elsewhere on the page: {x}' for x in OLD[:2] if x in K.norm(s[s.index('<main'):]) and x not in own]
    if lang in K.RTL:
        for pid in K.IDS:
            if (page, pid) not in K.OTHER and (z := K.span(s, pid)):
                x = s[z[0]:z[1]]
                for n, a, b in K.slots(x):
                    t = x[a:b]
                    if n not in ('math', 'eq') and '<sub>' not in t and t.count('<bdi') < tplus.bidi_html('<p>' + re.sub(r'</?bdi[^>]*>', '', t).replace('\u00a0', ' ') + '</p>').count('<bdi'):
                        out.append(f'{pid} {n}: a formula without its left-to-right mark')
    return out


BUILDERS = {'struct': 'Aerospace_Structures', 'perf': 'Aircraft_Performance', 'fluids': 'Fluid_Mechanics', 'aero1': 'Aerodynamics_I', 'numerics': 'Numerical_Methods', 'probstat': 'Probability_Statistics', 'orbit': 'Orbital_Mechanics',
            'prop': 'Propulsion', 'heat': 'Heat_Transfer', 'scdesign': 'Spacecraft_Design', 'avionics': 'Avionics_Systems_Engineering', 'sustain': 'Sustainable_Aviation'}
TOOLS = {'fdc': 'Flight_Dynamics_Controls', 'circuits': 'Circuits', 'statics': 'Statics', 'mom': 'Mechanics_of_Materials', 'dynamics': 'Dynamics', 'phys2': 'Physics_II', 'phys1': 'Physics_I', 'calc2': 'Calculus_II', 'chem1': 'General_Chemistry_I'}
ONE = r'''
import sys, json
sys.path[:0] = ['scripts', 'scripts/courses']
kind, cid = sys.argv[1:3]
sys.argv = [sys.argv[0]]
if kind == 'build':
    m = __import__(cid + '_plus.build', fromlist=['x']); P = m.panels()
elif kind == 'thermo':
    from thermo_plus import wrapup as m; P = m.panels()
else:
    P = __import__(cid + '_plus.toolkit', fromlist=['x']).PANELS
print('\x02' + json.dumps([p for p in P if p['id'] in ('tk-explog', 'tk-prop', 'tk-antideriv', 'tk-heat')], ensure_ascii=False))
'''


def builder_problems(kind, cid, page, src, langs):
    r = subprocess.run([sys.executable, '-c', ONE, kind, cid], cwd=K.ROOT, capture_output=True, text=True)
    if '\x02' not in r.stdout:
        return ['does not load: ' + r.stderr.strip().splitlines()[-1][:200]], 0
    P, out = json.loads(r.stdout.split('\x02')[1]), []
    if cid == 'calc2':
        P = [p for p in P if p['id'] == 'tk-explog']
    flat = lambda x, g: K.norm(K.render(x, g, 'point')).replace('_', '')  # noqa: E731
    for p in P:
        want = K.texts(K.with_extra(src[p['id']], page), None); got = K.texts(p, None)
        if set(want) != set(got) or p['tex'] != src[p['id']]['tex']:
            out.append(f'{p["id"]}: other lines or another formula'); continue
        for k in want:
            for g in langs:
                if flat(want[k], g) != flat(got[k], g):
                    out.append(f'{p["id"]} {k} {g}: {flat(got[k], g)[:80]!r}')
    return out, len(P)


def run():
    src = K.canon()
    science(src)
    pg = K.pages(); inv = inventory(pg)
    if '--write-inventory' in sys.argv:
        INV.write_text(json.dumps(inv, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    known = json.loads(INV.read_text(encoding='utf-8'))
    row('inventory.json', 'pages that hold a general panel', f'{sum(map(len, known.values()))} pages, {len(known)} courses', f'{sum(map(len, inv.values()))} pages, {len(inv)} courses', known == inv)
    total = 0
    for page, langs in pg.items():
        for lang, ids in langs.items():
            s = K.inline(K.path(page, lang).read_text(encoding='utf-8')); pr = page_problems(s, page, lang, src); total += len(ids)
            row(f'{page}, {lang}', ', '.join(ids), 'as the source', 'as the source' if not pr else ' | '.join(pr[:4]), not pr)
    for kind, group in (('build', BUILDERS), ('thermo', {'thermo': 'Thermodynamics'}), ('tool', TOOLS)):
        for cid, page in group.items():
            pr, n = builder_problems(kind, cid, page, src, ['en'] if kind == 'build' else K.LANGS)
            row(f'{cid} builder', f'{n} panels after all course changes', 'as the source', 'as the source' if not pr else ' | '.join(pr[:4]), not pr and n)
    missing = sorted(set(pg) - set(BUILDERS.values()) - set(TOOLS.values()) - {'Thermodynamics'})
    row('builders', 'every course with a panel has its builder in this gate', 'none left out', ', '.join(missing) or 'none left out', not missing)
    return src, total


def plants(src):
    """damaged copies: each must be caught"""
    import copy
    got, names = 0, []

    def page_plant(name, page, lang, old, new):
        nonlocal got
        s = K.inline(K.path(page, lang).read_text(encoding='utf-8')); assert old in s, (name, old)
        names.append(name); hit = bool(page_problems(s.replace(old, new), page, lang, src)); got += hit
        if not hit:
            bad.append('planted error not caught: ' + name)

    def source_plant(name, pid, change):
        nonlocal got
        keep = rows[:], bad[:]; c = copy.deepcopy(src); change(c[pid]); names.append(name)
        science(c); hit = len(bad) > len(keep[1]); rows[:], bad[:] = keep; got += hit
        if not hit:
            bad.append('planted error not caught: ' + name)
    page_plant('the unrestricted log answer', 'Heat_Transfer', 'es', '2 ln|x| + ½ ln y', '2 ln x + ½ ln y')
    page_plant('a power rule without its exception', 'Statics', 'en', ' + C (n ≠ −1)', ' + C')
    page_plant('a heat balance without its conditions', 'Thermodynamics', 'it', 'Si trascurano così', 'Si considerano così')
    page_plant('a turbine without its power coefficient', 'Dynamics', 'fr', 'avec le même coefficient de puissance', 'avec la même hauteur')
    page_plant('a formula replaced', 'General_Chemistry_I', 'en', K.katex(src['tk-heat']['tex']), K.katex('q=mc\\,\\Delta T'))
    page_plant('a formula without its left-to-right mark', 'Aircraft_Performance', 'he', '<bdi dir="ltr">ln(aʳ) = r ln a</bdi>', 'ln(aʳ) = r ln a')
    page_plant('a course paragraph lost', 'Orbital_Mechanics', 'ar', K.EXTRAS['Orbital_Mechanics']['tk-prop']['ar'], '')
    source_plant('a wrong sign for the spring', 'tk-antideriv', lambda p: p['explain'][1].update(he=p['explain'][1]['he'].replace('−½kx²', '½kx²')))
    source_plant('a wrong specific heat', 'tk-heat', lambda p: p['examples'][1].update(a='c = 0.46 J/(g·°C)'))
    source_plant('a log rule without its domain', 'tk-explog', lambda p: p['practice'].__setitem__(1, ({g: 'ln(x²√y)' for g in K.LANGS}, '√y = y^(1/2)', '2 ln x + ½ ln y')))
    known = json.loads(INV.read_text(encoding='utf-8')); known.pop('Circuits'); names.append('a course that is not in the inventory')
    got += known != inventory(K.pages())
    return got, len(names)


if __name__ == '__main__':
    src, total = run()
    got, n = plants(src) if not bad else (0, 0)
    if '--table' in sys.argv:
        print('| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|')
        for a, b, c, d, ok in rows:
            print('| ' + ' | '.join(x.replace('|', '\\|') for x in (a, b, c, d)) + f' | {"Pass" if ok else "Fail"} | {"None" if ok else "Yes"} |')
    for b in bad:
        print('PROBLEM', b[:600])
    print(f'{len(rows)} rows, {total} published panels, {len(bad)} problems; {got} of {n} planted errors caught')
    sys.exit(bool(bad))
