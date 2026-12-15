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

def ms_block(lang):
    t = MS[lang]
    # Link blue already used on dark cards (#8fd3ff). Cards are the shared .w-card.
    css = ('<style>.ms-tl{list-style:none;margin:0;padding:0}'
           '.ms-tl a{color:#8fd3ff;font-weight:700;text-decoration:underline;text-underline-offset:2px}'
           '.ms-tl a:focus-visible{outline:3px solid #ffd54a;outline-offset:3px}'
           '#milestones .ms-tl{display:flex;flex-wrap:wrap;justify-content:center;gap:1.25rem}'
           '#milestones .ms-tl>.w-card{flex:1 1 18rem;max-width:36rem;width:min(100%,36rem)}</style>')
    items = ''.join(
        f'<li class="w-card"><p><time datetime="{iso}">{date}</time> — <a href="{href}" target="_blank" rel="noopener">{body}</a></p></li>'
        for iso, date, href, body in t['items'])
    return ('<!-- MILESTONES:START -->' + css
            + '<section class="five-ws" id="milestones" aria-labelledby="ms-h">'
            + f'<h2 id="ms-h">{t["h"]}</h2>'
            + '<!-- Add the next milestone as another li.w-card, oldest first. -->'
            + f'<ol class="ws-grid ms-tl">{items}</ol></section><!-- MILESTONES:END -->')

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
