#!/usr/bin/env python3
"""Same top nav on every page: the homepage bar.

Nov 2 2026 (Bryan-approved) started this on the homepage. Nov 13: every page
uses that bar. Items, in order: Solutions, Courses, Earth & Space Map,
Teachers, About, then the crystal-water Donate / Help button. The utility row
is the language switch, Search, then Newsletter. Search uses the same
magnifying-glass icon and label as the bar it was removed from, and links to
this language's Search.html. The map link still goes to World_Map.html.
Satellite Launch Tracker stays in that menu: the Nov 12 utility link
(build-nav.py UTIL) was dropped when this short bar replaced the utility row.
Do not remove Upcoming_Launches.html from MENUS, and do not drop Search from
the utility row. Language links stay pointed at the current page. Idempotent.
Run after build-nav.py (wired there) so a full nav rebuild does not put the
long dropdown menu back.
"""
import os, re, html, glob, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
E = lambda s: html.escape(s, quote=False)
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
LBL = {
 'en': dict(main='Main menu', util='Site links', sol='Solutions', courses='Undergraduate Studies', map='Earth & Space Map', teach='Teachers', about='About', news='Newsletter', donate='Donate / Help'),
 'fr': dict(main='Menu principal', util='Liens du site', sol='Solutions', courses='Études de premier cycle', map='Carte de la Terre et de l’espace', teach='Enseignants', about='À propos', news='Infolettre', donate='Faire un don / Aider'),
 'es': dict(main='Menú principal', util='Enlaces del sitio', sol='Soluciones', courses='Estudios de pregrado', map='Mapa de la Tierra y el espacio', teach='Docentes', about='Acerca de', news='Boletín', donate='Donar / Ayudar'),
 'ar': dict(main='القائمة الرئيسية', util='روابط الموقع', sol='الحلول', courses='الدراسات الجامعية الأولى', map='خريطة الأرض والفضاء', teach='المعلمون', about='من نحن', news='النشرة', donate='تبرّع / ساعد'),
 'it': dict(main='Menu principale', util='Link del sito', sol='Soluzioni', courses='Studi di primo livello', map='Mappa della Terra e dello spazio', teach='Insegnanti', about='Chi siamo', news='Newsletter', donate='Dona / Aiuta'),
 'he': dict(main='תפריט ראשי', util='קישורי האתר', sol='פתרונות', courses='לימודי תואר ראשון', map='מפת כדור הארץ והחלל', teach='מורים', about='אודות', news='ניוזלטר', donate='תרומה / עזרה'),
}
# Same icon and labels the utility row used before the short bar dropped Search.
SEARCH_SVG = '<svg aria-hidden="true" focusable="false" width="14" height="14" viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.6"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg>'
SEARCH = {'en': 'Search', 'fr': 'Recherche', 'es': 'Buscar', 'ar': 'بحث', 'it': 'Cerca', 'he': 'חיפוש'}
# Each menu: the top label links to the first page, and that page is listed first.
# Only pages that exist in the repo. Earth & Space Map includes the satellite map and Voyages.
MENUS = [
 ('sol', [
  ('Solutions.html', 'all'), ('Earth_Observation.html', 'observe'), ('Deforestation.html', 'forests'),
  ('Lakes.html', 'lakes'), ('Oceans.html', 'oceans'), ('Polar.html', 'polar'), ('Rivers.html', 'rivers'),
  ('Space.html', 'space'), ('Topics.html', 'topics'),
 ]),
 ('courses', [
  ('Undergraduate_Studies.html', 'aeros'),
  # Dec 18 2026 (Bryan): the five Coming Soon labels are one page, not five menu rows.
  ('Future_Programs.html', 'future'),
  ('From_Classroom_to_Solution.html', 'why'),
 ]),
 ('map', [
  ('World_Map.html', 'map'), ('Space.html#satmap', 'sats'), ('Voyages.html', 'voyages'),
  ('Upcoming_Launches.html', 'launches'),
 ]),
 ('teach', [
  ('Teachers.html', 'teach'), ('Lesson_Builder.html', 'lessons'), ('GLOBE_Program.html', 'globe'),
 ]),
 ('ab', [
  ('About.html', 'about'), ('Editorial_Policy.html', 'editorial'), ('Privacy.html', 'privacy'),
  ('Contact.html', 'contact'), ('Corrections.html', 'corrections'),
 ]),
]
SUB = {
 'en': dict(all='All Solutions', forests='Forests', lakes='Lakes', polar='Polar', oceans='Oceans', rivers='Rivers', observe='Earth Observation', space='Space', topics='Topics A to Z',
            aeros='B.S. Aerospace Engineering (Self-Study)',
            future='More programs coming soon',
            envsci='B.S. Environmental Science (Self-Study), Coming Soon',
            why='Why Self-Study',
            marine='B.S. Marine Biology (Self-Study), Coming Soon',
            geo='B.S. Geospatial Science & Remote Sensing (Self-Study), Coming Soon',
            conserve='B.S. Conservation Biology & Wildlife Ecology (Self-Study), Coming Soon',
            water='B.S. Water Resources & Environmental Engineering (Self-Study), Coming Soon',
            learn='Learn', orbits='Orbits guide', olab='Orbit Lab', sats='Satellite map', voyages='Voyages Beyond Earth',
            launches='Satellite Launch Tracker', lessons='Lesson Plan Builder', globe='GLOBE',
            editorial='Editorial Policy', privacy='Privacy', contact='Contact', corrections='Corrections'),
 'fr': dict(all='Toutes les solutions', forests='Forêts', lakes='Lacs', polar='Pôles', oceans='Océan', rivers='Rivières', observe='Observation de la Terre', space='Espace', topics='Sujets de A à Z',
            aeros='Génie aérospatial, B. Sc. (autoformation)',
            future='Autres programmes à venir',
            envsci='Sciences de l’environnement, B. Sc. (autoformation), bientôt disponible',
            why='Pourquoi l’autoformation',
            marine='Biologie marine, B. Sc. (autoformation), bientôt disponible',
            geo='Science géospatiale et télédétection, B. Sc. (autoformation), bientôt disponible',
            conserve='Biologie de la conservation et écologie de la faune, B. Sc. (autoformation), bientôt disponible',
            water='Ressources en eau et génie de l’environnement, B. Sc. (autoformation), bientôt disponible',
            learn='Apprendre', orbits='Guide des orbites', olab='Laboratoire d’orbites', sats='Carte des satellites', voyages='Voyages au-delà de la Terre',
            launches='Suivi des lancements de satellites', lessons='Générateur de plans de cours', globe='GLOBE',
            editorial='Politique éditoriale', privacy='Confidentialité', contact='Contact', corrections='Corrections'),
 'es': dict(all='Todas las soluciones', forests='Bosques', lakes='Lagos', polar='Polos', oceans='Océano', rivers='Ríos', observe='Observación de la Tierra', space='Espacio', topics='Temas de la A a la Z',
            aeros='Ingeniería aeroespacial, B.S. (autoestudio)',
            future='Más programas próximamente',
            envsci='Ciencias ambientales, B.S. (autoestudio), próximamente',
            why='Por qué el autoestudio',
            marine='Biología marina, B.S. (autoestudio), próximamente',
            geo='Ciencia geoespacial y teledetección, B.S. (autoestudio), próximamente',
            conserve='Biología de la conservación y ecología de la fauna silvestre, B.S. (autoestudio), próximamente',
            water='Recursos hídricos e ingeniería ambiental, B.S. (autoestudio), próximamente',
            learn='Aprender', orbits='Guía de órbitas', olab='Laboratorio de órbitas', sats='Mapa de satélites', voyages='Viajes más allá de la Tierra',
            launches='Rastreador de lanzamientos de satélites', lessons='Creador de planes de clase', globe='GLOBE',
            editorial='Política editorial', privacy='Privacidad', contact='Contacto', corrections='Correcciones'),
 'ar': dict(all='كل الحلول', forests='الغابات', lakes='البحيرات', polar='القطبان', oceans='المحيط', rivers='الأنهار', observe='رصد الأرض', space='الفضاء', topics='المواضيع من الألف إلى الياء',
            aeros='بكالوريوس هندسة الطيران والفضاء (تعلّم ذاتي)',
            future='برامج أخرى قريبًا',
            envsci='بكالوريوس علوم البيئة (تعلّم ذاتي)، قريبًا',
            why='لماذا التعلّم الذاتي',
            marine='بكالوريوس علم الأحياء البحرية (تعلّم ذاتي)، قريبًا',
            geo='بكالوريوس العلوم الجغرافية المكانية والاستشعار عن بُعد (تعلّم ذاتي)، قريبًا',
            conserve='بكالوريوس بيولوجيا الحفظ وإيكولوجيا الحياة البرية (تعلّم ذاتي)، قريبًا',
            water='بكالوريوس هندسة الموارد المائية والبيئة (تعلّم ذاتي)، قريبًا',
            learn='تعلّم', orbits='دليل المدارات', olab='مختبر المدارات', sats='خريطة الأقمار الصناعية', voyages='رحلات ما وراء الأرض',
            launches='متتبع إطلاق الأقمار الصناعية', lessons='منشئ خطط الدروس', globe='GLOBE',
            editorial='السياسة التحريرية', privacy='الخصوصية', contact='اتصل بنا', corrections='التصحيحات'),
 'it': dict(all='Tutte le soluzioni', forests='Foreste', lakes='Laghi', polar='Poli', oceans='Oceano', rivers='Fiumi', observe='Osservazione della Terra', space='Spazio', topics='Argomenti dalla A alla Z',
            aeros='Ingegneria aerospaziale, B.S. (autoapprendimento)',
            future='Altri programmi in arrivo',
            envsci='Scienze ambientali, B.S. (autoapprendimento), prossimamente',
            why='Perché l’autoapprendimento',
            marine='Biologia marina, B.S. (autoapprendimento), prossimamente',
            geo='Scienza geospaziale e telerilevamento, B.S. (autoapprendimento), prossimamente',
            conserve='Biologia della conservazione ed ecologia della fauna selvatica, B.S. (autoapprendimento), prossimamente',
            water='Risorse idriche e ingegneria ambientale, B.S. (autoapprendimento), prossimamente',
            learn='Impara', orbits='Guida alle orbite', olab='Laboratorio di orbite', sats='Mappa dei satelliti', voyages='Viaggi oltre la Terra',
            launches='Tracker dei lanci satellitari', lessons='Generatore di piani di lezione', globe='GLOBE',
            editorial='Politica editoriale', privacy='Privacy', contact='Contatti', corrections='Correzioni'),
 'he': dict(all='כל הפתרונות', forests='יערות', lakes='אגמים', polar='הקטבים', oceans='אוקיינוס', rivers='נהרות', observe='תצפית על כדור הארץ', space='חלל', topics='נושאים מא׳ עד ת׳',
            aeros='תואר ראשון בהנדסת אווירונאוטיקה וחלל (לימוד עצמי)',
            future='תוכניות נוספות בקרוב',
            envsci='תואר ראשון במדעי הסביבה (לימוד עצמי), בקרוב',
            why='למה לימוד עצמי',
            marine='תואר ראשון בביולוגיה ימית (לימוד עצמי), בקרוב',
            geo='תואר ראשון במדע גאו-מרחבי וחישה מרחוק (לימוד עצמי), בקרוב',
            conserve='תואר ראשון בביולוגיה של שימור ואקולוגיה של חיות בר (לימוד עצמי), בקרוב',
            water='תואר ראשון במשאבי מים ובהנדסת הסביבה (לימוד עצמי), בקרוב',
            learn='למידה', orbits='מדריך מסלולים', olab='מעבדת מסלולים', sats='מפת הלוויינים', voyages='מסעות מעבר לכדור הארץ',
            launches='מעקב שיגורי לוויינים', lessons='בונה מערכי שיעור', globe='GLOBE',
            editorial='מדיניות המערכת', privacy='פרטיות', contact='יצירת קשר', corrections='תיקונים'),
}

def ul_span(html_s, class_name):
    for m in re.finditer(r'<ul\b[^>]*>', html_s):
        if not re.search(rf'class="[^"]*\b{class_name}\b', m.group(0)): continue
        i, j, depth = m.start(), m.end(), 1
        while j < len(html_s) and depth:
            if html_s.startswith('<ul', j):
                depth += 1; j = html_s.find('>', j) + 1
            elif html_s.startswith('</ul>', j):
                depth -= 1; j += len('</ul>')
            else:
                j += 1
        return i, j
    return None

def replace_ul(html_s, class_name, new_ul):
    span = ul_span(html_s, class_name)
    if not span: raise SystemExit(f'no ul.{class_name}')
    i, j = span
    return html_s[:i] + new_ul + html_s[j:]

def language_switch(lang, page, s):
    sw = re.search(r'<li class="lang-switch">.*?</li>', s, re.S)
    if sw: return sw.group(0)
    src = page if os.path.exists(page) else 'Undergraduate_Studies.html'
    en = open(src, encoding='utf-8').read()
    sw = re.search(r'<li class="lang-switch">.*?</li>', en, re.S)
    if not sw: return None
    block = sw.group(0).replace('Undergraduate_Studies.html', page) if src != page else sw.group(0)
    block = block.replace('Courses.html', page) if src != page else block
    block = re.sub(r'href="(?!https?:|\.\./)([^"]+)"', r'href="../\1"', block)
    block = re.sub(r' aria-current="true"', '', block)
    def mark(m):
        tag = re.sub(r'aria-checked="(?:true|false)"', 'aria-checked="false"', m.group(0))
        if f'data-lang="{lang}"' not in tag: return tag
        tag = tag.replace('aria-checked="false"', 'aria-checked="true"', 1)
        if 'aria-current=' not in tag: tag = tag[:-1] + ' aria-current="true">'
        return tag
    return re.sub(r'<a\b[^>]*>', mark, block)

# Every Solutions menu page lives in each language folder. Space.html is also in
# the Earth & Space Map menu, so that menu keeps its own href rule.
SOL_PAGES = (
    'Solutions.html', 'Earth_Observation.html', 'Deforestation.html', 'Lakes.html',
    'Oceans.html', 'Polar.html', 'Rivers.html', 'Space.html', 'Topics.html',
)

def nav_href(lang, href):
    # Courses.html lived in each language folder. Its replacement does too.
    # From_Classroom_to_Solution.html and the new Forests, Lakes and Polar hub links also stay in the current language.
    # Donate / Help should preserve language and lead to our central donation hub.
    if href.split('#')[0] in ('Undergraduate_Studies.html', 'From_Classroom_to_Solution.html', 'Future_Programs.html', 'Deforestation.html', 'Lakes.html', 'Polar.html', 'Ways_to_Help.html'):
        return href
    return ('' if lang == 'en' else '../') + href

def sol_href(href):
    # Dec 28 2026: every Solutions item, and the Solutions trigger, stays in the selected language.
    if href.split('#')[0] not in SOL_PAGES:
        raise SystemExit(f'unexpected Solutions href {href}')
    return href

def sub_label(lang, key):
    if key in LBL[lang]: return LBL[lang][key]
    return SUB[lang][key]

def kept_state(s):
    """Hand edits to keep (Dec 13 2026): menus marked is-current by hand, and whether the page has the Donate / Help button."""
    span = ul_span(s, 'spn-main')
    old = s[span[0]:span[1]] if span else ''
    cur = set(re.findall(r'<li class="spn-dd is-current"><a [^>]*aria-controls="spn-([a-z]+)"', old))
    return cur, ('nav-help' in old) if span else True

def newer(cur, want):
    """Never move a cache-busting version backwards: pages bumped by hand keep their newer version."""
    return cur if cur > want else want

def simplify(lang, s, page):
    t = LBL[lang]
    pre = '' if lang == 'en' else '../'
    kept_cur, has_donate = kept_state(s)
    items = []
    for key, links in MENUS:
        for href, _ in links:
            if not href: continue
            path = href.split('#')[0]
            folder = '' if lang == 'en' else lang + '/'
            if not os.path.exists(folder + path) and not os.path.exists(path):
                raise SystemExit(f'missing nav page {path}')
        head = links[0][0]
        top = {'ab': 'about'}.get(key, key)
        cur_top = key in kept_cur or any(href and href.split('#')[0] == page for href, _ in links)
        lis = []
        for href, lab in links:
            if not href:
                # Coming soon is a label, not a page. Saving Planets does not grant the degree.
                lis.append(f'<li><span class="spn-soon">{E(sub_label(lang, lab))}</span></li>')
                continue
            cur = ' aria-current="page"' if href.split('#')[0] == page else ''
            link = sol_href(href) if key == 'sol' else nav_href(lang, href)
            lis.append(f'<li><a href="{link}"{cur}>{E(sub_label(lang, lab))}</a></li>')
        items.append(
            f'<li class="spn-dd{" is-current" if cur_top else ""}">'
            f'<a class="spn-trig spn-trig-link" href="{sol_href(head) if key == "sol" else nav_href(lang, head)}" aria-expanded="false" aria-controls="spn-{key}">{E(t[top])}<span class="spn-chev" aria-hidden="true"></span></a>'
            f'<ul class="spn-sub" id="spn-{key}">{"".join(lis)}</ul></li>')
    donate_cur = ' aria-current="page"' if page == 'Ways_to_Help.html' else ''
    donate = '' if page == 'Space.html' or not has_donate else f'<li class="spn-cta nav-help"><a href="{nav_href(lang, "Ways_to_Help.html#donate")}"{donate_cur}>{E(t["donate"])}</a></li>'
    main = (f'<ul class="spn-main" aria-label="{E(t["main"])}">{"".join(items)}{donate}</ul>')
    s = replace_ul(s, 'spn-main', main)
    sw = language_switch(lang, page, s)
    if not sw: return None
    search_href = 'Search.html' if lang == 'en' or os.path.exists(f'{lang}/Search.html') else pre + 'Search.html'
    search_cur = ' aria-current="page"' if page == 'Search.html' else ''
    util = (f'<ul class="spn-util" aria-label="{E(t["util"])}">{sw}'
            f'<li><a href="{search_href}"{search_cur}>{SEARCH_SVG}{E(SEARCH[lang])}</a></li>'
            f'<li><a href="{pre}index.html#newsletter">{E(t["news"])}</a></li></ul>')
    s = replace_ul(s, 'spn-util', util)
    s = re.sub(r'styles\.css\?v=([^"\']+)', lambda m: 'styles.css?v=' + newer(m.group(1), '20261202f'), s)
    s = re.sub(r'site\.js\?v=([^"\']+)', lambda m: 'site.js?v=' + newer(m.group(1), '20261202a'), s)
    return s

def donate_anchor(lang):
    f = 'Ways_to_Help.html' if lang == 'en' else f'{lang}/Ways_to_Help.html'
    s = open(f, encoding='utf-8').read()
    if 'id="donate"' in s: return
    if 'class="wth-filters"' not in s: raise SystemExit(f'no donate showcase on {f}')
    s = s.replace('class="wth-filters"', 'id="donate" class="wth-filters"', 1)
    open(f, 'w', encoding='utf-8').write(s)

def pages(only=None):
    if only:
        for f in only:
            f = os.path.relpath(f, ROOT) if os.path.isabs(f) else f
            lang = f.split('/')[0] if '/' in f else 'en'
            if lang not in LANGS or not os.path.exists(f): raise SystemExit(f'not a site page: {f}')
            yield lang, f
        return
    for lang in LANGS:
        folder = '' if lang == 'en' else lang + '/'
        for f in sorted(glob.glob(folder + '*.html')):
            yield lang, f

def apply(only=None, dry=False):
    n = skip = 0
    changed = []
    for lang, f in pages(only):
        s = open(f, encoding='utf-8').read()
        if '<nav id="topnav">' not in s or ul_span(s, 'spn-main') is None: continue
        s2 = simplify(lang, s, os.path.basename(f))
        if s2 is None:
            skip += 1; print('skip, no language switch:', f); continue
        if s2 != s:
            changed.append(f); n += 1
            if not dry: open(f, 'w', encoding='utf-8').write(s2)
        if os.path.basename(f) == 'Ways_to_Help.html' and not dry: donate_anchor(lang)
    if dry:
        print('\n'.join(changed)); print(f'dry run: {n} pages would change, skipped {skip}'); return
    for lang in LANGS:
        home = 'index.html' if lang == 'en' else f'{lang}/index.html'
        text = open(home, encoding='utf-8').read()
        nav = text.split('</nav>', 1)[0]
        if 'Upcoming_Launches.html' not in nav:
            raise SystemExit(f'Satellite Launch Tracker missing from {home} nav')
        if '<li><a href="Search.html"' not in nav:
            raise SystemExit(f'Search missing from {home} nav')
    print(f'home nav: {n} pages, skipped {skip}, donate anchor on Ways to Help')

if __name__ == '__main__':
    # Dec 13 2026: wholesale nav rewrites are refused unless asked for explicitly (NOTES.md > Known hazards: a full run changes 92+ pages,
    # drops the Undergraduate Studies highlight and rewrites the nav on 50 translated solution pages). Opt in with SP_ALLOW_WHOLESALE_NAV=1
    # and check how many pages the diff touches before committing.
    # Dec 13 2026 (repair): the script now keeps hand edits (a menu marked is-current by hand, a page without the Donate / Help button,
    # a newer styles.css / site.js version), can run on named pages only, and has a dry run:
    #   python3 scripts/build-home-nav.py fr/BOS_Foundation.html he/BOS_Foundation.html   only these pages (no opt-in needed)
    #   python3 scripts/build-home-nav.py --dry-run                                        list the pages a full run would change
    #   SP_ALLOW_WHOLESALE_NAV=1 python3 scripts/build-home-nav.py                         every page (check the dry run first)
    args = sys.argv[1:]
    dry = '--dry-run' in args
    only = [a for a in args if not a.startswith('--')]
    if not only and not dry and os.environ.get('SP_ALLOW_WHOLESALE_NAV') != '1':
        raise SystemExit('%s rewrites the navigation on every page and is refused by default (see NOTES.md, Known hazards). Name the pages to update, run --dry-run, or set SP_ALLOW_WHOLESALE_NAV=1 to run it on purpose.' % os.path.basename(__file__))
    apply(only or None, dry)
