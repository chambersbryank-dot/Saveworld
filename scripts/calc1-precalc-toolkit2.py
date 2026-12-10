#!/usr/bin/env python3
"""Calculus I: Precalculus Toolkit, Part 2 (Dec 10, 2026), all six languages.

Adds five panels to the existing "Additional Studies: Precalculus Toolkit" (#precalc-toolkit): radians, the unit circle, trig
identities, inverse functions, exponential functions. Each has a short explanation, a key-idea formula (lazy KaTeX), 2 worked
examples, 4 practice problems (hint + reveal answer), 1 common mistake, and a "Go deeper in the textbook" line that is PLAIN TEXT
plus a clickable superscript to the numbered APA 7 Sources entry (rule of Dec 9: never a direct openstax.org link in the body).
Also adds "Need a refresher?" links at the top of Units 4 and 5 (trig panels) and Unit 6 (inverse and exponential panels).
Content: scripts/courses/calc1_plus/toolkit2_a.py and toolkit2_b.py (original Saving Planets material, no OpenStax text).
Answer checks: scripts/calc1-toolkit2-check.py. Run scripts/calc1-lazy-katex.py afterwards (formulas wait in <template>).
Needs KaTeX for node: NODE_PATH=<dir with node_modules/katex> (same KaTeX version as the page markup, 0.19.x).
Idempotent: skips pages that already have #tk-radians.
"""
import importlib.util, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts' / 'courses'))
spec = importlib.util.spec_from_file_location('t1', ROOT / 'scripts' / 'calc1-precalc-toolkit.py')
T1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(T1)
from calc1_plus.toolkit2_a import PANELS_A  # noqa: E402
from calc1_plus.toolkit2_b import PANELS_B  # noqa: E402
PANELS2 = PANELS_A + PANELS_B
LANGS = T1.LANGS
UI, esc, fill, render, cite_tag = T1.UI, T1.esc, T1.fill, T1.render, T1.cite_tag
KTX2 = dict(zip([p['tex'] for p in PANELS2], T1.katex([p['tex'] for p in PANELS2])))

REF = {  # "Need a refresher?" sentences; {a}, {b}, {c} are links to the panels
 'trig': {
  'en': 'Need a refresher? Review {a}, {b} and {c} in the Precalculus Toolkit.',
  'fr': 'Besoin d’un rappel ? Révisez {a}, {b} et {c} dans la boîte à outils de précalcul.',
  'es': '¿Necesitas un repaso? Revisa {a}, {b} y {c} en la caja de herramientas de precálculo.',
  'ar': 'هل تحتاج إلى مراجعة؟ راجع {a} و{b} و{c} في أدوات ما قبل التفاضل والتكامل.',
  'he': 'צריכים רענון? חזרו על {a}, {b} ו{c} בארגז הכלים לקדם־חדו״א.',
  'it': 'Ti serve un ripasso? Rivedi {a}, {b} e {c} negli strumenti di precalcolo.'},
 'inv': {
  'en': 'Need a refresher? Review {a} and {b} in the Precalculus Toolkit.',
  'fr': 'Besoin d’un rappel ? Révisez {a} et {b} dans la boîte à outils de précalcul.',
  'es': '¿Necesitas un repaso? Revisa {a} y {b} en la caja de herramientas de precálculo.',
  'ar': 'هل تحتاج إلى مراجعة؟ راجع {a} و{b} في أدوات ما قبل التفاضل والتكامل.',
  'he': 'צריכים רענון? חזרו על {a} ו{b} בארגז הכלים לקדם־חדו״א.',
  'it': 'Ti serve un ripasso? Rivedi {a} e {b} negli strumenti di precalcolo.'}}
LINK = {  # link texts
 'tk-radians': {'en': 'radians', 'fr': 'les radians', 'es': 'los radianes', 'ar': 'الراديان', 'he': 'רדיאנים', 'it': 'i radianti'},
 'tk-unitcircle': {'en': 'the unit circle', 'fr': 'le cercle trigonométrique', 'es': 'la circunferencia unidad', 'ar': 'دائرة الوحدة', 'he': 'מעגל היחידה', 'it': 'la circonferenza goniometrica'},
 'tk-identities': {'en': 'trig identities', 'fr': 'les identités trigonométriques', 'es': 'las identidades trigonométricas', 'ar': 'المتطابقات المثلثية', 'he': 'זהויות טריגונומטריות', 'it': 'le identità trigonometriche'},
 'tk-inverse': {'en': 'inverse functions', 'fr': 'les fonctions réciproques', 'es': 'las funciones inversas', 'ar': 'الدوال العكسية', 'he': 'פונקציות הפוכות', 'it': 'le funzioni inverse'},
 'tk-exponential': {'en': 'exponential functions', 'fr': 'les fonctions exponentielles', 'es': 'las funciones exponenciales', 'ar': 'الدوال الأسية', 'he': 'פונקציות מעריכיות', 'it': 'le funzioni esponenziali'}}
PLACES = {'u4': ('trig', ['tk-radians', 'tk-unitcircle', 'tk-identities']), 'u5': ('trig', ['tk-radians', 'tk-unitcircle', 'tk-identities']),
          'u6': ('inv', ['tk-inverse', 'tk-exponential'])}


def panel_html(lang, p, lab, keys):
    ui = UI[lang]
    b = [f'<details class="crs-deeper crs-tk" id="{p["id"]}"><summary class="btn"><h3>{esc(p["title"][lang])}</h3></summary><div class="crs-tk-body">']
    b += [f'<p>{fill(lang, e)}</p>' for e in p['explain']]
    b.append(f'<h4>{esc(ui["key"])}</h4><figure class="crs-eq"><div class="crs-math">{KTX2[p["tex"]]}</div><p class="crs-eqtext" dir="ltr">{esc(p["textx"])}</p></figure>')
    b.append(f'<h4>{lab["worked"]}</h4>')
    for n, e in enumerate(p['examples'], 1):
        steps = ''.join(f'<li>{fill(lang, st)}</li>' for st in e['steps'])
        b.append(f'<div class="crs-card crs-worked"><p class="crs-q"><strong>{esc(ui["ex"])} <bdi dir="ltr">{n}</bdi></strong> {fill(lang, e["q"])}</p>'
                 f'<details><summary class="btn">{lab["steps"]}</summary><ol>{steps}</ol>'
                 f'<p class="crs-ans"><strong>{lab["ans"]}</strong> {fill(lang, e["a"])}</p></details></div>')
    b.append(f'<h4>{lab["prac"]}</h4><p>{lab["work"]}</p><ol class="crs-prac">')
    for q in p['practice']:
        b.append(f'<li><p>{fill(lang, q["q"])}</p><details><summary class="btn">{lab["hint"]}</summary><p>{fill(lang, q["h"])}</p></details>'
                 f'<details><summary class="btn">{lab["show"]}</summary><p>{fill(lang, q["a"])}</p></details></li>')
    b.append('</ol>')
    m, t = p['mistake']
    wrong, right = t[lang]
    b.append(f'<ul class="crs-mis"><li><p><span class="crs-x">{esc(ui["mis"])}</span> {render(lang, wrong, m)}</p>'
             f'<p><span class="crs-ok">{esc(ui["fix"])}</span> {render(lang, right, m)}</p></li></ul>')
    # Dec 9 rule (Bryan): plain text + clickable superscript to the numbered Sources entry; never a direct openstax.org link.
    b.append(f'<p class="crs-tk-deeper"><strong>{esc(ui["deeper"])}:</strong> '
             f'<bdi dir="ltr">{esc(p["link"])}</bdi>{esc(ui["eng"])}.{cite_tag(keys[p["url"]])}</p>')
    b.append('</div></details>')
    return ''.join(b)


def transform(lang):
    f = ROOT / ('Calculus_I.html' if lang == 'en' else f'{lang}/Calculus_I.html')
    s = f.read_text(encoding='utf8')
    if 'id="tk-radians"' in s:
        print(lang, 'already has Part 2'); return
    assert 'id="precalc-toolkit"' in s, 'Part 1 missing'
    a = s.index('<ol class="crs-sources-list">'); b = s.index('</ol>', a)
    bodies = {m.group(1): m.group(2) for m in T1.LI.finditer(s[a:b])}
    keys = {}
    for p in PANELS2:
        if p['url'] in keys: continue
        ks = [k for k, v in bodies.items() if f'href="{p["url"]}"' in v]
        assert len(ks) == 1, (p['url'], ks)
        keys[p['url']] = ks[0]
    lab = T1.page_labels(s)
    panels = ''.join(panel_html(lang, p, lab, keys) for p in PANELS2)
    i = s.index('id="precalc-toolkit"'); j = s.index('</section></details><p class="sol-top">', i)
    s = s[:j] + panels + s[j:]
    joiner = ''
    for u, (kind, ids) in PLACES.items():
        links = {k: f'<a href="#{pid}">{esc(LINK[pid][lang])}</a>' for k, pid in zip('abc', ids)}
        sent = REF[kind][lang]
        for k, v in links.items(): sent = sent.replace('{' + k + '}', v)
        # the sentence text itself is plain; only the link texts and Latin names need escaping, done above
        para = f'<p class="crs-refresh">{sent}</p>'
        i = s.index(f'<section class="crs-unit" id="{u}"'); k = s.index('<p class="crs-kicker">', i); k = s.index('</p>', k) + 4
        s = s[:k] + para + s[k:]
    s, nsrc, ncit = T1.renumber(lang, s)
    f.write_text(s, encoding='utf8')
    print(lang, 'panels', len(PANELS2), 'sources', nsrc, 'citations', ncit)


if __name__ == '__main__':
    for lg in LANGS:
        transform(lg)
