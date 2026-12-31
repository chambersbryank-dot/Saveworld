#!/usr/bin/env python3
"""Template+ checklist (owner rule, Dec 14 2026): a course is finished only when it has every Template+ feature in all six
languages, or NOTES.md and scripts/courses/template_plus_exempt.json say why it can't.

    python3 scripts/template-plus-check.py                  table for every course page -> TEMPLATE_PLUS_STATUS.md
    python3 scripts/template-plus-check.py --strict calc1   exit 1 if that course misses a feature without a reason

Features and the markup that proves them (taken from Calculus I, the master):
  design         Calc I design: body class "cux", glance card, outline, "Unit N · Week" labels, language row (no drop-down)
  sources        numbered Sources list with back-links
  films          lecture films (crs-film) ; captions: numbered captions (crs-cap-n)
  tryit          "Try it" card in units ; refresh: "Need a refresher?" links
  quiz / cards   quiz app / flashcard deck whose unit banks hold 20+ items each (Calc I has 20 and 20)
  solving_guide  Solving Guide PDF link ; study_guide: Study Guide PDF link
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
def el(cls):
    """an element with this class (not the class name inside a <style> block)"""
    return re.compile(r'<[a-z][^>]*\bclass="(?:[^"]*\s)?' + re.escape(cls) + r'(?:\s[^"]*)?"')


def bank_ok(s, kind, need):
    """every unit's quiz/card bank (assets/courses/<id>/uN.<lang>.json, read by the quiz app) has at least `need` items"""
    srcs = re.findall(r'<div class="crs-' + ('quizapp' if kind == 'quiz' else 'deck') + r'"[^>]*data-src="([^"]+)"', s)
    if not srcs:
        return False
    for src in srcs:
        p = os.path.join(ROOT, re.sub(r'^(\.\./)+', '', src.split('?')[0]))
        if not os.path.exists(p) or len(json.load(open(p, encoding='utf8')).get(kind, [])) < need:
            return False
    return True


FEATS = {
    'design': lambda s: bool(re.search(r'<body class="[^"]*\bcux\b', s)) and bool(el('cux-glance').search(s)) and bool(el('cux-toc').search(s))
                         and bool(el('cux-wk').search(s)) and not el('cux-lang').search(s) and bool(el('spn-lt').search(s)),
    'sources': lambda s: bool(el('crs-sources-list').search(s)) and 'role="doc-backlink"' in s,
    'films': lambda s: bool(el('crs-film').search(s)),
    'captions': lambda s: bool(el('crs-cap-n').search(s)),
    'tryit': lambda s: bool(el('crs-tryit').search(s)),
    'refresh': lambda s: bool(el('crs-refresh').search(s)),
    'quiz': lambda s: bank_ok(s, 'quiz', 20),
    'cards': lambda s: bank_ok(s, 'cards', 20),
    'solving_guide': lambda s: 'id="solving-guide"' in s,
    'study_guide': lambda s: bool(re.search(r'href="[^"]*_Study_Guide[.\w]*\.pdf"', s)),
}


def path(page, lang):
    return os.path.join(ROOT, page if lang == 'en' else f'{lang}/{page}')


def status():
    ex = json.load(open(os.path.join(ROOT, 'scripts/courses/template_plus_exempt.json'), encoding='utf8'))
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        page = os.path.basename(f)
        s = open(f, encoding='utf8').read()
        m = re.search(r'<div class="crs" data-course="([^"]+)"', s)
        if not m:
            continue
        cid = m.group(1)
        if '_all' in ex.get(cid, {}):
            continue
        res = {}
        for k, test in FEATS.items():
            langs = [l for l in LANGS if os.path.exists(path(page, l)) and test(open(path(page, l), encoding='utf8').read())]
            res[k] = 'ok' if len(langs) == 6 else ('exempt' if k in ex.get(cid, {}) else (f'{len(langs)}/6' if langs else 'missing'))
        rows.append((cid, page, res))
    return rows, ex


def table(rows):
    head = '| Course | Page | ' + ' | '.join(FEATS) + ' | Done |\n|' + '---|' * (len(FEATS) + 3)
    lines = []
    for cid, page, res in rows:
        done = all(v in ('ok', 'exempt') for v in res.values())
        cell = {'ok': '✓', 'exempt': 'n/a', 'missing': '✗'}
        lines.append(f'| {cid} | {page} | ' + ' | '.join(cell.get(v, v) for v in res.values()) + f' | {"yes" if done else "no"} |')
    return head + '\n' + '\n'.join(lines)



def years(rows):
    """owner-approved status per year (scripts/courses/years.json); features alone never make a year complete"""
    p = os.path.join(ROOT, 'scripts', 'courses', 'years.json')
    if not os.path.exists(p):
        return ''
    feat = {page: all(v in ('ok', 'exempt') for v in res.values()) for _, page, res in rows}
    out = '## Years (owner approval)\n\n| Year | Status | Courses with every feature |\n|---|---|---|\n'
    for y in json.load(open(p, encoding='utf8'))['years']:
        st = y['status'].upper() if y['status'] == 'complete' else y['status']
        if y.get('approved'):
            st += f" (approved {y['approved']} by {y.get('by', 'owner')})"
        n = sum(feat.get(pg, False) for pg in y['pages'])
        out += f"| {y['name']} | {st} | {n} of {len(y['pages'])} |\n"
    return out

if __name__ == '__main__':
    rows, ex = status()
    if len(sys.argv) > 2 and sys.argv[1] == '--strict':
        bad = [(k, v) for cid, page, res in rows if cid == sys.argv[2] for k, v in res.items() if v not in ('ok', 'exempt')]
        print('\n'.join(f'{sys.argv[2]}: {k} {v}' for k, v in bad) or f'{sys.argv[2]}: every Template+ feature present')
        sys.exit(1 if bad else 0)
    done = sum(all(v in ('ok', 'exempt') for v in r[2].values()) for r in rows)
    out = ('# Template+ status\n\nGenerated by `python3 scripts/template-plus-check.py` (owner rule Dec 14 2026: every course gets every '
           'Template+ feature in all six languages, or a written reason in scripts/courses/template_plus_exempt.json). '
           '✓ = all six languages, ✗ = none, n/6 = some languages, n/a = exempt with a reason.\n\n'
           f'{done} of {len(rows)} courses have every feature.\n\n' + years(rows) + '\n## Courses\n\n' + table(rows) + '\n')
    open(os.path.join(ROOT, 'TEMPLATE_PLUS_STATUS.md'), 'w', encoding='utf8').write(out)
    print(out)
