"""Calculus I–II Toolkit for Calculus III: 10 panels, each with 2 worked examples, 4 practice problems, 1 mistake and a textbook line.
Three panels (substitution, the Fundamental Theorem, trigonometric identities) are shared word for word with the Calculus II page.
Every answer below was worked by hand and checked by differentiating or substituting back (Dec 13 2026)."""
import copy
from calc2_plus.toolkit import PANELS as _P2
from .common import T, DIFF, FIND

_C2 = {p['id']: p for p in _P2}


def _reuse(pid, read):
    p = copy.deepcopy(_C2[pid])
    p['read'] = read
    return p


_derivs = copy.deepcopy(_C2['tk-derivs'])
_derivs['explain'][0] = T(
    'A partial derivative is an ordinary derivative taken while the other variables are held fixed, so Calculus III uses every Calculus I rule again. The power, product, quotient and chain rules must be automatic.',
    'Une dérivée partielle est une dérivée ordinaire prise en gardant les autres variables fixes : l’Analyse III réutilise donc toutes les règles de l’Analyse I. Les règles de la puissance, du produit, du quotient et de la composée doivent devenir automatiques.',
    'Una derivada parcial es una derivada ordinaria tomada con las demás variables fijas, así que Cálculo III vuelve a usar todas las reglas de Cálculo I. Las reglas de la potencia, del producto, del cociente y de la cadena deben ser automáticas.',
    'المشتقة الجزئية مشتقة عادية تُحسب مع تثبيت المتغيرات الأخرى، ولذلك يعيد التفاضل والتكامل 3 استخدام كل قواعد التفاضل والتكامل 1. يجب أن تصبح قواعد القوة والضرب والقسمة والسلسلة تلقائية.',
    'Una derivata parziale è una derivata ordinaria calcolata tenendo fisse le altre variabili, quindi Analisi III riusa tutte le regole di Analisi I. Le regole della potenza, del prodotto, del quoziente e della catena devono diventare automatiche.',
    'נגזרת חלקית היא נגזרת רגילה שמחושבת כשהמשתנים האחרים קבועים, ולכן חשבון אינפיניטסימלי 3 משתמש שוב בכל כללי חשבון אינפיניטסימלי 1. כללי החזקה, המכפלה, המנה והשרשרת צריכים להיות אוטומטיים.')
_derivs['examples'] = [
    dict(q=DIFF('y = x² sin(3x)'), steps=['y′ = 2x·sin(3x) + x²·3cos(3x)'], a='y′ = 2x sin(3x) + 3x² cos(3x)'),
    dict(q=DIFF('y = √(1 + t²)'), steps=['y′ = ½(1 + t²)^(−1/2) · 2t'], a='y′ = t/√(1 + t²)')]
_CH = T('Chain rule: the inside is {x}.', 'Dérivée composée : l’intérieur est {x}.', 'Regla de la cadena: el interior es {x}.', 'قاعدة السلسلة: الداخل هو {x}.', 'Regola della catena: l’interno è {x}.', 'כלל השרשרת: הפנימית היא {x}.')


def _ch(x):
    return {k: v.format(x=x) for k, v in _CH.items()}


_derivs['practice'] = [
    ('d/dx e^(5x)', _ch('5x'), '5e^(5x)'),
    ('d/dx cos(x²)', _ch('x²'), '−2x sin(x²)'),
    ('d/dx [x/(x² + 1)]', T('Quotient rule: (bottom·top′ − top·bottom′)/bottom².', 'Règle du quotient : (bas·haut′ − haut·bas′)/bas².', 'Regla del cociente: (abajo·arriba′ − arriba·abajo′)/abajo².', 'قاعدة القسمة: (المقام·مشتقة البسط − البسط·مشتقة المقام)/المقام².', 'Regola del quoziente: (sotto·sopra′ − sopra·sotto′)/sotto².', 'כלל המנה: (מכנה·נגזרת המונה − מונה·נגזרת המכנה)/מכנה².'),
     '((x² + 1) − x·2x)/(x² + 1)² = (1 − x²)/(x² + 1)²'),
    ('d/dx ln(cos x)', _ch('cos x'), '(1/cos x)(−sin x) = −tan x')]

_anti = copy.deepcopy(_C2['tk-antideriv'])
_anti['explain'][0] = T(
    'Every double, triple and line integral in Calculus III ends as ordinary one-variable integrals, done one at a time. The basic antiderivatives (powers, 1/x, eˣ, sin, cos, sec² and 1/(1 + x²)) must be known by sight.',
    'Chaque intégrale double, triple ou curviligne de l’Analyse III se ramène à des intégrales ordinaires à une variable, calculées l’une après l’autre. Les primitives usuelles (puissances, 1/x, eˣ, sin, cos, sec² et 1/(1 + x²)) doivent se reconnaître d’un coup d’œil.',
    'Toda integral doble, triple o de línea de Cálculo III termina en integrales ordinarias de una variable, que se calculan una por una. Las antiderivadas básicas (potencias, 1/x, eˣ, sin, cos, sec² y 1/(1 + x²)) deben reconocerse a simple vista.',
    'كل تكامل ثنائي أو ثلاثي أو خطي في التفاضل والتكامل 3 ينتهي إلى تكاملات عادية بمتغير واحد تُحسب واحدًا تلو الآخر. يجب أن تعرف الدوال الأصلية الأساسية (القوى و1/x وeˣ وsin وcos وsec² و1/(1 + x²)) من النظرة الأولى.',
    'Ogni integrale doppio, triplo o di linea di Analisi III si riduce a integrali ordinari in una variabile, calcolati uno alla volta. Le primitive fondamentali (potenze, 1/x, eˣ, sin, cos, sec² e 1/(1 + x²)) vanno riconosciute a colpo d’occhio.',
    'כל אינטגרל כפול, משולש או קווי בחשבון אינפיניטסימלי 3 מסתיים באינטגרלים רגילים במשתנה אחד, שמחושבים אחד אחרי השני. את הפונקציות הקדומות הבסיסיות (חזקות, 1/x,‏ eˣ,‏ sin,‏ cos,‏ sec² ו־1/(1 + x²)) צריך לזהות במבט.')
# the old practice 3 points at "the first panel, practice problem 3" (arctan), which this toolkit's first panel does not have
_anti['practice'][2] = ('∫ dx/(1 + x²)', T('Which function has derivative 1/(1 + x²)?', 'Quelle fonction a pour dérivée 1/(1 + x²) ?', '¿Qué función tiene derivada 1/(1 + x²)?', 'ما الدالة التي مشتقتها 1/(1 + x²)؟', 'Quale funzione ha derivata 1/(1 + x²)?', 'לאיזו פונקציה הנגזרת היא 1/(1 + x²)?'), 'arctan x + C')

PANELS = [
_derivs,
_anti,
_reuse('tk-usub', ('v2', '1.5')),
_reuse('tk-ftc', ('v2', '1.3')),

dict(id='tk-parts', read=('v2', '3.1'),
 short=T('integration by parts', 'l’intégration par parties', 'la integración por partes', 'التكامل بالتجزئة', 'l’integrazione per parti', 'אינטגרציה בחלקים'),
 title=T('Integration by parts', 'Intégration par parties', 'Integración por partes', 'التكامل بالتجزئة', 'Integrazione per parti', 'אינטגרציה בחלקים'),
 explain=[T('When the integrand is a product such as x·eˣ or x·sin x, choose u to be the factor that gets simpler when you differentiate it, and dv the rest. Then ∫u dv = uv − ∫v du.',
            'Quand la fonction à intégrer est un produit comme x·eˣ ou x·sin x, choisissez pour u le facteur qui se simplifie quand on le dérive, et pour dv le reste. Alors ∫u dv = uv − ∫v du.',
            'Cuando el integrando es un producto como x·eˣ o x·sin x, elige como u el factor que se simplifica al derivarlo y como dv el resto. Entonces ∫u dv = uv − ∫v du.',
            'عندما تكون الدالة المكاملة حاصل ضرب مثل x·eˣ أو x·sin x، اختر u العامل الذي يصبح أبسط عند اشتقاقه، وdv الباقي. عندئذ ∫u dv = uv − ∫v du.',
            'Quando la funzione integranda è un prodotto come x·eˣ o x·sin x, scegli come u il fattore che si semplifica derivandolo e come dv il resto. Allora ∫u dv = uv − ∫v du.',
            'כשהאינטגרנד הוא מכפלה כמו x·eˣ או x·sin x, בחרו בתור u את הגורם שנעשה פשוט יותר בגזירה, ובתור dv את השאר. אז ∫u dv = uv − ∫v du.'),
          T('In a definite integral, evaluate uv between the limits too: ∫ₐᵇ u dv = [uv]ₐᵇ − ∫ₐᵇ v du. Iterated integrals in Units 5 and 6 often need it for one of the inner integrals.',
            'Dans une intégrale définie, évaluez aussi uv entre les bornes : ∫ₐᵇ u dv = [uv]ₐᵇ − ∫ₐᵇ v du. Les intégrales itérées des unités 5 et 6 en ont souvent besoin pour une des intégrales intérieures.',
            'En una integral definida, evalúa también uv entre los límites: ∫ₐᵇ u dv = [uv]ₐᵇ − ∫ₐᵇ v du. Las integrales iteradas de las unidades 5 y 6 la necesitan a menudo en una de las integrales interiores.',
            'في التكامل المحدد احسب uv بين الحدين أيضًا: ∫ₐᵇ u dv = [uv]ₐᵇ − ∫ₐᵇ v du. وكثيرًا ما تحتاجها التكاملات المتكررة في الوحدتين 5 و6 في أحد التكاملات الداخلية.',
            'In un integrale definito valuta anche uv tra gli estremi: ∫ₐᵇ u dv = [uv]ₐᵇ − ∫ₐᵇ v du. Gli integrali iterati delle Unità 5 e 6 ne hanno spesso bisogno per uno degli integrali interni.',
            'באינטגרל מסוים חשבו גם את uv בין הגבולות: ∫ₐᵇ u dv = [uv]ₐᵇ − ∫ₐᵇ v du. אינטגרלים נשנים ביחידות 5 ו־6 צריכים את זה לעיתים קרובות באחד האינטגרלים הפנימיים.')],
 tex=r'\int u\,dv=uv-\int v\,du', textx='∫u dv = uv − ∫v du',
 examples=[dict(q=FIND('∫ x eˣ dx'), steps=['u = x, dv = eˣ dx ⇒ du = dx, v = eˣ', '∫ x eˣ dx = x eˣ − ∫ eˣ dx'], a='x eˣ − eˣ + C'),
           dict(q=FIND('∫₀^π x sin x dx'), steps=['u = x, dv = sin x dx ⇒ du = dx, v = −cos x', '[−x cos x]₀^π + ∫₀^π cos x dx', '= (−π·(−1) − 0) + [sin x]₀^π = π + 0'], a='π')],
 practice=[('∫ x cos x dx', 'u = x, dv = cos x dx', 'x sin x + cos x + C'),
           ('∫ ln x dx', 'u = ln x, dv = dx', 'x ln x − x + C'),
           ('∫₀¹ x e^(−x) dx', 'u = x, v = −e^(−x)', '[−x e^(−x)]₀¹ + ∫₀¹ e^(−x) dx = −1/e + (1 − 1/e) = 1 − 2/e ≈ 0.264'),
           ('∫ x² eˣ dx', T('Use parts twice, each time with u the power of x.', 'Intégrez deux fois par parties, chaque fois avec u la puissance de x.', 'Usa partes dos veces, cada vez con u la potencia de x.', 'استخدم التجزئة مرتين، وفي كل مرة اجعل u قوة x.', 'Usa le parti due volte, ogni volta con u la potenza di x.', 'השתמשו בחלקים פעמיים, ובכל פעם u היא החזקה של x.'), '(x² − 2x + 2)eˣ + C')],
 mistake=(T('Choosing u = eˣ and dv = x dx in ∫ x eˣ dx.', 'Choisir u = eˣ et dv = x dx dans ∫ x eˣ dx.', 'Elegir u = eˣ y dv = x dx en ∫ x eˣ dx.', 'اختيار u = eˣ وdv = x dx في ∫ x eˣ dx.', 'Scegliere u = eˣ e dv = x dx in ∫ x eˣ dx.', 'בחירה u = eˣ ו־dv = x dx ב־∫ x eˣ dx.'),
          T('That turns the new integral into ∫ (x²/2)eˣ dx, which is harder. Choose u = x, which gets simpler when differentiated.', 'La nouvelle intégrale devient ∫ (x²/2)eˣ dx, plus difficile. Choisissez u = x, qui se simplifie en dérivant.', 'La nueva integral pasa a ser ∫ (x²/2)eˣ dx, que es más difícil. Elige u = x, que se simplifica al derivar.', 'يصبح التكامل الجديد ∫ (x²/2)eˣ dx وهو أصعب. اختر u = x لأنه يصبح أبسط عند الاشتقاق.', 'Il nuovo integrale diventa ∫ (x²/2)eˣ dx, più difficile. Scegli u = x, che si semplifica derivando.', 'האינטגרל החדש הופך ל־∫ (x²/2)eˣ dx, שהוא קשה יותר. בחרו u = x, שנעשה פשוט יותר בגזירה.'))),

_reuse('tk-trigid', ('p2e', '7.3')),

dict(id='tk-param', read=('v2', '7.2'),
 short=T('parametric curves', 'les courbes paramétrées', 'las curvas paramétricas', 'المنحنيات الوسيطية', 'le curve parametriche', 'עקומות פרמטריות'),
 title=T('Parametric curves: slope and arc length', 'Courbes paramétrées : pente et longueur d’arc', 'Curvas paramétricas: pendiente y longitud de arco', 'المنحنيات الوسيطية: الميل وطول القوس', 'Curve parametriche: pendenza e lunghezza d’arco', 'עקומות פרמטריות: שיפוע ואורך קשת'),
 explain=[T('A parametric curve gives x and y as functions of one parameter t; in Calculus III a third coordinate z(t) joins them. The slope is dy/dx = (dy/dt)/(dx/dt) wherever dx/dt ≠ 0.',
            'Une courbe paramétrée donne x et y comme fonctions d’un paramètre t ; en Analyse III s’ajoute une troisième coordonnée z(t). La pente vaut dy/dx = (dy/dt)/(dx/dt) là où dx/dt ≠ 0.',
            'Una curva paramétrica da x e y como funciones de un parámetro t; en Cálculo III se añade una tercera coordenada z(t). La pendiente es dy/dx = (dy/dt)/(dx/dt) donde dx/dt ≠ 0.',
            'يعطي المنحنى الوسيطي x وy دالتين في وسيط واحد t، وفي التفاضل والتكامل 3 ينضم إليهما إحداثي ثالث z(t). الميل هو dy/dx = (dy/dt)/(dx/dt) حيثما كان dx/dt ≠ 0.',
            'Una curva parametrica dà x e y come funzioni di un parametro t; in Analisi III si aggiunge una terza coordinata z(t). La pendenza è dy/dx = (dy/dt)/(dx/dt) dove dx/dt ≠ 0.',
            'עקומה פרמטרית נותנת את x ואת y כפונקציות של פרמטר אחד t; בחשבון אינפיניטסימלי 3 מצטרפת קואורדינטה שלישית z(t). השיפוע הוא dy/dx = (dy/dt)/(dx/dt) בכל מקום שבו dx/dt ≠ 0.'),
          T('The arc length from t = a to t = b is ∫ₐᵇ √((dx/dt)² + (dy/dt)²) dt. Unit 2 adds (dz/dt)² under the root, and the line integrals of Unit 7 use the same ds.',
            'La longueur d’arc de t = a à t = b vaut ∫ₐᵇ √((dx/dt)² + (dy/dt)²) dt. L’unité 2 ajoute (dz/dt)² sous la racine, et les intégrales curvilignes de l’unité 7 utilisent le même ds.',
            'La longitud de arco de t = a a t = b es ∫ₐᵇ √((dx/dt)² + (dy/dt)²) dt. La Unidad 2 añade (dz/dt)² bajo la raíz, y las integrales de línea de la Unidad 7 usan el mismo ds.',
            'طول القوس من t = a إلى t = b هو ∫ₐᵇ √((dx/dt)² + (dy/dt)²) dt. تضيف الوحدة 2 الحد (dz/dt)² تحت الجذر، وتستخدم التكاملات الخطية في الوحدة 7 العنصر ds نفسه.',
            'La lunghezza d’arco da t = a a t = b è ∫ₐᵇ √((dx/dt)² + (dy/dt)²) dt. L’Unità 2 aggiunge (dz/dt)² sotto radice, e gli integrali di linea dell’Unità 7 usano lo stesso ds.',
            'אורך הקשת מ־t = a עד t = b הוא ∫ₐᵇ √((dx/dt)² + (dy/dt)²) dt. יחידה 2 מוסיפה (dz/dt)² מתחת לשורש, והאינטגרלים הקוויים של יחידה 7 משתמשים באותו ds.')],
 tex=r'\frac{dy}{dx}=\frac{dy/dt}{dx/dt},\qquad L=\int_a^b\sqrt{\left(\frac{dx}{dt}\right)^2+\left(\frac{dy}{dt}\right)^2}\,dt',
 textx='dy/dx = (dy/dt)/(dx/dt), L = ∫ₐᵇ √((dx/dt)² + (dy/dt)²) dt',
 examples=[dict(q=T('Find the slope of x = t², y = t³ at t = 2.', 'Calculez la pente de x = t², y = t³ en t = 2.', 'Halla la pendiente de x = t², y = t³ en t = 2.', 'أوجد ميل x = t²، y = t³ عند t = 2.', 'Calcola la pendenza di x = t², y = t³ in t = 2.', 'מצאו את השיפוע של x = t²,‏ y = t³ ב־t = 2.'),
                steps=['dx/dt = 2t = 4, dy/dt = 3t² = 12', 'dy/dx = 12/4'], a='3'),
           dict(q=T('Find the length of x = 3 cos t, y = 3 sin t, 0 ≤ t ≤ 2π.', 'Calculez la longueur de x = 3 cos t, y = 3 sin t, 0 ≤ t ≤ 2π.', 'Halla la longitud de x = 3 cos t, y = 3 sin t, 0 ≤ t ≤ 2π.', 'أوجد طول x = 3 cos t، y = 3 sin t، 0 ≤ t ≤ 2π.', 'Calcola la lunghezza di x = 3 cos t, y = 3 sin t, 0 ≤ t ≤ 2π.', 'מצאו את האורך של x = 3 cos t,‏ y = 3 sin t,‏ 0 ≤ t ≤ 2π.'),
                steps=['(dx/dt)² + (dy/dt)² = 9 sin²t + 9 cos²t = 9', 'L = ∫₀^(2π) 3 dt'], a='6π ≈ 18.85')],
 practice=[(T('Eliminate t: x = 2t + 1, y = t².', 'Éliminez t : x = 2t + 1, y = t².', 'Elimina t: x = 2t + 1, y = t².', 'احذف t: x = 2t + 1، y = t².', 'Elimina t: x = 2t + 1, y = t².', 'סלקו את t:‏ x = 2t + 1,‏ y = t².'),
            T('Solve the x-equation for t.', 'Résolvez l’équation en x pour t.', 'Despeja t de la ecuación de x.', 'حلّ معادلة x بالنسبة إلى t.', 'Ricava t dall’equazione di x.', 'בודדו את t ממשוואת x.'), 't = (x − 1)/2, y = (x − 1)²/4'),
           (T('Slope of x = cos t, y = sin t at t = π/4.', 'Pente de x = cos t, y = sin t en t = π/4.', 'Pendiente de x = cos t, y = sin t en t = π/4.', 'ميل x = cos t، y = sin t عند t = π/4.', 'Pendenza di x = cos t, y = sin t in t = π/4.', 'השיפוע של x = cos t,‏ y = sin t ב־t = π/4.'),
            'dy/dx = cos t/(−sin t)', '−1'),
           (T('Length of x = t, y = 2t, 0 ≤ t ≤ 3.', 'Longueur de x = t, y = 2t, 0 ≤ t ≤ 3.', 'Longitud de x = t, y = 2t, 0 ≤ t ≤ 3.', 'طول x = t، y = 2t، 0 ≤ t ≤ 3.', 'Lunghezza di x = t, y = 2t, 0 ≤ t ≤ 3.', 'האורך של x = t,‏ y = 2t,‏ 0 ≤ t ≤ 3.'),
            '√(1² + 2²) = √5', '3√5 ≈ 6.71'),
           (T('Eliminate t: x = eᵗ, y = e^(2t).', 'Éliminez t : x = eᵗ, y = e^(2t).', 'Elimina t: x = eᵗ, y = e^(2t).', 'احذف t: x = eᵗ، y = e^(2t).', 'Elimina t: x = eᵗ, y = e^(2t).', 'סלקו את t:‏ x = eᵗ,‏ y = e^(2t).'),
            'e^(2t) = (eᵗ)²', 'y = x², x > 0')],
 mistake=(T('dy/dx = (dx/dt)/(dy/dt).', 'dy/dx = (dx/dt)/(dy/dt).', 'dy/dx = (dx/dt)/(dy/dt).', 'dy/dx = (dx/dt)/(dy/dt).', 'dy/dx = (dx/dt)/(dy/dt).', 'dy/dx = (dx/dt)/(dy/dt).'),
          T('It is the other way up: dy/dx = (dy/dt)/(dx/dt).', 'C’est l’inverse : dy/dx = (dy/dt)/(dx/dt).', 'Es al revés: dy/dx = (dy/dt)/(dx/dt).', 'العكس هو الصحيح: dy/dx = (dy/dt)/(dx/dt).', 'È il contrario: dy/dx = (dy/dt)/(dx/dt).', 'זה הפוך: dy/dx = (dy/dt)/(dx/dt).'))),

dict(id='tk-polar', read=('v2', '7.3'),
 short=T('polar coordinates', 'les coordonnées polaires', 'las coordenadas polares', 'الإحداثيات القطبية', 'le coordinate polari', 'קואורדינטות קוטביות'),
 title=T('Polar coordinates', 'Coordonnées polaires', 'Coordenadas polares', 'الإحداثيات القطبية', 'Coordinate polari', 'קואורדינטות קוטביות'),
 explain=[T('A point can be named by its distance r from the origin and its angle θ from the positive x-axis: x = r cos θ, y = r sin θ and r² = x² + y². Polar double integrals in Unit 5 and cylindrical coordinates in Unit 6 build on this.',
            'Un point peut être repéré par sa distance r à l’origine et son angle θ avec l’axe des x positifs : x = r cos θ, y = r sin θ et r² = x² + y². Les intégrales doubles en polaires de l’unité 5 et les coordonnées cylindriques de l’unité 6 s’appuient là-dessus.',
            'Un punto puede nombrarse por su distancia r al origen y su ángulo θ desde el eje x positivo: x = r cos θ, y = r sin θ y r² = x² + y². Las integrales dobles en polares de la Unidad 5 y las coordenadas cilíndricas de la Unidad 6 se basan en esto.',
            'يمكن تسمية النقطة ببعدها r عن نقطة الأصل وبزاويتها θ مع محور x الموجب: x = r cos θ، y = r sin θ، r² = x² + y². وعلى ذلك تُبنى التكاملات الثنائية القطبية في الوحدة 5 والإحداثيات الأسطوانية في الوحدة 6.',
            'Un punto si può indicare con la distanza r dall’origine e l’angolo θ dal semiasse x positivo: x = r cos θ, y = r sin θ e r² = x² + y². Gli integrali doppi in coordinate polari dell’Unità 5 e le coordinate cilindriche dell’Unità 6 si basano su questo.',
            'אפשר לתאר נקודה לפי המרחק r שלה מהראשית והזווית θ שלה מציר x החיובי: x = r cos θ,‏ y = r sin θ ו־r² = x² + y². האינטגרלים הכפולים בקואורדינטות קוטביות ביחידה 5 והקואורדינטות הגליליות ביחידה 6 נשענים על זה.'),
          T('When you find θ from tan θ = y/x, check the quadrant: arctan only returns angles between −π/2 and π/2.',
            'Quand vous tirez θ de tan θ = y/x, vérifiez le quadrant : arctan ne renvoie que des angles entre −π/2 et π/2.',
            'Cuando obtengas θ de tan θ = y/x, comprueba el cuadrante: arctan solo da ángulos entre −π/2 y π/2.',
            'عندما تحسب θ من tan θ = y/x تحقّق من الربع: فالدالة arctan لا تعطي إلا زوايا بين −π/2 وπ/2.',
            'Quando ricavi θ da tan θ = y/x, controlla il quadrante: arctan restituisce solo angoli tra −π/2 e π/2.',
            'כשמוצאים את θ מתוך tan θ = y/x, בדקו את הרביע: arctan מחזיר רק זוויות בין −π/2 ל־π/2.')],
 tex=r'x=r\cos\theta,\quad y=r\sin\theta,\quad r^2=x^2+y^2,\quad \tan\theta=\frac{y}{x}', textx='x = r cos θ, y = r sin θ, r² = x² + y², tan θ = y/x',
 examples=[dict(q=T('Convert (r, θ) = (4, π/3) to Cartesian coordinates.', 'Convertissez (r, θ) = (4, π/3) en coordonnées cartésiennes.', 'Convierte (r, θ) = (4, π/3) a coordenadas cartesianas.', 'حوّل (r, θ) = (4, π/3) إلى إحداثيات ديكارتية.', 'Converti (r, θ) = (4, π/3) in coordinate cartesiane.', 'המירו את (r, θ) = (4, π/3) לקואורדינטות קרטזיות.'),
                steps=['x = 4 cos(π/3) = 4·½ = 2', 'y = 4 sin(π/3) = 4·(√3/2) = 2√3'], a='(2, 2√3)'),
           dict(q=T('Convert (x, y) = (−1, 1) to polar coordinates.', 'Convertissez (x, y) = (−1, 1) en coordonnées polaires.', 'Convierte (x, y) = (−1, 1) a coordenadas polares.', 'حوّل (x, y) = (−1, 1) إلى إحداثيات قطبية.', 'Converti (x, y) = (−1, 1) in coordinate polari.', 'המירו את (x, y) = (−1, 1) לקואורדינטות קוטביות.'),
                steps=['r = √(1 + 1) = √2', T('tan θ = −1 and the point is in quadrant II, so θ = 3π/4.', 'tan θ = −1 et le point est dans le 2e quadrant, donc θ = 3π/4.', 'tan θ = −1 y el punto está en el segundo cuadrante, así que θ = 3π/4.', 'tan θ = −1 والنقطة في الربع الثاني، إذن θ = 3π/4.', 'tan θ = −1 e il punto è nel secondo quadrante, quindi θ = 3π/4.', 'tan θ = −1 והנקודה ברביע השני, ולכן θ = 3π/4.')],
                a='(√2, 3π/4)')],
 practice=[(T('Convert (r, θ) = (2, π/2) to Cartesian.', 'Convertissez (r, θ) = (2, π/2) en cartésiennes.', 'Convierte (r, θ) = (2, π/2) a cartesianas.', 'حوّل (r, θ) = (2, π/2) إلى الإحداثيات الديكارتية.', 'Converti (r, θ) = (2, π/2) in cartesiane.', 'המירו את (r, θ) = (2, π/2) לקרטזיות.'), 'cos(π/2) = 0, sin(π/2) = 1', '(0, 2)'),
           (T('Convert (x, y) = (0, −3) to polar.', 'Convertissez (x, y) = (0, −3) en polaires.', 'Convierte (x, y) = (0, −3) a polares.', 'حوّل (x, y) = (0, −3) إلى الإحداثيات القطبية.', 'Converti (x, y) = (0, −3) in polari.', 'המירו את (x, y) = (0, −3) לקוטביות.'),
            T('The point is on the negative y-axis.', 'Le point est sur l’axe des y négatifs.', 'El punto está en el eje y negativo.', 'النقطة على محور y السالب.', 'Il punto è sul semiasse y negativo.', 'הנקודה נמצאת על ציר y השלילי.'), '(3, 3π/2), or (3, −π/2)'),
           (T('Write x² + y² = 9 in polar form.', 'Écrivez x² + y² = 9 en polaires.', 'Escribe x² + y² = 9 en forma polar.', 'اكتب x² + y² = 9 بالصيغة القطبية.', 'Scrivi x² + y² = 9 in forma polare.', 'כתבו את x² + y² = 9 בצורה קוטבית.'), 'x² + y² = r²', 'r = 3'),
           (T('Write r = 2 cos θ in Cartesian form.', 'Écrivez r = 2 cos θ en cartésiennes.', 'Escribe r = 2 cos θ en forma cartesiana.', 'اكتب r = 2 cos θ بالصيغة الديكارتية.', 'Scrivi r = 2 cos θ in forma cartesiana.', 'כתבו את r = 2 cos θ בצורה קרטזית.'),
            T('Multiply both sides by r.', 'Multipliez les deux membres par r.', 'Multiplica ambos lados por r.', 'اضرب الطرفين في r.', 'Moltiplica entrambi i membri per r.', 'הכפילו את שני האגפים ב־r.'), 'x² + y² = 2x, (x − 1)² + y² = 1')],
 mistake=(T('(−1, 1) has θ = arctan(−1) = −π/4.', '(−1, 1) a pour angle θ = arctan(−1) = −π/4.', '(−1, 1) tiene θ = arctan(−1) = −π/4.', 'للنقطة (−1, 1) الزاوية θ = arctan(−1) = −π/4.', '(−1, 1) ha θ = arctan(−1) = −π/4.', 'ל־(−1, 1) יש θ = arctan(−1) = −π/4.'),
          T('That angle points into quadrant IV. The point is in quadrant II, so θ = 3π/4.', 'Cet angle pointe vers le 4e quadrant. Le point est dans le 2e quadrant, donc θ = 3π/4.', 'Ese ángulo apunta al cuarto cuadrante. El punto está en el segundo, así que θ = 3π/4.', 'هذه الزاوية تشير إلى الربع الرابع، والنقطة في الربع الثاني، إذن θ = 3π/4.', 'Quell’angolo punta nel quarto quadrante. Il punto è nel secondo, quindi θ = 3π/4.', 'הזווית הזאת מצביעה לרביע הרביעי. הנקודה ברביע השני, ולכן θ = 3π/4.'))),

dict(id='tk-vec2', read=('p2e', '8.8'),
 short=T('vectors in the plane', 'les vecteurs du plan', 'los vectores en el plano', 'المتجهات في المستوى', 'i vettori nel piano', 'וקטורים במישור'),
 title=T('Vectors in the plane', 'Vecteurs du plan', 'Vectores en el plano', 'المتجهات في المستوى', 'Vettori nel piano', 'וקטורים במישור'),
 explain=[T('A vector has a length and a direction. In components v = ⟨a, b⟩ = a i + b j, and vectors are added and scaled component by component. Unit 1 extends all of this to three dimensions.',
            'Un vecteur a une longueur et une direction. En composantes v = ⟨a, b⟩ = a i + b j, et l’on additionne et multiplie les vecteurs composante par composante. L’unité 1 étend tout cela à trois dimensions.',
            'Un vector tiene longitud y dirección. En componentes v = ⟨a, b⟩ = a i + b j, y los vectores se suman y se escalan componente a componente. La Unidad 1 lleva todo esto a tres dimensiones.',
            'للمتجه طول واتجاه. بالمركبات v = ⟨a, b⟩ = a i + b j، وتُجمع المتجهات وتُضرب في أعداد مركبةً مركبة. وتمدّ الوحدة 1 كل ذلك إلى ثلاثة أبعاد.',
            'Un vettore ha una lunghezza e una direzione. In componenti v = ⟨a, b⟩ = a i + b j, e i vettori si sommano e si moltiplicano per uno scalare componente per componente. L’Unità 1 estende tutto questo a tre dimensioni.',
            'לווקטור יש אורך וכיוון. ברכיבים v = ⟨a, b⟩ = a i + b j, ומחברים וקטורים ומכפילים אותם בסקלר רכיב אחר רכיב. יחידה 1 מרחיבה את כל זה לשלושה ממדים.'),
          T('The length is |v| = √(a² + b²). Dividing a nonzero vector by its length gives the unit vector in the same direction.',
            'La longueur vaut |v| = √(a² + b²). Diviser un vecteur non nul par sa longueur donne le vecteur unitaire de même direction et de même sens.',
            'La longitud es |v| = √(a² + b²). Dividir un vector no nulo entre su longitud da el vector unitario con la misma dirección y sentido.',
            'الطول هو |v| = √(a² + b²). وقسمة متجه غير صفري على طوله تعطي متجه الوحدة في الاتجاه نفسه.',
            'La lunghezza è |v| = √(a² + b²). Dividere un vettore non nullo per la sua lunghezza dà il versore con la stessa direzione e lo stesso verso.',
            'האורך הוא |v| = √(a² + b²). חלוקה של וקטור שאינו אפס באורכו נותנת את וקטור היחידה באותו כיוון.')],
 tex=r'|\langle a,b\rangle|=\sqrt{a^2+b^2},\qquad \mathbf{u}=\frac{\mathbf{v}}{|\mathbf{v}|}', textx='|⟨a, b⟩| = √(a² + b²), u = v/|v|',
 examples=[dict(q=FIND('2u + v, u = ⟨3, −1⟩, v = ⟨−2, 4⟩'), steps=['2u = ⟨6, −2⟩', '2u + v = ⟨6 − 2, −2 + 4⟩'], a='⟨4, 2⟩'),
           dict(q=T('Find the unit vector in the direction of ⟨3, 4⟩.', 'Trouvez le vecteur unitaire de même direction que ⟨3, 4⟩.', 'Halla el vector unitario en la dirección de ⟨3, 4⟩.', 'أوجد متجه الوحدة في اتجاه ⟨3, 4⟩.', 'Trova il versore nella direzione di ⟨3, 4⟩.', 'מצאו את וקטור היחידה בכיוון של ⟨3, 4⟩.'),
                steps=['|⟨3, 4⟩| = √(9 + 16) = 5', '⟨3, 4⟩/5'], a='⟨3/5, 4/5⟩')],
 practice=[(T('The vector from P(1, 2) to Q(4, 6), and its length.', 'Le vecteur de P(1, 2) à Q(4, 6), et sa longueur.', 'El vector de P(1, 2) a Q(4, 6) y su longitud.', 'المتجه من P(1, 2) إلى Q(4, 6) وطوله.', 'Il vettore da P(1, 2) a Q(4, 6) e la sua lunghezza.', 'הווקטור מ־P(1, 2) אל Q(4, 6) והאורך שלו.'),
            T('Subtract P from Q.', 'Soustrayez P de Q.', 'Resta P de Q.', 'اطرح P من Q.', 'Sottrai P da Q.', 'החסירו את P מ־Q.'), '⟨3, 4⟩, length 5'),
           ('|⟨−5, 12⟩|', '√(25 + 144)', '13'),
           ('3⟨2, −1⟩ − ⟨1, 1⟩', '⟨6, −3⟩ − ⟨1, 1⟩', '⟨5, −4⟩'),
           (T('The unit vector along ⟨1, 1⟩.', 'Le vecteur unitaire selon ⟨1, 1⟩.', 'El vector unitario en la dirección de ⟨1, 1⟩.', 'متجه الوحدة في اتجاه ⟨1, 1⟩.', 'Il versore lungo ⟨1, 1⟩.', 'וקטור היחידה בכיוון ⟨1, 1⟩.'), '|⟨1, 1⟩| = √2', '⟨1/√2, 1/√2⟩ = ⟨√2/2, √2/2⟩')],
 mistake=(T('|⟨3, 4⟩| = 3 + 4 = 7.', '|⟨3, 4⟩| = 3 + 4 = 7.', '|⟨3, 4⟩| = 3 + 4 = 7.', '|⟨3, 4⟩| = 3 + 4 = 7.', '|⟨3, 4⟩| = 3 + 4 = 7.', '|⟨3, 4⟩| = 3 + 4 = 7.'),
          T('Length uses Pythagoras: √(3² + 4²) = 5.', 'La longueur se calcule avec Pythagore : √(3² + 4²) = 5.', 'La longitud usa Pitágoras: √(3² + 4²) = 5.', 'الطول يُحسب بمبرهنة فيثاغورس: √(3² + 4²) = 5.', 'La lunghezza usa Pitagora: √(3² + 4²) = 5.', 'האורך מחושב לפי פיתגורס: √(3² + 4²) = 5.'))),

dict(id='tk-det', read=('p2e', '9.8'),
 short=T('determinants', 'les déterminants', 'los determinantes', 'المحددات', 'i determinanti', 'דטרמיננטות'),
 title=T('2 × 2 and 3 × 3 determinants', 'Déterminants 2 × 2 et 3 × 3', 'Determinantes 2 × 2 y 3 × 3', 'المحددات من الرتبتين 2 × 2 و3 × 3', 'Determinanti 2 × 2 e 3 × 3', 'דטרמיננטות 2 × 2 ו־3 × 3'),
 explain=[T('A 2 × 2 determinant is ad − bc. The cross product in Unit 1, the second-derivative test in Unit 4 and the Jacobian in Unit 6 are all computed as determinants.',
            'Un déterminant 2 × 2 vaut ad − bc. Le produit vectoriel de l’unité 1, le test de la dérivée seconde de l’unité 4 et le jacobien de l’unité 6 se calculent tous comme des déterminants.',
            'Un determinante 2 × 2 es ad − bc. El producto vectorial de la Unidad 1, el criterio de la segunda derivada de la Unidad 4 y el jacobiano de la Unidad 6 se calculan como determinantes.',
            'المحدد من الرتبة 2 × 2 يساوي ad − bc. ويُحسب كل من الضرب الاتجاهي في الوحدة 1 واختبار المشتقة الثانية في الوحدة 4 واليعقوبي في الوحدة 6 على هيئة محددات.',
            'Un determinante 2 × 2 vale ad − bc. Il prodotto vettoriale dell’Unità 1, il test della derivata seconda dell’Unità 4 e lo jacobiano dell’Unità 6 si calcolano tutti come determinanti.',
            'דטרמיננטה 2 × 2 שווה ad − bc. המכפלה הווקטורית ביחידה 1, מבחן הנגזרת השנייה ביחידה 4 והיעקוביאן ביחידה 6 מחושבים כולם כדטרמיננטות.'),
          T('A 3 × 3 determinant expands along the first row: each entry times the 2 × 2 determinant left when you cross out its row and column, with the signs +, −, +.',
            'Un déterminant 3 × 3 se développe selon la première ligne : chaque coefficient multiplié par le déterminant 2 × 2 qui reste quand on barre sa ligne et sa colonne, avec les signes +, −, +.',
            'Un determinante 3 × 3 se desarrolla por la primera fila: cada entrada por el determinante 2 × 2 que queda al tachar su fila y su columna, con los signos +, −, +.',
            'يُنشر المحدد من الرتبة 3 × 3 على الصف الأول: كل عنصر مضروبًا في المحدد 2 × 2 الباقي بعد شطب صفه وعموده، مع الإشارات +، −، +.',
            'Un determinante 3 × 3 si sviluppa lungo la prima riga: ogni elemento per il determinante 2 × 2 che resta cancellando la sua riga e la sua colonna, con i segni +, −, +.',
            'דטרמיננטה 3 × 3 מפתחים לפי השורה הראשונה: כל איבר כפול הדטרמיננטה 2 × 2 שנשארת כשמוחקים את השורה והעמודה שלו, עם הסימנים +, −, +.')],
 tex=r'\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc', textx='|a b; c d| = ad − bc',
 examples=[dict(q=FIND('|3 5; 1 2|'), steps=['3·2 − 5·1'], a='1'),
           dict(q=FIND('|1 2 0; 0 1 3; 2 0 1|'), steps=['1·(1·1 − 3·0) − 2·(0·1 − 3·2) + 0·(0·0 − 1·2)', '= 1 − 2·(−6) + 0'], a='13')],
 practice=[('|2 −1; 4 3|', '2·3 − (−1)·4', '10'),
           ('|cos θ  −r sin θ; sin θ  r cos θ|', 'sin²θ + cos²θ = 1', 'r cos²θ + r sin²θ = r'),
           ('|1 0 0; 0 2 0; 0 0 3|', T('Only the diagonal survives the expansion.', 'Seule la diagonale survit au développement.', 'Solo la diagonal sobrevive al desarrollo.', 'لا يبقى بعد النشر إلا القطر.', 'Solo la diagonale sopravvive allo sviluppo.', 'רק האלכסון שורד את הפיתוח.'), '1·2·3 = 6'),
           ('|2 1; 6 3|', T('The second row is 3 times the first.', 'La deuxième ligne vaut 3 fois la première.', 'La segunda fila es 3 veces la primera.', 'الصف الثاني يساوي 3 أضعاف الأول.', 'La seconda riga è 3 volte la prima.', 'השורה השנייה היא פי 3 מהראשונה.'), '6 − 6 = 0')],
 mistake=(T('Using the signs +, +, + along the first row of a 3 × 3 determinant.', 'Utiliser les signes +, +, + sur la première ligne d’un déterminant 3 × 3.', 'Usar los signos +, +, + en la primera fila de un determinante 3 × 3.', 'استخدام الإشارات +، +، + على الصف الأول لمحدد 3 × 3.', 'Usare i segni +, +, + sulla prima riga di un determinante 3 × 3.', 'שימוש בסימנים +, +, + בשורה הראשונה של דטרמיננטה 3 × 3.'),
          T('The signs alternate +, −, +. A missing minus on the middle term is the most common cross-product error.', 'Les signes alternent +, −, +. Oublier le moins du terme du milieu est l’erreur la plus fréquente dans le produit vectoriel.', 'Los signos alternan +, −, +. Olvidar el menos del término central es el error más común en el producto vectorial.', 'الإشارات تتناوب +، −، +. ونسيان السالب في الحد الأوسط هو أكثر أخطاء الضرب الاتجاهي شيوعًا.', 'I segni si alternano +, −, +. Dimenticare il meno del termine centrale è l’errore più comune nel prodotto vettoriale.', 'הסימנים מתחלפים +, −, +. שכחת המינוס באיבר האמצעי היא הטעות הנפוצה ביותר במכפלה וקטורית.'))),
]
