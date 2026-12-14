"""Drawing and CAD Toolkit: 9 panels (Dec 13 2026). tk-units, tk-trig and tk-circ are the Physics I panels (already worked by
hand there); the other six are new for CAD, each with 2 worked examples, 4 practice problems and 1 mistake. Every new
answer was worked by hand and checked in Python (see /workspace/course-tplus/batch3-plan.md)."""
from phys1_plus.toolkit import PANELS as _P1
from .common import T


def N(s):
    """A string that is the same in all six languages (numbers, symbols)."""
    return T(s, s, s, s, s, s)


def _get(panels, pid, **over):
    return {**[p for p in panels if p['id'] == pid][0], **over}


SCALE = dict(id='tk-scale', read=('pre', '6.5'),
 short=T('ratios and drawing scale', 'les rapports et l’échelle d’un dessin', 'las razones y la escala de un dibujo', 'النِّسَب ومقياس الرسم', 'i rapporti e la scala di un disegno', 'יחסים וקנה מידה בשרטוט'),
 title=T('Ratios and drawing scale', 'Rapports et échelle d’un dessin', 'Razones y escala de un dibujo', 'النِّسَب ومقياس الرسم', 'Rapporti e scala di un disegno', 'יחסים וקנה מידה בשרטוט'),
 explain=[
  T('A scale compares drawing size with real size: scale = drawing ÷ real. A scale of 1:2 means the drawing is half size (0.5); 2:1 means it is drawn twice as large (2). Because the two sizes are in the same unit, a scale has no unit.',
    'Une échelle compare la taille sur le dessin à la taille réelle : échelle = dessin ÷ réel. Une échelle 1:2 signifie que le dessin est à demi-taille (0,5) ; 2:1 qu’il est dessiné deux fois plus grand (2). Les deux tailles ayant la même unité, une échelle n’a pas d’unité.',
    'Una escala compara el tamaño del dibujo con el real: escala = dibujo ÷ real. Una escala 1:2 significa que el dibujo tiene la mitad del tamaño (0,5); 2:1 que está dibujado al doble (2). Como ambos tamaños están en la misma unidad, una escala no tiene unidad.',
    'يقارن المقياس حجم الرسم بالحجم الحقيقي: المقياس = الرسم ÷ الحقيقي. المقياس 1:2 يعني أن الرسم بنصف الحجم (0.5)، والمقياس 2:1 يعني أنه مرسوم بضعف الحجم (2). ولأن الحجمين بالوحدة نفسها فلا وحدة للمقياس.',
    'Una scala confronta la dimensione sul disegno con quella reale: scala = disegno ÷ reale. Una scala 1:2 significa che il disegno è a metà grandezza (0,5); 2:1 che è disegnato al doppio (2). Poiché le due misure hanno la stessa unità, una scala non ha unità.',
    'קנה מידה משווה את הגודל בשרטוט לגודל האמיתי: קנה מידה = שרטוט ÷ אמיתי. קנה מידה 1:2 פירושו שהשרטוט בחצי גודל (0.5); 2:1 פירושו שהוא משורטט בגודל כפול (2). מכיוון ששני הגדלים באותה יחידה, לקנה מידה אין יחידה.'),
  T('Dimensions on a drawing always show the real size, not the drawn size. To find a drawn length multiply the real length by the scale; to find the real length divide the drawn length by the scale. This is a proportion, so cross-multiplying also works.',
    'Les cotes d’un dessin indiquent toujours la taille réelle, pas la taille dessinée. Pour trouver une longueur dessinée, multipliez la longueur réelle par l’échelle ; pour trouver la longueur réelle, divisez la longueur dessinée par l’échelle. C’est une proportion : le produit en croix marche aussi.',
    'Las cotas de un dibujo muestran siempre el tamaño real, no el dibujado. Para hallar una longitud dibujada, multiplica la real por la escala; para hallar la real, divide la dibujada entre la escala. Es una proporción, así que también sirve multiplicar en cruz.',
    'تُظهر الأبعاد على الرسم دائمًا الحجم الحقيقي لا المرسوم. لإيجاد طول مرسوم اضرب الطول الحقيقي في المقياس، ولإيجاد الطول الحقيقي اقسم المرسوم على المقياس. وهذه تناسب، فيصلح أيضًا الضرب التبادلي.',
    'Le quote di un disegno mostrano sempre la dimensione reale, non quella disegnata. Per trovare una lunghezza disegnata moltiplica quella reale per la scala; per trovare quella reale dividi quella disegnata per la scala. È una proporzione, quindi funziona anche il prodotto in croce.',
    'המידות בשרטוט מראות תמיד את הגודל האמיתי ולא את המשורטט. כדי למצוא אורך משורטט כפלו את האורך האמיתי בקנה המידה; כדי למצוא אורך אמיתי חלקו את המשורטט בקנה המידה. זה יחס, ולכן גם כפל בצלב עובד.')],
 tex='\\text{scale}=\\frac{\\text{drawing}}{\\text{real}},\\qquad \\text{drawing}=\\text{scale}\\times\\text{real}',
 textx='scale = drawing/real, drawing = scale × real',
 examples=[
  dict(q=T('A 600 mm shaft is drawn at 1:5. How long is the line on paper?', 'Un arbre de 600 mm est dessiné à l’échelle 1:5. Quelle est la longueur du trait sur le papier ?', 'Un eje de 600 mm se dibuja a escala 1:5. ¿Cuánto mide la línea en el papel?', 'عمود طوله 600 mm يُرسم بمقياس 1:5. ما طول الخط على الورق؟', 'Un albero di 600 mm è disegnato in scala 1:5. Quanto è lunga la linea sul foglio?', 'ציר באורך 600 mm משורטט בקנה מידה 1:5. מה אורך הקו על הנייר?'),
       steps=['scale = 1/5 = 0.2', 'drawing = 0.2 × 600'], a='120 mm'),
  dict(q=T('A hole is drawn 14 mm across at 2:1. What diameter does the drawing’s dimension show?', 'Un trou est dessiné avec 14 mm de large à l’échelle 2:1. Quel diamètre la cote indique-t-elle ?', 'Un agujero se dibuja con 14 mm de ancho a escala 2:1. ¿Qué diámetro muestra la cota?', 'ثقب مرسوم بعرض 14 mm بمقياس 2:1. ما القطر الذي تُظهره الكوتة؟', 'Un foro è disegnato largo 14 mm in scala 2:1. Quale diametro indica la quota?', 'חור משורטט ברוחב 14 mm בקנה מידה 2:1. איזה קוטר מראה המידה?'),
       steps=['scale = 2', 'real = drawn ÷ scale = 14 ÷ 2'], a='7 mm')],
 practice=[
  (T('A 1,200 mm beam is drawn at 1:20. Find the drawn length.', 'Une poutre de 1 200 mm est dessinée à 1:20. Trouvez la longueur dessinée.', 'Una viga de 1 200 mm se dibuja a 1:20. Halla la longitud dibujada.', 'عارضة طولها 1200 mm تُرسم بمقياس 1:20. أوجد الطول المرسوم.', 'Una trave di 1 200 mm è disegnata a 1:20. Trova la lunghezza disegnata.', 'קורה באורך 1,200 mm משורטטת ב־1:20. מצאו את האורך המשורטט.'),
   T('Multiply by 1/20.', 'Multipliez par 1/20.', 'Multiplica por 1/20.', 'اضرب في 1/20.', 'Moltiplica per 1/20.', 'כפלו ב־1/20.'), '60 mm'),
  (T('A line measures 42 mm on a drawing at 1:3. What is the real length?', 'Un trait mesure 42 mm sur un dessin à 1:3. Quelle est la longueur réelle ?', 'Una línea mide 42 mm en un dibujo a 1:3. ¿Cuál es la longitud real?', 'خط يقيس 42 mm على رسم بمقياس 1:3. ما الطول الحقيقي؟', 'Una linea misura 42 mm su un disegno a 1:3. Qual è la lunghezza reale?', 'קו מודד 42 mm בשרטוט ב־1:3. מה האורך האמיתי?'),
   T('Divide by the scale 1/3, which is the same as multiplying by 3.', 'Divisez par l’échelle 1/3, soit multipliez par 3.', 'Divide entre la escala 1/3, es decir, multiplica por 3.', 'اقسم على المقياس 1/3، أي اضرب في 3.', 'Dividi per la scala 1/3, cioè moltiplica per 3.', 'חלקו בקנה המידה 1/3, כלומר כפלו ב־3.'), '126 mm'),
  (T('A 250 mm part is drawn 100 mm long. Find the scale as a ratio.', 'Une pièce de 250 mm est dessinée sur 100 mm. Trouvez l’échelle sous forme de rapport.', 'Una pieza de 250 mm se dibuja con 100 mm. Halla la escala como razón.', 'قطعة 250 mm رُسمت بطول 100 mm. أوجد المقياس كنسبة.', 'Un pezzo di 250 mm è disegnato lungo 100 mm. Trova la scala come rapporto.', 'חלק של 250 mm משורטט באורך 100 mm. מצאו את קנה המידה כיחס.'),
   T('Scale = drawing ÷ real, then simplify 100:250.', 'Échelle = dessin ÷ réel, puis simplifiez 100:250.', 'Escala = dibujo ÷ real; luego simplifica 100:250.', 'المقياس = الرسم ÷ الحقيقي، ثم بسّط 100:250.', 'Scala = disegno ÷ reale; poi semplifica 100:250.', 'קנה מידה = שרטוט ÷ אמיתי, ואז צמצמו 100:250.'), '2:5 (0.4)'),
  (T('The largest standard scale of 1:1, 1:2, 1:5 that fits a 450 mm part in a 250 mm space?', 'Parmi 1:1, 1:2, 1:5, quelle est la plus grande échelle normalisée qui fait tenir une pièce de 450 mm dans 250 mm ?', '¿Cuál es la mayor escala entre 1:1, 1:2 y 1:5 con la que una pieza de 450 mm cabe en 250 mm?', 'ما أكبر مقياس من 1:1 و1:2 و1:5 يتسع فيه جزء طوله 450 mm في مساحة 250 mm؟', 'Qual è la scala più grande tra 1:1, 1:2 e 1:5 con cui un pezzo di 450 mm sta in 250 mm?', 'מהו קנה המידה הגדול ביותר מבין 1:1, 1:2 ו־1:5 שבו חלק של 450 mm נכנס ל־250 mm?'),
   T('Test the scales from largest to smallest.', 'Testez les échelles de la plus grande à la plus petite.', 'Prueba las escalas de mayor a menor.', 'جرّب المقاييس من الأكبر إلى الأصغر.', 'Prova le scale dalla più grande alla più piccola.', 'בדקו את קני המידה מהגדול לקטן.'), '1:2 (225 mm)')],
 mistake=(T('Writing the drawn size on the dimension line of a scaled drawing.', 'Inscrire la taille dessinée sur la ligne de cote d’un dessin à l’échelle.', 'Escribir el tamaño dibujado en la línea de cota de un dibujo a escala.', 'كتابة الحجم المرسوم على خط الكوتة في رسم بمقياس.', 'Scrivere la dimensione disegnata sulla linea di quota di un disegno in scala.', 'לכתוב את הגודל המשורטט על קו המידה בשרטוט בקנה מידה.'),
          T('Dimensions always show the real size. Only the length you measure with a ruler is the drawn size.', 'Les cotes indiquent toujours la taille réelle. Seule la longueur mesurée à la règle est la taille dessinée.', 'Las cotas muestran siempre el tamaño real. Solo la longitud medida con regla es el tamaño dibujado.', 'تُظهر الأبعاد دائمًا الحجم الحقيقي. والطول الذي تقيسه بالمسطرة هو وحده الحجم المرسوم.', 'Le quote mostrano sempre la dimensione reale. Solo la lunghezza misurata con il righello è la dimensione disegnata.', 'מידות מראות תמיד את הגודל האמיתי. רק האורך שנמדד בסרגל הוא הגודל המשורטט.')))

AREAVOL = dict(id='tk-areavol', read=('pre', '9.6'),
 short=T('areas, volumes and mass from density', 'les aires, les volumes et la masse à partir de la masse volumique', 'las áreas, los volúmenes y la masa a partir de la densidad', 'المساحات والحجوم والكتلة من الكثافة', 'le aree, i volumi e la massa dalla densità', 'שטחים, נפחים ומסה מצפיפות'),
 title=T('Areas, volumes and mass from density', 'Aires, volumes et masse à partir de la masse volumique', 'Áreas, volúmenes y masa a partir de la densidad', 'المساحات والحجوم والكتلة من الكثافة', 'Aree, volumi e massa dalla densità', 'שטחים, נפחים ומסה מצפיפות'),
 explain=[
  T('A rectangle has area lw and a circle has area πr², where r is half the diameter. A box has volume lwh and a cylinder has volume πr²h. A hole removes volume, so subtract the hole’s cylinder from the box.',
    'Un rectangle a pour aire lw et un cercle πr², où r est la moitié du diamètre. Un pavé a pour volume lwh et un cylindre πr²h. Un trou enlève du volume : soustrayez le cylindre du trou au pavé.',
    'Un rectángulo tiene área lw y un círculo πr², donde r es la mitad del diámetro. Una caja tiene volumen lwh y un cilindro πr²h. Un agujero quita volumen, así que resta el cilindro del agujero a la caja.',
    'مساحة المستطيل lw ومساحة الدائرة πr² حيث r نصف القطر. وحجم الصندوق lwh وحجم الأسطوانة πr²h. والثقب يُزيل حجمًا، فاطرح أسطوانة الثقب من الصندوق.',
    'Un rettangolo ha area lw e un cerchio πr², dove r è metà del diametro. Una scatola ha volume lwh e un cilindro πr²h. Un foro toglie volume: sottrai il cilindro del foro dalla scatola.',
    'לשטח של מלבן lw ולשטח של עיגול πr², כאשר r הוא חצי הקוטר. נפח תיבה הוא lwh ונפח גליל πr²h. חור מסיר נפח, ולכן מחסרים את גליל החור מהתיבה.'),
  T('Mass is density times volume: m = ρV. Keep the units matched: 1 cm³ = 1,000 mm³, so divide a volume in mm³ by 1,000 before using a density in g/cm³. Densities in this toolkit are sample values.',
    'La masse est la masse volumique fois le volume : m = ρV. Accordez les unités : 1 cm³ = 1 000 mm³, donc divisez un volume en mm³ par 1 000 avant d’utiliser une masse volumique en g/cm³. Les masses volumiques de cette boîte à outils sont des valeurs d’exemple.',
    'La masa es la densidad por el volumen: m = ρV. Mantén las unidades coherentes: 1 cm³ = 1 000 mm³, así que divide un volumen en mm³ entre 1 000 antes de usar una densidad en g/cm³. Las densidades de esta caja de herramientas son valores de ejemplo.',
    'الكتلة = الكثافة × الحجم: m = ρV. وحّد الوحدات: 1 cm³ = 1000 mm³، فاقسم الحجم بالـ mm³ على 1000 قبل استخدام كثافة بوحدة g/cm³. والكثافات في هذه العُدّة قيم مثالية.',
    'La massa è la densità per il volume: m = ρV. Mantieni coerenti le unità: 1 cm³ = 1 000 mm³, quindi dividi un volume in mm³ per 1 000 prima di usare una densità in g/cm³. Le densità di questa cassetta degli attrezzi sono valori di esempio.',
    'מסה היא צפיפות כפול נפח: m = ρV. שמרו על יחידות תואמות: 1 cm³ = 1,000 mm³, ולכן חלקו נפח ב־mm³ ב־1,000 לפני שימוש בצפיפות ב־g/cm³. הצפיפויות בארגז כלים זה הן ערכים לדוגמה.')],
 tex='V_{\\text{box}}=lwh,\\quad V_{\\text{cyl}}=\\pi r^2h,\\quad m=\\rho V',
 textx='V_box = lwh, V_cyl = πr²h, m = ρV',
 examples=[
  dict(q=T('A plate is 100 mm × 60 mm × 5 mm with a through hole 20 mm in diameter. Find its volume in cm³ and its mass at 2.70 g/cm³ (sample value).',
           'Une plaque de 100 mm × 60 mm × 5 mm est percée d’un trou débouchant de 20 mm de diamètre. Trouvez son volume en cm³ et sa masse à 2,70 g/cm³ (valeur d’exemple).',
           'Una placa de 100 mm × 60 mm × 5 mm tiene un agujero pasante de 20 mm de diámetro. Halla su volumen en cm³ y su masa a 2,70 g/cm³ (valor de ejemplo).',
           'لوح أبعاده 100 mm × 60 mm × 5 mm فيه ثقب نافذ قطره 20 mm. أوجد حجمه بالـ cm³ وكتلته عند 2.70 g/cm³ (قيمة مثالية).',
           'Una piastra di 100 mm × 60 mm × 5 mm ha un foro passante di 20 mm di diametro. Trova il volume in cm³ e la massa a 2,70 g/cm³ (valore di esempio).',
           'לוח של 100 mm × 60 mm × 5 mm עם חור חוצה בקוטר 20 mm. מצאו את נפחו ב־cm³ ואת מסתו ב־2.70 g/cm³ (ערך לדוגמה).'),
       steps=['V = 100 × 60 × 5 − π × 10² × 5 = 30,000 − 1,570.8 = 28,429 mm³', '28,429 ÷ 1,000 = 28.43 cm³', 'm = 2.70 × 28.43'], a='V = 28.43 cm³, m = 76.8 g'),
  dict(q=T('A cylindrical pin is 30 mm in diameter and 80 mm long. Find its volume in cm³ and its mass at 7.85 g/cm³ (sample value).',
           'Un axe cylindrique de 30 mm de diamètre et 80 mm de long. Trouvez son volume en cm³ et sa masse à 7,85 g/cm³ (valeur d’exemple).',
           'Un pasador cilíndrico de 30 mm de diámetro y 80 mm de largo. Halla su volumen en cm³ y su masa a 7,85 g/cm³ (valor de ejemplo).',
           'مسمار أسطواني قطره 30 mm وطوله 80 mm. أوجد حجمه بالـ cm³ وكتلته عند 7.85 g/cm³ (قيمة مثالية).',
           'Un perno cilindrico di 30 mm di diametro e 80 mm di lunghezza. Trova il volume in cm³ e la massa a 7,85 g/cm³ (valore di esempio).',
           'סיכה גלילית בקוטר 30 mm ובאורך 80 mm. מצאו את נפחה ב־cm³ ואת מסתה ב־7.85 g/cm³ (ערך לדוגמה).'),
       steps=['r = 15 mm', 'V = π × 15² × 80 = 56,549 mm³ = 56.55 cm³', 'm = 7.85 × 56.55'], a='V = 56.55 cm³, m = 443.9 g')],
 practice=[
  (T('Find the area of a circle 40 mm in diameter.', 'Trouvez l’aire d’un cercle de 40 mm de diamètre.', 'Halla el área de un círculo de 40 mm de diámetro.', 'أوجد مساحة دائرة قطرها 40 mm.', 'Trova l’area di un cerchio di 40 mm di diametro.', 'מצאו את שטח עיגול בקוטר 40 mm.'),
   T('The radius is half the diameter.', 'Le rayon est la moitié du diamètre.', 'El radio es la mitad del diámetro.', 'نصف القطر هو نصف القطر الكامل.', 'Il raggio è metà del diametro.', 'הרדיוס הוא חצי הקוטר.'), 'π × 20² = 1,257 mm²'),
  (T('A box is 50 mm × 30 mm × 20 mm. Give its volume in cm³.', 'Un pavé mesure 50 mm × 30 mm × 20 mm. Donnez son volume en cm³.', 'Una caja mide 50 mm × 30 mm × 20 mm. Da su volumen en cm³.', 'صندوق أبعاده 50 mm × 30 mm × 20 mm. أعطِ حجمه بالـ cm³.', 'Una scatola misura 50 mm × 30 mm × 20 mm. Dai il suo volume in cm³.', 'תיבה בממדים 50 mm × 30 mm × 20 mm. תנו את נפחה ב־cm³.'),
   T('Multiply, then divide by 1,000.', 'Multipliez, puis divisez par 1 000.', 'Multiplica y luego divide entre 1 000.', 'اضرب ثم اقسم على 1000.', 'Moltiplica, poi dividi per 1 000.', 'כפלו ואז חלקו ב־1,000.'), '30,000 mm³ = 30.0 cm³'),
  (T('What is the mass of a 30.0 cm³ part at 2.70 g/cm³ (sample value)?', 'Quelle est la masse d’une pièce de 30,0 cm³ à 2,70 g/cm³ (valeur d’exemple) ?', '¿Cuál es la masa de una pieza de 30,0 cm³ a 2,70 g/cm³ (valor de ejemplo)?', 'ما كتلة قطعة حجمها 30.0 cm³ عند 2.70 g/cm³ (قيمة مثالية)؟', 'Qual è la massa di un pezzo da 30,0 cm³ a 2,70 g/cm³ (valore di esempio)?', 'מהי מסת חלק בנפח 30.0 cm³ ב־2.70 g/cm³ (ערך לדוגמה)?'),
   T('m = ρV.', 'm = ρV.', 'm = ρV.', 'm = ρV.', 'm = ρV.', 'm = ρV.'), '81.0 g'),
  (T('A 2.0 kg part has density 2.70 g/cm³ (sample value). Find its volume.', 'Une pièce de 2,0 kg a une masse volumique de 2,70 g/cm³ (valeur d’exemple). Trouvez son volume.', 'Una pieza de 2,0 kg tiene densidad 2,70 g/cm³ (valor de ejemplo). Halla su volumen.', 'قطعة كتلتها 2.0 kg وكثافتها 2.70 g/cm³ (قيمة مثالية). أوجد حجمها.', 'Un pezzo da 2,0 kg ha densità 2,70 g/cm³ (valore di esempio). Trova il suo volume.', 'לחלק של 2.0 kg צפיפות 2.70 g/cm³ (ערך לדוגמה). מצאו את נפחו.'),
   T('V = m/ρ; first change kg to g.', 'V = m/ρ ; passez d’abord de kg à g.', 'V = m/ρ; primero pasa de kg a g.', 'V = m/ρ؛ حوّل أولًا من kg إلى g.', 'V = m/ρ; prima passa da kg a g.', 'V = m/ρ; המירו קודם מ־kg ל־g.'), '2,000 ÷ 2.70 = 741 cm³')],
 mistake=(T('Multiplying a volume in mm³ by a density in g/cm³ without converting.', 'Multiplier un volume en mm³ par une masse volumique en g/cm³ sans convertir.', 'Multiplicar un volumen en mm³ por una densidad en g/cm³ sin convertir.', 'ضرب حجم بالـ mm³ في كثافة بوحدة g/cm³ دون تحويل.', 'Moltiplicare un volume in mm³ per una densità in g/cm³ senza convertire.', 'כפל נפח ב־mm³ בצפיפות ב־g/cm³ בלי להמיר.'),
          T('Divide the volume by 1,000 first (1 cm³ = 1,000 mm³). Otherwise the mass comes out 1,000 times too large.', 'Divisez d’abord le volume par 1 000 (1 cm³ = 1 000 mm³). Sinon la masse est 1 000 fois trop grande.', 'Divide antes el volumen entre 1 000 (1 cm³ = 1 000 mm³). Si no, la masa sale 1 000 veces mayor.', 'اقسم الحجم على 1000 أولًا (1 cm³ = 1000 mm³). وإلا خرجت الكتلة أكبر 1000 مرة.', 'Dividi prima il volume per 1 000 (1 cm³ = 1 000 mm³). Altrimenti la massa risulta 1 000 volte troppo grande.', 'חלקו קודם את הנפח ב־1,000 (1 cm³ = 1,000 mm³). אחרת המסה תצא גדולה פי 1,000.')))

PERCENT = dict(id='tk-percent', read=('pre', '6.2'),
 short=T('percent change and savings', 'les pourcentages de variation et les économies', 'los porcentajes de cambio y el ahorro', 'نسبة التغيّر المئوية والتوفير', 'le variazioni percentuali e i risparmi', 'אחוזי שינוי וחיסכון'),
 title=T('Percent change and savings', 'Pourcentage de variation et économies', 'Porcentaje de cambio y ahorro', 'نسبة التغيّر المئوية والتوفير', 'Variazione percentuale e risparmio', 'אחוז שינוי וחיסכון'),
 explain=[
  T('A percent is a part out of 100. The percent change from an old value to a new one is (new − old) ÷ old × 100, always measured against the old (starting) value. A negative result is a reduction.',
    'Un pourcentage est une part sur 100. Le pourcentage de variation d’une ancienne valeur à une nouvelle est (nouvelle − ancienne) ÷ ancienne × 100, toujours par rapport à l’ancienne valeur (de départ). Un résultat négatif est une baisse.',
    'Un porcentaje es una parte de 100. El porcentaje de cambio de un valor antiguo a uno nuevo es (nuevo − antiguo) ÷ antiguo × 100, siempre respecto del valor antiguo (inicial). Un resultado negativo es una reducción.',
    'النسبة المئوية جزء من 100. ونسبة التغيّر من قيمة قديمة إلى جديدة = (الجديدة − القديمة) ÷ القديمة × 100، وتُقاس دائمًا بالنسبة إلى القيمة القديمة (الابتدائية). والناتج السالب يعني انخفاضًا.',
    'Una percentuale è una parte su 100. La variazione percentuale da un valore vecchio a uno nuovo è (nuovo − vecchio) ÷ vecchio × 100, sempre rispetto al valore vecchio (iniziale). Un risultato negativo è una riduzione.',
    'אחוז הוא חלק מתוך 100. אחוז השינוי מערך ישן לחדש הוא (חדש − ישן) ÷ ישן × 100, תמיד ביחס לערך הישן (ההתחלתי). תוצאה שלילית פירושה ירידה.'),
  T('To make a part p % lighter, multiply its mass by (1 − p/100); to make it p % heavier, multiply by (1 + p/100). Weight saving is one reason designers add pockets and ribs in CAD.',
    'Pour alléger une pièce de p %, multipliez sa masse par (1 − p/100) ; pour l’alourdir de p %, multipliez par (1 + p/100). Gagner du poids est l’une des raisons d’ajouter des poches et des nervures en CAO.',
    'Para aligerar una pieza un p %, multiplica su masa por (1 − p/100); para hacerla un p % más pesada, multiplica por (1 + p/100). Ahorrar peso es una razón para añadir vaciados y nervios en CAD.',
    'لجعل القطعة أخفّ بنسبة p % اضرب كتلتها في (1 − p/100)، ولجعلها أثقل بنسبة p % اضرب في (1 + p/100). وتوفير الوزن أحد أسباب إضافة التجاويف والأضلاع في CAD.',
    'Per alleggerire un pezzo del p %, moltiplica la sua massa per (1 − p/100); per appesantirlo del p %, moltiplica per (1 + p/100). Risparmiare peso è uno dei motivi per cui si aggiungono tasche e nervature in CAD.',
    'כדי להקל חלק ב־p %, כפלו את מסתו ב־(1 − p/100); כדי להכביד אותו ב־p %, כפלו ב־(1 + p/100). חיסכון במשקל הוא אחת הסיבות להוסיף כיסים וצלעות ב־CAD.')],
 tex='\\%\\text{ change}=\\frac{\\text{new}-\\text{old}}{\\text{old}}\\times100',
 textx='% change = (new − old)/old × 100',
 examples=[
  dict(q=T('Redesigning a bracket cuts its mass from 240 g to 186 g. What is the percent reduction?', 'Une refonte d’un support fait passer sa masse de 240 g à 186 g. Quelle est la baisse en pourcentage ?', 'Rediseñar un soporte reduce su masa de 240 g a 186 g. ¿Cuál es la reducción porcentual?', 'إعادة تصميم حامل تخفّض كتلته من 240 g إلى 186 g. ما نسبة الانخفاض المئوية؟', 'Riprogettare una staffa ne riduce la massa da 240 g a 186 g. Qual è la riduzione percentuale?', 'עיצוב מחדש של תומך מקטין את מסתו מ־240 g ל־186 g. מהי הירידה באחוזים?'),
       steps=['(186 − 240)/240 = −54/240', '= −0.225'], a='22.5% lighter'),
  dict(q=T('A 640 g part must be made 12% lighter. What mass is the target?', 'Une pièce de 640 g doit être allégée de 12 %. Quelle est la masse visée ?', 'Una pieza de 640 g debe aligerarse un 12 %. ¿Cuál es la masa objetivo?', 'يجب تخفيف قطعة كتلتها 640 g بنسبة 12%. ما الكتلة المستهدفة؟', 'Un pezzo da 640 g deve essere alleggerito del 12%. Qual è la massa obiettivo?', 'יש להקל חלק של 640 g ב־12%. מהי המסה היעד?'),
       steps=['1 − 0.12 = 0.88', '640 × 0.88'], a='563.2 g')],
 practice=[
  (T('A part’s mass falls from 500 g to 425 g. Find the percent reduction.', 'La masse d’une pièce passe de 500 g à 425 g. Trouvez la baisse en pourcentage.', 'La masa de una pieza baja de 500 g a 425 g. Halla la reducción porcentual.', 'تنخفض كتلة قطعة من 500 g إلى 425 g. أوجد نسبة الانخفاض المئوية.', 'La massa di un pezzo scende da 500 g a 425 g. Trova la riduzione percentuale.', 'מסת חלק יורדת מ־500 g ל־425 g. מצאו את הירידה באחוזים.'),
   T('Divide the drop by the old mass.', 'Divisez la baisse par l’ancienne masse.', 'Divide la bajada entre la masa antigua.', 'اقسم الانخفاض على الكتلة القديمة.', 'Dividi il calo per la massa vecchia.', 'חלקו את הירידה במסה הישנה.'), '15%'),
  (T('A pocket removes 18.0 cm³ from a 60.0 cm³ block. What percent of the volume is removed?', 'Une poche enlève 18,0 cm³ d’un bloc de 60,0 cm³. Quel pourcentage du volume est enlevé ?', 'Un vaciado quita 18,0 cm³ de un bloque de 60,0 cm³. ¿Qué porcentaje del volumen se quita?', 'تجويف يزيل 18.0 cm³ من كتلة حجمها 60.0 cm³. ما النسبة المئوية للحجم المُزال؟', 'Una tasca toglie 18,0 cm³ da un blocco di 60,0 cm³. Quale percentuale del volume viene tolta?', 'כיס מסיר 18.0 cm³ מגוש של 60.0 cm³. איזה אחוז מהנפח מוסר?'),
   T('Part ÷ whole × 100.', 'Partie ÷ tout × 100.', 'Parte ÷ total × 100.', 'الجزء ÷ الكل × 100.', 'Parte ÷ tutto × 100.', 'חלק ÷ שלם × 100.'), '30%'),
  (T('A 250 g part becomes 8% heavier. What is its new mass?', 'Une pièce de 250 g devient plus lourde de 8 %. Quelle est sa nouvelle masse ?', 'Una pieza de 250 g se hace un 8 % más pesada. ¿Cuál es su nueva masa?', 'قطعة كتلتها 250 g تصبح أثقل بنسبة 8%. ما كتلتها الجديدة؟', 'Un pezzo da 250 g diventa più pesante dell’8%. Qual è la sua nuova massa?', 'חלק של 250 g מכביד ב־8%. מהי מסתו החדשה?'),
   T('Multiply by 1.08.', 'Multipliez par 1,08.', 'Multiplica por 1,08.', 'اضرب في 1.08.', 'Moltiplica per 1,08.', 'כפלו ב־1.08.'), '270 g'),
  (T('A print uses 36 g of a 1,000 g spool. What percent of the spool is used?', 'Une impression utilise 36 g d’une bobine de 1 000 g. Quel pourcentage de la bobine est utilisé ?', 'Una impresión usa 36 g de una bobina de 1 000 g. ¿Qué porcentaje de la bobina se usa?', 'تستهلك طباعة 36 g من بكرة وزنها 1000 g. ما نسبة المستهلك من البكرة؟', 'Una stampa usa 36 g di una bobina da 1 000 g. Quale percentuale della bobina è usata?', 'הדפסה משתמשת ב־36 g מסליל של 1,000 g. איזה אחוז מהסליל נוצל?'),
   T('36 out of 1,000.', '36 sur 1 000.', '36 de 1 000.', '36 من 1000.', '36 su 1 000.', '36 מתוך 1,000.'), '3.6%')],
 mistake=(T('Dividing by the new value: (240 − 186)/186 = 29.0%.', 'Diviser par la nouvelle valeur : (240 − 186)/186 = 29,0 %.', 'Dividir entre el valor nuevo: (240 − 186)/186 = 29,0 %.', 'القسمة على القيمة الجديدة: (240 − 186)/186 = 29.0%.', 'Dividere per il valore nuovo: (240 − 186)/186 = 29,0%.', 'חלוקה בערך החדש: (240 − 186)/186 = 29.0%.'),
          T('Always divide by the old (starting) value: 54/240 = 22.5%.', 'Divisez toujours par l’ancienne valeur (de départ) : 54/240 = 22,5 %.', 'Divide siempre entre el valor antiguo (inicial): 54/240 = 22,5 %.', 'اقسم دائمًا على القيمة القديمة (الابتدائية): 54/240 = 22.5%.', 'Dividi sempre per il valore vecchio (iniziale): 54/240 = 22,5%.', 'חלקו תמיד בערך הישן (ההתחלתי): 54/240 = 22.5%.')))
