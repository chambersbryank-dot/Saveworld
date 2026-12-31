"""Course text for scripts/apply-course-shell.py and scripts/add-formula-help.py.

Everything here is written for the course it sits in. Titles, prerequisites, the For Teachers
paragraph, the textbook line and the formula sticks are not shared between courses.
"""
import html
import os
import re
from urllib.parse import quote

LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']


def T(en, fr, es, ar, it, he):
    return {'en': en, 'fr': fr, 'es': es, 'ar': ar, 'it': it, 'he': he}


CREDIT_ORGS = {
    'openstax.org': 'OpenStax, Rice University',
    'ocw.mit.edu': 'MIT OpenCourseWare',
    'phet.colorado.edu': 'PhET Interactive Simulations, University of Colorado Boulder',
    'desmos.com': 'Desmos Studio',
    'gml.noaa.gov': 'NOAA Global Monitoring Laboratory',
    'oyc.yale.edu': 'Open Yale Courses',
    'bipm.org': 'Bureau International des Poids et Mesures (BIPM)',
    'nist.gov': 'National Institute of Standards and Technology (NIST)',
    'nssdc.gsfc.nasa.gov': 'NASA Space Science Data Coordinated Archive',
    'webbook.nist.gov': 'NIST Chemistry WebBook',
    'physics.nist.gov': 'NIST Physical Measurement Laboratory',
    'nptel.ac.in': 'NPTEL',
    'eia.gov': 'U.S. Energy Information Administration',
    'energy.gov': 'U.S. Department of Energy',
    'nfpa.org': 'National Fire Protection Association',
    'web.mit.edu': 'Massachusetts Institute of Technology',
    'khanacademy.org': 'Khan Academy',
    'noaa.gov': 'NOAA',
    'ptable.com': 'Michael Dayah',
    'pubchem.ncbi.nlm.nih.gov': 'U.S. National Library of Medicine',
    'www1.grc.nasa.gov': 'NASA Glenn Research Center',
    'grc.nasa.gov': 'NASA Glenn Research Center',
    'nasa.gov': 'NASA',
    'engineeringstatics.org': 'Daniel W. Baker and William Haynes, Engineering Statics: Open and Interactive',
    'jirka.org': 'Jiří Lebl, Notes on Diffy Qs',
    'digitalcommons.trinity.edu': 'William F. Trench, Trinity University',
    'hefferon.net': 'Jim Hefferon, Linear Algebra',
    'math.mit.edu': 'MIT Department of Mathematics',
    'gps.gov': 'U.S. Government (GPS.gov)',
    'sealevel.nasa.gov': 'NASA',
    'earth.jpl.nasa.gov': 'NASA Jet Propulsion Laboratory',
    'textbooks.math.gatech.edu': 'Georgia Institute of Technology',
    'oceanservice.noaa.gov': 'NOAA National Ocean Service',
    'science.nasa.gov': 'NASA',
    'eyes.nasa.gov': 'NASA Jet Propulsion Laboratory',
    'nesdis.noaa.gov': 'NOAA NESDIS',
    'orbitaldebris.jsc.nasa.gov': 'NASA Orbital Debris Program Office',
    'fcc.gov': 'U.S. Federal Communications Commission',
    'osha.gov': 'U.S. Occupational Safety and Health Administration',
    'faa.gov': 'U.S. Federal Aviation Administration',
    'emc.ncep.noaa.gov': 'NOAA National Centers for Environmental Prediction',
    'giss.nasa.gov': 'NASA Goddard Institute for Space Studies',
    'cpc.ncep.noaa.gov': 'NOAA Climate Prediction Center',
    'itl.nist.gov': 'National Institute of Standards and Technology (NIST)',
    'nhc.noaa.gov': 'NOAA National Hurricane Center',
}


def add_credits(items_html, credit_word):
    def one(m):
        li = m.group(0)
        hm = re.search(r'href="https?://(?:www\.)?([^/"]+)', li)
        if not hm:
            return li   # an internal link needs no credit
        href = hm.group(1)
        org = CREDIT_ORGS.get(href)
        if not org:
            raise SystemExit('no credit line for ' + href)
        if 'bdi dir="ltr">' + org in li:
            return li
        return li[:-5] + f' {credit_word} <bdi dir="ltr">{org}</bdi>.</li>'
    return re.sub(r'<li>.*?</li>', one, items_html, flags=re.S)


# Positions of the formula sticks, taken from the AERO 101 page so every course has the same layout.
STICK_POS = [(4, 36, -16), (12, 34, -16), (82, 22, 18), (8, 58, -24), (62, 86, 16), (88, 68, -14), (76, 48, 12), (18, 72, 22)]


def sticks_html(cid, lang, page):
    forms = COURSES[cid]['formulas']
    out = []
    for i, f in enumerate(forms):
        x, y, a = STICK_POS[i]
        href = f.get('href') or f'Formula_Help.html?return={page}%23top#{f["id"]}'
        # the visible equation must be part of the accessible name (axe: label-content-name-mismatch)
        label = f['stick'] + ', ' + f['title'][lang] + ('' if f.get('href') else ', ' + FH_SUFFIX[lang])
        link = (f'<a class="sp-stick-link" href="{href}" aria-label="{label}" '
                f'style="--x:{x}%;--y:{y}%;--a:{a}deg"><span aria-hidden="true" data-eq="{html.escape(f["stick"])}"></span></a>')
        out.append(link)
    return ('<div class="crs-study-sticks" style="position:absolute;inset:0;height:0;pointer-events:none">' + out[0] + '</div>'
            + ''.join(out[1:]) + '\n')


FH_SUFFIX = T('Formula Help', 'aide aux formules', 'ayuda con fórmulas', 'مساعدة الصيغ', 'aiuto sulle formule', 'עזרה בנוסחאות')

# ---------------------------------------------------------------------------------------------
# Calculus I (MATH 110)
# ---------------------------------------------------------------------------------------------


AND = T('and', 'et', 'y', 'و', 'e', 'ו')


# "Published 2016" / "Published 2016, revised 2020" in the page's language (Dec 20 2026: the English words were left on
# fr/es/ar/it/he pages; Statics fr/es/it/ar/he were fixed by hand first, same wording as here).
_PUB = T('Published {y}', 'Publié en {y}', 'Publicado en {y}', 'نُشر عام {y}', 'Pubblicato nel {y}', 'פורסם בשנת {y}')
_REV = T(', revised {y}', ', révisé en {y}', ', revisado en {y}', '، ونُقّح عام {y}', ', rivisto nel {y}', ', עודכן בשנת {y}')


def published_text(published, lang):
    m = re.fullmatch(r'Published (\d{4})(?:, revised (\d{4}))?', published)
    if not m or lang == 'en':
        return f'<bdi dir="ltr">{published}</bdi>'
    return _PUB[lang].format(y=m.group(1)) + (_REV[lang].format(y=m.group(2)) if m.group(2) else '')


def book_line(lang, lic_w, free_w, url, title, authors, published, publisher='OpenStax, Rice University', lic=('by-nc-sa', 'CC BY-NC-SA 4.0'), lic_url=None):
    """One textbook line in the AERO 101 style: linked title, authors, publisher, date, licence, 'free open textbook'."""
    names = [f'<bdi dir="ltr">{a}</bdi>' for a in authors]
    if len(names) == 1:
        who = names[0]
    elif len(names) == 2:
        who = f'{names[0]} {AND[lang]} {names[1]}'
    else:
        who = ', '.join(names[:-1]) + f' {AND[lang]} {names[-1]}'
    return (f'<p><a href="{url}" rel="noopener" lang="en"><bdi dir="ltr">{title}</bdi></a>. '
            f'{who}. ' + (f'<bdi dir="ltr">{publisher}</bdi>. ' if publisher else '') +
            published_text(published, lang) + '. ' + lic_w + f' <a href="{lic_url or f"https://creativecommons.org/licenses/{lic[0]}/4.0/"}" rel="noopener license">{lic[1]}</a>. ' + free_w + '</p>')


def calc1_book(lang, lic_w, free_w):
    return book_line(lang, lic_w, free_w, 'https://openstax.org/details/books/calculus-volume-1', 'Calculus Volume 1',
                     ['Gilbert Strang', 'Edwin “Jed” Herman'], 'Published 2016, revised 2020')


def phys1_book(lang, lic_w, free_w):
    return book_line(lang, lic_w, free_w, 'https://openstax.org/details/books/university-physics-volume-1', 'University Physics Volume 1',
                     ['William Moebs', 'Samuel J. Ling', 'Jeff Sanny'], 'Published 2016')


def chem1_book(lang, lic_w, free_w):
    return book_line(lang, lic_w, free_w, 'https://openstax.org/details/books/chemistry-2e', 'Chemistry 2e',
                     ['Paul Flowers', 'Klaus Theopold', 'Richard Langley', 'William R. Robinson'], 'Published 2019')


def _calc1_formulas():
    """Calculus I Formula Help entries live with the Template+ unit data."""
    import sys as _sys
    from pathlib import Path as _Path
    d = str(_Path(__file__).resolve().parent / 'courses' / 'calc1_plus')
    if d not in _sys.path:
        _sys.path.insert(0, d)
    import fh as _fh
    return _fh.FORMULAS


COURSES = {}

COURSES['calc1'] = {
    'page': 'Calculus_I.html',
    'title': {
        'en': ('Single-Variable', 'CALCULUS I (MATH 110)'),
        'fr': ('Analyse à une variable', 'ANALYSE I (MATH 110)'),
        'es': ('Cálculo de una variable', 'CÁLCULO I (MATH 110)'),
        'ar': ('المتغير الواحد', 'التفاضل والتكامل 1 (<bdi dir="ltr">MATH 110</bdi>)'),
        'it': ('A una variabile', 'ANALISI I (MATH 110)'),
        'he': ('משתנה אחד', 'חשבון אינפיניטסימלי 1 (<bdi dir="ltr">MATH 110</bdi>)'),
    },
    'prereq': T(
        'Algebra, functions and graphs, trigonometry (radians), exponentials and logarithms.',
        'algèbre, fonctions et graphes, trigonométrie (radians), exponentielles et logarithmes.',
        'álgebra, funciones y gráficas, trigonometría (radianes), exponenciales y logaritmos.',
        'الجبر، والدوال والرسوم البيانية، وحساب المثلثات (بالراديان)، والدوال الأسية واللوغاريتمية.',
        'algebra, funzioni e grafici, trigonometria (radianti), esponenziali e logaritmi.',
        'אלגברה, פונקציות וגרפים, טריגונומטריה (רדיאנים), פונקציות מעריכיות ולוגריתמים.'),
    'teachers': T(
        'This course gives students a clear, structured path through single-variable calculus. Work the 6 units in order: each one states its learning objectives, then offers worked examples, practice problems, a quiz, flashcards, and links to free readings and lectures. That sequence lays a firm foundation and prepares them to go further in the field.',
        'Ce cours offre aux étudiants un chemin clair et structuré en analyse à une variable. Parcourez les 6 unités dans l’ordre : chacune énonce ses objectifs d’apprentissage, puis propose des exemples travaillés, des exercices, un quiz, des cartes mémoire et des liens vers des lectures et des cours gratuits. Cette progression pose des bases solides et les prépare à aller plus loin dans le domaine.',
        'Este curso ofrece al alumnado un camino claro y estructurado por el cálculo de una variable. Recorran las 6 unidades en orden: cada una enuncia sus objetivos de aprendizaje y luego ofrece ejemplos resueltos, problemas de práctica, un cuestionario, tarjetas de memoria y enlaces a lecturas y clases gratuitas. Esa secuencia sienta una base sólida y los prepara para seguir avanzando en el campo.',
        'يمنح هذا المقرر الطلاب مسارًا واضحًا ومنظمًا في حساب التفاضل والتكامل لمتغير واحد. اعملوا الوحدات الست بالترتيب: كل وحدة تبيّن أهداف التعلم ثم تقدّم أمثلة محلولة وتمارين واختبارًا وبطاقات مراجعة وروابط إلى قراءات ومحاضرات مجانية. هذا التسلسل يضع أساسًا متينًا ويهيّئهم للمضي أبعد في هذا المجال.',
        'Questo corso offre agli studenti un percorso chiaro e strutturato nell’analisi a una variabile. Seguite le 6 unità in ordine: ciascuna indica gli obiettivi di apprendimento, poi propone esempi svolti, esercizi, un quiz, flashcard e link a letture e lezioni gratuite. Questa sequenza pone una base solida e li prepara ad approfondire il campo.',
        'הקורס הזה נותן לסטודנטים נתיב ברור ומסודר בחשבון אינפיניטסימלי של משתנה אחד. עברו על שש היחידות לפי הסדר: כל יחידה מציגה את יעדי הלמידה, ואחר כך דוגמאות פתורות, תרגול, בחן, כרטיסיות וקישורים לקריאה והרצאות חינמיות. הרצף הזה מניח יסוד איתן ומכין אותם להעמיק בתחום.'),
    'book': calc1_book,
    'tools': {'desmos.com': 'u1', 'gml.noaa.gov/ccgg/trends/': 'u2'},
    'name': T('Calculus I', 'Analyse I', 'Cálculo I', 'التفاضل والتكامل 1', 'Analisi I', 'חשבון אינפיניטסימלי 1'),
    'from_tpl': T('From Calculus I, Unit {n}.', 'Tiré d’Analyse I, unité {n}.', 'De Cálculo I, unidad {n}.', 'من مقرر التفاضل والتكامل 1، الوحدة {n}.', 'Da Analisi I, unità {n}.', 'מתוך חשבון אינפיניטסימלי 1, יחידה {n}.'),
    'formulas': _calc1_formulas(),  # every Calculus I equation (Template+): scripts/courses/calc1_plus/fh.py
}


# ---------------------------------------------------------------------------------------------
# Shared pieces for the later courses
# ---------------------------------------------------------------------------------------------
_CALC_FIELD = T('single-variable calculus', 'en analyse à une variable', 'por el cálculo de una variable',
                'في حساب التفاضل والتكامل لمتغير واحد', 'nell’analisi a una variabile', 'בחשבון אינפיניטסימלי של משתנה אחד')
_CALC_N = T('6', '6', '6', 'الست', '6', 'שש')


def teachers_text(field, n):
    """The For Teachers paragraph, same wording as Calculus I with the field and the unit count swapped."""
    base = COURSES['calc1']['teachers']
    return {l: base[l].replace(_CALC_FIELD[l], field[l]).replace(_CALC_N[l], n[l]) for l in LANGS}


def sym(symbol, en, fr, es, ar, it, he):
    return (symbol, T(en, fr, es, ar, it, he))


# ---------------------------------------------------------------------------------------------
# Physics I + Lab (PHYS 110 + PHYS 110L)
# ---------------------------------------------------------------------------------------------
COURSES['phys110'] = {
    'page': 'Physics_I.html',
    'title': {
        'en': ('Calculus-Based', 'PHYSICS I + LAB (PHYS 110)'),
        'fr': ('Avec calcul différentiel', 'PHYSIQUE I + TP (PHYS 110)'),
        'es': ('Con cálculo', 'FÍSICA I + LAB (PHYS 110)'),
        'ar': ('بالتفاضل والتكامل', 'الفيزياء 1 + المختبر (<bdi dir="ltr">PHYS 110</bdi>)'),
        'it': ('Con l’analisi', 'FISICA I + LAB (PHYS 110)'),
        'he': ('עם חשבון אינפיניטסימלי', 'פיזיקה 1 + מעבדה (<bdi dir="ltr">PHYS 110</bdi>)'),
    },
    'prereq': T(
        'Algebra and trigonometry; Calculus I, at least at the same time (derivatives as rates of change, integrals as areas); vectors in two dimensions; SI units.',
        'algèbre et trigonométrie ; Analyse I, au moins en parallèle (dérivées comme taux de variation, intégrales comme aires) ; vecteurs en deux dimensions ; unités SI.',
        'álgebra y trigonometría; Cálculo I, al menos a la vez (derivadas como tasas de cambio, integrales como áreas); vectores en dos dimensiones; unidades SI.',
        'الجبر وحساب المثلثات؛ التفاضل والتكامل 1، على الأقل بالتوازي (المشتقات كمعدلات تغيّر والتكاملات كمساحات)؛ المتجهات في بُعدين؛ وحدات SI.',
        'algebra e trigonometria; Analisi I, almeno in parallelo (derivate come tassi di variazione, integrali come aree); vettori in due dimensioni; unità SI.',
        'אלגברה וטריגונומטריה; חשבון אינפיניטסימלי 1, לפחות במקביל (נגזרות כקצבי שינוי ואינטגרלים כשטחים); וקטורים בשני ממדים; יחידות SI.'),
    'teachers': teachers_text(
        T('calculus-based mechanics', 'en mécanique avec calcul différentiel', 'por la mecánica con cálculo',
          'في الميكانيكا القائمة على التفاضل والتكامل', 'nella meccanica con l’analisi', 'במכניקה מבוססת חשבון אינפיניטסימלי'),
        T('8', '8', '8', 'الثماني', '8', 'שמונה')),
    'book': phys1_book,
    'tools': {'nssdc.gsfc.nasa.gov': 'u7', 'nist.gov/pml/owm/metric-si': 'u1', 'bipm.org': 'u1'},
    'name': T('Physics I', 'Physique I', 'Física I', 'الفيزياء 1', 'Fisica I', 'פיזיקה 1'),
    'from_tpl': T('From Physics I, Example {n}.', 'Tiré de Physique I, exemple {n}.', 'De Física I, ejemplo {n}.',
                  'من مقرر الفيزياء 1، المثال {n}.', 'Da Fisica I, esempio {n}.', 'מתוך פיזיקה 1, דוגמה {n}.'),
    'formulas': [
        {
            'id': 'phys-newton2', 'stick': 'ΣF = ma', 'eq': 'ΣF = ma',
            'title': T('Newton’s second law', 'Deuxième loi de Newton', 'Segunda ley de Newton', 'قانون نيوتن الثاني', 'Seconda legge di Newton', 'החוק השני של ניוטון'),
            'meaning': T(
                'The net force on an object equals its mass times its acceleration. The acceleration points the same way as the net force.',
                'La force nette sur un objet est égale à sa masse multipliée par son accélération. L’accélération a la même direction que la force nette.',
                'La fuerza neta sobre un objeto es igual a su masa por su aceleración. La aceleración apunta en la misma dirección que la fuerza neta.',
                'القوة المحصلة على جسم تساوي كتلته مضروبة في تسارعه. ويكون التسارع في اتجاه القوة المحصلة نفسه.',
                'La forza netta su un oggetto è uguale alla sua massa per la sua accelerazione. L’accelerazione ha la stessa direzione della forza netta.',
                'הכוח השקול על גוף שווה למסה שלו כפול התאוצה שלו. התאוצה היא בכיוון הכוח השקול.'),
            'symbols': [
                sym('ΣF', 'the net force, in newtons (N)', 'force nette, en newtons (N)', 'fuerza neta, en newtons (N)', 'القوة المحصلة، بالنيوتن (N)', 'forza netta, in newton (N)', 'הכוח השקול, בניוטון (N)'),
                sym('m', 'mass, in kilograms (kg)', 'masse, en kilogrammes (kg)', 'masa, en kilogramos (kg)', 'الكتلة، بالكيلوغرام (kg)', 'massa, in chilogrammi (kg)', 'המסה, בקילוגרם (kg)'),
                sym('a', 'acceleration, in m/s²', 'accélération, en m/s²', 'aceleración, en m/s²', 'التسارع، بوحدة m/s²', 'accelerazione, in m/s²', 'התאוצה, ב־m/s²'),
            ],
            'example': ('3.1', ['A 1,500 kg car goes from 0 to 25 m/s in 10 s.', 'a = Δv / Δt = 25 ÷ 10 = 2.5 m/s².', 'ΣF = ma = 1,500 × 2.5 = 3,750 N.'], 'ΣF = 3,750 N, forward'),
            'sources': [('https://openstax.org/books/university-physics-volume-1/pages/5-3-newtons-second-law', 'OpenStax University Physics Volume 1, 5.3 Newton’s Second Law')],
        },
        {
            'id': 'phys-work-energy', 'stick': 'W_net = ΔK = ½mv² − ½mv₀²', 'eq': 'W_net = ΔK = ½mv² − ½mv₀²',
            'title': T('Work–energy theorem', 'Théorème de l’énergie cinétique', 'Teorema trabajo–energía', 'نظرية الشغل والطاقة', 'Teorema lavoro–energia', 'משפט עבודה–אנרגיה'),
            'meaning': T(
                'The net work done on an object equals the change in its kinetic energy. Net positive work speeds it up, and net negative work, such as friction, slows it down.',
                'Le travail net effectué sur un objet est égal à la variation de son énergie cinétique. Un travail net positif l’accélère ; un travail net négatif, comme celui du frottement, le ralentit.',
                'El trabajo neto realizado sobre un objeto es igual al cambio de su energía cinética. Un trabajo neto positivo lo acelera; un trabajo neto negativo, como el de la fricción, lo frena.',
                'الشغل الصافي المبذول على جسم يساوي التغير في طاقته الحركية. الشغل الصافي الموجب يسرّعه، والشغل الصافي السالب، مثل شغل الاحتكاك، يبطئه.',
                'Il lavoro netto compiuto su un oggetto è uguale alla variazione della sua energia cinetica. Un lavoro netto positivo lo accelera; un lavoro netto negativo, come quello dell’attrito, lo rallenta.',
                'העבודה השקולה שנעשית על גוף שווה לשינוי באנרגיה הקינטית שלו. עבודה שקולה חיובית מאיצה אותו, ועבודה שקולה שלילית, כמו של החיכוך, מאטה אותו.'),
            'symbols': [
                sym('W_net', 'net work, in joules (J)', 'travail net, en joules (J)', 'trabajo neto, en julios (J)', 'الشغل الصافي، بالجول (J)', 'lavoro netto, in joule (J)', 'העבודה השקולה, בג׳ול (J)'),
                sym('ΔK', 'change in kinetic energy, in J', 'variation de l’énergie cinétique, en J', 'cambio de la energía cinética, en J', 'التغير في الطاقة الحركية، بالجول', 'variazione dell’energia cinetica, in J', 'השינוי באנרגיה הקינטית, ב־J'),
                sym('m', 'mass, in kg', 'masse, en kg', 'masa, en kg', 'الكتلة، بالكيلوغرام', 'massa, in kg', 'המסה, בק״ג'),
                sym('v₀, v', 'starting and final speed, in m/s', 'vitesse initiale et finale, en m/s', 'rapidez inicial y final, en m/s', 'السرعة الابتدائية والنهائية، بوحدة m/s', 'velocità iniziale e finale, in m/s', 'המהירות ההתחלתית והסופית, ב־m/s'),
            ],
            'example': ('4.1', ['A 1,200 kg car at 20 m/s brakes with a steady 6,000 N friction force.', 'K = ½ × 1,200 × 20² = 240,000 J. Friction removes all of it, so 6,000 × d = 240,000.'], 'd = 40 m'),
            'sources': [('https://openstax.org/books/university-physics-volume-1/pages/7-3-work-energy-theorem', 'OpenStax University Physics Volume 1, 7.3 Work–Energy Theorem')],
        },
        {
            'id': 'phys-rocket', 'stick': 'Δv = vₑ ln(m₀/m_f)', 'eq': 'Δv = vₑ ln(m₀ / m_f)',
            'title': T('Rocket equation', 'Équation de la fusée', 'Ecuación del cohete', 'معادلة الصاروخ', 'Equazione del razzo', 'משוואת הרקטה'),
            'meaning': T(
                'A rocket’s change in speed depends on the speed of its exhaust and on the ratio of its starting mass to its final mass, through a logarithm. Each doubling of that ratio adds the same extra speed.',
                'La variation de vitesse d’une fusée dépend de la vitesse de ses gaz d’éjection et du rapport entre sa masse initiale et sa masse finale, par un logarithme. Chaque doublement de ce rapport ajoute le même gain de vitesse.',
                'El cambio de rapidez de un cohete depende de la rapidez de sus gases de escape y del cociente entre su masa inicial y su masa final, mediante un logaritmo. Cada duplicación de ese cociente suma la misma rapidez adicional.',
                'يعتمد تغيّر سرعة الصاروخ على سرعة غاز العادم وعلى نسبة كتلته الابتدائية إلى كتلته النهائية عبر لوغاريتم. وكل مضاعفة لهذه النسبة تضيف المقدار نفسه من السرعة.',
                'La variazione di velocità di un razzo dipende dalla velocità dei gas di scarico e dal rapporto tra massa iniziale e massa finale, tramite un logaritmo. Ogni raddoppio di quel rapporto aggiunge la stessa velocità in più.',
                'שינוי המהירות של רקטה תלוי במהירות גזי הפליטה וביחס בין המסה ההתחלתית למסה הסופית, דרך לוגריתם. כל הכפלה של היחס הזה מוסיפה אותה תוספת מהירות.'),
            'symbols': [
                sym('Δv', 'change in speed, in m/s', 'variation de vitesse, en m/s', 'cambio de rapidez, en m/s', 'تغيّر السرعة، بوحدة m/s', 'variazione di velocità, in m/s', 'שינוי המהירות, ב־m/s'),
                sym('vₑ', 'exhaust speed relative to the rocket, in m/s', 'vitesse d’éjection par rapport à la fusée, en m/s', 'rapidez de los gases de escape respecto al cohete, en m/s', 'سرعة العادم بالنسبة إلى الصاروخ، بوحدة m/s', 'velocità dei gas di scarico rispetto al razzo, in m/s', 'מהירות הפליטה ביחס לרקטה, ב־m/s'),
                sym('m₀', 'starting mass, with propellant, in kg', 'masse initiale, avec le propergol, en kg', 'masa inicial, con el propelente, en kg', 'الكتلة الابتدائية مع الوقود الدافع، بالكيلوغرام', 'massa iniziale, con il propellente, in kg', 'המסה ההתחלתית, עם הדלק, בק״ג'),
                sym('m_f', 'final mass, after the burn, in kg', 'masse finale, après la combustion, en kg', 'masa final, tras la combustión, en kg', 'الكتلة النهائية بعد الاحتراق، بالكيلوغرام', 'massa finale, dopo la combustione, in kg', 'המסה הסופית, אחרי הבעירה, בק״ג'),
                sym('ln', 'natural logarithm', 'logarithme népérien', 'logaritmo natural', 'اللوغاريتم الطبيعي', 'logaritmo naturale', 'לוגריתם טבעי'),
            ],
            'example': ('5.3', ['A rocket stage has an exhaust speed of 3,000 m/s and a mass ratio m₀ / m_f = 5.', 'Δv = 3,000 × ln 5, and ln 5 = 1.609.'], 'Δv ≈ 4,830 m/s (about 4.83 km/s)'),
            'sources': [('https://openstax.org/books/university-physics-volume-1/pages/9-7-rocket-propulsion', 'OpenStax University Physics Volume 1, 9.7 Rocket Propulsion')],
        },
        {
            'id': 'phys-kepler3', 'stick': 'T² = 4π² r³ / (GM)', 'eq': 'T² = 4π² r³ / (G M)',
            'title': T('Kepler’s third law (circular orbit)', 'Troisième loi de Kepler (orbite circulaire)', 'Tercera ley de Kepler (órbita circular)', 'قانون كبلر الثالث (مدار دائري)', 'Terza legge di Keplero (orbita circolare)', 'החוק השלישי של קפלר (מסלול מעגלי)'),
            'meaning': T(
                'The square of an orbit’s period grows with the cube of its radius. Larger orbits take much longer to go around, and the central mass sets the scale.',
                'Le carré de la période d’une orbite croît comme le cube de son rayon. Les grandes orbites prennent beaucoup plus de temps, et la masse centrale fixe l’échelle.',
                'El cuadrado del período de una órbita crece con el cubo de su radio. Las órbitas grandes tardan mucho más en completarse, y la masa central fija la escala.',
                'يتناسب مربع زمن الدورة المدارية مع مكعب نصف قطر المدار. تستغرق المدارات الأكبر وقتًا أطول بكثير، وتحدد الكتلة المركزية المقياس.',
                'Il quadrato del periodo di un’orbita cresce con il cubo del suo raggio. Le orbite più grandi richiedono molto più tempo, e la massa centrale fissa la scala.',
                'ריבוע זמן המחזור של מסלול גדל עם הקוביה של רדיוסו. מסלולים גדולים לוקחים הרבה יותר זמן, והמסה המרכזית קובעת את הסקאלה.'),
            'symbols': [
                sym('T', 'orbital period, in s', 'période orbitale, en s', 'período orbital, en s', 'زمن الدورة المدارية، بالثانية', 'periodo orbitale, in s', 'זמן המחזור המסלולי, בשניות'),
                sym('r', 'orbit radius, measured from the center of the planet, in m', 'rayon de l’orbite, mesuré depuis le centre de la planète, en m', 'radio de la órbita, medido desde el centro del planeta, en m', 'نصف قطر المدار، مقيسًا من مركز الكوكب، بالمتر', 'raggio dell’orbita, misurato dal centro del pianeta, in m', 'רדיוס המסלול, נמדד ממרכז כוכב הלכת, במטרים'),
                sym('G', 'gravitational constant, 6.674 × 10⁻¹¹ N·m²/kg²', 'constante gravitationnelle, 6.674 × 10⁻¹¹ N·m²/kg²', 'constante gravitacional, 6.674 × 10⁻¹¹ N·m²/kg²', 'ثابت الجذب الكتلي، 6.674 × 10⁻¹¹ N·m²/kg²', 'costante gravitazionale, 6.674 × 10⁻¹¹ N·m²/kg²', 'קבוע הכבידה, 6.674 × 10⁻¹¹ N·m²/kg²'),
                sym('M', 'mass of the body being orbited, in kg', 'masse du corps autour duquel on orbite, en kg', 'masa del cuerpo que se orbita, en kg', 'كتلة الجرم المدار حوله، بالكيلوغرام', 'massa del corpo attorno a cui si orbita, in kg', 'מסת הגוף שסביבו מקיפים, בק״ג'),
            ],
            'example': ('7.3', ['Find the radius of an orbit with a period of one sidereal day, T = 86,164 s. For Earth, GM = 3.986 × 10¹⁴ m³/s².', 'r³ = GM T² / 4π² = 3.986 × 10¹⁴ × 86,164² ÷ 39.48 = 7.496 × 10²².'], 'r ≈ 4.216 × 10⁷ m, about 42,160 km from Earth’s center'),
            'sources': [('https://openstax.org/books/university-physics-volume-1/pages/13-5-keplers-laws-of-planetary-motion', 'OpenStax University Physics Volume 1, 13.5 Kepler’s Laws of Planetary Motion')],
        },
    ],
}

# ---------------------------------------------------------------------------------------------
# General Chemistry I + Lab (CHEM 110 + CHEM 110L)
# ---------------------------------------------------------------------------------------------
COURSES['chem110'] = {
    'page': 'General_Chemistry_I.html',
    'title': {
        'en': ('General', 'CHEMISTRY I + LAB (CHEM 110)'),
        'fr': ('Chimie', 'GÉNÉRALE I + TP (CHEM 110)'),
        'es': ('Química', 'GENERAL I + LAB (CHEM 110)'),
        'ar': ('الكيمياء', 'العامة 1 + المختبر (<bdi dir="ltr">CHEM 110</bdi>)'),
        'it': ('Chimica', 'GENERALE I + LAB (CHEM 110)'),
        'he': ('כימיה', 'כללית 1 + מעבדה (<bdi dir="ltr">CHEM 110</bdi>)'),
    },
    'prereq': T(
        'Algebra (solving for one unknown, ratios and percentages), scientific notation and base-10 logarithms, unit conversions, and a scientific calculator.',
        'algèbre (résoudre pour une inconnue, rapports et pourcentages), notation scientifique et logarithmes décimaux, conversions d’unités et calculatrice scientifique.',
        'álgebra (despejar una incógnita, proporciones y porcentajes), notación científica y logaritmos en base 10, conversión de unidades y una calculadora científica.',
        'الجبر (حل معادلة بمجهول واحد، والنسب والنسب المئوية)، والصيغة العلمية واللوغاريتمات للأساس 10، وتحويل الوحدات، وآلة حاسبة علمية.',
        'algebra (risolvere per un’incognita, rapporti e percentuali), notazione scientifica e logaritmi in base 10, conversioni di unità e una calcolatrice scientifica.',
        'אלגברה (פתרון עבור נעלם אחד, יחסים ואחוזים), כתיב מדעי ולוגריתמים בבסיס 10, המרת יחידות ומחשבון מדעי.'),
    'teachers': teachers_text(
        T('general chemistry', 'en chimie générale', 'por la química general', 'في الكيمياء العامة', 'nella chimica generale', 'בכימיה כללית'),
        T('5', '5', '5', 'الخمس', '5', 'חמש')),
    'book': chem1_book,
    'tools': {'pubchem.ncbi.nlm.nih.gov': 'u1', 'ptable.com': 'u1', 'nist.gov/pml/periodic-table': 'u1'},
    'name': T('General Chemistry I', 'Chimie générale I', 'Química General I', 'الكيمياء العامة 1', 'Chimica generale I', 'כימיה כללית 1'),
    'from_tpl': T('From General Chemistry I, Example {n}.', 'Tiré de Chimie générale I, exemple {n}.', 'De Química General I, ejemplo {n}.',
                  'من مقرر الكيمياء العامة 1، المثال {n}.', 'Da Chimica generale I, esempio {n}.', 'מתוך כימיה כללית 1, דוגמה {n}.'),
    'formulas': [
        {
            'id': 'chem-ideal-gas', 'stick': 'PV = nRT', 'eq': 'PV = nRT',
            'title': T('Ideal gas law', 'Loi des gaz parfaits', 'Ley de los gases ideales', 'قانون الغاز المثالي', 'Legge dei gas ideali', 'חוק הגז האידיאלי'),
            'meaning': T(
                'For an ideal gas, pressure times volume equals the amount of gas times a constant times the absolute temperature. It links all four properties of a gas.',
                'Pour un gaz parfait, la pression multipliée par le volume est égale à la quantité de gaz multipliée par une constante et par la température absolue. Elle relie les quatre propriétés d’un gaz.',
                'Para un gas ideal, la presión por el volumen es igual a la cantidad de gas por una constante por la temperatura absoluta. Relaciona las cuatro propiedades de un gas.',
                'في الغاز المثالي، حاصل ضرب الضغط في الحجم يساوي كمية الغاز مضروبة في ثابت ثم في درجة الحرارة المطلقة. وهي تربط خصائص الغاز الأربع.',
                'Per un gas ideale, pressione per volume è uguale alla quantità di gas per una costante per la temperatura assoluta. Collega le quattro proprietà di un gas.',
                'בגז אידיאלי, לחץ כפול נפח שווה לכמות הגז כפול קבוע כפול הטמפרטורה המוחלטת. החוק מקשר בין ארבע התכונות של גז.'),
            'symbols': [
                sym('P', 'pressure, in atm', 'pression, en atm', 'presión, en atm', 'الضغط، بوحدة atm', 'pressione, in atm', 'לחץ, ב־atm'),
                sym('V', 'volume, in L', 'volume, en L', 'volumen, en L', 'الحجم، باللتر', 'volume, in L', 'נפח, בליטרים'),
                sym('n', 'amount of gas, in mol', 'quantité de gaz, en mol', 'cantidad de gas, en mol', 'كمية الغاز، بالمول', 'quantità di gas, in mol', 'כמות הגז, במול'),
                sym('R', 'gas constant, 0.08206 L·atm/(mol·K)', 'constante des gaz, 0.08206 L·atm/(mol·K)', 'constante de los gases, 0.08206 L·atm/(mol·K)', 'ثابت الغاز، 0.08206 L·atm/(mol·K)', 'costante dei gas, 0.08206 L·atm/(mol·K)', 'קבוע הגזים, 0.08206 L·atm/(mol·K)'),
                sym('T', 'absolute temperature, in K (°C + 273.15)', 'température absolue, en K (°C + 273.15)', 'temperatura absoluta, en K (°C + 273.15)', 'درجة الحرارة المطلقة، بالكلفن (°C + 273.15)', 'temperatura assoluta, in K (°C + 273.15)', 'טמפרטורה מוחלטת, בקלווין (°C + 273.15)'),
            ],
            'example': ('4.1', ['Find the volume of 1.00 mol of an ideal gas at 25.0 °C and 1.00 atm. T = 25.0 + 273.15 = 298.2 K.', 'V = nRT / P = 1.00 × 0.08206 × 298.2 ÷ 1.00.'], 'V ≈ 24.5 L'),
            'sources': [('https://openstax.org/books/chemistry-2e/pages/9-2-relating-pressure-volume-amount-and-temperature-the-ideal-gas-law', 'OpenStax Chemistry 2e, 9.2 Relating Pressure, Volume, Amount, and Temperature: The Ideal Gas Law')],
        },
        {
            'id': 'chem-dilution', 'stick': 'M₁V₁ = M₂V₂', 'eq': 'M₁V₁ = M₂V₂',
            'title': T('Dilution equation', 'Équation de dilution', 'Ecuación de dilución', 'معادلة التخفيف', 'Equazione di diluizione', 'משוואת הדילול'),
            'meaning': T(
                'Adding solvent does not change the amount of dissolved substance. So molarity times volume is the same before and after diluting.',
                'Ajouter du solvant ne change pas la quantité de substance dissoute. La molarité multipliée par le volume reste donc la même avant et après la dilution.',
                'Añadir disolvente no cambia la cantidad de sustancia disuelta. Por eso la molaridad por el volumen es la misma antes y después de diluir.',
                'إضافة المذيب لا تغيّر كمية المادة المذابة. لذلك يبقى حاصل ضرب المولارية في الحجم نفسه قبل التخفيف وبعده.',
                'Aggiungere solvente non cambia la quantità di sostanza disciolta. Perciò molarità per volume resta uguale prima e dopo la diluizione.',
                'הוספת ממס לא משנה את כמות החומר המומס. לכן מולריות כפול נפח זהה לפני הדילול ואחריו.'),
            'symbols': [
                sym('M₁, V₁', 'molarity and volume of the stock (concentrated) solution', 'molarité et volume de la solution mère (concentrée)', 'molaridad y volumen de la solución madre (concentrada)', 'مولارية وحجم المحلول المركّز (الأصلي)', 'molarità e volume della soluzione madre (concentrata)', 'המולריות והנפח של התמיסה המרוכזת (המקורית)'),
                sym('M₂, V₂', 'molarity and volume of the diluted solution', 'molarité et volume de la solution diluée', 'molaridad y volumen de la solución diluida', 'مولارية وحجم المحلول المخفَّف', 'molarità e volume della soluzione diluita', 'המולריות והנפח של התמיסה המדוללת'),
            ],
            'example': ('2.3', ['Make 250.0 mL of 0.100 M NaOH from a 1.00 M stock solution.', 'V₁ = M₂V₂ / M₁ = (0.100 × 250.0) ÷ 1.00.'], 'V₁ = 25.0 mL of stock, diluted to 250.0 mL'),
            'sources': [('https://openstax.org/books/chemistry-2e/pages/3-3-molarity', 'OpenStax Chemistry 2e, 3.3 Molarity')],
        },
        {
            'id': 'chem-heat', 'stick': 'q = m c ΔT', 'eq': 'q = m c ΔT',
            'title': T('Heat and temperature change', 'Chaleur et variation de température', 'Calor y cambio de temperatura', 'الحرارة وتغيّر درجة الحرارة', 'Calore e variazione di temperatura', 'חום ושינוי טמפרטורה'),
            'meaning': T(
                'The heat needed to warm or cool a sample is its mass times its specific heat times its temperature change.',
                'La chaleur nécessaire pour réchauffer ou refroidir un échantillon est égale à sa masse multipliée par sa chaleur massique et par sa variation de température.',
                'El calor necesario para calentar o enfriar una muestra es su masa por su calor específico por su cambio de temperatura.',
                'الحرارة اللازمة لتسخين عينة أو تبريدها تساوي كتلتها مضروبة في حرارتها النوعية ثم في تغيّر درجة حرارتها.',
                'Il calore necessario per scaldare o raffreddare un campione è uguale alla sua massa per il suo calore specifico per la variazione di temperatura.',
                'החום הדרוש לחימום או לקירור דגימה שווה למסה שלה כפול החום הסגולי שלה כפול שינוי הטמפרטורה.'),
            'symbols': [
                sym('q', 'heat, in J (positive when absorbed)', 'chaleur, en J (positive si elle est absorbée)', 'calor, en J (positivo si se absorbe)', 'الحرارة، بالجول (موجبة عند الامتصاص)', 'calore, in J (positivo se assorbito)', 'חום, בג׳ול (חיובי כשהוא נקלט)'),
                sym('m', 'mass, in g', 'masse, en g', 'masa, en g', 'الكتلة، بالغرام', 'massa, in g', 'מסה, בגרמים'),
                sym('c', 'specific heat, in J/(g·°C); 4.184 for water', 'chaleur massique, en J/(g·°C) ; 4.184 pour l’eau', 'calor específico, en J/(g·°C); 4.184 para el agua', 'الحرارة النوعية، بوحدة J/(g·°C)؛ وللماء 4.184', 'calore specifico, in J/(g·°C); 4.184 per l’acqua', 'חום סגולי, ב־J/(g·°C); למים 4.184'),
                sym('ΔT', 'temperature change, in °C (final − initial)', 'variation de température, en °C (finale − initiale)', 'cambio de temperatura, en °C (final − inicial)', 'تغيّر درجة الحرارة، بالدرجة المئوية (النهائية − الابتدائية)', 'variazione di temperatura, in °C (finale − iniziale)', 'שינוי הטמפרטורה, ב־°C (סופית − התחלתית)'),
            ],
            'example': ('5.1', ['Warm 250.0 g of water from 20.0 °C to 100.0 °C. ΔT = 100.0 − 20.0 = 80.0 °C.', 'q = 250.0 × 4.184 × 80.0 = 83,680 J.'], 'q ≈ 83.7 kJ'),
            'sources': [('https://openstax.org/books/chemistry-2e/pages/5-2-calorimetry', 'OpenStax Chemistry 2e, 5.2 Calorimetry')],
        },
        {
            'id': 'chem-gibbs', 'stick': 'ΔG = ΔH − TΔS', 'eq': 'ΔG = ΔH − TΔS',
            'title': T('Gibbs free energy', 'Énergie libre de Gibbs', 'Energía libre de Gibbs', 'طاقة غيبس الحرة', 'Energia libera di Gibbs', 'אנרגיית גיבס החופשית'),
            'meaning': T(
                'A reaction is spontaneous when ΔG is negative. The equation balances the heat change ΔH against the entropy change, scaled by temperature.',
                'Une réaction est spontanée quand ΔG est négatif. L’équation oppose la variation de chaleur ΔH à la variation d’entropie, pondérée par la température.',
                'Una reacción es espontánea cuando ΔG es negativo. La ecuación equilibra el cambio de calor ΔH con el cambio de entropía, ponderado por la temperatura.',
                'يكون التفاعل تلقائيًا عندما تكون ΔG سالبة. وتوازن المعادلة بين تغيّر الحرارة ΔH وتغيّر الإنتروبيا مضروبًا في درجة الحرارة.',
                'Una reazione è spontanea quando ΔG è negativa. L’equazione bilancia la variazione di calore ΔH con la variazione di entropia, pesata dalla temperatura.',
                'תגובה ספונטנית כש־ΔG שלילי. המשוואה מאזנת בין שינוי החום ΔH לשינוי באנטרופיה, מוכפל בטמפרטורה.'),
            'symbols': [
                sym('ΔG', 'change in free energy, in kJ', 'variation d’énergie libre, en kJ', 'cambio de energía libre, en kJ', 'التغيّر في الطاقة الحرة، بالكيلوجول', 'variazione di energia libera, in kJ', 'שינוי באנרגיה החופשית, בקילוג׳ול'),
                sym('ΔH', 'change in enthalpy (heat at constant pressure), in kJ', 'variation d’enthalpie (chaleur à pression constante), en kJ', 'cambio de entalpía (calor a presión constante), en kJ', 'التغيّر في الإنثالبي (الحرارة عند ضغط ثابت)، بالكيلوجول', 'variazione di entalpia (calore a pressione costante), in kJ', 'שינוי באנתלפיה (חום בלחץ קבוע), בקילוג׳ול'),
                sym('T', 'absolute temperature, in K', 'température absolue, en K', 'temperatura absoluta, en K', 'درجة الحرارة المطلقة، بالكلفن', 'temperatura assoluta, in K', 'טמפרטורה מוחלטת, בקלווין'),
                sym('ΔS', 'change in entropy, in kJ/K (convert J/K to kJ/K)', 'variation d’entropie, en kJ/K (convertir J/K en kJ/K)', 'cambio de entropía, en kJ/K (convierte J/K a kJ/K)', 'التغيّر في الإنتروبيا، بوحدة kJ/K (حوّل J/K إلى kJ/K)', 'variazione di entropia, in kJ/K (converti J/K in kJ/K)', 'שינוי באנטרופיה, ב־kJ/K (המירו J/K ל־kJ/K)'),
            ],
            'example': ('5.4', ['A reaction has ΔH = +40.0 kJ and ΔS = +120 J/K = 0.120 kJ/K. At 298 K:', 'ΔG = 40.0 − 298 × 0.120 = 40.0 − 35.8 = +4.2 kJ.', 'Set ΔG = 0: T = ΔH / ΔS = 40.0 ÷ 0.120 = 333 K.'], 'ΔG = +4.2 kJ at 298 K (not spontaneous); spontaneous above about 333 K'),
            'sources': [('https://openstax.org/books/chemistry-2e/pages/16-4-free-energy', 'OpenStax Chemistry 2e, 16.4 Free Energy')],
        },
    ],
}


def _F(fid, stick, eq, title, meaning, symbols, example, sources):
    return {'id': fid, 'stick': stick, 'eq': eq, 'title': title, 'meaning': meaning, 'symbols': symbols, 'example': example, 'sources': sources}


def _openstax_book(slug, name, authors, year):
    def build(lang, lic_w, free_w):
        return book_line(lang, lic_w, free_w, f'https://openstax.org/details/books/{slug}', name, authors, year)
    return build


CREDIT_ORGS.update({'geogebra.org': 'GeoGebra', 'earth.nullschool.net': 'Cameron Beccario', 'usgs.gov': 'U.S. Geological Survey'})

# ---------------------------------------------------------------------------------------------
# Calculus II (MATH 111)
# ---------------------------------------------------------------------------------------------
COURSES['calc2'] = {
    'page': 'Calculus_II.html',
    'title': {
        'en': ('Integration and Series', 'CALCULUS II (MATH 111)'),
        'fr': ('Intégration et séries', 'ANALYSE II (MATH 111)'),
        'es': ('Integración y series', 'CÁLCULO II (MATH 111)'),
        'ar': ('التكامل والمتسلسلات', 'التفاضل والتكامل 2 (<bdi dir="ltr">MATH 111</bdi>)'),
        'it': ('Integrazione e serie', 'ANALISI II (MATH 111)'),
        'he': ('אינטגרלים וטורים', 'חשבון אינפיניטסימלי 2 (<bdi dir="ltr">MATH 111</bdi>)'),
    },
    'prereq': T(
        'Calculus I (limits, derivatives, the chain rule, basic integrals and substitution, the Fundamental Theorem); trigonometric identities; exponentials and logarithms.',
        'Analyse I (limites, dérivées, dérivation en chaîne, intégrales de base et changement de variable, théorème fondamental) ; identités trigonométriques ; exponentielles et logarithmes.',
        'Cálculo I (límites, derivadas, regla de la cadena, integrales básicas y sustitución, teorema fundamental); identidades trigonométricas; exponenciales y logaritmos.',
        'التفاضل والتكامل 1 (النهايات، والمشتقات، وقاعدة السلسلة، والتكاملات الأساسية والتعويض، والمبرهنة الأساسية)؛ المتطابقات المثلثية؛ والدوال الأسية واللوغاريتمية.',
        'Analisi I (limiti, derivate, regola della catena, integrali di base e sostituzione, teorema fondamentale); identità trigonometriche; esponenziali e logaritmi.',
        'חשבון אינפיניטסימלי 1 (גבולות, נגזרות, כלל השרשרת, אינטגרלים בסיסיים והצבה, המשפט היסודי); זהויות טריגונומטריות; פונקציות מעריכיות ולוגריתמים.'),
    'teachers': teachers_text(
        T('integral calculus, series and differential equations', 'en calcul intégral, séries et équations différentielles',
          'por el cálculo integral, las series y las ecuaciones diferenciales', 'في التكامل والمتسلسلات والمعادلات التفاضلية',
          'nel calcolo integrale, nelle serie e nelle equazioni differenziali', 'בחשבון אינטגרלי, בטורים ובמשוואות דיפרנציאליות'),
        T('7', '7', '7', 'السبع', '7', 'שבע')),
    'book': _openstax_book('calculus-volume-2', 'Calculus Volume 2', ['Gilbert Strang', 'Edwin “Jed” Herman'], 'Published 2016'),
    'tools': {'desmos.com': 'u1', '18-01sc': 'u1', '18-02sc': 'u7'},
    'name': T('Calculus II', 'Analyse II', 'Cálculo II', 'التفاضل والتكامل 2', 'Analisi II', 'חשבון אינפיניטסימלי 2'),
    'from_tpl': T('From Calculus II, Example {n}.', 'Tiré d’Analyse II, exemple {n}.', 'De Cálculo II, ejemplo {n}.',
                  'من مقرر التفاضل والتكامل 2، المثال {n}.', 'Da Analisi II, esempio {n}.', 'מתוך חשבון אינפיניטסימלי 2, דוגמה {n}.'),
    'formulas': [
        _F('calc2-parts', '∫ u dv = uv − ∫ v du', '∫ u dv = uv − ∫ v du',
           T('Integration by parts', 'Intégration par parties', 'Integración por partes', 'التكامل بالتجزئة', 'Integrazione per parti', 'אינטגרציה בחלקים'),
           T('Integration by parts turns a product that is hard to integrate into one that is easier. It undoes the product rule: pick u so it gets simpler when differentiated, and dv so it is easy to integrate.',
             'L’intégration par parties transforme un produit difficile à intégrer en un autre plus simple. Elle inverse la dérivée d’un produit : choisissez u qui se simplifie en dérivant, et dv facile à intégrer.',
             'La integración por partes convierte un producto difícil de integrar en otro más fácil. Deshace la regla del producto: elige u que se simplifique al derivar y dv fácil de integrar.',
             'يحوّل التكامل بالتجزئة حاصل ضرب يصعب تكامله إلى حاصل أسهل. وهو يعكس قاعدة الضرب: اختر u بحيث يبسُط عند الاشتقاق، وdv بحيث يسهل تكامله.',
             'L’integrazione per parti trasforma un prodotto difficile da integrare in uno più semplice. Inverte la regola del prodotto: scegliete u che si semplifica derivando e dv facile da integrare.',
             'אינטגרציה בחלקים הופכת מכפלה שקשה לבצע לה אינטגרל לכזו שקל יותר. היא הופכת את כלל המכפלה: בחרו u שמתפשט בגזירה ו־dv שקל לבצע לו אינטגרל.'),
           [sym('u', 'the part you differentiate (it gets simpler)', 'la partie que l’on dérive (elle se simplifie)', 'la parte que se deriva (se simplifica)', 'الجزء الذي نشتقه (فيبسُط)', 'la parte che si deriva (si semplifica)', 'החלק שגוזרים (הוא מתפשט)'),
            sym('dv', 'the part you integrate', 'la partie que l’on intègre', 'la parte que se integra', 'الجزء الذي نكامله', 'la parte che si integra', 'החלק שמבצעים לו אינטגרל'),
            sym('du, v', 'the derivative of u, and an antiderivative of dv', 'la dérivée de u et une primitive de dv', 'la derivada de u y una antiderivada de dv', 'مشتقة u ودالة أصلية للدالة dv', 'la derivata di u e una primitiva di dv', 'הנגזרת של u ופונקציה קדומה של dv')],
           ('1.1', ['Find ∫₀¹ x eˣ dx. Let u = x and dv = eˣ dx, so du = dx and v = eˣ.', '∫ x eˣ dx = x eˣ − ∫ eˣ dx = (x − 1)eˣ.', 'From 0 to 1: 0 − (−1) = 1.'], 'The integral is 1'),
           [('https://openstax.org/books/calculus-volume-2/pages/3-1-integration-by-parts', 'OpenStax Calculus Volume 2, 3.1 Integration by Parts')]),
        _F('calc2-disk', 'V = π ∫ₐᵇ [f(x)]² dx', 'V = π ∫ₐᵇ [f(x)]² dx',
           T('Volume by disks', 'Volume par disques', 'Volumen por discos', 'الحجم بطريقة الأقراص', 'Volume per dischi', 'נפח בשיטת הדיסקות'),
           T('Slice a solid of revolution into thin disks. Each disk has area π times the radius squared, so adding up the slices gives the volume.',
             'On découpe un solide de révolution en disques minces. Chaque disque a pour aire π fois le rayon au carré ; additionner les tranches donne le volume.',
             'Se corta un sólido de revolución en discos delgados. Cada disco tiene área π por el radio al cuadrado; sumar las rebanadas da el volumen.',
             'نقطّع المجسم الدوراني إلى أقراص رقيقة. مساحة كل قرص π مضروبة في مربع نصف القطر، وجمع الشرائح يعطي الحجم.',
             'Si taglia un solido di rotazione in dischi sottili. Ogni disco ha area π per il raggio al quadrato; sommando le fette si ottiene il volume.',
             'חותכים גוף סיבוב לדיסקות דקות. שטח כל דיסקה הוא π כפול הרדיוס בריבוע, וסכום הפרוסות נותן את הנפח.'),
           [sym('f(x)', 'the radius of the disk at x (the height of the curve)', 'le rayon du disque en x (hauteur de la courbe)', 'el radio del disco en x (altura de la curva)', 'نصف قطر القرص عند x (ارتفاع المنحنى)', 'il raggio del disco in x (altezza della curva)', 'רדיוס הדיסקה ב־x (גובה העקום)'),
            sym('a, b', 'where the region starts and ends along the axis', 'début et fin de la région le long de l’axe', 'dónde empieza y termina la región sobre el eje', 'بداية المنطقة ونهايتها على المحور', 'dove la regione inizia e finisce lungo l’asse', 'היכן האזור מתחיל ונגמר לאורך הציר'),
            sym('dx', 'the thickness of one slice', 'l’épaisseur d’une tranche', 'el grosor de una rebanada', 'سُمك شريحة واحدة', 'lo spessore di una fetta', 'עובי פרוסה אחת')],
           ('2.1', ['The region under y = √x, 0 ≤ x ≤ 4, is spun about the x-axis. The disk radius is √x.', 'V = ∫₀⁴ π x dx = π [x²/2]₀⁴ = 8π.'], 'V = 8π ≈ 25.1 cubic units'),
           [('https://openstax.org/books/calculus-volume-2/pages/2-2-determining-volumes-by-slicing', 'OpenStax Calculus Volume 2, 2.2 Determining Volumes by Slicing')]),
        _F('calc2-geometric', 'Σ a rⁿ = a / (1 − r)', 'Σₙ₌₀^∞ a rⁿ = a / (1 − r),   |r| < 1',
           T('Geometric series', 'Série géométrique', 'Serie geométrica', 'المتسلسلة الهندسية', 'Serie geometrica', 'טור הנדסי'),
           T('A geometric series adds terms that each shrink by the same ratio. If the ratio is between −1 and 1, the sum settles at the first term divided by one minus the ratio.',
             'Une série géométrique additionne des termes qui diminuent chacun du même rapport. Si la raison est comprise entre −1 et 1, la somme se stabilise au premier terme divisé par un moins la raison.',
             'Una serie geométrica suma términos que se reducen con la misma razón. Si la razón está entre −1 y 1, la suma se estabiliza en el primer término dividido por uno menos la razón.',
             'المتسلسلة الهندسية تجمع حدودًا يتقلص كل منها بالنسبة نفسها. وإذا كانت النسبة بين −1 و1 استقر المجموع عند الحد الأول مقسومًا على واحد ناقص النسبة.',
             'Una serie geometrica somma termini che si riducono tutti dello stesso rapporto. Se il rapporto è tra −1 e 1, la somma si stabilizza al primo termine diviso per uno meno il rapporto.',
             'טור הנדסי מחבר איברים שכל אחד קטן מקודמו באותו יחס. אם היחס נמצא בין −1 ל־1, הסכום מתייצב על האיבר הראשון חלקי אחד פחות היחס.'),
           [sym('a', 'the first term', 'le premier terme', 'el primer término', 'الحد الأول', 'il primo termine', 'האיבר הראשון'),
            sym('r', 'the ratio between one term and the next', 'le rapport entre un terme et le suivant', 'la razón entre un término y el siguiente', 'النسبة بين حد والحد التالي', 'il rapporto tra un termine e il successivo', 'היחס בין איבר לבא אחריו'),
            sym('|r| < 1', 'needed for the sum to exist (the series converges)', 'condition pour que la somme existe (la série converge)', 'condición para que exista la suma (la serie converge)', 'شرط وجود المجموع (تتقارب المتسلسلة)', 'condizione perché la somma esista (la serie converge)', 'תנאי לקיום הסכום (הטור מתכנס)')],
           ('5.2', ['Each year a lake loses 10% of a stored pollutant, and 5 tonnes are added.', 'After many years the amount is 5 + 5(0.9) + 5(0.9)² + …, a geometric series with a = 5 and r = 0.9.', 'Sum = 5 / (1 − 0.9).'], 'Sum = 50 tonnes'),
           [('https://openstax.org/books/calculus-volume-2/pages/5-2-infinite-series', 'OpenStax Calculus Volume 2, 5.2 Infinite Series')]),
        _F('calc2-maclaurin', 'eˣ = 1 + x + x²/2! + x³/3! + …', 'eˣ = Σₙ₌₀^∞ xⁿ / n! = 1 + x + x²/2! + x³/3! + …',
           T('Maclaurin series for eˣ', 'Série de Maclaurin de eˣ', 'Serie de Maclaurin de eˣ', 'متسلسلة ماكلورين للدالة eˣ', 'Serie di Maclaurin di eˣ', 'טור מקלורן של eˣ'),
           T('The exponential function can be written as an endless sum of powers of x. Using only the first few terms gives a good estimate when x is small.',
             'La fonction exponentielle s’écrit comme une somme infinie de puissances de x. Les premiers termes suffisent à donner une bonne estimation quand x est petit.',
             'La función exponencial se escribe como una suma infinita de potencias de x. Los primeros términos dan una buena estimación cuando x es pequeño.',
             'يمكن كتابة الدالة الأسية كمجموع لا نهائي من قوى x. واستخدام الحدود الأولى فقط يعطي تقديرًا جيدًا عندما تكون x صغيرة.',
             'La funzione esponenziale si scrive come somma infinita di potenze di x. I primi termini bastano per una buona stima quando x è piccolo.',
             'את פונקציית האקספוננט אפשר לכתוב כסכום אינסופי של חזקות של x. הסכום של האיברים הראשונים בלבד נותן הערכה טובה כש־x קטן.'),
           [sym('x', 'the input (small values converge fastest)', 'la valeur d’entrée (les petites valeurs convergent le plus vite)', 'el valor de entrada (los valores pequeños convergen más rápido)', 'قيمة الدخل (القيم الصغيرة تتقارب أسرع)', 'il valore in ingresso (i valori piccoli convergono più in fretta)', 'ערך הקלט (ערכים קטנים מתכנסים מהר יותר)'),
            sym('n!', 'n factorial, 1 × 2 × 3 × … × n', 'n factorielle, 1 × 2 × 3 × … × n', 'n factorial, 1 × 2 × 3 × … × n', 'مضروب n، أي 1 × 2 × 3 × … × n', 'n fattoriale, 1 × 2 × 3 × … × n', 'n עצרת, 1 × 2 × 3 × … × n'),
            sym('xⁿ / n!', 'the nth term', 'le n-ième terme', 'el n-ésimo término', 'الحد ذو الرتبة n', 'l’n-esimo termine', 'האיבר ה־n')],
           ('6.1', ['Estimate e^0.1 with the first four terms.', '1 + 0.1 + 0.1²/2 + 0.1³/6 = 1 + 0.1 + 0.005 + 0.000167.'], 'e^0.1 ≈ 1.105167 (true value 1.105171)'),
           [('https://openstax.org/books/calculus-volume-2/pages/6-3-taylor-and-maclaurin-series', 'OpenStax Calculus Volume 2, 6.3 Taylor and Maclaurin Series')]),
    ],
}

# ---------------------------------------------------------------------------------------------
# Calculus III (MATH 210)
# ---------------------------------------------------------------------------------------------
COURSES['calc3'] = {
    'page': 'Calculus_III.html',
    'title': {
        'en': ('Multivariable', 'CALCULUS III (MATH 210)'),
        'fr': ('Plusieurs variables', 'ANALYSE III (MATH 210)'),
        'es': ('De varias variables', 'CÁLCULO III (MATH 210)'),
        'ar': ('متعدد المتغيرات', 'التفاضل والتكامل 3 (<bdi dir="ltr">MATH 210</bdi>)'),
        'it': ('A più variabili', 'ANALISI III (MATH 210)'),
        'he': ('מרובה משתנים', 'חשבון אינפיניטסימלי 3 (<bdi dir="ltr">MATH 210</bdi>)'),
    },
    'prereq': T(
        'Calculus I and II (derivatives, integrals, substitution and integration by parts, parametric and polar curves); basic trigonometry; the equation of a circle and a sphere.',
        'Analyse I et II (dérivées, intégrales, changement de variable et intégration par parties, courbes paramétrées et polaires) ; trigonométrie de base ; équation d’un cercle et d’une sphère.',
        'Cálculo I y II (derivadas, integrales, sustitución e integración por partes, curvas paramétricas y polares); trigonometría básica; ecuación de una circunferencia y de una esfera.',
        'التفاضل والتكامل 1 و2 (المشتقات، والتكاملات، والتعويض والتكامل بالتجزئة، والمنحنيات الوسيطية والقطبية)؛ حساب المثلثات الأساسي؛ ومعادلة الدائرة والكرة.',
        'Analisi I e II (derivate, integrali, sostituzione e integrazione per parti, curve parametriche e polari); trigonometria di base; equazione di una circonferenza e di una sfera.',
        'חשבון אינפיניטסימלי 1 ו־2 (נגזרות, אינטגרלים, הצבה ואינטגרציה בחלקים, עקומות פרמטריות וקוטביות); טריגונומטריה בסיסית; משוואת מעגל וספירה.'),
    'teachers': teachers_text(
        T('multivariable calculus', 'en analyse à plusieurs variables', 'por el cálculo de varias variables',
          'في حساب التفاضل والتكامل متعدد المتغيرات', 'nell’analisi a più variabili', 'בחשבון אינפיניטסימלי מרובה משתנים'),
        T('8', '8', '8', 'الثماني', '8', 'שמונה')),
    'book': _openstax_book('calculus-volume-3', 'Calculus Volume 3', ['Gilbert Strang', 'Edwin “Jed” Herman'], 'Published 2016'),
    'tools': {'desmos.com/3d': 'u3', 'geogebra.org/3d': 'u3', 'vector-addition': 'u1', '18-02sc': 'u4', 'nullschool': 'u7', '3d-elevation-program': 'u4'},
    'name': T('Calculus III', 'Analyse III', 'Cálculo III', 'التفاضل والتكامل 3', 'Analisi III', 'חשבון אינפיניטסימלי 3'),
    'from_tpl': T('From Calculus III, Example {n}.', 'Tiré d’Analyse III, exemple {n}.', 'De Cálculo III, ejemplo {n}.',
                  'من مقرر التفاضل والتكامل 3، المثال {n}.', 'Da Analisi III, esempio {n}.', 'מתוך חשבון אינפיניטסימלי 3, דוגמה {n}.'),
    'formulas': [
        _F('calc3-dot', 'a · b = |a||b| cos θ', 'a · b = |a| |b| cos θ',
           T('Dot product and angle', 'Produit scalaire et angle', 'Producto escalar y ángulo', 'الضرب القياسي والزاوية', 'Prodotto scalare e angolo', 'מכפלה סקלרית וזווית'),
           T('The dot product multiplies the parts of two vectors that point the same way. It equals the product of their lengths times the cosine of the angle between them, so it finds angles and projections.',
             'Le produit scalaire multiplie les parties de deux vecteurs qui vont dans le même sens. Il vaut le produit de leurs longueurs par le cosinus de l’angle entre eux ; il donne donc angles et projections.',
             'El producto escalar multiplica las partes de dos vectores que apuntan en el mismo sentido. Es igual al producto de sus longitudes por el coseno del ángulo entre ellos, así que sirve para hallar ángulos y proyecciones.',
             'يضرب الضرب القياسي الأجزاء المتجهة في الاتجاه نفسه من متجهين. وهو يساوي حاصل ضرب طوليهما في جيب تمام الزاوية بينهما، فيُستخدم لإيجاد الزوايا والمساقط.',
             'Il prodotto scalare moltiplica le parti di due vettori che vanno nello stesso verso. È uguale al prodotto delle lunghezze per il coseno dell’angolo tra loro, quindi serve a trovare angoli e proiezioni.',
             'המכפלה הסקלרית מכפילה את החלקים של שני וקטורים שפונים לאותו כיוון. היא שווה למכפלת האורכים כפול הקוסינוס של הזווית ביניהם, ולכן היא מוצאת זוויות והטלות.'),
           [sym('a · b', 'the dot product (a single number)', 'le produit scalaire (un seul nombre)', 'el producto escalar (un solo número)', 'الضرب القياسي (عدد واحد)', 'il prodotto scalare (un solo numero)', 'המכפלה הסקלרית (מספר אחד)'),
            sym('|a|, |b|', 'the lengths of the vectors', 'les longueurs des vecteurs', 'las longitudes de los vectores', 'طولا المتجهين', 'le lunghezze dei vettori', 'אורכי הווקטורים'),
            sym('θ', 'the angle between the vectors', 'l’angle entre les vecteurs', 'el ángulo entre los vectores', 'الزاوية بين المتجهين', 'l’angolo tra i vettori', 'הזווית בין הווקטורים')],
           ('1.1', ['a = ⟨1, 2, 2⟩ and b = ⟨2, −1, 2⟩. |a| = √(1 + 4 + 4) = 3 and |b| = 3.', 'a · b = 2 − 2 + 4 = 4.', 'cos θ = 4 / (3 × 3) = 4/9.'], 'θ = arccos(0.444) ≈ 63.6°'),
           [('https://openstax.org/books/calculus-volume-3/pages/2-3-the-dot-product', 'OpenStax Calculus Volume 3, 2.3 The Dot Product')]),
        _F('calc3-gradient', '∇f = ⟨∂f/∂x, ∂f/∂y⟩', '∇f = ⟨∂f/∂x, ∂f/∂y⟩',
           T('Gradient', 'Gradient', 'Gradiente', 'التدرج', 'Gradiente', 'גרדיאנט'),
           T('The gradient points in the direction where a function rises fastest, and its length is that fastest rate of change. On a hill it points straight uphill.',
             'Le gradient pointe dans la direction où la fonction croît le plus vite, et sa longueur est ce taux maximal. Sur une colline, il pointe droit vers le haut de la pente.',
             'El gradiente apunta en la dirección en que la función crece más rápido, y su longitud es esa razón máxima de cambio. En una colina apunta cuesta arriba.',
             'يشير التدرج إلى الاتجاه الذي تزداد فيه الدالة أسرع ما يمكن، وطوله هو أكبر معدل تغيّر. وعلى تل يشير إلى أعلى المنحدر مباشرة.',
             'Il gradiente punta nella direzione in cui la funzione cresce più in fretta, e la sua lunghezza è quel tasso massimo. Su una collina punta dritto in salita.',
             'הגרדיאנט מצביע בכיוון שבו הפונקציה עולה הכי מהר, ואורכו הוא קצב השינוי המרבי. על גבעה הוא מצביע ישר במעלה.'),
           [sym('∇f', 'the gradient vector of f', 'le vecteur gradient de f', 'el vector gradiente de f', 'متجه تدرج الدالة f', 'il vettore gradiente di f', 'וקטור הגרדיאנט של f'),
            sym('∂f/∂x', 'the partial derivative: how f changes as only x changes', 'la dérivée partielle : variation de f quand seul x change', 'la derivada parcial: cómo cambia f cuando solo cambia x', 'المشتقة الجزئية: كيف تتغير f عندما تتغير x وحدها', 'la derivata parziale: come cambia f quando cambia solo x', 'הנגזרת החלקית: איך f משתנה כש־x בלבד משתנה'),
            sym('|∇f|', 'the steepest rate of change', 'le taux de variation maximal', 'la razón de cambio máxima', 'أكبر معدل تغيّر', 'il tasso di variazione massimo', 'קצב השינוי המרבי')],
           ('4.1', ['A hill has height h(x, y) = 500 − 0.01x² − 0.02y² (meters). At (100, 50): ∇h = ⟨−0.02x, −0.04y⟩ = ⟨−2, −2⟩.', '|∇h| = √(4 + 4) = 2√2.'], '|∇h| ≈ 2.83 m per m (the steepest slope)'),
           [('https://openstax.org/books/calculus-volume-3/pages/4-6-directional-derivatives-and-the-gradient', 'OpenStax Calculus Volume 3, 4.6 Directional Derivatives and the Gradient')]),
        _F('calc3-fubini', '∬ f dA = ∫∫ f dy dx', '∬_R f(x, y) dA = ∫ₐᵇ ∫_c^d f(x, y) dy dx',
           T('Double integral over a rectangle', 'Intégrale double sur un rectangle', 'Integral doble sobre un rectángulo', 'التكامل الثنائي على مستطيل', 'Integrale doppio su un rettangolo', 'אינטגרל כפול על מלבן'),
           T('A double integral adds up f over a flat region, like the volume under a surface. Over a rectangle you can do it as two ordinary integrals, one after the other.',
             'Une intégrale double additionne f sur une région plane, comme le volume sous une surface. Sur un rectangle, on la calcule comme deux intégrales ordinaires, l’une après l’autre.',
             'Una integral doble suma f sobre una región plana, como el volumen bajo una superficie. Sobre un rectángulo se calcula como dos integrales ordinarias, una tras otra.',
             'يجمع التكامل الثنائي قيم f على منطقة مستوية، مثل الحجم تحت سطح. وعلى مستطيل يمكن إجراؤه كتكاملين عاديين يتبع أحدهما الآخر.',
             'Un integrale doppio somma f su una regione piana, come il volume sotto una superficie. Su un rettangolo si calcola come due integrali ordinari, uno dopo l’altro.',
             'אינטגרל כפול מסכם את f על אזור שטוח, כמו נפח מתחת למשטח. על מלבן אפשר לחשב אותו כשני אינטגרלים רגילים, זה אחר זה.'),
           [sym('R', 'the rectangle [a, b] × [c, d]', 'le rectangle [a, b] × [c, d]', 'el rectángulo [a, b] × [c, d]', 'المستطيل [a, b] × [c, d]', 'il rettangolo [a, b] × [c, d]', 'המלבן [a, b] × [c, d]'),
            sym('dA', 'a small piece of area, dx dy', 'un petit élément d’aire, dx dy', 'un pequeño elemento de área, dx dy', 'قطعة صغيرة من المساحة، dx dy', 'un piccolo elemento di area, dx dy', 'חתיכת שטח קטנה, dx dy'),
            sym('f(x, y)', 'the height of the surface (or the density) at each point', 'la hauteur de la surface (ou la densité) en chaque point', 'la altura de la superficie (o la densidad) en cada punto', 'ارتفاع السطح (أو الكثافة) عند كل نقطة', 'l’altezza della superficie (o la densità) in ogni punto', 'גובה המשטח (או הצפיפות) בכל נקודה')],
           ('5.1', ['Evaluate ∬ xy dA over R = [0, 2] × [0, 3].', '∫₀² x dx = 2 and ∫₀³ y dy = 4.5, and the integral separates.', '2 × 4.5 = 9.'], 'The integral is 9'),
           [('https://openstax.org/books/calculus-volume-3/pages/5-1-double-integrals-over-rectangular-regions', 'OpenStax Calculus Volume 3, 5.1 Double Integrals over Rectangular Regions')]),
        _F('calc3-green', '∮ P dx + Q dy = ∬ (∂Q/∂x − ∂P/∂y) dA', '∮_C P dx + Q dy = ∬_D (∂Q/∂x − ∂P/∂y) dA',
           T('Green’s theorem', 'Théorème de Green', 'Teorema de Green', 'مبرهنة غرين', 'Teorema di Green', 'משפט גרין'),
           T('Green’s theorem links the circulation around a closed curve to the “spin” of the field inside it. A hard line integral can become an easier double integral, or the other way round.',
             'Le théorème de Green relie la circulation le long d’une courbe fermée à la « rotation » du champ à l’intérieur. Une intégrale curviligne difficile peut devenir une intégrale double plus simple, et inversement.',
             'El teorema de Green relaciona la circulación alrededor de una curva cerrada con el «giro» del campo en su interior. Una integral de línea difícil puede volverse una integral doble más fácil, o al revés.',
             'تربط مبرهنة غرين الدوران حول منحنى مغلق بـ«دوران» الحقل في داخله. وقد يتحول تكامل خطي صعب إلى تكامل ثنائي أسهل، أو العكس.',
             'Il teorema di Green collega la circolazione lungo una curva chiusa alla «rotazione» del campo al suo interno. Un integrale di linea difficile può diventare un integrale doppio più semplice, o viceversa.',
             'משפט גרין קושר בין הסירקולציה סביב עקום סגור ל«סיבוב» של השדה בתוכו. אינטגרל קווי קשה יכול להפוך לאינטגרל כפול קל יותר, או להפך.'),
           [sym('C', 'a closed curve, traveled counterclockwise', 'une courbe fermée, parcourue dans le sens antihoraire', 'una curva cerrada, recorrida en sentido antihorario', 'منحنى مغلق يُقطع عكس اتجاه عقارب الساعة', 'una curva chiusa, percorsa in senso antiorario', 'עקום סגור, הנסרק נגד כיוון השעון'),
            sym('D', 'the region inside C', 'la région à l’intérieur de C', 'la región dentro de C', 'المنطقة داخل C', 'la regione dentro C', 'האזור שבתוך C'),
            sym('P, Q', 'the components of the field F = ⟨P, Q⟩', 'les composantes du champ F = ⟨P, Q⟩', 'las componentes del campo F = ⟨P, Q⟩', 'مركبتا الحقل F = ⟨P, Q⟩', 'le componenti del campo F = ⟨P, Q⟩', 'רכיבי השדה F = ⟨P, Q⟩'),
            sym('∂Q/∂x − ∂P/∂y', 'the spin of the field at each point', 'la rotation du champ en chaque point', 'el giro del campo en cada punto', 'دوران الحقل عند كل نقطة', 'la rotazione del campo in ogni punto', 'הסיבוב של השדה בכל נקודה')],
           ('7.2', ['F = ⟨−y, x⟩ around the unit circle. Here P = −y and Q = x.', '∂Q/∂x − ∂P/∂y = 1 − (−1) = 2.', '∬ 2 dA = 2 × (area of the unit disk) = 2 × π.'], 'Circulation = 2π (the same as the direct line integral)'),
           [('https://openstax.org/books/calculus-volume-3/pages/6-4-greens-theorem', 'OpenStax Calculus Volume 3, 6.4 Green’s Theorem')]),
    ],
}

# ---------------------------------------------------------------------------------------------
# Engineering Graphics & CAD (ENGR 120)
# ---------------------------------------------------------------------------------------------
CREDIT_ORGS.update({'asme.org': 'ASME', 'iso.org': 'International Organization for Standardization (ISO)', 'epa.gov': 'U.S. Environmental Protection Agency (EPA)', 'energy.gov': 'U.S. Department of Energy', 'learn.onshape.com': 'Onshape', 'onshape.com': 'Onshape', 'freecad.org': 'FreeCAD', 'wiki.freecad.org': 'FreeCAD'})
_LI = lambda url, text: f'<a href="{url}" rel="noopener" lang="en"><bdi dir="ltr">{text}</bdi></a>'


def _cad_book(lang, lic_w, free_w):
    ocw = _LI('https://ocw.mit.edu/courses/2-007-design-and-manufacturing-i-spring-2009/', 'MIT OpenCourseWare 2.007: Design and Manufacturing I')
    ons = _LI('https://learn.onshape.com/', 'Onshape Learning Center')
    fc = _LI('https://wiki.freecad.org/Getting_started', 'FreeCAD wiki: Getting started')
    lead = T('Free courses and guides used throughout this course: ', 'Cours et guides gratuits utilisés tout au long du cours : ',
             'Cursos y guías gratuitos usados a lo largo del curso: ', 'دورات وأدلة مجانية تُستخدم في المقرر كله: ',
             'Corsi e guide gratuiti usati in tutto il corso: ', 'קורסים ומדריכים חינמיים שבהם משתמשים לאורך הקורס: ')[lang]
    return f'<p>{lead}{ocw}; {ons}; {fc}.</p>'


COURSES['cad101'] = {
    'page': 'Engineering_Graphics_CAD.html',
    'title': {
        'en': ('Engineering', 'GRAPHICS & CAD (ENGR 120)'),
        'fr': ('Dessin', 'TECHNIQUE ET CAO (ENGR 120)'),
        'es': ('Dibujo de', 'INGENIERÍA Y CAD (ENGR 120)'),
        'ar': ('الرسم', 'الهندسي وCAD (<bdi dir="ltr">ENGR 120</bdi>)'),
        'it': ('Disegno', 'TECNICO E CAD (ENGR 120)'),
        'he': ('גרפיקה', 'הנדסית ו-CAD (<bdi dir="ltr">ENGR 120</bdi>)'),
    },
    'prereq': T(
        'High-school geometry and trigonometry; comfort with a computer and mouse (a three-button mouse helps for 3D). No drawing talent is required.',
        'Géométrie et trigonométrie du lycée ; aisance avec un ordinateur et une souris (une souris à trois boutons aide en 3D). Aucun talent de dessinateur n’est requis.',
        'Geometría y trigonometría de secundaria; soltura con el ordenador y el ratón (un ratón de tres botones ayuda en 3D). No hace falta talento para dibujar.',
        'الهندسة وحساب المثلثات من المرحلة الثانوية؛ والإلمام بالحاسوب والفأرة (فأرة بثلاثة أزرار تفيد في الأبعاد الثلاثة). لا يلزم موهبة في الرسم.',
        'Geometria e trigonometria delle superiori; dimestichezza con computer e mouse (un mouse a tre pulsanti aiuta in 3D). Non serve talento per il disegno.',
        'גיאומטריה וטריגונומטריה של תיכון; נוחות עם מחשב ועכבר (עכבר עם שלושה כפתורים עוזר בתלת־ממד). אין צורך בכישרון ציור.'),
    'teachers': teachers_text(
        T('technical drawing, tolerancing and 3D modeling', 'en dessin technique, tolérancement et modélisation 3D',
          'por el dibujo técnico, el tolerancionado y el modelado 3D', 'في الرسم الهندسي والتفاوتات والنمذجة ثلاثية الأبعاد',
          'nel disegno tecnico, nelle tolleranze e nella modellazione 3D', 'בשרטוט הנדסי, בטולרנסים ובמידול תלת־ממדי'),
        T('9', '9', '9', 'التسع', '9', 'תשע')),
    'book': _cad_book,
    'book_lbl': T('Free sources', 'Sources libres', 'Fuentes gratuitas', 'مصادر مجانية', 'Fonti gratuite', 'מקורות חינמיים'),
    'tools': {'onshape.com/en/products/free': 'u6', 'learn.onshape.com': 'u6', 'freecad.org/': 'u6', 'ocw.mit.edu/courses/2-007': 'u1'},
    'name': T('Engineering Graphics & CAD', 'Dessin technique et CAO', 'Dibujo de ingeniería y CAD', 'الرسم الهندسي وCAD', 'Disegno tecnico e CAD', 'גרפיקה הנדסית ו-CAD'),
    'from_tpl': T('From Engineering Graphics & CAD, Example {n}.', 'Tiré de Dessin technique et CAO, exemple {n}.', 'De Dibujo de ingeniería y CAD, ejemplo {n}.',
                  'من مقرر الرسم الهندسي وCAD، المثال {n}.', 'Da Disegno tecnico e CAD, esempio {n}.', 'מתוך גרפיקה הנדסית ו-CAD, דוגמה {n}.'),
    'formulas': [
        _F('cad-fit', 'c = H − s', 'c_min = H_min − s_max,   c_max = H_max − s_min',
           T('Clearance of a hole-and-shaft fit', 'Jeu d’un ajustement arbre-alésage', 'Holgura de un ajuste eje-agujero', 'خلوص التوافق بين العمود والثقب', 'Gioco di un accoppiamento albero-foro', 'מרווח בהתאמה בין פיר לחור'),
           T('A fit says how a shaft sits in a hole. The smallest gap is the smallest hole minus the largest shaft; the largest gap is the largest hole minus the smallest shaft. A negative result means the parts overlap (an interference, or press, fit).',
             'Un ajustement décrit comment un arbre s’installe dans un alésage. Le jeu minimal est l’alésage minimal moins l’arbre maximal ; le jeu maximal est l’alésage maximal moins l’arbre minimal. Un résultat négatif signifie un serrage (ajustement serré).',
             'Un ajuste describe cómo encaja un eje en un agujero. La holgura mínima es el agujero mínimo menos el eje máximo; la máxima es el agujero máximo menos el eje mínimo. Un resultado negativo significa interferencia (ajuste a presión).',
             'يصف التوافق كيف يستقر العمود في الثقب. أصغر خلوص هو أصغر ثقب ناقص أكبر عمود، وأكبر خلوص هو أكبر ثقب ناقص أصغر عمود. والناتج السالب يعني تداخلًا (توافق ضغط).',
             'Un accoppiamento descrive come un albero sta in un foro. Il gioco minimo è il foro minimo meno l’albero massimo; il gioco massimo è il foro massimo meno l’albero minimo. Un risultato negativo indica interferenza (accoppiamento forzato).',
             'התאמה מתארת איך פיר יושב בחור. המרווח הקטן ביותר הוא החור הקטן ביותר פחות הפיר הגדול ביותר; המרווח הגדול ביותר הוא החור הגדול ביותר פחות הפיר הקטן ביותר. תוצאה שלילית פירושה חפיפה (התאמת לחץ).'),
           [sym('H_min, H_max', 'smallest and largest allowed hole size', 'dimensions minimale et maximale de l’alésage', 'tamaño mínimo y máximo permitido del agujero', 'أصغر وأكبر مقاس مسموح للثقب', 'dimensione minima e massima ammessa del foro', 'הגודל הקטן והגדול ביותר המותר לחור'),
            sym('s_min, s_max', 'smallest and largest allowed shaft size', 'dimensions minimale et maximale de l’arbre', 'tamaño mínimo y máximo permitido del eje', 'أصغر وأكبر مقاس مسموح للعمود', 'dimensione minima e massima ammessa dell’albero', 'הגודל הקטן והגדול ביותר המותר לפיר'),
            sym('c_min, c_max', 'the smallest and largest clearance', 'le jeu minimal et maximal', 'la holgura mínima y máxima', 'أصغر وأكبر خلوص', 'il gioco minimo e massimo', 'המרווח הקטן והגדול ביותר')],
           ('5.1', ['A Ø25 H7/g6 fit: hole 25.000–25.021 mm, shaft 24.980–24.993 mm.', 'c_min = 25.000 − 24.993 = 0.007 mm.', 'c_max = 25.021 − 24.980 = 0.041 mm.'], 'Clearance 0.007–0.041 mm: a precise sliding fit'),
           [('https://www.iso.org/standard/45975.html', 'ISO 286-1: ISO code system for tolerances on linear sizes, basis of tolerances, deviations and fits')]),
        _F('cad-position', 'Ø = 2√(Δx² + Δy²)', 'Ø_pos = 2 √(Δx² + Δy²)',
           T('Position error of a hole', 'Erreur de position d’un trou', 'Error de posición de un agujero', 'خطأ موضع الثقب', 'Errore di posizione di un foro', 'שגיאת מיקום של חור'),
           T('A position tolerance is a circle: the hole’s axis must land inside it. Measure how far the axis is off in x and in y; twice the distance from the true spot is the diameter of the circle that would just contain it.',
             'Une tolérance de position est un cercle : l’axe du trou doit y tomber. On mesure l’écart de l’axe en x et en y ; deux fois sa distance au point théorique est le diamètre du cercle qui le contiendrait juste.',
             'Una tolerancia de posición es un círculo: el eje del agujero debe caer dentro. Se mide cuánto se desvía el eje en x y en y; el doble de su distancia al punto teórico es el diámetro del círculo que lo contendría justo.',
             'تفاوت الموضع دائرة: يجب أن يقع محور الثقب داخلها. نقيس انحراف المحور في x وفي y، وضعف بعده عن الموضع النظري هو قطر الدائرة التي تحتويه تمامًا.',
             'Una tolleranza di posizione è un cerchio: l’asse del foro deve cadervi dentro. Si misura di quanto l’asse è fuori in x e in y; il doppio della distanza dal punto teorico è il diametro del cerchio che lo conterrebbe appena.',
             'טולרנס מיקום הוא עיגול: ציר החור חייב ליפול בתוכו. מודדים כמה הציר סוטה ב־x וב־y; כפול המרחק מהנקודה התאורטית הוא קוטר העיגול שיכיל אותו בדיוק.'),
           [sym('Δx, Δy', 'measured offsets from the true position', 'écarts mesurés par rapport à la position théorique', 'desviaciones medidas respecto a la posición teórica', 'الانحرافات المقيسة عن الموضع النظري', 'scostamenti misurati dalla posizione teorica', 'הסטיות הנמדדות מהמיקום התאורטי'),
            sym('Ø_pos', 'the position error, as a diameter (compare it with the tolerance)', 'l’erreur de position, en diamètre (à comparer à la tolérance)', 'el error de posición, como diámetro (compárelo con la tolerancia)', 'خطأ الموضع على شكل قطر (قارنه بالتفاوت)', 'l’errore di posizione, come diametro (da confrontare con la tolleranza)', 'שגיאת המיקום כקוטר (משווים לטולרנס)')],
           ('4.1', ['A hole should be at (50, 30) mm. It measures (50.03, 29.98) mm. The position tolerance is Ø0.1.', 'Δx = 0.03 and Δy = 0.02.', 'Ø = 2√(0.0009 + 0.0004) = 0.072.'], 'Ø0.072 ≤ Ø0.1: the hole passes'),
           [('https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing', 'ASME Y14.5: Dimensioning and Tolerancing')]),
        _F('cad-fuel', 'fuel saved ≈ 6–8% of fuel used', 'fuel saved ≈ (6% to 8%) × yearly fuel use,   for a car 10% lighter',
           T('Fuel saved by a lighter car', 'Carburant économisé par une voiture plus légère', 'Combustible ahorrado por un coche más ligero', 'الوقود الموفَّر في سيارة أخف', 'Carburante risparmiato da un’auto più leggera', 'דלק שנחסך ברכב קל יותר'),
           T('Lightweighting is a design choice that CAD makes visible: remove material where it does no work. The U.S. Department of Energy reports that a 10% lighter vehicle improves fuel economy by about 6–8%. Apply that range to the fuel the car uses in a year.',
             'L’allègement est un choix de conception que la CAO rend visible : retirer la matière là où elle ne travaille pas. Le Département de l’Énergie des États-Unis indique qu’un véhicule 10 % plus léger améliore l’économie de carburant d’environ 6 à 8 %. On applique cette plage au carburant consommé en un an.',
             'El aligeramiento es una decisión de diseño que el CAD hace visible: quitar material donde no trabaja. El Departamento de Energía de EE. UU. indica que un vehículo 10 % más ligero mejora la economía de combustible en torno a un 6–8 %. Se aplica ese intervalo al combustible que el coche gasta en un año.',
             'التخفيف من الوزن قرار تصميمي يجعله CAD مرئيًا: أزل المادة حيث لا تعمل. تفيد وزارة الطاقة الأمريكية بأن مركبة أخف بنسبة 10٪ تحسّن اقتصاد الوقود بنحو 6–8٪. نطبّق هذا المدى على الوقود الذي تستهلكه السيارة في السنة.',
             'L’alleggerimento è una scelta progettuale che il CAD rende visibile: togliere materiale dove non lavora. Il Dipartimento dell’Energia degli Stati Uniti indica che un veicolo più leggero del 10% migliora il consumo di circa il 6–8%. Si applica questo intervallo al carburante usato in un anno.',
             'הקלת משקל היא החלטת תכנון שה־CAD הופך לגלויה: מסירים חומר במקום שבו הוא לא עובד. משרד האנרגיה האמריקאי מדווח שרכב קל ב־10% משפר את יעילות הדלק בכ־6–8%. מחילים את הטווח הזה על הדלק שהרכב צורך בשנה.'),
           [sym('6% to 8%', 'the Department of Energy’s range for a 10% weight reduction', 'la plage du Département de l’Énergie pour 10 % de poids en moins', 'el intervalo del Departamento de Energía para un 10 % menos de peso', 'مدى وزارة الطاقة لخفض الوزن بنسبة 10٪', 'l’intervallo del Dipartimento dell’Energia per il 10% di peso in meno', 'הטווח של משרד האנרגיה להפחתת משקל של 10%'),
            sym('yearly fuel use', 'distance per year ÷ 100 × litres per 100 km', 'distance par an ÷ 100 × litres aux 100 km', 'distancia al año ÷ 100 × litros por 100 km', 'المسافة السنوية ÷ 100 × لترات لكل 100 كم', 'distanza annua ÷ 100 × litri ogni 100 km', 'מרחק בשנה ÷ 100 × ליטרים ל־100 ק״מ')],
           ('9.2', ['A 1,500 kg car is lightened by 10% (150 kg). It uses 8 L/100 km and drives 15,000 km a year.', 'Yearly fuel = 15,000 ÷ 100 × 8 = 1,200 L.', '6%: 72 L. 8%: 96 L.'], 'About 72–96 L of fuel saved per year'),
           [('https://www.energy.gov/cmei/vehicles/materials-technologies', 'U.S. Department of Energy: Materials Technologies')]),
        _F('cad-co2', 'CO₂ ≈ 2.35 kg per litre', 'CO₂ (kg) ≈ 2.35 × fuel burned (L)',
           T('CO₂ from gasoline', 'CO₂ de l’essence', 'CO₂ de la gasolina', 'ثاني أكسيد الكربون الناتج عن البنزين', 'CO₂ della benzina', 'CO₂ מבנזין'),
           T('Burning one gallon of gasoline releases 8,887 grams of CO₂, according to the U.S. EPA. Divide by 3.785 litres per gallon and you get about 2.35 kg for each litre, so fuel saved converts directly to CO₂ avoided.',
             'Selon l’EPA américaine, brûler un gallon d’essence libère 8 887 grammes de CO₂. En divisant par 3,785 litres par gallon, on obtient environ 2,35 kg par litre : le carburant économisé se convertit directement en CO₂ évité.',
             'Según la EPA de EE. UU., quemar un galón de gasolina libera 8.887 gramos de CO₂. Dividido entre 3,785 litros por galón, resultan unos 2,35 kg por litro, así que el combustible ahorrado se convierte directamente en CO₂ evitado.',
             'وفق وكالة حماية البيئة الأمريكية، يُطلق حرق غالون واحد من البنزين 8887 غرامًا من ثاني أكسيد الكربون. وبالقسمة على 3.785 لتر للغالون نحصل على نحو 2.35 كغ لكل لتر، فيتحول الوقود الموفَّر مباشرة إلى انبعاثات مُجنَّبة.',
             'Secondo l’EPA statunitense, bruciare un gallone di benzina libera 8.887 grammi di CO₂. Dividendo per 3,785 litri per gallone si ottengono circa 2,35 kg per litro, quindi il carburante risparmiato si converte direttamente in CO₂ evitata.',
             'לפי ה־EPA האמריקאית, שריפת גלון בנזין משחררת 8,887 גרם CO₂. אם מחלקים ב־3.785 ליטרים לגלון מקבלים כ־2.35 ק״ג לליטר, ולכן דלק שנחסך מתורגם ישירות ל־CO₂ שנמנע.'),
           [sym('2.35 kg/L', '8,887 g per gallon ÷ 3.785 L per gallon', '8 887 g par gallon ÷ 3,785 L par gallon', '8.887 g por galón ÷ 3,785 L por galón', '8887 غرامًا للغالون ÷ 3.785 لتر للغالون', '8.887 g per gallone ÷ 3,785 L per gallone', '8,887 גרם לגלון ÷ 3.785 ליטרים לגלון'),
            sym('fuel burned', 'litres of gasoline', 'litres d’essence', 'litros de gasolina', 'لترات البنزين', 'litri di benzina', 'ליטרים של בנזין')],
           ('9.3', ['EPA: 8,887 g of CO₂ per gallon of gasoline. 8.887 kg ÷ 3.785 L = 2.35 kg/L.', 'For 72 L: 72 × 2.35 = 169 kg. For 96 L: 96 × 2.35 = 225 kg.'], 'About 170–225 kg of CO₂ per car per year (a simplified estimate)'),
           [('https://www.epa.gov/greenvehicles/greenhouse-gas-emissions-typical-passenger-vehicle', 'U.S. EPA: Greenhouse gas emissions from a typical passenger vehicle')]),
    ],
}

# ---------------------------------------------------------------------------------------------

# Intro to Programming for Engineers (ENGR 130)
# ---------------------------------------------------------------------------------------------
CREDIT_ORGS.update({'colab.research.google.com': 'Google', 'jupyter.org': 'Project Jupyter', 'docs.python.org': 'Python Software Foundation',
                    'cs50.harvard.edu': 'Harvard University (CS50)',
                    'waterservices.usgs.gov': 'U.S. Geological Survey', 'waterdata.usgs.gov': 'U.S. Geological Survey', 'data.giss.nasa.gov': 'NASA Goddard Institute for Space Studies',
                    'numpy.org': 'NumPy', 'matplotlib.org': 'Matplotlib', 'docs.pytest.org': 'pytest', 'fisheries.noaa.gov': 'NOAA Fisheries'})


def _prog_book(lang, lic_w, free_w):
    py = _LI('https://docs.python.org/3/tutorial/', 'The official Python tutorial')
    ocw = _LI('https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/', 'MIT OpenCourseWare 6.100L: Introduction to CS and Programming Using Python')
    cs = _LI('https://cs50.harvard.edu/python/', 'Harvard CS50’s Introduction to Programming with Python')
    lead = T('Free courses and guides used throughout this course: ', 'Cours et guides gratuits utilisés tout au long du cours : ',
             'Cursos y guías gratuitos usados a lo largo del curso: ', 'دورات وأدلة مجانية تُستخدم في المقرر كله: ',
             'Corsi e guide gratuiti usati in tutto il corso: ', 'קורסים ומדריכים חינמיים שבהם משתמשים לאורך הקורס: ')[lang]
    return f'<p>{lead}{py}; {ocw}; {cs}.</p>'


COURSES['prog101'] = {
    'page': 'Intro_to_Programming.html',
    'title': {
        'en': ('Introduction to Programming', 'FOR ENGINEERS (ENGR 130)'),
        'fr': ('Initiation à la programmation', 'POUR INGÉNIEURS (ENGR 130)'),
        'es': ('Introducción a la programación', 'PARA INGENIEROS (ENGR 130)'),
        'ar': ('مدخل إلى البرمجة', 'للمهندسين (<bdi dir="ltr">ENGR 130</bdi>)'),
        'it': ('Programmazione di base', 'PER INGEGNERI (ENGR 130)'),
        'he': ('מבוא לתכנות', 'למהנדסים (<bdi dir="ltr">ENGR 130</bdi>)'),
    },
    'prereq': T(
        'High-school algebra. No programming experience is needed; Physics I and Calculus I help in the last unit but are not required.',
        'Algèbre du lycée. Aucune expérience de programmation n’est nécessaire ; Physique I et Analyse I aident pour la dernière unité sans être obligatoires.',
        'Álgebra de secundaria. No se necesita experiencia en programación; Física I y Cálculo I ayudan en la última unidad, pero no son obligatorios.',
        'الجبر من المرحلة الثانوية. لا حاجة إلى خبرة في البرمجة؛ ويفيد مقرر الفيزياء 1 والتفاضل والتكامل 1 في الوحدة الأخيرة لكنهما ليسا شرطًا.',
        'Algebra delle superiori. Non serve esperienza di programmazione; Fisica I e Analisi I aiutano nell’ultima unità ma non sono obbligatorie.',
        'אלגברה של תיכון. לא נדרש ניסיון בתכנות; פיזיקה 1 וחשבון אינפיניטסימלי 1 עוזרים ביחידה האחרונה אך אינם חובה.'),
    'teachers': teachers_text(
        T('programming in Python', 'en programmation Python', 'por la programación en Python', 'في البرمجة بلغة بايثون', 'nella programmazione in Python', 'בתכנות בפייתון'),
        T('9', '9', '9', 'التسع', '9', 'תשע')),
    'book': _prog_book,
    'book_lbl': T('Free sources', 'Sources libres', 'Fuentes gratuitas', 'مصادر مجانية', 'Fonti gratuite', 'מקורות חינמיים'),
    'tools': {'colab.research.google.com': 'u1', 'jupyter.org': 'u1', 'docs.python.org/3/tutorial': 'u1', '6-100l': 'u1', 'cs50.harvard.edu': 'u1'},
    'name': T('Intro to Programming for Engineers', 'Introduction à la programmation pour ingénieurs', 'Introducción a la programación para ingenieros',
              'مدخل إلى البرمجة للمهندسين', 'Introduzione alla programmazione per ingegneri', 'מבוא לתכנות למהנדסים'),
    'from_tpl': T('From Intro to Programming for Engineers, Example {n}.', 'Tiré d’Introduction à la programmation pour ingénieurs, exemple {n}.',
                  'De Introducción a la programación para ingenieros, ejemplo {n}.', 'من مقرر مدخل إلى البرمجة للمهندسين، المثال {n}.',
                  'Da Introduzione alla programmazione per ingegneri, esempio {n}.', 'מתוך מבוא לתכנות למהנדסים, דוגמה {n}.'),
    'formulas': [
        _F('prog-range', 'R = v₀² sin 2θ / g', 'R = v₀² sin(2θ) / g',
           T('Range of a projectile', 'Portée d’un projectile', 'Alcance de un proyectil', 'مدى المقذوف', 'Gittata di un proiettile', 'טווח של קליע'),
           T('Without air resistance, a projectile launched and landing at the same height travels a distance that depends on the launch speed squared and on the angle. A simulation loop should match this exact answer, which makes it a good test of your code.',
             'Sans résistance de l’air, un projectile lancé et retombant à la même hauteur parcourt une distance qui dépend du carré de la vitesse de lancement et de l’angle. Une boucle de simulation doit retrouver cette réponse exacte : c’est un bon test de votre code.',
             'Sin resistencia del aire, un proyectil lanzado y que cae a la misma altura recorre una distancia que depende del cuadrado de la velocidad de lanzamiento y del ángulo. Un bucle de simulación debe coincidir con esta respuesta exacta, lo que sirve para probar el código.',
             'من دون مقاومة الهواء، يقطع المقذوف المنطلق والهابط على الارتفاع نفسه مسافة تعتمد على مربع سرعة الإطلاق وعلى الزاوية. ينبغي أن تطابق حلقة المحاكاة هذا الجواب الدقيق، وهو اختبار جيد لشيفرتك.',
             'Senza resistenza dell’aria, un proiettile lanciato e che ricade alla stessa altezza percorre una distanza che dipende dal quadrato della velocità di lancio e dall’angolo. Un ciclo di simulazione deve ritrovare questa risposta esatta, ed è un buon test del codice.',
             'ללא התנגדות אוויר, קליע שנורה ונוחת באותו גובה עובר מרחק התלוי בריבוע מהירות השיגור ובזווית. לולאת סימולציה צריכה להתאים לתשובה המדויקת הזו, וזו בדיקה טובה לקוד שלכם.'),
           [sym('R', 'the horizontal range', 'la portée horizontale', 'el alcance horizontal', 'المدى الأفقي', 'la gittata orizzontale', 'הטווח האופקי'),
            sym('v₀, θ', 'the launch speed and launch angle', 'la vitesse et l’angle de lancement', 'la velocidad y el ángulo de lanzamiento', 'سرعة الإطلاق وزاويته', 'la velocità e l’angolo di lancio', 'מהירות השיגור וזווית השיגור'),
            sym('g', 'the acceleration of gravity, 9.81 m/s²', 'l’accélération de la pesanteur, 9,81 m/s²', 'la aceleración de la gravedad, 9,81 m/s²', 'تسارع الجاذبية 9.81 م/ث²', 'l’accelerazione di gravità, 9,81 m/s²', 'תאוצת הכובד, 9.81 מ׳/ש׳²')],
           ('9.1', ['A projectile is launched at 20 m/s at 45°.', 'R = 20² × sin 90° / 9.81 = 400 / 9.81.', 'The simulation loop with dt = 0.001 s also prints 40.77 m.'], 'R ≈ 40.77 m'),
           [('https://openstax.org/books/university-physics-volume-1/pages/4-3-projectile-motion', 'OpenStax University Physics Volume 1, 4.3 Projectile Motion')]),
        _F('prog-period', 'T = 2π√(r³/GM)', 'T = 2π √(r³ / GM)',
           T('Orbital period', 'Période orbitale', 'Período orbital', 'الزمن الدوري للمدار', 'Periodo orbitale', 'זמן מחזור מסלולי'),
           T('The time for one circular orbit grows with the radius to the power three-halves. Use it as the stopping rule of an orbit simulation, then check that the spacecraft ends up where it started.',
             'La durée d’une orbite circulaire croît comme le rayon à la puissance trois demis. On s’en sert comme condition d’arrêt d’une simulation d’orbite, puis on vérifie que le vaisseau revient à son point de départ.',
             'El tiempo de una órbita circular crece con el radio elevado a tres medios. Úsalo como condición de parada de una simulación de órbita y comprueba después que la nave termina donde empezó.',
             'يزداد زمن دورة واحدة في مدار دائري مع نصف القطر مرفوعًا إلى القوة ثلاثة أنصاف. استخدمه شرطًا لإيقاف محاكاة المدار، ثم تحقق من أن المركبة تعود إلى نقطة البداية.',
             'Il tempo di un’orbita circolare cresce come il raggio elevato a tre mezzi. Usatelo come condizione di arresto di una simulazione orbitale, poi verificate che la navicella torni al punto di partenza.',
             'זמן מחזור אחד במסלול מעגלי גדל עם הרדיוס בחזקת שלוש שניות. משתמשים בו כתנאי עצירה של סימולציית מסלול, ואז בודקים שהחללית חוזרת לנקודת ההתחלה.'),
           [sym('T', 'the period, in seconds', 'la période, en secondes', 'el período, en segundos', 'الزمن الدوري بالثواني', 'il periodo, in secondi', 'זמן המחזור, בשניות'),
            sym('r', 'the orbit radius, measured from Earth’s center', 'le rayon de l’orbite, mesuré depuis le centre de la Terre', 'el radio de la órbita, medido desde el centro de la Tierra', 'نصف قطر المدار مقيسًا من مركز الأرض', 'il raggio dell’orbita, misurato dal centro della Terra', 'רדיוס המסלול, נמדד ממרכז כדור הארץ'),
            sym('GM', 'Earth’s gravitational parameter, 3.986 × 10¹⁴ m³/s²', 'le paramètre gravitationnel de la Terre, 3,986 × 10¹⁴ m³/s²', 'el parámetro gravitacional de la Tierra, 3,986 × 10¹⁴ m³/s²', 'ثابت الجاذبية الأرضي 3.986 × 10¹⁴ م³/ث²', 'il parametro gravitazionale terrestre, 3,986 × 10¹⁴ m³/s²', 'פרמטר הכובד של כדור הארץ, 3.986 × 10¹⁴ מ׳³/ש׳²')],
           ('9.2', ['An orbit 400 km above Earth has r = 6.771 × 10⁶ m.', 'T = 2π √((6.771 × 10⁶)³ / 3.986 × 10¹⁴) ≈ 5,545 s.', '5,545 s ÷ 60 = 92.4 min, the time the simulation runs.'], 'T ≈ 92.4 minutes'),
           [('https://openstax.org/books/university-physics-volume-1/pages/13-4-satellite-orbits-and-energy', 'OpenStax University Physics Volume 1, 13.4 Satellite Orbits and Energy')]),
        _F('prog-rate', 'rate = Δppm / Δyears', 'rate = (ppm_end − ppm_start) / (year_end − year_start)',
           T('Average rate of change from data', 'Taux de variation moyen à partir de données', 'Tasa media de cambio a partir de datos', 'متوسط معدل التغيّر من البيانات', 'Tasso medio di variazione dai dati', 'קצב שינוי ממוצע מנתונים'),
           T('The average rate of change between two data points is the change in the value divided by the change in time. In code it is one line, and it turns a column of numbers from a data file into a trend you can report.',
             'Le taux de variation moyen entre deux points est la variation de la valeur divisée par la variation du temps. En code, c’est une seule ligne, et elle transforme une colonne de nombres d’un fichier en tendance que l’on peut présenter.',
             'La tasa media de cambio entre dos puntos es el cambio del valor dividido por el cambio del tiempo. En código es una sola línea y convierte una columna de números de un archivo en una tendencia que se puede presentar.',
             'متوسط معدل التغيّر بين نقطتين هو التغيّر في القيمة مقسومًا على التغيّر في الزمن. وفي الشيفرة هو سطر واحد، ويحوّل عمودًا من الأرقام في ملف بيانات إلى اتجاه يمكن عرضه.',
             'Il tasso medio di variazione tra due punti è la variazione del valore divisa per la variazione del tempo. Nel codice è una sola riga e trasforma una colonna di numeri di un file in una tendenza da presentare.',
             'קצב השינוי הממוצע בין שתי נקודות הוא השינוי בערך חלקי השינוי בזמן. בקוד זו שורה אחת, והיא הופכת עמודת מספרים מקובץ נתונים למגמה שאפשר לדווח עליה.'),
           [sym('ppm', 'CO₂ in parts per million (the annual mean)', 'le CO₂ en parties par million (moyenne annuelle)', 'el CO₂ en partes por millón (media anual)', 'ثاني أكسيد الكربون بالجزء في المليون (المتوسط السنوي)', 'la CO₂ in parti per milione (media annua)', 'CO₂ בחלקים למיליון (הממוצע השנתי)'),
            sym('year', 'the year of each annual mean', 'l’année de chaque moyenne annuelle', 'el año de cada media anual', 'سنة كل متوسط سنوي', 'l’anno di ogni media annua', 'השנה של כל ממוצע שנתי')],
           ('5.1', ['NOAA’s Mauna Loa annual means: 416.41 ppm in 2021 and 427.35 ppm in 2025.', 'rate = (427.35 − 416.41) / (2025 − 2021) = 10.94 / 4.'], 'About 2.73 ppm per year (the program prints 2.73)'),
           [('https://gml.noaa.gov/ccgg/trends/data.html', 'NOAA Global Monitoring Laboratory: Trends in atmospheric CO₂, data'), ('https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.csv', 'NOAA GML: Mauna Loa CO₂ annual means (CSV)')]),
        _F('prog-linear', 'ppm = ppm₀ + r · t', 'ppm(t) = ppm₀ + r · t',
           T('Constant-rate scenario', 'Scénario à taux constant', 'Escenario de tasa constante', 'سيناريو المعدل الثابت', 'Scenario a tasso costante', 'תרחיש בקצב קבוע'),
           T('If a quantity grows by the same amount each step, its value after t steps is the starting value plus rate times t. A while loop that adds the rate once per year until a target is reached follows this rule; it is a scenario, not a forecast.',
             'Si une grandeur croît de la même quantité à chaque pas, sa valeur après t pas est la valeur initiale plus le taux fois t. Une boucle while qui ajoute le taux une fois par an jusqu’à atteindre une cible suit cette règle ; c’est un scénario, pas une prévision.',
             'Si una magnitud crece la misma cantidad en cada paso, su valor tras t pasos es el valor inicial más la tasa por t. Un bucle while que suma la tasa una vez al año hasta alcanzar un objetivo sigue esta regla; es un escenario, no un pronóstico.',
             'إذا نمت كمية بالمقدار نفسه في كل خطوة، فقيمتها بعد t خطوة هي القيمة الابتدائية مضافًا إليها المعدل مضروبًا في t. وحلقة while التي تضيف المعدل مرة كل سنة حتى بلوغ هدف تتبع هذه القاعدة؛ إنه سيناريو لا توقع.',
             'Se una grandezza cresce della stessa quantità a ogni passo, il suo valore dopo t passi è il valore iniziale più il tasso per t. Un ciclo while che aggiunge il tasso una volta all’anno fino a raggiungere un obiettivo segue questa regola; è uno scenario, non una previsione.',
             'אם גודל גדל באותה כמות בכל צעד, ערכו אחרי t צעדים הוא הערך ההתחלתי ועוד הקצב כפול t. לולאת while שמוסיפה את הקצב פעם בשנה עד שמגיעים ליעד פועלת לפי הכלל הזה; זה תרחיש, לא תחזית.'),
           [sym('ppm₀', 'the starting value (the 2025 annual mean, 427.35 ppm)', 'la valeur de départ (moyenne annuelle 2025, 427,35 ppm)', 'el valor inicial (media anual de 2025, 427,35 ppm)', 'القيمة الابتدائية (المتوسط السنوي لعام 2025، 427.35 جزءًا في المليون)', 'il valore iniziale (media annua 2025, 427,35 ppm)', 'הערך ההתחלתי (הממוצע השנתי ל־2025, 427.35 ppm)'),
            sym('r', 'the assumed yearly increase (2.5 ppm per year)', 'l’augmentation annuelle supposée (2,5 ppm par an)', 'el aumento anual supuesto (2,5 ppm al año)', 'الزيادة السنوية المفترضة (2.5 جزء في المليون سنويًا)', 'l’aumento annuo ipotizzato (2,5 ppm all’anno)', 'העלייה השנתית המשוערת (2.5 ppm בשנה)'),
            sym('t', 'the number of years', 'le nombre d’années', 'el número de años', 'عدد السنوات', 'il numero di anni', 'מספר השנים')],
           ('2.3', ['Start from the 2025 mean, 427.35 ppm, and add 2.5 ppm a year.', 'The loop stops when ppm ≥ 450: 427.35 + 10 × 2.5 = 452.35.', 'Ten steps after 2025 is the year 2035.'], 'Passes 450 ppm in 2035, at 452.35 ppm (a scenario, not a forecast)'),
           [('https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.csv', 'NOAA GML: Mauna Loa CO₂ annual means (CSV)')]),
    ],
}


# ---------------------------------------------------------------------------------------------
# Sophomore Year, Phase 1 design pass (owner go Dec 16 2026). Built from each page's own text:
# prerequisites = the page's "Before you start" list (each language); formula sticks = the first key equation of
# several units, linked to that unit on the same page (Formula Help entries come with the content phase).
# ---------------------------------------------------------------------------------------------
_PAGES = {}


# Year 2 pages already in the shell are read from the commit before their shell (so their data still builds)
PRE_SHELL = {'Physics_II.html': '01acbf84', 'Dynamics.html': '01acbf84', 'Circuits.html': '01acbf84',
             'Statics.html': 'f9695ec5', 'Mechanics_of_Materials.html': 'f9695ec5', 'Differential_Equations.html': 'f9695ec5',
             'Linear_Algebra.html': '8319e880a0'}


def _page(lang, page):
    """the page before the shell: as committed at SRC_REF (default HEAD), so a converted working copy is never read"""
    import subprocess
    rel = page if lang == 'en' else f'{lang}/{page}'
    if rel not in _PAGES:
        ref = PRE_SHELL.get(page) or os.environ.get("SRC_REF", "HEAD")
        _PAGES[rel] = subprocess.check_output(['git', 'show', f'{ref}:{rel}'],
                                              cwd=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')).decode('utf8')
    return _PAGES[rel]


def page_prereq(page):
    out = {}
    for l in LANGS:
        s = _page(l, page)
        i = s.find('id="start"')
        chunk = s[i:i + 6000] if i >= 0 else s
        m = re.search(r'<ul>(.*?)</ul>', chunk, re.S)
        if not m:
            m = re.search(r'(?:Prerequisites|Prérequis|Requisitos|المتطلبات|Prerequisiti|דרישות קדם)</h3>\s*<ul>(.*?)</ul>', s, re.S)
        if m:
            items = [re.sub(r'\s+', ' ', x).strip() for x in re.findall(r'<li>(.*?)</li>', m.group(1), re.S)]
            out[l] = ' '.join(x if x.endswith(('.', '。')) else x + '.' for x in items)
            continue
        need = re.search(r'<p class="crs-need" id="glance"><b>.*?</b>\s*(.*?)</p>', s, re.S)
        if not need:
            raise SystemExit(f'{l}/{page}: prerequisites list not found')
        text = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', need.group(1))).strip()
        out[l] = text if text.endswith(('.', '。')) else text + '.'
    return out


def _tidy(e):
    """screen-reader equation text -> a short display form: (a)/(b) -> a/b for simple parts, x_(y) -> x_y, spaces around ="""
    e = e.strip()
    for _ in range(3):
        e = re.sub(r'_\(([^()\s]+)\)', r'_\1', e)
        e = re.sub(r'\(([^()\s]+)\)/\(([^()\s]+)\)', r'\1/\2', e)
        e = re.sub(r'(?<![\w)])\(([^()\s]+)\)(?=/)', r'\1', e)
        e = re.sub(r'(?<=/)\(([^()\s]+)\)', r'\1', e)
    e = re.sub(r'\s*=\s*', ' = ', e)
    return re.sub(r'\s+', ' ', e).strip()


# formulas the rule below would cut at their own comma, or that lost their brackets in the plain-text line
STICK_TEXT = {('Differential_Equations.html', 'u1'): 'y′ = f(x, y)', ('Differential_Equations.html', 'u5'): 'L{eᵃᵗ} = 1/(s − a)'}


def page_sticks(page, n=6):
    """first key equation of up to n units, spread over the course; title = that unit's title (each language)"""
    en = _page('en', page)
    picks = []
    for u in re.findall(r'<section class="crs-unit" id="(u\d+)"', en):
        a = en.find(f'<section class="crs-unit" id="{u}"')
        b = en.find('<section class="crs-unit" id="', a + 10)
        seg = en[a:b if b > 0 else len(en)]
        eqs = [_tidy(html.unescape(re.sub(r'<[^>]+>', '', x)).split(',')[0]) for x in re.findall(r'<p class="crs-eqtext"[^>]*>(.*?)</p>', seg, re.S)]
        eqs = [e for e in eqs if '=' in e and 3 <= len(e) <= 28]
        if eqs:
            picks.append((u, STICK_TEXT.get((page, u)) or min(eqs, key=len)))
    if len(picks) > n:  # spread over the course
        step = len(picks) / n
        picks = [picks[int(i * step)] for i in range(n)]
    out = []
    for u, eq in picks:
        title = {}
        for l in LANGS:
            m = re.search(rf'<h2 id="{u}-h">(.*?)</h2>', _page(l, page), re.S)
            title[l] = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip()
        out.append({'id': f'{page[:-5].lower()}-{u}', 'stick': eq, 'title': title, 'href': f'#{u}'})
    return out


def page_title2(page, code):
    """second title line: the page's own course name (each language) + the course code"""
    out = {}
    for l in LANGS:
        h1 = html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h1>(.*?)</h1>', _page(l, page), re.S).group(1))).strip()
        nb = code.replace(' ', '&nbsp;')  # a course code never breaks over two lines (Arabic/Hebrew phones)
        out[l] = (h1.upper() if l in ('en', 'fr', 'es', 'it') else h1) + (f' (<bdi dir="ltr">{nb}</bdi>)' if l in ('ar', 'he') else f' ({nb})')
    return out


def phys2_book(lang, lic_w, free_w):
    return book_line(lang, lic_w, free_w, 'https://openstax.org/details/books/university-physics-volume-2', 'University Physics Volume 2',
                     ['Samuel J. Ling', 'Jeff Sanny', 'William Moebs'], 'Published 2016')


_N10 = T('10', '10', '10', 'العشر', '10', 'עשר')


def _y2(page, code, line1, field, book):
    t2 = page_title2(page, code)
    return {'page': page, 'title': {l: (line1[l], t2[l]) for l in LANGS}, 'prereq': page_prereq(page),
            'teachers': teachers_text(field, _N10), 'book': book, 'formulas': page_sticks(page)}


COURSES['phys2'] = _y2('Physics_II.html', 'PHYS 210',
    T('Electricity and Magnetism', 'Électricité et magnétisme', 'Electricidad y magnetismo', 'الكهرباء والمغناطيسية', 'Elettricità e magnetismo', 'חשמל ומגנטיות'),
    T('calculus-based electricity and magnetism', 'en électricité et magnétisme avec calcul différentiel', 'por la electricidad y el magnetismo con cálculo',
      'في الكهرباء والمغناطيسية القائمة على التفاضل والتكامل', 'nell’elettricità e nel magnetismo con l’analisi', 'בחשמל ובמגנטיות מבוססי חשבון אינפיניטסימלי'),
    phys2_book)
COURSES['dynamics'] = _y2('Dynamics.html', 'ENGR 212',
    T('Engineering Mechanics', 'Mécanique de l’ingénieur', 'Mecánica para ingeniería', 'الميكانيكا الهندسية', 'Meccanica per l’ingegneria', 'מכניקה הנדסית'),
    T('engineering dynamics', 'en dynamique pour l’ingénieur', 'por la dinámica para ingeniería', 'في الديناميكا الهندسية', 'nella dinamica per l’ingegneria', 'בדינמיקה הנדסית'),
    phys1_book)
COURSES['circuits'] = _y2('Circuits.html', 'ENGR 214',
    T('Electrical Engineering', 'Génie électrique', 'Ingeniería eléctrica', 'الهندسة الكهربائية', 'Ingegneria elettrica', 'הנדסת חשמל'),
    T('electric circuits', 'en circuits électriques', 'por los circuitos eléctricos', 'في الدوائر الكهربائية', 'nei circuiti elettrici', 'במעגלים חשמליים'),
    phys2_book)


def statics_book(lang, lic_w, free_w):
    # Licence checked Dec 16 2026: CC BY-NC-SA 4.0; publisher Daniel Baker and William Haynes, 2020.
    return book_line(lang, lic_w, free_w, 'https://engineeringstatics.org/', 'Engineering Statics: Open and Interactive',
                     ['Daniel W. Baker', 'William Haynes'], 'Published 2020', publisher=None)


def diffyqs_book(lang, lic_w, free_w):
    # Checked Dec 16 2026: version 6.12 (Dec 11 2026), dual-licensed CC BY-NC-SA 4.0 and CC BY-SA 4.0; we name CC BY-SA 4.0.
    return book_line(lang, lic_w, free_w, 'https://www.jirka.org/diffyqs/', 'Notes on Diffy Qs: Differential Equations for Engineers',
                     ['Jiří Lebl'], 'Version 6.12, 2026', publisher=None, lic=('by-sa', 'CC BY-SA 4.0'))


COURSES['statics'] = _y2('Statics.html', 'ENGR 211',
    T('Engineering Mechanics', 'Mécanique de l’ingénieur', 'Mecánica para ingeniería', 'الميكانيكا الهندسية', 'Meccanica per l’ingegneria', 'מכניקה הנדסית'),
    T('engineering statics', 'en statique pour l’ingénieur', 'por la estática para ingeniería', 'في الاستاتيكا الهندسية', 'nella statica per l’ingegneria', 'בסטטיקה הנדסית'),
    statics_book)
COURSES['mom'] = _y2('Mechanics_of_Materials.html', 'ENGR 213',
    T('Solid Mechanics', 'Mécanique des solides', 'Mecánica de sólidos', 'ميكانيكا الأجسام الصلبة', 'Meccanica dei solidi', 'מכניקת מוצקים'),
    T('mechanics of materials', 'en résistance des matériaux', 'por la resistencia de materiales', 'في ميكانيكا المواد', 'nella meccanica dei materiali', 'במכניקת חומרים'),
    phys1_book)
COURSES['diffeq'] = _y2('Differential_Equations.html', 'MATH 220',
    T('Ordinary Differential Equations', 'Équations différentielles ordinaires', 'Ecuaciones diferenciales ordinarias', 'المعادلات التفاضلية العادية', 'Equazioni differenziali ordinarie', 'משוואות דיפרנציאליות רגילות'),
    T('differential equations', 'en équations différentielles', 'por las ecuaciones diferenciales', 'في المعادلات التفاضلية', 'nelle equazioni differenziali', 'במשוואות דיפרנציאליות'),
    diffyqs_book)


def ila_book(lang, lic_w, free_w):
    # Checked Dec 16 2026: Dan Margalit and Joseph Rabinoff, Georgia Tech School of Mathematics, 2019;
    # GNU Free Documentation License (the book names no version, so none is given here).
    return book_line(lang, lic_w, free_w, 'https://textbooks.math.gatech.edu/ila/', 'Interactive Linear Algebra',
                     ['Dan Margalit', 'Joseph Rabinoff'], 'Published 2019', publisher='Georgia Institute of Technology',
                     lic=(None, 'GNU Free Documentation License'), lic_url='https://www.gnu.org/licenses/fdl.html')


COURSES['linalg'] = _y2('Linear_Algebra.html', 'MATH 230',
    T('Linear Algebra', 'Algèbre linéaire', 'Álgebra lineal', 'الجبر الخطي', 'Algebra lineare', 'אלגברה לינארית'),
    T('linear algebra', 'en algèbre linéaire', 'por el álgebra lineal', 'في الجبر الخطي', 'nell’algebra lineare', 'באלגברה לינארית'),
    ila_book)
COURSES['thermo'] = _y2('Thermodynamics.html', 'ENGR 320',
    T('Thermal Engineering', 'Génie thermique', 'Ingeniería térmica', 'الهندسة الحرارية', 'Ingegneria termica', 'הנדסה תרמית'),
    T('thermodynamics', 'en thermodynamique', 'por la termodinámica', 'في الديناميكا الحرارية', 'nella termodinamica', 'בתרמודינמיקה'),
    phys2_book)

# ---------------------------------------------------------------------------------------------
# Junior Year, Phase 1 design pass, batch 1 (owner go Dec 20 2026 10:13 HST; Calculus I master; design only).
# Same builder as the Sophomore pages: title lines, prerequisites and formula sticks from each page's own text.
# Book: OpenStax University Physics Volume 1, which all three pages already cite (fluids ch. 14, gravitation ch. 13).
# ---------------------------------------------------------------------------------------------
COURSES['aero1'] = _y2('Aerodynamics_I.html', 'AERO 310',
    T('Aerospace Engineering', 'Génie aérospatial', 'Ingeniería aeroespacial', 'هندسة الطيران والفضاء', 'Ingegneria aerospaziale', 'הנדסת אווירונאוטיקה וחלל'),
    T('aerodynamics', 'en aérodynamique', 'por la aerodinámica', 'في الديناميكا الهوائية', 'nell’aerodinamica', 'באווירודינמיקה'),
    phys1_book)
COURSES['fluids'] = _y2('Fluid_Mechanics.html', 'ENGR 330',
    T('Thermal and Fluid Engineering', 'Génie thermique et des fluides', 'Ingeniería térmica y de fluidos', 'هندسة الحرارة والموائع', 'Ingegneria termica e dei fluidi', 'הנדסת חום וזורמים'),
    T('fluid mechanics', 'en mécanique des fluides', 'por la mecánica de fluidos', 'في ميكانيكا الموائع', 'nella meccanica dei fluidi', 'במכניקת זורמים'),
    phys1_book)
COURSES['orbit'] = _y2('Orbital_Mechanics.html', 'AERO 340',
    T('Astronautics', 'Astronautique', 'Astronáutica', 'الملاحة الفضائية', 'Astronautica', 'אסטרונאוטיקה'),
    T('orbital mechanics', 'en mécanique orbitale', 'por la mecánica orbital', 'في الميكانيكا المدارية', 'nella meccanica orbitale', 'במכניקה מסלולית'),
    phys1_book)


# ---------------------------------------------------------------------------------------------
# Junior Year, Phase 1 design pass, batch 2 (owner go Dec 20 2026 10:13 HST). Books: the one each page already leans on.
# Aircraft Performance: FAA Pilot's Handbook of Aeronautical Knowledge, FAA-H-8083-25C (2023), cited throughout the page;
# a U.S. government work (public domain). Numerical Methods: OpenStax Calculus Volume 2 (numerical integration, 3.6).
# ---------------------------------------------------------------------------------------------
_PD = T('Public domain (U.S. government work)', 'Domaine public (œuvre du gouvernement des États-Unis)',
        'Dominio público (obra del Gobierno de EE. UU.)', 'ملكية عامة (عمل للحكومة الأمريكية)',
        'Pubblico dominio (opera del governo degli Stati Uniti)', 'נחלת הכלל (יצירה של ממשלת ארה״ב)')


def phak_book(lang, lic_w, free_w):
    return book_line(lang, lic_w, free_w, 'https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/phak',
                     'Pilot’s Handbook of Aeronautical Knowledge (FAA-H-8083-25C)', ['Federal Aviation Administration'], 'Published 2023',
                     publisher='U.S. Department of Transportation', lic=(None, _PD[lang]),
                     lic_url='https://www.usa.gov/government-copyright')


COURSES['perf'] = _y2('Aircraft_Performance.html', 'AERO 320',
    T('Aerospace Engineering', 'Génie aérospatial', 'Ingeniería aeroespacial', 'هندسة الطيران والفضاء', 'Ingegneria aerospaziale', 'הנדסת אווירונאוטיקה וחלל'),
    T('aircraft performance', 'en performances des avions', 'por el rendimiento de las aeronaves', 'في أداء الطائرات', 'nelle prestazioni degli aeromobili', 'בביצועי מטוסים'),
    phak_book)
COURSES['struct'] = _y2('Aerospace_Structures.html', 'AERO 330',
    T('Aerospace Engineering', 'Génie aérospatial', 'Ingeniería aeroespacial', 'هندسة الطيران والفضاء', 'Ingegneria aerospaziale', 'הנדסת אווירונאוטיקה וחלל'),
    T('aerospace structures', 'en structures aérospatiales', 'por las estructuras aeroespaciales', 'في هياكل الطيران والفضاء', 'nelle strutture aerospaziali', 'במבני תעופה וחלל'),
    phys1_book)
COURSES['numerics'] = _y2('Numerical_Methods.html', 'MATH 340',
    T('Applied Mathematics', 'Mathématiques appliquées', 'Matemáticas aplicadas', 'الرياضيات التطبيقية', 'Matematica applicata', 'מתמטיקה שימושית'),
    T('numerical methods', 'en méthodes numériques', 'por los métodos numéricos', 'في الطرق العددية', 'nei metodi numerici', 'בשיטות נומריות'),
    _openstax_book('calculus-volume-2', 'Calculus Volume 2', ['Gilbert Strang', 'Edwin “Jed” Herman'], 'Published 2016'))


# ---------------------------------------------------------------------------------------------
# Junior Year, Phase 1 design pass, batch 3 (owner go Dec 20 2026 10:13 HST). Probability & Statistics cites
# OpenStax Introductory Statistics 2e (Barbara Illowsky, Susan Dean; OpenStax, Dec 13 2023; CC BY 4.0, checked Dec 20 2026).
# ---------------------------------------------------------------------------------------------
def stats2e_book(lang, lic_w, free_w):
    return book_line(lang, lic_w, free_w, 'https://openstax.org/details/books/introductory-statistics-2e', 'Introductory Statistics 2e',
                     ['Barbara Illowsky', 'Susan Dean'], 'Published 2023', lic=('by', 'CC BY 4.0'))


COURSES['probstat'] = _y2('Probability_Statistics.html', 'MATH 350',
    T('Applied Mathematics', 'Mathématiques appliquées', 'Matemáticas aplicadas', 'الرياضيات التطبيقية', 'Matematica applicata', 'מתמטיקה שימושית'),
    T('probability and statistics', 'en probabilités et statistique', 'por la probabilidad y la estadística', 'في الاحتمالات والإحصاء', 'nella probabilità e nella statistica', 'בהסתברות ובסטטיסטיקה'),
    stats2e_book)


# ---------------------------------------------------------------------------------------------
# Senior Year, Phase 1 design pass, batch 1 (approved by Bryan Dec 27 2026 10:19 PM HST, board #871 item 5; Calculus I master; design only).
# Same builder as the Junior pages. Books: the free source each page already leans on, checked Dec 28 2026:
#   A Heat Transfer Textbook, 6th ed. (Lienhard & Lienhard, Phlogiston Press, version 6.00, Apr 2024): copyrighted, free for personal
#   and nonprofit teaching use (ahtt.mit.edu), so it is not called an open textbook here;
#   NASA Systems Engineering Handbook, NASA/SP-2016-6105 Rev 2 (NTRS 20170001761, Feb 2017); State-of-the-Art Small Spacecraft
#   Technology, NASA/TP-20260003140 (May 2026): U.S. government works. Sustainable Aviation has no single textbook, so it names its free sources.
# Banner formulas are written here with their brackets: the plain-text equation lines on these pages drop some of them.
# ---------------------------------------------------------------------------------------------
CREDIT_ORGS.update({'landsat.gsfc.nasa.gov': 'NASA Goddard Space Flight Center', 'ahtt.mit.edu': 'John H. Lienhard V and John H. Lienhard IV', 'ceres.larc.nasa.gov': 'NASA Langley Research Center', 'energystar.gov': 'ENERGY STAR (U.S. EPA)',
                    'afdc.energy.gov': 'U.S. Department of Energy', 'earthobservatory.nasa.gov': 'NASA Earth Observatory'})


def sehb_book(lang, lic_w, free_w):
    return book_line(lang, lic_w, free_w, 'https://www.nasa.gov/reference/systems-engineering-handbook/', 'NASA Systems Engineering Handbook (NASA/SP-2016-6105 Rev 2)',
                     ['National Aeronautics and Space Administration'], 'Published 2017', publisher=None, lic=(None, _PD[lang]), lic_url='https://www.usa.gov/government-copyright')


def soa_book(lang, lic_w, free_w):
    return book_line(lang, lic_w, free_w, 'https://www.nasa.gov/smallsat-institute/sst-soa/', 'State-of-the-Art Small Spacecraft Technology (NASA/TP-20260003140)',
                     ['NASA Ames Research Center'], 'Published 2026', publisher=None, lic=(None, _PD[lang]), lic_url='https://www.usa.gov/government-copyright')


def heat_book(lang, lic_w, free_w):
    lic = T('© the authors; free to download for personal or nonprofit teaching use', '© les auteurs ; téléchargement gratuit pour un usage personnel ou un enseignement à but non lucratif',
            '© los autores; descarga gratuita para uso personal o para enseñanza sin fines de lucro', '© المؤلفان؛ التنزيل مجاني للاستخدام الشخصي أو للتعليم غير الربحي',
            '© gli autori; download gratuito per uso personale o per la didattica senza scopo di lucro', '© המחברים; הורדה חינם לשימוש אישי או להוראה ללא מטרת רווח')[lang]
    s = book_line(lang, lic_w, '', 'https://ahtt.mit.edu/', 'A Heat Transfer Textbook, 6th edition', ['John H. Lienhard V', 'John H. Lienhard IV'], 'Published 2024',
                  publisher='Phlogiston Press', lic=(None, lic), lic_url='https://ahtt.mit.edu/')
    return s.replace('. </p>', '.</p>')


def sustain_book(lang, lic_w, free_w):
    lead = T('Free sources used throughout this course: ', 'Sources gratuites utilisées tout au long du cours : ', 'Fuentes gratuitas usadas a lo largo del curso: ',
             'مصادر مجانية تُستخدم في المقرر كله: ', 'Fonti gratuite usate in tutto il corso: ', 'מקורות חינמיים שבהם משתמשים לאורך הקורס: ')[lang]
    return ('<p>' + lead + _LI('https://www.nasa.gov/aeronautics/sustainable-flight-national-partnership/', 'NASA Aeronautics: Sustainable Flight National Partnership') + '; '
            + _LI('https://afdc.energy.gov/fuels/sustainable-aviation-fuel', 'U.S. DOE Alternative Fuels Data Center: Sustainable aviation fuel') + '; '
            + _LI('https://www.eia.gov/environment/emissions/co2_vol_mass.php', 'U.S. EIA: Carbon dioxide emissions coefficients') + '.</p>')


def _y4(page, code, line1, field, book, sticks, **kw):
    """as _y2, with the banner formulas given: unit number -> formula as it should read"""
    c = _y2(page, code, line1, field, book)
    out = []
    for u, eq in sticks.items():
        title = {l: html.unescape(re.sub(r'<[^>]+>', '', re.search(rf'<h2 id="u{u}-h">(.*?)</h2>', _page(l, page), re.S).group(1))).strip() for l in LANGS}
        out.append({'id': f'{page[:-5].lower()}-u{u}', 'stick': eq, 'title': title, 'href': f'#u{u}'})
    c['formulas'] = out
    return {**c, **kw}


COURSES['scdesign'] = _y4('Spacecraft_Design.html', 'AERO 430',
    T('Astronautics', 'Astronautique', 'Astronáutica', 'الملاحة الفضائية', 'Astronautica', 'אסטרונאוטיקה'),
    T('spacecraft design', 'en conception d’engins spatiaux', 'por el diseño de naves espaciales', 'في تصميم المركبات الفضائية', 'nella progettazione di veicoli spaziali', 'בתכנון חלליות'),
    soa_book, {2: 'T = 2π√(a³/μ)', 3: 'P = SηA cos θ', 4: 'Ah = Wh/V', 5: 'Q = εσAT⁴', 7: 'vₑ = Iₛₚg₀', 9: 'λ = c/f'})
COURSES['heat'] = _y4('Heat_Transfer.html', 'AERO 440',
    T('Thermal Engineering', 'Génie thermique', 'Ingeniería térmica', 'الهندسة الحرارية', 'Ingegneria termica', 'הנדסה תרמית'),
    T('heat transfer', 'en transfert de chaleur', 'por la transferencia de calor', 'في انتقال الحرارة', 'nella trasmissione del calore', 'במעבר חום'),
    heat_book, {1: 'q = kAΔT/L', 2: 'R = 1/(hA)', 4: 'τ = ρcV/(hA)', 6: 'q = UAΔT', 8: 'E = εσT⁴', 9: 'A₁F₁₂ = A₂F₂₁'})
COURSES['avionics'] = _y4('Avionics_Systems_Engineering.html', 'AERO 450',
    T('Aerospace Engineering', 'Génie aérospatial', 'Ingeniería aeroespacial', 'هندسة الطيران والفضاء', 'Ingegneria aerospaziale', 'הנדסת אווירונאוטיקה וחלל'),
    T('avionics and systems engineering', 'en avionique et ingénierie des systèmes', 'por la aviónica y la ingeniería de sistemas', 'في إلكترونيات الطيران وهندسة النظم', 'nell’avionica e nell’ingegneria dei sistemi', 'באוויוניקה ובהנדסת מערכות'),
    sehb_book, {2: 'I = n(n − 1)/2', 3: 'R(t) = e^(−λt)', 5: 'L = 2ᴺ', 7: 'K = P/(P + R)', 8: 'λ = c/f', 9: 'f = 1/T'})
COURSES['sustain'] = _y4('Sustainable_Aviation.html', 'AERO 470',
    T('Aerospace Engineering', 'Génie aérospatial', 'Ingeniería aeroespacial', 'هندسة الطيران والفضاء', 'Ingegneria aerospaziale', 'הנדסת אווירונאוטיקה וחלל'),
    T('sustainable aviation', 'en aviation durable', 'por la aviación sostenible', 'في الطيران المستدام', 'nell’aviazione sostenibile', 'בתעופה בת־קיימא'),
    sustain_book, {3: 'AR = b²/S', 4: 'ηₚ = 2/(1 + Vₑ/V₀)', 5: 's = b × r', 8: 'V = E/eᵥ', 9: 'ΔL = 20 log₁₀(r₂/r₁)', 10: 'Tₙ = T₀(1 + g)ⁿ'},
    book_lbl=T('Free sources', 'Sources libres', 'Fuentes gratuitas', 'مصادر مجانية', 'Fonti gratuite', 'מקורות חינמיים'))
COURSES['capstone'] = _y4('Capstone_Design.html', 'AERO 490',
    T('Aerospace Engineering', 'Génie aérospatial', 'Ingeniería aeroespacial', 'هندسة الطيران والفضاء', 'Ingegneria aerospaziale', 'הנדסת אווירונאוטיקה וחלל'),
    T('aircraft or CubeSat design', 'en conception d’un avion ou d’un CubeSat', 'por el diseño de un avión o un CubeSat', 'في تصميم طائرة أو قمر CubeSat', 'nella progettazione di un velivolo o di un CubeSat', 'בתכנון מטוס או CubeSat'),
    sehb_book, {2: 'S = Σwᵢsᵢ', 3: 'W = mg', 4: 'q = ½ρV²', 5: 'n = 1440/T', 6: 'P = SηA cos θ', 8: 'CPI = EV/AC'})


# ---------------------------------------------------------------------------------------------
# Senior Year, Phase 1 design pass, batch 2: Flight Dynamics & Controls. It already has its Template+ content (toolkit, films, Try it,
# Sources), which the shell now carries over. No open textbook: its "book" is the MIT OpenCourseWare notes it already cites.
# (Propulsion was already in the shell and has its own banner formulas.)
# ---------------------------------------------------------------------------------------------
def fdc_book(lang, lic_w, free_w):
    lead = T('Free lecture notes used throughout this course: ', 'Notes de cours gratuites utilisées tout au long du cours : ', 'Apuntes de clase gratuitos usados a lo largo del curso: ',
             'ملاحظات محاضرات مجانية تُستخدم في المقرر كله: ', 'Appunti di lezione gratuiti usati in tutto il corso: ', 'סיכומי הרצאות חינמיים שבהם משתמשים לאורך הקורס: ')[lang]
    return ('<p>' + lead + _LI('https://ocw.mit.edu/courses/16-333-aircraft-stability-and-control-fall-2004/', 'MIT OpenCourseWare 16.333: Aircraft Stability and Control') + '; '
            + _LI('https://ocw.mit.edu/courses/16-30-feedback-control-systems-fall-2010/', 'MIT OpenCourseWare 16.30: Feedback Control Systems') + '.</p>')


COURSES['fdc'] = _y4('Flight_Dynamics_Controls.html', 'AERO 420',
    T('Aerospace Engineering', 'Génie aérospatial', 'Ingeniería aeroespacial', 'هندسة الطيران والفضاء', 'Ingegneria aerospaziale', 'הנדסת אווירונאוטיקה וחלל'),
    T('flight dynamics and controls', 'en dynamique du vol et automatique', 'por la dinámica de vuelo y el control', 'في ديناميكا الطيران والتحكم', 'nella dinamica del volo e nel controllo', 'בדינמיקת טיסה ובבקרה'),
    fdc_book, {1: 'M = Fd', 4: 'tan φ = V²/(gR)', 5: 'ẋ = Ax + Bu', 6: 'T = G/(1 + GH)', 7: 'tₛ ≈ 4/(ζωₙ)', 10: 'τ = Iα'},
    book_lbl=T('Free sources', 'Sources libres', 'Fuentes gratuitas', 'مصادر مجانية', 'Fonti gratuite', 'מקורות חינמיים'))
