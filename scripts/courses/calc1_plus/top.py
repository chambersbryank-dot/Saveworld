"""Calculus I Template+: the course-level sections AERO 101 has (How to solve it, Units and dimensions, Design exercise)
plus the updates the ten-unit layout needs elsewhere on the page (outcomes, For Teachers count, exams, formula sheet,
constants, glossary letters, scripts, meta keywords). SI translations."""
import html
import os
import re
import unicodedata

from common import L, LANGS, OLD, OSX, T  # noqa: F401

E = lambda s: html.escape(s, quote=False)  # noqa: E731
RTL = {'ar', 'he'}


def osl(sec, lang):
    nm, url = OSX(sec)
    return f'<a href="{url}" rel="noopener" lang="en"><bdi dir="ltr">{E(nm)}</bdi></a>'


def fold(sec_id, title, body, back):
    return (f'<div class="sp-fold sp-hub sp-stick" data-stick="aero"><details class="crs-fold"><summary class="btn"><h2>{E(title)}</h2></summary>'
            f'<section id="{sec_id}">{body}</section></details><p class="sol-top"><a class="sol-top-a" href="#top">{back}</a></p></div>')


# ---------------- How to solve it ----------------
HOW_T = T('How to solve it', 'Comment résoudre', 'Cómo resolverlo', 'كيف تحلّها', 'Come risolverlo', 'איך פותרים')
HOW_P1 = T('Every calculus problem in this course can be worked with the same six steps. Use them in order, every time: they keep the algebra honest and catch most mistakes before they reach your answer.',
           'Chaque problème d’analyse de ce cours se traite avec les mêmes six étapes. Suivez-les dans l’ordre, à chaque fois : elles gardent l’algèbre rigoureuse et attrapent la plupart des erreurs avant qu’elles n’atteignent votre réponse.',
           'Cada problema de cálculo de este curso se resuelve con los mismos seis pasos. Úsalos en orden, siempre: mantienen el álgebra limpia y atrapan la mayoría de los errores antes de que lleguen a tu respuesta.',
           'كل مسألة تفاضل وتكامل في هذا المقرر تُحلّ بالخطوات الست نفسها. اتبعها بالترتيب في كل مرة: فهي تُبقي الجبر سليمًا وتلتقط معظم الأخطاء قبل أن تصل إلى إجابتك.',
           'Ogni problema di analisi di questo corso si risolve con gli stessi sei passi. Usali in ordine, ogni volta: tengono l’algebra in ordine e intercettano la maggior parte degli errori prima che arrivino alla risposta.',
           'כל בעיה בחשבון אינפיניטסימלי בקורס הזה נפתרת באותם שישה שלבים. השתמשו בהם לפי הסדר, בכל פעם: הם שומרים על אלגברה נקייה ותופסים את רוב הטעויות לפני שהן מגיעות לתשובה.')
HOW_STEPS = [
    T('Read and sketch: say what the problem asks in your own words, then draw a graph or a picture.',
      'Lire et esquisser : reformulez la question avec vos mots, puis tracez un graphique ou un schéma.',
      'Lee y dibuja: di con tus palabras qué pide el problema y traza una gráfica o un dibujo.',
      'اقرأ وارسم: قل بكلماتك ما تطلبه المسألة، ثم ارسم منحنى أو شكلًا.',
      'Leggi e disegna: di’ con parole tue che cosa chiede il problema, poi traccia un grafico o un disegno.',
      'קראו ושרטטו: אמרו במילים שלכם מה הבעיה שואלת, ואז שרטטו גרף או ציור.'),
    T('Name: list what you know and what you want, with units where there are any (for example, dV/dt = ? m³/s).',
      'Nommer : listez ce que vous savez et ce que vous cherchez, avec les unités s’il y en a (par exemple dV/dt = ? m³/s).',
      'Nombra: anota lo que sabes y lo que buscas, con unidades si las hay (por ejemplo, dV/dt = ? m³/s).',
      'سمِّ: اكتب ما تعرفه وما تريده، مع الوحدات إن وُجدت (مثلًا dV/dt = ? m³/s).',
      'Nomina: elenca ciò che sai e ciò che cerchi, con le unità se ci sono (per esempio dV/dt = ? m³/s).',
      'תנו שמות: רשמו מה ידוע ומה מחפשים, עם יחידות אם יש (למשל dV/dt = ? m³/s).'),
    T('Choose the tool: a limit, a derivative rule, related rates, optimization or an integral. Each unit’s problem-solving roadmap lists the steps that come next.',
      'Choisir l’outil : une limite, une règle de dérivation, des taux liés, une optimisation ou une intégrale. La feuille de route de chaque unité donne les étapes suivantes.',
      'Elige la herramienta: un límite, una regla de derivación, razones relacionadas, optimización o una integral. La hoja de ruta de cada unidad da los pasos siguientes.',
      'اختر الأداة: نهاية، أو قاعدة اشتقاق، أو معدلات مرتبطة، أو تحسين، أو تكامل. خريطة طريق الحل في كل وحدة تذكر الخطوات التالية.',
      'Scegli lo strumento: un limite, una regola di derivazione, tassi correlati, ottimizzazione o un integrale. Il percorso di risoluzione di ogni unità indica i passi successivi.',
      'בחרו כלי: גבול, כלל גזירה, קצבים קשורים, אופטימיזציה או אינטגרל. מפת הדרכים לפתרון בכל יחידה מפרטת את השלבים הבאים.'),
    T('Do the algebra first: simplify, factor or substitute before you put in any numbers.',
      'L’algèbre d’abord : simplifiez, factorisez ou substituez avant de mettre des nombres.',
      'Primero el álgebra: simplifica, factoriza o sustituye antes de poner números.',
      'الجبر أولًا: بسّط أو حلّل أو عوّض قبل أن تضع أي أعداد.',
      'Prima l’algebra: semplifica, scomponi o sostituisci prima di inserire i numeri.',
      'קודם אלגברה: פשטו, פרקו לגורמים או הציבו לפני שמכניסים מספרים.'),
    T('Compute carefully, one line at a time, and keep exact values such as π or √2 until the last line.',
      'Calculez avec soin, une ligne à la fois, en gardant les valeurs exactes comme π ou √2 jusqu’à la dernière ligne.',
      'Calcula con cuidado, una línea a la vez, y conserva los valores exactos como π o √2 hasta la última línea.',
      'احسب بعناية، سطرًا سطرًا، واحتفظ بالقيم الدقيقة مثل π أو √2 حتى السطر الأخير.',
      'Calcola con cura, una riga alla volta, e tieni i valori esatti come π o √2 fino all’ultima riga.',
      'חשבו בזהירות, שורה אחר שורה, ושמרו ערכים מדויקים כמו π או √2 עד השורה האחרונה.'),
    T('Check: does the answer have the right units, size and sign? Test it a second way: differentiate your antiderivative, look at the graph of a limit, or plug in a nearby value.',
      'Vérifier : la réponse a-t-elle les bonnes unités, le bon ordre de grandeur et le bon signe ? Testez-la autrement : dérivez votre primitive, regardez le graphique d’une limite ou essayez une valeur voisine.',
      'Comprueba: ¿la respuesta tiene las unidades, el tamaño y el signo correctos? Pruébala de otra forma: deriva tu antiderivada, mira la gráfica de un límite o prueba un valor cercano.',
      'تحقّق: هل للإجابة الوحدات والحجم والإشارة الصحيحة؟ اختبرها بطريقة ثانية: اشتق دالتك الأصلية، أو انظر إلى منحنى النهاية، أو جرّب قيمة قريبة.',
      'Controlla: la risposta ha le unità, la grandezza e il segno giusti? Verificala in un secondo modo: deriva la tua primitiva, guarda il grafico di un limite o prova un valore vicino.',
      'בדקו: האם לתשובה יש היחידות, הגודל והסימן הנכונים? בדקו בדרך שנייה: גזרו את הפונקציה הקדומה, הסתכלו על גרף הגבול או הציבו ערך קרוב.'),
]
HOW_P2 = T('Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. For a plain note on any formula, see {fh}.',
           'Chaque unité ajoute sa propre feuille de route, un rappel « L’algèbre dont vous avez besoin » et un exemple « À vous » avec un indice. Pour une note simple sur chaque formule, voir {fh}.',
           'Cada unidad añade su propia hoja de ruta, un repaso «El álgebra que necesitas» y un ejemplo «Tu turno» con una pista. Para una nota sencilla sobre cada fórmula, consulta {fh}.',
           'تضيف كل وحدة خريطة طريق خاصة بنوع مسائلها، ومراجعة «الجبر الذي تحتاجه»، ومثال «جرّب بنفسك» مع تلميح. لشرح مبسّط لأي صيغة، راجع {fh}.',
           'Ogni unità aggiunge il proprio percorso di risoluzione, un ripasso «L’algebra che ti serve» e un esempio «Prova tu» con un suggerimento. Per una nota semplice su ogni formula, vedi {fh}.',
           'כל יחידה מוסיפה מפת דרכים משלה, רענון «האלגברה שתצטרכו» ודוגמת «נסו בעצמכם» עם רמז. להסבר פשוט על כל נוסחה, ראו {fh}.')
FH_NAME = T('Formula Help', 'Aide aux formules', 'Ayuda con fórmulas', 'مساعدة الصيغ', 'Aiuto formule', 'עזרה בנוסחאות')
HOW_P3 = T('Going further: these steps follow George Pólya’s classic plan (understand the problem, make a plan, carry it out, look back), and OpenStax gives a problem-solving strategy box in many sections, for example {a} and {b}.',
           'Pour aller plus loin : ces étapes suivent le plan classique de George Pólya (comprendre le problème, concevoir un plan, l’exécuter, revenir sur la solution), et OpenStax propose un encadré de stratégie dans de nombreuses sections, par exemple {a} et {b}.',
           'Para ir más allá: estos pasos siguen el plan clásico de George Pólya (entender el problema, trazar un plan, ejecutarlo, revisar), y OpenStax ofrece un recuadro de estrategia en muchas secciones, por ejemplo {a} y {b}.',
           'للمزيد: تتبع هذه الخطوات خطة جورج بوليا الكلاسيكية (افهم المسألة، ضع خطة، نفّذها، راجع)، ويقدّم OpenStax مربع استراتيجية حل في أقسام كثيرة، مثل {a} و{b}.',
           'Per approfondire: questi passi seguono il piano classico di George Pólya (capire il problema, fare un piano, eseguirlo, riesaminare), e OpenStax offre un riquadro di strategia in molte sezioni, per esempio {a} e {b}.',
           'להעמקה: השלבים האלה עוקבים אחר התוכנית הקלאסית של ג׳ורג׳ פוליה (להבין את הבעיה, לתכנן, לבצע, להביט לאחור), ו-OpenStax מציע תיבת אסטרטגיה בפרקים רבים, למשל {a} ו-{b}.')


def how(lang, back):
    fh = f'<a href="Formula_Help.html?return=Calculus_I.html%23top">{E(L(FH_NAME, lang))}</a>'
    b = f'<p>{E(L(HOW_P1, lang))}</p><ol class="crs-how">' + ''.join(f'<li>{E(L(s, lang))}</li>' for s in HOW_STEPS) + '</ol>'
    b += f'<p>{E(L(HOW_P2, lang)).replace("{fh}", fh)}</p>'
    b += f'<p>{E(L(HOW_P3, lang)).replace("{a}", osl("4.1", lang)).replace("{b}", osl("4.7", lang))}</p>'
    return fold('how-to-solve', L(HOW_T, lang), b, back)


# ---------------- Units and dimensions ----------------
UD_T = T('Units and dimensions', 'Unités et dimensions', 'Unidades y dimensiones', 'الوحدات والأبعاد', 'Unità e dimensioni', 'יחידות וממדים')
UD_P1 = T('Calculus is about rates and totals, and both carry units. Reading the units of a derivative or an integral is one of the fastest ways to check your work.',
          'L’analyse parle de taux et de totaux, et les deux ont des unités. Lire les unités d’une dérivée ou d’une intégrale est l’un des moyens les plus rapides de vérifier son travail.',
          'El cálculo trata de razones de cambio y de totales, y ambos llevan unidades. Leer las unidades de una derivada o de una integral es una de las formas más rápidas de comprobar tu trabajo.',
          'التفاضل والتكامل يدور حول المعدلات والمجاميع، وكلاهما له وحدات. قراءة وحدات المشتقة أو التكامل من أسرع الطرق للتحقق من عملك.',
          'L’analisi parla di tassi e di totali, ed entrambi hanno unità. Leggere le unità di una derivata o di un integrale è uno dei modi più rapidi per controllare il lavoro.',
          'חשבון אינפיניטסימלי עוסק בקצבים ובסכומים, ולשניהם יש יחידות. קריאת היחידות של נגזרת או של אינטגרל היא אחת הדרכים המהירות לבדוק את העבודה.')
UD_H1 = T('Units of a derivative', 'Unités d’une dérivée', 'Unidades de una derivada', 'وحدات المشتقة', 'Unità di una derivata', 'יחידות של נגזרת')
UD_L1 = [
    T('If y is in metres and x in seconds, dy/dx is in metres per second (m/s): units of y per unit of x.',
      'Si y est en mètres et x en secondes, dy/dx est en mètres par seconde (m/s) : unités de y par unité de x.',
      'Si y está en metros y x en segundos, dy/dx está en metros por segundo (m/s): unidades de y por unidad de x.',
      'إذا كانت y بالأمتار وx بالثواني، فإن dy/dx بالأمتار لكل ثانية (m/s): وحدات y لكل وحدة من x.',
      'Se y è in metri e x in secondi, dy/dx è in metri al secondo (m/s): unità di y per unità di x.',
      'אם y במטרים ו-x בשניות, אז dy/dx במטרים לשנייה (m/s): יחידות של y ליחידה של x.'),
    T('The second derivative d²y/dx² is in units of y per unit of x squared: position in m and time in s give an acceleration in m/s².',
      'La dérivée seconde d²y/dx² est en unités de y par unité de x au carré : une position en m et un temps en s donnent une accélération en m/s².',
      'La segunda derivada d²y/dx² está en unidades de y por unidad de x al cuadrado: posición en m y tiempo en s dan una aceleración en m/s².',
      'المشتقة الثانية d²y/dx² بوحدات y لكل مربع وحدة x: موضع بالمتر وزمن بالثانية يعطيان تسارعًا بوحدة m/s².',
      'La derivata seconda d²y/dx² è in unità di y per unità di x al quadrato: posizione in m e tempo in s danno un’accelerazione in m/s².',
      'הנגזרת השנייה d²y/dx² ביחידות של y ליחידת x בריבוע: מיקום ב-m וזמן ב-s נותנים תאוצה ב-m/s².'),
    T('A marginal cost C′(q), with C in dollars and q in kilograms, is in dollars per kilogram.',
      'Un coût marginal C′(q), avec C en dollars et q en kilogrammes, est en dollars par kilogramme.',
      'Un costo marginal C′(q), con C en dólares y q en kilogramos, está en dólares por kilogramo.',
      'التكلفة الحدّية C′(q)، حيث C بالدولار وq بالكيلوغرام، تكون بالدولار لكل كيلوغرام.',
      'Un costo marginale C′(q), con C in dollari e q in chilogrammi, è in dollari al chilogrammo.',
      'עלות שולית C′(q), כש-C בדולרים ו-q בקילוגרמים, היא בדולרים לקילוגרם.'),
]
UD_H2 = T('Units of an integral', 'Unités d’une intégrale', 'Unidades de una integral', 'وحدات التكامل', 'Unità di un integrale', 'יחידות של אינטגרל')
UD_L2 = [
    T('∫ f(x) dx has the units of f times the units of x: power in kW integrated over hours gives energy in kWh.',
      '∫ f(x) dx a les unités de f multipliées par celles de x : une puissance en kW intégrée sur des heures donne une énergie en kWh.',
      '∫ f(x) dx tiene las unidades de f por las de x: una potencia en kW integrada sobre horas da energía en kWh.',
      '∫ f(x) dx وحداته هي وحدات f مضروبة في وحدات x: قدرة بالكيلوواط مكاملة على ساعات تعطي طاقة بـ kWh.',
      '∫ f(x) dx ha le unità di f per quelle di x: una potenza in kW integrata nelle ore dà energia in kWh.',
      'ל-∫ f(x) dx יש יחידות של f כפול יחידות של x: הספק ב-kW שמשולב לאורך שעות נותן אנרגיה ב-kWh.'),
    T('A velocity in m/s integrated over seconds gives a displacement in m.',
      'Une vitesse en m/s intégrée sur des secondes donne un déplacement en m.',
      'Una velocidad en m/s integrada sobre segundos da un desplazamiento en m.',
      'سرعة بوحدة m/s مكاملة على ثوانٍ تعطي إزاحة بالمتر.',
      'Una velocità in m/s integrata nei secondi dà uno spostamento in m.',
      'מהירות ב-m/s שמשולבת לאורך שניות נותנת העתק במטרים.'),
    T('An average value, (1/(b − a)) ∫ f dx, has the same units as f.',
      'Une valeur moyenne, (1/(b − a)) ∫ f dx, a les mêmes unités que f.',
      'Un valor promedio, (1/(b − a)) ∫ f dx, tiene las mismas unidades que f.',
      'القيمة المتوسطة (1/(b − a)) ∫ f dx لها وحدات f نفسها.',
      'Un valore medio, (1/(b − a)) ∫ f dx, ha le stesse unità di f.',
      'לערך ממוצע, (1/(b − a)) ∫ f dx, יש אותן יחידות כמו ל-f.'),
]
UD_P2 = T('Angles: calculus uses radians. A radian is a ratio of two lengths (arc over radius), so it has no unit, and d/dx sin x = cos x is true only when x is in radians. 1 rad = 180°/π ≈ 57.2958°.',
          'Angles : l’analyse utilise les radians. Un radian est un rapport de deux longueurs (arc sur rayon), donc sans unité, et d/dx sin x = cos x n’est vrai que si x est en radians. 1 rad = 180°/π ≈ 57,2958°.',
          'Ángulos: el cálculo usa radianes. Un radián es un cociente de dos longitudes (arco entre radio), así que no tiene unidad, y d/dx sin x = cos x solo es cierto si x está en radianes. 1 rad = 180°/π ≈ 57,2958°.',
          'الزوايا: يستخدم التفاضل والتكامل الراديان. الراديان نسبة بين طولين (القوس على نصف القطر)، فلا وحدة له، والعلاقة d/dx sin x = cos x صحيحة فقط عندما تكون x بالراديان. 1 rad = 180°/π ≈ 57.2958°.',
          'Angoli: l’analisi usa i radianti. Un radiante è un rapporto tra due lunghezze (arco su raggio), quindi non ha unità, e d/dx sin x = cos x vale solo se x è in radianti. 1 rad = 180°/π ≈ 57,2958°.',
          'זוויות: בחשבון אינפיניטסימלי משתמשים ברדיאנים. רדיאן הוא יחס בין שני אורכים (קשת חלקי רדיוס), ולכן אין לו יחידה, והשוויון d/dx sin x = cos x נכון רק כש-x ברדיאנים. 1 rad = 180°/π ≈ 57.2958°.')
UD_H3 = T('Common mistakes', 'Erreurs fréquentes', 'Errores comunes', 'أخطاء شائعة', 'Errori comuni', 'טעויות נפוצות')
UD_L3 = [
    T('Degrees in a trig derivative: with x in degrees, d/dx sin x = (π/180) cos x, not cos x.',
      'Des degrés dans une dérivée trigonométrique : avec x en degrés, d/dx sin x = (π/180) cos x, et non cos x.',
      'Grados en una derivada trigonométrica: con x en grados, d/dx sin x = (π/180) cos x, no cos x.',
      'الدرجات في مشتقة مثلثية: إذا كانت x بالدرجات فإن d/dx sin x = (π/180) cos x وليس cos x.',
      'Gradi in una derivata trigonometrica: con x in gradi, d/dx sin x = (π/180) cos x, non cos x.',
      'מעלות בנגזרת טריגונומטרית: כש-x במעלות, d/dx sin x = (π/180) cos x ולא cos x.'),
    T('Mixed units in related rates: a radius in cm with a rate in m/s gives a wrong answer. Convert first.',
      'Des unités mélangées dans les taux liés : un rayon en cm avec un taux en m/s donne une réponse fausse. Convertissez d’abord.',
      'Unidades mezcladas en razones relacionadas: un radio en cm con una razón en m/s da una respuesta errónea. Convierte primero.',
      'خلط الوحدات في المعدلات المرتبطة: نصف قطر بالسنتيمتر مع معدل بـ m/s يعطي إجابة خاطئة. حوّل أولًا.',
      'Unità miste nei tassi correlati: un raggio in cm con un tasso in m/s dà una risposta sbagliata. Converti prima.',
      'יחידות מעורבות בקצבים קשורים: רדיוס בס״מ עם קצב ב-m/s נותן תשובה שגויה. המירו קודם.'),
    T('Forgetting the units of dx: a rate in litres per minute integrated over minutes is a volume in litres, not a rate.',
      'Oublier les unités de dx : un débit en litres par minute intégré sur des minutes est un volume en litres, pas un débit.',
      'Olvidar las unidades de dx: un caudal en litros por minuto integrado sobre minutos es un volumen en litros, no un caudal.',
      'نسيان وحدات dx: معدل باللتر لكل دقيقة مكامل على دقائق هو حجم باللتر، وليس معدلًا.',
      'Dimenticare le unità di dx: una portata in litri al minuto integrata nei minuti è un volume in litri, non una portata.',
      'שכחת היחידות של dx: ספיקה בליטרים לדקה שמשולבת לאורך דקות היא נפח בליטרים, לא ספיקה.'),
]
GOFUR = T('Going further:', 'Pour aller plus loin :', 'Para ir más allá:', 'للمزيد:', 'Per approfondire:', 'להעמקה:')
NIST811 = ('https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-4-two-classes-si-units-and-si-prefixes', 'NIST SP 811, chapter 4: SI units and prefixes')


def units_dims(lang, back, srcw):
    li = lambda xs: '<ul class="crs-how">' + ''.join(f'<li>{E(L(x, lang))}</li>' for x in xs) + '</ul>'  # noqa: E731
    b = (f'<p>{E(L(UD_P1, lang))}</p><h3>{E(L(UD_H1, lang))}</h3>{li(UD_L1)}<h3>{E(L(UD_H2, lang))}</h3>{li(UD_L2)}'
         f'<p>{E(L(UD_P2, lang))}</p><h3>{E(L(UD_H3, lang))}</h3>{li(UD_L3)}')
    nist = f'<a href="{NIST811[0]}" rel="noopener" lang="en"><bdi dir="ltr">{NIST811[1]}</bdi></a>'
    b += f'<p>{E(L(GOFUR, lang))} {osl("3.4", lang)}; {osl("3.5", lang)}; {nist}.</p>'
    b += f'<p class="crs-srcline">{srcw}<a href="{NIST811[0]}" rel="noopener">{NIST811[1]}</a>; <a href="{OSX("3.4")[1]}" rel="noopener">{OSX("3.4")[0]}</a>.</p>'
    return fold('units-dimensions', L(UD_T, lang), b, back)


# ---------------- Design exercise ----------------
DE_T = T('Design exercise: the least-material rain tank', 'Exercice de conception : la cuve à pluie la plus économe', 'Ejercicio de diseño: el tanque de lluvia con menos material',
         'تمرين تصميم: خزان مياه الأمطار بأقل مادة', 'Esercizio di progetto: la cisterna con meno materiale', 'תרגיל תכנון: מכל מי הגשמים עם הכי מעט חומר')
DE_P1 = T('Engineers do not just compute: they choose the shape that wastes the least. In this paper exercise you design an open-top cylindrical rainwater tank. Try it with the six steps from How to solve it and the Unit 9 roadmap before you open the solution.',
          'Les ingénieurs ne se contentent pas de calculer : ils choisissent la forme qui gaspille le moins. Dans cet exercice sur papier, vous concevez une cuve cylindrique ouverte pour l’eau de pluie. Essayez avec les six étapes de Comment résoudre et la feuille de route de l’unité 9 avant d’ouvrir la solution.',
          'Los ingenieros no solo calculan: eligen la forma que desperdicia menos. En este ejercicio en papel diseñas un tanque cilíndrico abierto para agua de lluvia. Inténtalo con los seis pasos de Cómo resolverlo y la hoja de ruta de la unidad 9 antes de abrir la solución.',
          'المهندسون لا يكتفون بالحساب: إنهم يختارون الشكل الأقل هدرًا. في هذا التمرين الورقي تصمّم خزانًا أسطوانيًا مفتوحًا لمياه الأمطار. جرّب بالخطوات الست من «كيف تحلّها» وخريطة طريق الوحدة 9 قبل أن تفتح الحل.',
          'Gli ingegneri non si limitano a calcolare: scelgono la forma che spreca meno. In questo esercizio su carta progetti una cisterna cilindrica aperta per l’acqua piovana. Provaci con i sei passi di Come risolverlo e il percorso dell’unità 9 prima di aprire la soluzione.',
          'מהנדסים לא רק מחשבים: הם בוחרים את הצורה שמבזבזת הכי מעט. בתרגיל הזה על הנייר תתכננו מכל גלילי פתוח למי גשמים. נסו עם ששת השלבים מ«איך פותרים» ומפת הדרכים של יחידה 9 לפני שתפתחו את הפתרון.')
DE_P2 = T('Design brief: an open-top cylinder (a bottom, no lid) must hold V = 1 m³ of rainwater. Which radius r and height h use the least sheet material, and how much?',
          'Cahier des charges : un cylindre ouvert (un fond, sans couvercle) doit contenir V = 1 m³ d’eau de pluie. Quels rayon r et hauteur h utilisent le moins de tôle, et combien ?',
          'Encargo: un cilindro abierto (con fondo, sin tapa) debe contener V = 1 m³ de agua de lluvia. ¿Qué radio r y qué altura h usan menos chapa, y cuánta?',
          'مواصفات التصميم: أسطوانة مفتوحة (لها قاع ولا غطاء) يجب أن تتسع لـ V = 1 m³ من مياه الأمطار. ما نصف القطر r والارتفاع h اللذان يستهلكان أقل صفائح، وكم تبلغ؟',
          'Specifica: un cilindro aperto (con fondo, senza coperchio) deve contenere V = 1 m³ di acqua piovana. Quali raggio r e altezza h usano meno lamiera, e quanta?',
          'דרישות: גליל פתוח (עם תחתית, בלי מכסה) צריך להכיל V = 1 m³ של מי גשמים. איזה רדיוס r ואיזה גובה h צורכים הכי מעט פח, וכמה?')
DE_STEPS = [
    T('Read and sketch: a cylinder of radius r and height h; the material is the bottom plus the side.',
      'Lire et esquisser : un cylindre de rayon r et de hauteur h ; la matière, c’est le fond plus la paroi.',
      'Lee y dibuja: un cilindro de radio r y altura h; el material es el fondo más la pared.',
      'اقرأ وارسم: أسطوانة نصف قطرها r وارتفاعها h؛ المادة هي القاع زائد الجدار الجانبي.',
      'Leggi e disegna: un cilindro di raggio r e altezza h; il materiale è il fondo più la parete.',
      'קראו ושרטטו: גליל ברדיוס r ובגובה h; החומר הוא התחתית ועוד הדופן.'),
    T('Name: we know V = πr²h = 1 m³; we want to minimize the area A = πr² + 2πrh, in m².',
      'Nommer : on sait que V = πr²h = 1 m³ ; on veut minimiser l’aire A = πr² + 2πrh, en m².',
      'Nombra: sabemos que V = πr²h = 1 m³; queremos minimizar el área A = πr² + 2πrh, en m².',
      'سمِّ: نعرف أن V = πr²h = 1 m³؛ ونريد تصغير المساحة A = πr² + 2πrh بوحدة m².',
      'Nomina: sappiamo che V = πr²h = 1 m³; vogliamo minimizzare l’area A = πr² + 2πrh, in m².',
      'תנו שמות: ידוע ש-V = πr²h = 1 m³; רוצים למזער את השטח A = πr² + 2πrh, ב-m².'),
    T('Choose the tool: optimization (Unit 9). Use the volume to remove h: h = 1/(πr²).',
      'Choisir l’outil : l’optimisation (unité 9). Utilisez le volume pour éliminer h : h = 1/(πr²).',
      'Elige la herramienta: optimización (unidad 9). Usa el volumen para eliminar h: h = 1/(πr²).',
      'اختر الأداة: التحسين (الوحدة 9). استخدم الحجم لحذف h: h = 1/(πr²).',
      'Scegli lo strumento: ottimizzazione (unità 9). Usa il volume per eliminare h: h = 1/(πr²).',
      'בחרו כלי: אופטימיזציה (יחידה 9). השתמשו בנפח כדי לסלק את h: h = 1/(πr²).'),
    T('Algebra first: A(r) = πr² + 2πr · 1/(πr²) = πr² + 2/r, for r > 0.',
      'L’algèbre d’abord : A(r) = πr² + 2πr · 1/(πr²) = πr² + 2/r, pour r > 0.',
      'Primero el álgebra: A(r) = πr² + 2πr · 1/(πr²) = πr² + 2/r, para r > 0.',
      'الجبر أولًا: A(r) = πr² + 2πr · 1/(πr²) = πr² + 2/r، حيث r > 0.',
      'Prima l’algebra: A(r) = πr² + 2πr · 1/(πr²) = πr² + 2/r, per r > 0.',
      'קודם אלגברה: A(r) = πr² + 2πr · 1/(πr²) = πr² + 2/r, עבור r > 0.'),
    T('Compute: A′(r) = 2πr − 2/r² = 0 gives r³ = 1/π, so r = (1/π)^(1/3) ≈ 0.6828 m. Then h = 1/(πr²) ≈ 0.6828 m and A ≈ 4.394 m².',
      'Calculer : A′(r) = 2πr − 2/r² = 0 donne r³ = 1/π, donc r = (1/π)^(1/3) ≈ 0,6828 m. Alors h = 1/(πr²) ≈ 0,6828 m et A ≈ 4,394 m².',
      'Calcula: A′(r) = 2πr − 2/r² = 0 da r³ = 1/π, así que r = (1/π)^(1/3) ≈ 0,6828 m. Entonces h = 1/(πr²) ≈ 0,6828 m y A ≈ 4,394 m².',
      'احسب: A′(r) = 2πr − 2/r² = 0 يعطي r³ = 1/π، إذن r = (1/π)^(1/3) ≈ 0.6828 m. ثم h = 1/(πr²) ≈ 0.6828 m وA ≈ 4.394 m².',
      'Calcola: A′(r) = 2πr − 2/r² = 0 dà r³ = 1/π, quindi r = (1/π)^(1/3) ≈ 0,6828 m. Allora h = 1/(πr²) ≈ 0,6828 m e A ≈ 4,394 m².',
      'חשבו: A′(r) = 2πr − 2/r² = 0 נותן r³ = 1/π, ולכן r = (1/π)^(1/3) ≈ 0.6828 m. אז h = 1/(πr²) ≈ 0.6828 m ו-A ≈ 4.394 m².'),
    T('Check: A″(r) = 2π + 4/r³ > 0, so this is a minimum, and the area comes out in m². Notice h = r: the best open tank is exactly as tall as its radius, while a closed can needs h = 2r (Example 9.1).',
      'Vérifier : A″(r) = 2π + 4/r³ > 0, c’est donc un minimum, et l’aire sort en m². Remarquez h = r : la meilleure cuve ouverte est exactement aussi haute que son rayon, alors qu’une boîte fermée demande h = 2r (exemple 9.1).',
      'Comprueba: A″(r) = 2π + 4/r³ > 0, así que es un mínimo, y el área sale en m². Fíjate en que h = r: el mejor tanque abierto es exactamente tan alto como su radio, mientras que una lata cerrada necesita h = 2r (ejemplo 9.1).',
      'تحقّق: A″(r) = 2π + 4/r³ > 0، إذن هذه قيمة صغرى، والمساحة تخرج بوحدة m². لاحظ أن h = r: أفضل خزان مفتوح ارتفاعه يساوي نصف قطره تمامًا، بينما تحتاج العلبة المغلقة إلى h = 2r (المثال 9.1).',
      'Controlla: A″(r) = 2π + 4/r³ > 0, quindi è un minimo, e l’area esce in m². Nota che h = r: la cisterna aperta migliore è alta esattamente quanto il suo raggio, mentre una lattina chiusa richiede h = 2r (esempio 9.1).',
      'בדקו: A″(r) = 2π + 4/r³ > 0, ולכן זו נקודת מינימום, והשטח יוצא ב-m². שימו לב ש-h = r: המכל הפתוח הטוב ביותר גבוה בדיוק כמו הרדיוס שלו, ואילו פחית סגורה צריכה h = 2r (דוגמה 9.1).'),
]
DE_ANS = T('r = h ≈ 0.683 m, using about 4.39 m² of material.', 'r = h ≈ 0,683 m, avec environ 4,39 m² de matière.', 'r = h ≈ 0,683 m, con unos 4,39 m² de material.',
           'r = h ≈ 0.683 m، باستخدام نحو 4.39 m² من المادة.', 'r = h ≈ 0,683 m, con circa 4,39 m² di materiale.', 'r = h ≈ 0.683 m, עם כ-4.39 m² של חומר.')
DE_P3 = T('The trade-off: a tank with the same volume but twice as tall as its radius (h = 2r) has r = (1/(2π))^(1/3) ≈ 0.5419 m and needs A ≈ 4.613 m², about 5% more material.',
          'Le compromis : une cuve de même volume mais deux fois plus haute que son rayon (h = 2r) a r = (1/(2π))^(1/3) ≈ 0,5419 m et demande A ≈ 4,613 m², environ 5 % de matière en plus.',
          'La compensación: un tanque con el mismo volumen pero el doble de alto que su radio (h = 2r) tiene r = (1/(2π))^(1/3) ≈ 0,5419 m y necesita A ≈ 4,613 m², un 5 % más de material.',
          'المقايضة: خزان بالحجم نفسه لكن ارتفاعه ضعف نصف قطره (h = 2r) يكون r = (1/(2π))^(1/3) ≈ 0.5419 m ويحتاج A ≈ 4.613 m²، أي نحو 5% مادة أكثر.',
          'Il compromesso: una cisterna con lo stesso volume ma alta il doppio del raggio (h = 2r) ha r = (1/(2π))^(1/3) ≈ 0,5419 m e richiede A ≈ 4,613 m², circa il 5% di materiale in più.',
          'הפשרה: מכל באותו נפח אבל בגובה כפול מהרדיוס (h = 2r) יש לו r = (1/(2π))^(1/3) ≈ 0.5419 m והוא צריך A ≈ 4.613 m², בערך 5% יותר חומר.')
DE_P4 = T('Your turn: design the open tank for V = 2 m³. What are r, h and the area?',
          'À vous : concevez la cuve ouverte pour V = 2 m³. Que valent r, h et l’aire ?',
          'Tu turno: diseña el tanque abierto para V = 2 m³. ¿Cuánto valen r, h y el área?',
          'دورك: صمّم الخزان المفتوح لـ V = 2 m³. ما قيم r وh والمساحة؟',
          'Tocca a te: progetta la cisterna aperta per V = 2 m³. Quanto valgono r, h e l’area?',
          'תורכם: תכננו את המכל הפתוח עבור V = 2 m³. מהם r, h והשטח?')
DE_A4 = T('h = 2/(πr²), so A = πr² + 4/r. A′ = 2πr − 4/r² = 0 gives r³ = 2/π: r = h ≈ 0.8603 m and A ≈ 6.975 m².',
          'h = 2/(πr²), donc A = πr² + 4/r. A′ = 2πr − 4/r² = 0 donne r³ = 2/π : r = h ≈ 0,8603 m et A ≈ 6,975 m².',
          'h = 2/(πr²), así que A = πr² + 4/r. A′ = 2πr − 4/r² = 0 da r³ = 2/π: r = h ≈ 0,8603 m y A ≈ 6,975 m².',
          'h = 2/(πr²)، إذن A = πr² + 4/r. والمعادلة A′ = 2πr − 4/r² = 0 تعطي r³ = 2/π: r = h ≈ 0.8603 m وA ≈ 6.975 m².',
          'h = 2/(πr²), quindi A = πr² + 4/r. A′ = 2πr − 4/r² = 0 dà r³ = 2/π: r = h ≈ 0,8603 m e A ≈ 6,975 m².',
          'h = 2/(πr²), ולכן A = πr² + 4/r. A′ = 2πr − 4/r² = 0 נותן r³ = 2/π: r = h ≈ 0.8603 m ו-A ≈ 6.975 m².')
EPA = ('https://www.epa.gov/soakuptherain/soak-rain-rain-barrels', 'US EPA: Soak Up the Rain, rain barrels')


def design(lang, back, H, srcw):
    b = f'<p>{E(L(DE_P1, lang))}</p><p>{E(L(DE_P2, lang))}</p>'
    b += (f'<details><summary class="btn">{H["steps"]}</summary><ol class="crs-how">' + ''.join(f'<li>{E(L(s, lang))}</li>' for s in DE_STEPS) +
          f'</ol><p class="crs-ans"><strong>{H["ans"]}</strong> {E(L(DE_ANS, lang))}</p></details>')
    b += f'<p>{E(L(DE_P3, lang))}</p><p>{E(L(DE_P4, lang))}</p><details><summary class="btn">{H["show"]}</summary><p>{E(L(DE_A4, lang))}</p></details>'
    b += f'<p class="crs-srcline">{srcw}<a href="{OSX("4.7")[1]}" rel="noopener">{OSX("4.7")[0]}</a>; <a href="{EPA[0]}" rel="noopener">{EPA[1]}</a>.</p>'
    return fold('design-exercise', L(DE_T, lang), b, back)


# ---------------- smaller updates ----------------
KEYWORDS = T('Calculus I, free calculus course, limits, derivatives, related rates, optimization, integrals, OpenStax Calculus Volume 1',
             'Analyse I, cours gratuit d’analyse, limites, dérivées, taux liés, optimisation, intégrales, OpenStax Calculus Volume 1',
             'Cálculo I, curso gratuito de cálculo, límites, derivadas, razones relacionadas, optimización, integrales, OpenStax Calculus Volume 1',
             'التفاضل والتكامل 1, مقرر مجاني, النهايات, المشتقات, المعدلات المرتبطة, التحسين, التكاملات, OpenStax Calculus Volume 1',
             'Analisi I, corso gratuito di analisi, limiti, derivate, tassi correlati, ottimizzazione, integrali, OpenStax Calculus Volume 1',
             'חשבון אינפיניטסימלי 1, קורס חינמי, גבולות, נגזרות, קצבים קשורים, אופטימיזציה, אינטגרלים, OpenStax Calculus Volume 1')
TEACH_COUNT = {'en': ('the 6 units', 'the 10 units'), 'fr': ('les 6 unités', 'les 10 unités'), 'es': ('las 6 unidades', 'las 10 unidades'),
               'it': ('le 6 unità', 'le 10 unità'), 'ar': ('الوحدات الست', 'الوحدات العشر'), 'he': ('שש היחידות', 'עשר היחידות')}
TEACH_VIDEO = T('Each unit also opens with free MIT OpenCourseWare lecture videos, a step-by-step solving roadmap and a “Try it” checkpoint.',
                'Chaque unité s’ouvre aussi sur des vidéos de cours gratuites du MIT OpenCourseWare, une feuille de route pas à pas et un point d’étape « À vous ».',
                'Cada unidad se abre además con videos gratuitos de clases del MIT OpenCourseWare, una hoja de ruta paso a paso y un punto de control «Tu turno».',
                'وتبدأ كل وحدة أيضًا بمقاطع محاضرات مجانية من MIT OpenCourseWare، وخريطة طريق للحل خطوة بخطوة، ونقطة تحقق «جرّب بنفسك».',
                'Ogni unità si apre anche con video di lezioni gratuiti del MIT OpenCourseWare, un percorso di risoluzione passo passo e una verifica «Prova tu».',
                'כל יחידה גם נפתחת בסרטוני הרצאות חינמיים של MIT OpenCourseWare, מפת דרכים לפתרון צעד אחר צעד ונקודת בדיקה «נסו בעצמכם».')
MIDTERM = {'en': '1–3', 'fr': '1–3', 'es': '1–3', 'it': '1–3', 'ar': '1–3', 'he': '1–3'}
FINAL6 = (T('Find the absolute maximum and minimum of f(x) = x³ − 6x² + 9x + 1 on [0, 4].',
            'Trouvez le maximum et le minimum absolus de f(x) = x³ − 6x² + 9x + 1 sur [0, 4].',
            'Halla el máximo y el mínimo absolutos de f(x) = x³ − 6x² + 9x + 1 en [0, 4].',
            'أوجد القيمة العظمى المطلقة والصغرى المطلقة للدالة f(x) = x³ − 6x² + 9x + 1 على [0, 4].',
            'Trova il massimo e il minimo assoluti di f(x) = x³ − 6x² + 9x + 1 su [0, 4].',
            'מצאו את המקסימום והמינימום המוחלטים של f(x) = x³ − 6x² + 9x + 1 בקטע [0, 4].'),
          [T('f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3) = 0 at x = 1 and x = 3.', 'f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3) = 0 en x = 1 et x = 3.',
             'f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3) = 0 en x = 1 y x = 3.', 'f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3) = 0 عند x = 1 وx = 3.',
             'f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3) = 0 in x = 1 e x = 3.', 'f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3) = 0 ב-x = 1 וב-x = 3.'),
           T('Compare the critical points and the endpoints: f(0) = 1, f(1) = 5, f(3) = 1, f(4) = 5.', 'Comparez points critiques et bornes : f(0) = 1, f(1) = 5, f(3) = 1, f(4) = 5.',
             'Compara los puntos críticos y los extremos: f(0) = 1, f(1) = 5, f(3) = 1, f(4) = 5.', 'قارن النقاط الحرجة وطرفي الفترة: f(0) = 1، f(1) = 5، f(3) = 1، f(4) = 5.',
             'Confronta punti critici ed estremi: f(0) = 1, f(1) = 5, f(3) = 1, f(4) = 5.', 'השוו בין הנקודות הקריטיות לקצוות: f(0) = 1, f(1) = 5, f(3) = 1, f(4) = 5.')],
          T('Maximum 5 (at x = 1 and x = 4); minimum 1 (at x = 0 and x = 3).', 'Maximum 5 (en x = 1 et x = 4) ; minimum 1 (en x = 0 et x = 3).',
            'Máximo 5 (en x = 1 y x = 4); mínimo 1 (en x = 0 y x = 3).', 'العظمى 5 (عند x = 1 وx = 4)؛ والصغرى 1 (عند x = 0 وx = 3).',
            'Massimo 5 (in x = 1 e x = 4); minimo 1 (in x = 0 e x = 3).', 'מקסימום 5 (ב-x = 1 וב-x = 4); מינימום 1 (ב-x = 0 וב-x = 3).'))
FS_TEX = [r"\lim_{x\to0}\frac{\sin x}{x}=1", r"(a^x)'=a^x\ln a,\ (\log_a x)'=\frac{1}{x\ln a}", r"(\sin^{-1}x)'=\frac{1}{\sqrt{1-x^2}},\ (\tan^{-1}x)'=\frac{1}{1+x^2}"]
CONST = [('√2', '1.414213562…'), ('ln 10', '2.302585093…'), ('1°', 'π/180 ≈ 0.0174533 rad'),
         (T('Standard gravity, g₀', 'Pesanteur normale, g₀', 'Gravedad estándar, g₀', 'الجاذبية المعيارية، g₀', 'Gravità standard, g₀', 'כבידה תקנית, g₀'), '9.80665 m/s²')]
DEC = {'fr', 'es', 'it'}
GLOSS = [T('Implicit differentiation', 'Dérivation implicite', 'Derivación implícita', 'الاشتقاق الضمني', 'Derivazione implicita', 'גזירה סתומה'),
         T('Differentiate both sides of an equation in x and y, treating y as a function of x.', 'Dériver les deux membres d’une équation en x et y, en traitant y comme une fonction de x.',
           'Derivar ambos lados de una ecuación en x e y, tratando y como función de x.', 'اشتقاق طرفي معادلة في x وy مع اعتبار y دالة في x.',
           'Derivare entrambi i membri di un’equazione in x e y, trattando y come funzione di x.', 'גזירת שני האגפים של משוואה ב-x וב-y, כש-y נחשב פונקציה של x.'),
         T('Intermediate Value Theorem', 'Théorème des valeurs intermédiaires', 'Teorema del valor intermedio', 'مبرهنة القيمة الوسيطة', 'Teorema dei valori intermedi', 'משפט ערך הביניים'),
         T('A continuous function on [a, b] takes every value between f(a) and f(b).', 'Une fonction continue sur [a, b] prend toute valeur comprise entre f(a) et f(b).',
           'Una función continua en [a, b] toma todo valor entre f(a) y f(b).', 'الدالة المتصلة على [a, b] تأخذ كل قيمة بين f(a) وf(b).',
           'Una funzione continua su [a, b] assume ogni valore tra f(a) e f(b).', 'פונקציה רציפה ב-[a, b] מקבלת כל ערך שבין f(a) ל-f(b).'),
         T('Inverse function', 'Fonction réciproque', 'Función inversa', 'الدالة العكسية', 'Funzione inversa', 'פונקציה הפוכה'),
         T('A function f⁻¹ that undoes f: f⁻¹(f(x)) = x.', 'Une fonction f⁻¹ qui défait f : f⁻¹(f(x)) = x.', 'Una función f⁻¹ que deshace f: f⁻¹(f(x)) = x.',
           'دالة f⁻¹ تلغي أثر f: f⁻¹(f(x)) = x.', 'Una funzione f⁻¹ che annulla f: f⁻¹(f(x)) = x.', 'פונקציה f⁻¹ שמבטלת את f: f⁻¹(f(x)) = x.'),
         T('Related rates', 'Taux liés', 'Razones relacionadas', 'المعدلات المرتبطة', 'Tassi correlati', 'קצבים קשורים'),
         T('Rates of change linked by an equation, found by differentiating it with respect to time.', 'Taux de variation liés par une équation, trouvés en la dérivant par rapport au temps.',
           'Razones de cambio ligadas por una ecuación, halladas derivándola respecto al tiempo.', 'معدلات تغيّر تربطها معادلة، نجدها باشتقاقها بالنسبة إلى الزمن.',
           'Tassi di variazione legati da un’equazione, trovati derivandola rispetto al tempo.', 'קצבי שינוי שקשורים במשוואה, ומוצאים אותם בגזירתה לפי הזמן.')]


def sortkey(t):
    return ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c)).casefold()


def glossary(s, lang):
    a = s.index('<dl class="crs-gl">')
    b = s.index('</dl>', a) + 5
    pairs = re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>', s[a:b], re.S)
    for i in range(0, len(GLOSS), 2):
        pairs.append((E(L(GLOSS[i], lang)), E(L(GLOSS[i + 1], lang))))
    pairs.sort(key=lambda p: sortkey(re.sub(r'<[^>]+>', '', p[0])))
    out, cur = ['<dl class="crs-gl">'], None
    for dt, dd in pairs:
        ch = sortkey(re.sub(r'<[^>]+>', '', dt))[:1].upper()
        if ch != cur:
            out.append(f'<div class="crs-gl-ltr">{ch}</div>')
            cur = ch
        out.append(f'<div class="crs-gl-row"><dt>{dt}</dt><dd>{dd}</dd></div>')
    out.append('</dl>')
    return s[:a] + ''.join(out) + s[b:], len(pairs)


def apply(s, lang, O, H, UNITS, EXMAP, bidi):
    back = H['back']
    srcw = re.search(r'<p class="crs-src">([^<]*)<a href="https://physics.nist.gov', s).group(1)
    srcw = {'en': 'Sources: ', 'fr': 'Sources : ', 'es': 'Fuentes: ', 'ar': 'المصادر: ', 'it': 'Fonti: ', 'he': 'מקורות: '}[lang]
    # meta keywords: drop the kids-map list on this page
    s = re.sub(r'<meta content="[^"]*" name="keywords"/?>\n?', '', s)  # second (older) keywords tag on the language pages
    s = re.sub(r'(<meta name="keywords" content=")[^"]*(")', lambda m: m.group(1) + html.escape(L(KEYWORDS, lang)) + m.group(2), s, count=1)
    # For Teachers
    old, new = TEACH_COUNT[lang]
    i = s.index('id="teachers"')
    j = s.index('</p>', i)
    seg = s[i:j]
    assert old in seg, (lang, 'teach count')
    s = s[:i] + seg.replace(old, new) + ' ' + bidi(f'<span>{E(L(TEACH_VIDEO, lang))}</span>')[6:-7] + s[j:]
    # Learning outcomes: one row per unit objective
    i = s.index('<section id="outcomes">')
    tb = s.index('<tbody>', i) + 7
    te = s.index('</tbody>', tb)
    rows = []
    for n, u in enumerate(UNITS, 1):
        kick = H['kick'].replace('{n}', str(n))
        for x in u['obj']:
            txt = O[int(x.unit[1])]['obj'][x.i] if isinstance(x, OLD) else bidi(f'<td>{E(L(x, lang))}</td>')[4:-5]
            rows.append(f'<tr><td>{txt}</td><td>{kick}</td></tr>')
    s = s[:tb] + ''.join(rows) + s[te:]
    # How to solve it + Units and dimensions before the units, Design exercise after them
    k = s.index('<span id="progress"></span><!-- OCW-U:START -->')
    s = s[:k] + bidi(how(lang, back) + units_dims(lang, back, srcw)) + s[k:]
    k = s.index('<!-- OCW-U:END -->') + len('<!-- OCW-U:END -->')
    s = s[:k] + bidi(design(lang, back, H, srcw)) + s[k:]
    # Exams: midterm now covers Units 1–6; a sixth final problem (absolute extrema, Unit 8)
    i = s.index('<section id="exam">')
    h = re.search(r'<h3>[^<]*(?:<bdi dir="ltr">)?1–3(?:</bdi>)?[^<]*</h3>', s[i:])
    s = s[:i + h.start()] + h.group(0).replace('1–3', '1–6') + s[i + h.end():]
    fin = s.index('<ol class="crs-prac">', s.index('</ol>', s.index('<ol class="crs-prac">', i)))

    # the final set's closing </ol> is the last crs-prac close inside the exam section
    sec_end = s.index('</section>', i)
    fend = s.rindex('</ol>', i, sec_end)
    exs = s[i:sec_end]
    showfull = re.findall(r'<summary class="btn">(.*?)</summary>', exs)[-1]
    q, steps, a = FINAL6
    li = (f'<li><p>{E(L(q, lang))}</p><details><summary class="btn">{showfull}</summary><ol>' + ''.join(f'<li>{E(L(x, lang))}</li>' for x in steps) +
          f'</ol><p class="crs-ans"><strong>{H["ans"]}</strong> {E(L(a, lang))}</p></details></li>')
    s = s[:fend] + bidi(li) + s[fend:]
    # Formula sheet: three more lines (now 19, AERO 101 has 18)
    i = s.index('<section id="formulas">')
    j = s.index('</div><h3>', i)
    from importlib import import_module
    gen = import_module('__main__')
    s = s[:j] + ''.join(f'<div class="crs-math">{gen.tex_slot(t)}</div>' for t in FS_TEX) + s[j:]
    # Constants: four more rows (now 8, as AERO 101)
    i = s.index('</tbody>', s.index('<h3>', j))
    rows = ''
    for nm, val in CONST:
        v = val.replace('.', ',') if lang in DEC else val
        rows += f'<tr><td>{E(L(nm, lang))}</td><td>{E(v)}</td></tr>'
    s = s[:i] + bidi(rows) + s[i:]
    # Glossary with letter headings, as AERO 101
    s, _ = glossary(s, lang)
    # Speed (Dec 7): closed sections are not styled or laid out at load. A closed <details> already hides its content;
    # display:none also skips the style and layout work for it (mobile Total Blocking Time 450 ms -> 150 ms in tests).
    # Opening a section, Expand Sections, print and #links (the browser opens the section first) work as before.
    if 'id="crs-closed-skip"' not in s:
        s = s.replace('</head>', '<style id="crs-closed-skip">.crs details:not([open])>:not(summary){display:none}'
                      # batchb.css (solution-page print rules) hides every child of main except a few solution blocks; keep the course
                      '@media print{html body.toc-sub.crs-page main#main>.crs[class]{display:block!important}}'
                      # AERO title T1 without :has(.crs): the course div arrives late on this long page, so the title would reflow (CLS)
                      'html body.pranjay.crs-page .page-hero.hero-learn .page-hero-content h1{display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;gap:.12em!important;font-size:36px!important;font-weight:600!important;letter-spacing:-0.01em!important;line-height:1.2!important;color:#111!important;text-shadow:none!important;text-align:center!important;text-transform:none!important;overflow-wrap:normal!important;word-break:normal!important;hyphens:manual!important}'
                      'html body.pranjay.crs-page .page-hero.hero-learn .page-hero-content h1 .crs-t-line{display:block!important;font-size:inherit!important;font-weight:inherit!important;letter-spacing:inherit!important;line-height:inherit!important;color:inherit!important;text-shadow:none!important;text-transform:none!important;white-space:nowrap!important}'
                      '@media (max-width:767px){html body.pranjay.crs-page .page-hero.hero-learn .page-hero-content h1{font-size:20.25px!important;width:calc(100vw - 2rem)!important;max-width:calc(100vw - 2rem)!important;margin-left:calc(50% - (100vw - 2rem) / 2)!important;margin-right:calc(50% - (100vw - 2rem) / 2)!important}}'
                      '</style></head>', 1)
    # course scripts: films and the flashcard/quiz app
    pre = '' if lang == 'en' else '../'
    m = re.search(r'assets/courses\.js\?v=[^"]+" defer></script>', s)
    add = f'<script src="{pre}assets/courses/nasa-film.js?v=20261128a" defer></script><script src="{pre}assets/courses/check.js?v=20261204a" defer></script>'
    s = re.sub(r'(assets/courses\.js\?v=)[0-9a-z]+', r'\g<1>20261207i', s)  # courses.js changed on Dec 7 (one layout read for Back to top)
    m = re.search(r'assets/courses\.js\?v=[^"]+" defer></script>', s)
    if 'assets/courses/check.js' not in s:
        s = s[:m.end()] + add + s[m.end():]
    # study-guide PDF: point at the current upload (media manifest)
    import json, os
    man = json.load(open(os.path.join(os.path.dirname(__file__), '../../../assets/data/media-manifest.json')))
    key = 'courses/Calculus_I_Study_Guide%s.pdf' % ('' if lang == 'en' else '_' + lang)
    if key in man:  # guide PDFs deleted Dec 16 2026 (owner); only an on-request rebuild adds one back
        s = re.sub(r'https://media\.savingplanets\.com/courses/Calculus_I_Study_Guide[^"]*\.pdf', man[key]['url'], s)
    # Readings: the companion Solving Guide PDF (scripts/calc1-solving-guide.py builds it from this page)
    sg = ('' if lang == 'en' else '../') + 'assets/courses/Calculus_I_Solving_Guide' + ('' if lang == 'en' else '_' + lang) + '.pdf'
    sgp = sg.replace('../', '')
    npages = ''
    if os.path.exists(os.path.join(os.path.dirname(__file__), '../../../', sgp)):
        import subprocess  # pdfinfo (poppler); pypdf clashes with scripts/courses/struct.py here
        try:
            out = subprocess.run(['pdfinfo', os.path.join(os.path.dirname(__file__), '../../../', sgp)], capture_output=True, text=True).stdout
            npages = int(re.search(r'Pages:\s+(\d+)', out).group(1))
        except Exception:
            npages = ''
    SGH = T('Companion solving guide', 'Guide de résolution compagnon', 'Guía de resolución complementaria', 'دليل الحل المرافق', 'Guida alla risoluzione di accompagnamento', 'מדריך פתרון נלווה')
    SGT = T('Saving Planets Calculus I Solving Guide', 'Guide de résolution Saving Planets, Analyse I', 'Guía de resolución Saving Planets de Cálculo I', 'دليل الحل من Saving Planets للتفاضل والتكامل 1', 'Guida alla risoluzione Saving Planets di Analisi I', 'מדריך הפתרון של Saving Planets לחשבון דיפרנציאלי ואינטגרלי 1')
    SGM = T('PDF, {n} pages', 'PDF, {n} pages', 'PDF, {n} páginas', 'PDF، {n} صفحة', 'PDF, {n} pagine', 'PDF, {n} עמודים')
    SGD = T('Every unit’s solving roadmap, algebra refresher, worked examples, Try it checkpoint, practice set and common misconceptions in one printable file, each unit tied to its exact OpenStax Calculus Volume 1 sections, with an answer key at the end. Free original Saving Planets work; not endorsed by OpenStax.',
            'La feuille de route, le rappel d’algèbre, les exemples résolus, l’exercice « À vous », la série d’exercices et les erreurs courantes de chaque unité dans un seul fichier imprimable, chaque unité reliée à ses sections exactes d’OpenStax Calculus Volume 1, avec un corrigé à la fin. Œuvre originale et gratuite de Saving Planets ; non approuvée par OpenStax.',
            'La hoja de ruta, el repaso de álgebra, los ejemplos resueltos, el «Inténtalo», la serie de práctica y los errores comunes de cada unidad en un solo archivo imprimible, cada unidad vinculada a sus secciones exactas de OpenStax Calculus Volume 1, con clave de respuestas al final. Obra original y gratuita de Saving Planets; no avalada por OpenStax.',
            'خريطة طريق الحل ومراجعة الجبر والأمثلة المحلولة و«جرّب بنفسك» ومجموعة التمارين والأخطاء الشائعة لكل وحدة في ملف واحد قابل للطباعة، وكل وحدة مرتبطة بأقسامها الدقيقة من OpenStax Calculus Volume 1، مع مفتاح للإجابات في النهاية. عمل أصلي مجاني من Saving Planets؛ لا تزكّيه OpenStax.',
            'Il percorso di risoluzione, il ripasso di algebra, gli esempi svolti, il «Prova tu», la serie di esercizi e gli errori comuni di ogni unità in un unico file stampabile, ogni unità collegata alle sue sezioni esatte di OpenStax Calculus Volume 1, con le soluzioni alla fine. Opera originale e gratuita di Saving Planets; non approvata da OpenStax.',
            'מפת הדרכים לפתרון, חזרה באלגברה, דוגמאות פתורות, „נסו בעצמכם”, סדרת תרגול וטעויות נפוצות של כל יחידה בקובץ אחד להדפסה, כל יחידה מקושרת לסעיפים המדויקים שלה ב־OpenStax Calculus Volume 1, עם מפתח תשובות בסוף. יצירה מקורית וחינמית של Saving Planets; אינה מאושרת על ידי OpenStax.')
    meta = ' (' + L(SGM, lang).replace('{n}', str(npages)) + ')' if npages else ''
    block = (f'<div class="crs-book" id="solving-guide"><h3>{L(SGH, lang)}</h3><p><a href="{sg}" type="application/pdf">{html.escape(L(SGT, lang))}</a>{meta}. {L(SGD, lang)}</p></div>')
    # Dec 15 2026 (owner): no guide PDFs on Calculus I; the strings above stay for an on-request rebuild
    import sys as _sys
    _sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))
    from course_ux import drop_guide_pdfs
    return drop_guide_pdfs(s)
