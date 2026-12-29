#!/usr/bin/env python3
"""PAPA-001 regression check (Dec 29, 2026).

Fails if the retiring monument page https://www.papahanaumokuakea.gov/about/ or the outdated
"three co-trustees" statement (English or its fr/es/ar/it/he equivalents) appears in any
Papahanaumokuakea topic page (en, ar, es, fr, he, it) or in a page generator / translation
memory (scripts/batch-1019-content.py, scripts/i18n-batch-1019.py, i18n/*.json).
Teacher-sheet files (data/teacher-sheets, assets/teacher-sheets, docs/tes) are out of scope.
Also requires the English Who card and each translated Who card to state four co-trustees.
Run from the repo root:  python3 scripts/papa-001-check.py      Exit 0 = pass, 1 = fail.
"""
import glob, html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ['ar', 'es', 'fr', 'he', 'it']
TOPIC = ['Papahanaumokuakea.html'] + [f'{l}/Papahanaumokuakea.html' for l in LANGS]

OLD_URL = re.compile(r'papahanaumokuakea\.gov/about', re.I)
THREE = {
    'en': re.compile(r'\bthree\s+co[-\s]?trustees\b', re.I),
    'fr': re.compile(r'\btrois\s+co[-\s]?administrat\w*', re.I),
    'es': re.compile(r'\btres\s+co[-\s]?fiduciari\w*', re.I),
    'it': re.compile(r'\btre\s+co[-\s]?fiduciari\w*', re.I),
    'ar': re.compile(r'ثلاثة\s+أمناء'),
    'he': re.compile(r'שלושה\s+נאמנים'),
}
FOUR = {
    'en': re.compile(r'\bFour co-trustees\b'),
    'fr': re.compile(r'\bQuatre entités administrent conjointement\b'),
    'es': re.compile(r'\bCuatro entidades administran conjuntamente\b'),
    'it': re.compile(r'\bQuattro enti amministrano congiuntamente\b'),
    'ar': re.compile(r'أربع جهات'),
    'he': re.compile(r'ארבעה גופים'),
}


def generators():
    files = ['scripts/batch-1019-content.py', 'scripts/i18n-batch-1019.py']
    files += sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, 'i18n', '*.json')))
    return [f for f in files if os.path.exists(os.path.join(ROOT, f))]


def visible(text):
    return html.unescape(re.sub(r'<[^>]+>', ' ', text))


def main():
    errors = []
    for f in TOPIC + generators():
        raw = open(os.path.join(ROOT, f), encoding='utf-8').read()
        n = len(OLD_URL.findall(raw))
        if n:
            errors.append(f'{f}: {n} reference(s) to the retiring papahanaumokuakea.gov/about')
        text = visible(raw) if f.endswith('.html') else raw
        for lang, rx in THREE.items():
            hits = rx.findall(text)
            if hits:
                errors.append(f'{f}: outdated "three co-trustees" ({lang}) x{len(hits)}')
    for f in TOPIC:
        lang = 'en' if '/' not in f else f.split('/')[0]
        raw = open(os.path.join(ROOT, f), encoding='utf-8').read()
        i = raw.find('id="solution"')
        sec = visible(raw[i:raw.find('</section>', i)]) if i >= 0 else ''
        if not FOUR[lang].search(sec):
            errors.append(f'{f}: Five W\'s section does not state four co-trustees ({lang})')
    if errors:
        print('PAPA-001 check: FAIL')
        for e in errors:
            print('  ', e)
        return 1
    print(f'PAPA-001 check: pass ({len(TOPIC)} topic pages, {len(generators())} generator/translation files)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
