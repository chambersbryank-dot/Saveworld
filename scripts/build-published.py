#!/usr/bin/env python3
"""Nov 20 2026: where the free materials are officially published.

Verified listings only (each checked public on the platform before it is added; Tes and other
platforms are added only once their public listing URL is confirmed):
  OER Commons, Introduction to Aerospace Engineering (AERO 101), Nov 19 2026
  OER Commons, Propulsion (AERO 410), Nov 19 2026 (listing public, checked Dec 14 2026)
  OER Commons, Calculus I (MATH 110), Dec 13 2026 (listing public, checked Dec 14 2026)

Writes, in all six languages:
  index.html                         nothing: the home strip was removed Dec 14 2026 (owner); home_block() is kept for reference only
  About.html                         <!-- MILESTONES --> Publishing milestones: one card per organization in data/publishers.json (Dec 15 2026)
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

# Dec 15 2026 (owner): "Publishing milestones" = one card per organization: green check, name (links to the
# organization's site), a short description, the site link, and labels for what we publish there. No per-item rows.
# Built from data/publishers.json, which Chief of Staff keeps (an organization is added only after a live public
# listing there is verified). Descriptions: English from Chief of Staff, translations added by Claude; a missing
# translation falls back to the English text (marked lang="en") and is reported when this script runs.
PM = {
 'en': dict(h='Publishing milestones', courses='Courses (Study Guides)', teacher_sheets='Teacher Sheets', kinds='Published there',
            lead='Where our free materials are listed on independent education platforms.'),
 'fr': dict(h='Jalons de publication', courses='Cours (guides d’étude)', teacher_sheets='Fiches enseignants', kinds='Publié sur cette plateforme',
            lead='Là où nos ressources gratuites sont référencées sur des plateformes éducatives indépendantes.'),
 'es': dict(h='Hitos de publicación', courses='Cursos (guías de estudio)', teacher_sheets='Fichas para docentes', kinds='Publicado allí',
            lead='Dónde aparecen nuestros materiales gratuitos en plataformas educativas independientes.'),
 'it': dict(h='Tappe di pubblicazione', courses='Corsi (guide di studio)', teacher_sheets='Schede per insegnanti', kinds='Pubblicato lì',
            lead='Dove i nostri materiali gratuiti sono pubblicati su piattaforme educative indipendenti.'),
 'ar': dict(h='محطات النشر', courses='مقررات (أدلة دراسية)', teacher_sheets='أوراق للمعلمين', kinds='ما ننشره هناك',
            lead='أين تُنشر موادنا المجانية على منصات تعليمية مستقلة.'),
 'he': dict(h='אבני דרך בפרסום', courses='קורסים (מדריכי לימוד)', teacher_sheets='דפים למורים', kinds='מה שמתפרסם שם',
            lead='היכן החומרים החינמיים שלנו מפורסמים בפלטפורמות חינוך עצמאיות.'),
}
KINDS = ('courses', 'teacher_sheets')
PUBLISHERS = 'data/publishers.json'


def load_publishers():
    """data/publishers.json -> list of dicts; stops with a clear message on a bad entry."""
    d = json.load(open(PUBLISHERS, encoding='utf-8'))
    out = []
    for i, o in enumerate(d.get('publishers', [])):
        where = f'{PUBLISHERS}: publishers[{i}]'
        for k in ('organization', 'description', 'url', 'kinds', 'first_verified', 'last_verified'):
            if not o.get(k):
                raise SystemExit(f'{where}: missing {k!r}')
        if not re.match(r'^https://[^\s"<>]+$', o['url']):
            raise SystemExit(f'{where}: url must be https:// ({o["url"]!r})')
        bad = [k for k in o['kinds'] if k not in KINDS]
        if bad:
            raise SystemExit(f'{where}: unknown kinds {bad} (use {list(KINDS)})')
        for k in ('first_verified', 'last_verified'):
            if not re.match(r'^\d{4}-\d{2}-\d{2}$', o[k]):
                raise SystemExit(f'{where}: {k} must be YYYY-MM-DD')
        desc = o['description'] if isinstance(o['description'], dict) else {'en': o['description']}
        if not desc.get('en'):
            raise SystemExit(f'{where}: description needs English ("en")')
        missing = [l for l in LANGS if not desc.get(l)]
        if missing:
            print(f'build-published: {o["organization"]}: no {", ".join(missing)} description yet; English shown there')
        out.append(dict(o, description=desc))
    return out


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def rtl_text(t):
    """Escape, and on ar/he pages isolate Latin names and numbers so they keep their order."""
    return re.sub(r'[A-Za-z0-9][A-Za-z0-9 .,&;()\-]*[A-Za-z0-9)]|[A-Za-z0-9]', lambda m: bdi(m.group(0)), esc(t))


def host(url):
    h = re.sub(r'^https://', '', url).split('/')[0]
    return h[4:] if h.startswith('www.') else h


CHECK = ('<svg class="pm-check" viewBox="0 0 48 48" width="28" height="28" aria-hidden="true" focusable="false">'
         '<defs><linearGradient id="pm-g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#34d399"/>'
         '<stop offset="1" stop-color="#059669"/></linearGradient></defs>'
         '<circle cx="24" cy="24" r="22" fill="url(#pm-g)"/><circle cx="24" cy="24" r="22" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2"/>'
         '<path d="M14.5 24.5l6.5 6.5 13-14" fill="none" stroke="#fff" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def ms_block(lang, orgs):
    P = PM[lang]
    # Dec 15 2026 (owner, compact): centered grid, 3 across from 1100px, 4 from 1600px (4 does not fit cleanly at 1280-1440), 2 on tablet, 1 on phone; equal widths and
    # heights; one-line BLUF (clamped with an ellipsis as a safety net).
    css = ('<style>#milestones .pm-lead{margin:-.4rem 0 1rem;opacity:.85}'
           '#milestones .pm-orgs{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;justify-content:center;gap:.8rem}'
           '#milestones .pm-org{flex:0 0 100%;max-width:100%;box-sizing:border-box;display:flex;flex-direction:column;padding:.8rem .9rem;border-radius:16px;'
           'background:rgba(255,255,255,.72);border:1px solid rgba(5,150,105,.22);box-shadow:0 8px 22px rgba(16,24,40,.10),inset 0 1px 0 #fff;'
           'backdrop-filter:blur(14px) saturate(160%);-webkit-backdrop-filter:blur(14px) saturate(160%)}'
           '@media (min-width:640px){#milestones .pm-org{flex-basis:calc((100% - .8rem)/2);max-width:calc((100% - .8rem)/2)}}'
           '@media (min-width:1100px){#milestones .pm-org{flex-basis:calc((100% - 1.6rem)/3);max-width:calc((100% - 1.6rem)/3)}}'
           '@media (min-width:1600px){#milestones .pm-org{flex-basis:calc((100% - 2.4rem)/4);max-width:calc((100% - 2.4rem)/4)}}'
           '#milestones .pm-top{display:flex;gap:.55rem;align-items:center;min-width:0}'
           '#milestones .pm-check{flex:0 0 28px;width:28px;height:28px;filter:drop-shadow(0 3px 6px rgba(5,150,105,.35))}'
           '#milestones .pm-name{margin:0;font-size:1rem;line-height:1.25;min-width:0}'
           '#milestones .pm-name a{color:#111;text-decoration:none;border-bottom:2px solid rgba(5,150,105,.45)}'
           '#milestones .pm-name a:hover{border-bottom-color:#059669}'
           '#milestones .pm-about{margin:.5rem 0 .3rem;font-size:.78rem;line-height:1.4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
           '#milestones .pm-site{margin:0 0 .5rem;font-size:.72rem}'
           '#milestones .pm-site a{font-weight:600;color:#0a4f78}'
           '#milestones .pm-kinds{display:flex;flex-wrap:wrap;align-content:flex-start;gap:.3rem;margin:auto 0 0;padding:0;list-style:none;min-height:2.95rem}'
           '#milestones .pm-kinds li{font-size:.68rem;line-height:1.2;font-weight:600;padding:.15rem .5rem;border-radius:999px;color:#047857;background:#d1fae5;border:1px solid rgba(5,150,105,.25)}'
           '#milestones a:focus-visible{outline:3px solid #0a4f78;outline-offset:3px;border-radius:4px}</style>')
    cards = ''
    for o in orgs:
        name = bdi(esc(o['organization']))
        if o['description'].get(lang):
            about = rtl_text(o['description'][lang]) if lang in RTL else esc(o['description'][lang])
        else:
            about = f'<span lang="en" dir="ltr">{esc(o["description"]["en"])}</span>'
        kinds = ''.join(f'<li>{P[k]}</li>' for k in KINDS if k in o['kinds'])
        cards += (f'<li class="pm-org"><div class="pm-top">{CHECK}'
                  f'<h3 class="pm-name"><a href="{esc(o["url"])}" target="_blank" rel="noopener">{name}</a></h3></div>'
                  f'<p class="pm-about">{about}</p>'
                  f'<p class="pm-site"><a href="{esc(o["url"])}" target="_blank" rel="noopener">{bdi(esc(host(o["url"])))} ↗</a></p>'
                  f'<ul class="pm-kinds" aria-label="{P["kinds"]}">{kinds}</ul></li>')
    return ('<!-- MILESTONES:START -->' + css
            + '<section class="five-ws" id="milestones" aria-labelledby="ms-h">'
            + f'<h2 id="ms-h">{P["h"]}</h2><p class="pm-lead">{P["lead"]}</p>'
            + '<!-- Built from data/publishers.json by scripts/build-published.py; edit the JSON, not here. -->'
            + f'<ul class="pm-orgs">{cards}</ul></section><!-- MILESTONES:END -->')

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
    orgs = load_publishers()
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
        n += put(pre + 'About.html', mr, ms_block(lang, orgs), '<!-- SOURCES:START -->')
        n += put(pre + 'Intro_to_Aerospace_Engineering.html', cr, oer_block(lang), '</p><!-- LICENSE:END -->')
        n += put(pre + 'Propulsion.html', cr, oer_block(lang, OER410), '</p><!-- LICENSE:END -->')
        n += put(pre + 'Calculus_I.html', cr, oer_block(lang, OERCALC1), '</p><!-- LICENSE:END -->')
    print(f'build-published: {n} file(s) updated')

if __name__ == '__main__':
    sys.exit(main())
