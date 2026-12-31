"""Flight Dynamics Toolkit: 8 panels (Dec 13 2026). Six are the Physics I, Calculus II and Calculus III panels (already
worked by hand there); tk-complex and tk-pfrac are new, each with 2 worked examples, 4 practice problems and 1 mistake.
Every new answer was worked by hand and checked by substituting back."""
from phys1_plus.toolkit import PANELS as _P1
from calc2_plus.toolkit import PANELS as _C2
from calc3_plus.toolkit import PANELS as _C3
from toolkit_core import with_extra
from .common import T


def _get(panels, pid, **over):
    return {**[p for p in panels if p['id'] == pid][0], **over}


COMPLEX = dict(id='tk-complex', read=('p2e', '3.1'),
 short=T('complex numbers and complex roots', 'les nombres complexes et les racines complexes', 'los números complejos y las raíces complejas', 'الأعداد المركبة والجذور المركبة', 'i numeri complessi e le radici complesse', 'מספרים מרוכבים ושורשים מרוכבים'),
 title=T('Complex numbers and the roots of a quadratic', 'Nombres complexes et racines d’un trinôme', 'Números complejos y raíces de una ecuación cuadrática', 'الأعداد المركبة وجذور المعادلة التربيعية', 'Numeri complessi e radici di un’equazione di secondo grado', 'מספרים מרוכבים ושורשי משוואה ריבועית'),
 explain=[
  T('A complex number z = a + bi has a real part a and an imaginary part b, with i² = −1. Its size is |z| = √(a² + b²). When s² + bs + c = 0 has b² − 4c < 0, its two roots are complex: s = −b/2 ± i√(4c − b²)/2.',
    'Un nombre complexe z = a + bi a une partie réelle a et une partie imaginaire b, avec i² = −1. Son module est |z| = √(a² + b²). Quand s² + bs + c = 0 a b² − 4c < 0, ses deux racines sont complexes : s = −b/2 ± i√(4c − b²)/2.',
    'Un número complejo z = a + bi tiene parte real a y parte imaginaria b, con i² = −1. Su módulo es |z| = √(a² + b²). Cuando s² + bs + c = 0 tiene b² − 4c < 0, sus dos raíces son complejas: s = −b/2 ± i√(4c − b²)/2.',
    'للعدد المركب z = a + bi جزء حقيقي a وجزء تخيلي b، حيث i² = −1، ومقياسه |z| = √(a² + b²). وعندما يكون b² − 4c < 0 في المعادلة s² + bs + c = 0 يكون جذراها مركبين: s = −b/2 ± i√(4c − b²)/2.',
    'Un numero complesso z = a + bi ha parte reale a e parte immaginaria b, con i² = −1. Il suo modulo è |z| = √(a² + b²). Quando s² + bs + c = 0 ha b² − 4c < 0, le due radici sono complesse: s = −b/2 ± i√(4c − b²)/2.',
    'למספר מרוכב z = a + bi יש חלק ממשי a וחלק מדומה b, כאשר i² = −1. גודלו |z| = √(a² + b²). כאשר במשוואה s² + bs + c = 0 מתקיים b² − 4c < 0, שני שורשיה מרוכבים: s = −b/2 ± i√(4c − b²)/2.'),
  T('In flight dynamics these roots are the poles of a mode. A negative real part means the motion dies away; the imaginary part is how fast it oscillates.',
    'En dynamique du vol, ces racines sont les pôles d’un mode. Une partie réelle négative signifie que le mouvement s’amortit ; la partie imaginaire indique la vitesse d’oscillation.',
    'En dinámica de vuelo estas raíces son los polos de un modo. Una parte real negativa significa que el movimiento se extingue; la parte imaginaria indica con qué rapidez oscila.',
    'في ديناميكا الطيران تكون هذه الجذور أقطاب نمطٍ ما. والجزء الحقيقي السالب يعني أن الحركة تخمد، أما الجزء التخيلي فيحدد سرعة التذبذب.',
    'Nella dinamica del volo queste radici sono i poli di un modo. Una parte reale negativa significa che il moto si smorza; la parte immaginaria dice quanto velocemente oscilla.',
    'בדינמיקת טיסה השורשים האלה הם הקטבים של אופן תנועה. חלק ממשי שלילי פירושו שהתנועה דועכת; החלק המדומה קובע כמה מהר היא מתנודדת.')],
 tex='s=\\frac{-b\\pm\\sqrt{b^2-4c}}{2},\\qquad |a+bi|=\\sqrt{a^2+b^2},\\qquad i^2=-1',
 textx='s = (−b ± √(b² − 4c))/2, |a + bi| = √(a² + b²), i² = −1',
 examples=[
  dict(q=T('Solve s² + 2s + 5 = 0.', 'Résolvez s² + 2s + 5 = 0.', 'Resuelve s² + 2s + 5 = 0.', 'حلّ s² + 2s + 5 = 0.', 'Risolvi s² + 2s + 5 = 0.', 'פתרו s² + 2s + 5 = 0.'),
       steps=['b² − 4c = 4 − 20 = −16', '√(−16) = 4i', 's = (−2 ± 4i)/2'], a='s = −1 ± 2i'),
  dict(q=T('Find |3 − 4i| and (1 + 2i)(1 − 2i).', 'Calculez |3 − 4i| et (1 + 2i)(1 − 2i).', 'Calcula |3 − 4i| y (1 + 2i)(1 − 2i).', 'أوجد |3 − 4i| و(1 + 2i)(1 − 2i).', 'Calcola |3 − 4i| e (1 + 2i)(1 − 2i).', 'חשבו את |3 − 4i| ואת (1 + 2i)(1 − 2i).'),
       steps=['|3 − 4i| = √(9 + 16) = √25', '(1 + 2i)(1 − 2i) = 1 − 4i² = 1 + 4'], a='5 and 5')],
 practice=[
  (T('Solve s² + 4s + 13 = 0.', 'Résolvez s² + 4s + 13 = 0.', 'Resuelve s² + 4s + 13 = 0.', 'حلّ s² + 4s + 13 = 0.', 'Risolvi s² + 4s + 13 = 0.', 'פתרו s² + 4s + 13 = 0.'),
   T('b² − 4c = 16 − 52 = −36.', 'b² − 4c = 16 − 52 = −36.', 'b² − 4c = 16 − 52 = −36.', 'b² − 4c = 16 − 52 = −36.', 'b² − 4c = 16 − 52 = −36.', 'b² − 4c = 16 − 52 = −36.'), 's = −2 ± 3i'),
  (T('Solve s² + 6s + 8 = 0.', 'Résolvez s² + 6s + 8 = 0.', 'Resuelve s² + 6s + 8 = 0.', 'حلّ s² + 6s + 8 = 0.', 'Risolvi s² + 6s + 8 = 0.', 'פתרו s² + 6s + 8 = 0.'),
   T('Here b² − 4c = 4 > 0, so factor: (s + 2)(s + 4).', 'Ici b² − 4c = 4 > 0 : factorisez (s + 2)(s + 4).', 'Aquí b² − 4c = 4 > 0: factoriza (s + 2)(s + 4).', 'هنا b² − 4c = 4 > 0، فحلّل: (s + 2)(s + 4).', 'Qui b² − 4c = 4 > 0: fattorizza (s + 2)(s + 4).', 'כאן b² − 4c = 4 > 0, אז פרקו: (s + 2)(s + 4).'), 's = −2, s = −4'),
  (T('Do both roots of s² + s + 1 = 0 have negative real parts?', 'Les deux racines de s² + s + 1 = 0 ont-elles une partie réelle négative ?', '¿Tienen las dos raíces de s² + s + 1 = 0 parte real negativa?', 'هل الجزء الحقيقي لكلا جذري s² + s + 1 = 0 سالب؟', 'Entrambe le radici di s² + s + 1 = 0 hanno parte reale negativa?', 'האם לשני השורשים של s² + s + 1 = 0 חלק ממשי שלילי?'),
   T('The real part of complex roots is −b/2.', 'La partie réelle de racines complexes vaut −b/2.', 'La parte real de raíces complejas es −b/2.', 'الجزء الحقيقي للجذور المركبة هو −b/2.', 'La parte reale di radici complesse è −b/2.', 'החלק הממשי של שורשים מרוכבים הוא −b/2.'),
   T('Yes: s = −0.5 ± 0.866i', 'Oui : s = −0,5 ± 0,866i', 'Sí: s = −0,5 ± 0,866i', 'نعم: s = −0.5 ± 0.866i', 'Sì: s = −0,5 ± 0,866i', 'כן: s = −0.5 ± 0.866i')),
  (T('Find |−1 + i√3|.', 'Calculez |−1 + i√3|.', 'Calcula |−1 + i√3|.', 'أوجد |−1 + i√3|.', 'Calcola |−1 + i√3|.', 'חשבו את |−1 + i√3|.'),
   T('Square both parts and add: 1 + 3.', 'Élevez les deux parties au carré et additionnez : 1 + 3.', 'Eleva al cuadrado ambas partes y suma: 1 + 3.', 'ربّع الجزأين واجمع: 1 + 3.', 'Eleva al quadrato le due parti e somma: 1 + 3.', 'העלו את שני החלקים בריבוע וחברו: 1 + 3.'), '2')],
 mistake=(T('Writing √(−16) = −4 and getting real roots.', 'Écrire √(−16) = −4 et obtenir des racines réelles.', 'Escribir √(−16) = −4 y obtener raíces reales.', 'كتابة √(−16) = −4 والحصول على جذور حقيقية.', 'Scrivere √(−16) = −4 e ottenere radici reali.', 'לכתוב √(−16) = −4 ולקבל שורשים ממשיים.'),
          T('For k > 0, √(−k) = i√k. A negative discriminant always means a complex pair, which in a flight mode means an oscillation.', 'Pour k > 0, √(−k) = i√k. Un discriminant négatif donne toujours une paire complexe, c’est-à-dire une oscillation pour un mode de vol.', 'Para k > 0, √(−k) = i√k. Un discriminante negativo siempre da un par complejo, que en un modo de vuelo es una oscilación.', 'إذا كان k > 0 فإن √(−k) = i√k. والمميّز السالب يعطي دائمًا زوجًا مركبًا، وهو في نمط الطيران تذبذب.', 'Per k > 0, √(−k) = i√k. Un discriminante negativo dà sempre una coppia complessa, che in un modo di volo è un’oscillazione.', 'עבור k > 0, √(−k) = i√k. דיסקרימיננטה שלילית נותנת תמיד זוג מרוכב, ובאופן טיסה זו תנודה.')))

PFRAC = dict(id='tk-pfrac', read=('p2e', '9.4'),
 short=T('partial fractions', 'les fractions partielles', 'las fracciones parciales', 'الكسور الجزئية', 'i fratti semplici', 'שברים חלקיים'),
 title=T('Partial fractions for inverse Laplace transforms', 'Fractions partielles pour la transformée de Laplace inverse', 'Fracciones parciales para la transformada inversa de Laplace', 'الكسور الجزئية لتحويل لابلاس العكسي', 'Fratti semplici per l’antitrasformata di Laplace', 'שברים חלקיים להתמרת לפלס הפוכה'),
 explain=[
  T('A fraction with distinct real poles splits into simple terms: N(s)/((s + a)(s + b)) = A/(s + a) + B/(s + b). The cover-up rule finds each constant: A is N(s)/(s + b) evaluated at s = −a.',
    'Une fraction à pôles réels distincts se décompose en termes simples : N(s)/((s + a)(s + b)) = A/(s + a) + B/(s + b). La règle du cache donne chaque constante : A est N(s)/(s + b) évaluée en s = −a.',
    'Una fracción con polos reales distintos se separa en términos simples: N(s)/((s + a)(s + b)) = A/(s + a) + B/(s + b). La regla de tapar da cada constante: A es N(s)/(s + b) evaluada en s = −a.',
    'الكسر ذو الأقطاب الحقيقية المختلفة يتجزأ إلى حدود بسيطة: N(s)/((s + a)(s + b)) = A/(s + a) + B/(s + b). وقاعدة التغطية تعطي كل ثابت: A هو N(s)/(s + b) محسوبًا عند s = −a.',
    'Una frazione con poli reali distinti si scompone in termini semplici: N(s)/((s + a)(s + b)) = A/(s + a) + B/(s + b). La regola del coprimento dà ogni costante: A è N(s)/(s + b) valutata in s = −a.',
    'שבר עם קטבים ממשיים שונים מתפרק לאיברים פשוטים: N(s)/((s + a)(s + b)) = A/(s + a) + B/(s + b). כלל הכיסוי נותן כל קבוע: A הוא N(s)/(s + b) מחושב ב־s = −a.'),
  T('Each simple term has a known inverse: 1/s gives 1 and 1/(s + a) gives e^(−at). So the split turns a transfer function into a time response.',
    'Chaque terme simple a une inverse connue : 1/s donne 1 et 1/(s + a) donne e^(−at). La décomposition transforme donc une fonction de transfert en réponse temporelle.',
    'Cada término simple tiene una inversa conocida: 1/s da 1 y 1/(s + a) da e^(−at). Así, la separación convierte una función de transferencia en una respuesta temporal.',
    'لكل حد بسيط معكوس معروف: 1/s يعطي 1، و1/(s + a) يعطي e^(−at). وهكذا يحوّل التجزيء دالة النقل إلى استجابة زمنية.',
    'Ogni termine semplice ha un’antitrasformata nota: 1/s dà 1 e 1/(s + a) dà e^(−at). Così la scomposizione trasforma una funzione di trasferimento in una risposta nel tempo.',
    'לכל איבר פשוט יש הפוך ידוע: 1/s נותן 1 ו־1/(s + a) נותן e^(−at). כך הפירוק הופך פונקציית תמסורת לתגובה בזמן.')],
 tex='\\frac{N(s)}{(s+a)(s+b)}=\\frac{A}{s+a}+\\frac{B}{s+b},\\qquad A=\\left.\\frac{N(s)}{s+b}\\right|_{s=-a}',
 textx='N(s)/((s + a)(s + b)) = A/(s + a) + B/(s + b), A = N(−a)/(b − a)',
 examples=[
  dict(q=T('Split 1/((s + 1)(s + 2)).', 'Décomposez 1/((s + 1)(s + 2)).', 'Separa 1/((s + 1)(s + 2)).', 'جزّئ 1/((s + 1)(s + 2)).', 'Scomponi 1/((s + 1)(s + 2)).', 'פרקו את 1/((s + 1)(s + 2)).'),
       steps=['A = 1/(−1 + 2) = 1', 'B = 1/(−2 + 1) = −1', 'check: (s + 2) − (s + 1) = 1'], a='1/(s + 1) − 1/(s + 2)'),
  dict(q=T('Split (s + 3)/(s(s + 1)).', 'Décomposez (s + 3)/(s(s + 1)).', 'Separa (s + 3)/(s(s + 1)).', 'جزّئ (s + 3)/(s(s + 1)).', 'Scomponi (s + 3)/(s(s + 1)).', 'פרקו את (s + 3)/(s(s + 1)).'),
       steps=['A (s = 0): 3/1 = 3', 'B (s = −1): 2/(−1) = −2', 'check: 3(s + 1) − 2s = s + 3'], a='3/s − 2/(s + 1)')],
 practice=[
  (T('Split 2/((s + 1)(s + 3)).', 'Décomposez 2/((s + 1)(s + 3)).', 'Separa 2/((s + 1)(s + 3)).', 'جزّئ 2/((s + 1)(s + 3)).', 'Scomponi 2/((s + 1)(s + 3)).', 'פרקו את 2/((s + 1)(s + 3)).'),
   T('Cover up (s + 1) and put s = −1: 2/2.', 'Cachez (s + 1) et posez s = −1 : 2/2.', 'Tapa (s + 1) y pon s = −1: 2/2.', 'غطِّ (s + 1) وضع s = −1: 2/2.', 'Copri (s + 1) e poni s = −1: 2/2.', 'כסו את (s + 1) והציבו s = −1: 2/2.'), '1/(s + 1) − 1/(s + 3)'),
  (T('Split 5/(s(s + 5)).', 'Décomposez 5/(s(s + 5)).', 'Separa 5/(s(s + 5)).', 'جزّئ 5/(s(s + 5)).', 'Scomponi 5/(s(s + 5)).', 'פרקו את 5/(s(s + 5)).'),
   T('At s = 0 the other factor is 5.', 'En s = 0 l’autre facteur vaut 5.', 'En s = 0 el otro factor vale 5.', 'عند s = 0 يساوي العامل الآخر 5.', 'In s = 0 l’altro fattore vale 5.', 'ב־s = 0 הגורם האחר שווה 5.'), '1/s − 1/(s + 5)'),
  (T('Split (s + 4)/((s + 1)(s + 2)).', 'Décomposez (s + 4)/((s + 1)(s + 2)).', 'Separa (s + 4)/((s + 1)(s + 2)).', 'جزّئ (s + 4)/((s + 1)(s + 2)).', 'Scomponi (s + 4)/((s + 1)(s + 2)).', 'פרקו את (s + 4)/((s + 1)(s + 2)).'),
   T('At s = −1: 3/1. At s = −2: 2/(−1).', 'En s = −1 : 3/1. En s = −2 : 2/(−1).', 'En s = −1: 3/1. En s = −2: 2/(−1).', 'عند s = −1: 3/1. وعند s = −2: 2/(−1).', 'In s = −1: 3/1. In s = −2: 2/(−1).', 'ב־s = −1: 3/1. ב־s = −2: 2/(−1).'), '3/(s + 1) − 2/(s + 2)'),
  (T('Split 6/(s(s + 2)(s + 3)).', 'Décomposez 6/(s(s + 2)(s + 3)).', 'Separa 6/(s(s + 2)(s + 3)).', 'جزّئ 6/(s(s + 2)(s + 3)).', 'Scomponi 6/(s(s + 2)(s + 3)).', 'פרקו את 6/(s(s + 2)(s + 3)).'),
   T('Three poles, three cover-ups: s = 0, −2 and −3.', 'Trois pôles, trois caches : s = 0, −2 et −3.', 'Tres polos, tres tapados: s = 0, −2 y −3.', 'ثلاثة أقطاب وثلاث تغطيات: s = 0 و−2 و−3.', 'Tre poli, tre coprimenti: s = 0, −2 e −3.', 'שלושה קטבים, שלושה כיסויים: s = 0, ‎−2 ו־‎−3.'), '1/s − 3/(s + 2) + 2/(s + 3)')],
 mistake=(T('Using the cover-up rule on a repeated pole such as 1/(s + 1)².', 'Appliquer la règle du cache à un pôle double comme 1/(s + 1)².', 'Usar la regla de tapar con un polo repetido como 1/(s + 1)².', 'استخدام قاعدة التغطية مع قطب مكرر مثل 1/(s + 1)².', 'Usare la regola del coprimento con un polo doppio come 1/(s + 1)².', 'להשתמש בכלל הכיסוי בקוטב כפול כמו 1/(s + 1)².'),
          T('A repeated pole needs both A/(s + a) and B/(s + a)². Cover-up gives only B; find A by putting in another value of s.', 'Un pôle double demande A/(s + a) et B/(s + a)². Le cache ne donne que B ; trouvez A avec une autre valeur de s.', 'Un polo repetido necesita A/(s + a) y B/(s + a)². Tapar solo da B; halla A con otro valor de s.', 'القطب المكرر يحتاج إلى A/(s + a) وB/(s + a)². والتغطية تعطي B فقط؛ أوجد A بالتعويض بقيمة أخرى لـ s.', 'Un polo doppio richiede A/(s + a) e B/(s + a)². Il coprimento dà solo B; trova A con un altro valore di s.', 'קוטב כפול דורש גם A/(s + a) וגם B/(s + a)². הכיסוי נותן רק את B; מצאו את A בהצבת ערך אחר של s.')))

PANELS = [
    _get(_P1, 'tk-trig'),
    _get(_P1, 'tk-vec', read=('up1', '2.3')),
    _get(_P1, 'tk-quad'),
    COMPLEX,
    _get(_C3, 'tk-det'),
    PFRAC,
    with_extra(_get(_C2, 'tk-explog'), 'Flight_Dynamics_Controls'),   # general text shared, this course's paragraph from extras.json
    _get(_P1, 'tk-derivs'),
]
