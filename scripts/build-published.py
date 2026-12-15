#!/usr/bin/env python3
"""Nov 20 2026: where the free materials are officially published.

Verified listings only (each checked public on the platform before it is added; Tes and other
platforms are added only once their public listing URL is confirmed):
  OER Commons, Introduction to Aerospace Engineering (AERO 101), Nov 19 2026
  OER Commons, Propulsion (AERO 410), Nov 19 2026 (listing public, checked Dec 14 2026)
  OER Commons, Calculus I (MATH 110), Dec 13 2026 (listing public, checked Dec 14 2026)

Writes, in all six languages:
  index.html                         nothing: the home strip was removed Dec 14 2026 (owner); home_block() is kept for reference only
  About.html                         <!-- MILESTONES --> dated list, one li per entry
  Intro_to_Aerospace_Engineering.html, Propulsion.html, Calculus_I.html <!-- OERPUB --> small link in the license line

Idempotent. Run from the repo root. i18n-build ignores PUBLISHED and MILESTONES, so this
script fills those blocks in each language after translation. The AERO 101 sentence also
lives in i18n/courses/aero101.json for scripts/build-courses.py.
"""
import json, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
RTL = {'ar', 'he'}
OER = 'https://oercommons.org/courses/introduction-to-aerospace-engineering-aero-101'
OER410 = 'https://oercommons.org/courses/propulsion-aero-410'
OERCALC1 = 'https://oercommons.org/courses/calculus-i-math-110'

def bdi(name):
    return f'<bdi>{name}</bdi>'

# Platform name and the course code stay untranslated.
HOME = {
 'en': {'h': 'Our free materials are published on',
        'oer': f'{bdi("OER Commons")} — {bdi("AERO 101")}: Introduction to Aerospace Engineering',
        'oer410': f'{bdi("OER Commons")} — {bdi("AERO 410")}: Propulsion',
        'calc1': f'{bdi("OER Commons")} — {bdi("MATH 110")}: Calculus I'},
 'fr': {'h': 'Nos ressources gratuites sont publiées sur',
        'oer': f'{bdi("OER Commons")} — {bdi("AERO 101")}: Introduction à l’ingénierie aérospatiale',
        'oer410': f'{bdi("OER Commons")} — {bdi("AERO 410")}: Propulsion aérospatiale',
        'calc1': f'{bdi("OER Commons")} — {bdi("MATH 110")}: Analyse I'},
 'es': {'h': 'Nuestros materiales gratuitos están publicados en',
        'oer': f'{bdi("OER Commons")} — {bdi("AERO 101")}: Introducción a la ingeniería aeroespacial',
        'oer410': f'{bdi("OER Commons")} — {bdi("AERO 410")}: Propulsión',
        'calc1': f'{bdi("OER Commons")} — {bdi("MATH 110")}: Cálculo I'},
 'it': {'h': 'I nostri materiali gratuiti sono pubblicati su',
        'oer': f'{bdi("OER Commons")} — {bdi("AERO 101")}: Introduzione all’ingegneria aerospaziale',
        'oer410': f'{bdi("OER Commons")} — {bdi("AERO 410")}: Propulsione',
        'calc1': f'{bdi("OER Commons")} — {bdi("MATH 110")}: Analisi I'},
 'ar': {'h': 'موادنا المجانية منشورة على',
        'oer': f'{bdi("OER Commons")} — {bdi("AERO 101")}: مقدمة في هندسة الطيران والفضاء',
        'oer410': f'{bdi("OER Commons")} — {bdi("AERO 410")}: الدفع',
        'calc1': f'{bdi("OER Commons")} — {bdi("MATH 110")}: التفاضل والتكامل 1'},
 'he': {'h': 'החומרים החינמיים שלנו מתפרסמים ב',
        'oer': f'{bdi("OER Commons")} — {bdi("AERO 101")}: מבוא להנדסת אווירונאוטיקה וחלל',
        'oer410': f'{bdi("OER Commons")} — {bdi("AERO 410")}: הנעה',
        'calc1': f'{bdi("OER Commons")} — {bdi("MATH 110")}: חשבון אינפיניטסימלי 1'},
}
# Whole clause is the link so the accessible name says what was published and where.
MS = {
 'en': {'h': 'Milestones', 'items': [
     ('2026-11-19', 'Nov 19, 2026', OER, f'Introduction to Aerospace Engineering ({bdi("AERO 101")}) published on {bdi("OER Commons")}'),
     ('2026-11-19', 'Nov 19, 2026', OER410, f'Propulsion ({bdi("AERO 410")}) published on {bdi("OER Commons")}'),
     ('2026-12-13', 'Dec 13, 2026', OERCALC1, f'Calculus I ({bdi("MATH 110")}) published on {bdi("OER Commons")}')]},
 'fr': {'h': 'Jalons', 'items': [
     ('2026-11-19', '19 nov. 2026', OER, f'Introduction à l’ingénierie aérospatiale ({bdi("AERO 101")}) publiée sur {bdi("OER Commons")}'),
     ('2026-11-19', '19 nov. 2026', OER410, f'Propulsion aérospatiale ({bdi("AERO 410")}) publiée sur {bdi("OER Commons")}'),
     ('2026-12-13', '13 déc. 2026', OERCALC1, f'Analyse I ({bdi("MATH 110")}) publiée sur {bdi("OER Commons")}')]},
 'es': {'h': 'Hitos', 'items': [
     ('2026-11-19', '19 nov. 2026', OER, f'Introducción a la ingeniería aeroespacial ({bdi("AERO 101")}) publicada en {bdi("OER Commons")}'),
     ('2026-11-19', '19 nov. 2026', OER410, f'Propulsión ({bdi("AERO 410")}) publicada en {bdi("OER Commons")}'),
     ('2026-12-13', '13 dic. 2026', OERCALC1, f'Cálculo I ({bdi("MATH 110")}) publicado en {bdi("OER Commons")}')]},
 'it': {'h': 'Tappe', 'items': [
     ('2026-11-19', '19 nov. 2026', OER, f'Introduzione all’ingegneria aerospaziale ({bdi("AERO 101")}) pubblicata su {bdi("OER Commons")}'),
     ('2026-11-19', '19 nov. 2026', OER410, f'Propulsione ({bdi("AERO 410")}) pubblicata su {bdi("OER Commons")}'),
     ('2026-12-13', '13 dic. 2026', OERCALC1, f'Analisi I ({bdi("MATH 110")}) pubblicata su {bdi("OER Commons")}')]},
 'ar': {'h': 'معالم', 'items': [
     ('2026-11-19', f'{bdi("19")} نوفمبر {bdi("2026")}', OER, f'نُشرت مقدمة في هندسة الطيران والفضاء ({bdi("AERO 101")}) على {bdi("OER Commons")}'),
     ('2026-11-19', f'{bdi("19")} نوفمبر {bdi("2026")}', OER410, f'نُشر مقرر الدفع ({bdi("AERO 410")}) على {bdi("OER Commons")}'),
     ('2026-12-13', f'{bdi("13")} ديسمبر {bdi("2026")}', OERCALC1, f'نُشر مقرر التفاضل والتكامل 1 ({bdi("MATH 110")}) على {bdi("OER Commons")}')]},
 'he': {'h': 'אבני דרך', 'items': [
     ('2026-11-19', f'{bdi("19")} בנובמבר {bdi("2026")}', OER, f'מבוא להנדסת אווירונאוטיקה וחלל ({bdi("AERO 101")}) פורסם ב-{bdi("OER Commons")}'),
     ('2026-11-19', f'{bdi("19")} בנובמבר {bdi("2026")}', OER410, f'הנעה ({bdi("AERO 410")}) פורסמה ב-{bdi("OER Commons")}'),
     ('2026-12-13', f'{bdi("13")} בדצמבר {bdi("2026")}', OERCALC1, f'חשבון אינפיניטסימלי 1 ({bdi("MATH 110")}) פורסם ב-{bdi("OER Commons")}')]},
}
# Must match i18n/courses/aero101.json (build-courses.py translates this sentence).
OER_LINE = {
 'en': 'Also published on OER Commons',
 'fr': 'Également publié sur OER Commons',
 'es': 'También publicado en OER Commons',
 'it': 'Pubblicato anche su OER Commons',
 'ar': 'منشور أيضًا على OER Commons',
 'he': 'פורסם גם ב-OER Commons',
}

def chip(href, inner):
    # One span: .hv-chip is inline-flex, so bare <bdi> children become separate items and wrap apart.
    return f'<a class="hv-chip" href="{href}" target="_blank" rel="noopener"><span>{inner}</span></a>'

def home_block(lang):
    t = HOME[lang]
    # Wrap only. Color, glass, and focus come from the existing .hv-chip rule on this page.
    css = ('<style>#published .hv-chip{max-width:100%;min-width:0}'
           '#published .hv-chip span{display:block;min-width:0;max-width:100%;white-space:normal;text-align:center;line-height:1.35}'
           '#published .hv-chip bdi{white-space:nowrap}</style>')  # Dec 14: keep "AERO 101" / "OER Commons" on one line (Arabic split the code)
    return ('<!-- PUBLISHED:START -->' + css
            + '<section class="home-vision" id="published" aria-labelledby="pub-h">'
            + f'<h2 id="pub-h">{t["h"]}</h2><p class="hv-chips">{chip(OER, t["oer"])} {chip(OER410, t["oer410"])} {chip(OERCALC1, t["calc1"])}</p>'
            + '</section><!-- PUBLISHED:END -->')

# Dec 14 2026 (owner): "Publishing milestones" -- one card per platform: green check, name (links to the platform),
# two sentences about it, what we publish there, then each listing (code, title, date, link). Add a platform to ORGS.
# Facts about a platform come from its own About page (OER Commons: https://oercommons.org/about, read Dec 14 2026).
PM = {
 'en': dict(h='Publishing milestones', pub='Published', view='View listing', guides='Study guides', sheets='Teacher sheets',
            lead='Where our free materials are listed on independent education platforms.'),
 'fr': dict(h='Jalons de publication', pub='Publié', view='Voir la fiche', guides='Guides d’étude', sheets='Fiches enseignants',
            lead='Là où nos ressources gratuites sont référencées sur des plateformes éducatives indépendantes.'),
 'es': dict(h='Hitos de publicación', pub='Publicado', view='Ver la ficha', guides='Guías de estudio', sheets='Fichas para docentes',
            lead='Dónde aparecen nuestros materiales gratuitos en plataformas educativas independientes.'),
 'it': dict(h='Tappe di pubblicazione', pub='Pubblicato', view='Vedi la scheda', guides='Guide di studio', sheets='Schede per insegnanti',
            lead='Dove i nostri materiali gratuiti sono pubblicati su piattaforme educative indipendenti.'),
 'ar': dict(h='محطات النشر', pub='منشور', view='عرض الصفحة', guides='أدلة دراسية', sheets='أوراق للمعلمين',
            lead='أين تُنشر موادنا المجانية على منصات تعليمية مستقلة.'),
 'he': dict(h='אבני דרך בפרסום', pub='פורסם', view='לצפייה ברישום', guides='מדריכי לימוד', sheets='דפים למורים',
            lead='היכן החומרים החינמיים שלנו מפורסמים בפלטפורמות חינוך עצמאיות.'),
}
_ISKME = 'Institute for the Study of Knowledge Management in Education'
ORGS = [
 dict(name='OER Commons', url='https://oercommons.org/', kinds=['guides'],
      about={
       'en': f'{bdi("OER Commons")} is a public digital library of open educational resources, launched in 2007 by {bdi("ISKME")} ({bdi(_ISKME)}). Educators use it to find high-quality open materials and to work together on adapting, evaluating and using them.',
       'fr': f'{bdi("OER Commons")} est une bibliothèque numérique publique de ressources éducatives libres, lancée en 2007 par l’{bdi("ISKME")} ({bdi(_ISKME)}). Les enseignants s’en servent pour trouver des ressources libres de qualité et collaborer à leur adaptation, leur évaluation et leur usage.',
       'es': f'{bdi("OER Commons")} es una biblioteca digital pública de recursos educativos abiertos, lanzada en 2007 por {bdi("ISKME")} ({bdi(_ISKME)}). Los docentes la usan para encontrar recursos abiertos de calidad y colaborar en su adaptación, evaluación y uso.',
       'it': f'{bdi("OER Commons")} è una biblioteca digitale pubblica di risorse educative aperte, lanciata nel 2007 da {bdi("ISKME")} ({bdi(_ISKME)}). Gli insegnanti la usano per trovare risorse aperte di qualità e collaborare al loro adattamento, alla valutazione e all’uso.',
       'ar': f'{bdi("OER Commons")} مكتبة رقمية عامة للموارد التعليمية المفتوحة، أطلقها معهد {bdi("ISKME")} عام {bdi("2007")}. يستخدمها المعلمون للعثور على موارد مفتوحة عالية الجودة والتعاون في تكييفها وتقييمها واستخدامها.',
       'he': f'{bdi("OER Commons")} היא ספרייה דיגיטלית ציבורית של משאבי לימוד פתוחים, שהשיק ב-{bdi("2007")} מכון {bdi("ISKME")}. מורים משתמשים בה כדי למצוא משאבים פתוחים איכותיים ולשתף פעולה בהתאמתם, בהערכתם ובשימוש בהם.',
      },
      items=[('AERO 101', OER, 0), ('AERO 410', OER410, 1), ('MATH 110', OERCALC1, 2)]),  # index into MS[lang]['items'] for title + date
]
_TITLE = re.compile(r'^(?:نُشرت |نُشر مقرر |نُشر )?(.*?) \(<bdi>[A-Z]+ \d+</bdi>\)')

def _title(body):
    return _TITLE.match(body).group(1)

CHECK = ('<svg class="pm-check" viewBox="0 0 48 48" width="44" height="44" aria-hidden="true" focusable="false">'
         '<defs><linearGradient id="pm-g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#34d399"/>'
         '<stop offset="1" stop-color="#059669"/></linearGradient></defs>'
         '<circle cx="24" cy="24" r="22" fill="url(#pm-g)"/><circle cx="24" cy="24" r="22" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2"/>'
         '<path d="M14.5 24.5l6.5 6.5 13-14" fill="none" stroke="#fff" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def ms_block(lang):
    t, P = MS[lang], PM[lang]
    css = ('<style>#milestones .pm-lead{margin:-.4rem 0 1.1rem;opacity:.85}'
           '#milestones .pm-orgs{list-style:none;margin:0;padding:0;display:grid;gap:1.1rem}'
           '#milestones .pm-org{max-width:52rem;margin:0 auto;width:100%;box-sizing:border-box;padding:1.25rem 1.4rem;border-radius:20px;'
           'background:rgba(255,255,255,.72);border:1px solid rgba(5,150,105,.22);box-shadow:0 10px 30px rgba(16,24,40,.10),inset 0 1px 0 #fff;'
           'backdrop-filter:blur(14px) saturate(160%);-webkit-backdrop-filter:blur(14px) saturate(160%)}'
           '#milestones .pm-top{display:flex;gap:1rem;align-items:flex-start}'
           '#milestones .pm-check{flex:0 0 44px;filter:drop-shadow(0 4px 10px rgba(5,150,105,.35))}'
           '#milestones .pm-name{margin:0;font-size:1.25rem;line-height:1.25;display:flex;flex-wrap:wrap;align-items:center;gap:.5rem}'
           '#milestones .pm-name a{color:#111;text-decoration:none;border-bottom:2px solid rgba(5,150,105,.45)}'
           '#milestones .pm-name a:hover{border-bottom-color:#059669}'
           '#milestones .pm-pub{font-size:.75rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#047857;'
           'background:#d1fae5;border-radius:999px;padding:.2rem .6rem}'
           '#milestones .pm-about{margin:.45rem 0 .6rem;line-height:1.55}'
           '#milestones .pm-kinds{display:flex;flex-wrap:wrap;gap:.4rem;margin:0;padding:0;list-style:none}'
           '#milestones .pm-kinds li{font-size:.8rem;font-weight:600;padding:.2rem .65rem;border-radius:999px;border:1px solid rgba(17,17,17,.18);background:#fff}'
           '#milestones .pm-items{list-style:none;margin:1rem 0 0;padding:0;border-top:1px solid rgba(17,17,17,.10)}'
           '#milestones .pm-items li{display:grid;grid-template-columns:auto 1fr auto auto;gap:.4rem .85rem;align-items:center;padding:.6rem 0;border-bottom:1px solid rgba(17,17,17,.08)}'
           '#milestones .pm-items li:last-child{border-bottom:0}'
           '#milestones .pm-code{font-weight:700;font-size:.85rem;white-space:nowrap}'
           '#milestones .pm-items time{font-size:.85rem;opacity:.75;white-space:nowrap}'
           '#milestones .pm-items a{font-weight:600;color:#0a4f78;white-space:nowrap}'
           '#milestones a:focus-visible{outline:3px solid #0a4f78;outline-offset:3px;border-radius:4px}'
           '@media (max-width:600px){#milestones .pm-org{padding:1rem}#milestones .pm-items li{grid-template-columns:auto 1fr}'
           '#milestones .pm-items time{grid-column:1}#milestones .pm-items a{grid-column:2;justify-self:end}}</style>')
    orgs = ''
    for o in ORGS:
        rows = ''.join(
            f'<li><span class="pm-code">{bdi(code)}</span><span class="pm-title">{_title(t["items"][k][3])}</span>'
            f'<time datetime="{t["items"][k][0]}">{t["items"][k][1]}</time>'
            f'<a href="{href}" target="_blank" rel="noopener" aria-label="{P["view"]}: {html_attr(_title(t["items"][k][3]))} ({code}), {o["name"]}">{P["view"]} ↗</a></li>'
            for code, href, k in o['items'])
        kinds = ''.join(f'<li>{P[k]}</li>' for k in o['kinds'])
        orgs += (f'<li class="pm-org"><div class="pm-top">{CHECK}<div class="pm-body">'
                 f'<h3 class="pm-name"><a href="{o["url"]}" target="_blank" rel="noopener">{bdi(o["name"])}</a>'
                 f'<span class="pm-pub">{P["pub"]}</span></h3>'
                 f'<p class="pm-about">{o["about"][lang]}</p><ul class="pm-kinds" aria-label="{P["pub"]}">{kinds}</ul></div></div>'
                 f'<ul class="pm-items">{rows}</ul></li>')
    return ('<!-- MILESTONES:START -->' + css
            + '<section class="five-ws" id="milestones" aria-labelledby="ms-h">'
            + f'<h2 id="ms-h">{P["h"]}</h2><p class="pm-lead">{P["lead"]}</p>'
            + '<!-- Add a platform to ORGS in scripts/build-published.py, not here. -->'
            + f'<ul class="pm-orgs">{orgs}</ul></section><!-- MILESTONES:END -->')

def html_attr(h):
    return re.sub(r'<[^>]+>', '', h).replace('"', '&quot;')

def oer_block(lang, url=OER):
    # A small link in the license line. The platform name stays in Latin.
    return ('<!-- OERPUB:START --><a class="crs-oer" href="' + url
            + '" target="_blank" rel="noopener">' + bdi('OER Commons') + '</a><!-- OERPUB:END -->')

def put(path, rx, block, anchor):
    s = open(path, encoding='utf-8').read()
    o = s
    if rx.search(s):
        s = rx.sub(lambda m: block, s, count=1)
    else:
        if anchor not in s:
            raise SystemExit(f'{path}: missing anchor {anchor!r}')
        s = s.replace(anchor, block + anchor, 1)
    if s != o:
        open(path, 'w', encoding='utf-8').write(s)
    return s != o

def check_json():
    p = 'i18n/courses/aero101.json'
    d = json.load(open(p, encoding='utf-8'))
    key = OER_LINE['en']
    got = d.get(key)
    if not got:
        raise SystemExit(f'{p}: missing {key!r} (build-courses would drop translated AERO 101 pages)')
    for lang in LANGS[1:]:
        if got.get(lang) != OER_LINE[lang]:
            raise SystemExit(f'{p}: {lang} is {got.get(lang)!r}, expected {OER_LINE[lang]!r}')

def main():
    check_json()
    n = 0
    hr = re.compile(r'<!-- PUBLISHED:START -->.*?<!-- PUBLISHED:END -->', re.S)
    mr = re.compile(r'<!-- MILESTONES:START -->.*?<!-- MILESTONES:END -->', re.S)
    cr = re.compile(r'<!-- OERPUB:START -->.*?<!-- OERPUB:END -->', re.S)
    for lang in LANGS:
        pre = '' if lang == 'en' else lang + '/'
        # Dec 14 2026 (owner): the home "Our free materials are published on" strip is gone; remove it if it comes back
        hp = pre + 'index.html'
        h = open(hp, encoding='utf8').read()
        if hr.search(h):
            open(hp, 'w', encoding='utf8').write(hr.sub('', h))
            n += 1
        n += put(pre + 'About.html', mr, ms_block(lang), '<!-- SOURCES:START -->')
        n += put(pre + 'Intro_to_Aerospace_Engineering.html', cr, oer_block(lang), '</p><!-- LICENSE:END -->')
        n += put(pre + 'Propulsion.html', cr, oer_block(lang, OER410), '</p><!-- LICENSE:END -->')
        n += put(pre + 'Calculus_I.html', cr, oer_block(lang, OERCALC1), '</p><!-- LICENSE:END -->')
    print(f'build-published: {n} file(s) updated')

if __name__ == '__main__':
    sys.exit(main())
