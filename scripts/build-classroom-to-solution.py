#!/usr/bin/env python3
"""From Classroom to Solution, six languages, plus the coming-soon study labels.

The four new guides are plain text in the Undergraduate Studies menu, the same
pattern as B.S. Environmental Science (Self-Study), Coming Soon: not a link, and not a degree.
A Why button at the bottom of Undergraduate Studies opens this page.
Idempotent. Does not add this page to the top nav.
"""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
E = lambda s: html.escape(s, quote=True)
LANGS = ('en', 'fr', 'es', 'ar', 'it', 'he')
PAGE = 'From_Classroom_to_Solution.html'
SOON_KEYS = ('marine', 'geo', 'conserve', 'water')

# Same strings as scripts/build-home-nav.py SUB. Plain text, not degrees.
SOON = {
 'en': {
  'envsci': 'B.S. Environmental Science (Self-Study), Coming Soon',
  'marine': 'B.S. Marine Biology (Self-Study), Coming Soon',
  'geo': 'B.S. Geospatial Science & Remote Sensing (Self-Study), Coming Soon',
  'conserve': 'B.S. Conservation Biology & Wildlife Ecology (Self-Study), Coming Soon',
  'water': 'B.S. Water Resources & Environmental Engineering (Self-Study), Coming Soon',
  'aeros': 'B.S. Aerospace Engineering (Self-Study)',
 },
 'fr': {
  'envsci': 'Sciences de l’environnement, B. Sc. (autoformation), bientôt disponible',
  'marine': 'Biologie marine, B. Sc. (autoformation), bientôt disponible',
  'geo': 'Science géospatiale et télédétection, B. Sc. (autoformation), bientôt disponible',
  'conserve': 'Biologie de la conservation et écologie de la faune, B. Sc. (autoformation), bientôt disponible',
  'water': 'Ressources en eau et génie de l’environnement, B. Sc. (autoformation), bientôt disponible',
  'aeros': 'Génie aérospatial, B. Sc. (autoformation)',
 },
 'es': {
  'envsci': 'Ciencias ambientales, B.S. (autoestudio), próximamente',
  'marine': 'Biología marina, B.S. (autoestudio), próximamente',
  'geo': 'Ciencia geoespacial y teledetección, B.S. (autoestudio), próximamente',
  'conserve': 'Biología de la conservación y ecología de la fauna silvestre, B.S. (autoestudio), próximamente',
  'water': 'Recursos hídricos e ingeniería ambiental, B.S. (autoestudio), próximamente',
  'aeros': 'Ingeniería aeroespacial, B.S. (autoestudio)',
 },
 'ar': {
  'envsci': 'بكالوريوس علوم البيئة (تعلّم ذاتي)، قريبًا',
  'marine': 'بكالوريوس علم الأحياء البحرية (تعلّم ذاتي)، قريبًا',
  'geo': 'بكالوريوس العلوم الجغرافية المكانية والاستشعار عن بُعد (تعلّم ذاتي)، قريبًا',
  'conserve': 'بكالوريوس بيولوجيا الحفظ وإيكولوجيا الحياة البرية (تعلّم ذاتي)، قريبًا',
  'water': 'بكالوريوس هندسة الموارد المائية والبيئة (تعلّم ذاتي)، قريبًا',
  'aeros': 'بكالوريوس هندسة الطيران والفضاء (تعلّم ذاتي)',
 },
 'it': {
  'envsci': 'Scienze ambientali, B.S. (autoapprendimento), prossimamente',
  'marine': 'Biologia marina, B.S. (autoapprendimento), prossimamente',
  'geo': 'Scienza geospaziale e telerilevamento, B.S. (autoapprendimento), prossimamente',
  'conserve': 'Biologia della conservazione ed ecologia della fauna selvatica, B.S. (autoapprendimento), prossimamente',
  'water': 'Risorse idriche e ingegneria ambientale, B.S. (autoapprendimento), prossimamente',
  'aeros': 'Ingegneria aerospaziale, B.S. (autoapprendimento)',
 },
 'he': {
  'envsci': 'תואר ראשון במדעי הסביבה (לימוד עצמי), בקרוב',
  'marine': 'תואר ראשון בביולוגיה ימית (לימוד עצמי), בקרוב',
  'geo': 'תואר ראשון במדע גאו-מרחבי וחישה מרחוק (לימוד עצמי), בקרוב',
  'conserve': 'תואר ראשון בביולוגיה של שימור ואקולוגיה של חיות בר (לימוד עצמי), בקרוב',
  'water': 'תואר ראשון במשאבי מים ובהנדסת הסביבה (לימוד עצמי), בקרוב',
  'aeros': 'תואר ראשון בהנדסת אווירונאוטיקה וחלל (לימוד עצמי)',
 },
}
ANCHOR = {'envsci': 'bs-env', 'marine': 'bs-marine', 'geo': 'bs-geo', 'conserve': 'bs-conserve', 'water': 'bs-water'}

# Quotes verified against the source URL. Original wording stays; other languages add a translation.
QUOTES = {
 'nelson': {
  'url': 'https://www.nasa.gov/news-release/nasa-confirms-dart-mission-impact-changed-asteroids-motion-in-space/',
  'en': 'All of us have a responsibility to protect our home planet. After all, it’s the only one we have.',
  'who': {
   'en': 'Bill Nelson, NASA Administrator, October 11, 2022',
   'fr': 'Bill Nelson, administrateur de la NASA, 11 octobre 2022',
   'es': 'Bill Nelson, administrador de la NASA, 11 de octubre de 2022',
   'ar': 'بيل نيلسون، مدير ناسا، 11 أكتوبر 2022',
   'it': 'Bill Nelson, amministratore della NASA, 11 ottobre 2022',
   'he': 'ביל נלסון, מנהל נאס״א, 11 באוקטובר 2022',
  },
  'tr': {
   'fr': 'Nous avons tous la responsabilité de protéger notre planète. Après tout, c’est la seule que nous ayons.',
   'es': 'Todos tenemos la responsabilidad de proteger nuestro planeta. Al fin y al cabo, es el único que tenemos.',
   'ar': 'علينا جميعًا مسؤولية حماية كوكبنا. فهو، في نهاية المطاف، الكوكب الوحيد الذي لدينا.',
   'it': 'Tutti noi abbiamo la responsabilità di proteggere il nostro pianeta. In fondo, è l’unico che abbiamo.',
   'he': 'לכולנו יש אחריות להגן על כדור הארץ שלנו. אחרי הכול, זה היחיד שיש לנו.',
  },
  'apa': 'National Aeronautics and Space Administration. (2022, October 11). <i>NASA confirms DART mission impact changed asteroid’s motion in space</i>.',
 },
 'earle': {
  'url': 'https://oceantoday.noaa.gov/sylviaearle/',
  'en': 'No water, no life. No blue, no green.',
  'who': {
   'en': 'Sylvia Earle, in her 2009 TED talk, as transcribed by NOAA Ocean Today',
   'fr': 'Sylvia Earle, dans son discours TED de 2009, selon la transcription de NOAA Ocean Today',
   'es': 'Sylvia Earle, en su charla TED de 2009, según la transcripción de NOAA Ocean Today',
   'ar': 'سيلفيا إيرل، في حديثها في TED عام 2009، وفق نص NOAA Ocean Today',
   'it': 'Sylvia Earle, nel suo intervento TED del 2009, secondo la trascrizione di NOAA Ocean Today',
   'he': 'סילביה ארל, בהרצאת TED שלה מ-2009, לפי התמלול של NOAA Ocean Today',
  },
  'tr': {
   'fr': 'Pas d’eau, pas de vie. Pas de bleu, pas de vert.',
   'es': 'Sin agua no hay vida. Sin azul, no hay verde.',
   'ar': 'لا ماء، لا حياة. لا أزرق، لا أخضر.',
   'it': 'Niente acqua, niente vita. Niente blu, niente verde.',
   'he': 'אין מים, אין חיים. אין כחול, אין ירוק.',
  },
  'apa': 'National Oceanic and Atmospheric Administration. (n.d.). <i>Sylvia Earle TED Conference</i> [Video transcript]. Ocean Today.',
  'es_note': ' The Spanish transcript on that page reads: “Sin agua no hay vida. Sin azul, no hay verde.”',
 },
 'goodall': {
  'url': 'https://janegoodall.org/news/eatmeatless-for-people-other-animals-and-the-environment/',
  'en': 'You cannot get through a single day without having an impact on the world around you. What you do makes a difference, and you have to decide what kind of difference you want to make.',
  'who': {
   'en': 'Jane Goodall, as published by the Jane Goodall Institute, November 22, 2017',
   'fr': 'Jane Goodall, publiée par le Jane Goodall Institute, 22 novembre 2017',
   'es': 'Jane Goodall, publicada por el Jane Goodall Institute, 22 de noviembre de 2017',
   'ar': 'جين غودال، كما نشرها معهد جين غودال، 22 نوفمبر 2017',
   'it': 'Jane Goodall, pubblicata dal Jane Goodall Institute, 22 novembre 2017',
   'he': 'ג׳יין גודול, כפי שפרסם מכון ג׳יין גודול, 22 בנובמבר 2017',
  },
  'tr': {
   'fr': 'On ne traverse pas une seule journée sans avoir un effet sur le monde autour de soi. Ce que vous faites change quelque chose, et vous devez décider quel genre de changement vous voulez apporter.',
   'es': 'No se puede pasar un solo día sin influir en el mundo que nos rodea. Lo que haces marca una diferencia, y tienes que decidir qué clase de diferencia quieres marcar.',
   'ar': 'لا يمكنك أن تمضي يومًا واحدًا من دون أن تترك أثرًا في العالم من حولك. ما تفعله يُحدث فرقًا، وعليك أن تقرر أي فرق تريد أن تُحدث.',
   'it': 'Non si attraversa un solo giorno senza avere un effetto sul mondo intorno a sé. Ciò che fai fa la differenza, e devi decidere che tipo di differenza vuoi fare.',
   'he': 'אי אפשר לעבור יום אחד בלי להשפיע על העולם שסביבך. מה שאתה עושה משנה, ועליך להחליט איזה שינוי אתה רוצה לחולל.',
  },
  'apa': 'The Jane Goodall Institute. (2017, November 22). <i>#EatMeatLess for people, other animals, and the environment</i>.',
 },
 'creachbaum': {
  'url': 'https://www.nps.gov/olym/learn/news/three-chinook-spotted-above-glines-canyon.htm',
  'en': 'Today, we celebrate the return of Chinook to the upper Elwha River for the first time in over a century.',
  'who': {
   'en': 'Sarah Creachbaum, Superintendent, Olympic National Park, September 12, 2014',
   'fr': 'Sarah Creachbaum, superintendente du parc national Olympic, 12 septembre 2014',
   'es': 'Sarah Creachbaum, superintendente del Parque Nacional Olympic, 12 de septiembre de 2014',
   'ar': 'سارة كريشباوم، المشرفة على منتزه أولمبيك الوطني، 12 سبتمبر 2014',
   'it': 'Sarah Creachbaum, sovrintendente dell’Olympic National Park, 12 settembre 2014',
   'he': 'שרה קריצ׳באום, מפקחת הפארק הלאומי אולימפיק, 12 בספטמבר 2014',
  },
  'tr': {
   'fr': 'Aujourd’hui, nous célébrons le retour du saumon quinnat dans le cours supérieur de l’Elwha, pour la première fois depuis plus d’un siècle.',
   'es': 'Hoy celebramos el regreso del salmón chinook al curso alto del río Elwha por primera vez en más de un siglo.',
   'ar': 'نحتفل اليوم بعودة سلمون التشينوك إلى المجرى الأعلى لنهر إلوا للمرة الأولى منذ أكثر من قرن.',
   'it': 'Oggi celebriamo il ritorno del salmone chinook nel corso superiore del fiume Elwha, per la prima volta da più di un secolo.',
   'he': 'היום אנחנו חוגגים את שובו של סלמון הצ׳ינוק אל חלקו העליון של נהר האלווה, בפעם הראשונה זה יותר ממאה שנה.',
  },
  'apa': 'National Park Service. (2014, September 12). <i>Three Chinook spotted above Glines Canyon; first salmon return to the upper Elwha in 102 years</i>. Olympic National Park.',
 },
}

# Field copy. Card titles and blurbs are read from each solution page, not invented here.
FIELDS = [
 dict(id='aero', quote='nelson', pages=('DART.html', 'Landsat_9.html', 'ClearSpace.html', 'Sentinel-2C.html'), anchor='bs-aero'),
 dict(id='env', quote=None, pages=('Mauna_Loa_Observatory.html', 'Great_Green_Wall.html', 'Onondaga_Lake_Cleanup.html', 'Cheonggyecheon.html'), anchor='bs-env'),
 dict(id='marine', quote='earle', pages=('Coral_Gardeners.html', 'Coral_Vita.html', 'Kelp_Forests.html', 'Papahanaumokuakea.html'), anchor='bs-marine'),
 dict(id='geo', quote=None, pages=('NISAR.html', 'SWOT.html', 'PACE.html', 'Global_Forest_Watch.html'), anchor='bs-geo'),
 dict(id='cons', quote='goodall', pages=('Yellowstone_Wolves.html', 'Iberian_Lynx.html', 'California_Condor_Recovery.html', 'Kakapo_Recovery.html'), anchor='bs-conserve'),
 dict(id='water', quote='creachbaum', pages=('Elwha_River_Restoration.html', 'Klamath_River_Dam_Removal.html', 'NEWater.html', 'Room_for_the_River.html'), anchor='bs-water'),
]
LINK_KEY = {'aero': 'aeros', 'env': 'envsci', 'marine': 'marine', 'geo': 'geo', 'cons': 'conserve', 'water': 'water'}

T = {
 'en': dict(
  h1='From Classroom to Solution',
  kicker='Free self-study',
  intro='Every solution on Saving Planets began with someone who learned the science. These guides are free self-study paths, not accredited degrees.',
  desc='Every solution on Saving Planets began with someone who learned the science. Six free self-study fields, and the real projects they made possible.',
  how='How you can make a difference',
  tr='Translation',
  sources='Sources',
  lead='Numbers in the text point to the sources below, in the order they first appear. A quotation is given in its original wording. Listing a source is not an endorsement.',
  src='Source {n}',
  back='Back to where source {n} is cited',
  note='Free self-study guides, not accredited degrees.',
  soon_h='Guides still being written',
  why='Why',
  notdeg='A free self-study guide, not an accredited degree.',
  open='Open the guide',
  fields={
   'aero': ('Aerospace engineering is the work of designing vehicles that fly, orbit, and send knowledge home. The missions on this site exist because people learned that craft.',
            'Start the free AERO 101 path, then open one mission and notice the engineering that had to go right.'),
   'env': ('Environmental science studies how air, water, land, and living communities fit together, and how people restore a place with evidence in hand.',
           'Follow one observatory record or one restored riverbank from the first measurement to the result.'),
   'marine': ('Marine biology is the study of ocean life, from a coral polyp to the kelp that shelters a coast.',
              'Learn one living thing on these pages, then tell someone why that life is worth the science.'),
   'geo': ('Geospatial science and remote sensing read Earth from a distance, with radar, lidar, and ocean color, so forests, water, and fires become visible.',
           'Open one satellite page and name what the instrument can see that a person on the ground cannot.'),
   'cons': ('Conservation biology and wildlife ecology ask how a species lives, what it needs, and how people can give it that room again.',
            'Read one comeback and notice the patient steps, year after year, that brought a species back.'),
   'water': ('Water resources and environmental engineering design the works that let a river move, a city reuse its water, and a fish reach home.',
             'Trace one engineering choice on these pages that gave water, or a fish, room to move.'),
  },
 ),
 'fr': dict(
  h1='De la salle de classe à la solution',
  kicker='Autoformation gratuite',
  intro='Chaque solution de Saving Planets a commencé par une personne qui a appris la science. Ces guides sont des parcours gratuits d’autoformation, pas des diplômes accrédités.',
  desc='Chaque solution de Saving Planets a commencé par quelqu’un qui a appris la science. Six parcours gratuits, et les projets réels qu’ils ont rendus possibles.',
  how='Comment vous pouvez faire la différence',
  tr='Traduction',
  sources='Sources',
  lead='Les numéros dans le texte renvoient aux sources ci-dessous, dans l’ordre de leur première apparition. Une citation est donnée dans sa langue d’origine. Citer une source ne vaut pas approbation.',
  src='Source {n}',
  back='Retour à l’endroit où la source {n} est citée',
  note='Guides gratuits d’autoformation, pas des diplômes accrédités.',
  soon_h='Guides encore en préparation',
  why='Pourquoi',
  notdeg='Guide gratuit d’autoformation, pas un diplôme accrédité.',
  open='Ouvrir le guide',
  fields={
   'aero': ('Le génie aérospatial consiste à concevoir des véhicules qui volent, se mettent en orbite et renvoient le savoir vers la Terre. Les missions de ce site existent parce que des personnes ont appris ce métier.',
            'Commencez le parcours gratuit AERO 101, puis ouvrez une mission et repérez l’ingénierie qui devait réussir.'),
   'env': ('Les sciences de l’environnement étudient comment l’air, l’eau, la terre et les communautés vivantes s’assemblent, et comment on restaure un lieu avec des preuves en main.',
           'Suivez un relevé d’observatoire ou une berge restaurée, de la première mesure jusqu’au résultat.'),
   'marine': ('La biologie marine est l’étude de la vie dans l’océan, du polype de corail au varech qui abrite une côte.',
              'Apprenez à connaître un être vivant sur ces pages, puis dites à quelqu’un pourquoi cette vie mérite la science.'),
   'geo': ('La science géospatiale et la télédétection lisent la Terre à distance, par radar, lidar et couleur de l’océan, pour rendre visibles forêts, eaux et feux.',
           'Ouvrez une page de satellite et nommez ce que l’instrument voit et qu’une personne au sol ne peut pas voir.'),
   'cons': ('La biologie de la conservation et l’écologie de la faune demandent comment une espèce vit, de quoi elle a besoin, et comment lui redonner cette place.',
            'Lisez un retour et remarquez les pas patients, année après année, qui ont ramené une espèce.'),
   'water': ('Les ressources en eau et le génie de l’environnement conçoivent les ouvrages qui laissent une rivière bouger, une ville réutiliser son eau, et un poisson rentrer.',
             'Suivez un choix d’ingénierie sur ces pages qui a donné à l’eau, ou à un poisson, la place de circuler.'),
  },
 ),
 'es': dict(
  h1='Del aula a la solución',
  kicker='Autoestudio gratuito',
  intro='Cada solución de Saving Planets empezó con alguien que aprendió la ciencia. Estas guías son recorridos gratuitos de autoestudio, no títulos acreditados.',
  desc='Cada solución de Saving Planets empezó con alguien que aprendió la ciencia. Seis campos de autoestudio gratuito y los proyectos reales que hicieron posibles.',
  how='Cómo puedes marcar la diferencia',
  tr='Traducción',
  sources='Fuentes',
  lead='Los números del texto remiten a las fuentes de abajo, en el orden en que aparecen por primera vez. Una cita se da en su redacción original. Citar una fuente no implica respaldo.',
  src='Fuente {n}',
  back='Volver a donde se cita la fuente {n}',
  note='Guías gratuitas de autoestudio, no títulos acreditados.',
  soon_h='Guías que aún se están escribiendo',
  why='Por qué',
  notdeg='Guía gratuita de autoestudio, no un título acreditado.',
  open='Abrir la guía',
  fields={
   'aero': ('La ingeniería aeroespacial diseña vehículos que vuelan, entran en órbita y envían el conocimiento de vuelta a casa. Las misiones de este sitio existen porque alguien aprendió ese oficio.',
            'Empieza el recorrido gratuito AERO 101, luego abre una misión y fíjate en la ingeniería que tenía que salir bien.'),
   'env': ('Las ciencias ambientales estudian cómo encajan el aire, el agua, la tierra y las comunidades vivas, y cómo se restaura un lugar con pruebas en la mano.',
           'Sigue un registro de observatorio o una orilla restaurada, desde la primera medición hasta el resultado.'),
   'marine': ('La biología marina es el estudio de la vida en el océano, desde un pólipo de coral hasta el kelp que abriga una costa.',
              'Aprende un ser vivo de estas páginas y cuéntale a alguien por qué esa vida merece la ciencia.'),
   'geo': ('La ciencia geoespacial y la teledetección leen la Tierra a distancia, con radar, lidar y el color del océano, para que bosques, agua e incendios se vuelvan visibles.',
           'Abre una página de satélite y nombra lo que el instrumento ve y una persona en el suelo no puede ver.'),
   'cons': ('La biología de la conservación y la ecología de la fauna preguntan cómo vive una especie, qué necesita y cómo devolverle ese espacio.',
            'Lee un regreso y fíjate en los pasos pacientes, año tras año, que trajeron de vuelta a una especie.'),
   'water': ('Los recursos hídricos y la ingeniería ambiental diseñan las obras que dejan moverse a un río, reutilizar el agua a una ciudad y volver a casa a un pez.',
             'Sigue una decisión de ingeniería en estas páginas que dio al agua, o a un pez, espacio para moverse.'),
  },
 ),
 'ar': dict(
  h1='من قاعة الدراسة إلى الحل',
  kicker='تعلّم ذاتي مجاني',
  intro='كل حل على Saving Planets بدأ بشخص تعلّم العلم. هذه الأدلة مسارات مجانية للتعلّم الذاتي، وليست درجات معتمدة.',
  desc='كل حل في Saving Planets بدأ بشخص تعلّم العلم. ستة مجالات للتعلّم الذاتي المجاني، والمشاريع الحقيقية التي جعلها هذا العلم ممكنة.',
  how='كيف يمكنك أن تُحدث فرقًا',
  tr='ترجمة',
  sources='المصادر',
  lead='تشير الأرقام في النص إلى المصادر أدناه بحسب ترتيب ظهورها الأول. يُذكر الاقتباس بلفظه الأصلي. ذكر المصدر لا يعني تزكيته.',
  src='المصدر {n}',
  back='العودة إلى موضع الاستشهاد بالمصدر {n}',
  note='أدلة مجانية للتعلّم الذاتي، وليست درجات معتمدة.',
  soon_h='أدلة ما زالت تُكتب',
  why='لماذا',
  notdeg='دليل مجاني للتعلّم الذاتي، وليس درجة معتمدة.',
  open='افتح الدليل',
  fields={
   'aero': ('هندسة الطيران والفضاء هي تصميم المركبات التي تطير وتدخل المدار وتعيد المعرفة إلى الأرض. مهمات هذا الموقع قائمة لأن أناسًا تعلّموا هذه الصنعة.',
            'ابدأ مسار AERO 101 المجاني، ثم افتح مهمة ولاحظ الهندسة التي كان لا بد أن تنجح.'),
   'env': ('علوم البيئة تدرس كيف يأتلف الهواء والماء والأرض والمجتمعات الحية، وكيف يُستعاد مكان بالدليل في اليد.',
           'تتبّع سجل مرصد أو ضفة نهر استُعيدت، من أول قياس إلى النتيجة.'),
   'marine': ('علم الأحياء البحرية هو دراسة الحياة في المحيط، من سليلة المرجان إلى عشب البحر الذي يؤوي الساحل.',
              'تعرّف على كائن حي في هذه الصفحات، ثم أخبر أحدًا لماذا تستحق تلك الحياة العلم.'),
   'geo': ('العلوم الجغرافية المكانية والاستشعار عن بُعد يقرآن الأرض من بعيد، بالرادار والليدار ولون المحيط، فتغدو الغابات والمياه والحرائق مرئية.',
           'افتح صفحة قمر صناعي وسمِّ ما يراه الجهاز ولا يستطيع شخص على الأرض أن يراه.'),
   'cons': ('بيولوجيا الحفظ وإيكولوجيا الحياة البرية تسألان كيف يعيش النوع، وما الذي يحتاج إليه، وكيف يُعاد إليه ذلك المكان.',
            'اقرأ قصة عودة ولاحظ الخطوات الصبورة، عامًا بعد عام، التي أعادت نوعًا.'),
   'water': ('هندسة الموارد المائية والبيئة تصمّم الأعمال التي تدع النهر يتحرك، والمدينة تعيد استخدام مائها، والسمكة تبلغ موطنها.',
             'تتبّع خيارًا هندسيًا في هذه الصفحات منح الماء، أو سمكة، متسعًا للحركة.'),
  },
 ),
 'it': dict(
  h1='Dall’aula alla soluzione',
  kicker='Autoapprendimento gratuito',
  intro='Ogni soluzione di Saving Planets è cominciata da qualcuno che ha imparato la scienza. Queste guide sono percorsi gratuiti di autoapprendimento, non titoli accreditati.',
  desc='Ogni soluzione di Saving Planets è cominciata da chi ha imparato la scienza. Sei campi di autoapprendimento gratuito e i progetti che hanno reso possibili.',
  how='Come puoi fare la differenza',
  tr='Traduzione',
  sources='Fonti',
  lead='I numeri nel testo rimandano alle fonti qui sotto, nell’ordine della prima comparsa. Una citazione è data nella formulazione originale. Citare una fonte non significa approvarla.',
  src='Fonte {n}',
  back='Torna al punto in cui è citata la fonte {n}',
  note='Guide gratuite di autoapprendimento, non titoli accreditati.',
  soon_h='Guide ancora in scrittura',
  why='Perché',
  notdeg='Guida gratuita di autoapprendimento, non un titolo accreditato.',
  open='Apri la guida',
  fields={
   'aero': ('L’ingegneria aerospaziale progetta veicoli che volano, entrano in orbita e rimandano a casa la conoscenza. Le missioni di questo sito esistono perché qualcuno ha imparato quel mestiere.',
            'Inizia il percorso gratuito AERO 101, poi apri una missione e nota l’ingegneria che doveva riuscire.'),
   'env': ('Le scienze ambientali studiano come aria, acqua, terra e comunità viventi stanno insieme, e come si ripristina un luogo con le prove in mano.',
           'Segui un registro di osservatorio o una sponda ripristinata, dalla prima misura al risultato.'),
   'marine': ('La biologia marina è lo studio della vita nell’oceano, da un polipo di corallo al kelp che ripara una costa.',
              'Impara un essere vivente in queste pagine, poi racconta a qualcuno perché quella vita merita la scienza.'),
   'geo': ('La scienza geospaziale e il telerilevamento leggono la Terra a distanza, con radar, lidar e colore dell’oceano, così foreste, acqua e incendi diventano visibili.',
           'Apri una pagina di satellite e dai un nome a ciò che lo strumento vede e una persona a terra non può vedere.'),
   'cons': ('La biologia della conservazione e l’ecologia della fauna chiedono come vive una specie, di che cosa ha bisogno e come restituirle quello spazio.',
            'Leggi un ritorno e nota i passi pazienti, anno dopo anno, che hanno riportato una specie.'),
   'water': ('Le risorse idriche e l’ingegneria ambientale progettano le opere che lasciano muovere un fiume, riusare l’acqua a una città e tornare a casa a un pesce.',
             'Segui una scelta ingegneristica in queste pagine che ha dato all’acqua, o a un pesce, spazio per muoversi.'),
  },
 ),
 'he': dict(
  h1='מהכיתה אל הפתרון',
  kicker='לימוד עצמי בחינם',
  intro='כל פתרון ב-Saving Planets התחיל ממי שלמד את המדע. המדריכים האלה הם מסלולי לימוד עצמי בחינם, לא תארים מוכרים.',
  desc='כל פתרון ב-Saving Planets התחיל ממי שלמד את המדע. שישה תחומי לימוד עצמי בחינם, והפרויקטים האמיתיים שהלימוד הזה אפשר בפועל.',
  how='איך אפשר לחולל שינוי',
  tr='תרגום',
  sources='מקורות',
  lead='המספרים בטקסט מפנים למקורות שלהלן, לפי סדר הופעתם הראשונה. ציטוט מובא בנוסח המקורי. הצגת מקור אינה המלצה עליו.',
  src='מקור {n}',
  back='חזרה למקום שבו מצוטט מקור {n}',
  note='מדריכי לימוד עצמי בחינם, לא תארים מוכרים.',
  soon_h='מדריכים שעדיין נכתבים',
  why='למה',
  notdeg='מדריך לימוד עצמי בחינם, לא תואר מוכר.',
  open='פתיחת המדריך',
  fields={
   'aero': ('הנדסת אווירונאוטיקה וחלל היא תכנון כלים שעפים, נכנסים למסלול ומחזירים ידע הביתה. המשימות באתר הזה קיימות כי אנשים למדו את המלאכה.',
            'התחילו במסלול החינמי AERO 101, ואז פתחו משימה אחת ושימו לב להנדסה שהייתה חייבת להצליח.'),
   'env': ('מדעי הסביבה חוקרים איך אוויר, מים, קרקע וקהילות חיות משתלבים, ואיך משקמים מקום כשהראיות ביד.',
           'עקבו אחרי רישום של מצפה או גדת נהר ששוקמה, מהמדידה הראשונה ועד התוצאה.'),
   'marine': ('ביולוגיה ימית היא חקר החיים באוקיינוס, מפוליפ של אלמוג ועד האצה שנותנת מחסה לחוף.',
              'למדו יצור חי אחד בעמודים האלה, ואז ספרו למישהו למה החיים האלה שווים את המדע.'),
   'geo': ('מדע גאו-מרחבי וחישה מרחוק קוראים את כדור הארץ ממרחק, במכ״ם, בלידאר ובצבע האוקיינוס, כך שיערות, מים ושריפות נעשים נראים.',
           'פתחו עמוד לוויין אחד וציינו מה המכשיר רואה ואדם על הקרקע אינו יכול לראות.'),
   'cons': ('ביולוגיה של שימור ואקולוגיה של חיות בר שואלות איך מין חי, מה הוא צריך, ואיך מחזירים לו את המרחב.',
            'קראו סיפור שיבה אחד ושימו לב לצעדים הסבלניים, שנה אחר שנה, שהחזירו מין.'),
   'water': ('משאבי מים והנדסת הסביבה מתכננים את המפעלים שמניחים לנהר לנוע, לעיר לעשות שימוש חוזר במים, ולדג להגיע הביתה.',
             'עקבו אחרי בחירה הנדסית אחת בעמודים האלה שנתנה למים, או לדג, מקום לנוע.'),
  },
 ),
}

CTS_CSS = r"""<style id="cts-css">
body.cts-page .page-hero.hero-learn .page-hero-content h1#cts-title{display:block;text-align:center;font-size:36px;font-weight:600;letter-spacing:-.01em;line-height:1.23;margin:.2rem 0 .45rem}
@media (max-width:700px){body.cts-page .page-hero.hero-learn .page-hero-content h1#cts-title{font-size:20.25px}}
body.cts-page .cts{max-width:1100px;margin:0 auto;padding:.4rem 1.15rem 2rem}
body.cts-page .cts-field{margin:0 0 1.75rem;scroll-margin-top:calc(var(--spn-h,96px) + .6rem)}
body.cts-page .cts-field h2{margin:0 0 .35rem;font-weight:700;color:#111;font-size:clamp(1.45rem,2.4vw,1.85rem)}
body.cts-page .cts-lead,body.cts-page .cts-diff,body.cts-page .cts-prog,body.cts-page .cts-tr,body.cts-page .cts-quote p{font-weight:500}
body.cts-page .cts-lead{margin:.15rem 0 .75rem;max-width:46rem;line-height:1.5}
body.cts-page .cts-grid{display:flex;flex-wrap:wrap;gap:1.25rem;align-items:stretch}
body.cts-page .cts-card{flex:1 1 15.5rem;max-width:100%;background:#f1f1f1;color:#171717;border:1.5px solid rgba(255,255,255,.95);border-radius:22px;box-shadow:inset 0 1px 0 rgba(255,255,255,.95),0 10px 28px rgba(16,24,40,.08);padding:.85rem .95rem .95rem}
body.cts-page .cts-card h3{margin:0 0 .3rem;font-size:1.15rem;font-weight:700;line-height:1.3}
body.cts-page .cts-card h3 a{color:#0a4f78;font-weight:700;text-decoration:none}
body.cts-page .cts-card h3 a:hover{text-decoration:underline}
body.cts-page .cts-card p{margin:0;font-weight:500;font-size:.98rem;line-height:1.45}
body.cts-page .cts-diff{margin:.8rem 0 .3rem;max-width:46rem;line-height:1.5}
body.cts-page .cts-prog{margin:.15rem 0 0;max-width:46rem;line-height:1.45}
body.cts-page .cts-quote{margin:.85rem 0 .35rem;padding:.75rem .95rem;border-inline-start:3px solid #0a4f78;background:rgba(255,255,255,.55);border-radius:14px;max-width:46rem}
body.cts-page .cts-quote p{margin:0;line-height:1.5}
body.cts-page .cts-quote .cts-attrib{margin:.4rem 0 0;font-size:.92rem;font-weight:500;text-align:start}
body.cts-page .cts-tr{margin:.35rem 0 0;max-width:46rem;line-height:1.5}
body.cts-page a.btn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:.7em 1.1em;border-radius:999px;text-decoration:none;font-weight:500;font-size:1.1rem;line-height:1.2;color:#171717;background:rgba(255,255,255,.28);border:1.5px solid rgba(255,255,255,.95);box-shadow:inset 0 1px 0 rgba(255,255,255,.95),inset 0 0 14px rgba(255,255,255,.4),0 8px 18px rgba(16,24,40,.08);-webkit-backdrop-filter:blur(18px) saturate(180%);backdrop-filter:blur(18px) saturate(180%)}
body.cts-page a.btn:hover{background:rgba(255,255,255,.42);color:#171717}
body.cts-page .crs-sources{max-width:52rem;margin:1.6rem auto .4rem}
body.cts-page .crs-sources h2{font-weight:700}
body.cts-page .crs-sources-lead,body.cts-page .crs-bib{font-weight:500}
</style>"""

WHY_CSS = r"""<style id="crs-why-css">
html body.pranjay.crs-page .crs-next{max-width:46rem;margin:1.35rem auto .4rem;padding:0 1rem 1.2rem;text-align:center}
html body.pranjay.crs-page .crs-next h2{font-weight:700;font-size:1.35rem;margin:0 0 .35rem}
html body.pranjay.crs-page .crs-next-note,html body.pranjay.crs-page .crs-next-list{font-weight:500}
html body.pranjay.crs-page .crs-next-list{list-style:none;margin:.55rem 0 1rem;padding:0}
html body.pranjay.crs-page .crs-next-list li{margin:.4rem auto;max-width:36rem;line-height:1.4;scroll-margin-top:calc(var(--spn-h,96px) + 1rem)}
html body.pranjay.crs-page .crs-why-row{margin:0}
html body.pranjay.crs-page .crs-why-row a.btn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:.7em 1.25em;text-decoration:none;font-weight:500;font-size:1.1rem;line-height:1.2}
</style>"""


def plain(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    s = html.unescape(s)
    return re.sub(r'\s+', ' ', s).strip()


def card_bits(lang, filename):
    path = filename if lang == 'en' else f'{lang}/{filename}'
    if not os.path.exists(path):
        raise SystemExit(f'missing solution {path}')
    raw = open(path, encoding='utf-8').read()
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', raw, re.S)
    title = plain(h1.group(1)) if h1 else filename
    desc_m = re.search(r'<meta name="description" content="([^"]*)"', raw) or re.search(r'<meta content="([^"]*)" name="description"', raw)
    desc = plain(desc_m.group(1)) if desc_m else ''
    if len(desc) > 280:
        desc = desc[:260].rsplit(' ', 1)[0] + '…'
    return title, desc


def quote_html(lang, key, n):
    q = QUOTES[key]
    sup = (f'<sup class="crs-cite"><a href="#src-{n}" id="ref-{n}" role="doc-noteref" '
           f'aria-label="{E(T[lang]["src"].format(n=n))}">{n}</a></sup>')
    original = f'<p lang="en" dir="ltr">“{E(q["en"])}”{sup}</p>'
    block = f'<blockquote class="cts-quote" cite="{E(q["url"])}">{original}<p class="cts-attrib">{E(q["who"][lang])}</p></blockquote>'
    if lang != 'en':
        block += f'<p class="cts-tr"><span>{E(T[lang]["tr"])}:</span> {E(q["tr"][lang])}</p>'
    return block


def field_title(lang, fid):
    return {
     'en': dict(aero='Aerospace Engineering', env='Environmental Science', marine='Marine Biology',
                geo='Geospatial Science and Remote Sensing', cons='Conservation Biology and Wildlife Ecology',
                water='Water Resources and Environmental Engineering'),
     'fr': dict(aero='Génie aérospatial', env='Sciences de l’environnement', marine='Biologie marine',
                geo='Science géospatiale et télédétection', cons='Biologie de la conservation et écologie de la faune',
                water='Ressources en eau et génie de l’environnement'),
     'es': dict(aero='Ingeniería aeroespacial', env='Ciencias ambientales', marine='Biología marina',
                geo='Ciencia geoespacial y teledetección', cons='Biología de la conservación y ecología de la fauna silvestre',
                water='Recursos hídricos e ingeniería ambiental'),
     'ar': dict(aero='هندسة الطيران والفضاء', env='علوم البيئة', marine='علم الأحياء البحرية',
                geo='العلوم الجغرافية المكانية والاستشعار عن بُعد', cons='بيولوجيا الحفظ وإيكولوجيا الحياة البرية',
                water='هندسة الموارد المائية والبيئة'),
     'it': dict(aero='Ingegneria aerospaziale', env='Scienze ambientali', marine='Biologia marina',
                geo='Scienza geospaziale e telerilevamento', cons='Biologia della conservazione ed ecologia della fauna selvatica',
                water='Risorse idriche e ingegneria ambientale'),
     'he': dict(aero='הנדסת אווירונאוטיקה וחלל', env='מדעי הסביבה', marine='ביולוגיה ימית',
                geo='מדע גאו-מרחבי וחישה מרחוק', cons='ביולוגיה של שימור ואקולוגיה של חיות בר',
                water='משאבי מים והנדסת הסביבה'),
    }[lang][fid]


def build_main(lang):
    t = T[lang]
    numbers = {}
    n = 0
    for field in FIELDS:
        if field['quote'] and field['quote'] not in numbers:
            n += 1
            numbers[field['quote']] = n
    parts = [
        '<section class="page-hero hero-learn" id="top"><div class="page-hero-content">',
        f'<p class="crs-program">{E(t["kicker"])}</p>',
        f'<h1 id="cts-title">{E(t["h1"])}</h1>',
        f'<p>{E(t["intro"])}</p>',
        '</div></section>',
        '<div class="cts">',
    ]
    for field in FIELDS:
        what, how = t['fields'][field['id']]
        cards = []
        for fn in field['pages']:
            title, desc = card_bits(lang, fn)
            cards.append(f'<article class="cts-card"><h3><a href="{fn}">{E(title)}</a></h3><p>{E(desc)}</p></article>')
        q = quote_html(lang, field['quote'], numbers[field['quote']]) if field['quote'] else ''
        label = SOON[lang][LINK_KEY[field['id']]]
        parts.append(
            f'<section class="cts-field" id="{field["id"]}">'
            f'<h2 id="{field["id"]}-h">{E(field_title(lang, field["id"]))}</h2>'
            f'<p class="cts-lead">{E(what)}</p>'
            f'<div class="cts-grid">{"".join(cards)}</div>'
            f'{q}'
            f'<p class="cts-diff">{E(t["how"])}: {E(how)}</p>'
            f'<p class="cts-prog"><a href="Undergraduate_Studies.html#{field["anchor"]}">{E(label)}</a>. {E(t["notdeg"])}</p>'
            f'</section>')
    items = []
    for key in ('nelson', 'earle', 'goodall', 'creachbaum'):
        q = QUOTES[key]
        num = numbers[key]
        note = q.get('es_note', '') if lang == 'es' else ''
        items.append(
            f'<li id="src-{num}" class="crs-srcitem"><span class="crs-bib">{q["apa"]} '
            f'<a href="{E(q["url"])}" rel="noopener">{E(q["url"])}</a>.{E(note)}</span> '
            f'<a class="crs-back" href="#ref-{num}" role="doc-backlink" aria-label="{E(t["back"].format(n=num))}">'
            f'<span aria-hidden="true">↩</span></a></li>')
    parts.append(
        f'<section class="sp-hub sp-stick crs-sources" id="sources" role="doc-endnotes" aria-labelledby="sources-h">'
        f'<h2 id="sources-h">{E(t["sources"])}</h2>'
        f'<p class="crs-sources-lead">{E(t["lead"])}</p>'
        f'<ol class="crs-sources-list">{"".join(items)}</ol>'
        f'</section></div>')
    return '\n'.join(parts)


def set_meta(s, lang):
    t = T[lang]
    full = t['h1'] + ' | Saving Planets'
    if not 30 <= len(full) <= 60:
        raise SystemExit(f'title length {lang} {len(full)}: {full}')
    if not 120 <= len(t['desc']) <= 160:
        raise SystemExit(f'desc length {lang} {len(t["desc"])}: {t["desc"]}')
    s = re.sub(r'<title>.*?</title>', f'<title>{E(full)}</title>', s, count=1, flags=re.S)
    s = re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*"',
               lambda m: m.group(1) + E(t['desc']) + '"', s)
    s = re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*"',
               lambda m: m.group(1) + E(full) + '"', s)
    s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*"',
               lambda m: m.group(1) + E(full) + '"', s)
    s = re.sub(r'(<meta name="keywords" content=")[^"]*"',
               lambda m: m.group(1) + E(t['h1']) + '"', s, count=1)
    def patch(m):
        raw = m.group(1)
        if PAGE not in raw:
            return m.group(0)
        try:
            j = json.loads(raw)
        except Exception:
            return m.group(0)
        if isinstance(j, dict) and 'url' in j and PAGE in j.get('url', ''):
            j['@type'] = 'WebPage'
            j['name'] = t['h1']
            j['description'] = t['desc']
            j['inLanguage'] = lang
            j['isAccessibleForFree'] = True
            j['dateModified'] = '2026-12-13'
            return '<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False) + '</script>'
        return m.group(0)
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', patch, s, flags=re.S)
    return s


def retarget_shell(s):
    """Point this copy at the new page, and keep the courses menu on Undergraduate Studies."""
    s = s.replace('Undergraduate_Studies.html', PAGE)
    s = s.replace(
        'class="spn-dd is-current"><a class="spn-trig spn-trig-link" href="' + PAGE + '"',
        'class="spn-dd"><a class="spn-trig spn-trig-link" href="Undergraduate_Studies.html"')
    s = s.replace(
        '<li><a href="' + PAGE + '" aria-current="page">',
        '<li><a href="Undergraduate_Studies.html">')
    # French/other switchers use ../fr/PAGE for the current language. That is correct.
    # A courses trigger that used a prefixed path is not used; Undergraduate_Studies stays same-folder.
    return s


def use_home_footer(s, lang):
    """Dec 13 2026: give this page the homepage footer of the same language, so the
    footer matches index.html. Quote attributions are <p class="cts-attrib">, never
    <footer>: footer-v2.js turns the first <footer> on the page into the site footer."""
    src = 'index.html' if lang == 'en' else f'{lang}/index.html'
    h = open(src, encoding='utf-8').read()
    i = h.rfind('<footer')
    hf = h[i:h.find('</footer>', i) + 9]
    a = s.rfind('<footer')
    if a < 0:
        raise SystemExit(f'no footer to replace for {lang}')
    return s[:a] + hf + s[s.find('</footer>', a) + 9:]


def write_page(lang):
    src = 'Undergraduate_Studies.html' if lang == 'en' else f'{lang}/Undergraduate_Studies.html'
    dest = PAGE if lang == 'en' else f'{lang}/{PAGE}'
    s = open(src, encoding='utf-8').read()
    s = retarget_shell(s)
    if 'class="pranjay crs-page toc-sub learn-page af-scatter"' not in s:
        raise SystemExit(f'body class changed, cannot clone {src}')
    s = s.replace(
        'class="pranjay crs-page toc-sub learn-page af-scatter"',
        'class="pranjay crs-page toc-sub learn-page cts-page"', 1)
    s = s.replace('data-stick="aero"', 'data-stick="general"', 1)
    s = s.replace('data-glass-tint="space"', 'data-glass-tint="site"', 1)
    main = build_main(lang)
    s, n = re.subn(r'<main id="main">.*?</main>', '<main id="main">\n' + main + '\n</main>', s, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f'main splice failed {dest}')
    if 'id="cts-css"' not in s:
        s = s.replace('</head>', CTS_CSS + '\n</head>', 1)
    s = set_meta(s, lang)
    s = use_home_footer(s, lang)
    # Match the homepage footer: site.js adds a compact newsletter block (and its
    # Privacy link) to the footer of pages without data-no-newsletter.
    if 'data-no-newsletter' not in s.split('<body', 1)[1].split('>', 1)[0]:
        s = s.replace('<body class="pranjay crs-page toc-sub learn-page cts-page"',
                      '<body class="pranjay crs-page toc-sub learn-page cts-page" data-no-newsletter', 1)
    # Share links picked up the filename. Refresh the visible share sentence if it still names the old page title.
    open(dest, 'w', encoding='utf-8').write(s)
    print('wrote', dest)


def insert_nav(path, lang):
    s = open(path, encoding='utf-8').read()
    env = f'<li><span class="spn-soon">{html.escape(SOON[lang]["envsci"], quote=False)}</span></li>'
    if env not in s:
        return False
    extra = ''.join(
        f'<li><span class="spn-soon">{html.escape(SOON[lang][k], quote=False)}</span></li>' for k in SOON_KEYS)
    block = env + extra
    if extra in s and s.count(extra) >= 1 and SOON[lang]['marine'] in s:
        return False
    if s.count(env) != 1:
        raise SystemExit(f'env span count {s.count(env)} in {path}')
    s = s.replace(env, block, 1)
    open(path, 'w', encoding='utf-8').write(s)
    return True


def why_block(lang):
    t = T[lang]
    items = []
    for key in ('envsci',) + SOON_KEYS:
        items.append(f'<li id="{ANCHOR[key]}">{E(SOON[lang][key])}</li>')
    return (
        f'<section class="crs-next" id="why-paths" aria-labelledby="why-paths-h">'
        f'<h2 id="why-paths-h">{E(t["soon_h"])}</h2>'
        f'<p class="crs-next-note">{E(t["note"])}</p>'
        f'<ul class="crs-next-list">{"".join(items)}</ul>'
        f'<p class="crs-why-row"><a class="btn" href="{PAGE}">{E(t["why"])}</a></p>'
        f'</section>')


def insert_why(lang):
    path = 'Undergraduate_Studies.html' if lang == 'en' else f'{lang}/Undergraduate_Studies.html'
    s = open(path, encoding='utf-8').read()
    block = why_block(lang)
    if 'id="why-paths"' in s:
        s = re.sub(r'<section class="crs-next" id="why-paths".*?</section>', block, s, count=1, flags=re.S)
    else:
        s = s.replace('</main>', block + '\n</main>', 1)
    if 'id="crs-why-css"' not in s:
        s = s.replace('</head>', WHY_CSS + '\n</head>', 1)
    # Aerospace heading is the live guide. Give it a stable fragment the classroom page can use.
    if 'id="bs-aero"' not in s:
        raise SystemExit(f'missing #bs-aero on {path}')
    open(path, 'w', encoding='utf-8').write(s)


def sync_nav_labels():
    """Fail if this file and build-home-nav.py drift apart."""
    import importlib.util
    spec = importlib.util.spec_from_file_location('home_nav', os.path.join(ROOT, 'scripts', 'build-home-nav.py'))
    # build-home-nav chdirs on import; we are already at ROOT.
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for lang in LANGS:
        for key in ('envsci',) + SOON_KEYS + ('aeros',):
            # Dec 13 2026: the menu's Environmental Science label now reads "(Self-Study), Coming Soon".
            # This page's own list keeps the older wording, so only that one label may differ.
            if key == 'envsci':
                continue
            if mod.SUB[lang][key] != SOON[lang][key]:
                raise SystemExit(f'label drift {lang} {key}')
    menu = [lab for href, lab in dict(mod.MENUS)['courses']]
    # Dec 13 2026: "Why Self-Study" (From Classroom to Solution) is the last menu item.
    # Dec 18 2026: the five Coming Soon rows are one Future_Programs.html link.
    expect = ['aeros', 'future', 'why']
    if menu != expect:
        raise SystemExit(f'menu order {menu}')


def main():
    sync_nav_labels()
    n = 0
    for lang in LANGS:
        folder = '' if lang == 'en' else lang + '/'
        for f in sorted(glob.glob(folder + '*.html')):
            if insert_nav(f, lang):
                n += 1
        insert_why(lang)
        write_page(lang)
    print(f'nav labels added on {n} pages')

if __name__ == '__main__':
    main()
