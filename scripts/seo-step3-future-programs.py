#!/usr/bin/env python3
"""Future Programs page (SEO step 3, then the Dec 19 polish) and the seven "Click here" anchors.

The Undergraduate menu on each page has five "Coming Soon" labels. This replaces
only that block, inside <ul id="spn-courses">, with one link to Future_Programs.html.
It does not rebuild the nav, and it does not edit the language switch row.

Re-running rebuilds the six Future_Programs.html pages from Editorial_Policy.html,
then applies the same menu splice again. Do not run scripts/build-home-nav.py.

Dec 19 polish: Earth watermark opacity 0.24, professional preview layout, Aerospace
B.S. course cards for the eight approved Template+ STEM courses, clickable Formula
Help links, and a contrast fix on the page buttons. Use --pages-only to rebuild
just the six Future_Programs.html pages and their current-page menu mark.
"""
import glob
import html
import json
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

LANGS = ('en', 'fr', 'es', 'ar', 'it', 'he')
SITE = 'https://www.savingplanets.com/'
TODAY = '2026-12-19'
PUBLISHED = '2026-12-18'
COURSES_CSS = '20261222a'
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
    'en': 'Start learning today. Eight free STEM courses are open now, and five new self-study paths are on the way.',
    'fr': 'Commencez dès aujourd’hui. Huit cours STEM gratuits sont ouverts, et cinq nouveaux parcours arrivent.',
    'es': 'Empiece a aprender hoy. Ocho cursos STEM gratuitos ya están abiertos, y llegan cinco rutas nuevas.',
    'ar': 'ابدؤوا التعلّم اليوم. ثمانية مقررات مجانية مفتوحة الآن، وخمسة مسارات جديدة في الطريق.',
    'it': 'Iniziate a imparare oggi. Otto corsi STEM gratuiti sono aperti, e arrivano cinque nuovi percorsi.',
    'he': 'התחילו ללמוד היום. שמונה קורסי STEM בחינם פתוחים עכשיו, וחמישה מסלולים חדשים בדרך.',
}
LEAD = {
    'en': 'Come learn with us. Five free self-study paths are on the way, and you can start today with the aerospace engineering path and the STEM courses below. Each one is written to help you understand the science, try the ideas, and see how they serve a living planet.',
    'fr': 'Venez apprendre avec nous. Cinq parcours d’autoformation gratuits arrivent, et vous pouvez commencer dès aujourd’hui avec le parcours de génie aérospatial et les cours ci-dessous. Chacun est écrit pour vous aider à comprendre les sciences, à essayer les idées, et à voir comment elles servent une planète vivante.',
    'es': 'Venga a aprender con nosotros. Van en camino cinco rutas gratuitas de autoestudio, y puede empezar hoy con la ruta de ingeniería aeroespacial y los cursos de abajo. Cada uno está escrito para ayudarle a entender la ciencia, probar las ideas y ver cómo sirven a un planeta vivo.',
    'ar': 'تعالوا نتعلّم معًا. خمسة مسارات تعلّم ذاتي مجانية في الطريق، ويمكنكم البدء اليوم بمسار هندسة الطيران والفضاء وبالمقررات أدناه. كُتب كلٌّ منها ليساعدكم على فهم العلم، وتجربة الأفكار، ورؤية كيف تخدم كوكبًا حيًّا.',
    'it': 'Venite a imparare con noi. Sono in arrivo cinque percorsi gratuiti di autoapprendimento, e potete iniziare oggi con il percorso di ingegneria aerospaziale e con i corsi qui sotto. Ognuno è scritto per aiutarvi a capire la scienza, a provare le idee e a vedere come servono un pianeta vivo.',
    'he': 'בואו ללמוד איתנו. חמישה מסלולי לימוד עצמי בחינם בדרך, ואפשר להתחיל כבר היום במסלול הנדסת האווירונאוטיקה והחלל ובקורסים שלהלן. כל אחד מהם נכתב כדי לעזור להבין את המדע, לנסות את הרעיונות, ולראות איך הם משרתים כוכב לכת חי.',
}
KEYWORDS = {
    'en': 'future programs, free self-study, STEM courses, environmental science, marine biology',
    'fr': 'programmes à venir, autoformation gratuite, cours STEM, sciences de l’environnement, biologie marine',
    'es': 'programas futuros, autoestudio gratuito, cursos STEM, ciencias ambientales, biología marina',
    'ar': 'برامج قادمة، تعلّم ذاتي مجاني، مقررات علمية، علوم البيئة، الأحياء البحرية',
    'it': 'programmi in arrivo, autoapprendimento gratuito, corsi STEM, scienze ambientali, biologia marina',
    'he': 'תוכניות עתידיות, לימוד עצמי בחינם, קורסי STEM, מדעי הסביבה, ביולוגיה ימית',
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
    'en': 'These five paths are still being written. When they open, each will be free self-study, with no login and no fee. Until then, the courses below are ready, and they show the care that will go into every new path.',
    'fr': 'Ces cinq parcours sont encore en préparation. Lorsqu’ils ouvriront, chacun sera une autoformation gratuite, sans compte et sans frais. D’ici là, les cours ci-dessous sont prêts, et ils montrent le soin qui ira dans chaque nouveau parcours.',
    'es': 'Estas cinco rutas aún se están escribiendo. Cuando se abran, cada una será autoestudio gratuito, sin cuenta y sin costo. Mientras tanto, los cursos de abajo ya están listos, y muestran el cuidado que irá en cada ruta nueva.',
    'ar': 'ما زالت هذه المسارات الخمسة قيد الكتابة. وعندما تُفتح، سيكون كلٌّ منها تعلّمًا ذاتيًا مجانيًا، بلا حساب وبلا رسوم. وإلى ذلك الحين، المقررات أدناه جاهزة، وهي تبيّن العناية التي ستُبذل في كل مسار جديد.',
    'it': 'Questi cinque percorsi sono ancora in scrittura. Quando si apriranno, ognuno sarà autoapprendimento gratuito, senza account e senza costi. Nel frattempo i corsi qui sotto sono pronti, e mostrano la cura che andrà in ogni nuovo percorso.',
    'he': 'חמשת המסלולים האלה עדיין בכתיבה. כשייפתחו, כל אחד יהיה לימוד עצמי בחינם, בלי חשבון ובלי תשלום. עד אז הקורסים שלהלן מוכנים, והם מראים את ההקפדה שתיכנס לכל מסלול חדש.',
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
    'en': 'You do not have to wait. The aerospace engineering self-study path is open now, and these STEM courses are ready whenever you are.',
    'fr': 'Vous n’avez pas à attendre. Le parcours d’autoformation en génie aérospatial est ouvert, et ces cours STEM sont prêts dès que vous l’êtes.',
    'es': 'No hace falta esperar. La ruta de autoestudio en ingeniería aeroespacial ya está abierta, y estos cursos STEM están listos cuando usted lo esté.',
    'ar': 'لا حاجة إلى الانتظار. مسار التعلّم الذاتي في هندسة الطيران والفضاء مفتوح الآن، وهذه المقررات جاهزة متى كنتم مستعدين.',
    'it': 'Non serve aspettare. Il percorso di autoapprendimento in ingegneria aerospaziale è aperto, e questi corsi STEM sono pronti quando lo siete voi.',
    'he': 'אין צורך לחכות. מסלול הלימוד העצמי בהנדסת אווירונאוטיקה וחלל פתוח עכשיו, והקורסים האלה מוכנים כשתהיו מוכנים.',
}
H2_STEM = {
    'en': 'STEM courses open now',
    'fr': 'Cours STEM déjà ouverts',
    'es': 'Cursos STEM ya abiertos',
    'ar': 'مقررات العلوم والتقنية والهندسة والرياضيات المفتوحة الآن',
    'it': 'Corsi STEM già aperti',
    'he': 'קורסי STEM פתוחים עכשיו',
}
STEM_LEAD = {
    'en': 'Below are exceptional STEM courses you can start today. They are free, university-level, and written so you can learn at your own pace in six languages. Open a course and you will find interactive study guides, quizzes, flashcards, and Try-it problems that help the ideas stick. Click a formula on this page, or inside a course, to learn how to solve it on the fly. Watch lectures from MIT and other leading universities built right into the courses, and see how the science connects to real-world planetary solutions. Start with one course, keep going, and you will already be practicing the kind of work the new paths will invite you to do.',
    'fr': 'Ci-dessous figurent des cours STEM exceptionnels, à commencer dès aujourd’hui. Ils sont gratuits, de niveau universitaire, et écrits pour que vous appreniez à votre rythme en six langues. Ouvrez un cours : vous y trouverez des guides d’étude interactifs, des quiz, des cartes mémoire et des problèmes « À vous de jouer » qui aident les idées à rester. Cliquez sur une formule de cette page, ou dans un cours, pour apprendre à la résoudre sur-le-champ. Regardez des cours filmés du MIT et d’autres grandes universités, intégrés aux cours, et voyez comment les sciences rejoignent des solutions planétaires concrètes. Commencez par un cours, continuez, et vous pratiquerez déjà le travail auquel les nouveaux parcours vous inviteront.',
    'es': 'A continuación figuran cursos STEM excepcionales, listos para empezar hoy. Son gratuitos, de nivel universitario y están escritos para que aprenda a su ritmo en seis idiomas. Abra un curso y encontrará guías de estudio interactivas, cuestionarios, tarjetas de memoria y problemas para intentarlo, pensados para que las ideas se queden. Pulse una fórmula de esta página, o dentro de un curso, para aprender a resolverla al momento. Vea clases del MIT y de otras universidades de primer nivel, integradas en los cursos, y descubra cómo la ciencia se une a soluciones planetarias reales. Empiece por un curso, siga adelante, y ya estará practicando el trabajo al que le invitarán las nuevas rutas.',
    'ar': 'فيما يلي مقررات استثنائية في العلوم والتقنية والهندسة والرياضيات يمكنكم البدء بها اليوم. وهي مجانية، بمستوى جامعي، ومكتوبة لتتعلّموا على مهلكم بست لغات. افتحوا مقررًا وستجدون أدلة دراسة تفاعلية، واختبارات، وبطاقات تعليمية، ومسائل للتجربة تساعد الأفكار على الثبات. انقروا على صيغة في هذه الصفحة، أو داخل المقرر، لتتعلّموا حلّها فورًا. وشاهدوا محاضرات من معهد ماساتشوستس للتكنولوجيا ومن جامعات رائدة أخرى مدمجة في المقررات، وانظروا كيف يتصل العلم بحلول كوكبية واقعية. ابدؤوا بمقرر واحد، وواصلوا، وستكونون قد بدأتم ممارسة العمل الذي ستدعوكم إليه المسارات الجديدة.',
    'it': 'Di seguito trovate corsi STEM eccezionali, da iniziare oggi. Sono gratuiti, di livello universitario e scritti perché possiate imparare con i vostri tempi in sei lingue. Aprite un corso e troverete guide di studio interattive, quiz, flashcard e problemi da provare, pensati perché le idee restino. Fate clic su una formula di questa pagina, o dentro un corso, per imparare a risolverla sul momento. Guardate le lezioni del MIT e di altre università di primo piano, integrate nei corsi, e vedete come la scienza si collega a soluzioni planetarie concrete. Iniziate da un corso, andate avanti, e starete già praticando il lavoro a cui i nuovi percorsi vi inviteranno.',
    'he': 'להלן קורסי STEM יוצאי דופן שאפשר להתחיל בהם כבר היום. הם בחינם, ברמה אוניברסיטאית, וכתובים כדי שתוכלו ללמוד בקצב שלכם בשש שפות. פתחו קורס ותמצאו מדריכי לימוד אינטראקטיביים, בחנים, כרטיסיות ובעיות לניסיון שעוזרים לרעיונות להישאר. לחצו על נוסחה בדף הזה, או בתוך קורס, כדי ללמוד לפתור אותה מיד. צפו בהרצאות מ-MIT ומאוניברסיטאות מובילות אחרות המשולבות בקורסים, וראו איך המדע מתחבר לפתרונות פלנטריים מעשיים. התחילו בקורס אחד, המשיכו, וכבר תתרגלו את העבודה שהמסלולים החדשים יזמינו אתכם אליה.',
}
HONESTY = {
    'en': 'These courses are free self-study guides modeled on university programs. They carry no academic credit, and they are here so anyone can learn.',
    'fr': 'Ces cours sont des guides d’autoformation gratuits, conçus sur le modèle de programmes universitaires. Ils ne donnent aucun crédit académique, et ils sont là pour que chacun puisse apprendre.',
    'es': 'Estos cursos son guías gratuitas de autoestudio, modeladas según programas universitarios. No otorgan créditos académicos, y están aquí para que cualquiera pueda aprender.',
    'ar': 'هذه المقررات أدلة تعلّم ذاتي مجانية، على غرار البرامج الجامعية. وهي لا تمنح ساعات دراسية جامعية، وُضعت هنا ليتمكّن أي شخص من التعلّم.',
    'it': 'Questi corsi sono guide gratuite di autoapprendimento, modellate su programmi universitari. Non danno crediti accademici, e sono qui perché chiunque possa imparare.',
    'he': 'הקורסים האלה הם מדריכי לימוד עצמי בחינם, במתכונת של תוכניות אוניברסיטאיות. הם אינם מעניקים נקודות זכות, והם כאן כדי שכל אחד יוכל ללמוד.',
}
H2_FORMULA = {
    'en': 'Click a formula',
    'fr': 'Cliquez sur une formule',
    'es': 'Pulse una fórmula',
    'ar': 'انقروا على صيغة',
    'it': 'Fate clic su una formula',
    'he': 'לחצו על נוסחה',
}
FORMULA_LEAD = {
    'en': 'Try one now. Each formula opens a short Formula Help note: the plain meaning, the symbols, and a worked example you can follow.',
    'fr': 'Essayez-en une maintenant. Chaque formule ouvre une courte note d’aide : le sens simple, les symboles, et un exemple résolu à suivre.',
    'es': 'Pruebe una ahora. Cada fórmula abre una nota breve de ayuda: el sentido llano, los símbolos y un ejemplo resuelto que puede seguir.',
    'ar': 'جرّبوا واحدة الآن. تفتح كل صيغة ملاحظة قصيرة في مساعدة الصيغ: المعنى الواضح، والرموز، ومثال محلول يمكنكم تتبّعه.',
    'it': 'Provatevene una ora. Ogni formula apre una breve nota di aiuto: il significato semplice, i simboli e un esempio svolto da seguire.',
    'he': 'נסו אחת עכשיו. כל נוסחה פותחת רשימת עזרה קצרה: המשמעות הפשוטה, הסמלים, ודוגמה פתורה שאפשר לעקוב אחריה.',
}
FORMULA_HELP = {
    'en': 'Formula Help',
    'fr': 'Aide aux formules',
    'es': 'Ayuda con fórmulas',
    'ar': 'مساعدة الصيغ',
    'it': 'Aiuto sulle formule',
    'he': 'עזרה בנוסחאות',
}
FORMULA_ARIA = {
    'en': 'Formula Help links',
    'fr': 'Liens d’aide aux formules',
    'es': 'Enlaces de ayuda con fórmulas',
    'ar': 'روابط مساعدة الصيغ',
    'it': 'Collegamenti di aiuto sulle formule',
    'he': 'קישורי עזרה בנוסחאות',
}
FORMULAS = (
    ('calc-power', 'd/dx xⁿ = n xⁿ⁻¹', '-6deg', {
        'en': 'Power rule', 'fr': 'Règle de la puissance', 'es': 'Regla de la potencia',
        'ar': 'قاعدة القوة', 'it': 'Regola della potenza', 'he': 'כלל החזקה',
    }),
    ('phys-newton2', 'ΣF = ma', '5deg', {
        'en': 'Newton’s second law', 'fr': 'Deuxième loi de Newton', 'es': 'Segunda ley de Newton',
        'ar': 'قانون نيوتن الثاني', 'it': 'Seconda legge di Newton', 'he': 'החוק השני של ניוטון',
    }),
    ('chem-ideal-gas', 'PV = nRT', '-4deg', {
        'en': 'Ideal gas law', 'fr': 'Loi des gaz parfaits', 'es': 'Ley de los gases ideales',
        'ar': 'قانون الغاز المثالي', 'it': 'Legge dei gas ideali', 'he': 'חוק הגז האידיאלי',
    }),
    ('lift', 'L = ½ ρ V² S C_L', '6deg', {
        'en': 'Lift equation', 'fr': 'Équation de portance', 'es': 'Ecuación de sustentación',
        'ar': 'معادلة الرفع', 'it': 'Equazione della portanza', 'he': 'משוואת העילוי',
    }),
)
APPROVED = (
    'General_Chemistry_I.html',
    'Physics_I.html',
    'Calculus_I.html',
    'Calculus_II.html',
    'Intro_to_Aerospace_Engineering.html',
    'Engineering_Graphics_CAD.html',
    'Intro_to_Programming.html',
    'Calculus_III.html',
)
PAGE_CSS = '''<style id="future-programs-css">
html body.pranjay.pol-page.future-page main::before{opacity:.24 !important}
@media (max-width:700px){html body.pranjay.pol-page.future-page main::before{opacity:.24 !important}}
html body.pranjay.pol-page.future-page .page-hero .page-hero-content p{max-width:46rem;margin:.55rem auto 0;font-size:1.08rem;line-height:1.55;color:#171717 !important}
html body.pranjay.pol-page.future-page main .five-ws{max-width:1150px;padding:1.15rem 1.25rem 1.4rem}
html body.pranjay.pol-page.future-page main .five-ws>p{max-width:48rem;line-height:1.6;margin:.35rem 0 1rem}
html body.pranjay.pol-page.future-page .crs-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:1.5rem;list-style:none;padding:0;margin:1.15rem 0 0;align-items:stretch}
html body.pranjay.pol-page.future-page .crs-c{padding:1rem 1.1rem;border:1px solid rgba(23,23,23,.14);border-radius:20px;background:#f1f1f1;color:#171717;box-sizing:border-box}
html body.pranjay.pol-page.future-page .crs-c h3{margin:.15rem 0 .35rem;font-size:1.15rem;line-height:1.35;font-weight:800;color:#0a4f78 !important}
html body.pranjay.pol-page.future-page .crs-c h3 a{font-weight:800;color:#0a4f78 !important;text-decoration:none}
html body.pranjay.pol-page.future-page .crs-c h3 a:hover,html body.pranjay.pol-page.future-page .crs-c h3 a:focus-visible{text-decoration:underline}
html body.pranjay.pol-page.future-page .crs-c p,html body.pranjay.pol-page.future-page .crs-c .crs-kicker{margin:.15rem 0;font-weight:400;color:#171717 !important;line-height:1.5}
html body.pranjay.pol-page.future-page .crs-kicker{font-size:.85rem;letter-spacing:.04em;text-transform:uppercase}
html body.pranjay.pol-page.future-page .fp-note{max-width:48rem;margin:1.15rem 0 0;line-height:1.55;color:#171717}
html body.pranjay.pol-page.future-page .cux-ribbon{display:flex;flex-wrap:wrap;justify-content:center;gap:.4rem 2.2rem;width:100%;margin:1.2rem auto 0;padding:0;max-width:72rem}
html body.pranjay.pol-page.future-page a.sp-stick-link>span[data-eq]::before{content:attr(data-eq)}
html body.pranjay.pol-page.future-page .cux-ribbon a.sp-stick-link{position:static !important;transform:rotate(var(--a,-6deg));opacity:1 !important;color:#171717 !important;text-decoration:none;font-family:Georgia,"Times New Roman",serif;font-style:italic;font-size:1.02rem;padding:.35rem .55rem;border-radius:8px;min-height:44px;display:inline-flex;align-items:center;background:rgba(255,255,255,.72);border:1px solid rgba(23,23,23,.14)}
html body.pranjay.pol-page.future-page .cux-ribbon a.sp-stick-link:hover,html body.pranjay.pol-page.future-page .cux-ribbon a.sp-stick-link:focus-visible{background:#fff;outline:3px solid #0a4f78;outline-offset:2px}
html[dir="rtl"] body.pranjay.pol-page.future-page .cux-ribbon a.sp-stick-link>span[data-eq]{direction:ltr;unicode-bidi:isolate}
html body.pranjay.pol-page.future-page main a.btn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;margin:.35rem .3rem;padding:.7em 1.15em !important;border-radius:999px !important;color:#171717 !important;background:rgba(255,255,255,.72) !important;background-image:none !important;border:1.5px solid rgba(255,255,255,.95) !important;box-shadow:inset 0 1px 0 rgba(255,255,255,.95),0 8px 18px rgba(16,24,40,.08) !important;font-weight:600 !important;text-decoration:none !important}
html body.pranjay.pol-page.future-page main a.btn:hover{background:#fff !important;color:#171717 !important}
html body.pranjay.pol-page.future-page main a.btn:focus-visible{outline:3px solid #0a4f78 !important;outline-offset:3px}
html body.pranjay.pol-page.future-page .help-actions{padding-bottom:2.4rem}
@media (max-width:640px){html body.pranjay.pol-page.future-page .cux-ribbon{gap:.35rem 1rem}html body.pranjay.pol-page.future-page .crs-grid{gap:1rem}}
</style>'''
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
        blob = ''.join((
            title, desc, LEAD[lang], PLANNED[lang], OPEN[lang], NAV[lang],
            STEM_LEAD[lang], HONESTY[lang], FORMULA_LEAD[lang], H2_STEM[lang],
            H2_FORMULA[lang], KEYWORDS[lang],
        ))
        if BANNED.search(blob):
            raise SystemExit(f'banned wording in {lang} copy')
        if not STEM_LEAD[lang].startswith({
            'en': 'Below are exceptional STEM courses',
            'fr': 'Ci-dessous figurent des cours STEM exceptionnels',
            'es': 'A continuación figuran cursos STEM excepcionales',
            'ar': 'فيما يلي مقررات استثنائية',
            'it': 'Di seguito trovate corsi STEM eccezionali',
            'he': 'להלן קורסי STEM יוצאי דופן',
        }[lang]):
            raise SystemExit(f'{lang} STEM lead does not start with the required line')
        for name, blurb in TRACKS[lang]:
            if BANNED.search(name + blurb):
                raise SystemExit(f'banned wording in {lang} track {name}')


def set_meta(head, key, value, allow_many=False):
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
    if found < 1 or (found != 1 and not allow_many):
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
            data['datePublished'] = PUBLISHED
        raw = json.dumps(data, ensure_ascii=False, separators=(', ', ': '))
        return m.group(1) + raw + m.group(3)

    head, n = JSONLD.subn(repl, head)
    if n < 2:
        raise SystemExit(f'{lang} json-ld blocks {n}')
    return head


def approved_cards(lang):
    raw = open(path_of(lang, 'Undergraduate_Studies.html'), encoding='utf-8').read()
    cards = []
    for href in APPROVED:
        m = re.search(
            rf'<li class="crs-c live"[^>]*>\s*<h3><a href="{re.escape(href)}">.*?</li>',
            raw, re.S)
        if not m:
            raise SystemExit(f'{lang} missing approved card {href}')
        cards.append(m.group(0))
        if not os.path.exists(path_of(lang, href)):
            raise SystemExit(f'{lang} missing course page {href}')
    return ''.join(cards)


def formula_ribbon(lang):
    links = []
    for fid, eq, angle, titles in FORMULAS:
        href = f'Formula_Help.html?return=Future_Programs.html%23top#{fid}'
        label = f'{titles[lang]}, {FORMULA_HELP[lang]}'
        links.append(
            f'<a class="sp-stick-link" href="{href}" aria-label="{EQ(label)}" style="--a:{angle}">'
            f'<span aria-hidden="true" data-eq="{EQ(eq)}"></span></a>'
        )
    return (
        f'<div class="cux-ribbon cux-ribbon-bottom" role="group" aria-label="{EQ(FORMULA_ARIA[lang])}">'
        + ''.join(links) + '</div>'
    )


def build_main(lang, home_name):
    tracks = ''.join(
        f'<li class="crs-c"><h3>{E(name)}</h3><p>{E(blurb)}</p></li>'
        for name, blurb in TRACKS[lang])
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
        f'<p>{E(PLANNED[lang])}</p><ul class="crs-grid">{tracks}</ul></section>\n'
        f'<section class="sp-hub five-ws" id="stem-courses"><h2>{E(H2_STEM[lang])}</h2>'
        f'<p>{E(STEM_LEAD[lang])}</p>'
        f'<ul class="crs-grid">{approved_cards(lang)}</ul>'
        f'<p class="fp-note">{E(HONESTY[lang])}</p></section>\n'
        f'<section class="sp-hub five-ws" id="formulas"><h2>{E(H2_FORMULA[lang])}</h2>'
        f'<p>{E(FORMULA_LEAD[lang])}</p>{formula_ribbon(lang)}</section>\n'
        f'<section class="sp-hub five-ws" id="open-now"><h2>{E(H2_OPEN[lang])}</h2>'
        f'<p>{E(OPEN[lang])}</p></section>\n'
        f'<section class="help-actions" id="more"><p>{buttons}</p></section>\n'
        '<!-- SPFB-HUB:START --><div class="sp-fb-hub" data-sp-feedback="hub" data-unit="hub" '
        'data-pagefind-ignore="all"></div><!-- SPFB-HUB:END -->\n'
        '</main>'
    )


def polish_shell(head, body, lang):
    prefix = '' if lang == 'en' else '../'
    head = head.replace(
        'opacity:0.12;mix-blend-mode:multiply',
        'opacity:0.24;mix-blend-mode:multiply',
        1)
    head = head.replace(
        'html body.pranjay.pol-page main::before{width:min(88vh,720px);right:-22%;top:16rem;opacity:0.12}',
        'html body.pranjay.pol-page main::before{width:min(88vh,720px);right:-22%;top:16rem;opacity:0.24}',
        1)
    if 'opacity:0.24;mix-blend-mode:multiply' not in head:
        raise SystemExit(f'{lang} watermark opacity was not raised')
    css = (
        f'<link rel="preload" as="style" href="{prefix}assets/courses.css?v={COURSES_CSS}" '
        f'onload="this.onload=null;this.rel=\'stylesheet\'">'
        f'<noscript class="crit-ns"><link rel="stylesheet" href="{prefix}assets/courses.css?v={COURSES_CSS}"></noscript>'
    )
    if 'assets/courses.css' not in head:
        marker = '<!-- PWA:START -->'
        if marker not in head:
            raise SystemExit(f'{lang} missing PWA marker')
        head = head.replace(marker, css + PAGE_CSS + marker, 1)
    elif 'id="future-programs-css"' not in head:
        head = head.replace('<!-- PWA:START -->', PAGE_CSS + '<!-- PWA:START -->', 1)
    head = re.sub(
        r'<link rel="preload" as="image" href="https://media\.savingplanets\.com/images/EMIT_Methane_Plumes[^"]+"[^>]*>',
        '', head, count=1)
    body = body.replace(
        '<body class="pranjay pol-page toc-sub"',
        '<body class="pranjay pol-page toc-sub future-page"',
        1)
    if 'future-page' not in body:
        raise SystemExit(f'{lang} missing future-page class')
    return head, body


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
        for item in (
            ('description', DESC[lang]),
            ('keywords', KEYWORDS[lang], True),
            ('og:title', TITLE[lang]),
            ('og:description', DESC[lang]),
            ('twitter:title', TITLE[lang]),
            ('twitter:description', DESC[lang]),
            ('og:image:alt', TITLE[lang]),
        ):
            key, value = item[0], item[1]
            head = set_meta(head, key, value, allow_many=len(item) > 2)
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
        head, body = polish_shell(head, body, lang)
        prefix = '' if lang == 'en' else '../'
        if 'assets/sp-feedback.css' not in head:
            head += f'<!-- SPFB:START --><link rel="stylesheet" href="{prefix}assets/sp-feedback.css?v=20261219b"><!-- SPFB:END -->'
        if 'assets/sp-feedback.js' not in body:
            body = body.replace('</body>', f'<!-- SPFB-JS:START --><script src="{prefix}assets/sp-feedback.js?v=20261219b" defer></script><!-- SPFB-JS:END --></body>', 1)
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
            current_li = f'<li><a href="Future_Programs.html" aria-current="page">{E(NAV[lang])}</a></li>'
            if SOON_BLOCK.fullmatch(inner.strip()) or SOON_BLOCK.search(inner):
                hits = SOON_BLOCK.findall(inner)
                if len(hits) != 1:
                    raise SystemExit(f'{path} soon blocks {len(hits)}')
                new_inner = SOON_BLOCK.sub(new_li, inner, count=1)
            elif (new_li in inner or current_li in inner) and '<li><span class="spn-soon">' not in inner:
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
                crumb = f'<li><span>{E(H1[lang])}</span></li>'
                if crumb in page:
                    page = page.replace(crumb, f'<li><span aria-current="page">{E(H1[lang])}</span></li>', 1)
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
            raw2, n = re.subn(
                rf'(<loc>{re.escape(loc)}</loc>.*?<lastmod>)[^<]+(</lastmod>)',
                rf'\g<1>{TODAY}\2', raw, count=1, flags=re.S)
            if n == 1 and raw2 != raw:
                open(name, 'w', encoding='utf-8').write(raw2)
                print('sitemap lastmod', name)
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
    if '--pages-only' not in sys.argv:
        fix_anchors()
        add_sitemap()


if __name__ == '__main__':
    main()
