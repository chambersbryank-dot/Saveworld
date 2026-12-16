"""General Chemistry I Template+ course config (Dec 13 2026). Read by scripts/tplus.py."""
import json
import os
from calc2_plus.course import CFG as _C2
from .common import T, L

_here = os.path.dirname(os.path.abspath(__file__))
_man = json.load(open(os.path.join(_here, '..', '..', '..', 'assets', 'data', 'media-manifest.json'), encoding='utf8'))
_toc = json.load(open(os.path.join(_here, 'toc.json'), encoding='utf8'))

F14 = 'MIT 5.111SC Principles of Chemical Science (Fall 2014), MIT OpenCourseWare'
G18 = 'MIT 3.091 Introduction to Solid-State Chemistry (Fall 2018), MIT OpenCourseWare'
# every film: MIT OpenCourseWare YouTube playlist PLUl4u3cNGP63LOmB3_O0xbgZVZibxj4rb (5.111SC, Prof. Catherine Drennan) or
# PLUl4u3cNGP63z5HAguqleEbsICfHgDPaG (3.091 Fall 2018, Prof. Jeffrey Grossman); titles, lengths and upload dates read from YouTube Dec 13 2026
FILMS = {
    '_U6YamvF7BE': ('3. Wave-Particle Duality of Light', F14, 2751, '2017-08-03'),
    'kO0VmaLkgj8': ('5. Hydrogen Atom Energy Levels', F14, 2499, '2017-08-03'),
    '-jJz5OMmuP0': ('7. Multielectron Atoms', F14, 2156, '2017-08-03'),
    'LWmVdG0uj2g': ('8. The Periodic Table and Periodic Trends', F14, 2496, '2017-08-03'),
    'vewtUlemzto': ('Goodie Bag 1: Atoms and Reactions', G18, 217, '2020-12-07'),
    'HaL1Q8f7M_o': ('2. The Periodic Table', G18, 2883, '2020-12-07'),
    'ed_XR1BzuQs': ('10. Lewis Structures', F14, 2617, '2017-08-03'),
    'Hc5ODj1Ml6c': ('11. Formal Charge and Resonance', F14, 1725, '2017-08-03'),
    'Ja9eEQQzTic': ('12. The Shapes of Molecules: VSEPR Theory', F14, 2717, '2017-08-03'),
    'P34zaLtmsn0': ('Additional Lecture 1. Phases', G18, 3077, '2020-12-07'),
    'OMFpHmfC1pY': ('14. Intermolecular Forces', G18, 2855, '2020-12-07'),
    '9SvAZgd0J_A': ('28. Introduction to Aqueous Solutions', G18, 3028, '2020-12-07'),
    'wS1MX-C2V9w': ('15. Thermodynamics: Bond and Reaction Enthalpies', F14, 2300, '2017-08-03'),
    'OjhZYx1FbhI': ('16. Thermodynamics: Gibbs Free Energy and Entropy', F14, 1921, '2017-08-03'),
    'awdQqF9CFt0': ('17. Thermodynamics: Now What Happens When You Heat It Up?', F14, 1955, '2017-08-03'),
}

OCW5 = 'https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/'
OCW3 = 'https://ocw.mit.edu/courses/3-091-introduction-to-solid-state-chemistry-fall-2018/'
CC = 'ccncsa'
_PH = ('PhET Interactive Simulations, University of Colorado Boulder', 'n.d.')


def _ph(title):
    return (_PH[0], _PH[1], title, '[Interactive simulation]', '')


WEB = {
    'https://science.nasa.gov/climate-change/': ('NASA', 'n.d.', 'Climate change', '', ''),
    'https://www.epa.gov/ghgemissions/overview-greenhouse-gases': ('U.S. Environmental Protection Agency', 'n.d.', 'Overview of greenhouse gases', '', ''),
    'https://www.grc.nasa.gov/www/k-12/airplane/rockth.html': ('NASA Glenn Research Center', 'n.d.', 'Rocket thrust', '', ''),
    'https://www.noaa.gov/education/resource-collections/ocean-coasts/ocean-acidification': ('NOAA', 'n.d.', 'Ocean acidification', '', ''),
    'https://www.energy.gov/eere/fuelcells/hydrogen-fuel-basics': ('U.S. Department of Energy', 'n.d.', 'Hydrogen fuel basics', '', ''),
    'https://ptable.com/': ('Dayah, M.', 'n.d.', 'Ptable', '', ''),
    'https://www.khanacademy.org/science/chemistry': ('Khan Academy', 'n.d.', 'Chemistry', '', ''),
    'https://www.usgs.gov/special-topics/water-science-school/science/ph-and-water': ('U.S. Geological Survey', 'n.d.', 'pH and water', '', ''),
    'https://www.earthdata.nasa.gov/centers/ob-daac': ('NASA Earthdata', 'n.d.', 'Ocean Biology DAAC (OB.DAAC)', '', ''),
    'https://physics.nist.gov/cuu/Constants/': ('National Institute of Standards and Technology', 'n.d.', 'Fundamental physical constants', '', ''),
    OCW5: ('MIT OpenCourseWare', '2014', '5.111SC Principles of chemical science (Fall 2014)', '[Course materials]', CC),
    OCW5 + 'resources/lecture-videos/': ('MIT OpenCourseWare', '2014', '5.111SC Principles of chemical science: Lecture videos', '[Video lecture page]', CC),
    OCW3: ('MIT OpenCourseWare', '2018', '3.091 Introduction to solid-state chemistry (Fall 2018)', '[Course materials]', CC),
    OCW3 + 'video_galleries/lecture-videos/': ('MIT OpenCourseWare', '2018', '3.091 Introduction to solid-state chemistry: Lecture videos', '[Video lecture page]', CC),
    'https://phet.colorado.edu/en/simulations/acid-base-solutions': _ph('Acid-base solutions'),
    'https://phet.colorado.edu/en/simulations/balancing-chemical-equations': _ph('Balancing chemical equations'),
    'https://phet.colorado.edu/en/simulations/beers-law-lab': _ph('Beer’s law lab'),
    'https://phet.colorado.edu/en/simulations/build-an-atom': _ph('Build an atom'),
    'https://phet.colorado.edu/en/simulations/concentration': _ph('Concentration'),
    'https://phet.colorado.edu/en/simulations/energy-forms-and-changes': _ph('Energy forms and changes'),
    'https://phet.colorado.edu/en/simulations/gas-properties': _ph('Gas properties'),
    'https://phet.colorado.edu/en/simulations/models-of-the-hydrogen-atom': _ph('Models of the hydrogen atom'),
    'https://phet.colorado.edu/en/simulations/molarity': _ph('Molarity'),
    'https://phet.colorado.edu/en/simulations/molecule-polarity': _ph('Molecule polarity'),
    'https://phet.colorado.edu/en/simulations/molecule-shapes': _ph('Molecule shapes'),
    'https://phet.colorado.edu/en/simulations/ph-scale': _ph('pH scale'),
    'https://phet.colorado.edu/en/simulations/reactants-products-and-leftovers': _ph('Reactants, products and leftovers'),
    'https://physics.nist.gov/cuu/Constants/': ('National Institute of Standards and Technology', 'n.d.', 'Fundamental physical constants', '', ''),
    'https://www.nist.gov/pml/periodic-table-elements': ('National Institute of Standards and Technology', 'n.d.', 'Periodic table of the elements', '', ''),
    'https://pubchem.ncbi.nlm.nih.gov/periodic-table/': ('National Center for Biotechnology Information, National Library of Medicine', 'n.d.', 'PubChem periodic table', '', ''),
    'https://www.acs.org/chemical-safety.html': ('American Chemical Society', 'n.d.', 'Chemical safety', '', ''),
}

_CH = {k: v[0] for k, v in _toc.items()}
_CH_SLUG = {k: v[1] for k, v in _toc.items()}
_ob = _C2['other_books']
_HOW2 = _C2['how']['steps']

CFG = {
    'page': 'General_Chemistry_I.html',
    'base': os.environ.get('TPLUS_BASE', 'origin/main'),
    'units': 5,
    'book': {'name': 'OpenStax Chemistry 2e', 'short': 'OpenStax Chemistry 2e',
             'pages': 'https://openstax.org/books/chemistry-2e/pages/', 'details': 'https://openstax.org/details/books/chemistry-2e',
             'title': 'Chemistry 2e', 'authors': 'Flowers, P., Theopold, K., Langley, R., & Robinson, W. R.', 'yr': '2019', 'secs': _CH, 'slug': _CH_SLUG},
    'other_books': {
        'a2e': {'short': 'OpenStax Algebra and Trigonometry 2e', 'pages': 'https://openstax.org/books/algebra-and-trigonometry-2e/pages/',
                'details': 'https://openstax.org/details/books/algebra-and-trigonometry-2e', 'title': 'Algebra and trigonometry 2e',
                'authors': 'Abramson, J., et al.', 'yr': '2021', 'secs': {'1.2': 'Exponents and Scientific Notation', '2.2': 'Linear Equations in One Variable'}},
    },
    'films': FILMS,
    'film_who': lambda source: ('MIT OpenCourseWare', 'YouTube'),
    'posters': {fid: _man[f'courses/posters/{fid}.webp']['url'] for fid in FILMS if f'courses/posters/{fid}.webp' in _man},
    'web': WEB,
    'and': _C2['and'],
    'refresh': L('Need a refresher? Review {links} in the General Chemistry I Toolkit below. ¦ Besoin d’un rappel ? Révisez {links} dans la boîte à outils de Chimie générale I ci-dessous. ¦ ¿Necesitas un repaso? Revisa {links} en la caja de herramientas de Química general I más abajo. ¦ تحتاج إلى مراجعة؟ راجع {links} في عُدّة الكيمياء العامة 1 أدناه. ¦ Ti serve un ripasso? Rivedi {links} nella cassetta degli attrezzi di Chimica generale I qui sotto. ¦ צריכים רענון? חזרו על {links} בארגז הכלים של כימיה כללית 1 למטה.'),
    'toolkit': {
        'id': 'chem1-toolkit',
        'title': L('General Chemistry I Toolkit ¦ Boîte à outils de Chimie générale I ¦ Caja de herramientas de Química general I ¦ عُدّة الكيمياء العامة 1 ¦ Cassetta degli attrezzi di Chimica generale I ¦ ארגז הכלים של כימיה כללית 1'),
        'intro': L('Short refreshers on the number skills that General Chemistry I uses every week: significant figures, unit conversion, moles, balancing, concentration, rearranging formulas, electron counting and heat. Each has worked examples and practice you can check on this page. They add to the textbook and do not replace it: each panel ends with the matching OpenStax section. ¦ De courts rappels sur les compétences de calcul que la Chimie générale I utilise chaque semaine : chiffres significatifs, conversion d’unités, moles, équilibrage, concentration, transformation de formules, comptage des électrons et chaleur. Chacun propose des exemples corrigés et des exercices vérifiables sur cette page. Ils complètent le manuel sans le remplacer : chaque panneau se termine par la section OpenStax correspondante. ¦ Repasos breves de las destrezas de cálculo que la Química general I usa cada semana: cifras significativas, conversión de unidades, moles, ajuste de ecuaciones, concentración, despeje de fórmulas, recuento de electrones y calor. Cada uno trae ejemplos resueltos y práctica que puedes comprobar en esta página. Complementan el libro de texto, no lo sustituyen: cada panel termina con la sección de OpenStax correspondiente. ¦ مراجعات قصيرة لمهارات الحساب التي تستخدمها الكيمياء العامة 1 كل أسبوع: الأرقام المعنوية وتحويل الوحدات والمولات وموازنة المعادلات والتركيز وإعادة ترتيب الصيغ وعدّ الإلكترونات والحرارة. في كل مراجعة أمثلة محلولة وتمارين يمكنك التحقق منها في هذه الصفحة. وهي تُكمل الكتاب المدرسي ولا تحل محله: تنتهي كل لوحة بالقسم المطابق من OpenStax. ¦ Brevi ripassi delle abilità di calcolo che Chimica generale I usa ogni settimana: cifre significative, conversione delle unità, moli, bilanciamento, concentrazione, inversione delle formule, conteggio degli elettroni e calore. Ognuno ha esempi svolti ed esercizi che puoi verificare in questa pagina. Integrano il libro di testo senza sostituirlo: ogni pannello termina con la sezione OpenStax corrispondente. ¦ רענונים קצרים במיומנויות החישוב שכימיה כללית 1 משתמשת בהן בכל שבוע: ספרות משמעותיות, המרת יחידות, מולים, איזון משוואות, ריכוז, בידוד משתנה בנוסחה, ספירת אלקטרונים וחום. בכל אחד דוגמאות פתורות ותרגול שאפשר לבדוק בעמוד הזה. הם משלימים את ספר הלימוד ואינם מחליפים אותו: כל לוח מסתיים בסעיף המתאים של OpenStax.'),
    },
    'how': {
        'lead': L('Every General Chemistry I calculation can be worked with the same six steps. Use them in order, every time: they keep the chemistry honest and catch most mistakes before they reach your answer. ¦ Chaque calcul de Chimie générale I se traite avec les mêmes six étapes. Suivez-les dans l’ordre, à chaque fois : elles gardent la chimie rigoureuse et attrapent la plupart des erreurs avant qu’elles n’atteignent votre réponse. ¦ Todo cálculo de Química general I se puede resolver con los mismos seis pasos. Úsalos en orden, siempre: mantienen la química en orden y atrapan la mayoría de los errores antes de que lleguen a tu respuesta. ¦ يمكن حل كل حساب في الكيمياء العامة 1 بالخطوات الست نفسها. اتبعها بالترتيب في كل مرة: فهي تحفظ دقة الكيمياء وتكشف معظم الأخطاء قبل أن تصل إلى إجابتك. ¦ Ogni calcolo di Chimica generale I si risolve con gli stessi sei passi. Usali in ordine, ogni volta: mantengono la chimica corretta e intercettano la maggior parte degli errori prima che arrivino alla risposta. ¦ כל חישוב בכימיה כללית 1 אפשר לפתור באותם שישה שלבים. השתמשו בהם לפי הסדר, בכל פעם: הם שומרים על כימיה נקייה ותופסים את רוב הטעויות לפני שהן מגיעות לתשובה.'),
        'steps': [
            L('Read and picture it: say what is asked in your own words, then sketch the particles, the beaker or the molecule, and mark the given quantities with their units. ¦ Lire et se représenter : reformulez la question avec vos mots, puis schématisez les particules, le bécher ou la molécule, et notez les grandeurs données avec leurs unités. ¦ Lee y visualiza: di con tus palabras qué se pide, dibuja las partículas, el vaso o la molécula y anota las cantidades dadas con sus unidades. ¦ اقرأ وتخيّل: صُغ المطلوب بكلماتك، ثم ارسم الجسيمات أو الكأس أو الجزيء وسجّل الكميات المعطاة مع وحداتها. ¦ Leggi e immagina: dì con parole tue che cosa si chiede, poi disegna le particelle, il becher o la molecola e annota le grandezze date con le loro unità. ¦ קראו ודמיינו: נסחו במילים שלכם מה נשאל, ואז שרטטו את החלקיקים, את הכוס או את המולקולה וסמנו את הגדלים הנתונים עם יחידותיהם.'),
            _HOW2[1],
            L('Choose the tool: moles and molar mass, a balanced equation, M = n/V, PV = nRT, E = hν, q = mcΔT or Hess’s law. Each unit’s roadmap lists the steps that come next. ¦ Choisir l’outil : moles et masse molaire, équation équilibrée, M = n/V, PV = nRT, E = hν, q = mcΔT ou loi de Hess. La feuille de route de chaque unité donne la suite. ¦ Elige la herramienta: moles y masa molar, una ecuación ajustada, M = n/V, PV = nRT, E = hν, q = mcΔT o la ley de Hess. La hoja de ruta de cada unidad da los pasos siguientes. ¦ اختر الأداة: المولات والكتلة المولية، أو معادلة موزونة، أو M = n/V، أو PV = nRT، أو E = hν، أو q = mcΔT، أو قانون هس. تعرض خريطة طريق كل وحدة الخطوات التالية. ¦ Scegli lo strumento: moli e massa molare, un’equazione bilanciata, M = n/V, PV = nRT, E = hν, q = mcΔT o la legge di Hess. Il percorso di ogni unità indica i passi successivi. ¦ בחרו כלי: מולים ומסה מולרית, משוואה מאוזנת, M = n/V, PV = nRT, E = hν, q = mcΔT או חוק הס. מפת הדרכים של כל יחידה מפרטת את השלבים הבאים.'),
            L('Set up before you compute: write the equation with symbols, convert everything to the units the equation needs (grams to moles, mL to L, °C to K), and check that the unknown can be isolated. ¦ Poser avant de calculer : écrivez l’équation avec des symboles, convertissez tout dans les unités voulues (grammes en moles, mL en L, °C en K) et vérifiez que l’inconnue peut être isolée. ¦ Plantea antes de calcular: escribe la ecuación con símbolos, convierte todo a las unidades que pide (gramos a moles, mL a L, °C a K) y comprueba que puedes despejar la incógnita. ¦ جهّز المسألة قبل الحساب: اكتب المعادلة بالرموز، وحوّل كل شيء إلى الوحدات التي تحتاجها (الغرامات إلى مولات، mL إلى L، °C إلى K)، وتأكد أنه يمكن عزل المجهول. ¦ Imposta prima di calcolare: scrivi l’equazione con i simboli, converti tutto nelle unità richieste (grammi in moli, mL in L, °C in K) e verifica di poter isolare l’incognita. ¦ הכינו לפני שמחשבים: כתבו את המשוואה בסמלים, המירו הכול ליחידות שהמשוואה דורשת (גרמים למולים, mL ל־L, °C ל־K) ובדקו שאפשר לבודד את הנעלם.'),
            L('Compute with symbols first and put the numbers in on the last line, then round to the right number of significant figures only at the end. ¦ Calculer d’abord avec les symboles et ne mettre les nombres qu’à la dernière ligne, puis n’arrondir au bon nombre de chiffres significatifs qu’à la fin. ¦ Calcula primero con símbolos y sustituye los números en la última línea; redondea al número correcto de cifras significativas solo al final. ¦ احسب بالرموز أولًا ثم عوّض بالأرقام في السطر الأخير، ثم قرّب إلى العدد الصحيح من الأرقام المعنوية في النهاية فقط. ¦ Calcola prima con i simboli e inserisci i numeri nell’ultima riga, poi arrotonda al giusto numero di cifre significative solo alla fine. ¦ חשבו תחילה בסמלים והציבו את המספרים בשורה האחרונה, ועגלו למספר הנכון של ספרות משמעותיות רק בסוף.'),
            L('Check: are the units right, is the size believable, and does the sign make sense (a mass, a concentration or a number of moles is never negative)? Test it a second way, such as estimating with round numbers. ¦ Vérifier : les unités sont-elles bonnes, l’ordre de grandeur vraisemblable et le signe cohérent (une masse, une concentration ou un nombre de moles n’est jamais négatif) ? Testez autrement, par exemple en estimant avec des nombres ronds. ¦ Comprueba: ¿las unidades son correctas, el tamaño es creíble y el signo tiene sentido (una masa, una concentración o un número de moles nunca es negativo)? Pruébalo de otra forma, por ejemplo estimando con números redondos. ¦ تحقّق: هل الوحدات صحيحة والمقدار معقول والإشارة منطقية (الكتلة أو التركيز أو عدد المولات لا يكون سالبًا أبدًا)؟ اختبرها بطريقة ثانية، كالتقدير بأرقام مقرّبة. ¦ Verifica: le unità sono giuste, l’ordine di grandezza è credibile e il segno ha senso (una massa, una concentrazione o un numero di moli non è mai negativo)? Controlla in un secondo modo, per esempio stimando con numeri tondi. ¦ בדקו: האם היחידות נכונות, הגודל סביר, והסימן הגיוני (מסה, ריכוז או מספר מולים אינם שליליים לעולם)? בדקו בדרך נוספת, למשל בהערכה במספרים עגולים.'),
        ],
        'after': L('Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. If a number skill is rusty, open the General Chemistry I toolkit above. ¦ Chaque unité ajoute sa propre feuille de route, un rappel « L’algèbre dont vous avez besoin » et un exemple « À vous » avec un indice. Si une compétence de calcul est rouillée, ouvrez la boîte à outils de Chimie générale I plus haut. ¦ Cada unidad añade su propia hoja de ruta, un repaso «El álgebra que necesitas» y un ejemplo «Tu turno» con una pista. Si una destreza de cálculo se te ha olvidado, abre la caja de herramientas de Química general I más arriba. ¦ تضيف كل وحدة خريطة طريق خاصة بنوع مسائلها، ومراجعة «الجبر الذي تحتاجه»، ومثال «جرّب بنفسك» مع تلميح. وإذا شعرت أن مهارة حسابية قد نُسيت، فافتح عُدّة الكيمياء العامة 1 أعلاه. ¦ Ogni unità aggiunge il proprio percorso per il suo tipo di problema, un ripasso «L’algebra che ti serve» e un esempio «Prova tu» con suggerimento. Se un’abilità di calcolo è arrugginita, apri la cassetta degli attrezzi di Chimica generale I qui sopra. ¦ כל יחידה מוסיפה מפת דרכים משלה לסוג הבעיות שלה, רענון «האלגברה שתצטרכו» ודוגמת «נסו בעצמכם» עם רמז. אם מיומנות חישובית נשכחה, פתחו את ארגז הכלים של כימיה כללית 1 למעלה.'),
    },
    'guide': None,  # filled in after the Solving Guide PDFs are on R2 (see guide.py)
}
try:
    from .guide import GUIDE
    CFG['guide'] = GUIDE
except ImportError:
    pass

# the Calculus I master design (scripts/course_ux.py), Dec 14 2026
CFG['ux'] = __import__('ux_courses').UX['chem1']
