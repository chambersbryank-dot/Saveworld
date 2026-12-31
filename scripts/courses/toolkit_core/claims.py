"""TOOLKIT-001: what the proportionality lines really say, checked against the words on the page.

The review of 839663c2 (Dec 31 2026) found a gate that worked out "one half" without looking at the sentence. Here nothing is taken from this file
that the page should say itself. For each language, and for the text of each published page, the gate reads the sentence and
  1 factors     finds every factor word ("twice", "la moitié", "ربع", "פי 16"), turns it into a number, and puts the first into the physical law:
                the second must come out. A factor word that no claim accounts for is a failure.
  2 powers      reads what stands after each ∝ and compares the exponents with those of the law. A ∝ that no claim accounts for is a failure.
  3 conditions  every quantity of the law, other than the one that changes, must be named as fixed in the sentence. The list of quantities comes from
                the law itself, so a quantity nobody thought of is a failure too; each is shown to matter by changing it.
  4 scope       words that say which quantity or case is meant (emitted, one plane wall, independent, one population) must stand there; where a number
                can show it, the case left out is worked out and must give another answer.
  5 reviewed    the exact text is held in reviewed.json. A changed word needs a new reading, recorded with gate.py --accept."""
import inspect
import math
import re

LANGS = ('en', 'fr', 'es', 'ar', 'it', 'he')
SIGMA = 5.670374419e-8


def six(*t):
    assert len(t) == 6
    return dict(zip(LANGS, t))


# ---------------------------------------------------------------- the words for factors, longest first
W = {
    'en': [(r'halved?|halves', .5), (r'half', .5), (r'(?:a|one) quarter', .25), (r'doubl(?:es|ing)|twice', 2), (r'four times', 4), (r'eight times', 8), (r'ten times', 10)],
    'fr': [(r'(?:divisée?|divisez h) par deux', .5), (r'la moitié', .5), (r'(?:un|le) quart', .25), (r'deux fois|double[rs]?', 2), (r'quadruple|quatre fois', 4), (r'huit fois', 8), (r'dix fois', 10), (r'multipliée par (\d+)', 0)],
    'es': [(r'la mitad', .5), (r'un cuarto|la cuarta parte', .25), (r'el doble|duplicar?', 2), (r'cuadruplica|cuatro veces', 4), (r'ocho veces', 8), (r'diez veces', 10), (r'multiplica por (\d+)', 0)],
    'ar': [(r'(?<!\w)(?:ال)?نص[ّ]?ف(?! قطر)(?!\w)', .5), (r'(?<!\w)ربع(?!\w)', .25), (r'(?<!\w)(?:ال)?ضعف(?!\w)|يتضاعف|تضاعفت|مضاعفة', 2), (r'أربعة أمثال|أربع مرات|أربعة أضعاف', 4), (r'ثماني مرات|ثمانية أضعاف', 8), (r'عشرة أمثال', 10), (r'(\d+) مثل', 0)],
    'it': [(r'si dimezza|dimezza', .5), (r'metà', .5), (r'un quarto', .25), (r'il doppio|raddoppi(?:are|a)', 2), (r'quattro volte', 4), (r'otto volte', 8), (r'dieci volte', 10)],
    'he': [(r'(?<!\w)ל?מ?(?:חצי|חצו|מחצית)(?!\w)', .5), (r'(?<!\w)רבע', .25), (r'פי שניים|כפולה?|מוכפל|הכפלת', 2), (r'פי ארבעה', 4), (r'פי שמונה', 8), (r'פי עשרה', 10), (r'פי (\d+)', 0)]}
NUM = {'en': r'(\d+) times', 'fr': r'(\d+) fois', 'es': r'(\d+) veces', 'it': r'(\d+) volte'}
for _g, _p in NUM.items():
    W[_g].append((_p, 0))
for _g in LANGS:
    W[_g].append((r'(?<![\d^/(])1/4(?!\d)', .25))


def factors(t, lang):
    """[(position, number)] of every factor word, in reading order"""
    t = re.sub(r'<|>', ' ', t); hit, used = [], []
    for pat, val in W[lang]:
        for m in re.finditer(pat, t, re.I):
            if not any(a < m.end() and m.start() < b for a, b in used):
                used.append(m.span()); hit.append((m.start(), val or float(m[1])))
    return sorted(hit)


def power(x):
    """'1/r²' -> {'r': -2}, '√(T₀/M)' -> {'T₀': .5, 'M': -.5}, 'a^1.5' -> {'a': 1.5}"""
    sup = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')
    root = re.fullmatch(r'√\((.*)\)', x); x = root[1] if root else x
    out = {}
    for k, part in enumerate(x.split('/')):
        if part == '1':
            continue
        m = re.fullmatch(r'(ṁ|[A-Za-z][₀]?)(?:\^([\d.]+)|([⁰¹²³⁴⁵⁶⁷⁸⁹]+))?', part)
        if not m:
            return None
        e = float(m[2] or (m[3] or '1').translate(sup)); out[m[1]] = e * (-1 if k else 1) * (.5 if root else 1)
    return out


def sentences(t):
    return re.split(r'(?<=[.])\s+(?=\D)', t)


# ---------------------------------------------------------------- the laws; every argument has to be accounted for
def slab(k, A, dT, L): return k * A * dT / L
def emitted(eps, A, T): return eps * SIGMA * A * T ** 4
def flux(P, r): return P / (4 * math.pi * r * r)
def sem(sigma, n): return sigma / math.sqrt(n)
def thrust(mdot, Ve, V0, dp, Ae): return mdot * (Ve - V0) + dp * Ae
def exhaust(T0, M, gam, pr): return math.sqrt(2 * gam / (gam - 1) * 8.314 * T0 / M * (1 - pr ** ((1 - gam) / gam)))
def jetnoise(V, A, rho, air): return rho * A * V ** 8 / air
def cdi(CL, e, AR): return CL ** 2 / (math.pi * e * AR)
def induced(rho, V, S, CL, e, AR): return .5 * rho * V * V * S * cdi(CL, e, AR)
def co2(m, ef): return m * ef
def drift(b, t): return .5 * b * t * t
def pairs(n): return n * (n - 1) / 2
def period(a, GM): return 2 * math.pi * math.sqrt(a ** 3 / GM)
def second(c, h): return c * h * h
def euler(E, I, K, L): return math.pi ** 2 * E * I / (K * L) ** 2
def drag(rho, V, S, CD): return .5 * rho * V * V * S * CD
def wind(rho, A, cp, v): return .5 * cp * rho * A * v ** 3
def gravity(GM, r): return GM / r ** 2
def turbine(rho, v, cp, r): return .5 * cp * rho * math.pi * r * r * v ** 3
def pendulum(L, g): return 2 * math.pi * math.sqrt(L / g)
def spring(m, k): return 2 * math.pi * math.sqrt(m / k)


BASE = dict(k=.04, A=10., dT=20., L=.1, eps=.9, T=300., P=3.8e26, r=2., sigma=3., n=50., mdot=100., Ve=500., V0=250., dp=0., Ae=1., T0=1500., M=.029, gam=1.4, pr=5., V=300., rho=1.2, air=1., CL=.5, e=.8, AR=10., S=100., m=1e3, ef=3.16,
            b=.01, t=10., a=7e6, GM=3.986e14, c=2., h=.01, E=7e10, I=1e-8, K=1., CD=.03, cp=.4, v=5., g=9.81)


def ratio(f, also=None, **by):
    """f after some of its quantities are multiplied, over f before"""
    x = {p: BASE[p] for p in inspect.signature(f).parameters}; y = {p: v * by.get(p, 1) for p, v in x.items()}; y.update(also or {})
    return f(**y) / f(**x)


F_ = 'F = ṁ(Ve − V₀) + (pe − p₀)Ae'
FIX_RAD = six('at fixed ε and A', 'à ε et A fixes', 'con ε y A fijos', 'عند ثبات ε وA', 'con ε e A fissi', 'כאשר ε ו־A קבועים')
RAD = dict(law=emitted, vary='T', fixed={('eps', 'A'): FIX_RAD},
           scope=[six('emitted power', 'la puissance émise', 'la potencia emitida', 'القدرة المنبعثة', 'la potenza emessa', 'הספק נפלט'), six('the absolute temperature', 'une température absolue', 'temperatura absoluta', 'درجة الحرارة المطلقة', 'della temperatura assoluta', 'טמפרטורה מוחלטת'),
                  six('kelvins', 'kelvins', 'kelvin', 'بالكلفن', 'kelvin', 'בקלווין')],
           page=[six('The net exchange, emission minus absorption, does not follow this factor', 'L’échange net, émission moins absorption, ne suit pas ce facteur', 'El intercambio neto, emisión menos absorción, no sigue este factor',
                     'أما التبادل الصافي، أي الانبعاث ناقص الامتصاص، فلا يتبع هذا العامل', 'Lo scambio netto, emissione meno assorbimento, non segue questo fattore', 'החילוף נטו, פליטה פחות בליעה, אינו עוקב אחר הגורם הזה')],
           wrong=[('net exchange with surroundings at 280 K', lambda: (600 ** 4 - 280 ** 4) / (300 ** 4 - 280 ** 4)), ('degrees Celsius doubled, 27 to 54 °C', lambda: (327.15 / 300.15) ** 4)])

# course page, panel -> claims in reading order. law, vary; the factors and powers are read from the page
CLAIMS = {
    ('Heat_Transfer', 'tk-prop'): [
        dict(law=slab, vary='L', fixed={('k', 'A', 'dT'): six('at fixed k, A and ΔT', 'à k, A et ΔT fixes', 'con k, A y ΔT fijos', 'عند ثبات k وA وΔT', 'con k, A e ΔT fissi', 'כאשר k, A ו־ΔT קבועים')},
             scope=[six('steady conduction', 'conduction permanente', 'conducción estacionaria', 'التوصيل المستقر', 'conduzione stazionaria', 'הולכה במצב מתמיד'), six('through one plane wall', 'à travers une seule paroi plane', 'a través de una sola pared plana', 'عبر جدار مستوٍ واحد', 'attraverso una sola parete piana', 'דרך קיר מישורי יחיד'),
                    six('q = kAΔT/L', *['q = kAΔT/L'] * 5), six('the heat flow', 'du flux de chaleur', 'del flujo de calor', 'تدفق الحرارة', 'del flusso di calore', 'מזרימת החום'), six('a wall', 'une paroi', 'una pared', 'جدار', 'una parete', 'קיר')],
             wrong=[('a second layer with the same resistance stays', lambda: (.1 + .1) / (.2 + .1))]), RAD],
    ('Spacecraft_Design', 'tk-prop'): [
        dict(law=flux, vary='r', symbol='r', powers=1, fixed={('P',): six('at a fixed solar output', 'à puissance solaire émise fixe', 'con una emisión solar fija', 'عند ثبات القدرة التي تشعها الشمس', 'con un’emissione solare fissa', 'כאשר תפוקת השמש קבועה')},
             scope=[six('the solar flux S', 'le flux solaire S', 'el flujo solar S', 'التدفق الشمسي S', 'il flusso solare S', 'שטף השמש S'), six('per unit area facing it', 'par unité de surface qui lui fait face', 'por unidad de área orientada hacia él', 'لكل وحدة مساحة مواجهة لها', 'per unità di area rivolta verso di esso', 'ליחידת שטח הפונה אליה'),
                    six('of the flux', 'du flux', 'del flujo', 'التدفق', 'del flusso', 'מהשטף'), six('from the Sun', 'au Soleil', 'al Sol', 'عن الشمس', 'dal Sole', 'מהשמש')],
             wrong=[('power on a panel turned from 0° to 60° as well', lambda: .25 * math.cos(math.pi / 3))]), RAD],
    ('Probability_Statistics', 'tk-prop'): [
        dict(law=sem, vary='n', fixed={('sigma',): six('at a fixed σ', 'à σ fixe', 'con σ fija', 'عند ثبات σ', 'con σ fissa', 'כאשר σ קבועה')},
             scope=[six('independent observations', 'observations indépendantes', 'observaciones independientes', 'لمشاهدات مستقلة', 'osservazioni indipendenti', 'לתצפיות בלתי תלויות'), six('from one population', 'd’une même population', 'de una misma población', 'من مجتمع إحصائي واحد', 'da una stessa popolazione', 'מאוכלוסייה אחת'),
                    six('with a finite variance σ²', 'de variance finie σ²', 'con varianza finita σ²', 'ذي تباين منتهٍ σ²', 'con varianza finita σ²', 'בעלת שונות סופית σ²'), six('the standard error of a mean is σ/√n', 'l’erreur type d’une moyenne est σ/√n', 'el error estándar de una media es σ/√n', 'الخطأ المعياري للمتوسط هو σ/√n', 'l’errore standard di una media è σ/√n', 'שגיאת התקן של ממוצע היא σ/√n'),
                    six('as many observations', 'plus d’observations', 'más observaciones', 'المشاهدات', 'le osservazioni', 'תצפיות')],
             wrong=[('variances 1, then 1, 9, 9, 9', lambda: math.sqrt(28) / 4), ('observations with correlation 0.5, 1 then 4', lambda: math.sqrt((1 + 3 * .5) / 4))])],
    ('Propulsion', 'tk-prop'): [
        dict(law=thrust, vary='mdot', symbol='ṁ', powers=1, fixed={('Ve', 'V0'): six('at fixed Ve and V₀', 'à Ve et V₀ fixes', 'con Ve y V₀ fijas', 'عند ثبات Ve وV₀', 'con Ve e V₀ fisse', 'כאשר Ve ו־V₀ קבועות'),
                                                                   ('dp', 'Ae'): six('only when the pressure term is zero (pe = p₀, a matched nozzle)', 'seulement si le terme de pression est nul (pe = p₀, tuyère adaptée)', 'solo cuando el término de presión es cero (pe = p₀, tobera adaptada)',
                                                                                     'فقط عندما يكون حدّ الضغط صفرًا (pe = p₀، فوهة متوافقة)', 'solo quando il termine di pressione è nullo (pe = p₀, ugello adattato)', 'רק כשאיבר הלחץ הוא אפס (pe = p₀, נחיר מותאם)')},
             zero={'dp': 2e4, 'Ae': None}, scope=[six(F_, *[F_] * 5), six('with the small fuel flow neglected', 'en négligeant le faible débit de carburant', 'sin contar el pequeño flujo de combustible', 'مع إهمال تدفق الوقود الصغير', 'trascurando la piccola portata di combustibile', 'בהזנחת ספיקת הדלק הקטנה'),
                    six('V₀ is the flight speed and p₀ the outside pressure', 'V₀ est la vitesse de vol et p₀ la pression extérieure', 'V₀ es la velocidad de vuelo y p₀ la presión exterior', 'V₀ سرعة الطيران وp₀ الضغط الخارجي', 'V₀ è la velocità di volo e p₀ la pressione esterna', 'V₀ היא מהירות הטיסה ו־p₀ הלחץ החיצוני')],
             wrong=[('a pressure term of 20 kN that stays, flow doubled', lambda: thrust(200, 500, 250, 2e4, 1) / thrust(100, 500, 250, 2e4, 1))]),
        dict(law=exhaust, vary='T0', symbol='T₀', powers=1, also={'M': 'M'}, fixed={('gam', 'pr'): six('for the same γ and pressure ratio', 'pour les mêmes γ et rapport de pressions', 'para el mismo γ y la misma relación de presiones', 'عند γ ونسبة الضغط نفسيهما', 'per lo stesso γ e lo stesso rapporto di pressioni', 'באותו γ ובאותו יחס לחצים')},
             scope=[six('For a perfect gas', 'Pour un gaz parfait', 'Para un gas perfecto', 'وللغاز المثالي', 'Per un gas perfetto', 'בגז אידיאלי'), six('ideal exhaust speed', 'la vitesse d’éjection idéale', 'la velocidad ideal de escape', 'سرعة العادم المثالية', 'la velocità ideale di scarico', 'מהירות הפליטה האידיאלית'),
                    six('T₀ the total temperature and M the molar mass', 'T₀ la température totale et M la masse molaire', 'T₀ la temperatura total y M la masa molar', 'T₀ درجة الحرارة الكلية وM الكتلة المولية', 'T₀ la temperatura totale e M la massa molare', 'T₀ היא הטמפרטורה הכוללת ו־M המסה המולרית')]),
        dict(law=jetnoise, vary='V', symbol='V', powers=1, fixed={('A', 'rho'): six('of the same size and density', 'de mêmes taille et masse volumique', 'del mismo tamaño y densidad', 'ذات الحجم والكثافة نفسيهما', 'della stessa dimensione e densità', 'בעלי אותו גודל ואותה צפיפות'),
                                                                  ('air',): six('in the same surrounding air', 'dans le même air ambiant', 'en el mismo aire circundante', 'في الهواء المحيط نفسه', 'nella stessa aria circostante', 'באותו אוויר סביבתי')},
             scope=[six('subsonic jets', 'jets subsoniques', 'chorros subsónicos', 'للنفاثات دون الصوتية', 'getti subsonici', 'בסילונים תת־קוליים'), six('jet noise power', 'la puissance du bruit de jet', 'la potencia del ruido del chorro', 'قدرة ضجيج النفث', 'la potenza del rumore del getto', 'הספק רעש הסילון')])],
    ('Sustainable_Aviation', 'tk-prop'): [
        dict(law=co2, vary='m', powers=1, words=six('the mass of fuel burned', 'la masse de carburant brûlée', 'la masa de combustible quemada', 'كتلة الوقود المحروقة', 'la massa di carburante bruciata', 'מסת הדלק שנשרף'),
             fixed={('ef',): six('one type of fuel', 'd’un même type de carburant', 'un mismo tipo de combustible', 'نوع واحد من الوقود', 'di uno stesso tipo di carburante', 'סוג אחד של דלק')},
             scope=[six('from burning', 'de la combustion', 'de quemar', 'الناتج من حرق', 'della combustione', 'משריפת'), six('making the fuel is not counted', 'la production du carburant n’est pas comptée', 'no se cuenta la producción del combustible', 'ولا يُحسب إنتاج الوقود', 'la produzione del carburante non è contata', 'ייצור הדלק אינו נספר')]),
        dict(law=cdi, vary='AR', fixed={('CL', 'e'): six('at fixed CL and e', 'à CL et e fixes', 'con CL y e fijos', 'عند ثبات CL وe', 'con CL ed e fissi', 'כאשר CL ו־e קבועים')},
             scope=[six('The induced drag coefficient is CDi = CL²/(πeAR)', 'Le coefficient de traînée induite est CDi = CL²/(πeAR)', 'El coeficiente de resistencia inducida es CDi = CL²/(πeAR)', 'ومعامل السحب المستحث هو CDi = CL²/(πeAR)', 'Il coefficiente di resistenza indotta è CDi = CL²/(πeAR)', 'מקדם הגרר המושרה הוא CDi = CL²/(πeAR)'),
                    six('the aspect ratio', 'un allongement', 'de alargamiento', 'نسبة الباع', 'dell’allungamento', 'יחס ממדים'), six('half the coefficient', 'la moitié du coefficient', 'la mitad del coeficiente', 'نصف المعامل', 'metà del coefficiente', 'חצי מהמקדם')]),
        dict(law=induced, vary='AR', given=2, fixed={('rho', 'V', 'S'): six('if air density, speed and wing area also stay fixed', 'si la masse volumique de l’air, la vitesse et la surface alaire restent également fixes', 'si la densidad del aire, la velocidad y la superficie alar siguen fijas',
                                                                           'إذا ثبتت كذلك كثافة الهواء والسرعة ومساحة الجناح', 'se densità dell’aria, velocità e superficie alare restano fisse', 'אם צפיפות האוויר, המהירות ושטח הכנף נשארים קבועים')},
             page_fixed={('CL', 'e'): six('at fixed CL and e', 'à CL et e fixes', 'con CL y e fijos', 'عند ثبات CL وe', 'con CL ed e fissi', 'כאשר CL ו־e קבועים')},
             scope=[six('The induced drag force', 'La force de traînée induite', 'La fuerza de resistencia inducida', 'قوة السحب المستحث', 'la forza di resistenza indotta', 'כוח הגרר המושרה'), six('only if', 'que si', 'solo si', 'إلا إذا', 'solo se', 'רק אם')],
             wrong=[('airspeed doubled as well', lambda: ratio(induced, AR=2, V=2))])],
    ('Avionics_Systems_Engineering', 'tk-prop'): [
        dict(law=drift, vary='t', fixed={('b',): six('at a fixed b', 'à b fixe', 'con b fijo', 'عند ثبات b', 'con b fisso', 'כאשר b קבועה')},
             scope=[six('a constant accelerometer bias b', 'un biais constant b d’accéléromètre', 'un sesgo constante b del acelerómetro', 'انحياز ثابت b في مقياس التسارع', 'un bias costante b dell’accelerometro', 'הטיה קבועה b של מד תאוצה'), six('with no starting error', 'sans erreur initiale', 'sin error inicial', 'من دون خطأ ابتدائي', 'senza errore iniziale', 'בלי שגיאה התחלתית'),
                    six('over a short time t', 'sur une courte durée t', 'durante un tiempo t corto', 'خلال زمن قصير t', 'per un tempo t breve', 'לאורך זמן קצר t'), six('½bt²', *['½bt²'] * 5)],
             wrong=[('a starting speed error of 0.05 m/s', lambda: (.05 * 100 + drift(.01, 100)) / (.05 * 10 + drift(.01, 10)))]),
        dict(law=pairs, vary='n', symbol='n', powers=1, large=1e6, fixed={}, scope=[six('n(n − 1)/2', *['n(n − 1)/2'] * 5), six('when n is large', 'quand n est grand', 'cuando n es grande', 'عندما تكون n كبيرة', 'quando n è grande', 'כאשר n גדול'), six('roughly', 'à peu près', 'más o menos', 'تقريبًا', 'all’incirca', 'בערך')],
             wrong=[('2 parts, then 4', lambda: pairs(4) / pairs(2))])],
    ('Numerical_Methods', 'tk-prop'): [
        dict(law=second, vary='h', symbol='h', powers=1, fixed={('c',): six('for a smooth problem', 'pour un problème régulier', 'para un problema suave', 'في مسألة ملساء', 'per un problema regolare', 'בבעיה חלקה')},
             scope=[six('while h is small', 'tant que h est petit', 'mientras h sea pequeño', 'ما دام h صغيرًا', 'finché h è piccolo', 'כל עוד h קטן'), six('rounding errors are negligible', 'les erreurs d’arrondi sont négligeables', 'los errores de redondeo sean despreciables', 'وأخطاء التقريب مهملة', 'gli errori di arrotondamento sono trascurabili', 'ושגיאות העיגול זניחות'),
                    six('second-order method', 'méthode du second ordre', 'método de segundo orden', 'طريقة من الرتبة الثانية', 'metodo del secondo ordine', 'שיטה מסדר שני'), six('about 1/4', 'environ 1/4', 'cerca de 1/4', 'نحو 1/4', 'circa 1/4', 'לכ־1/4')],
             wrong=[('rounding error 1e-6/h', lambda: (second(2, .005) + 1e-6 / .005) / (second(2, .01) + 1e-6 / .01))])],
    ('Orbital_Mechanics', 'tk-prop'): [
        dict(law=period, vary='a', symbol='a', powers=1, fixed={('GM',): six('around the same central body', 'autour du même corps central', 'alrededor del mismo cuerpo central', 'حول الجسم المركزي نفسه', 'intorno allo stesso corpo centrale', 'סביב אותו גוף מרכזי')},
             scope=[six('a small satellite', 'un petit satellite', 'un satélite pequeño', 'لقمر صناعي صغير', 'un piccolo satellite', 'לוויין קטן'), six('two-body orbit', 'orbite à deux corps', 'órbita de dos cuerpos', 'مدار جسمين', 'orbita a due corpi', 'מסלול של שני גופים'), six('the period T', 'la période T', 'el periodo T', 'الدور T', 'il periodo T', 'זמן המחזור T')])],
    ('Aerospace_Structures', 'tk-prop'): [
        dict(law=euler, vary='L', symbol='L', powers=1, fixed={('E', 'I', 'K'): six('only at a fixed E, I and end condition', 'seulement à E, I et conditions d’extrémité fixes', 'solo con E, I y condición de extremos fijos', 'فقط عند ثبات E وI وتثبيت الأطراف', 'solo con E, I e vincoli alle estremità fissi', 'רק כאשר E, I ותנאי הקצה קבועים')},
             scope=[six('slender column', 'colonne élancée', 'columna esbelta', 'للعمود النحيف', 'colonna snella', 'עמוד תמיר'), six('elastic buckling load', 'charge de flambement élastique', 'carga de pandeo elástico', 'حمل الانبعاج المرن', 'carico critico elastico', 'עומס הקריסה האלסטית')])],
    ('Aircraft_Performance', 'tk-prop'): [
        dict(law=drag, vary='V', symbol='V', powers=1, fixed={('CD', 'rho', 'S'): six('only at a fixed CD, density and wing area', 'seulement à CD, masse volumique et surface alaire fixes', 'solo con CD, densidad y superficie alar fijos', 'فقط عند ثبات CD والكثافة ومساحة الجناح', 'solo con CD, densità e superficie alare fissi', 'רק כאשר CD, הצפיפות ושטח הכנף קבועים')},
             scope=[six('drag', 'la traînée', 'la resistencia', 'السحب', 'la resistenza', 'הגרר')], wrong=[('speed doubled while CD rises by two thirds', lambda: ratio(drag, V=2, CD=5 / 3))])]}

# the shared scaling panel: question and answer together
SHARED = [
    (('ex', 0), dict(law=wind, vary='v', speeds=True, fixed={('rho', 'A', 'cp'): six('while the air density and the area stay the same', 'à masse volumique de l’air et aire constantes', 'con la misma densidad del aire y la misma área', 'مع ثبات كثافة الهواء والمساحة', 'a parità di densità dell’aria e di area', 'וצפיפות האוויר והשטח אינם משתנים')}, scope=[])),
    (('ex', 1), dict(law=gravity, vary='r', inverse=True, fixed={('GM',): six('Earth', 'la Terre', 'la Tierra', 'الأرض', 'la Terra', 'לכדור הארץ')}, scope=[six('as a sphere', 'à une sphère', 'como una esfera', 'كرة', 'una sfera', 'ככדור'), six('from its center', 'de son centre', 'de su centro', 'من مركزها', 'dal suo centro', 'ממרכזו'),
                   six('one Earth radius above the surface', 'un rayon terrestre au-dessus de la surface', 'un radio terrestre sobre la superficie', 'نصف قطر أرضي واحد فوق السطح', 'un raggio terrestre sopra la superficie', 'רדיוס ארץ אחד מעל פני השטח')])),
    (('pr', 0), dict(law=pendulum, vary='L', fixed={('g',): six('in the same place', 'au même endroit', 'en el mismo lugar', 'في المكان نفسه', 'nello stesso luogo', 'באותו מקום')}, scope=[six('small swings', 'petites oscillations', 'oscilaciones pequeñas', 'تأرجحات صغيرة', 'piccole oscillazioni', 'בתנודות קטנות'), six('simple pendulum', 'pendule simple', 'péndulo simple', 'بندول بسيط', 'pendolo semplice', 'מטוטלת פשוטה')])),
    (('pr', 2), dict(law=turbine, vary='r', fixed={('rho', 'v'): six('in the same wind and air', 'dans le même vent et le même air', 'con el mismo viento y el mismo aire', 'في الرياح نفسها والهواء نفسه', 'con lo stesso vento e la stessa aria', 'באותה רוח ובאותו אוויר'),
                                                   ('cp',): six('at the same power coefficient', 'avec le même coefficient de puissance', 'el mismo coeficiente de potencia', 'وبمعامل القدرة نفسه', 'lo stesso coefficiente di potenza', 'ועם אותו מקדם הספק')}, scope=[])),
    (('pr', 3), dict(law=spring, vary='m', fixed={('k',): six('the spring stays the same', 'sans changer le ressort', 'sin cambiar el resorte', 'ولا يتغير النابض', 'la molla resta la stessa', 'והקפיץ אינו משתנה')}, scope=[six('ideal spring', 'ressort idéal', 'resorte ideal', 'بنابض مثالي', 'molla ideale', 'קפיץ אידיאלי')])),
    (('mk', 0), dict(law=gravity, vary='r', fixed={('GM',): six('Outside a spherical body', 'l’extérieur d’un corps sphérique', 'Fuera de un cuerpo esférico', 'خارج جسم كروي', 'l’esterno di un corpo sferico', 'מחוץ לגוף כדורי')}, scope=[six('from its center', 'à son centre', 'a su centro', 'عن مركزه', 'dal centro', 'ממרכזו')]))]


def clean(x):
    return re.sub(r'\s+', ' ', x.replace('\u00a0', ' ')).strip()


def has(t, phrase):
    return clean(phrase).lower() in t.lower()


def split_factors(t, lang, claims):
    """which factor words belong to which claim: two each, one where the change was named before, none where only a power is given"""
    f, out = [v for _, v in factors(t, lang)], []
    for c in claims:
        n = c.get('n', 1 if 'given' in c or 'speeds' in c or 'inverse' in c else 2)
        out.append(f[:n]); f = f[n:]
    return out, f


def law_problems(c):
    """the law against its own list of conditions, whatever the page says"""
    out = []; args = set(inspect.signature(c['law']).parameters) - {c['vary']} - set(c.get('also', {}))
    named = {v for d in (c['fixed'], c.get('page_fixed', {})) for k in d for v in k}
    if args != named:
        out.append(f'{c["law"].__name__}: quantities without a stated condition: {", ".join(sorted(args ^ named))}')
    right = ratio(c['law'], **{c['vary']: 2})
    for v in named:
        z = c.get('zero', {})
        if v in z:
            continue
        if abs(ratio(c['law'], **{c['vary']: 2, v: 1.5}) / right - 1) < 1e-6:
            out.append(f'{c["law"].__name__}: {v} makes no difference, so the condition is not needed')
    return out


def problems(text, lang, claims, shared=False):
    """everything wrong with one paragraph, read as it stands on the page"""
    t = clean(text); out = []; used = 0
    want = [dict(c, n=0) if c.get('powers') and c['law'] in POWER_ONLY else c for c in claims]
    groups, left = split_factors(t, lang, want)
    if left:
        out.append(f'factor words that no statement accounts for: {left}')
    signs = re.findall(r'∝ (√\([^)]*\)|1/[A-Za-z][²³]?|a\^1\.5|\S+)', t)
    for c, f in zip(want, groups):
        name = c['law'].__name__
        if c.get('speeds'):
            a, b = (float(x) for x in re.findall(r'(\d+) m/s', t)[:2]); f = [b / a] + f
        k, res = (([c['given']] + f + [None])[:2] if 'given' in c else (f * 2)[:2] if 'inverse' in c else (f + [None, None])[:2])
        spot = t
        if c.get('n') != 0:
            if k is None or res is None:
                out.append(f'{name}: the change or its result is not said in words this gate knows'); continue
            if c.get('inverse'):   # the answer is the distance, r = 2R
                m = re.search(r'r = (\d+)R', t); val, res = ratio(c['law'], **{c['vary']: float(m[1]) if m else 1}), k
            else:
                val = ratio(c['law'], **{c['vary']: k})
            if abs(val / res - 1) > (.02 if name == 'pairs' else 1e-6):
                out.append(f'{name}: the page says {c["vary"]} × {k:g} gives {res:g}; the law gives {val:g}')
        if c.get('powers'):
            if used >= len(signs):
                out.append(f'{name}: no ∝ found for it'); continue
            x = signs[used].rstrip('.,;:،'); used += 1
            if 'words' in c:
                if not has(t, '∝ ' + c['words'][lang]):
                    out.append(f'{name}: ∝ is not followed by "{c["words"][lang]}"')
            else:
                p = power(x); syms = {c['symbol']: c['vary'], **{s: v for v, s in c.get('also', {}).items()}}
                if p is None or set(p) != set(syms):
                    out.append(f'{name}: ∝ {x} is not a power of {", ".join(syms)}')
                else:
                    for s, e in p.items():
                        base = {c['vary']: c['large'] / BASE[c['vary']]} if 'large' in c else {}
                        got = math.log(ratio(c['law'], **{**base, syms[s]: base.get(syms[s], 1) * 2}) / ratio(c['law'], **base), 2)
                        if abs(got - e) > 1e-3:
                            out.append(f'{name}: the page says {s} to the power {e:g}; the law gives {got:g}')
        if not shared:   # conditions stand in the same sentence as the statement
            key = [p[lang] for p in list(c['fixed'].values()) + c['scope'][:1]]
            spot = max(sentences(t), key=lambda s: sum(has(s, x) for x in key + [p[lang] for p in c['scope']]))
        for v, p in c['fixed'].items():
            if not has(spot, p[lang]):
                out.append(f'{name}: {", ".join(v)} not said to be fixed: "{p[lang]}"')
        for p in c['scope']:
            if not has(spot, p[lang]):
                out.append(f'{name}: missing "{p[lang]}"')
        for p in list(c.get('page_fixed', {}).values()) + c.get('page', []):
            if not has(t, p[lang]):
                out.append(f'{name}: missing on the page "{p[lang]}"')
    if used != len(signs):
        out.append(f'∝ signs that no statement accounts for: {signs[used:]}')
    return out


POWER_ONLY = (thrust, exhaust, jetnoise, co2, pairs, euler, drag)   # stated with ∝ only, no factor in words


def counter(c):
    """(case, its factor, the factor on the page) for each case the conditions leave out"""
    k = {'slab': 2, 'emitted': 2, 'flux': 2, 'sem': 4, 'thrust': 2, 'induced': 2, 'drift': 10, 'pairs': 2, 'second': .5, 'drag': 2}.get(c['law'].__name__, 2)
    right = ratio(c['law'], **{c['vary']: k}) if c['law'] is not pairs else 4
    return [(n, f(), right) for n, f in c.get('wrong', [])]


# factor words in the other course paragraphs, which state no proportion: each is tied to a number that gate.py works out (OWN)
PLAIN = {('Sustainable_Aviation', 'tk-explog'): 1}   # doubling the sound power adds about 3 dB
TERMS = ('doubling times', 'temps de doublement', 'tiempos de duplicación', 'time to half amplitude', 'نصف المطال', 'tempo di dimezzamento', 'חצי משרעת')   # names of a quantity, not factors


def plain_problems(text, lang, page, pid):
    t = clean(text)
    for x in TERMS:
        t = t.replace(x, '')
    n = len(factors(re.sub(r'\d+\^\S+|\^\([^)]*\)', '', t), lang)); out = []
    if '∝' in t:
        out.append('a ∝ with no statement in claims.py')
    if n != PLAIN.get((page, pid), 0):
        out.append(f'{n} factor words, {PLAIN.get((page, pid), 0)} expected')
    return out
