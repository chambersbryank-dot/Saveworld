#!/usr/bin/env python3
"""Nov 20 2026: where the free materials are officially published.

Verified listings only (each checked public on the platform before it is added; Tes and other
platforms are added only once their public listing URL is confirmed):
  OER Commons, Introduction to Aerospace Engineering (AERO 101), Nov 19 2026
  OER Commons, Propulsion (AERO 410), Nov 19 2026 (listing public, checked Dec 14 2026)
  OER Commons, Calculus I (MATH 110), Dec 13 2026 (listing public, checked Dec 14 2026)

Writes, in all six languages:
  index.html                         nothing: the home strip was removed Dec 14 2026 (owner); home_block() is kept for reference only
  About.html                         <!-- MILESTONES --> Publishing milestones: one card per organization in data/publishers.json (Dec 15 2026),
                                     then an "Also listed" line and "Outreach Underway" (listed / outreach in the same file)
  Solutions.html                     <!-- PMSTRIP --> full publisher summary strip (unchanged)
  11 solution hubs                  <!-- PMSTRIP --> compact localized CTA to About#milestones (Dec 27 2026)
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
 'en': dict(h='Publishing Milestones', courses='Courses (Study Guides)', teacher_sheets='Teacher Sheets', kinds='Published there',
            langs='Languages published there',
            lead='Our free materials are published across {n} independent education platforms in {langs}.'),
 'fr': dict(h='Jalons de publication', courses='Cours (guides d’étude)', teacher_sheets='Fiches enseignants', kinds='Publié sur cette plateforme',
            langs='Langues publiées ici',
            lead='Nos ressources gratuites sont publiées sur {n} plateformes éducatives indépendantes en {langs}.'),
 'es': dict(h='Hitos de publicación', courses='Cursos (guías de estudio)', teacher_sheets='Fichas para docentes', kinds='Publicado allí',
            langs='Idiomas publicados allí',
            lead='Nuestros materiales gratuitos están publicados en {n} plataformas educativas independientes en {langs}.'),
 'it': dict(h='Tappe di pubblicazione', courses='Corsi (guide di studio)', teacher_sheets='Schede per insegnanti', kinds='Pubblicato lì',
            langs='Lingue pubblicate lì',
            lead='I nostri materiali gratuiti sono pubblicati su {n} piattaforme educative indipendenti in {langs}.'),
 'ar': dict(h='محطات النشر', courses='مقررات (أدلة دراسية)', teacher_sheets='أوراق للمعلمين', kinds='ما ننشره هناك',
            langs='اللغات المنشورة هناك',
            lead='موادنا المجانية منشورة على {n} منصة تعليمية مستقلة بـ{langs}.'),
 'he': dict(h='אבני דרך בפרסום', courses='קורסים (מדריכי לימוד)', teacher_sheets='דפים למורים', kinds='מה שמתפרסם שם',
            langs='השפות שמתפרסמות שם',
            lead='החומרים החינמיים שלנו מתפרסמים ב־{n} פלטפורמות חינוך עצמאיות: {langs}.'),
}
KINDS = ('courses', 'teacher_sheets')
PUBLISHERS = 'data/publishers.json'
# Native names on the language pills; localized names in the summary sentence.
LANG_NATIVE = {'en': 'English', 'fr': 'Français', 'es': 'Español', 'ar': 'العربية', 'it': 'Italiano', 'he': 'עברית'}
LANG_IN = {
 'en': {'en': 'English', 'fr': 'French', 'es': 'Spanish', 'ar': 'Arabic', 'it': 'Italian', 'he': 'Hebrew'},
 'fr': {'en': 'anglais', 'fr': 'français', 'es': 'espagnol', 'ar': 'arabe', 'it': 'italien', 'he': 'hébreu'},
 'es': {'en': 'inglés', 'fr': 'francés', 'es': 'español', 'ar': 'árabe', 'it': 'italiano', 'he': 'hebreo'},
 'it': {'en': 'inglese', 'fr': 'francese', 'es': 'spagnolo', 'ar': 'arabo', 'it': 'italiano', 'he': 'ebraico'},
 'ar': {'en': 'الإنجليزية', 'fr': 'الفرنسية', 'es': 'الإسبانية', 'ar': 'العربية', 'it': 'الإيطالية', 'he': 'العبرية'},
 'he': {'en': 'אנגלית', 'fr': 'צרפתית', 'es': 'ספרדית', 'ar': 'ערבית', 'it': 'איטלקית', 'he': 'עברית'},
}
# Summary-sentence order matches the English example: English, Spanish, Italian, and Arabic.
LEAD_LANG_ORDER = ('en', 'es', 'it', 'ar', 'fr', 'he')


def load_publishers():
    """data/publishers.json -> list of dicts; stops with a clear message on a bad entry."""
    d = json.load(open(PUBLISHERS, encoding='utf-8'))
    out = []
    for i, o in enumerate(d.get('publishers', [])):
        where = f'{PUBLISHERS}: publishers[{i}]'
        for k in ('organization', 'description', 'url', 'kinds', 'languages', 'first_verified', 'last_verified'):
            if not o.get(k):
                raise SystemExit(f'{where}: missing {k!r}')
        if not re.match(r'^https://[^\s"<>]+$', o['url']):
            raise SystemExit(f'{where}: url must be https:// ({o["url"]!r})')
        bad = [k for k in o['kinds'] if k not in KINDS]
        if bad:
            raise SystemExit(f'{where}: unknown kinds {bad} (use {list(KINDS)})')
        if not isinstance(o['languages'], list) or not o['languages']:
            raise SystemExit(f'{where}: languages must be a non-empty list of codes {LANGS}')
        bad_lang = [c for c in o['languages'] if c not in LANGS]
        if bad_lang:
            raise SystemExit(f'{where}: unknown languages {bad_lang} (use {LANGS})')
        if len(o['languages']) != len(set(o['languages'])):
            raise SystemExit(f'{where}: duplicate language codes {o["languages"]}')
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


CHECK_DEFS = ('<svg class="pm-defs" width="0" height="0" aria-hidden="true" focusable="false">'
              '<defs><linearGradient id="pm-g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#34d399"/>'
              '<stop offset="1" stop-color="#059669"/></linearGradient></defs></svg>')
CHECK = ('<svg class="pm-check" viewBox="0 0 48 48" width="28" height="28" aria-hidden="true" focusable="false">'
         '<circle cx="24" cy="24" r="22" fill="url(#pm-g)"/><circle cx="24" cy="24" r="22" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2"/>'
         '<path d="M14.5 24.5l6.5 6.5 13-14" fill="none" stroke="#fff" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def published_lang_codes(orgs):
    present = {c for o in orgs for c in o.get('languages', [])}
    return [c for c in LEAD_LANG_ORDER if c in present]


def lead_html(lang, orgs):
    P = PM[lang]
    codes = published_lang_codes(orgs)
    names = [LANG_IN[lang][c] for c in codes]
    n = f'<bdi>{len(orgs)}</bdi>' if lang in RTL else str(len(orgs))
    langs = join([bdi(esc(nme)) if lang in RTL else esc(nme) for nme in names], lang)
    return P['lead'].format(n=n, langs=langs)


def ms_block(lang, orgs, extra=''):
    P = PM[lang]
    # Dec 15 2026 (owner, compact): centered grid, 3 across from 1100px, 4 from 1600px (4 does not fit cleanly at 1280-1440), 2 on tablet, 1 on phone; equal widths and
    # heights; one-line BLUF (clamped with an ellipsis as a safety net).
    css = ('<style>#milestones .pm-defs{position:absolute;width:0;height:0;overflow:hidden}'
           '#milestones .pm-lead{margin:-.4rem 0 1rem;opacity:.85;line-height:1.45}'
           '#milestones .pm-lead bdi{white-space:nowrap}'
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
           '#milestones .pm-about{margin:.5rem 0 .3rem;font-size:.78rem;line-height:1.4;min-height:2.8em;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}'
           '#milestones .pm-site{margin:0 0 .5rem;font-size:.72rem}'
           '#milestones .pm-site a{font-weight:600;color:#0a4f78}'
           '#milestones .pm-pills{display:flex;flex-direction:column;align-items:flex-start;gap:.32rem;margin:auto 0 0;min-height:4.55rem}'
           '#milestones .pm-kinds,#milestones .pm-langs{display:flex;flex-wrap:wrap;align-content:flex-start;gap:.3rem;margin:0;padding:0;list-style:none}'
           '#milestones .pm-kinds li,#milestones .pm-langs li{font-size:.68rem;line-height:1.2;font-weight:600;padding:.15rem .5rem;border-radius:999px;white-space:nowrap}'
           '#milestones .pm-kinds li{color:#047857;background:#d1fae5;border:1px solid rgba(5,150,105,.25)}'
           '#milestones .pm-langs li{color:#0369a1;background:#e0f2fe;border:1px solid rgba(3,105,161,.22)}'
           '#milestones .pm-langs bdi{white-space:nowrap}'
           '#milestones a:focus-visible{outline:3px solid #0a4f78;outline-offset:3px;border-radius:4px}</style>')
    cards = ''
    for o in orgs:
        name = bdi(esc(o['organization']))
        if o['description'].get(lang):
            about = rtl_text(o['description'][lang]) if lang in RTL else esc(o['description'][lang])
        else:
            about = f'<span lang="en" dir="ltr">{esc(o["description"]["en"])}</span>'
        kinds = ''.join(f'<li>{P[k]}</li>' for k in KINDS if k in o['kinds'])
        langs = ''.join(
            f'<li lang="{code}"><bdi>{esc(LANG_NATIVE[code])}</bdi></li>'
            for code in LANGS if code in o['languages']
        )
        cards += (f'<li class="pm-org"><div class="pm-top">{CHECK}'
                  f'<h3 class="pm-name"><a href="{esc(o["url"])}" target="_blank" rel="noopener">{name}</a></h3></div>'
                  f'<p class="pm-about">{about}</p>'
                  f'<p class="pm-site"><a href="{esc(o["url"])}" target="_blank" rel="noopener">{bdi(esc(host(o["url"])))} ↗</a></p>'
                  f'<div class="pm-pills"><ul class="pm-kinds" aria-label="{P["kinds"]}">{kinds}</ul>'
                  f'<ul class="pm-langs" aria-label="{P["langs"]}">{langs}</ul></div></li>')
    return ('<!-- MILESTONES:START -->' + css
            + '<section class="five-ws" id="milestones" aria-labelledby="ms-h">'
            + CHECK_DEFS
            + f'<h2 id="ms-h">{P["h"]}</h2><p class="pm-lead">{lead_html(lang, orgs)}</p>'
            + '<!-- Built from data/publishers.json by scripts/build-published.py; edit the JSON, not here. -->'
            + f'<ul class="pm-orgs">{cards}</ul>{extra}</section><!-- MILESTONES:END -->')


# ---------- Listed + Outreach Underway (owner approved Dec 15 2026) ----------
# About: a plain "Also listed" line and an "Outreach Underway" list under the cards (never styled or worded as published).
# The outreach list is A–Z by organization name (case-insensitive), independent of JSON order.
# Solutions.html keeps its full publisher strip; the 11 hubs get a compact CTA above the share bar.
HUBS = ['Solutions', 'Earth_Observation', 'Deforestation', 'Lakes', 'Oceans', 'Planetary_Defense', 'Polar', 'Rivers', 'Space',
        'Space_Disposal', 'Space_Weather']
STALE_DAYS = 30
OUT = {
 'en': dict(listed='Also listed:', out_h='Outreach Underway', status='Submitted, awaiting review'),
 'fr': dict(listed='Également référencé :', out_h='Démarches en cours', status='Soumis, en attente d’examen'),
 'es': dict(listed='También figura en:', out_h='Contactos en curso', status='Enviado, en espera de revisión'),
 'it': dict(listed='Inoltre:', out_h='Contatti in corso', status='Inviato, in attesa di revisione'),
 'ar': dict(listed='مدرجون أيضًا:', out_h='تواصل جارٍ', status='أُرسلت، بانتظار المراجعة'),
 'he': dict(listed='רשומים גם:', out_h='פניות בתהליך', status='נשלח, ממתין לבדיקה'),
}
# region: (name on About, "in ..." form for the strip). mena, latam and africa added Dec 18 2026.
REGIONS = {
 'uk': {'en': ('United Kingdom', 'the UK'), 'fr': ('Royaume-Uni', 'au Royaume-Uni'), 'es': ('Reino Unido', 'en el Reino Unido'),
        'it': ('Regno Unito', 'nel Regno Unito'), 'ar': ('المملكة المتحدة', 'المملكة المتحدة'), 'he': ('בריטניה', 'בבריטניה')},
 'us': {'en': ('United States', 'the US'), 'fr': ('États-Unis', 'aux États-Unis'), 'es': ('Estados Unidos', 'en Estados Unidos'),
        'it': ('Stati Uniti', 'negli Stati Uniti'), 'ar': ('الولايات المتحدة', 'الولايات المتحدة'), 'he': ('ארצות הברית', 'בארצות הברית')},
 'europe': {'en': ('Europe', 'Europe'), 'fr': ('Europe', 'en Europe'), 'es': ('Europa', 'en Europa'),
            'it': ('Europa', 'in Europa'), 'ar': ('أوروبا', 'أوروبا'), 'he': ('אירופה', 'באירופה')},
 'canada': {'en': ('Canada', 'Canada'), 'fr': ('Canada', 'au Canada'), 'es': ('Canadá', 'en Canadá'),
            'it': ('Canada', 'in Canada'), 'ar': ('كندا', 'كندا'), 'he': ('קנדה', 'בקנדה')},
 'mena': {'en': ('Middle East and North Africa', 'the Middle East and North Africa'),
          'fr': ('Moyen-Orient et Afrique du Nord', 'au Moyen-Orient et en Afrique du Nord'),
          'es': ('Oriente Medio y Norte de África', 'en Oriente Medio y el Norte de África'),
          'it': ('Medio Oriente e Nord Africa', 'in Medio Oriente e Nord Africa'),
          'ar': ('الشرق الأوسط وشمال أفريقيا', 'الشرق الأوسط وشمال أفريقيا'),
          'he': ('המזרח התיכון וצפון אפריקה', 'במזרח התיכון ובצפון אפריקה')},
 'latam': {'en': ('Latin America', 'Latin America'), 'fr': ('Amérique latine', 'en Amérique latine'),
           'es': ('América Latina', 'en América Latina'), 'it': ('America Latina', 'in America Latina'),
           'ar': ('أمريكا اللاتينية', 'أمريكا اللاتينية'), 'he': ('אמריקה הלטינית', 'באמריקה הלטינית')},
 'africa': {'en': ('Africa', 'Africa'), 'fr': ('Afrique', 'en Afrique'), 'es': ('África', 'en África'),
            'it': ('Africa', 'in Africa'), 'ar': ('أفريقيا', 'أفريقيا'), 'he': ('אפריקה', 'באפריקה')},
 'global': {'en': ('Global', 'worldwide'), 'fr': ('Monde', 'dans le monde'), 'es': ('Mundial', 'en el mundo'),
            'it': ('Mondo', 'nel mondo'), 'ar': ('العالم', 'العالم'), 'he': ('עולמי', 'ברחבי העולם')},
}
STRIP = {
 'en': ('Our free courses and teacher sheets are published on {pubs} · listed on the {listed} · outreach underway with {n} education organizations in {regions}.',
        'See our publishing milestones →'),
 'fr': ('Nos cours et fiches enseignants gratuits sont publiés sur {pubs} · référencés sur {listed} · démarches en cours auprès de {n} organisations éducatives {regions}.',
        'Voir nos jalons de publication →'),
 'es': ('Nuestros cursos y fichas para docentes gratuitos están publicados en {pubs} · figuran en {listed} · contactos en curso con {n} organizaciones educativas {regions}.',
        'Ver nuestros hitos de publicación →'),
 'it': ('I nostri corsi e le schede per insegnanti gratuiti sono pubblicati su {pubs} · presenti su {listed} · contatti in corso con {n} organizzazioni educative {regions}.',
        'Vedi le nostre tappe di pubblicazione →'),
 'ar': ('مقرراتنا وأوراق المعلمين المجانية منشورة على {pubs} · ومدرجة في {listed} · ونتواصل حاليًا مع {n} منظمات تعليمية في {regions}.',
        'اطّلع على محطات النشر ←'),
 'he': ('הקורסים והדפים למורים החינמיים שלנו מתפרסמים ב-{pubs} · רשומים ב-{listed} · פנייה בתהליך ל-{n} ארגוני חינוך {regions}.',
        'לאבני הדרך בפרסום ←'),
}
AND = {'en': ' and ', 'fr': ' et ', 'es': ' y ', 'it': ' e ', 'ar': ' و', 'he': ' ו'}
# Current public hub-strip order (first-seen before the Dec 19 2026 A–Z outreach sort).
STRIP_REGION_ORDER = ('us', 'canada', 'europe', 'uk', 'mena', 'latam', 'africa', 'global')


def join(items, lang):
    if lang == 'ar':  # Arabic links every item with و
        return ' و'.join(items)
    if len(items) < 2:
        return ''.join(items)
    sep = '، ' if lang == 'ar' else ', '
    conj = AND[lang]
    if lang == 'he' and re.match(r'^(?:<[^>]+>)*[A-Za-z0-9]', items[-1]):
        conj = ' ו-'  # Hebrew joins "and" to a Latin name with a hyphen
    if lang == 'it' and re.match(r'^(?:<[^>]+>)*[eE]', items[-1]):
        conj = ' ed '  # Italian euphonic d before a word that starts with e (e.g. "ed ebraico")
    return sep.join(items[:-1]) + conj + items[-1]


def load_extra():
    """data/publishers.json listed + outreach; an organization can't be both published and in outreach."""
    import datetime
    d = json.load(open(PUBLISHERS, encoding='utf-8'))
    pubs = {o['organization'] for o in d.get('publishers', [])}
    listed, outreach = d.get('listed', []), d.get('outreach', [])
    for i, o in enumerate(listed):
        for k in ('organization', 'url', 'note', 'last_verified'):
            if not o.get(k):
                raise SystemExit(f'{PUBLISHERS}: listed[{i}]: missing {k!r}')
    today = datetime.date.today()
    for i, o in enumerate(outreach):
        where = f'{PUBLISHERS}: outreach[{i}]'
        for k in ('organization', 'region', 'last_checked'):
            if not o.get(k):
                raise SystemExit(f'{where}: missing {k!r}')
        if o['organization'] in pubs:
            raise SystemExit(f'{where}: {o["organization"]} is also in publishers; remove it from outreach once it is published')
        if o['region'] not in REGIONS:
            raise SystemExit(f'{where}: unknown region {o["region"]!r} (add it to REGIONS in scripts/build-published.py)')
        if o.get('url') and not re.match(r'^https://[^\s"<>]+$', o['url']):
            raise SystemExit(f'{where}: url must be https://')
        age = (today - datetime.date.fromisoformat(o['last_checked'])).days
        if age > STALE_DAYS:
            print(f'WARNING build-published: {o["organization"]} (outreach) last checked {age} days ago; Chief of Staff to recheck')
    outreach = sorted(outreach, key=lambda o: o['organization'].casefold())
    return listed, outreach


def txt(t, lang):
    return rtl_text(t) if lang in RTL else esc(t)


def name_html(o):
    n = bdi(esc(o['organization']))
    return f'<a href="{esc(o["url"])}" target="_blank" rel="noopener">{n}</a>' if o.get('url') else n


def outreach_copy(lang, count):
    """Keep the outreach wording and disclosure already published on this language's About page."""
    path = ('' if lang == 'en' else lang + '/') + 'About.html'
    with open(path, 'rb') as f:
        page = f.read().decode('utf-8')
    block = re.search(r'<!-- MILESTONES:START -->.*?<!-- MILESTONES:END -->',page,re.S)
    m = re.search(
        r'<p class="pm-out-lead">(.*?)</p>'
        r'(<details class="pm-out-fold" id="outreach-list"><summary>.*?</summary>)'
        r'<ul class="pm-out">(.*?)</ul></details>',
        block.group(0) if block else '', re.S)
    if not m:
        raise SystemExit(f'{path}: missing outreach introduction or collapsible #outreach-list; restore it before rebuilding')
    lead, opening, rows = m.groups()
    previous = len(re.findall(r'<li>',rows))
    if previous != count:
        # The published introduction and summary each state the number of outreach organizations.
        pattern = r'(?<![\w])' + str(previous) + r'(?![\w])'
        lead=re.sub(pattern,str(count),lead,count=1)
        opening=re.sub(pattern,str(count),opening,count=1)
    return lead, opening


def extra_block(lang, listed, outreach):
    """the About additions, inside #milestones after the cards"""
    T = OUT[lang]
    css = ('<style>#milestones .pm-listed{margin:1rem 0 0;font-size:.9rem;text-align:center}'
           '#milestones .pm-listed a{font-weight:600;color:#0a4f78}'
           '#milestones .pm-listed bdi{white-space:nowrap}'
           '#milestones .pm-out-h{margin:1.4rem 0 .3rem;font-size:1.05rem}'
           '#milestones .pm-out-lead{margin:0 0 .6rem;font-size:.88rem;opacity:.85}'
           '#milestones .pm-out{list-style:none;margin:0;padding:0;display:grid;gap:.35rem}'
           '#milestones .pm-out li{display:flex;flex-wrap:wrap;align-items:baseline;gap:.25rem .6rem;padding:.45rem .7rem;border-radius:10px;'
           'background:rgba(255,255,255,.5);border:1px dashed rgba(100,116,139,.45);font-size:.88rem}'
           '#milestones .pm-out .pm-o-name{font-weight:600}'
           '#milestones .pm-out .pm-o-name a{color:#111}'
           '#milestones .pm-out .pm-o-reg{opacity:.75}'
           '#milestones .pm-out .pm-o-tag{margin-inline-start:auto;font-size:.72rem;line-height:1.2;padding:.15rem .5rem;border-radius:999px;'
           'color:#475569;background:transparent;border:1px solid rgba(100,116,139,.55)}</style>')
    h = ''
    if listed:
        bits = [f'{name_html(o)} ({txt(o["note"].get(lang) or o["note"]["en"], lang)})' for o in listed]
        h += f'<p class="pm-listed"><strong>{T["listed"]}</strong> {join(bits, lang)}</p>'
    if outreach:
        rows = ''
        for o in outreach:
            status = o.get('status') or {}
            tag = ''
            if status:  # Only explicit statuses are shown; the default list has no tags.
                st = status.get(lang) or T['status']
                tag = f'<span class="pm-o-tag">{txt(st, lang)}</span>'
            rows += (f'<li><span class="pm-o-name">{name_html(o)}</span><span class="pm-o-reg">{esc(REGIONS[o["region"]][lang][0])}</span>'
                     f'{tag}</li>')
        lead, opening = outreach_copy(lang, len(outreach))
        h += (f'<h3 class="pm-out-h" id="outreach">{T["out_h"]}</h3><p class="pm-out-lead">{lead}</p>'
              f'{opening}<ul class="pm-out">{rows}</ul></details>')
    return css + h


def strip_block(lang, orgs, listed, outreach, prefix):
    pubs = join([f'<strong>{bdi(esc(o["organization"]))}</strong>' for o in orgs], lang)
    lst = join([f'<strong>{bdi(esc(o["organization"]))}</strong>' for o in listed], lang)
    # Keep the hub-strip region order stable when the About outreach list is sorted A–Z.
    present = []
    for o in outreach:
        if o['region'] not in present:
            present.append(o['region'])
    regs = [r for r in STRIP_REGION_ORDER if r in present]
    regs += [r for r in present if r not in regs]
    regions = join([REGIONS[r][lang][1] for r in regs], lang)
    body, more = STRIP[lang]
    line = body.format(pubs=pubs, listed=lst, n=f'<bdi>{len(outreach)}</bdi>', regions=regions)
    css = ('<style>.pm-strip{box-sizing:border-box;max-width:960px;margin:1.6rem auto 1rem;padding:.7rem 1rem;border-radius:14px;'
           'background:rgba(255,255,255,.72);border:1px solid rgba(5,150,105,.22);box-shadow:0 6px 16px rgba(16,24,40,.08);'
           'backdrop-filter:blur(12px) saturate(150%);-webkit-backdrop-filter:blur(12px) saturate(150%);'
           'font-size:.85rem;line-height:1.5;text-align:center;color:#1f2937}'
           '.pm-strip bdi{white-space:nowrap}.pm-strip p{margin:0}.pm-strip a{font-weight:600;color:#0a4f78;white-space:nowrap}'
           '.pm-strip a:focus-visible{outline:3px solid #0a4f78;outline-offset:3px;border-radius:4px}</style>')
    return ('<!-- PMSTRIP:START -->' + css + '<aside class="pm-strip" aria-label="' + html_attr(PM[lang]['h']) + '" data-pagefind-ignore>'
            + f'<p>{line} <a href="{prefix}About.html#milestones">{more}</a></p></aside><!-- PMSTRIP:END -->')


# Dec 27 2026 (owner): compact CTA on every hub; keep the full publisher
# summary only on Solutions.html, and keep About's actual milestone cards.
CTA_HUBS = [hub for hub in HUBS if hub != 'Solutions'] + ['Upcoming_Launches']
HUB_CTA = {
    'en': 'View our Publishing Milestones',
    'fr': 'Voir nos jalons de publication',
    'es': 'Ver nuestros hitos de publicación',
    'it': 'Scopri le nostre tappe di pubblicazione',
    'ar': 'اطّلع على محطات النشر لدينا',
    'he': 'צפו באבני הדרך שלנו בפרסום',
}
PMSTRIP_RX = re.compile(r'<!-- PMSTRIP:START -->.*?<!-- PMSTRIP:END -->', re.S)


def hub_cta_block(lang):
    """One localized, accessible action; no repeated provider list or large panel."""
    css = ('<style>.pm-hub-cta{margin:1.15rem auto .85rem;padding:0 .75rem;text-align:center;box-sizing:border-box;max-width:100%}'
           '.pm-hub-cta .pm-hub-link{display:inline-flex;align-items:center;justify-content:center;gap:.55rem;box-sizing:border-box;'
           'min-height:44px;min-width:44px;max-width:100%;padding:.55em 1em;border-radius:999px;'
           'background:rgba(255,255,255,.85);color:#0a4f78!important;text-decoration:none!important;'
           'border:1.5px solid rgba(255,255,255,.95);box-shadow:inset 0 1px 0 #fff,inset 0 0 14px rgba(255,255,255,.4),0 8px 18px rgba(16,24,40,.08);'
           'backdrop-filter:blur(18px) saturate(180%);-webkit-backdrop-filter:blur(18px) saturate(180%);'
           'font:inherit;font-weight:600;line-height:1.35;white-space:normal;overflow-wrap:anywhere;text-align:center}'
           '.pm-hub-cta .pm-hub-link:hover{background:#fff;text-decoration:underline!important}'
           '.pm-hub-cta .pm-hub-link:focus-visible{outline:3px solid #0a4f78;outline-offset:3px}'
           '.pm-hub-cta .pm-hub-link span{min-width:0}.pm-hub-cta .pm-hub-link svg{width:18px;height:18px;flex:none}'
           'html[dir="rtl"] .pm-hub-cta .pm-hub-link svg{transform:scaleX(-1)}'
           '@media(prefers-reduced-transparency:reduce){.pm-hub-cta .pm-hub-link{background:#fff;backdrop-filter:none}}'
           '@media(forced-colors:active){.pm-hub-cta .pm-hub-link{border:1px solid ButtonText;box-shadow:none;color:LinkText!important}}'
           '</style>')
    arrow = ('<svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
             'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>')
    return ('<!-- PMSTRIP:START -->' + css
            + f'<aside class="pm-hub-cta" aria-label="{html_attr(PM[lang]["h"])}" data-pagefind-ignore>'
            + f'<a class="pm-hub-link" href="About.html#milestones"><span>{esc(HUB_CTA[lang])}</span>{arrow}</a>'
            + '</aside><!-- PMSTRIP:END -->')


def hub_cta_render(s, lang):
    """Replace only the existing PMSTRIP region, or insert above SHARE on a new hub."""
    starts, ends = s.count('<!-- PMSTRIP:START -->'), s.count('<!-- PMSTRIP:END -->')
    matches = list(PMSTRIP_RX.finditer(s))
    if starts != ends or starts != len(matches) or starts > 1:
        raise ValueError('malformed or duplicate PMSTRIP markers')
    anchor = '<!-- SHARE:START -->'
    if s.count(anchor) != 1:
        raise ValueError('missing or duplicate SHARE anchor')
    block = hub_cta_block(lang)
    if matches:
        m = matches[0]
        if m.end() > s.index(anchor):
            raise ValueError('PMSTRIP must precede SHARE')
        return s[:m.start()] + block + s[m.end():]
    return s.replace(anchor, block + anchor, 1)


def apply_hub_ctas(check=False):
    """Prevalidate 66 outputs, preserving all bytes outside their designated marker."""
    queue = []
    for lang in LANGS:
        pre = '' if lang == 'en' else lang + '/'
        about = open(pre + 'About.html', 'rb').read().decode('utf-8')
        if len(re.findall(r'<[^>]*\bid="milestones"[^>]*>', about)) != 1:
            raise SystemExit(pre + 'About.html: missing or duplicate #milestones target')
        for hub in CTA_HUBS:
            path = pre + hub + '.html'
            original = open(path, 'rb').read()
            s = original.decode('utf-8')
            try:
                revised = hub_cta_render(s, lang)
                assert hub_cta_render(revised, lang) == revised
                assert PMSTRIP_RX.sub('', s) == PMSTRIP_RX.sub('', revised)
            except (ValueError, AssertionError) as e:
                raise SystemExit(f'{path}: {e or "outside-marker parity failed"}') from e
            if revised.encode('utf-8') != original:
                queue.append((path, original, revised.encode('utf-8')))
    print(f'build-published: hub CTA {len(queue)} pending changes across {len(LANGS)*len(CTA_HUBS)} localized hubs')
    if check:
        return len(queue)
    if any(open(path, 'rb').read() != old for path, old, _ in queue):
        raise SystemExit('concurrent hub modification: rerun on latest main')
    for path, _, revised in queue:
        open(path, 'wb').write(revised)
    return len(queue)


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
    listed, outreach = load_extra()
    n = apply_hub_ctas()
    sr = re.compile(r'<!-- PMSTRIP:START -->.*?<!-- PMSTRIP:END -->', re.S)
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
        n += put(pre + 'About.html', mr, ms_block(lang, orgs, extra_block(lang, listed, outreach)), '<!-- SOURCES:START -->')
        n += put(pre + 'Solutions.html', sr, strip_block(lang, orgs, listed, outreach, ''), '<!-- SHARE:START -->')
        n += put(pre + 'Intro_to_Aerospace_Engineering.html', cr, oer_block(lang), '</p><!-- LICENSE:END -->')
        n += put(pre + 'Propulsion.html', cr, oer_block(lang, OER410), '</p><!-- LICENSE:END -->')
        n += put(pre + 'Calculus_I.html', cr, oer_block(lang, OERCALC1), '</p><!-- LICENSE:END -->')
    print(f'build-published: {n} file(s) updated')

if __name__ == '__main__':
    if sys.argv[1:] == ['--hubs-only']:
        apply_hub_ctas()
    elif sys.argv[1:] == ['--check-hubs-only']:
        sys.exit(1 if apply_hub_ctas(check=True) else 0)
    elif not sys.argv[1:]:
        sys.exit(main())
    else:
        raise SystemExit('usage: build-published.py [--hubs-only | --check-hubs-only]')
