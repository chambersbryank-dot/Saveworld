#!/usr/bin/env python3
"""AMD-ARGO-001 regression check for the public Argo copy (Dec 31, 2026).

A standard Argo float works on a 10-day cycle and drifts for about 9 of those days near 1,000 m (https://argo.ucsd.edu/how-do-floats-work/).
Fails if "drifts for 10 days" returns, in any of the six languages, on a page or in a translation memory; or if an Argo page does not give both
the 10-day cycle and the 9 days near 1,000 m, with that source linked. Planted old wording must be caught.
Teacher-sheet files have their own ledger and checks.
Run from the repo root:  python3 scripts/argo-cycle-check.py      Exit 0 = pass, 1 = fail."""
import glob
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'https://argo.ucsd.edu/how-do-floats-work/'
OLD = {'en': r'\bdrift(?:s|ing)? for (?:about )?10 days', 'fr': r'dériv\w+ (?:pendant )?(?:environ )?10 jours', 'es': r'\bderiva\w* (?:durante )?(?:unos )?10 días', 'it': r'alla deriva per (?:circa )?10 giorni',
       'ar': r'تنجرف (?:نحو |لمدة )?10 أيام', 'he': r'נסחפים (?:כ-)?10 ימים'}
NEW = {'en': (r'10-day cycle', r'about 9 days near 1,000 m'), 'fr': (r'cycle standard de 10 jours', r'environ 9 jours vers 1 000 m'), 'es': (r'ciclo estándar de 10 días', r'unos 9 días cerca de los 1\.000 m'),
       'it': (r'ciclo standard di 10 giorni', r"circa 9 giorni vicino ai 1\.000 m"), 'ar': (r'دورة قياسية مدتها 10 أيام', r'نحو 9 أيام قرب عمق 1,000 م'), 'he': (r'מחזור רגיל של 10 ימים', r'כ-9 ימים בעומק של כ-1,000 מ')}


def old(text):
    text = re.sub(r'[\u00a0\u202f]', ' ', html.unescape(text))
    return [g for g, p in OLD.items() if re.search(p, text)]


def main():
    bad = []
    files = [f for g in ('', 'fr/', 'es/', 'ar/', 'it/', 'he/') for f in sorted(glob.glob(os.path.join(ROOT, g + '*.html')))] + sorted(glob.glob(os.path.join(ROOT, 'i18n/*.json')))
    for f in files:
        with open(f, encoding='utf-8') as h:
            s = h.read()
        if 'Argo' in s and (hit := old(s)):
            bad.append(f'{os.path.relpath(f, ROOT)}: a float "drifts for 10 days" ({", ".join(hit)})')
    for g, need in NEW.items():
        name = 'Argo.html' if g == 'en' else f'{g}/Argo.html'
        with open(os.path.join(ROOT, name), encoding='utf-8') as h:
            s = re.sub(r'[\u00a0\u202f]', ' ', html.unescape(h.read()))
        bad += [f'{name}: missing "{p}"' for p in need if not re.search(p, s)] + ([] if URL in s else [f'{name}: source {URL} not linked'])
    plants = ('drift for 10 days between reports', 'dérivent 10 jours', 'derivan 10 días', 'vanno alla deriva per 10 giorni', 'وتنجرف 10 أيام', 'ונסחפים 10 ימים')
    bad += [f'planted old wording not caught: {p}' for p in plants if not old(p)]
    for b in bad:
        print('ARGO', b)
    print(f'AMD-ARGO-001 check: {"FAIL" if bad else "pass"} ({len(files)} files, {len(plants)} planted old lines)')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
