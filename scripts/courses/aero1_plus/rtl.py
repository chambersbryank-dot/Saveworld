#!/usr/bin/env python3
"""Right-to-left display repairs for Aerodynamics I. Numbers and wording stay as they are.

    python3 scripts/courses/aero1_plus/rtl.py           repair the Arabic and Hebrew pages and banks
    python3 scripts/courses/aero1_plus/rtl.py --check   fail if a coordinate, a freestream symbol or a lab quantity can reorder or split
    python3 scripts/courses/aero1_plus/rtl.py --plant   each planted defect must fail the check
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PAGE = 'Aerodynamics_I.html'
HOLD = re.compile(
    r'<bdi\b[^>]*>.*?</bdi>|<p class="crs-eqtext"[^>]*>.*?</p>|<template\b.*?</template>|<script\b.*?</script>|<style\b.*?</style>',
    re.S,
)
QTY = (
    '0.15 m',
    'α = 5°',
    'V = 30 m/s',
    'ρ = 1.20 kg/m³',
    'μ = 1.80 × 10⁻⁵ kg/(m·s)',
    'a = 343 m/s',
)
FORMULA = 'Γ = −∮V·ds'
SYM = re.compile(r'(?<![A-Za-z])[pVq]∞')
COORD = '(1, 2)'
NOWRAP = '.crs-quizapp bdi,.crs-deck bdi{white-space:nowrap}'


def nbsp(text, html):
    return text.replace(' ', '&nbsp;' if html else '\u00a0')


def lab_list(html):
    sep = '، ' if '،' in html else ', '
    inner = sep.join(nbsp(q, True) for q in QTY)
    return f'<bdi dir="ltr">{inner}</bdi>'


def outside(html, fn):
    parts = HOLD.split(html)
    held = HOLD.findall(html)
    out = []
    for i, part in enumerate(parts):
        out.append(fn(part))
        if i < len(held):
            out.append(held[i])
    return ''.join(out)


def fix_page(html, lang):
    if lang not in ('ar', 'he'):
        return html

    def text(part):
        part = part.replace(COORD, f'<bdi dir="ltr">{COORD}</bdi>')
        return SYM.sub(lambda m: f'<bdi dir="ltr">{m[0]}</bdi>', part)

    html = outside(html, text)
    if lang == 'ar':
        old = '، '.join(f'<bdi dir="ltr">{q}</bdi>' for q in QTY)
        if old in html:
            html = html.replace(old, lab_list('،'), 1)
    else:
        old = f'<bdi dir="ltr">{", ".join(QTY)}</bdi>'
        if old in html:
            html = html.replace(old, lab_list(','), 1)
        elif lab_list(',') not in html and f'<bdi dir="ltr">{", ".join(nbsp(q, True) for q in QTY)}</bdi>' not in html:
            pass
    html = html.replace(nbsp(FORMULA, True), FORMULA)
    html = html.replace(f'<bdi dir="ltr">{FORMULA}</bdi>', f'<bdi dir="ltr" style="white-space:nowrap">{FORMULA}</bdi>')
    if NOWRAP not in html:
        html = html.replace('<style id="aero1-check-style">', '<style id="aero1-check-style">' + NOWRAP, 1)
    return html


def fix_text(s):
    def bare(part):
        part = part.replace(COORD, f'\u2066{COORD}\u2069')
        return SYM.sub(lambda m: f'\u2066{m[0]}\u2069', part)

    parts = re.split(r'(\u2066[^\u2069]*\u2069)', s)
    s = ''.join(p if i % 2 else bare(p) for i, p in enumerate(parts))
    return s.replace(nbsp(FORMULA, False), FORMULA)


def fix_bank(v):
    if isinstance(v, str):
        return fix_text(v)
    if isinstance(v, dict):
        return {k: fix_bank(x) for k, x in v.items()}
    if isinstance(v, list):
        return [fix_bank(x) for x in v]
    return v


def apply(root=ROOT):
    for lang in ('ar', 'he'):
        path = root / lang / PAGE
        path.write_text(fix_page(path.read_text(encoding='utf-8'), lang), encoding='utf-8')
        for n in range(1, 11):
            bank = root / f'assets/courses/aero1/u{n}.{lang}.json'
            data = json.loads(bank.read_text(encoding='utf-8'))
            bank.write_text(json.dumps(fix_bank(data), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def page_bare(html):
    main = html[html.index('<main'):html.index('id="sources"')]
    kept = []
    for part in HOLD.split(main):
        kept.append(re.sub(r'<[^>]+>', ' ', part))
    return ' '.join(kept)


def check_page(html, lang):
    bad = []
    bare = page_bare(html)
    if COORD in bare:
        bad.append(f'{lang}: the point (1, 2) is outside an isolate')
    for m in SYM.finditer(bare):
        bad.append(f'{lang}: freestream symbol outside an isolate: {m[0]}')
    sample = lab_list('،' if lang == 'ar' else ',')
    if sample not in html:
        bad.append(f'{lang}: the lab sample list is not one isolate with each quantity kept together')
    if lang == 'ar' and f'<bdi dir="ltr">{QTY[0]}</bdi>، <bdi dir="ltr">{QTY[1]}</bdi>' in html:
        bad.append(f'{lang}: a lab sample value is still its own isolate')
    if f'<bdi dir="ltr" style="white-space:nowrap">{FORMULA}</bdi>' not in html:
        bad.append(f'{lang}: {FORMULA} can break inside the isolate')
    if NOWRAP not in html:
        bad.append(f'{lang}: quiz and card formulas can break inside an isolate')
    return bad


def check_bank(text, name):
    bad = []
    bare = re.sub(r'\u2066[^\u2069]*\u2069', ' ', text)
    if COORD in bare:
        bad.append(f'{name}: the point (1, 2) is outside an isolate')
    for m in SYM.finditer(bare):
        bad.append(f'{name}: freestream symbol outside an isolate: {m[0]}')
    if FORMULA in text and f'\u2066{FORMULA}\u2069' not in text:
        bad.append(f'{name}: {FORMULA} is split across isolates')
    return bad


def check(root=ROOT):
    bad = []
    for lang in ('ar', 'he'):
        bad += check_page((root / lang / PAGE).read_text(encoding='utf-8'), lang)
        for n in range(1, 11):
            path = root / f'assets/courses/aero1/u{n}.{lang}.json'
            bad += check_bank(path.read_text(encoding='utf-8'), path.name)
    return bad


def plant(root=ROOT):
    """each planted defect must be reported"""
    cases = []
    he = (root / 'he' / PAGE).read_text(encoding='utf-8')
    ar = (root / 'ar' / PAGE).read_text(encoding='utf-8')
    bank = (root / 'assets/courses/aero1/u4.ar.json').read_text(encoding='utf-8')
    cases.append(('coordinate left outside its isolate', check_page(he.replace(f'<bdi dir="ltr">{COORD}</bdi>', COORD, 1), 'he')))
    cases.append(('freestream symbol left outside its isolate', check_page(ar.replace('<bdi dir="ltr">p∞</bdi>', 'p∞', 1), 'ar')))
    cases.append(('lab quantity free to split', check_page(he.replace('0.15&nbsp;m', '0.15 m', 1), 'he')))
    cases.append(('Arabic lab values split into separate isolates', check_page(ar.replace(lab_list('،'), '، '.join(f'<bdi dir="ltr">{q}</bdi>' for q in QTY), 1), 'ar')))
    cases.append(('circulation formula free to break', check_page(ar.replace(NOWRAP, '', 1), 'ar')))
    missed = [name for name, bad in cases if not bad]
    return missed, cases


def main():
    if '--plant' in sys.argv:
        missed, cases = plant()
        for name, bad in cases:
            print(('found' if bad else 'NOT FOUND'), '-', name, '->', (bad or [''])[0])
        if missed:
            print('planted error not caught:', ', '.join(missed))
            sys.exit(1)
        return
    if '--check' in sys.argv:
        bad = check()
        print('\n'.join(bad) or 'aero1 rtl: 0 problems')
        sys.exit(bool(bad))
    apply()
    bad = check()
    print('\n'.join(bad) or 'aero1 rtl: repaired, 0 problems')
    sys.exit(bool(bad))


if __name__ == '__main__':
    main()
