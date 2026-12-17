"""Statics translation pass (Dec 17 2026): Unit 5. English -> (fr, es, ar, it, he)."""
TR = {
'Rigid-Body Equilibrium in 3D': (
 'Équilibre d’un solide en 3D', 'Equilibrio del cuerpo rígido en 3D', 'اتزان الجسم الجاسئ في 3D', 'Equilibrio del corpo rigido in 3D', 'שיווי משקל של גוף קשיח ב-3D'),
'The cross product in Cartesian coordinates: the determinant you use for every 3D moment.': (
 'Le produit vectoriel en coordonnées cartésiennes : le déterminant qui sert pour chaque moment en 3D.',
 'El producto vectorial en coordenadas cartesianas: el determinante que usas para cada momento en 3D.',
 'الضرب الاتجاهي في الإحداثيات الديكارتية: المحدد الذي تستخدمه لكل عزم في 3D.',
 'Il prodotto vettoriale in coordinate cartesiane: il determinante che usi per ogni momento in 3D.',
 'המכפלה הווקטורית בקואורדינטות קרטזיות: הדטרמיננטה שמשמשת לכל מומנט ב-3D.'),
'Draw the 3D free-body diagram with x, y and z axes, and show every reaction each support can supply (ball and socket 3, journal bearing 2 forces, fixed 3 forces and 3 couples).': (
 'Tracez le diagramme du corps libre en 3D avec les axes x, y et z, et montrez toutes les réactions que chaque appui peut fournir (rotule 3, palier 2 forces, encastrement 3 forces et 3 couples).',
 'Dibuja el diagrama de cuerpo libre en 3D con los ejes x, y y z, y muestra todas las reacciones que cada apoyo puede dar (rótula 3, cojinete 2 fuerzas, empotramiento 3 fuerzas y 3 pares).',
 'ارسم مخطط الجسم الحر في 3D بالمحاور x وy وz، وبيّن كل رد فعل يستطيع كل مسند تقديمه (المفصل الكروي 3، والمحمل الدوّار قوتان، والمسند المثبّت 3 قوى و3 مزدوجات).',
 'Disegna il diagramma di corpo libero in 3D con gli assi x, y e z, e mostra tutte le reazioni che ogni vincolo può dare (cerniera sferica 3, cuscinetto 2 forze, incastro 3 forze e 3 coppie).',
 'שרטטו את תרשים הגוף החופשי ב-3D עם הצירים x, y ו-z, והראו כל ריאקציה שכל סמך יכול לספק (מפרק כדורי 3, מיסב 2 כוחות, ריתום 3 כוחות ו-3 זוגות כוחות).'),
'Write each force as a vector, using unit vectors along cables.': (
 'Écrivez chaque force sous forme de vecteur, avec des vecteurs unitaires le long des câbles.', 'Escribe cada fuerza como vector, usando vectores unitarios a lo largo de los cables.', 'اكتب كل قوة في صورة متجه، مستخدمًا متجهات الوحدة على امتداد الكابلات.', 'Scrivi ogni forza come vettore, usando i versori lungo i cavi.', 'כתבו כל כוח כווקטור, עם וקטורי יחידה לאורך הכבלים.'),
'Take moments about an axis or point that cuts the most unknowns: an axis through two supports removes them all.': (
 'Prenez les moments par rapport à un axe ou un point qui coupe le plus d’inconnues : un axe passant par deux appuis les élimine toutes.',
 'Toma momentos respecto a un eje o punto que corte más incógnitas: un eje que pasa por dos apoyos las elimina todas.',
 'خذ العزوم حول محور أو نقطة تقطع أكثر المجاهيل: المحور المار بمسندين يحذفها كلها.',
 'Prendi i momenti rispetto a un asse o un punto che taglia più incognite: un asse che passa per due vincoli le elimina tutte.',
 'קחו מומנטים סביב ציר או נקודה שחותכים הכי הרבה נעלמים: ציר העובר דרך שני סמכים מסלק את כולם.'),
'Use the six equations ΣF_x = ΣF_y = ΣF_z = 0 and ΣM_x = ΣM_y = ΣM_z = 0, solving the easiest first.': (
 'Utilisez les six équations ΣF_x = ΣF_y = ΣF_z = 0 et ΣM_x = ΣM_y = ΣM_z = 0, en résolvant d’abord la plus simple.',
 'Usa las seis ecuaciones ΣF_x = ΣF_y = ΣF_z = 0 y ΣM_x = ΣM_y = ΣM_z = 0, resolviendo primero la más fácil.',
 'استخدم المعادلات الست ΣF_x = ΣF_y = ΣF_z = 0 وΣM_x = ΣM_y = ΣM_z = 0، وابدأ بحل أسهلها.',
 'Usa le sei equazioni ΣF_x = ΣF_y = ΣF_z = 0 e ΣM_x = ΣM_y = ΣM_z = 0, risolvendo prima la più facile.',
 'השתמשו בשש המשוואות ΣF_x = ΣF_y = ΣF_z = 0 ו-ΣM_x = ΣM_y = ΣM_z = 0, ופתרו קודם את הקלה ביותר.'),
'Check: the vertical reactions add up to the vertical loads, and a moment sum about a different axis is zero.': (
 'Vérifiez : les réactions verticales totalisent les charges verticales, et une somme des moments par rapport à un autre axe est nulle.',
 'Comprueba: las reacciones verticales suman las cargas verticales, y una suma de momentos respecto a otro eje da cero.',
 'تحقّق: مجموع ردود الأفعال الرأسية يساوي الأحمال الرأسية، ومجموع العزوم حول محور آخر صفر.',
 'Verifica: le reazioni verticali sommano i carichi verticali e una somma dei momenti rispetto a un altro asse è zero.',
 'בדקו: הריאקציות האנכיות מסתכמות לעומסים האנכיים, וסכום המומנטים סביב ציר אחר הוא אפס.'),
'A flat plate rests on supports at (0, 0), (2, 0) and (0, 1) m. A 600 N load acts at (0.5, 0.5) m. Find the three support forces.': (
 'Une plaque plane repose sur des appuis en (0, 0), (2, 0) et (0, 1) m. Une charge de 600 N agit en (0.5, 0.5) m. Trouvez les trois forces d’appui.',
 'Una placa plana descansa sobre apoyos en (0, 0), (2, 0) y (0, 1) m. Una carga de 600 N actúa en (0.5, 0.5) m. Halla las tres fuerzas de apoyo.',
 'ترتكز صفيحة مستوية على مساند عند (0, 0) و(2, 0) و(0, 1) m. يؤثر حمل مقداره 600 N عند (0.5, 0.5) m. أوجد قوى الإسناد الثلاث.',
 'Una piastra piana poggia su vincoli in (0, 0), (2, 0) e (0, 1) m. Un carico di 600 N agisce in (0.5, 0.5) m. Trova le tre forze dei vincoli.',
 'לוח שטוח נשען על סמכים ב-(0, 0), ‏(2, 0) ו-(0, 1) m. עומס של 600 N פועל ב-(0.5, 0.5) m. מצאו את שלושת כוחות התמיכה.'),
'Moments about the x-axis involve only the forces with y ≠ 0; about the y-axis only those with x ≠ 0.': (
 'Les moments par rapport à l’axe x ne font intervenir que les forces avec y ≠ 0 ; par rapport à l’axe y, seulement celles avec x ≠ 0.',
 'Los momentos respecto al eje x solo incluyen las fuerzas con y ≠ 0; respecto al eje y, solo las que tienen x ≠ 0.',
 'العزوم حول المحور x تشمل فقط القوى التي y ≠ 0؛ وحول المحور y فقط تلك التي x ≠ 0.',
 'I momenti rispetto all’asse x coinvolgono solo le forze con y ≠ 0; rispetto all’asse y solo quelle con x ≠ 0.',
 'מומנטים סביב ציר x כוללים רק כוחות עם y ≠ 0; סביב ציר y רק כאלה עם x ≠ 0.'),
'Use the same three equations as the plate example with the new load position.': (
 'Utilisez les trois mêmes équations que dans l’exemple de la plaque, avec la nouvelle position de la charge.', 'Usa las mismas tres ecuaciones que en el ejemplo de la placa con la nueva posición de la carga.', 'استخدم المعادلات الثلاث نفسها كما في مثال الصفيحة مع الموضع الجديد للحمل.', 'Usa le stesse tre equazioni dell’esempio della piastra con la nuova posizione del carico.', 'השתמשו באותן שלוש משוואות כמו בדוגמת הלוח, עם המיקום החדש של העומס.'),
'It stops movement in all three directions but lets the body turn.': (
 'Il empêche le déplacement dans les trois directions mais laisse le corps tourner.', 'Impide el movimiento en las tres direcciones pero deja girar el cuerpo.', 'يمنع الحركة في الاتجاهات الثلاثة لكنه يسمح للجسم بالدوران.', 'Impedisce lo spostamento in tutte e tre le direzioni ma lascia ruotare il corpo.', 'הוא מונע תנועה בכל שלושת הכיוונים אך מאפשר לגוף להסתובב.'),
'Four unknowns, but how many independent equations involve only vertical forces?': (
 'Quatre inconnues, mais combien d’équations indépendantes ne font intervenir que des forces verticales ?', 'Cuatro incógnitas, pero ¿cuántas ecuaciones independientes incluyen solo fuerzas verticales?', 'أربعة مجاهيل، لكن كم معادلة مستقلة تشمل القوى الرأسية فقط؟', 'Quattro incognite, ma quante equazioni indipendenti coinvolgono solo forze verticali?', 'ארבעה נעלמים, אבל כמה משוואות בלתי תלויות כוללות רק כוחות אנכיים?'),
'A rigid body in 3D has how many independent equilibrium equations?': (
 'Combien d’équations d’équilibre indépendantes a un solide en 3D ?', '¿Cuántas ecuaciones de equilibrio independientes tiene un cuerpo rígido en 3D?', 'كم معادلة اتزان مستقلة للجسم الجاسئ في 3D؟', 'Quante equazioni di equilibrio indipendenti ha un corpo rigido in 3D?', 'כמה משוואות שיווי משקל בלתי תלויות יש לגוף קשיח ב-3D?'),
'Three force sums and three moment sums.': ('Trois sommes de forces et trois sommes de moments.', 'Tres sumas de fuerzas y tres sumas de momentos.', 'ثلاثة مجاميع للقوى وثلاثة مجاميع للعزوم.', 'Tre somme di forze e tre somme di momenti.', 'שלושה סכומי כוחות ושלושה סכומי מומנטים.'),
'A journal bearing (no couples) on a shaft provides…': ('Un palier (sans couples) sur un arbre fournit…', 'Un cojinete (sin pares) en un eje proporciona…', 'المحمل الدوّار (بلا مزدوجات) على عمود يقدّم…', 'Un cuscinetto (senza coppie) su un albero fornisce…', 'מיסב (ללא זוגות כוחות) על ציר מספק…'),
'two force components perpendicular to the shaft': ('deux composantes de force perpendiculaires à l’arbre', 'dos componentes de fuerza perpendiculares al eje', 'مركّبتي قوة عموديتين على العمود', 'due componenti di forza perpendicolari all’albero', 'שני רכיבי כוח ניצבים לציר'),
'three forces and three couples': ('trois forces et trois couples', 'tres fuerzas y tres pares', 'ثلاث قوى وثلاث مزدوجات', 'tre forze e tre coppie', 'שלושה כוחות ושלושה זוגות כוחות'),
'one force along the shaft': ('une force selon l’arbre', 'una fuerza a lo largo del eje', 'قوة واحدة على امتداد العمود', 'una forza lungo l’albero', 'כוח אחד לאורך הציר'),
'no reactions': ('aucune réaction', 'ninguna reacción', 'لا ردود أفعال', 'nessuna reazione', 'אין ריאקציות'),
'It holds the shaft sideways but lets it turn and (if it is not a thrust bearing) slide along its axis.': (
 'Il maintient l’arbre latéralement mais le laisse tourner et (si ce n’est pas une butée) glisser le long de son axe.',
 'Sujeta el eje lateralmente pero lo deja girar y (si no es un cojinete de empuje) deslizar a lo largo de su eje.',
 'يمسك العمود جانبيًّا لكنه يسمح له بالدوران و(إن لم يكن محمل دفع) بالانزلاق على امتداد محوره.',
 'Tiene l’albero lateralmente ma lo lascia ruotare e (se non è un cuscinetto reggispinta) scorrere lungo il suo asse.',
 'הוא מחזיק את הציר לצדדים אך מאפשר לו להסתובב ו(אם אינו מיסב דחף) להחליק לאורך צירו.'),
'F = (300, 0, 0) N acts at (0, 0, 2) m. M_O is…': ('F = (300, 0, 0) N agit en (0, 0, 2) m. M_O vaut…', 'F = (300, 0, 0) N actúa en (0, 0, 2) m. M_O es…', 'تؤثر F = (300, 0, 0) N عند (0, 0, 2) m. ‏M_O يساوي…', 'F = (300, 0, 0) N agisce in (0, 0, 2) m. M_O è…', 'F = (300, 0, 0) N פועל ב-(0, 0, 2) m. ‏M_O הוא…'),
'Taking moments about an axis through two unknown support forces removes both from that equation.': (
 'Prendre les moments par rapport à un axe passant par deux forces d’appui inconnues les élimine toutes deux de cette équation.',
 'Tomar momentos respecto a un eje que pasa por dos fuerzas de apoyo desconocidas las elimina a ambas de esa ecuación.',
 'أخذ العزوم حول محور يمر بقوتي إسناد مجهولتين يحذفهما كلتيهما من تلك المعادلة.',
 'Prendere i momenti rispetto a un asse che passa per due forze di vincolo incognite le elimina entrambe da quell’equazione.',
 'לקיחת מומנטים סביב ציר העובר דרך שני כוחות תמיכה לא ידועים מסלקת את שניהם מאותה משוואה.'),
'A force that crosses an axis (or is parallel to it) has no moment about that axis.': (
 'Une force qui coupe un axe (ou lui est parallèle) n’a pas de moment par rapport à cet axe.', 'Una fuerza que corta un eje (o es paralela a él) no tiene momento respecto a ese eje.', 'القوة التي تقطع محورًا (أو توازيه) ليس لها عزم حول ذلك المحور.', 'Una forza che interseca un asse (o è parallela a esso) non ha momento rispetto a quell’asse.', 'לכוח החותך ציר (או מקביל לו) אין מומנט סביב אותו ציר.'),
'In the Try it, moving the load to (0.4, 0.2) m (900 N) gives R₃ = …': (
 'Dans « À vous de jouer », déplacer la charge en (0.4, 0.2) m (900 N) donne R₃ = …', 'En «Inténtalo», mover la carga a (0.4, 0.2) m (900 N) da R₃ = …', 'في «جرّبه بنفسك»، نقل الحمل إلى (0.4, 0.2) m (900 N) يعطي R₃ = …', 'In «Prova tu», spostare il carico in (0.4, 0.2) m (900 N) dà R₃ = …', 'ב"נסו בעצמכם", הזזת העומס ל-(0.4, 0.2) m ‏(900 N) נותנת R₃ = …'),
'…and R₂ = …': ('…et R₂ = …', '…y R₂ = …', '…وR₂ = …', '…e R₂ = …', '…ו-R₂ = …'),
'ΣM_y: 2R₂ = 900 × 0.4, so R₂ = 180 N; then R₁ = 900 − 180 − 180 = 540 N': (
 'ΣM_y : 2R₂ = 900 × 0.4, donc R₂ = 180 N ; puis R₁ = 900 − 180 − 180 = 540 N', 'ΣM_y: 2R₂ = 900 × 0.4, así que R₂ = 180 N; luego R₁ = 900 − 180 − 180 = 540 N', 'ΣM_y: ‏2R₂ = 900 × 0.4، إذن R₂ = 180 N؛ ثم R₁ = 900 − 180 − 180 = 540 N', 'ΣM_y: 2R₂ = 900 × 0.4, quindi R₂ = 180 N; poi R₁ = 900 − 180 − 180 = 540 N', 'ΣM_y: ‏2R₂ = 900 × 0.4, ולכן R₂ = 180 N; ואז R₁ = 900 − 180 − 180 = 540 N'),
'A ball-and-socket joint provides…': ('Une rotule fournit…', 'Una rótula proporciona…', 'المفصل الكروي يقدّم…', 'Una cerniera sferica fornisce…', 'מפרק כדורי מספק…'),
'three force components and no couple': ('trois composantes de force et aucun couple', 'tres componentes de fuerza y ningún par', 'ثلاث مركّبات قوة ولا مزدوجة', 'tre componenti di forza e nessuna coppia', 'שלושה רכיבי כוח וללא זוג כוחות'),
'two forces': ('deux forces', 'dos fuerzas', 'قوتين', 'due forze', 'שני כוחות'),
'It stops translation in every direction but allows rotation about every axis.': (
 'Elle empêche la translation dans toutes les directions mais permet la rotation autour de tous les axes.', 'Impide la traslación en todas las direcciones pero permite el giro alrededor de todos los ejes.', 'يمنع الانتقال في كل الاتجاهات لكنه يسمح بالدوران حول كل المحاور.', 'Impedisce la traslazione in ogni direzione ma consente la rotazione attorno a ogni asse.', 'הוא מונע העתקה בכל כיוון אך מאפשר סיבוב סביב כל ציר.'),
'A body with fewer than six well-placed reactions in 3D can still be in equilibrium for some loads.': (
 'Un corps avec moins de six réactions bien placées en 3D peut quand même être en équilibre pour certaines charges.', 'Un cuerpo con menos de seis reacciones bien colocadas en 3D aún puede estar en equilibrio para algunas cargas.', 'يمكن لجسم له أقل من ستة ردود أفعال موضوعة جيدًا في 3D أن يكون متزنًا مع بعض الأحمال.', 'Un corpo con meno di sei reazioni ben disposte in 3D può comunque essere in equilibrio per alcuni carichi.', 'גוף עם פחות משש ריאקציות ממוקמות היטב ב-3D עדיין יכול להיות בשיווי משקל תחת עומסים מסוימים.'),
'It is partially constrained: fine for the loads it can resist, but not for every possible load.': (
 'Il est partiellement lié : il tient pour les charges qu’il peut reprendre, mais pas pour toutes les charges possibles.', 'Está parcialmente vinculado: aguanta las cargas que puede resistir, pero no cualquier carga posible.', 'إنه مقيّد جزئيًّا: يصلح للأحمال التي يقاومها، لكن ليس لكل حمل ممكن.', 'È parzialmente vincolato: regge i carichi a cui può resistere, ma non ogni carico possibile.', 'הוא מרוסן חלקית: מתאים לעומסים שהוא יכול לשאת, אך לא לכל עומס אפשרי.'),
'A cable attached to a 3D body gives…': ('Un câble fixé à un corps en 3D donne…', 'Un cable unido a un cuerpo en 3D da…', 'الكابل المربوط بجسم في 3D يعطي…', 'Un cavo fissato a un corpo in 3D dà…', 'כבל המחובר לגוף ב-3D נותן…'),
'one unknown: its tension, along the cable': ('une inconnue : sa tension, le long du câble', 'una incógnita: su tensión, a lo largo del cable', 'مجهولًا واحدًا: شدّه، على امتداد الكابل', 'un’incognita: la sua tensione, lungo il cavo', 'נעלם אחד: המתיחות שלו, לאורך הכבל'),
'three unknowns': ('trois inconnues', 'tres incógnitas', 'ثلاثة مجاهيل', 'tre incognite', 'שלושה נעלמים'),
'a couple': ('un couple', 'un par', 'مزدوجة', 'una coppia', 'זוג כוחות'),
'two unknowns': ('deux inconnues', 'dos incógnitas', 'مجهولين', 'due incognite', 'שני נעלמים'),
'Its direction is known; only the size is unknown.': ('Sa direction est connue ; seule sa norme est inconnue.', 'Su dirección se conoce; solo el módulo es desconocido.', 'اتجاهه معلوم؛ والمقدار وحده مجهول.', 'La sua direzione è nota; solo il modulo è incognito.', 'כיוונו ידוע; רק הגודל לא ידוע.'),
'A fixed (welded) support in 3D provides…': ('Un encastrement (soudé) en 3D fournit…', 'Un empotramiento (soldado) en 3D proporciona…', 'المسند المثبّت (الملحوم) في 3D يقدّم…', 'Un incastro (saldato) in 3D fornisce…', 'ריתום (מרותך) ב-3D מספק…'),
'three forces': ('trois forces', 'tres fuerzas', 'ثلاث قوى', 'tre forze', 'שלושה כוחות'),
'six forces': ('six forces', 'seis fuerzas', 'ست قوى', 'sei forze', 'שישה כוחות'),
'It stops every translation and every rotation.': ('Il empêche toute translation et toute rotation.', 'Impide toda traslación y todo giro.', 'يمنع كل انتقال وكل دوران.', 'Impedisce ogni traslazione e ogni rotazione.', 'הוא מונע כל העתקה וכל סיבוב.'),
'The moment of F about an axis with unit vector û is…': ('Le moment de F par rapport à un axe de vecteur unitaire û est…', 'El momento de F respecto a un eje con vector unitario û es…', 'عزم F حول محور متجه وحدته û هو…', 'Il momento di F rispetto a un asse con versore û è…', 'המומנט של F סביב ציר עם וקטור יחידה û הוא…'),
'The projection of the moment about a point on the axis onto that axis.': (
 'La projection sur l’axe du moment par rapport à un point de cet axe.', 'La proyección sobre el eje del momento respecto a un punto del eje.', 'إسقاط العزم حول نقطة على المحور على ذلك المحور.', 'La proiezione sull’asse del momento rispetto a un punto dell’asse.', 'ההיטל על הציר של המומנט סביב נקודה על הציר.'),
'For a flat plate with only vertical loads and supports, ΣF_x, ΣF_y and ΣM_z are automatically zero.': (
 'Pour une plaque plane avec uniquement des charges et des appuis verticaux, ΣF_x, ΣF_y et ΣM_z sont automatiquement nuls.',
 'Para una placa plana con solo cargas y apoyos verticales, ΣF_x, ΣF_y y ΣM_z son automáticamente cero.',
 'لصفيحة مستوية لا تحمل إلا أحمالًا ومساند رأسية، تكون ΣF_x وΣF_y وΣM_z صفرًا تلقائيًّا.',
 'Per una piastra piana con soli carichi e vincoli verticali, ΣF_x, ΣF_y e ΣM_z sono automaticamente nulli.',
 'ללוח שטוח עם עומסים וסמכים אנכיים בלבד, ΣF_x, ‏ΣF_y ו-ΣM_z הם אפס אוטומטית.'),
'No force has an x or y part, so only ΣF_z, ΣM_x and ΣM_y carry information.': (
 'Aucune force n’a de partie x ou y, donc seules ΣF_z, ΣM_x et ΣM_y apportent de l’information.', 'Ninguna fuerza tiene parte x o y, así que solo ΣF_z, ΣM_x y ΣM_y aportan información.', 'لا توجد قوة لها جزء x أو y، لذا تحمل ΣF_z وΣM_x وΣM_y وحدها معلومات.', 'Nessuna forza ha una parte x o y, quindi solo ΣF_z, ΣM_x e ΣM_y danno informazioni.', 'לאף כוח אין חלק x או y, ולכן רק ΣF_z, ‏ΣM_x ו-ΣM_y נושאים מידע.'),
'A four-legged table under a vertical load is…': ('Une table à quatre pieds sous une charge verticale est…', 'Una mesa de cuatro patas con una carga vertical es…', 'طاولة بأربع أرجل تحت حمل رأسي تكون…', 'Un tavolo a quattro gambe sotto un carico verticale è…', 'שולחן בעל ארבע רגליים תחת עומס אנכי הוא…'),
'statically indeterminate: three useful equations, four leg forces': ('hyperstatique : trois équations utiles, quatre forces dans les pieds', 'estáticamente indeterminada: tres ecuaciones útiles, cuatro fuerzas en las patas', 'غير محددة استاتيكيًّا: ثلاث معادلات مفيدة وأربع قوى أرجل', 'iperstatico: tre equazioni utili, quattro forze nelle gambe', 'לא מסוים סטטית: שלוש משוואות שימושיות, ארבעה כוחות רגליים'),
'determinate': ('isostatique', 'determinada', 'محددة', 'isostatico', 'מסוים'),
'improperly constrained': ('mal lié', 'mal vinculada', 'مقيّدة تقييدًا غير سليم', 'vincolato in modo improprio', 'מרוסן באופן לא תקין'),
'Only ΣF_z, ΣM_x and ΣM_y involve the vertical leg forces.': ('Seules ΣF_z, ΣM_x et ΣM_y font intervenir les forces verticales des pieds.', 'Solo ΣF_z, ΣM_x y ΣM_y incluyen las fuerzas verticales de las patas.', 'وحدها ΣF_z وΣM_x وΣM_y تشمل قوى الأرجل الرأسية.', 'Solo ΣF_z, ΣM_x e ΣM_y coinvolgono le forze verticali delle gambe.', 'רק ΣF_z, ‏ΣM_x ו-ΣM_y כוללים את כוחות הרגליים האנכיים.'),
'The z-component of M_O for F = (100, 50, 0) N at (0.2, 0.4, 0) m is…': (
 'La composante z de M_O pour F = (100, 50, 0) N en (0.2, 0.4, 0) m vaut…', 'La componente z de M_O para F = (100, 50, 0) N en (0.2, 0.4, 0) m es…', 'المركّبة z لـ M_O للقوة F = (100, 50, 0) N عند (0.2, 0.4, 0) m تساوي…', 'La componente z di M_O per F = (100, 50, 0) N in (0.2, 0.4, 0) m è…', 'רכיב z של M_O עבור F = (100, 50, 0) N ב-(0.2, 0.4, 0) m הוא…'),
'To find a cable force in a 3D problem quickly, take moments about…': ('Pour trouver vite une force de câble dans un problème en 3D, prenez les moments par rapport à…', 'Para hallar rápido la fuerza de un cable en un problema 3D, toma momentos respecto a…', 'لإيجاد قوة كابل بسرعة في مسألة 3D، خذ العزوم حول…', 'Per trovare in fretta la forza in un cavo in un problema 3D, prendi i momenti rispetto a…', 'כדי למצוא מהר כוח בכבל בבעיה ב-3D, קחו מומנטים סביב…'),
'an axis through the other supports': ('un axe passant par les autres appuis', 'un eje que pase por los demás apoyos', 'محور يمر بالمساند الأخرى', 'un asse che passa per gli altri vincoli', 'ציר העובר דרך הסמכים האחרים'),
'the cable’s anchor': ('l’ancrage du câble', 'el anclaje del cable', 'نقطة تثبيت الكابل', 'l’ancoraggio del cavo', 'נקודת העיגון של הכבל'),
'the center of gravity': ('le centre de gravité', 'el centro de gravedad', 'مركز الثقل', 'il baricentro', 'מרכז הכובד'),
'any point on the cable': ('n’importe quel point du câble', 'cualquier punto del cable', 'أي نقطة على الكابل', 'un punto qualsiasi del cavo', 'כל נקודה על הכבל'),
'The other unknowns then drop out, leaving only the cable.': ('Les autres inconnues disparaissent alors, il ne reste que le câble.', 'Las demás incógnitas desaparecen y solo queda el cable.', 'تختفي حينئذ المجاهيل الأخرى ويبقى الكابل وحده.', 'Le altre incognite spariscono e resta solo il cavo.', 'הנעלמים האחרים נעלמים, ונשאר רק הכבל.'),
'A 3D answer gives a support force of −200 N in z. This means…': ('Une réponse en 3D donne une force d’appui de −200 N selon z. Cela signifie…', 'Una respuesta en 3D da una fuerza de apoyo de −200 N en z. Esto significa…', 'تعطي إجابة 3D قوة إسناد مقدارها −200 N في z. هذا يعني…', 'Una risposta in 3D dà una forza di vincolo di −200 N in z. Questo significa…', 'תשובה ב-3D נותנת כוח תמיכה של −200 N ב-z. פירוש הדבר…'),
'it acts in −z, opposite to the drawn direction': ('qu’elle agit selon −z, à l’opposé du sens dessiné', 'que actúa en −z, al revés del sentido dibujado', 'أنها تؤثر في −z، عكس الاتجاه المرسوم', 'che agisce in −z, al contrario del verso disegnato', 'שהוא פועל ב-−z, הפוך לכיוון המשורטט'),
'the problem has no solution': ('que le problème n’a pas de solution', 'que el problema no tiene solución', 'أن المسألة لا حل لها', 'che il problema non ha soluzione', 'שלבעיה אין פתרון'),
'the support is a cable': ('que l’appui est un câble', 'que el apoyo es un cable', 'أن المسند كابل', 'che il vincolo è un cavo', 'שהסמך הוא כבל'),
'the support fails': ('que l’appui cède', 'que el apoyo falla', 'أن المسند ينهار', 'che il vincolo cede', 'שהסמך נכשל'),
'As in 2D, a negative sign flips the assumed direction (a cable, though, cannot push).': (
 'Comme en 2D, un signe négatif inverse le sens supposé (un câble, lui, ne peut pas pousser).', 'Como en 2D, un signo negativo invierte el sentido supuesto (aunque un cable no puede empujar).', 'كما في 2D، الإشارة السالبة تقلب الاتجاه المفترض (لكن الكابل لا يستطيع الدفع).', 'Come in 2D, un segno negativo inverte il verso assunto (un cavo, però, non può spingere).', 'כמו ב-2D, סימן שלילי הופך את הכיוון שהונח (אבל כבל אינו יכול לדחוף).'),
'3D equilibrium equations': ('Équations d’équilibre en 3D', 'Ecuaciones de equilibrio en 3D', 'معادلات الاتزان في 3D', 'Equazioni di equilibrio in 3D', 'משוואות שיווי משקל ב-3D'),
'Ball-and-socket joint: reactions': ('Rotule : réactions', 'Rótula: reacciones', 'المفصل الكروي: ردود الأفعال', 'Cerniera sferica: reazioni', 'מפרק כדורי: ריאקציות'),
'Cable force in 3D': ('Force d’un câble en 3D', 'Fuerza de un cable en 3D', 'قوة الكابل في 3D', 'Forza di un cavo in 3D', 'כוח בכבל ב-3D'),
'Three forces, no couples': ('Trois forces, aucun couple', 'Tres fuerzas, ningún par', 'ثلاث قوى، بلا مزدوجات', 'Tre forze, nessuna coppia', 'שלושה כוחות, ללא זוגות כוחות'),
'Journal bearing': ('Palier', 'Cojinete', 'المحمل الدوّار', 'Cuscinetto', 'מיסב'),
'Two forces perpendicular to the shaft (couples only if it is the only bearing)': (
 'Deux forces perpendiculaires à l’arbre (des couples seulement s’il est le seul palier)', 'Dos fuerzas perpendiculares al eje (pares solo si es el único cojinete)', 'قوتان عموديتان على العمود (ومزدوجات فقط إن كان المحمل الوحيد)', 'Due forze perpendicolari all’albero (coppie solo se è l’unico cuscinetto)', 'שני כוחות ניצבים לציר (זוגות כוחות רק אם זה המיסב היחיד)'),
'Thrust bearing': ('Butée', 'Cojinete de empuje', 'محمل الدفع', 'Cuscinetto reggispinta', 'מיסב דחף'),
'Three forces: it also stops sliding along the shaft': ('Trois forces : elle empêche aussi le glissement le long de l’arbre', 'Tres fuerzas: también impide el deslizamiento a lo largo del eje', 'ثلاث قوى: يمنع أيضًا الانزلاق على امتداد العمود', 'Tre forze: impedisce anche lo scorrimento lungo l’albero', 'שלושה כוחות: הוא גם מונע החלקה לאורך הציר'),
'Hinge': ('Charnière', 'Bisagra', 'المفصلة', 'Cardine', 'ציר דלת'),
'Forces in three directions and couples about the two axes across the pin': (
 'Des forces dans trois directions et des couples autour des deux axes perpendiculaires à l’axe de la charnière', 'Fuerzas en tres direcciones y pares alrededor de los dos ejes transversales al pasador', 'قوى في ثلاثة اتجاهات ومزدوجات حول المحورين العموديين على المسمار', 'Forze in tre direzioni e coppie attorno ai due assi trasversali al perno', 'כוחות בשלושה כיוונים וזוגות כוחות סביב שני הצירים הניצבים לפין'),
'Fixed support in 3D': ('Encastrement en 3D', 'Empotramiento en 3D', 'المسند المثبّت في 3D', 'Incastro in 3D', 'ריתום ב-3D'),
'Three forces and three couples': ('Trois forces et trois couples', 'Tres fuerzas y tres pares', 'ثلاث قوى وثلاث مزدوجات', 'Tre forze e tre coppie', 'שלושה כוחות ושלושה זוגות כוחות'),
'Moment about an axis: formula': ('Moment par rapport à un axe : formule', 'Momento respecto a un eje: fórmula', 'العزم حول محور: الصيغة', 'Momento rispetto a un asse: formula', 'מומנט סביב ציר: נוסחה'),
'Axis through two supports': ('Axe passant par deux appuis', 'Eje que pasa por dos apoyos', 'محور يمر بمسندين', 'Asse per due vincoli', 'ציר דרך שני סמכים'),
'Their forces drop out of that moment equation': ('Leurs forces disparaissent de cette équation des moments', 'Sus fuerzas desaparecen de esa ecuación de momentos', 'تختفي قواهما من معادلة العزوم تلك', 'Le loro forze spariscono da quell’equazione dei momenti', 'הכוחות שלהם נעלמים ממשוואת המומנטים הזו'),
'Flat plate, vertical loads': ('Plaque plane, charges verticales', 'Placa plana, cargas verticales', 'صفيحة مستوية، أحمال رأسية', 'Piastra piana, carichi verticali', 'לוח שטוח, עומסים אנכיים'),
'Use ΣF_z, ΣM_x and ΣM_y': ('Utilisez ΣF_z, ΣM_x et ΣM_y', 'Usa ΣF_z, ΣM_x y ΣM_y', 'استخدم ΣF_z وΣM_x وΣM_y', 'Usa ΣF_z, ΣM_x e ΣM_y', 'השתמשו ב-ΣF_z, ‏ΣM_x ו-ΣM_y'),
'Partially constrained': ('Partiellement lié', 'Parcialmente vinculado', 'مقيّد جزئيًّا', 'Parzialmente vincolato', 'מרוסן חלקית'),
'Too few or badly placed reactions for some loads': ('Trop peu de réactions, ou mal placées, pour certaines charges', 'Muy pocas reacciones, o mal colocadas, para algunas cargas', 'ردود أفعال قليلة جدًّا أو موضوعة بشكل سيئ لبعض الأحمال', 'Troppe poche reazioni, o mal disposte, per alcuni carichi', 'מעט מדי ריאקציות, או ממוקמות רע, לעומסים מסוימים'),
'Redundant support': ('Appui surabondant', 'Apoyo redundante', 'مسند زائد', 'Vincolo sovrabbondante', 'סמך עודף'),
'More reactions than equations: statically indeterminate': ('Plus de réactions que d’équations : hyperstatique', 'Más reacciones que ecuaciones: estáticamente indeterminado', 'ردود أفعال أكثر من المعادلات: غير محدد استاتيكيًّا', 'Più reazioni che equazioni: iperstatico', 'יותר ריאקציות ממשוואות: לא מסוים סטטית'),
'Write the tension as T·û, one unknown T': ('Écrivez la tension sous la forme T·û, une seule inconnue T', 'Escribe la tensión como T·û, una incógnita T', 'اكتب الشد على الصورة T·û، بمجهول واحد T', 'Scrivi la tensione come T·û, un’incognita T', 'כתבו את המתיחות כ-T·û, נעלם אחד T'),
'Scalar triple product': ('Produit mixte', 'Producto mixto', 'الضرب الثلاثي القياسي', 'Prodotto misto', 'מכפלה משולשת סקלרית'),
'û · (r × F) as a 3 × 3 determinant': ('û · (r × F) sous forme de déterminant 3 × 3', 'û · (r × F) como determinante 3 × 3', 'û · (r × F) في صورة محدد 3 × 3', 'û · (r × F) come determinante 3 × 3', 'û · (r × F) כדטרמיננטה 3 × 3'),
'Check in 3D': ('Vérification en 3D', 'Comprobación en 3D', 'التحقق في 3D', 'Verifica in 3D', 'בדיקה ב-3D'),
'Vertical reactions add up to vertical loads': ('Les réactions verticales totalisent les charges verticales', 'Las reacciones verticales suman las cargas verticales', 'مجموع ردود الأفعال الرأسية يساوي الأحمال الرأسية', 'Le reazioni verticali sommano i carichi verticali', 'הריאקציות האנכיות מסתכמות לעומסים האנכיים'),
'Worked 3D examples with interactive diagrams.': ('Des exemples corrigés en 3D avec des schémas interactifs.', 'Ejemplos resueltos en 3D con diagramas interactivos.', 'أمثلة محلولة في 3D مع رسوم تفاعلية.', 'Esempi svolti in 3D con diagrammi interattivi.', 'דוגמאות פתורות ב-3D עם תרשימים אינטראקטיביים.'),
'Equilibrium problem sets that lead into Mechanics of Materials.': (
 'Des séries d’exercices d’équilibre qui mènent à la Résistance des matériaux.', 'Series de problemas de equilibrio que conducen a la Mecánica de materiales.', 'مجموعات مسائل اتزان تمهّد لمقرر ميكانيكا المواد.', 'Serie di esercizi sull’equilibrio che portano alla Scienza delle costruzioni.', 'סדרות תרגילים בשיווי משקל שמובילות לחוזק חומרים.'),
}
