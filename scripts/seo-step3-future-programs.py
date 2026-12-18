#!/usr/bin/env python3
"""SEO step 3 (Dec 18, 2026): Future Programs page and the seven "Click here" anchors.

The Undergraduate menu on each page has five "Coming Soon" labels. This replaces
only that block, inside <ul id="spn-courses">, with one link to Future_Programs.html.
It does not rebuild the nav, and it does not edit the language switch row.

Re-running rebuilds the six Future_Programs.html pages from Editorial_Policy.html,
then applies the same menu splice again. Do not run scripts/build-home-nav.py.
"""
import glob
import html
import json
import os
import re
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

LANGS = ('en', 'fr', 'es', 'ar', 'it', 'he')
SITE = 'https://www.savingplanets.com/'
TODAY = '2026-12-18'
OG = 'https://media.savingplanets.com/assets/og/share/x59-sunrise-20261129.jpg'
E = lambda s: html.escape(s, quote=False)
EQ = lambda s: html.escape(s, quote=True)

NAV = {
    'en': 'More programs coming soon',
    'fr': 'Autres programmes à venir',
    'es': 'Más programas próximamente',
    'ar': 'برامج أخرى قريبًا',
    'it': 'Altri programmi in arrivo',
    'he': 'תוכניות נוספות בקרוב',
}
TITLE = {lang: f'{NAV[lang] if lang != "en" else "More Programs Coming Soon"} | Saving Planets' for lang in LANGS}
H1 = dict(NAV)
STUDIES = {
    'en': 'Undergraduate Studies',
    'fr': 'Études de premier cycle',
    'es': 'Estudios de pregrado',
    'ar': 'الدراسات الجامعية الأولى',
    'it': 'Studi di primo livello',
    'he': 'לימודים',
}
DESC = {
    'en': 'Five free self-study paths are planned: environmental science, marine biology, geospatial science, conservation biology, and water resources.',
    'fr': 'Cinq parcours gratuits d’autoformation sont prévus : environnement, biologie marine, science géospatiale, conservation et ressources en eau.',
    'es': 'Cinco rutas gratuitas de autoestudio previstas: ciencias ambientales, biología marina, ciencia geoespacial, conservación y recursos hídricos.',
    'ar': 'خمسة مسارات تعلّم ذاتي مجانية قيد الإعداد: علوم البيئة، والأحياء البحرية، والجغرافيا المكانية، والحفظ، والموارد المائية.',
    'it': 'Cinque percorsi gratuiti di autoapprendimento previsti: scienze ambientali, biologia marina, scienza geospaziale, conservazione e risorse idriche.',
    'he': 'חמישה מסלולי לימוד עצמי בחינם בדרך: מדעי הסביבה, ביולוגיה ימית, מדע גאו-מרחבי, שימור ומשאבי מים.',
}
LEAD = {
    'en': 'Five free self-study paths are on the way. None of them is open yet. The aerospace engineering path is open now.',
    'fr': 'Cinq parcours d’autoformation gratuits arrivent. Aucun n’est ouvert pour le moment. Le parcours de génie aérospatial est ouvert.',
    'es': 'Van en camino cinco rutas gratuitas de autoestudio. Ninguna está abierta todavía. La ruta de ingeniería aeroespacial ya está abierta.',
    'ar': 'خمسة مسارات تعلّم ذاتي مجانية في الطريق. لا شيء منها مفتوح بعد. مسار هندسة الطيران والفضاء مفتوح الآن.',
    'it': 'Sono in arrivo cinque percorsi gratuiti di autoapprendimento. Nessuno è ancora aperto. Il percorso di ingegneria aerospaziale è aperto.',
    'he': 'חמישה מסלולי לימוד עצמי בחינם בדרך. אף אחד מהם עוד לא פתוח. מסלול הנדסת האווירונאוטיקה והחלל פתוח עכשיו.',
}
H2_PLANNED = {
    'en': 'Planned self-study paths',
    'fr': 'Parcours d’autoformation prévus',
    'es': 'Rutas de autoestudio previstas',
    'ar': 'مسارات التعلّم الذاتي المخططة',
    'it': 'Percorsi di autoapprendimento previsti',
    'he': 'מסלולי לימוד עצמי מתוכננים',
}
PLANNED = {
    'en': 'These five paths are not open yet. Each one will be free self-study, with no login and no fee, written with the same care as the rest of Saving Planets.',
    'fr': 'Ces cinq parcours ne sont pas encore ouverts. Chacun sera une autoformation gratuite, sans compte et sans frais, écrite avec le même soin que le reste de Saving Planets.',
    'es': 'Estas cinco rutas aún no están abiertas. Cada una será autoestudio gratuito, sin cuenta y sin costo, escrita con el mismo cuidado que el resto de Saving Planets.',
    'ar': 'هذه المسارات الخمسة ليست مفتوحة بعد. سيكون كل منها تعلّمًا ذاتيًا مجانيًا، بلا حساب وبلا رسوم، مكتوبًا بالعناية نفسها التي في بقية Saving Planets.',
    'it': 'Questi cinque percorsi non sono ancora aperti. Ognuno sarà autoapprendimento gratuito, senza account e senza costi, scritto con la stessa cura del resto di Saving Planets.',
    'he': 'חמשת המסלולים האלה עדיין לא פתוחים. כל אחד יהיה לימוד עצמי בחינם, בלי חשבון ובלי תשלום, ובאותה הקפדה כמו שאר Saving Planets.',
}
H2_OPEN = {
    'en': 'Open now',
    'fr': 'Déjà ouvert',
    'es': 'Ya abierto',
    'ar': 'مفتوح الآن',
    'it': 'Già aperto',
    'he': 'פתוח עכשיו',
}
OPEN = {
    'en': 'The aerospace engineering self-study path is open. You can start there today, while these five paths are still being written.',
    'fr': 'Le parcours d’autoformation en génie aérospatial est ouvert. Vous pouvez le commencer aujourd’hui, pendant que ces cinq parcours sont encore en préparation.',
    'es': 'La ruta de autoestudio en ingeniería aeroespacial está abierta. Puede empezarla hoy, mientras se escriben estas cinco rutas.',
    'ar': 'مسار التعلّم الذاتي في هندسة الطيران والفضاء مفتوح. يمكنكم البدء به اليوم، بينما تُكتب هذه المسارات الخمسة.',
    'it': 'Il percorso di autoapprendimento in ingegneria aerospaziale è aperto. Si può iniziare oggi, mentre questi cinque percorsi vengono scritti.',
    'he': 'מסלול הלימוד העצמי בהנדסת אווירונאוטיקה וחלל פתוח. אפשר להתחיל בו היום, בזמן שחמשת המסלולים האלה נכתבים.',
}
CRUMB = {
    'en': 'Breadcrumb',
    'fr': 'Fil d’Ariane',
    'es': 'Ruta de navegación',
    'ar': 'مسار التنقل',
    'it': 'Percorso di navigazione',
    'he': 'נתיב ניווט',
}
TRACKS = {
    'en': [
        ('Environmental science', 'Air, water, land and living systems, and how they fit together.'),
        ('Marine biology', 'Life in the ocean, and the ways people study it.'),
        ('Geospatial science and remote sensing', 'Maps and satellites, and how they show Earth.'),
        ('Conservation biology and wildlife ecology', 'Wild species, their habitats, and how people study them.'),
        ('Water resources and environmental engineering', 'How communities move, clean and share fresh water.'),
    ],
    'fr': [
        ('Sciences de l’environnement', 'L’air, l’eau, les terres et le vivant, et comment ils tiennent ensemble.'),
        ('Biologie marine', 'La vie dans l’océan, et les façons de l’étudier.'),
        ('Science géospatiale et télédétection', 'Les cartes et les satellites, et ce qu’ils montrent de la Terre.'),
        ('Biologie de la conservation et écologie de la faune', 'Les espèces sauvages, leurs milieux, et la façon de les étudier.'),
        ('Ressources en eau et génie de l’environnement', 'Comment les communautés acheminent, nettoient et partagent l’eau douce.'),
    ],
    'es': [
        ('Ciencias ambientales', 'El aire, el agua, la tierra y los seres vivos, y cómo encajan.'),
        ('Biología marina', 'La vida en el océano y las formas de estudiarla.'),
        ('Ciencia geoespacial y teledetección', 'Mapas y satélites, y cómo muestran la Tierra.'),
        ('Biología de la conservación y ecología de la fauna silvestre', 'Las especies silvestres, sus hábitats y cómo se estudian.'),
        ('Recursos hídricos e ingeniería ambiental', 'Cómo las comunidades mueven, limpian y comparten el agua dulce.'),
    ],
    'ar': [
        ('علوم البيئة', 'الهواء والماء واليابسة والكائنات الحية، وكيف تتصل ببعضها.'),
        ('علم الأحياء البحرية', 'الحياة في المحيط، وطرق دراستها.'),
        ('العلوم الجغرافية المكانية والاستشعار عن بُعد', 'الخرائط والأقمار الصناعية، وكيف تُظهر الأرض.'),
        ('بيولوجيا الحفظ وإيكولوجيا الحياة البرية', 'الأنواع البرية ومواطنها، وكيف تُدرَس.'),
        ('هندسة الموارد المائية والبيئة', 'كيف تنقل المجتمعات المياه العذبة وتنقّيها وتتشاركها.'),
    ],
    'it': [
        ('Scienze ambientali', 'Aria, acqua, terra ed esseri viventi, e come stanno insieme.'),
        ('Biologia marina', 'La vita nell’oceano e i modi di studiarla.'),
        ('Scienza geospaziale e telerilevamento', 'Mappe e satelliti, e come mostrano la Terra.'),
        ('Biologia della conservazione ed ecologia della fauna selvatica', 'Le specie selvatiche, i loro habitat e come si studiano.'),
        ('Risorse idriche e ingegneria ambientale', 'Come le comunità portano, puliscono e condividono l’acqua dolce.'),
    ],
    'he': [
        ('מדעי הסביבה', 'אוויר, מים, יבשה ויצורים חיים, ואיך הם משתלבים.'),
        ('ביולוגיה ימית', 'החיים באוקיינוס, והדרכים לחקור אותם.'),
        ('מדע גאו-מרחבי וחישה מרחוק', 'מפות ולוויינים, ואיך הם מראים את כדור הארץ.'),
        ('ביולוגיה של שימור ואקולוגיה של חיות בר', 'מיני בר, בתי הגידול שלהם, ואיך חוקרים אותם.'),
        ('משאבי מים והנדסת הסביבה', 'איך קהילות מובילות, מנקות וחולקות מים מתוקים.'),
    ],
}
BUTTONS = {
    'en': (('Undergraduate Studies', 'Undergraduate_Studies.html'), ('Why Self-Study', 'From_Classroom_to_Solution.html')),
    'fr': (('Études de premier cycle', 'Undergraduate_Studies.html'), ('Pourquoi l’autoformation', 'From_Classroom_to_Solution.html')),
    'es': (('Estudios de pregrado', 'Undergraduate_Studies.html'), ('Por qué el autoestudio', 'From_Classroom_to_Solution.html')),
    'ar': (('مسار هندسة الطيران والفضاء', 'Undergraduate_Studies.html'), ('لماذا التعلّم الذاتي', 'From_Classroom_to_Solution.html')),
    'it': (('Studi di primo livello', 'Undergraduate_Studies.html'), ('Perché l’autoapprendimento', 'From_Classroom_to_Solution.html')),
    'he': (('מסלול האווירונאוטיקה והחלל', 'Undergraduate_Studies.html'), ('למה לימוד עצמי', 'From_Classroom_to_Solution.html')),
}
# Visible text for the five homepage "additional N" links, then the Europa link, then the mission link.
ANCHORS = {
    'en': {
        'oceans': 'See all 50 more Ocean solutions',
        'lakes': 'See all 17 more Lakes solutions',
        'rivers': 'See all 28 more Rivers solutions',
        'forests': 'See all 45 more Forests solutions',
        'space': 'See all 23 more Space solutions',
        'europa': 'More about Europa Clipper from NASA',
        'mission': 'More about this mission',
    },
    'fr': {
        'oceans': 'Voir les 50 autres solutions pour l’océan',
        'lakes': 'Voir les 17 autres solutions pour les lacs',
        'rivers': 'Voir les 28 autres solutions pour les rivières',
        'forests': 'Voir les 45 autres solutions pour les forêts',
        'space': 'Voir les 23 autres solutions pour l’espace',
        'europa': 'En savoir plus sur Europa Clipper, de la NASA',
        'mission': 'En savoir plus sur cette mission',
    },
    'es': {
        'oceans': 'Ver las otras 50 soluciones del océano',
        'lakes': 'Ver las otras 17 soluciones de los lagos',
        'rivers': 'Ver las otras 28 soluciones de los ríos',
        'forests': 'Ver las otras 45 soluciones de los bosques',
        'space': 'Ver las otras 23 soluciones del espacio',
        'europa': 'Más sobre Europa Clipper, de la NASA',
        'mission': 'Más sobre esta misión',
    },
    'ar': {
        'oceans': 'شاهد كل حلول المحيط الـ50 الإضافية',
        'lakes': 'شاهد كل حلول البحيرات الـ17 الإضافية',
        'rivers': 'شاهد كل حلول الأنهار الـ28 الإضافية',
        'forests': 'شاهد كل حلول الغابات الـ45 الإضافية',
        'space': 'شاهد كل حلول الفضاء الـ23 الإضافية',
        'europa': 'المزيد عن Europa Clipper من NASA',
        'mission': 'المزيد عن هذه المهمة',
    },
    'it': {
        'oceans': 'Vedi le altre 50 soluzioni per l’oceano',
        'lakes': 'Vedi le altre 17 soluzioni per i laghi',
        'rivers': 'Vedi le altre 28 soluzioni per i fiumi',
        'forests': 'Vedi le altre 45 soluzioni per le foreste',
        'space': 'Vedi le altre 23 soluzioni per lo spazio',
        'europa': 'Altro su Europa Clipper, dalla NASA',
        'mission': 'Altro su questa missione',
    },
    'he': {
        'oceans': 'צפו ב-50 פתרונות האוקיינוס הנוספים',
        'lakes': 'צפו ב-17 פתרונות האגמים הנוספים',
        'rivers': 'צפו ב-28 פתרונות הנהרות הנוספים',
        'forests': 'צפו ב-45 פתרונות היערות הנוספים',
        'space': 'צפו ב-23 פתרונות החלל הנוספים',
        'europa': 'עוד על Europa Clipper מ-NASA',
        'mission': 'עוד על המשימה הזו',
    },
}
OLD_HOME = {
    'en': (
        ('ocean-card', 'Oceans.html', 'Click here to view the additional 50'),
        ('lakes-card', 'Lakes.html', 'Click here to view the additional 17'),
        ('rivers-card', 'Rivers.html', 'Click here to view the additional 28'),
        ('forests-card', 'Deforestation.html', 'Click here to view the additional 45'),
        ('space-card', 'Space.html', 'Click here to view the additional 23'),
    ),
    'fr': (
        ('ocean-card', 'Oceans.html', 'Cliquez ici pour voir les 50 supplémentaires'),
        ('lakes-card', 'Lakes.html', 'Cliquez ici pour voir les 17 supplémentaires'),
        ('rivers-card', 'Rivers.html', 'Cliquez ici pour voir les 28 supplémentaires'),
        ('forests-card', 'Deforestation.html', 'Cliquez ici pour voir les 45 supplémentaires'),
        ('space-card', 'Space.html', 'Cliquez ici pour voir les 23 supplémentaires'),
    ),
    'es': (
        ('ocean-card', 'Oceans.html', 'Haz clic aquí para ver las 50 adicionales'),
        ('lakes-card', 'Lakes.html', 'Haz clic aquí para ver las 17 adicionales'),
        ('rivers-card', 'Rivers.html', 'Haz clic aquí para ver las 28 adicionales'),
        ('forests-card', 'Deforestation.html', 'Haz clic aquí para ver las 45 adicionales'),
        ('space-card', 'Space.html', 'Haz clic aquí para ver las 23 adicionales'),
    ),
    'ar': (
        ('ocean-card', 'Oceans.html', 'انقر هنا لعرض الـ50 الإضافية'),
        ('lakes-card', 'Lakes.html', 'انقر هنا لعرض الـ17 الإضافية'),
        ('rivers-card', 'Rivers.html', 'انقر هنا لعرض الـ28 الإضافية'),
        ('forests-card', 'Deforestation.html', 'انقر هنا لعرض الـ45 الإضافية'),
        ('space-card', 'Space.html', 'انقر هنا لعرض الـ23 الإضافية'),
    ),
    'it': (
        ('ocean-card', 'Oceans.html', 'Clicca qui per vedere le altre 50'),
        ('lakes-card', 'Lakes.html', 'Clicca qui per vedere le altre 17'),
        ('rivers-card', 'Rivers.html', 'Clicca qui per vedere le altre 28'),
        ('forests-card', 'Deforestation.html', 'Clicca qui per vedere le altre 45'),
        ('space-card', 'Space.html', 'Clicca qui per vedere le altre 23'),
    ),
    'he': (
        ('ocean-card', 'Oceans.html', 'לחצו כאן לצפייה ב-50 הנוספים'),
        ('lakes-card', 'Lakes.html', 'לחצו כאן לצפייה ב-17 הנוספים'),
        ('rivers-card', 'Rivers.html', 'לחצו כאן לצפייה ב-28 הנוספים'),
        ('forests-card', 'Deforestation.html', 'לחצו כאן לצפייה ב-45 הנוספים'),
        ('space-card', 'Space.html', 'לחצו כאן לצפייה ב-23 הנוספים'),
    ),
}
OLD_EUROPA = {
    'en': 'Click here for more information',
    'fr': 'Cliquez ici pour en savoir plus',
    'es': 'Haga clic aquí para más información',
    'ar': 'انقر هنا لمزيد من المعلومات',
    'it': 'Fai clic qui per maggiori informazioni',
    'he': 'לחצו כאן למידע נוסף',
}
HOME_KEY = {'ocean-card': 'oceans', 'lakes-card': 'lakes', 'rivers-card': 'rivers', 'forests-card': 'forests', 'space-card': 'space'}
BANNED = re.compile(
    r'degree|accredited|bachelor|B\.S\.|B\. Sc\.|بكالوريوس|תואר|laurea|diplôme|acreditad|معتمد|grado académico',
    re.I)

COURSES_UL = re.compile(r'(<ul class="spn-sub" id="spn-courses">)(.*?)(</ul>)', re.S)
SOON_BLOCK = re.compile(r'(?:<li><span class="spn-soon">.*?</span></li>){5}')
JSONLD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
META = re.compile(r'<meta\b[^>]*>', re.I)


def path_of(lang, base):
    return base if lang == 'en' else f'{lang}/{base}'


def page_url(lang):
    return SITE + ('' if lang == 'en' else lang + '/') + 'Future_Programs.html'


def check_lengths():
    for lang in LANGS:
        title, desc = TITLE[lang], DESC[lang]
        if len(title) > 60:
            raise SystemExit(f'title {lang} {len(title)} > 60: {title}')
        if len(desc) > 155:
            raise SystemExit(f'description {lang} {len(desc)} > 155: {desc}')
        if BANNED.search(title + desc + LEAD[lang] + PLANNED[lang] + OPEN[lang] + NAV[lang]):
            raise SystemExit(f'banned wording in {lang} copy')
        for name, blurb in TRACKS[lang]:
            if BANNED.search(name + blurb):
                raise SystemExit(f'banned wording in {lang} track {name}')


def set_meta(head, key, value):
    esc = EQ(value)
    found = 0

    def repl(m):
        nonlocal found
        tag = m.group(0)
        if not re.search(rf'(?:name|property)="{re.escape(key)}"', tag):
            return tag
        if not re.search(r'content="[^"]*"', tag):
            raise SystemExit(f'meta {key} has no content')
        found += 1
        return re.sub(r'content="[^"]*"', f'content="{esc}"', tag, count=1)

    head = META.sub(repl, head)
    if found != 1:
        raise SystemExit(f'meta {key} replaced {found} times')
    return head


def update_jsonld(head, lang, home_name):
    def repl(m):
        data = json.loads(m.group(2))
        kind = data.get('@type')
        if kind == 'BreadcrumbList':
            items = data['itemListElement']
            items[-1]['name'] = H1[lang]
            items[-1]['item'] = page_url(lang)
            if items[0].get('name') != home_name:
                raise SystemExit(f'{lang} breadcrumb home {items[0].get("name")!r} != {home_name!r}')
        elif kind == 'WebPage':
            data['name'] = H1[lang]
            data['description'] = DESC[lang]
            data['url'] = page_url(lang)
            data['dateModified'] = TODAY
            data['datePublished'] = TODAY
        raw = json.dumps(data, ensure_ascii=False, separators=(', ', ': '))
        return m.group(1) + raw + m.group(3)

    head, n = JSONLD.subn(repl, head)
    if n < 2:
        raise SystemExit(f'{lang} json-ld blocks {n}')
    return head


def build_main(lang, home_name):
    tracks = ''.join(f'<h3>{E(name)}</h3><p>{E(blurb)}</p>' for name, blurb in TRACKS[lang])
    buttons = ' '.join(f'<a class="btn" href="{href}">{E(label)}</a>' for label, href in BUTTONS[lang])
    crumb = (
        f'<nav aria-label="{EQ(CRUMB[lang])}" class="breadcrumb" hidden><ol>'
        f'<li><a href="index.html">{E(home_name)}</a></li>'
        f'<li><a href="Undergraduate_Studies.html">{E(STUDIES[lang])}</a></li>'
        f'<li><span aria-current="page">{E(H1[lang])}</span></li>'
        f'</ol></nav>'
    )
    return (
        '<main id="main">\n'
        f'<section class="page-hero hero-learn" id="top"><div class="page-hero-content">'
        f'<h1>{E(H1[lang])}</h1><p>{E(LEAD[lang])}</p></div></section>\n'
        f'{crumb}\n'
        f'<section class="sp-hub five-ws" id="planned"><h2>{E(H2_PLANNED[lang])}</h2>'
        f'<p>{E(PLANNED[lang])}</p>{tracks}</section>\n'
        f'<section class="sp-hub five-ws" id="open-now"><h2>{E(H2_OPEN[lang])}</h2>'
        f'<p>{E(OPEN[lang])}</p></section>\n'
        f'<section class="help-actions" id="more"><p>{buttons}</p></section>\n'
        '</main>'
    )


def build_pages():
    for lang in LANGS:
        src = path_of(lang, 'Editorial_Policy.html')
        dest = path_of(lang, 'Future_Programs.html')
        raw = open(src, encoding='utf-8').read()
        old_title = html.unescape(re.search(r'<title>(.*?)</title>', raw, re.S).group(1))
        head, body = raw.split('</head>', 1)
        home_name = None
        for m in JSONLD.finditer(head):
            data = json.loads(m.group(2))
            if data.get('@type') == 'BreadcrumbList':
                home_name = data['itemListElement'][0]['name']
        if not home_name:
            raise SystemExit(f'{lang} missing breadcrumb home name')
        head = head.replace('Editorial_Policy.html', 'Future_Programs.html')
        head, n = re.subn(r'<title>.*?</title>', f'<title>{E(TITLE[lang])}</title>', head, count=1, flags=re.S)
        if n != 1:
            raise SystemExit(f'{lang} title')
        for key, value in (
            ('description', DESC[lang]),
            ('og:title', TITLE[lang]),
            ('og:description', DESC[lang]),
            ('twitter:title', TITLE[lang]),
            ('twitter:description', DESC[lang]),
            ('og:image:alt', TITLE[lang]),
        ):
            head = set_meta(head, key, value)
        head = update_jsonld(head, lang, home_name)
        head, n = re.subn(
            r'https://media\.savingplanets\.com/assets/og/[^"\']+Editorial_Policy\.jpg[^"\']*',
            OG, head)
        if n != 2:
            raise SystemExit(f'{lang} og image replacements {n}')
        body, n = re.subn(
            r'<li class="lang-switch">.*?</li>',
            lambda m: m.group(0).replace('Editorial_Policy.html', 'Future_Programs.html'),
            body, count=1, flags=re.S)
        if n != 1:
            raise SystemExit(f'{lang} language switch')
        main = build_main(lang, home_name)
        if BANNED.search(main):
            raise SystemExit(f'banned wording in {lang} main')
        body, n = re.subn(r'<main id="main">.*?</main>', main, body, count=1, flags=re.S)
        if n != 1:
            raise SystemExit(f'{lang} main')
        old_q = urllib.parse.quote(old_title, safe='')
        new_q = urllib.parse.quote(TITLE[lang], safe='')

        def share(m):
            block = m.group(0).replace('Editorial_Policy.html', 'Future_Programs.html')
            if old_q not in block:
                raise SystemExit(f'{lang} share title not found')
            return block.replace(old_q, new_q)

        body, n = re.subn(r'<!-- SHARE:START -->.*?<!-- SHARE:END -->', share, body, count=1, flags=re.S)
        if n != 1:
            raise SystemExit(f'{lang} share block')
        page = head + '</head>' + body
        if page.count('href="Editorial_Policy.html"') < 1:
            raise SystemExit(f'{lang} lost the Editorial Policy link')
        if 'class="lang-switch"' not in page or page.count('Future_Programs.html') < 8:
            raise SystemExit(f'{lang} language links look short')
        switch = re.search(r'<li class="lang-switch">.*?</li>', page, re.S).group(0)
        if 'Editorial_Policy.html' in switch or switch.count('Future_Programs.html') != 6:
            raise SystemExit(f'{lang} language switch not retargeted')
        if lang in ('ar', 'he') and not re.search(r'<html[^>]*dir="rtl"', page):
            raise SystemExit(f'{lang} missing dir=rtl')
        open(dest, 'w', encoding='utf-8').write(page)
        print('wrote', dest, 'title', len(TITLE[lang]), 'desc', len(DESC[lang]))


def splice_nav():
    changed = 0
    already = 0
    skipped = 0
    for lang in LANGS:
        folder = '.' if lang == 'en' else lang
        for name in sorted(os.listdir(folder)):
            if not name.endswith('.html'):
                continue
            path = name if lang == 'en' else f'{lang}/{name}'
            raw = open(path, encoding='utf-8').read()
            m = COURSES_UL.search(raw)
            if not m:
                if '<li><span class="spn-soon">' in raw:
                    raise SystemExit(f'soon label outside the courses menu: {path}')
                skipped += 1
                continue
            inner = m.group(2)
            new_li = f'<li><a href="Future_Programs.html">{E(NAV[lang])}</a></li>'
            if SOON_BLOCK.fullmatch(inner.strip()) or SOON_BLOCK.search(inner):
                hits = SOON_BLOCK.findall(inner)
                if len(hits) != 1:
                    raise SystemExit(f'{path} soon blocks {len(hits)}')
                new_inner = SOON_BLOCK.sub(new_li, inner, count=1)
            elif new_li in inner and '<li><span class="spn-soon">' not in inner:
                already += 1
                new_inner = inner
            else:
                raise SystemExit(f'{path} courses menu is neither the five labels nor the new link')
            if '<li><span class="spn-soon">' in new_inner:
                raise SystemExit(f'{path} still has a coming-soon label')
            page = raw[:m.start(2)] + new_inner + raw[m.end(2):]
            if os.path.basename(path) == 'Future_Programs.html':
                page = page.replace(' aria-current="page"', '')
                page = page.replace(' class="spn-dd is-current"', ' class="spn-dd"')
                needle = '<li><a href="Future_Programs.html">'
                if page.count(needle) != 1:
                    raise SystemExit(f'{path} future link count {page.count(needle)}')
                page = page.replace(needle, '<li><a href="Future_Programs.html" aria-current="page">', 1)
                trig = '<li class="spn-dd"><a class="spn-trig spn-trig-link" href="Undergraduate_Studies.html" aria-expanded="false" aria-controls="spn-courses">'
                if trig not in page:
                    raise SystemExit(f'{path} missing courses trigger')
                page = page.replace(trig, trig.replace('class="spn-dd"', 'class="spn-dd is-current"', 1), 1)
            if page != raw:
                # Language switch bytes stay put on every page except the new ones,
                # where current-page markup moves from About to this page.
                if os.path.basename(path) != 'Future_Programs.html':
                    old_sw = re.search(r'<li class="lang-switch">.*?</li>', raw, re.S)
                    new_sw = re.search(r'<li class="lang-switch">.*?</li>', page, re.S)
                    if not old_sw or old_sw.group(0) != new_sw.group(0):
                        raise SystemExit(f'{path} language switch changed')
                open(path, 'w', encoding='utf-8').write(page)
                changed += 1
    print(f'nav: {changed} pages updated, {already} already linked, {skipped} without this menu')


def replace_once(path, old, new):
    raw = open(path, encoding='utf-8').read()
    if old not in raw:
        if new in raw:
            return
        raise SystemExit(f'{path} missing {old!r}')
    if raw.count(old) != 1:
        raise SystemExit(f'{path} has {raw.count(old)} copies of {old!r}')
    open(path, 'w', encoding='utf-8').write(raw.replace(old, new, 1))


def fix_anchors():
    for lang in LANGS:
        home = path_of(lang, 'index.html')
        raw = open(home, encoding='utf-8').read()
        for card, href, old in OLD_HOME[lang]:
            new = ANCHORS[lang][HOME_KEY[card]]
            # Keep the href. Drop the aria-label once the visible text names the destination.
            pat = rf'<a class="sol-more" href="{href}"(?: aria-label="[^"]*")?>{re.escape(old)}</a>'
            raw, n = re.subn(pat, f'<a class="sol-more" href="{href}">{E(new)}</a>', raw, count=1)
            if n != 1:
                if f'<a class="sol-more" href="{href}">{E(new)}</a>' in raw:
                    continue
                raise SystemExit(f'{home} {card} not replaced')
        open(home, 'w', encoding='utf-8').write(raw)
        space = path_of(lang, 'Space.html')
        replace_once(
            space,
            f'rel="noopener">{OLD_EUROPA[lang]}</a>',
            f'rel="noopener">{E(ANCHORS[lang]["europa"])}</a>')
        voyages = path_of(lang, 'Voyages.html')
        replace_once(
            voyages,
            f'"more": "{OLD_EUROPA[lang]}"',
            f'"more": "{ANCHORS[lang]["mission"]}"')
        data = f'assets/data/sat-view.{lang}.json'
        replace_once(
            data,
            f'"more":"{OLD_EUROPA[lang]}"',
            f'"more":"{ANCHORS[lang]["mission"]}"')
    replace_once(
        'assets/sat-view.js',
        "ui.more || 'Click here for more information'",
        "ui.more || 'More about this mission'")
    print('anchors: homepage, Space, Voyages, sat-view strings')


def add_sitemap():
    alts = ''.join(
        f'<xhtml:link rel="alternate" hreflang="{lang}" href="{page_url(lang)}"/>' for lang in LANGS)
    alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{page_url("en")}"/>'
    for lang in LANGS:
        name = f'sitemap-{lang}.xml'
        raw = open(name, encoding='utf-8').read()
        loc = page_url(lang)
        if f'<loc>{loc}</loc>' in raw:
            continue
        marker = f'<loc>{SITE + ("" if lang == "en" else lang + "/")}From_Classroom_to_Solution.html</loc>'
        line_at = raw.find(marker)
        if line_at < 0:
            raise SystemExit(f'{name} missing From Classroom entry')
        end = raw.find('\n', line_at)
        block = f'  <url><loc>{loc}</loc>{alts}<lastmod>{TODAY}</lastmod></url>\n'
        raw = raw[:end + 1] + block + raw[end + 1:]
        open(name, 'w', encoding='utf-8').write(raw)
        print('sitemap', name)
    index = open('sitemap.xml', encoding='utf-8').read()
    index2 = index
    for lang in LANGS:
        index2 = index2.replace(
            f'<loc>{SITE}sitemap-{lang}.xml</loc><lastmod>2026-12-13</lastmod>',
            f'<loc>{SITE}sitemap-{lang}.xml</loc><lastmod>{TODAY}</lastmod>',
            1)
    if index2 != index:
        open('sitemap.xml', 'w', encoding='utf-8').write(index2)
        print('sitemap index lastmod', TODAY)


def main():
    check_lengths()
    build_pages()
    splice_nav()
    fix_anchors()
    add_sitemap()


if __name__ == '__main__':
    main()
