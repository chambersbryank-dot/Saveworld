"""Statics translation pass (Dec 17 2026): Unit 3. English -> (fr, es, ar, it, he)."""
TR = {
'Moments, Couples and Equivalent Systems': (
 'Moments, couples et systèmes équivalents', 'Momentos, pares y sistemas equivalentes', 'العزوم والمزدوجات والأنظمة المكافئة', 'Momenti, coppie e sistemi equivalenti', 'מומנטים, זוגות כוחות ומערכות שקולות'),
'The cross product: the vector operation that turns a force and a lever arm into a moment.': (
 'Le produit vectoriel : l’opération qui transforme une force et un bras de levier en moment.',
 'El producto vectorial: la operación que convierte una fuerza y un brazo de palanca en un momento.',
 'الضرب الاتجاهي: العملية المتجهية التي تحوّل قوة وذراعًا إلى عزم.',
 'Il prodotto vettoriale: l’operazione che trasforma una forza e un braccio in un momento.',
 'המכפלה הווקטורית: הפעולה שהופכת כוח וזרוע למומנט.'),
'Torque (moment) about a point: size, direction and the right-hand rule.': (
 'Le moment d’une force par rapport à un point : norme, direction et règle de la main droite.',
 'El momento (par de torsión) respecto a un punto: módulo, dirección y regla de la mano derecha.',
 'العزم حول نقطة: المقدار والاتجاه وقاعدة اليد اليمنى.',
 'Il momento rispetto a un punto: modulo, direzione e regola della mano destra.',
 'מומנט (מומנט סיבוב) סביב נקודה: גודל, כיוון וכלל יד ימין.'),
'Choose the point O (or the axis) you want the moment about, and the sign convention: counterclockwise positive in 2D.': (
 'Choisissez le point O (ou l’axe) par rapport auquel vous voulez le moment, et la convention de signe : sens antihoraire positif en 2D.',
 'Elige el punto O (o el eje) respecto al que quieres el momento y el convenio de signos: antihorario positivo en 2D.',
 'اختر النقطة O (أو المحور) التي تريد العزم حولها، واصطلاح الإشارة: عكس عقارب الساعة موجب في 2D.',
 'Scegli il punto O (o l’asse) rispetto a cui vuoi il momento e la convenzione dei segni: antiorario positivo in 2D.',
 'בחרו את הנקודה O ‏(או הציר) שסביבה רוצים את המומנט, ואת מוסכמת הסימן: נגד כיוון השעון חיובי ב-2D.'),
'2D: use M = F·d with d the perpendicular distance from O to the line of action, or add the moments of the components (Varignon): M_O = xF_y − yF_x.': (
 'En 2D : utilisez M = F·d, où d est la distance perpendiculaire de O à la ligne d’action, ou additionnez les moments des composantes (Varignon) : M_O = xF_y − yF_x.',
 'En 2D: usa M = F·d, con d la distancia perpendicular de O a la línea de acción, o suma los momentos de las componentes (Varignon): M_O = xF_y − yF_x.',
 'في 2D: استخدم M = F·d حيث d المسافة العمودية من O إلى خط التأثير، أو اجمع عزوم المركّبات (فارينيون): M_O = xF_y − yF_x.',
 'In 2D: usa M = F·d con d la distanza perpendicolare da O alla retta d’azione, oppure somma i momenti delle componenti (Varignon): M_O = xF_y − yF_x.',
 'ב-2D: השתמשו ב-M = F·d כאשר d המרחק הניצב מ-O לקו הפעולה, או חברו את מומנטי הרכיבים (וריניון): M_O = xF_y − yF_x.'),
'3D: write r from O to any point on the force’s line, then M_O = r × F using the determinant with î, ĵ, k̂.': (
 'En 3D : écrivez r de O vers un point quelconque de la ligne de la force, puis M_O = r × F avec le déterminant en î, ĵ, k̂.',
 'En 3D: escribe r desde O hasta cualquier punto de la línea de la fuerza y luego M_O = r × F con el determinante en î, ĵ, k̂.',
 'في 3D: اكتب r من O إلى أي نقطة على خط القوة، ثم M_O = r × F باستخدام المحدد ذي î وĵ وk̂.',
 'In 3D: scrivi r da O a un punto qualsiasi della retta della forza, poi M_O = r × F con il determinante in î, ĵ, k̂.',
 'ב-3D: כתבו r מ-O לנקודה כלשהי על קו הכוח, ואז M_O = r × F בעזרת הדטרמיננטה עם î, ĵ, k̂.'),
'For an equivalent system at a point, add the forces (F_R = ΣF) and add every moment about that point, including any couples (M_R = ΣM_O + ΣC).': (
 'Pour un système équivalent en un point, additionnez les forces (F_R = ΣF) et tous les moments par rapport à ce point, couples compris (M_R = ΣM_O + ΣC).',
 'Para un sistema equivalente en un punto, suma las fuerzas (F_R = ΣF) y todos los momentos respecto a ese punto, incluidos los pares (M_R = ΣM_O + ΣC).',
 'للحصول على نظام مكافئ عند نقطة، اجمع القوى (F_R = ΣF) واجمع كل العزوم حول تلك النقطة، بما فيها المزدوجات (M_R = ΣM_O + ΣC).',
 'Per un sistema equivalente in un punto, somma le forze (F_R = ΣF) e tutti i momenti rispetto a quel punto, coppie comprese (M_R = ΣM_O + ΣC).',
 'למערכת שקולה בנקודה, חברו את הכוחות (F_R = ΣF) ואת כל המומנטים סביב אותה נקודה, כולל זוגות כוחות (M_R = ΣM_O + ΣC).'),
'Check: the units are N·m, a force through O has zero moment, and a couple has the same moment about every point.': (
 'Vérifiez : l’unité est le N·m, une force passant par O a un moment nul, et un couple a le même moment par rapport à tout point.',
 'Comprueba: las unidades son N·m, una fuerza que pasa por O tiene momento cero y un par tiene el mismo momento respecto a cualquier punto.',
 'تحقّق: الوحدة N·m، والقوة المارّة بـ O عزمها صفر، والمزدوجة لها العزم نفسه حول أي نقطة.',
 'Verifica: le unità sono N·m, una forza che passa per O ha momento nullo e una coppia ha lo stesso momento rispetto a ogni punto.',
 'בדקו: היחידות הן N·m, לכוח העובר דרך O מומנט אפס, ולזוג כוחות אותו מומנט סביב כל נקודה.'),
'F = (10, 0, −5) N acts at r = (1, 2, 3) m from O. Find M_O = r × F.': (
 'F = (10, 0, −5) N agit en r = (1, 2, 3) m depuis O. Trouvez M_O = r × F.',
 'F = (10, 0, −5) N actúa en r = (1, 2, 3) m desde O. Halla M_O = r × F.',
 'تؤثر F = (10, 0, −5) N عند r = (1, 2, 3) m من O. أوجد M_O = r × F.',
 'F = (10, 0, −5) N agisce in r = (1, 2, 3) m da O. Trova M_O = r × F.',
 'F = (10, 0, −5) N פועל ב-r = (1, 2, 3) m מ-O. מצאו את M_O = r × F.'),
'Write the 3 × 3 determinant with î, ĵ, k̂ on top, r in the middle row and F in the bottom row.': (
 'Écrivez le déterminant 3 × 3 avec î, ĵ, k̂ en haut, r sur la ligne du milieu et F sur la ligne du bas.',
 'Escribe el determinante 3 × 3 con î, ĵ, k̂ arriba, r en la fila del medio y F en la de abajo.',
 'اكتب المحدد 3 × 3 بحيث تكون î وĵ وk̂ في الأعلى، وr في الصف الأوسط، وF في الصف الأسفل.',
 'Scrivi il determinante 3 × 3 con î, ĵ, k̂ in alto, r nella riga di mezzo e F nella riga in basso.',
 'כתבו את הדטרמיננטה 3 × 3 עם î, ĵ, k̂ למעלה, r בשורה האמצעית ו-F בשורה התחתונה.'),
'A couple’s moment is F times the distance between the two forces.': (
 'Le moment d’un couple vaut F fois la distance entre les deux forces.', 'El momento de un par es F por la distancia entre las dos fuerzas.', 'عزم المزدوجة يساوي F مضروبًا في المسافة بين القوتين.', 'Il momento di una coppia è F per la distanza tra le due forze.', 'המומנט של זוג כוחות הוא F כפול המרחק בין שני הכוחות.'),
'Force times height above the base.': (
 'La force fois la hauteur au-dessus de la base.', 'La fuerza por la altura sobre la base.', 'القوة مضروبة في الارتفاع فوق القاعدة.', 'La forza per l’altezza sopra la base.', 'הכוח כפול הגובה מעל הבסיס.'),
'The resultant equals the total force; its position balances the moments: x̄ = Σ(F·x)/ΣF.': (
 'La résultante est égale à la force totale ; sa position équilibre les moments : x̄ = Σ(F·x)/ΣF.',
 'La resultante es igual a la fuerza total; su posición equilibra los momentos: x̄ = Σ(F·x)/ΣF.',
 'المحصلة تساوي القوة الكلية؛ وموضعها يوازن العزوم: x̄ = Σ(F·x)/ΣF.',
 'La risultante è uguale alla forza totale; la sua posizione bilancia i momenti: x̄ = Σ(F·x)/ΣF.',
 'השקול שווה לכוח הכולל; מיקומו מאזן את המומנטים: x̄ = Σ(F·x)/ΣF.'),
'A 50 N force acts with a perpendicular lever arm of 0.3 m. The moment is…': (
 'Une force de 50 N agit avec un bras de levier perpendiculaire de 0.3 m. Le moment vaut…',
 'Una fuerza de 50 N actúa con un brazo de palanca perpendicular de 0.3 m. El momento es…',
 'تؤثر قوة مقدارها 50 N بذراع عمودية طولها 0.3 m. العزم يساوي…',
 'Una forza di 50 N agisce con un braccio perpendicolare di 0.3 m. Il momento è…',
 'כוח של 50 N פועל עם זרוע ניצבת של 0.3 m. המומנט הוא…'),
'A 200 N force pushes at 60° to a 1.5 m wrench handle, at its end. The moment about the bolt is…': (
 'Une force de 200 N pousse à 60° par rapport au manche d’une clé de 1.5 m, à son extrémité. Le moment autour du boulon vaut…',
 'Una fuerza de 200 N empuja a 60° respecto al mango de una llave de 1.5 m, en su extremo. El momento respecto al perno es…',
 'تدفع قوة مقدارها 200 N بزاوية 60° على مقبض مفتاح ربط طوله 1.5 m، عند طرفه. العزم حول المسمار الملولب يساوي…',
 'Una forza di 200 N spinge a 60° rispetto al manico di una chiave lunga 1.5 m, alla sua estremità. Il momento rispetto al bullone è…',
 'כוח של 200 N דוחף בזווית 60° לידית מפתח ברגים באורך 1.5 m, בקצהּ. המומנט סביב הבורג הוא…'),
'Only the perpendicular part turns it: 200 sin 60° × 1.5 = 259.8 N·m': (
 'Seule la partie perpendiculaire le fait tourner : 200 sin 60° × 1.5 = 259.8 N·m',
 'Solo la parte perpendicular lo hace girar: 200 sin 60° × 1.5 = 259.8 N·m',
 'الجزء العمودي وحده يديره: 200 sin 60° × 1.5 = 259.8 N·m',
 'Solo la parte perpendicolare lo fa girare: 200 sin 60° × 1.5 = 259.8 N·m',
 'רק החלק הניצב מסובב: 200 sin 60° × 1.5 = 259.8 N·m'),
'A force whose line of action passes through O has zero moment about O.': (
 'Une force dont la ligne d’action passe par O a un moment nul par rapport à O.', 'Una fuerza cuya línea de acción pasa por O tiene momento cero respecto a O.', 'القوة التي يمر خط تأثيرها بـ O عزمها حول O صفر.', 'Una forza la cui retta d’azione passa per O ha momento nullo rispetto a O.', 'לכוח שקו הפעולה שלו עובר דרך O יש מומנט אפס סביב O.'),
'Its lever arm d is zero.': ('Son bras de levier d est nul.', 'Su brazo de palanca d es cero.', 'ذراعها d صفر.', 'Il suo braccio d è zero.', 'הזרוע d שלו היא אפס.'),
'Two forces of 120 N, opposite and parallel, are 0.4 m apart. The couple moment is…': (
 'Deux forces de 120 N, opposées et parallèles, sont distantes de 0.4 m. Le moment du couple vaut…',
 'Dos fuerzas de 120 N, opuestas y paralelas, están separadas 0.4 m. El momento del par es…',
 'قوتان مقدار كلٍّ منهما 120 N، متعاكستان ومتوازيتان، والمسافة بينهما 0.4 m. عزم المزدوجة يساوي…',
 'Due forze di 120 N, opposte e parallele, distano 0.4 m. Il momento della coppia è…',
 'שני כוחות של 120 N, מנוגדים ומקבילים, במרחק 0.4 m זה מזה. מומנט הזוג הוא…'),
'In the Try it, the size of M_O is about…': (
 'Dans « À vous de jouer », la norme de M_O vaut environ…', 'En «Inténtalo», el módulo de M_O es aproximadamente…', 'في «جرّبه بنفسك»، مقدار M_O يساوي تقريبًا…', 'In «Prova tu», il modulo di M_O è circa…', 'ב"נסו בעצמכם", הגודל של M_O הוא בערך…'),
'Varignon’s theorem says the moment of a force equals…': (
 'Le théorème de Varignon dit que le moment d’une force est égal à…', 'El teorema de Varignon dice que el momento de una fuerza es igual a…', 'تنص مبرهنة فارينيون على أن عزم القوة يساوي…', 'Il teorema di Varignon dice che il momento di una forza è uguale a…', 'משפט וריניון אומר שהמומנט של כוח שווה ל…'),
'the sum of the moments of its components': ('la somme des moments de ses composantes', 'la suma de los momentos de sus componentes', 'مجموع عزوم مركّباتها', 'la somma dei momenti delle sue componenti', 'סכום המומנטים של רכיביו'),
'the force times its length': ('la force fois sa longueur', 'la fuerza por su longitud', 'القوة مضروبة في طولها', 'la forza per la sua lunghezza', 'הכוח כפול אורכו'),
'zero for any point': ('zéro pour tout point', 'cero para cualquier punto', 'صفر لأي نقطة', 'zero per qualsiasi punto', 'אפס לכל נקודה'),
'the moment of the largest component only': ('le moment de la plus grande composante seulement', 'solo el momento de la componente mayor', 'عزم أكبر مركّبة فقط', 'solo il momento della componente maggiore', 'רק המומנט של הרכיב הגדול ביותר'),
'Split F into components and add their moments; often easier than finding d.': (
 'Décomposez F en composantes et additionnez leurs moments ; souvent plus simple que de trouver d.',
 'Descompón F en componentes y suma sus momentos; a menudo es más fácil que hallar d.',
 'حلّل F إلى مركّبات واجمع عزومها؛ وهذا غالبًا أسهل من إيجاد d.',
 'Scomponi F in componenti e somma i loro momenti; spesso è più facile che trovare d.',
 'פרקו את F לרכיבים וחברו את המומנטים שלהם; לרוב קל יותר ממציאת d.'),
'Downward loads of 10 kN at x = 2 m and 5 kN at x = 4 m are replaced by one force. It acts at…': (
 'Des charges vers le bas de 10 kN en x = 2 m et de 5 kN en x = 4 m sont remplacées par une seule force. Elle agit en…',
 'Cargas hacia abajo de 10 kN en x = 2 m y 5 kN en x = 4 m se sustituyen por una sola fuerza. Actúa en…',
 'يُستبدل حملان إلى الأسفل، 10 kN عند x = 2 m و5 kN عند x = 4 m، بقوة واحدة. إنها تؤثر عند…',
 'Carichi verso il basso di 10 kN in x = 2 m e 5 kN in x = 4 m sono sostituiti da una sola forza. Agisce in…',
 'עומסים כלפי מטה של 10 kN ב-x = 2 m ושל 5 kN ב-x = 4 m מוחלפים בכוח אחד. הוא פועל ב…'),
'A couple can be moved anywhere in its plane without changing its effect on a rigid body.': (
 'Un couple peut être déplacé n’importe où dans son plan sans changer son effet sur un solide.',
 'Un par puede moverse a cualquier lugar de su plano sin cambiar su efecto sobre un cuerpo rígido.',
 'يمكن نقل المزدوجة إلى أي مكان في مستواها دون تغيير أثرها في الجسم الجاسئ.',
 'Una coppia può essere spostata ovunque nel suo piano senza cambiarne l’effetto su un corpo rigido.',
 'אפשר להזיז זוג כוחות לכל מקום במישור שלו בלי לשנות את השפעתו על גוף קשיח.'),
'Its moment is the same about every point: it is a free vector.': (
 'Son moment est le même par rapport à tout point : c’est un vecteur libre.', 'Su momento es el mismo respecto a cualquier punto: es un vector libre.', 'عزمها واحد حول كل نقطة: إنه متجه حر.', 'Il suo momento è lo stesso rispetto a ogni punto: è un vettore libero.', 'המומנט שלו זהה סביב כל נקודה: זהו וקטור חופשי.'),
'The moment direction in 2D for a positive M_z (right-hand rule) is…': (
 'Le sens du moment en 2D pour un M_z positif (règle de la main droite) est…', 'El sentido del momento en 2D para un M_z positivo (regla de la mano derecha) es…', 'اتجاه العزم في 2D لـ M_z موجب (قاعدة اليد اليمنى) هو…', 'Il verso del momento in 2D per un M_z positivo (regola della mano destra) è…', 'כיוון המומנט ב-2D עבור M_z חיובי (כלל יד ימין) הוא…'),
'counterclockwise, out of the page': ('antihoraire, sortant de la page', 'antihorario, saliendo de la página', 'عكس عقارب الساعة، خارجًا من الصفحة', 'antiorario, uscente dalla pagina', 'נגד כיוון השעון, החוצה מהדף'),
'clockwise, into the page': ('horaire, entrant dans la page', 'horario, entrando en la página', 'مع عقارب الساعة، داخلًا في الصفحة', 'orario, entrante nella pagina', 'עם כיוון השעון, לתוך הדף'),
'along +x': ('selon +x', 'a lo largo de +x', 'على امتداد +x', 'lungo +x', 'לאורך +x'),
'along the force': ('selon la force', 'a lo largo de la fuerza', 'على امتداد القوة', 'lungo la forza', 'לאורך הכוח'),
'Curl your right fingers counterclockwise; your thumb points out of the page (+z).': (
 'Enroulez les doigts de la main droite dans le sens antihoraire ; le pouce sort de la page (+z).',
 'Curva los dedos de la mano derecha en sentido antihorario; el pulgar sale de la página (+z).',
 'لُفّ أصابع يدك اليمنى عكس عقارب الساعة؛ يشير إبهامك خارج الصفحة (+z).',
 'Piega le dita della mano destra in senso antiorario; il pollice esce dalla pagina (+z).',
 'כופפו את אצבעות יד ימין נגד כיוון השעון; האגודל מצביע החוצה מהדף (+z).'),
'A force F at point A is moved to point B. To keep the system equivalent you must add…': (
 'Une force F au point A est déplacée au point B. Pour garder un système équivalent, il faut ajouter…',
 'Una fuerza F en el punto A se traslada al punto B. Para mantener el sistema equivalente hay que añadir…',
 'نُقلت قوة F من النقطة A إلى النقطة B. لكي يبقى النظام مكافئًا يجب إضافة…',
 'Una forza F nel punto A viene spostata nel punto B. Per mantenere il sistema equivalente devi aggiungere…',
 'כוח F בנקודה A מוזז לנקודה B. כדי לשמור על מערכת שקולה יש להוסיף…'),
'a couple equal to the moment of F about B': ('un couple égal au moment de F par rapport à B', 'un par igual al momento de F respecto a B', 'مزدوجة تساوي عزم F حول B', 'una coppia uguale al momento di F rispetto a B', 'זוג כוחות השווה למומנט של F סביב B'),
'nothing': ('rien', 'nada', 'لا شيء', 'niente', 'כלום'),
'a second force F': ('une seconde force F', 'una segunda fuerza F', 'قوة ثانية F', 'una seconda forza F', 'כוח שני F'),
'a force −F at A': ('une force −F en A', 'una fuerza −F en A', 'قوة −F عند A', 'una forza −F in A', 'כוח −F ב-A'),
'Moving a force off its line changes its moment, so a couple makes up the difference.': (
 'Déplacer une force hors de sa ligne change son moment, alors un couple compense la différence.',
 'Sacar una fuerza de su línea cambia su momento, así que un par compensa la diferencia.',
 'نقل القوة عن خطها يغيّر عزمها، لذا تعوّض المزدوجة الفرق.',
 'Spostare una forza fuori dalla sua retta ne cambia il momento, quindi una coppia compensa la differenza.',
 'הזזת כוח מהקו שלו משנה את המומנט שלו, ולכן זוג כוחות משלים את ההפרש.'),
'r × F and F × r are…': ('r × F et F × r sont…', 'r × F y F × r son…', 'r × F وF × r…', 'r × F e F × r sono…', 'r × F ו-F × r הם…'),
'equal in size and opposite in direction': ('de même norme et de sens opposés', 'iguales en módulo y de sentido opuesto', 'متساويان في المقدار ومتعاكسان في الاتجاه', 'uguali in modulo e di verso opposto', 'שווים בגודלם והפוכים בכיוונם'),
'equal': ('égaux', 'iguales', 'متساويان', 'uguali', 'שווים'),
'both zero': ('tous deux nuls', 'ambos cero', 'كلاهما صفر', 'entrambi nulli', 'שניהם אפס'),
'perpendicular to each other': ('perpendiculaires entre eux', 'perpendiculares entre sí', 'متعامدان', 'perpendicolari tra loro', 'מאונכים זה לזה'),
'The cross product changes sign when the order is swapped.': (
 'Le produit vectoriel change de signe quand on inverse l’ordre.', 'El producto vectorial cambia de signo al invertir el orden.', 'يتغير إشارة الضرب الاتجاهي عند تبديل الترتيب.', 'Il prodotto vettoriale cambia segno quando si scambia l’ordine.', 'המכפלה הווקטורית מחליפה סימן כשמחליפים את הסדר.'),
'A door handle is pushed with 20 N at 0.8 m from the hinge, perpendicular to the door. The moment is…': (
 'On pousse la poignée d’une porte avec 20 N à 0.8 m de la charnière, perpendiculairement à la porte. Le moment vaut…',
 'Se empuja el pomo de una puerta con 20 N a 0.8 m de la bisagra, perpendicular a la puerta. El momento es…',
 'يُدفع مقبض باب بقوة 20 N على بعد 0.8 m من المفصلة، عموديًا على الباب. العزم يساوي…',
 'Si spinge la maniglia di una porta con 20 N a 0.8 m dalla cerniera, perpendicolarmente alla porta. Il momento è…',
 'דוחפים ידית דלת ב-20 N במרחק 0.8 m מהציר, בניצב לדלת. המומנט הוא…'),
'Pushing a door near its hinge needs a larger force for the same moment.': (
 'Pousser une porte près de sa charnière demande une plus grande force pour le même moment.', 'Empujar una puerta cerca de la bisagra requiere más fuerza para el mismo momento.', 'دفع الباب قرب مفصلته يحتاج إلى قوة أكبر للعزم نفسه.', 'Spingere una porta vicino alla cerniera richiede una forza maggiore per lo stesso momento.', 'דחיפת דלת ליד הציר שלה דורשת כוח גדול יותר לאותו מומנט.'),
'M = F·d: a smaller d needs a larger F.': ('M = F·d : un d plus petit exige un F plus grand.', 'M = F·d: una d menor exige una F mayor.', 'M = F·d: الـ d الأصغر يحتاج إلى F أكبر.', 'M = F·d: una d più piccola richiede una F più grande.', 'M = F·d: ‏d קטן יותר דורש F גדול יותר.'),
'F = (0, 0, 100) N acts at (2, 0, 0) m. M_O is…': ('F = (0, 0, 100) N agit en (2, 0, 0) m. M_O vaut…', 'F = (0, 0, 100) N actúa en (2, 0, 0) m. M_O es…', 'تؤثر F = (0, 0, 100) N عند (2, 0, 0) m. ‏M_O يساوي…', 'F = (0, 0, 100) N agisce in (2, 0, 0) m. M_O è…', 'F = (0, 0, 100) N פועל ב-(2, 0, 0) m. ‏M_O הוא…'),
'A force system that reduces to a single force and a couple parallel to it is called a…': (
 'Un système de forces qui se réduit à une force unique et à un couple parallèle à elle s’appelle un…',
 'Un sistema de fuerzas que se reduce a una sola fuerza y un par paralelo a ella se llama…',
 'نظام القوى الذي يُختزل إلى قوة واحدة ومزدوجة موازية لها يُسمّى…',
 'Un sistema di forze che si riduce a una sola forza e a una coppia parallela a essa si chiama…',
 'מערכת כוחות המצטמצמת לכוח יחיד ולזוג כוחות המקביל לו נקראת…'),
'wrench': ('vis (torseur)', 'torsor', 'لولب القوى', 'torsore', 'בורג כוחות'),
'couple': ('couple', 'par', 'مزدوجة', 'coppia', 'זוג כוחות'),
'resultant': ('résultante', 'resultante', 'محصلة', 'risultante', 'שקול'),
'free body': ('corps libre', 'cuerpo libre', 'جسم حر', 'corpo libero', 'גוף חופשי'),
'The most general system reduces to a wrench: a force plus a parallel couple, like a screwdriver.': (
 'Le système le plus général se réduit à une vis : une force plus un couple parallèle, comme un tournevis.',
 'El sistema más general se reduce a un torsor: una fuerza más un par paralelo, como un destornillador.',
 'يُختزل النظام الأعم إلى لولب قوى: قوة ومزدوجة موازية لها، مثل مفك البراغي.',
 'Il sistema più generale si riduce a un torsore: una forza più una coppia parallela, come un cacciavite.',
 'המערכת הכללית ביותר מצטמצמת לבורג כוחות: כוח ועוד זוג כוחות מקביל, כמו מברג.'),
'A 400 kN wind load at a hub 100 m up gives an overturning moment of 40 MN·m. Doubling the hub height at the same load gives…': (
 'Une charge de vent de 400 kN sur un moyeu à 100 m de haut donne un moment de renversement de 40 MN·m. Doubler la hauteur du moyeu à charge égale donne…',
 'Una carga de viento de 400 kN en un buje a 100 m de altura da un momento de vuelco de 40 MN·m. Duplicar la altura del buje con la misma carga da…',
 'حمل رياح مقداره 400 kN عند محور دوّار على ارتفاع 100 m يعطي عزم انقلاب قدره 40 MN·m. مضاعفة ارتفاع المحور بالحمل نفسه تعطي…',
 'Un carico di vento di 400 kN su un mozzo a 100 m di altezza dà un momento ribaltante di 40 MN·m. Raddoppiando l’altezza del mozzo a parità di carico si ottiene…',
 'עומס רוח של 400 kN על רכזת בגובה 100 m נותן מומנט הפיכה של 40 MN·m. הכפלת גובה הרכזת באותו עומס נותנת…'),
'M = F·d is proportional to the height (sample values).': (
 'M = F·d est proportionnel à la hauteur (valeurs d’exemple).', 'M = F·d es proporcional a la altura (valores de ejemplo).', 'M = F·d يتناسب مع الارتفاع (قيم للتوضيح).', 'M = F·d è proporzionale all’altezza (valori di esempio).', 'M = F·d פרופורציונלי לגובה (ערכים לדוגמה).'),
'Moment in 2D': ('Moment en 2D', 'Momento en 2D', 'العزم في 2D', 'Momento in 2D', 'מומנט ב-2D'),
'M = F·d, d perpendicular to the line of action': ('M = F·d, d perpendiculaire à la ligne d’action', 'M = F·d, d perpendicular a la línea de acción', 'M = F·d، حيث d عمودية على خط التأثير', 'M = F·d, d perpendicolare alla retta d’azione', 'M = F·d, ‏d ניצב לקו הפעולה'),
'Moment by components': ('Moment par composantes', 'Momento por componentes', 'العزم بالمركّبات', 'Momento per componenti', 'מומנט לפי רכיבים'),
'Moment in 3D': ('Moment en 3D', 'Momento en 3D', 'العزم في 3D', 'Momento in 3D', 'מומנט ב-3D'),
'Right-hand rule': ('Règle de la main droite', 'Regla de la mano derecha', 'قاعدة اليد اليمنى', 'Regola della mano destra', 'כלל יד ימין'),
'Fingers curl with the rotation; the thumb gives the moment direction': (
 'Les doigts suivent la rotation ; le pouce donne la direction du moment', 'Los dedos siguen el giro; el pulgar da la dirección del momento', 'تلتف الأصابع مع الدوران؛ ويعطي الإبهام اتجاه العزم', 'Le dita seguono la rotazione; il pollice dà la direzione del momento', 'האצבעות מתכופפות עם הסיבוב; האגודל נותן את כיוון המומנט'),
'Lever arm': ('Bras de levier', 'Brazo de palanca', 'الذراع', 'Braccio', 'זרוע'),
'The perpendicular distance from the point to the force’s line': (
 'La distance perpendiculaire du point à la ligne de la force', 'La distancia perpendicular del punto a la línea de la fuerza', 'المسافة العمودية من النقطة إلى خط القوة', 'La distanza perpendicolare dal punto alla retta della forza', 'המרחק הניצב מהנקודה לקו הכוח'),
'Principle of transmissibility': ('Principe de transmissibilité', 'Principio de transmisibilidad', 'مبدأ قابلية الانتقال', 'Principio di trasmissibilità', 'עקרון ההעברה'),
'A force can slide along its own line without changing its external effect': (
 'Une force peut glisser le long de sa propre ligne sans changer son effet extérieur', 'Una fuerza puede deslizarse a lo largo de su propia línea sin cambiar su efecto externo', 'يمكن للقوة أن تنزلق على امتداد خطها دون تغيير أثرها الخارجي', 'Una forza può scorrere lungo la propria retta senza cambiare il suo effetto esterno', 'כוח יכול להחליק לאורך הקו שלו בלי לשנות את השפעתו החיצונית'),
'Couple moment': ('Moment d’un couple', 'Momento de un par', 'عزم المزدوجة', 'Momento di una coppia', 'מומנט של זוג כוחות'),
'M = F·d, the same about every point': ('M = F·d, le même par rapport à tout point', 'M = F·d, el mismo respecto a cualquier punto', 'M = F·d، وهو واحد حول كل نقطة', 'M = F·d, lo stesso rispetto a ogni punto', 'M = F·d, זהה סביב כל נקודה'),
'Force–couple system': ('Système force-couple', 'Sistema fuerza-par', 'نظام القوة والمزدوجة', 'Sistema forza-coppia', 'מערכת כוח–זוג'),
'A force at a new point plus the couple that keeps the moment': (
 'Une force en un nouveau point plus le couple qui conserve le moment', 'Una fuerza en un nuevo punto más el par que conserva el momento', 'قوة عند نقطة جديدة مع المزدوجة التي تحفظ العزم', 'Una forza in un nuovo punto più la coppia che conserva il momento', 'כוח בנקודה חדשה ועוד זוג הכוחות ששומר על המומנט'),
'Equivalent system test': ('Test des systèmes équivalents', 'Prueba de sistemas equivalentes', 'اختبار الأنظمة المكافئة', 'Verifica dei sistemi equivalenti', 'מבחן מערכות שקולות'),
'Same resultant force and same resultant moment about any point': (
 'Même force résultante et même moment résultant par rapport à tout point', 'Misma fuerza resultante y mismo momento resultante respecto a cualquier punto', 'المحصلة نفسها والعزم المحصل نفسه حول أي نقطة', 'Stessa forza risultante e stesso momento risultante rispetto a ogni punto', 'אותו כוח שקול ואותו מומנט שקול סביב כל נקודה'),
'Resultant position': ('Position de la résultante', 'Posición de la resultante', 'موضع المحصلة', 'Posizione della risultante', 'מיקום השקול'),
'Wrench': ('Vis (torseur)', 'Torsor', 'لولب القوى', 'Torsore', 'בורג כוחות'),
'A force and a couple along the same line': ('Une force et un couple selon la même ligne', 'Una fuerza y un par a lo largo de la misma línea', 'قوة ومزدوجة على امتداد الخط نفسه', 'Una forza e una coppia lungo la stessa retta', 'כוח וזוג כוחות לאורך אותו קו'),
'Cross product determinant': ('Déterminant du produit vectoriel', 'Determinante del producto vectorial', 'محدد الضرب الاتجاهي', 'Determinante del prodotto vettoriale', 'דטרמיננטת המכפלה הווקטורית'),
'Rows: î ĵ k̂; r_x r_y r_z; F_x F_y F_z': (
 'Lignes : î ĵ k̂ ; r_x r_y r_z ; F_x F_y F_z', 'Filas: î ĵ k̂; r_x r_y r_z; F_x F_y F_z', 'الصفوف: î ĵ k̂؛ r_x r_y r_z؛ F_x F_y F_z', 'Righe: î ĵ k̂; r_x r_y r_z; F_x F_y F_z', 'שורות: î ĵ k̂; ‏r_x r_y r_z; ‏F_x F_y F_z'),
'Sign convention in 2D': ('Convention de signe en 2D', 'Convenio de signos en 2D', 'اصطلاح الإشارة في 2D', 'Convenzione dei segni in 2D', 'מוסכמת סימן ב-2D'),
'Counterclockwise positive (out of the page)': ('Antihoraire positif (sortant de la page)', 'Antihorario positivo (saliendo de la página)', 'عكس عقارب الساعة موجب (خارج الصفحة)', 'Antiorario positivo (uscente dalla pagina)', 'נגד כיוון השעון חיובי (החוצה מהדף)'),
'Units of moment': ('Unités du moment', 'Unidades del momento', 'وحدات العزم', 'Unità del momento', 'יחידות המומנט'),
'N·m (or kN·m); not joules, which are for energy': (
 'N·m (ou kN·m) ; pas des joules, réservés à l’énergie', 'N·m (o kN·m); no julios, que son para la energía', 'N·m (أو kN·m)؛ وليس الجول، فهو للطاقة', 'N·m (o kN·m); non joule, che servono per l’energia', 'N·m ‏(או kN·m); לא ג׳אול, שהוא יחידת אנרגיה'),
'Balance moments on a plank by moving masses along it.': (
 'Équilibrez les moments sur une planche en déplaçant des masses le long de celle-ci.', 'Equilibra los momentos sobre una tabla moviendo masas a lo largo de ella.', 'وازن العزوم على لوح بتحريك الكتل على امتداده.', 'Bilancia i momenti su un’asse spostando le masse lungo di essa.', 'אזנו מומנטים על קרש על ידי הזזת מסות לאורכו.'),
}
