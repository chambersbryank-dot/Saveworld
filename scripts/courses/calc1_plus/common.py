"""Calculus I (MATH 110) to AERO 101 Template+ (Dec 7 2026). Shared helpers for the unit data files u1.py … u10.py.
T(en, fr, es, ar, it, he) is one string in all six languages (SI translations). A plain str is math that reads the same everywhere.
OLD('e3', 'worked', 1) points at an item already on the page (old six-unit layout), copied in every language."""
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
OS = 'https://openstax.org/books/calculus-volume-1/pages/'


def T(en, fr, es, ar, it, he):
    return {'en': en, 'fr': fr, 'es': es, 'ar': ar, 'it': it, 'he': he}


def L(x, lang):
    """Text of x in lang."""
    if isinstance(x, dict):
        return x[lang]
    return x


class OLD:
    def __init__(self, unit, kind, i):
        self.unit, self.kind, self.i = unit, kind, i

    def __repr__(self):
        return f'OLD({self.unit},{self.kind},{self.i})'


def Q(q, opts, ok, why, sec=None):
    return {'type': 'mc', 'q': q, 'opts': opts, 'ok': ok, 'why': why, 'sec': sec}


def TF(q, ok, why, sec=None):
    return {'type': 'tf', 'q': q, 'ok': ok, 'why': why, 'sec': sec}


def C(f, b):
    return {'f': f, 'b': b}


def W(q, steps, a):
    return {'q': q, 'steps': steps, 'a': a}


SECS = {  # every slug checked (HTTP 200, page title matches) on Dec 7 2026
    '1.1': 'Review of Functions', '1.2': 'Basic Classes of Functions', '1.3': 'Trigonometric Functions', '1.4': 'Inverse Functions',
    '1.5': 'Exponential and Logarithmic Functions', '2.1': 'A Preview of Calculus', '2.2': 'The Limit of a Function', '2.3': 'The Limit Laws',
    '2.4': 'Continuity', '2.5': 'The Precise Definition of a Limit', '3.1': 'Defining the Derivative', '3.2': 'The Derivative as a Function',
    '3.3': 'Differentiation Rules', '3.4': 'Derivatives as Rates of Change', '3.5': 'Derivatives of Trigonometric Functions', '3.6': 'The Chain Rule',
    '3.7': 'Derivatives of Inverse Functions', '3.8': 'Implicit Differentiation', '3.9': 'Derivatives of Exponential and Logarithmic Functions',
    '4.1': 'Related Rates', '4.2': 'Linear Approximations and Differentials', '4.3': 'Maxima and Minima', '4.4': 'The Mean Value Theorem',
    '4.5': 'Derivatives and the Shape of a Graph', '4.6': 'Limits at Infinity and Asymptotes', '4.7': 'Applied Optimization Problems',
    '4.8': 'L’Hôpital’s Rule', '4.9': 'Newton’s Method', '4.10': 'Antiderivatives', '5.1': 'Approximating Areas', '5.2': 'The Definite Integral',
    '5.3': 'The Fundamental Theorem of Calculus', '5.4': 'Integration Formulas and the Net Change Theorem', '5.5': 'Substitution', '6.1': 'Areas between Curves'}
SLUG = {'4.8': '4-8-lhopitals-rule', '4.9': '4-9-newtons-method'}


def OSX(sec):
    """An OpenStax Calculus Volume 1 section: '2.3' -> (name, url)."""
    title = SECS[sec]
    slug = SLUG.get(sec) or (sec.replace('.', '-') + '-' + title.lower().replace(' ', '-'))
    return (f'OpenStax Calculus 1, {sec} {title}', OS + slug)

ROW = T('Free textbook section.', 'Section de manuel gratuite.', 'Sección de libro de texto gratuita.', 'قسم مجاني من كتاب مدرسي.', 'Sezione di manuale gratuita.', 'פרק חינמי מספר לימוד.')

# Shared labels for the teaching additions (Dec 7: Bryan asked for proven calculus teaching methods on top of count parity).
LAB = {
    'roadmap': T('Problem-solving roadmap', 'Feuille de route pour résoudre', 'Hoja de ruta para resolver', 'خريطة طريق للحل', 'Percorso di risoluzione', 'מפת דרכים לפתרון'),
    'roadmap_lead': T('Use these steps in order on every problem in this unit.', 'Suivez ces étapes dans l’ordre pour chaque problème de cette unité.', 'Sigue estos pasos en orden en cada problema de esta unidad.', 'اتبع هذه الخطوات بالترتيب في كل مسألة من هذه الوحدة.', 'Segui questi passi in ordine in ogni problema di questa unità.', 'פעלו לפי השלבים האלה לפי הסדר בכל בעיה ביחידה הזאת.'),
    'algebra': T('Algebra you need', 'L’algèbre dont vous avez besoin', 'El álgebra que necesitas', 'الجبر الذي تحتاجه', 'L’algebra che ti serve', 'האלגברה שתצטרכו'),
    'tryit': T('Try it: finish the steps', 'À vous : terminez les étapes', 'Tu turno: termina los pasos', 'جرّب بنفسك: أكمل الخطوات', 'Prova tu: completa i passi', 'נסו בעצמכם: השלימו את השלבים'),
    'tryit_lead': T('The first steps are done for you. Finish the rest on paper, open the hint only if you are stuck, then check the full solution.', 'Les premières étapes sont faites. Terminez sur papier, ouvrez l’indice seulement si vous bloquez, puis vérifiez la solution complète.', 'Los primeros pasos ya están hechos. Termina el resto en papel, abre la pista solo si te atascas y luego revisa la solución completa.', 'الخطوات الأولى محلولة لك. أكمل الباقي على الورق، وافتح التلميح فقط إذا تعثّرت، ثم راجع الحل الكامل.', 'I primi passi sono già fatti. Completa il resto su carta, apri il suggerimento solo se sei bloccato, poi controlla la soluzione completa.', 'השלבים הראשונים כבר פתורים. השלימו את השאר על דף, פתחו את הרמז רק אם נתקעתם, ואז בדקו את הפתרון המלא.'),
    'your_turn': T('Your turn:', 'À vous :', 'Tu turno:', 'دورك:', 'Tocca a te:', 'תורכם:'),
    'hint': T('Show a hint', 'Afficher un indice', 'Mostrar una pista', 'اعرض تلميحًا', 'Mostra un suggerimento', 'הצג רמז'),
    'full': T('Show the full solution', 'Afficher la solution complète', 'Mostrar la solución completa', 'اعرض الحل الكامل', 'Mostra la soluzione completa', 'הצג את הפתרון המלא'),
    'mixed': T('Mixed review', 'Révision mixte', 'Repaso mixto', 'مراجعة متنوعة', 'Ripasso misto', 'חזרה משולבת'),
}


# Formula Help id for each equation already on the page (old unit, index).
OLD_FH = {
    ('e1', 0): 'calc-limit', ('e1', 1): 'calc-sinx', ('e1', 2): 'calc-epsilon-delta',
    ('e2', 0): 'calc-derivative', ('e2', 1): 'calc-tangent',
    ('e3', 0): 'calc-power', ('e3', 1): 'calc-product-quotient', ('e3', 2): 'calc-chain', ('e3', 3): 'calc-explog', ('e3', 4): 'calc-trig-deriv',
    ('e4', 0): 'calc-linear-approx', ('e4', 1): 'calc-lhopital', ('e4', 2): 'calc-newton',
    ('e5', 0): 'calc-mvt', ('e5', 1): 'calc-second-deriv', ('e5', 2): 'calc-betz',
    ('e6', 0): 'calc-definite', ('e6', 1): 'calc-ftc1', ('e6', 2): 'calc-ftc', ('e6', 3): 'calc-antideriv', ('e6', 4): 'calc-average',
}
