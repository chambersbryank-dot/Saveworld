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

# Founder-approved homepage impact, vision and ripple labels (Dec 28). About copy is separate.
HOME_COPY = {'en': {'impact': 'From the ocean floor to the stars, people are making a difference. Discover real '
                  'solutions, learn the science behind them, and find your own way to make our world '
                  'better.',
        'heading': 'Our Vision',
        'p1': 'To inspire a generation that turns knowledge into action. Imagine cleaner oceans, thriving '
              'rivers and lakes, forests growing back, and discoveries that help us protect our planet. '
              'Whether you remove plastic, plant three trees for every one taken, teach a lesson or '
              'develop the next breakthrough, your passion matters.',
        'p2': 'Saving Planets exists to make that journey possible: free education, real solutions and '
              'meaningful ways to help, accessible to everyone in six languages.',
        'education': 'free education',
        'final': 'The next solution could begin with you.'},
 'fr': {'impact': 'Du fond des océans jusqu’aux étoiles, des personnes font la différence. Découvrez des '
                  'solutions concrètes, apprenez à comprendre la science qui les sous-tend et trouvez '
                  'votre façon d’améliorer notre monde.',
        'heading': 'Notre vision',
        'p1': 'Inspirer une génération qui transforme ses connaissances en actions. Imaginez des océans '
              'plus propres, des rivières et des lacs en bonne santé, des forêts qui se régénèrent et des '
              'découvertes qui nous aident à protéger notre planète. Que vous retiriez des déchets '
              'plastiques, plantiez trois arbres pour chaque arbre abattu, donniez un cours ou réalisiez '
              'la prochaine avancée, votre passion compte.',
        'p2': 'Saving Planets existe pour rendre ce parcours possible : une éducation gratuite, des '
              'solutions concrètes et des moyens d’agir qui ont du sens, accessibles à tous en six '
              'langues.',
        'education': 'une éducation gratuite',
        'final': 'La prochaine solution pourrait naître de votre initiative.'},
 'es': {'impact': 'Desde el fondo del océano hasta las estrellas, hay personas que marcan la diferencia. '
                  'Descubre soluciones reales, aprende la ciencia que hay detrás de ellas y encuentra tu '
                  'propia forma de mejorar nuestro mundo.',
        'heading': 'Nuestra visión',
        'p1': 'Inspirar a una generación que transforme el conocimiento en acción. Imagina océanos más '
              'limpios, ríos y lagos llenos de vida, bosques que se regeneran y descubrimientos que nos '
              'ayudan a proteger nuestro planeta. Ya sea retirando plásticos, plantando tres árboles por '
              'cada uno que se tala, impartiendo una clase o desarrollando el próximo avance, tu pasión '
              'cuenta.',
        'p2': 'Saving Planets existe para hacer posible ese camino: educación gratuita, soluciones reales '
              'y formas de ayudar que marcan la diferencia, al alcance de todo el mundo en seis idiomas.',
        'education': 'educación gratuita',
        'final': 'La próxima solución podría empezar contigo.'},
 'ar': {'impact': 'من قاع المحيط إلى النجوم، يعمل الناس على إحداث فرق. اكتشف حلولًا واقعية، وتعلّم العلم '
                  'الذي يقف وراءها، وابحث عن طريقتك الخاصة لجعل عالمنا أفضل.',
        'heading': 'رؤيتنا',
        'p1': 'أن نُلهم جيلًا يحوّل المعرفة إلى عمل. تخيّل محيطات أنظف، وأنهارًا وبحيرات نابضة بالحياة، '
              'وغابات تنمو من جديد، واكتشافات تساعدنا على حماية كوكبنا. سواء أزلت البلاستيك، أو زرعت ثلاث '
              'أشجار مقابل كل شجرة تُقطع، أو قدّمت درسًا، أو ابتكرت إنجازًا علميًا جديدًا، فإن شغفك يصنع '
              'فرقًا.',
        'p2': 'نسعى في Saving Planets إلى إتاحة هذه الرحلة من خلال تعليم مجاني، وحلول واقعية، وسبل هادفة '
              'للمساعدة، متاحة للجميع بست لغات.',
        'education': 'تعليم مجاني',
        'final': 'قد يبدأ الحل القادم معك.'},
 'it': {'impact': 'Dal fondale oceanico alle stelle, c’è chi fa la differenza. Scopri soluzioni concrete, '
                  'impara a conoscere la scienza che le rende possibili e trova il tuo modo di rendere '
                  'migliore il nostro mondo.',
        'heading': 'La nostra visione',
        'p1': 'Ispirare una generazione capace di trasformare il sapere in azione. Immagina oceani più '
              'puliti, fiumi e laghi in buona salute, foreste che ricrescono e scoperte che ci aiutano a '
              'proteggere il nostro pianeta. Che tu rimuova la plastica, pianti tre alberi per ogni albero '
              'abbattuto, tenga una lezione o realizzi la prossima grande scoperta, la tua passione conta.',
        'p2': 'Saving Planets esiste per rendere possibile questo percorso: formazione gratuita, soluzioni '
              'concrete e modi significativi per dare una mano, accessibili a tutti in sei lingue.',
        'education': 'formazione gratuita',
        'final': 'La prossima soluzione potrebbe partire da te.'},
 'he': {'impact': 'מקרקעית האוקיינוס ועד לכוכבים, אנשים מחוללים שינוי. גלו פתרונות אמיתיים, למדו את המדע '
                  'שמאחוריהם ומצאו את הדרך שלכם לשפר את עולמנו.',
        'heading': 'החזון שלנו',
        'p1': 'לעורר השראה בדור שהופך ידע למעשים. דמיינו אוקיינוסים נקיים יותר, נהרות ואגמים משגשגים, '
              'יערות שצומחים מחדש ותגליות המסייעות לנו להגן על כוכב הלכת שלנו. בין שאתם מסלקים פסולת '
              'פלסטיק, נוטעים שלושה עצים במקום כל עץ שנכרת, מלמדים שיעור או מפתחים את פריצת הדרך הבאה, '
              'לתשוקה שלכם יש משמעות.',
        'p2': 'Saving Planets נועד לאפשר את המסע הזה: לימודים ללא תשלום, פתרונות אמיתיים ודרכים משמעותיות '
              'לעזור, הפתוחים לכולם בשש שפות.',
        'education': 'לימודים ללא תשלום',
        'final': 'הפתרון הבא יכול להתחיל בכם.'}}

HOME_ACTION = {'en': '<!-- HOME-ACTION:START --><section class="home-action-section" id="home-action" '
       'aria-labelledby="home-action-h"><h2 id="home-action-h">Every action creates a ripple. What’s '
       'yours?</h2><div class="home-action-panel"><p class="home-action-intro">Give your time, support an '
       'independent organization financially, or share a draft or link. Nothing is sent '
       'automatically.</p><a class="home-action-primary" href="Match.html?help=time,money"><img '
       'src="assets/brand/river-action-mascot.png" width="216" height="216" alt="" aria-hidden="true" '
       'loading="lazy" decoding="async"><span>Find my match</span><small '
       'class="home-action-other-causes">(or choose a cause on the Match page)</small></a><div '
       'class="home-action-links"><a class="btn help-btn home-action-link" '
       'href="Match.html?help=time"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">🤝</span> Roll up your sleeves</strong><small>Volunteer</small></span></a><span '
       'class="home-action-or">or</span><a class="btn help-btn home-action-link" '
       'href="Match.html?help=money"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">💙</span> Make a difference</strong><small>Donate to an independent '
       'organization</small></span></a></div><a class="home-action-share" '
       'href="Match.html?help=time,money,email"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">💬</span> Pass the ripple on</strong><small>Click here to share with a '
       'friend</small></span></a></div></section><!-- HOME-ACTION:END -->',
 'fr': '<!-- HOME-ACTION:START --><section class="home-action-section" id="home-action" '
       'aria-labelledby="home-action-h"><h2 id="home-action-h">Chaque geste crée une onde. Quelle sera la '
       'vôtre ?</h2><div class="home-action-panel"><p class="home-action-intro">Donnez de votre temps, '
       'soutenez financièrement une organisation indépendante ou partagez un brouillon de message ou un '
       'lien. Rien n’est envoyé automatiquement.</p><a class="home-action-primary" '
       'href="Match.html?help=time,money"><img src="../assets/brand/river-action-mascot.png" width="216" '
       'height="216" alt="" aria-hidden="true" loading="lazy" decoding="async"><span>Trouver mon '
       'action</span><small class="home-action-other-causes">(ou choisissez une cause sur la page de mise '
       'en relation)</small></a><div class="home-action-links"><a class="btn help-btn home-action-link" '
       'href="Match.html?help=time"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">🤝</span> Retroussez vos manches</strong><small>Faire du '
       'bénévolat</small></span></a><span class="home-action-or">ou</span><a class="btn help-btn '
       'home-action-link" href="Match.html?help=money"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">💙</span> Faites la différence</strong><small>Faire un don à un organisme '
       'indépendant</small></span></a></div><a class="home-action-share" '
       'href="Match.html?help=time,money,email"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">💬</span> Propagez cette onde</strong><small>Cliquez ici pour partager avec un '
       'proche</small></span></a></div></section><!-- HOME-ACTION:END -->',
 'es': '<!-- HOME-ACTION:START --><section class="home-action-section" id="home-action" '
       'aria-labelledby="home-action-h"><h2 id="home-action-h">Cada acción genera una onda. ¿Cuál será la '
       'tuya?</h2><div class="home-action-panel"><p class="home-action-intro">Dedica tu tiempo, apoya '
       'económicamente a una organización independiente o comparte un borrador o enlace. No se envía nada '
       'automáticamente.</p><a class="home-action-primary" href="Match.html?help=time,money"><img '
       'src="../assets/brand/river-action-mascot.png" width="216" height="216" alt="" aria-hidden="true" '
       'loading="lazy" decoding="async"><span>Encuentra mi solución</span><small '
       'class="home-action-other-causes">(o elige una causa en la página de búsqueda de '
       'soluciones)</small></a><div class="home-action-links"><a class="btn help-btn home-action-link" '
       'href="Match.html?help=time"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">🤝</span> Ponte manos a la obra</strong><small>Haz '
       'voluntariado</small></span></a><span class="home-action-or">o</span><a class="btn help-btn '
       'home-action-link" href="Match.html?help=money"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">💙</span> Marca la diferencia</strong><small>Dona a una organización '
       'independiente</small></span></a></div><a class="home-action-share" '
       'href="Match.html?help=time,money,email"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">💬</span> Extiende la onda</strong><small>Haz clic aquí para compartir con un '
       'amigo</small></span></a></div></section><!-- HOME-ACTION:END -->',
 'ar': '<!-- HOME-ACTION:START --><section class="home-action-section" id="home-action" '
       'aria-labelledby="home-action-h"><h2 id="home-action-h">كل خطوة تصنع موجة من التغيير. فما '
       'خطوتك؟</h2><div class="home-action-panel"><p class="home-action-intro">تطوّع بوقتك، أو ادعم منظمة '
       'مستقلة ماليًا، أو شارك مسودة رسالة أو رابطًا. لا يُرسل أي شيء تلقائيًا.</p><a '
       'class="home-action-primary" href="Match.html?help=time,money"><img '
       'src="../assets/brand/river-action-mascot.png" width="216" height="216" alt="" aria-hidden="true" '
       'loading="lazy" decoding="async"><span>اعثر على فرصة مناسبة لي</span><small '
       'class="home-action-other-causes">(أو اختر قضية في صفحة المطابقة)</small></a><div '
       'class="home-action-links"><a class="btn help-btn home-action-link" '
       'href="Match.html?help=time"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">🤝</span> شمّر عن ساعديك</strong><small>تطوّع بوقتك</small></span></a><span '
       'class="home-action-or">أو</span><a class="btn help-btn home-action-link" '
       'href="Match.html?help=money"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">💙</span> اصنع فرقًا</strong><small>تبرّع لمنظمة '
       'مستقلة</small></span></a></div><a class="home-action-share" '
       'href="Match.html?help=time,money,email"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">💬</span> وسّع أثر التغيير</strong><small>انقر هنا للمشاركة مع '
       'صديق</small></span></a></div></section><!-- HOME-ACTION:END -->',
 'it': '<!-- HOME-ACTION:START --><section class="home-action-section" id="home-action" '
       'aria-labelledby="home-action-h"><h2 id="home-action-h">Ogni azione genera un’onda. Quale sarà la '
       'tua?</h2><div class="home-action-panel"><p class="home-action-intro">Dedica il tuo tempo, sostieni '
       'economicamente un’organizzazione indipendente oppure condividi una bozza di messaggio o un link. '
       'Nulla viene inviato automaticamente.</p><a class="home-action-primary" '
       'href="Match.html?help=time,money"><img src="../assets/brand/river-action-mascot.png" width="216" '
       'height="216" alt="" aria-hidden="true" loading="lazy" decoding="async"><span>Trova la soluzione '
       'adatta a me</span><small class="home-action-other-causes">(oppure scegli una causa nella pagina di '
       'ricerca)</small></a><div class="home-action-links"><a class="btn help-btn home-action-link" '
       'href="Match.html?help=time"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">🤝</span> Rimboccati le maniche</strong><small>Fai '
       'volontariato</small></span></a><span class="home-action-or">oppure</span><a class="btn help-btn '
       'home-action-link" href="Match.html?help=money"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">💙</span> Fai la differenza</strong><small>Dona a un’organizzazione '
       'indipendente</small></span></a></div><a class="home-action-share" '
       'href="Match.html?help=time,money,email"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">💬</span> Fai viaggiare l’onda</strong><small>Clicca qui per condividere con un '
       'amico</small></span></a></div></section><!-- HOME-ACTION:END -->',
 'he': '<!-- HOME-ACTION:START --><section class="home-action-section" id="home-action" '
       'aria-labelledby="home-action-h"><h2 id="home-action-h">כל פעולה יוצרת אדווה. מה תהיה האדווה '
       'שלכם?</h2><div class="home-action-panel"><p class="home-action-intro">הקדישו מזמנכם, תמכו כספית '
       'בארגון עצמאי או שתפו טיוטת הודעה או קישור. דבר לא נשלח אוטומטית.</p><a class="home-action-primary" '
       'href="Match.html?help=time,money"><img src="../assets/brand/river-action-mascot.png" width="216" '
       'height="216" alt="" aria-hidden="true" loading="lazy" decoding="async"><span>מצאו לי דרך '
       'לעזור</span><small class="home-action-other-causes">(או בחרו נושא בדף ההתאמה)</small></a><div '
       'class="home-action-links"><a class="btn help-btn home-action-link" '
       'href="Match.html?help=time"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">🤝</span> הפשילו שרוולים</strong><small>התנדבו</small></span></a><span '
       'class="home-action-or">או</span><a class="btn help-btn home-action-link" '
       'href="Match.html?help=money"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">💙</span> חוללו שינוי</strong><small>תרמו לארגון '
       'עצמאי</small></span></a></div><a class="home-action-share" '
       'href="Match.html?help=time,money,email"><span><strong><span class="home-action-choice-icon" '
       'aria-hidden="true">💬</span> העבירו את האדווה הלאה</strong><small>לחצו כאן כדי לשתף עם חבר או '
       'חברה</small></span></a></div></section><!-- HOME-ACTION:END -->'}

HOME_ACTION_CSS = '<style id="home-action-css">\nhtml body.pranjay.toc-home main #home-action{display:block!important;box-sizing:border-box;width:min(900px,calc(100% - 3rem))!important;max-width:900px!important;margin:2.8rem auto 2rem!important;padding:0!important;text-align:center!important;color:#171717!important;background:transparent!important;background-image:none!important;border:0!important;border-radius:0!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}\n#home-action::before,#home-action::after{content:none!important;display:none!important}\nhtml body.pranjay.toc-home main #home-action>h2{margin:0 auto .7rem!important;text-align:center!important;color:#111!important}\n#home-action .home-action-panel{display:flex;flex-direction:column;align-items:center;gap:.9rem;min-width:0;margin:0 auto;padding:.25rem 0;text-align:center;background:transparent;border:0;box-shadow:none}\nhtml body.pranjay.toc-home main #home-action .home-action-intro{margin:0 auto;max-width:44rem;line-height:1.55;text-align:center!important;overflow-wrap:break-word;color:#171717!important}\nhtml body.pranjay.toc-home main #home-action .home-action-primary{display:inline-flex;flex-direction:column;align-items:center;justify-content:center;gap:.25rem;width:max-content!important;max-width:100%!important;min-width:0;min-height:44px;padding:.35rem!important;margin:0 auto;text-align:center!important;color:#0a4f78!important;font-weight:700!important;text-decoration:none!important;line-height:1.3;border:0!important;background:transparent!important;background-image:none!important;border-radius:0!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}\n#home-action .home-action-primary img{display:block;flex:none;inline-size:clamp(110px,20vw,158px);max-inline-size:100%;block-size:auto;object-fit:contain;margin:0 auto;transform-origin:center bottom;background:transparent!important;border:0!important;box-shadow:none!important}\n#home-action .home-action-other-causes{display:block;font-size:.92rem;font-weight:400;line-height:1.35;max-width:30rem;text-align:center;overflow-wrap:anywhere;color:#171717}\n#home-action .home-action-primary span{text-decoration:underline;text-underline-offset:.18em;overflow-wrap:anywhere}\n@keyframes home-action-wobble{0%,100%{transform:translateY(0) rotate(0)}25%{transform:translateY(-4px) rotate(-5deg)}50%{transform:translateY(-7px) rotate(5deg)}75%{transform:translateY(-2px) rotate(-3deg)}}\n@media(prefers-reduced-motion:no-preference){#home-action .home-action-primary:is(:hover,:focus-visible) img{animation:home-action-wobble .65s ease-in-out 1}}\n@media(prefers-reduced-motion:reduce){#home-action .home-action-primary img{animation:none!important;transform:none!important}}\n#home-action .home-action-links{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:stretch;gap:.55rem;width:min(100%,35rem);min-width:0;margin:0 auto}\n#home-action .home-action-or{align-self:center;font-weight:500;color:#171717}\nhtml body.pranjay.toc-home main #home-action .home-action-link{box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;width:100%!important;max-width:100%!important;min-width:0!important;min-height:44px!important;padding:.65em .8em!important;white-space:normal!important;text-align:center!important;line-height:1.25!important;border-radius:999px!important;color:#171717!important;text-shadow:none!important;text-decoration:none!important;background:rgba(255,255,255,.55)!important;background-image:none!important;border:1.5px solid rgba(255,255,255,.95)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.95),inset 0 0 14px rgba(255,255,255,.4),0 8px 18px rgba(16,24,40,.08)!important;-webkit-backdrop-filter:blur(18px) saturate(180%);backdrop-filter:blur(18px) saturate(180%);font:inherit;font-size:1.1rem!important;font-weight:500!important;cursor:pointer;overflow-wrap:anywhere}\n#home-action .home-action-link span{min-width:0;overflow-wrap:anywhere}\n#home-action .home-action-choice-icon{display:block;font-size:1.3em;line-height:1.15;margin-bottom:.25rem}\n#home-action .home-action-link strong{display:block;font-weight:700;line-height:1.15}\n#home-action .home-action-link small{display:block;font-size:.9em;line-height:1.25;margin-top:.22rem}\n#home-action .home-action-share>span{display:block}\n#home-action .home-action-share strong{display:block;font-weight:700;line-height:1.2}\n#home-action .home-action-share small{display:block;font-size:.92em;line-height:1.3;margin-top:.25rem}\nhtml body.pranjay.toc-home main #home-action .home-action-share{display:inline-flex;align-items:center;justify-content:center;min-height:44px;max-width:100%;padding:.15rem .4rem;margin:0 auto;text-align:center!important;white-space:normal;overflow-wrap:anywhere;font-weight:600;color:#0a4f78!important;text-decoration:underline!important;text-underline-offset:.18em;background:transparent!important;background-image:none!important;border:0!important;box-shadow:none!important}\nhtml body.pranjay.toc-home main #home-action .home-action-link:hover{background:rgba(255,255,255,.75)!important;color:#0a4f78!important}\nhtml body.pranjay.toc-home main #home-action :is(.home-action-primary,.home-action-share):hover{color:#073957!important}\nhtml body.pranjay.toc-home main #home-action :is(.home-action-primary,.home-action-link,.home-action-share):focus-visible{outline:3px solid #0a4f78!important;outline-offset:3px}\n@media(max-width:600px){html body.pranjay.toc-home main #home-action{width:calc(100% - 2rem)!important;margin-top:2rem!important}#home-action .home-action-links{gap:.35rem}html body.pranjay.toc-home main #home-action .home-action-link{padding:.55em .4em!important;font-size:1rem!important}}\n@media(prefers-reduced-transparency:reduce){html body.pranjay.toc-home main #home-action .home-action-link{background:#fff!important;-webkit-backdrop-filter:none;backdrop-filter:none}}\n@media(forced-colors:active){html body.pranjay.toc-home main #home-action .home-action-link{border:1px solid ButtonText!important;box-shadow:none!important;color:LinkText!important}html body.pranjay.toc-home main #home-action :is(.home-action-primary,.home-action-share){color:LinkText!important}html body.pranjay.toc-home main #home-action :is(.home-action-primary,.home-action-link,.home-action-share):focus-visible{outline-color:Highlight!important}}\n</style>'

def patch_home_hero(s, l):
    pattern = r'(<p class="hero-example">).*?(</p>)'
    s, n = re.subn(pattern, lambda m: m.group(1) + E(HOME_COPY[l]['impact']) + m.group(2), s, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f'No homepage impact paragraph: {l}')
    return s


def patch_home_action(s, l):
    # This is page-local CSS; do not touch shared hub or feedback styles.
    style_rx = re.compile(r'<style id="home-action-css">.*?</style>', re.S)
    if style_rx.search(s):
        s = style_rx.sub(lambda m: HOME_ACTION_CSS, s, count=1)
    else:
        s = s.replace('</head>', HOME_ACTION_CSS + '\n</head>', 1)
    action_rx = re.compile(r'<!-- HOME-ACTION:START -->.*?<!-- HOME-ACTION:END -->', re.S)
    if action_rx.search(s):
        return action_rx.sub(lambda m: HOME_ACTION[l], s, count=1)
    marker = '<!-- SPFB-HUB:START -->'
    if s.count(marker) != 1:
        raise SystemExit(f'No unique feedback marker: {l}')
    return s.replace(marker, HOME_ACTION[l] + '\n' + marker, 1)

def class_inner(l):
    return E(CLASS_A[l]) + f'<a href="Undergraduate_Studies.html">{E(COURSES[l])}</a>' + E(CLASS_B[l])

def class_block(l, about=False):
    if not about:
        copy = HOME_COPY[l]
        education = E(copy['education'])
        p2 = E(copy['p2']).replace(education, '<a href="Undergraduate_Studies.html">' + education + '</a>', 1)
        return ('<!-- HV-CLASS:START -->'
                f'<p class="hv-p">{p2}</p>'
                f'<p class="hv-p"><strong>{E(HOME_COPY[l]['final'])}</strong></p>'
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
    if l in HOME_COPY:
        s, n = anchor.subn(lambda m: re.sub(r'(<h2 id="vision-h">).*?(</h2>)',
                                            lambda h: h.group(1) + E(HOME_COPY[l]['heading']) + h.group(2),
                                            re.sub(r'(<p class="hv-p">).*?(</p>)',
                                                   lambda p: p.group(1) + E(HOME_COPY[l]['p1']) + p.group(2),
                                                   m.group(0), count=1, flags=re.S),
                                            count=1, flags=re.S), s, count=1)
        if n != 1:
            raise SystemExit(f'No homepage vision paragraph: {l}')
    return splice(s, 'HV-CLASS', class_block(l, about=False), anchor)

def patch_about(s, l):
    """Classroom paragraph, then the three-item difference block, after the About vision paragraph."""
    anchor = re.compile(r'<h2 id="vision-h">[\s\S]*?</h2>\s*<p>[\s\S]*?</p>')
    s = splice(s, 'ABOUT-CLASS', class_block(l, about=True), anchor)
    return splice(s, 'ABOUT-DIFF', diff_block(l), re.compile(r'<!-- ABOUT-CLASS:START -->.*?<!-- ABOUT-CLASS:END -->', re.S))

def block(l):
    heading = HOME_COPY[l]['heading']
    first = HOME_COPY[l]['p1']
    note = f'<p class="hv-mt" role="note"><small>\U0001f916 {E(MT[l])}</small></p>' if MT[l] else ''
    return ('<!-- VISION:START -->' + CSS +
            f'<section class="home-vision" id="vision" aria-labelledby="vision-h"><h2 id="vision-h">{E(heading)}</h2>'
            f'<p class="hv-p">{E(first)}</p>'
            + class_block(l) +
            f'<p class="hv-chips"><a class="hv-chip" href="Solutions.html">{E(T["explore"][l])}</a></p>{note}</section><!-- VISION:END -->')

def put(s, l):
    s = patch_home_action(patch_home_hero(s, l), l)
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
for l in LANGS:
    prefix = '' if l == 'en' else l + '/'
    home = open(prefix + 'index.html', encoding='utf8').read()
    copy = HOME_COPY[l]
    assert E(copy['impact']) in home, l
    assert '<h2 id="vision-h">' + E(copy['heading']) + '</h2>' in home, l
    assert E(copy['p1']) in home, l
    assert '<strong>' + E(copy['final']) + '</strong>' in home, l
    assert home.count('HOME-ACTION:START') == 1 and home.count('HV-CLASS:START') == 1, l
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
    assert E(HOME_COPY[l]['impact']) in home and HOME_ACTION[l] in home, (l, 'homepage copy')
print('home vision + about difference: 6 languages, i18n-source', H, HA)
