#!/usr/bin/env python3
"""Oct 30 2026 (founder-approved): Vision strip on the homepage, directly under the locked hero
(before the parked template / numbers strip). English copy is founder text (305 solutions, not 246).
fr/es/ar/it/he are machine-drafted and carry the same reader note as Learn_Rocket_Propulsion
(scripts/rocket_path_text.py UI['mt']).

The Before Saving Planets chip is not rendered (founder: take that control off). Explore solutions
stays, as a crystal-water liquid-glass pill (same recipe as the homepage, Ways to Help, and Match
buttons) using the water solid #0a4f78 so the label stays readable on the light Vision band.

Writes <!-- VISION:START/END --> on index.html in all 6 languages, mirrors the new strings into
i18n/<lang>.json (so i18n-build can translate the block), then re-stamps each translation's
i18n-source hash. build-home-trim.py keeps this block visible under the hero. Idempotent.
Run after build-home-trim.py and build-home-numbers.py (weekly-sync.sh).
"""
import os, re, json, html, importlib.util
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
E = lambda s: html.escape(s, quote=False)
LANGS = ('en', 'fr', 'es', 'ar', 'it', 'he')
# Same machine-draft line as scripts/rocket_path_text.py (empty in English).
MT = {
 'en': '',
 'fr': 'Traduction rédigée par machine, à relire.',
 'es': 'Traducción redactada por máquina, pendiente de revisión.',
 'ar': 'ترجمة آلية بانتظار المراجعة.',
 'it': 'Traduzione redatta a macchina, da rivedere.',
 'he': 'תרגום מכונה, ממתין לבדיקה.',
}
T = {
 'h': {'en': 'Vision', 'fr': 'Vision', 'es': 'Visión', 'ar': 'الرؤية', 'it': 'Visione', 'he': 'חזון'},
 'p': {
  'en': 'A world where every learner can see that people are already healing the planet \u2014 and know exactly how to join in. From Earth\u2019s deep-time story on BeforeSavingPlanets to today\u2019s working solutions here, we turn wonder into clear next steps: learning tracks, teacher and kids\u2019 tools, a world map of real projects, and 305 solutions across 11 hubs in six languages. No doom. Just free, sourced education that showcases what works and points families, classrooms, and communities to trusted ways to help.',
  'fr': 'Un monde où chaque personne qui apprend voit que des gens guérissent déjà la planète \u2014 et sait exactement comment s\u2019y joindre. De l\u2019histoire de la Terre sur le temps long, sur BeforeSavingPlanets, aux solutions qui marchent ici aujourd\u2019hui, nous changeons l\u2019émerveillement en prochaines étapes claires : parcours d\u2019apprentissage, outils pour les enseignants et les enfants, une carte mondiale de projets réels, et 305 solutions dans 11 pôles en six langues. Pas de catastrophisme. Juste une éducation gratuite et sourcée qui montre ce qui fonctionne et oriente les familles, les classes et les communautés vers des façons fiables d\u2019aider.',
  'es': 'Un mundo en el que cada persona que aprende vea que la gente ya está sanando el planeta, y sepa exactamente cómo sumarse. De la historia de la Tierra en el tiempo profundo, en BeforeSavingPlanets, a las soluciones que funcionan hoy aquí, convertimos el asombro en pasos claros: rutas de aprendizaje, herramientas para docentes y niños, un mapa mundial de proyectos reales y 305 soluciones en 11 centros en seis idiomas. Sin fatalismo. Solo educación gratuita y con fuentes, que muestra lo que funciona y señala a familias, aulas y comunidades formas de ayuda de confianza.',
  'ar': 'عالم يرى فيه كل متعلّم أن الناس يشفون الكوكب بالفعل \u2014 ويعرف تمامًا كيف ينضم. من قصة الأرض في الزمن العميق على BeforeSavingPlanets إلى الحلول العاملة هنا اليوم، نحوّل الدهشة إلى خطوات تالية واضحة: مسارات تعلّم، وأدوات للمعلمين والأطفال، وخريطة عالمية لمشاريع حقيقية، و305 حلًا في 11 مركزًا بست لغات. بلا سوداوية. فقط تعليم مجاني وموثّق المصادر يعرض ما ينجح ويوجّه الأسر والصفوف والمجتمعات إلى طرق موثوقة للمساعدة.',
  'it': 'Un mondo in cui ogni persona che impara vede che la gente sta già guarendo il pianeta \u2014 e sa esattamente come unirsi. Dalla storia della Terra nel tempo profondo su BeforeSavingPlanets alle soluzioni che funzionano oggi qui, trasformiamo lo stupore in prossimi passi chiari: percorsi di apprendimento, strumenti per insegnanti e bambini, una mappa mondiale di progetti reali e 305 soluzioni in 11 hub in sei lingue. Niente catastrofismo. Solo educazione gratuita e con fonti, che mostra ciò che funziona e indica a famiglie, classi e comunità modi affidabili per aiutare.',
  'he': 'עולם שבו כל לומד רואה שאנשים כבר מרפאים את כוכב הלכת \u2014 ויודע בדיוק איך להצטרף. מסיפור הזמן העמוק של כדור הארץ ב-BeforeSavingPlanets ועד לפתרונות שעובדים כאן היום, אנחנו הופכים פליאה לצעדים הבאים ברורים: מסלולי למידה, כלים למורים ולילדים, מפת עולם של פרויקטים אמיתיים, ו-305 פתרונות ב-11 מרכזים בשש שפות. בלי ייאוש. רק חינוך חינמי ומבוסס מקורות, שמראה מה עובד ומכוון משפחות, כיתות וקהילות לדרכים מהימנות לעזור.',
 },
 'story': {
  'en': 'Where Earth\u2019s story begins \u2192',
  'fr': 'Là où l\u2019histoire de la Terre commence \u2192',
  'es': 'Donde empieza la historia de la Tierra \u2192',
  'ar': 'حيث تبدأ قصة الأرض \u2192',
  'it': 'Dove inizia la storia della Terra \u2192',
  'he': 'שם מתחיל סיפור כדור הארץ \u2192',
 },
 'explore': {
  'en': 'Explore solutions',
  'fr': 'Explorer les solutions',
  'es': 'Explorar soluciones',
  'ar': 'استكشف الحلول',
  'it': 'Esplora le soluzioni',
  'he': 'לחקור פתרונות',
 },
}
# Water solid is body[data-glass-tint=water] --lg-solid. The 22% top highlight matches the
# liquid-glass buttons and still clears 4.5:1 for white type on #0a4f78 (hover stops at 24%).
CSS = ('<style>.home-vision{max-width:860px;margin:1.25rem auto 0;padding:0 1rem 1.25rem;text-align:center}'
       '.home-vision h2{margin:0 0 .55rem}.home-vision .hv-p{margin:.35rem auto 0;line-height:1.55;max-width:46rem}'
       '.hv-chips{display:flex;flex-wrap:wrap;gap:.6rem;justify-content:center;margin:.9rem 0 0;padding:0}'
       '.hv-chip{position:relative;display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;min-height:44px;min-width:44px;padding:.7rem 1.35rem;border-radius:999px;font-weight:800;text-decoration:none;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.45);'
       'background:linear-gradient(180deg,rgba(255,255,255,.22),rgba(255,255,255,.06)),#0a4f78;border:1px solid rgba(160,225,255,.55);'
       'box-shadow:inset 0 1px 0 rgba(255,255,255,.55),inset 0 -1px 0 rgba(255,255,255,.08),0 6px 20px rgba(0,40,70,.28),0 0 12px rgba(0,156,222,.35);'
       '-webkit-backdrop-filter:blur(14px) saturate(180%);backdrop-filter:blur(14px) saturate(180%)}'
       '.hv-chip:hover{background:linear-gradient(180deg,rgba(255,255,255,.24),rgba(255,255,255,.08)),#0a4f78}'
       '.hv-chip:focus-visible{outline:3px solid #003755;outline-offset:3px}'
       'html.dark .hv-chip:focus-visible{outline-color:#8fd3ff}'
       '.hv-mt{font-size:.85rem;opacity:.8;margin:.75rem 0 0}'
       '@supports not ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))){.hv-chip{background:#0a4f78}}'
       '@media (prefers-reduced-transparency:reduce),(prefers-contrast:more){.hv-chip{background:#0a4f78;background-image:none;-webkit-backdrop-filter:none;backdrop-filter:none;box-shadow:none}}'
       '@media (prefers-contrast:more){.hv-chip{border:2px solid #fff}}'
       '@media (forced-colors:active){.hv-chip{border:1px solid ButtonText;forced-color-adjust:auto}}'
       '</style>')
R = re.compile(r'<!-- VISION:START -->.*?<!-- VISION:END -->', re.S)

def section_end(s, i):
    d, j = 0, i
    while True:
        a, b = s.find('<section', j), s.find('</section>', j)
        if a != -1 and a < b:
            d += 1; j = a + 8
        else:
            d -= 1; j = b + len('</section>')
            if d == 0: return j

# Founder copy, Dec 2026. The classroom paragraph follows the live vision paragraph on the
# homepage and on About. The "what makes us different" block is About only.
# Solution counts match the vision sentence already on that language's page (314, or 305 in ar/he).
# Course and policy names are the labels already in the nav and on those pages.
COURSES = {
 'en': 'Undergraduate Studies',
 'fr': 'Études de premier cycle',
 'es': 'Estudios de pregrado',
 'ar': 'الدراسات الجامعية الأولى',
 'it': 'Studi di primo livello',
 'he': 'לימודי תואר ראשון',
}
CLASS_A = {
 'en': "Every solution on Saving Planets began in a classroom: someone learned the science, then put it to work. That's why ",
 'fr': "Chaque solution sur Saving Planets a commencé dans une salle de classe : quelqu'un a appris la science, puis l'a mise en pratique. C'est pourquoi ",
 'es': 'Cada solución en Saving Planets empezó en un aula: alguien aprendió la ciencia y luego la puso en práctica. Por eso ',
 'ar': 'بدأ كل حل على Saving Planets في صف دراسي: تعلّم أحدهم العلم، ثم وضعه موضع العمل. لذلك تقع ',
 'it': "Ogni soluzione su Saving Planets è cominciata in un'aula: qualcuno ha imparato la scienza, poi l'ha messa in pratica. Per questo ",
 'he': 'כל פתרון ב-Saving Planets התחיל בכיתה: מישהו למד את המדע, ואז הוציא אותו אל הפועל. לכן ',
}
CLASS_B = {
 'en': ' sits in our main menu. Our free study guides in six languages give each of us the same knowledge behind the 314 solutions, so the next one can start with you.',
 'fr': ' figure dans notre menu principal. Nos guides d\'étude gratuits en six langues donnent à chacun de nous les mêmes connaissances qui sous-tendent les 314 solutions, pour que la prochaine puisse commencer avec vous.',
 'es': ' está en nuestro menú principal. Nuestras guías de estudio gratuitas en seis idiomas dan a cada uno de nosotros el mismo conocimiento que hay detrás de las 314 soluciones, para que la siguiente pueda empezar contigo.',
 'ar': ' في قائمتنا الرئيسية. تمنحنا أدلة الدراسة المجانية بست لغات المعرفة نفسها التي تقف وراء 305 حلًا، ليبدأ الحل التالي معك.',
 'it': ' sta nel nostro menu principale. Le nostre guide di studio gratuite in sei lingue danno a ciascuno di noi le stesse conoscenze che stanno dietro le 314 soluzioni, così la prossima può cominciare da te.',
 'he': ' נמצאים בתפריט הראשי שלנו. מדריכי הלימוד החינמיים שלנו בשש שפות נותנים לכל אחד מאיתנו את אותו הידע שמאחורי 305 הפתרונות, כדי שהפתרון הבא יוכל להתחיל איתך.',
}
DIFF_H = {
 'en': 'What makes Saving Planets different',
 'fr': 'Ce qui rend Saving Planets différent',
 'es': 'Lo que hace diferente a Saving Planets',
 'ar': 'ما الذي يميّز Saving Planets',
 'it': 'Che cosa rende Saving Planets diverso',
 'he': 'מה מייחד את Saving Planets',
}
DIFF_1 = {
 'en': "From what's working to how to do it yourself. Most climate sites stop at the news or a donate button. We pair 314 vetted solutions with free courses, teacher sheets and kids' tools that teach the skills behind them.",
 'fr': "De ce qui fonctionne à la façon de le faire soi-même. La plupart des sites sur le climat s'arrêtent à l'actualité ou à un bouton de don. Nous associons 314 solutions vérifiées à des cours gratuits, des fiches enseignants et des outils pour les enfants qui enseignent les compétences derrière ces solutions.",
 'es': 'De lo que ya funciona a cómo hacerlo uno mismo. La mayoría de los sitios sobre el clima se detienen en la noticia o en un botón de donación. Juntamos 314 soluciones comprobadas con cursos gratis, fichas docentes y herramientas para niños que enseñan las habilidades que hay detrás.',
 'ar': 'مما ينجح إلى كيف تفعله بنفسك. تتوقف معظم مواقع المناخ عند الخبر أو عند زر التبرع. نجمع 305 حلًا مُراجَعًا مع دورات مجانية، وأوراق المعلمين، وأدوات الأطفال التي تعلّم المهارات الكامنة وراءها.',
 'it': 'Da ciò che funziona a come farlo da sé. La maggior parte dei siti sul clima si ferma alla notizia o a un pulsante per donare. Affianchiamo 314 soluzioni verificate a corsi gratuiti, schede per insegnanti e strumenti per i bambini che insegnano le competenze che stanno dietro.',
 'he': 'ממה שכבר עובד אל איך לעשות זאת בעצמכם. רוב אתרי האקלים נעצרים בחדשות או בכפתור תרומה. אנחנו מצמידים 305 פתרונות שנבדקו לקורסים חינמיים, לדפי מורים ולכלים לילדים שמלמדים את הכישורים שמאחוריהם.',
}
# Item 2 is split so the three page names stay links. Names match each language's page heading.
EVAL = {
 'en': 'How We Evaluate',
 'fr': 'Comment nous évaluons les solutions',
 'es': 'Cómo evaluamos las soluciones',
 'ar': 'كيف نقيّم الحلول',
 'it': 'Come valutiamo le soluzioni',
 'he': 'איך אנחנו מעריכים פתרונות',
}
CORR = {
 'en': 'Corrections',
 'fr': 'Corrections',
 'es': 'Correcciones',
 'ar': 'التصحيحات',
 'it': 'Correzioni',
 'he': 'תיקונים',
}
PROV = {
 'en': 'media provenance',
 'fr': 'provenance des médias libres',
 'es': 'procedencia de los medios libres',
 'ar': 'مصدر الوسائط المجانية',
 'it': 'provenienza dei media liberi',
 'he': 'מקור המדיה החופשית',
}
DIFF_2A = {
 'en': "Every fact checked before it's published. Our ",
 'fr': "Chaque fait est vérifié avant d'être publié. Notre page « ",
 'es': 'Cada dato se comprueba antes de publicarse. Nuestra página ',
 'ar': 'تُراجَع كل حقيقة قبل نشرها. تعرض صفحة ',
 'it': 'Ogni fatto è controllato prima della pubblicazione. La nostra pagina ',
 'he': 'כל עובדה נבדקת לפני הפרסום. העמוד ',
}
DIFF_2B = {
 'en': ' page, public ',
 'fr': ' », le journal public des ',
 'es': ', el registro público de ',
 'ar': '، وسجل ',
 'it': ', il registro pubblico delle ',
 'he': ', יומן ה',
}
DIFF_2C = {
 'en': ' log and ',
 'fr': ' et la ',
 'es': ' y la ',
 'ar': ' العلني، و',
 'it': ' e la ',
 'he': ' הפומבי ו',
}
DIFF_2D = {
 'en': ' show our work, and every course cites its sources, a discipline our founder carried over from more than 20 years in intelligence work.',
 'fr': " montrent notre travail, et chaque cours cite ses sources, une discipline que notre fondateur a apportée de plus de 20 ans de travail dans le renseignement.",
 'es': ' muestran nuestro trabajo, y cada curso cita sus fuentes, una disciplina que nuestro fundador trajo de más de 20 años de trabajo de inteligencia.',
 'it': " mostrano il nostro lavoro, e ogni corso cita le sue fonti, una disciplina che il nostro fondatore ha portato da più di 20 anni di lavoro nell'intelligence.",
 'ar': ' عملنا، ويذكر كل مقرر مصادره، وهو انضباط نقله مؤسسنا من أكثر من 20 عامًا في العمل الاستخباري.',
 'he': ' מראים את העבודה שלנו, וכל קורס מציין את מקורותיו, משמעת שהמייסד שלנו הביא מיותר מ-20 שנה בעבודת מודיעין.',
}
DIFF_3 = {
 'en': 'Free, open and reusable. Our courses are built as open educational resources, so teachers anywhere can use and adapt them at no cost.',
 'fr': "Gratuit, ouvert et réutilisable. Nos cours sont conçus comme des ressources éducatives libres, pour que les enseignants, où qu'ils soient, puissent les utiliser et les adapter sans frais.",
 'es': 'Gratis, abierto y reutilizable. Nuestros cursos están hechos como recursos educativos abiertos, para que los docentes de cualquier lugar puedan usarlos y adaptarlos sin costo.',
 'ar': 'مجاني ومفتوح وقابل لإعادة الاستخدام. بُنيت مقرراتنا كموارد تعليمية مفتوحة، ليتمكن المعلمون في أي مكان من استخدامها وتكييفها بلا تكلفة.',
 'it': 'Gratuito, aperto e riutilizzabile. I nostri corsi sono costruiti come risorse educative aperte, così gli insegnanti, ovunque siano, possono usarli e adattarli senza costi.',
 'he': 'חינם, פתוח וניתן לשימוש חוזר. הקורסים שלנו בנויים כמשאבים חינוכיים פתוחים, כדי שמורים בכל מקום יוכלו להשתמש בהם ולהתאים אותם בלי עלות.',
}
# Long, unique sentences only. Short link labels (Undergraduate Studies, How We Evaluate,
# Corrections, media provenance) are already used all over the site, so they are not added
# as i18n keys: a site-wide replace would retitle pages this copy does not touch.
I18N_EXTRA = ('class_a', 'class_b', 'diff_h', 'diff_1', 'diff_3', 'diff_2a', 'diff_2d')
_EXTRA = {
 'class_a': CLASS_A, 'class_b': CLASS_B, 'diff_h': DIFF_H, 'diff_1': DIFF_1,
 'diff_3': DIFF_3, 'diff_2a': DIFF_2A, 'diff_2d': DIFF_2D,
}

# Approved English homepage copy (Dec 28). Other languages and the About page retain
# their existing copy pending a separate localization review.
HOME_IMPACT_EN = 'From the ocean floor to the stars, people are making a difference. Discover real solutions, learn the science behind them, and find your own way to make our world better.'
HOME_VISION_H_EN = 'Our Vision'
HOME_VISION_P1_EN = 'To inspire a generation that turns knowledge into action. Imagine cleaner oceans, thriving rivers and lakes, forests growing back, and discoveries that help us protect our planet. Whether you remove plastic, plant three trees for every one taken, teach a lesson or develop the next breakthrough, your passion matters.'
HOME_VISION_P2_EN = 'Saving Planets exists to make that journey possible: free education, real solutions and meaningful ways to help, accessible to everyone in six languages.'
HOME_VISION_FINAL_EN = 'The next solution could begin with you.'

def patch_english_hero(s):
    pattern = r'(<p class="hero-example">).*?(</p>)'
    s, n = re.subn(pattern, lambda m: m.group(1) + E(HOME_IMPACT_EN) + m.group(2), s, count=1, flags=re.S)
    if n != 1:
        raise SystemExit('No English homepage impact paragraph')
    return s

def class_inner(l):
    return E(CLASS_A[l]) + f'<a href="Undergraduate_Studies.html">{E(COURSES[l])}</a>' + E(CLASS_B[l])

def class_block(l, about=False):
    if l == 'en' and not about:
        p2 = E(HOME_VISION_P2_EN).replace('free education', '<a href="Undergraduate_Studies.html">free education</a>', 1)
        return ('<!-- HV-CLASS:START -->'
                f'<p class="hv-p">{p2}</p>'
                f'<p class="hv-p"><strong>{E(HOME_VISION_FINAL_EN)}</strong></p>'
                '<!-- HV-CLASS:END -->')
    p = f'<p>{class_inner(l)}</p>' if about else f'<p class="hv-p">{class_inner(l)}</p>'
    mark = 'ABOUT-CLASS' if about else 'HV-CLASS'
    return f'<!-- {mark}:START -->{p}<!-- {mark}:END -->'

def diff_block(l):
    p2 = (E(DIFF_2A[l])
          + f'<a href="How_We_Evaluate.html">{E(EVAL[l])}</a>'
          + E(DIFF_2B[l])
          + f'<a href="Corrections.html">{E(CORR[l])}</a>'
          + E(DIFF_2C[l])
          + f'<a href="Media_Provenance.html">{E(PROV[l])}</a>'
          + E(DIFF_2D[l]))
    return ('<!-- ABOUT-DIFF:START -->'
            f'<h2 id="diff-h">{E(DIFF_H[l])}</h2>'
            f'<p>{E(DIFF_1[l])}</p><p>{p2}</p><p>{E(DIFF_3[l])}</p>'
            '<!-- ABOUT-DIFF:END -->')

def splice(s, mark, block, anchor_rx):
    rx = re.compile(r'<!-- ' + mark + r':START -->.*?<!-- ' + mark + r':END -->', re.S)
    if rx.search(s):
        return rx.sub(lambda m: block, s, count=1)
    m = anchor_rx.search(s)
    if not m:
        raise SystemExit('no anchor for ' + mark)
    return s[:m.end()] + block + s[m.end():]

def patch_home(s, l):
    """Insert the classroom paragraph after the live vision paragraph.
    Does not rewrite <!-- VISION:START --> (that marker holds the parked formula scatter)."""
    anchor = re.compile(r'<section class="home-vision" id="vision"[\s\S]*?<p class="hv-p">[\s\S]*?</p>')
    if l == 'en':
        s, n = anchor.subn(lambda m: re.sub(r'(<h2 id="vision-h">).*?(</h2>)',
                                            lambda h: h.group(1) + E(HOME_VISION_H_EN) + h.group(2),
                                            re.sub(r'(<p class="hv-p">).*?(</p>)',
                                                   lambda p: p.group(1) + E(HOME_VISION_P1_EN) + p.group(2),
                                                   m.group(0), count=1, flags=re.S),
                                            count=1, flags=re.S), s, count=1)
        if n != 1:
            raise SystemExit('No English homepage vision paragraph')
    return splice(s, 'HV-CLASS', class_block(l, about=False), anchor)

def patch_about(s, l):
    """Classroom paragraph, then the three-item difference block, after the About vision paragraph."""
    anchor = re.compile(r'<h2 id="vision-h">[\s\S]*?</h2>\s*<p>[\s\S]*?</p>')
    s = splice(s, 'ABOUT-CLASS', class_block(l, about=True), anchor)
    return splice(s, 'ABOUT-DIFF', diff_block(l), re.compile(r'<!-- ABOUT-CLASS:START -->.*?<!-- ABOUT-CLASS:END -->', re.S))

def block(l):
    heading = HOME_VISION_H_EN if l == 'en' else T['h'][l]
    first = HOME_VISION_P1_EN if l == 'en' else T['p'][l]
    note = f'<p class="hv-mt" role="note"><small>\U0001f916 {E(MT[l])}</small></p>' if MT[l] else ''
    return ('<!-- VISION:START -->' + CSS +
            f'<section class="home-vision" id="vision" aria-labelledby="vision-h"><h2 id="vision-h">{E(heading)}</h2>'
            f'<p class="hv-p">{E(first)}</p>'
            + class_block(l) +
            f'<p class="hv-chips"><a class="hv-chip" href="Solutions.html">{E(T["explore"][l])}</a></p>{note}</section><!-- VISION:END -->')

def put(s, l):
    if l == 'en':
        s = patch_english_hero(s)
    # The live vision is the home-vision section inside the hero. Keep it, and only add the
    # classroom paragraph. Replacing <!-- VISION:START --> would wipe the parked formula scatter.
    if 'id="vision"' in s and 'class="home-vision"' in s:
        return patch_home(s, l)
    b = block(l)
    if R.search(s): return R.sub(lambda m: b, s, count=1)
    m = re.search(r'<section class="hero[ "]', s)
    if not m: raise SystemExit('no homepage hero')
    i = section_end(s, m.start())
    return s[:i] + b + s[i:]

def upsert_i18n():
    """Append or replace the Vision strings in i18n/<lang>.json without rewriting the rest of the file."""
    # 'p' stays out of this upsert: the live vision sentence is maintained in the HTML,
    # and the generator's older paragraph is not the one on the page.
    keys = ('h', 'story', 'explore')
    for lang in LANGS:
        if lang == 'en': continue
        path = f'i18n/{lang}.json'
        raw = open(path, encoding='utf8').read()
        data = json.loads(raw)
        pairs = [(T[k]['en'], T[k][lang]) for k in keys]
        missing, stale = [], []
        for k, v in pairs:
            if k not in data: missing.append((k, v))
            elif data[k] != v: stale.append((k, v))
        if not missing and not stale: continue
        for k, v in stale:
            key = json.dumps(k, ensure_ascii=False)
            line = key + ': ' + json.dumps(v, ensure_ascii=False)
            pat = re.compile('^' + re.escape(key) + r': .*', re.M)
            raw2, n = pat.subn(line, raw, count=1)
            if n != 1: raise SystemExit(f'{path}: could not replace {k[:40]!r}')
            raw = raw2
        if missing:
            body = raw.rstrip()
            end = body.rfind('}')
            head = body[:end].rstrip()
            if not head.endswith(','): head += ','
            extra = ',\n'.join(json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(v, ensure_ascii=False) for k, v in missing)
            raw = head + '\n' + extra + '\n}\n'
        json.loads(raw)
        open(path, 'w', encoding='utf8').write(raw if raw.endswith('\n') else raw + '\n')
        print(lang, 'i18n vision strings', len(missing), 'added', len(stale), 'updated')

def upsert_extra():
    """Add the new founder sentences to i18n/<lang>.json. Link labels are intentionally omitted."""
    for lang in LANGS:
        if lang == 'en': continue
        path = f'i18n/{lang}.json'
        raw = open(path, encoding='utf8').read()
        data = json.loads(raw)
        missing = []
        for key in I18N_EXTRA:
            k, v = _EXTRA[key]['en'].strip(), _EXTRA[key][lang].strip()
            if k not in data:
                missing.append((k, v))
            elif data[k] != v:
                keyj = json.dumps(k, ensure_ascii=False)
                line = keyj + ': ' + json.dumps(v, ensure_ascii=False)
                pat = re.compile('^' + re.escape(keyj) + r': .*', re.M)
                def repl(m, line=line):
                    comma = ',' if m.group(0).rstrip().endswith(',') else ''
                    return line + comma
                raw2, n = pat.subn(repl, raw, count=1)
                if n != 1: raise SystemExit(f'{path}: could not replace extra {k[:40]!r}')
                raw = raw2
        if missing:
            body = raw.rstrip()
            end = body.rfind('}')
            head = body[:end].rstrip()
            if not head.endswith(','): head += ','
            extra = ',\n'.join(json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(v, ensure_ascii=False) for k, v in missing)
            raw = head + '\n' + extra + '\n}\n'
        json.loads(raw)
        open(path, 'w', encoding='utf8').write(raw if raw.endswith('\n') else raw + '\n')
        print(lang, 'i18n founder copy', len(missing), 'added')

def restamp(page):
    H = ib.src_hash(page)
    for l in ('fr', 'es', 'ar', 'it', 'he'):
        f = l + '/' + page
        s = open(f, encoding='utf8').read()
        s2, n = re.subn(r'(<meta content="' + re.escape(page) + r' )[0-9a-f]{12}(" name="i18n-source"/?>)',
                        lambda m, H=H: m.group(1) + H + m.group(2), s, count=1)
        if n != 1: raise SystemExit(f'no i18n-source in {f}')
        open(f, 'w', encoding='utf8').write(s2)
    return H

s = put(open('index.html', encoding='utf8').read(), 'en')
open('index.html', 'w', encoding='utf8').write(s)
sp = importlib.util.spec_from_file_location('ib', 'scripts/i18n-build.py')
ib = importlib.util.module_from_spec(sp); sp.loader.exec_module(ib)
H = ib.src_hash('index.html')
for l in ('fr', 'es', 'ar', 'it', 'he'):
    f = l + '/index.html'
    s = put(open(f, encoding='utf8').read(), l)
    s = re.sub(r'(<meta content="index\.html )[0-9a-f]{12}(" name="i18n-source"/?>)', lambda m: m.group(1) + H + m.group(2), s, count=1)
    open(f, 'w', encoding='utf8').write(s)
for l, prefix in (('', ''), ('fr', 'fr/'), ('es', 'es/'), ('ar', 'ar/'), ('it', 'it/'), ('he', 'he/')):
    f = prefix + 'About.html'
    s = patch_about(open(f, encoding='utf8').read(), l or 'en')
    open(f, 'w', encoding='utf8').write(s)
upsert_i18n()
upsert_extra()
H = restamp('index.html')
HA = restamp('About.html')
# Live vision sentence stays. The new paragraph follows it. About also gets the difference block.
# The parked formula scatter inside VISION:START stays put.
page = open('index.html', encoding='utf8').read()
about = open('About.html', encoding='utf8').read()
assert HOME_IMPACT_EN in page
assert '<h2 id="vision-h">Our Vision</h2>' in page
assert HOME_VISION_P1_EN in page
assert E(HOME_VISION_P2_EN).replace('free education', '<a href="Undergraduate_Studies.html">free education</a>', 1) in page
assert '<strong>' + E(HOME_VISION_FINAL_EN) + '</strong>' in page
assert page.count('HV-CLASS:START') == 1
assert 'af-note' in page and 'VISION:START' in page
assert 'beforesavingplanets.com' not in page
assert 'What makes Saving Planets different' in about
assert about.count('ABOUT-DIFF:START') == 1
assert 'How_We_Evaluate.html' in about and 'Media_Provenance.html' in about
assert '246 solutions across 11 hubs' not in T['p']['en']
for l, n in (('ar', '305'), ('he', '305'), ('fr', '314'), ('es', '314'), ('it', '314')):
    home = open(f'{l}/index.html', encoding='utf8').read()
    ab = open(f'{l}/About.html', encoding='utf8').read()
    assert home.count('HV-CLASS:START') == 1, l
    assert ab.count('ABOUT-DIFF:START') == 1, l
    assert f'{n} ' in home or f'{n} ה' in home or f'{n} حل' in home, (l, 'home count')
print('home vision + about difference: 6 languages, i18n-source', H, HA)
