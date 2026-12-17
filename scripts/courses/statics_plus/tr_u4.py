"""Statics translation pass (Dec 17 2026): Unit 4. English -> (fr, es, ar, it, he)."""
TR = {
'Rigid-Body Equilibrium in 2D': (
 'Équilibre d’un solide en 2D', 'Equilibrio del cuerpo rígido en 2D', 'اتزان الجسم الجاسئ في 2D', 'Equilibrio del corpo rigido in 2D', 'שיווי משקל של גוף קשיח ב-2D'),
'Torque from gravity: a body’s weight acts at its center of mass, the key step in every beam and boom problem.': (
 'Le moment du poids : le poids d’un corps agit en son centre de masse, l’étape clé de tout problème de poutre ou de flèche.',
 'El momento de la gravedad: el peso de un cuerpo actúa en su centro de masa, el paso clave de todo problema de vigas y plumas.',
 'عزم الجاذبية: يؤثر وزن الجسم عند مركز كتلته، وهي الخطوة الأساسية في كل مسألة عتبة أو ذراع رافعة.',
 'Il momento della gravità: il peso di un corpo agisce nel suo centro di massa, il passo chiave di ogni problema di travi e bracci.',
 'מומנט מכוח הכובד: משקל הגוף פועל במרכז המסה שלו, הצעד המרכזי בכל בעיית קורה וזרוע מנוף.'),
'Draw the free-body diagram of the whole body: loads, its weight at the center of gravity, and the reactions each support can give (roller 1, pin 2, fixed 3).': (
 'Tracez le diagramme du corps libre de tout le corps : les charges, son poids au centre de gravité et les réactions que chaque appui peut fournir (rouleau 1, articulation 2, encastrement 3).',
 'Dibuja el diagrama de cuerpo libre de todo el cuerpo: las cargas, su peso en el centro de gravedad y las reacciones que cada apoyo puede dar (rodillo 1, pasador 2, empotramiento 3).',
 'ارسم مخطط الجسم الحر للجسم كله: الأحمال، ووزنه عند مركز الثقل، وردود الأفعال التي يستطيع كل مسند تقديمها (الأسطواني 1، والمفصل 2، والمثبّت 3).',
 'Disegna il diagramma di corpo libero dell’intero corpo: i carichi, il suo peso nel baricentro e le reazioni che ogni vincolo può dare (carrello 1, cerniera 2, incastro 3).',
 'שרטטו את תרשים הגוף החופשי של הגוף כולו: העומסים, משקלו במרכז הכובד, והריאקציות שכל סמך יכול לתת (גלגלת 1, פין 2, ריתום 3).'),
'Count: three equations (ΣF_x, ΣF_y, ΣM); with more than three unknown reactions the body is statically indeterminate.': (
 'Comptez : trois équations (ΣF_x, ΣF_y, ΣM) ; avec plus de trois réactions inconnues, le corps est hyperstatique.',
 'Cuenta: tres ecuaciones (ΣF_x, ΣF_y, ΣM); con más de tres reacciones desconocidas el cuerpo es estáticamente indeterminado.',
 'عُدّ: ثلاث معادلات (ΣF_x وΣF_y وΣM)؛ ومع أكثر من ثلاثة ردود أفعال مجهولة يكون الجسم غير محدد استاتيكيًّا.',
 'Conta: tre equazioni (ΣF_x, ΣF_y, ΣM); con più di tre reazioni incognite il corpo è iperstatico.',
 'ספרו: שלוש משוואות (ΣF_x, ‏ΣF_y, ‏ΣM); עם יותר משלוש ריאקציות לא ידועות הגוף אינו מסוים סטטית.'),
'Take moments about the point where the most unknowns meet (often a pin) to get one unknown straight away.': (
 'Prenez les moments par rapport au point où se rencontrent le plus d’inconnues (souvent une articulation) pour obtenir directement une inconnue.',
 'Toma momentos respecto al punto donde se juntan más incógnitas (a menudo un pasador) para obtener una incógnita de inmediato.',
 'خذ العزوم حول النقطة التي تلتقي عندها أكثر المجاهيل (غالبًا مفصل) لتحصل على مجهول واحد مباشرة.',
 'Prendi i momenti rispetto al punto in cui si incontrano più incognite (spesso una cerniera) per ottenere subito un’incognita.',
 'קחו מומנטים סביב הנקודה שבה נפגשים הכי הרבה נעלמים (לרוב פין) כדי לקבל נעלם אחד מיד.'),
'Use ΣF_x = 0 and ΣF_y = 0 for the rest; a two-force member gives you its direction for free.': (
 'Utilisez ΣF_x = 0 et ΣF_y = 0 pour le reste ; une barre à deux forces vous donne sa direction gratuitement.',
 'Usa ΣF_x = 0 y ΣF_y = 0 para el resto; un elemento de dos fuerzas te da su dirección gratis.',
 'استخدم ΣF_x = 0 وΣF_y = 0 للباقي؛ والعضو ثنائي القوة يعطيك اتجاهه مجانًا.',
 'Usa ΣF_x = 0 e ΣF_y = 0 per il resto; un’asta a due forze ti dà la sua direzione gratis.',
 'השתמשו ב-ΣF_x = 0 ו-ΣF_y = 0 לשאר; איבר דו-כוחי נותן לכם את כיוונו בחינם.'),
'Check with a moment equation about a different point; it must also give zero.': (
 'Vérifiez avec une équation des moments par rapport à un autre point ; elle doit aussi donner zéro.',
 'Comprueba con una ecuación de momentos respecto a otro punto; también debe dar cero.',
 'تحقّق بمعادلة عزوم حول نقطة مختلفة؛ يجب أن تعطي صفرًا أيضًا.',
 'Verifica con un’equazione dei momenti rispetto a un altro punto; deve dare anch’essa zero.',
 'בדקו במשוואת מומנטים סביב נקודה אחרת; גם היא חייבת לתת אפס.'),
'A 6 m beam has a pin at A (x = 0) and a roller at B (x = 6 m). It carries 12 kN at x = 2 m and 6 kN at x = 5 m. Find the reactions.': (
 'Une poutre de 6 m a une articulation en A (x = 0) et un appui à rouleau en B (x = 6 m). Elle porte 12 kN en x = 2 m et 6 kN en x = 5 m. Trouvez les réactions.',
 'Una viga de 6 m tiene un pasador en A (x = 0) y un rodillo en B (x = 6 m). Soporta 12 kN en x = 2 m y 6 kN en x = 5 m. Halla las reacciones.',
 'عتبة طولها 6 m لها مفصل عند A (x = 0) ومسند أسطواني عند B (x = 6 m). تحمل 12 kN عند x = 2 m و6 kN عند x = 5 m. أوجد ردود الأفعال.',
 'Una trave di 6 m ha una cerniera in A (x = 0) e un carrello in B (x = 6 m). Porta 12 kN in x = 2 m e 6 kN in x = 5 m. Trova le reazioni.',
 'לקורה באורך 6 m יש פין ב-A ‏(x = 0) וגלגלת ב-B ‏(x = 6 m). היא נושאת 12 kN ב-x = 2 m ו-6 kN ב-x = 5 m. מצאו את הריאקציות.'),
'Moments about A remove A’s two reactions.': (
 'Les moments par rapport à A éliminent les deux réactions en A.', 'Los momentos respecto a A eliminan las dos reacciones de A.', 'العزوم حول A تحذف ردّي الفعل عند A.', 'I momenti rispetto ad A eliminano le due reazioni in A.', 'מומנטים סביב A מסלקים את שתי הריאקציות של A.'),
'6R_B = 24 + 30 = 54, so R_B = 9 kN': (
 '6R_B = 24 + 30 = 54, donc R_B = 9 kN', '6R_B = 24 + 30 = 54, así que R_B = 9 kN', '6R_B = 24 + 30 = 54، إذن R_B = 9 kN', '6R_B = 24 + 30 = 54, quindi R_B = 9 kN', '6R_B = 24 + 30 = 54, ולכן R_B = 9 kN'),
'R_A = 18 − 9 = 9 kN; no horizontal load, so A_x = 0': (
 'R_A = 18 − 9 = 9 kN ; pas de charge horizontale, donc A_x = 0', 'R_A = 18 − 9 = 9 kN; no hay carga horizontal, así que A_x = 0', 'R_A = 18 − 9 = 9 kN؛ لا يوجد حمل أفقي، إذن A_x = 0', 'R_A = 18 − 9 = 9 kN; nessun carico orizzontale, quindi A_x = 0', 'R_A = 18 − 9 = 9 kN; אין עומס אופקי, ולכן A_x = 0'),
'Check about B: 6R_A − 12 × 4 − 6 × 1 = 54 − 48 − 6 = 0': (
 'Vérification par rapport à B : 6R_A − 12 × 4 − 6 × 1 = 54 − 48 − 6 = 0', 'Comprobación respecto a B: 6R_A − 12 × 4 − 6 × 1 = 54 − 48 − 6 = 0', 'تحقّق حول B: ‏6R_A − 12 × 4 − 6 × 1 = 54 − 48 − 6 = 0', 'Verifica rispetto a B: 6R_A − 12 × 4 − 6 × 1 = 54 − 48 − 6 = 0', 'בדיקה סביב B: ‏6R_A − 12 × 4 − 6 × 1 = 54 − 48 − 6 = 0'),
'R_A = 9 kN, R_B = 9 kN (both upward)': (
 'R_A = 9 kN, R_B = 9 kN (toutes deux vers le haut)', 'R_A = 9 kN, R_B = 9 kN (ambas hacia arriba)', 'R_A = 9 kN وR_B = 9 kN (كلتاهما إلى الأعلى)', 'R_A = 9 kN, R_B = 9 kN (entrambe verso l’alto)', 'R_A = 9 kN, ‏R_B = 9 kN (שתיהן כלפי מעלה)'),
'Take moments about the pin to find the cable tension first.': (
 'Prenez les moments par rapport à l’articulation pour trouver d’abord la tension du câble.', 'Toma momentos respecto al pasador para hallar primero la tensión del cable.', 'خذ العزوم حول المفصل لتجد شد الكابل أولًا.', 'Prendi i momenti rispetto alla cerniera per trovare prima la tensione del cavo.', 'קחו מומנטים סביב הפין כדי למצוא קודם את המתיחות בכבל.'),
'Count the unknown reactions and compare with the three equations.': (
 'Comptez les réactions inconnues et comparez avec les trois équations.', 'Cuenta las reacciones desconocidas y compáralas con las tres ecuaciones.', 'عُدّ ردود الأفعال المجهولة وقارنها بالمعادلات الثلاث.', 'Conta le reazioni incognite e confrontale con le tre equazioni.', 'ספרו את הריאקציות הלא ידועות והשוו לשלוש המשוואות.'),
'R_B = P·a/L, then R_A = P − R_B.': ('R_B = P·a/L, puis R_A = P − R_B.', 'R_B = P·a/L, luego R_A = P − R_B.', 'R_B = P·a/L، ثم R_A = P − R_B.', 'R_B = P·a/L, poi R_A = P − R_B.', 'R_B = P·a/L, ואז R_A = P − R_B.'),
'Which equation does a set of vertical rollers leave unsatisfied?': (
 'Quelle équation un ensemble de rouleaux verticaux laisse-t-il non satisfaite ?', '¿Qué ecuación deja sin cumplir un conjunto de rodillos verticales?', 'أي معادلة تبقى غير محققة مع مجموعة من المساند الأسطوانية الرأسية؟', 'Quale equazione lascia insoddisfatta un insieme di carrelli verticali?', 'איזו משוואה נשארת לא מקוימת עם סט של גלגלות אנכיות?'),
'A 3 m cantilever carries 4 kN at its tip and 2 kN/m along its length. The wall’s vertical reaction is…': (
 'Une console de 3 m porte 4 kN à son extrémité et 2 kN/m sur sa longueur. La réaction verticale du mur vaut…',
 'Un voladizo de 3 m soporta 4 kN en su extremo y 2 kN/m a lo largo de su longitud. La reacción vertical del muro es…',
 'كابولي طوله 3 m يحمل 4 kN عند طرفه و2 kN/m على طوله. رد الفعل الرأسي للجدار يساوي…',
 'Una mensola di 3 m porta 4 kN all’estremità e 2 kN/m lungo la sua lunghezza. La reazione verticale del muro è…',
 'קורה זיזית באורך 3 m נושאת 4 kN בקצה ו-2 kN/m לאורכה. הריאקציה האנכית של הקיר היא…'),
'…and the wall’s moment is…': ('…et le moment du mur vaut…', '…y el momento del muro es…', '…وعزم الجدار يساوي…', '…e il momento del muro è…', '…והמומנט של הקיר הוא…'),
'A pin support provides…': ('Une articulation fournit…', 'Un apoyo de pasador proporciona…', 'المسند المفصلي يقدّم…', 'Una cerniera fornisce…', 'סמך פין מספק…'),
'two force components': ('deux composantes de force', 'dos componentes de fuerza', 'مركّبتي قوة', 'due componenti di forza', 'שני רכיבי כוח'),
'one force': ('une force', 'una fuerza', 'قوة واحدة', 'una forza', 'כוח אחד'),
'two forces and a couple': ('deux forces et un couple', 'dos fuerzas y un par', 'قوتين ومزدوجة', 'due forze e una coppia', 'שני כוחות וזוג כוחות'),
'only a couple': ('seulement un couple', 'solo un par', 'مزدوجة فقط', 'solo una coppia', 'רק זוג כוחות'),
'It stops movement in both directions but lets the body turn.': (
 'Elle empêche le déplacement dans les deux directions mais laisse le corps tourner.', 'Impide el movimiento en ambas direcciones pero deja girar el cuerpo.', 'يمنع الحركة في الاتجاهين لكنه يسمح للجسم بالدوران.', 'Impedisce lo spostamento in entrambe le direzioni ma lascia ruotare il corpo.', 'הוא מונע תנועה בשני הכיוונים אך מאפשר לגוף להסתובב.'),
'A body is in 2D equilibrium if ΣF_x = 0 and ΣF_y = 0, whatever the moments.': (
 'Un corps est en équilibre en 2D si ΣF_x = 0 et ΣF_y = 0, quels que soient les moments.', 'Un cuerpo está en equilibrio en 2D si ΣF_x = 0 y ΣF_y = 0, sean cuales sean los momentos.', 'يكون الجسم متزنًا في 2D إذا كان ΣF_x = 0 وΣF_y = 0، مهما كانت العزوم.', 'Un corpo è in equilibrio in 2D se ΣF_x = 0 e ΣF_y = 0, qualunque siano i momenti.', 'גוף נמצא בשיווי משקל ב-2D אם ΣF_x = 0 ו-ΣF_y = 0, יהיו המומנטים אשר יהיו.'),
'It also needs ΣM = 0, or it would start to turn.': (
 'Il faut aussi ΣM = 0, sinon il se mettrait à tourner.', 'También necesita ΣM = 0, o empezaría a girar.', 'يحتاج أيضًا إلى ΣM = 0، وإلا بدأ بالدوران.', 'Serve anche ΣM = 0, altrimenti inizierebbe a ruotare.', 'נדרש גם ΣM = 0, אחרת הוא יתחיל להסתובב.'),
'A 3 m boom, pinned at a wall, holds 2 kN at its tip from a cable at 40° to the boom, also at the tip. The cable tension is…': (
 'Une flèche de 3 m, articulée à un mur, porte 2 kN à son extrémité, tenue par un câble à 40° de la flèche, lui aussi fixé à l’extrémité. La tension du câble vaut…',
 'Una pluma de 3 m, articulada en un muro, sostiene 2 kN en su extremo mediante un cable a 40° de la pluma, también en el extremo. La tensión del cable es…',
 'ذراع رافعة طوله 3 m، مثبت بمفصل في جدار، يحمل 2 kN عند طرفه بواسطة كابل يصنع 40° مع الذراع، مثبت أيضًا عند الطرف. شد الكابل يساوي…',
 'Un braccio di 3 m, incernierato a un muro, regge 2 kN all’estremità tramite un cavo a 40° rispetto al braccio, anch’esso all’estremità. La tensione del cavo è…',
 'זרוע מנוף באורך 3 m, מחוברת בפין לקיר, מחזיקה 2 kN בקצה בעזרת כבל בזווית 40° לזרוע, גם הוא בקצה. המתיחות בכבל היא…'),
'ΣM_pin: T sin 40° × 3 = 2 × 3, so T = 2/0.643 = 3.11 kN': (
 'ΣM_articulation : T sin 40° × 3 = 2 × 3, donc T = 2/0.643 = 3.11 kN', 'ΣM_pasador: T sin 40° × 3 = 2 × 3, así que T = 2/0.643 = 3.11 kN', 'ΣM حول المفصل: T sin 40° × 3 = 2 × 3، إذن T = 2/0.643 = 3.11 kN', 'ΣM_cerniera: T sin 40° × 3 = 2 × 3, quindi T = 2/0.643 = 3.11 kN', 'ΣM סביב הפין: T sin 40° × 3 = 2 × 3, ולכן T = 2/0.643 = 3.11 kN'),
'…and the pin’s horizontal reaction is…': ('…et la réaction horizontale de l’articulation vaut…', '…y la reacción horizontal del pasador es…', '…ورد الفعل الأفقي للمفصل يساوي…', '…e la reazione orizzontale della cerniera è…', '…והריאקציה האופקית של הפין היא…'),
'A beam on a pin and a roller is…': ('Une poutre sur une articulation et un rouleau est…', 'Una viga sobre un pasador y un rodillo es…', 'العتبة المحمولة على مفصل ومسند أسطواني تكون…', 'Una trave su una cerniera e un carrello è…', 'קורה על פין וגלגלת היא…'),
'statically determinate (three reactions)': ('isostatique (trois réactions)', 'estáticamente determinada (tres reacciones)', 'محددة استاتيكيًّا (ثلاثة ردود أفعال)', 'isostatica (tre reazioni)', 'מסוימת סטטית (שלוש ריאקציות)'),
'indeterminate': ('hyperstatique', 'indeterminada', 'غير محددة', 'iperstatica', 'לא מסוימת'),
'a mechanism': ('un mécanisme', 'un mecanismo', 'آلية متحركة', 'un meccanismo', 'מנגנון'),
'unstable whatever the load': ('instable quelle que soit la charge', 'inestable con cualquier carga', 'غير مستقرة مهما كان الحمل', 'instabile qualunque sia il carico', 'לא יציבה בכל עומס'),
'Three reactions, three equations.': ('Trois réactions, trois équations.', 'Tres reacciones, tres ecuaciones.', 'ثلاثة ردود أفعال، وثلاث معادلات.', 'Tre reazioni, tre equazioni.', 'שלוש ריאקציות, שלוש משוואות.'),
'If a member has forces at only two points and no couples, those forces act along the line joining the points.': (
 'Si une barre ne reçoit des forces qu’en deux points et aucun couple, ces forces agissent selon la droite qui joint les deux points.',
 'Si un elemento recibe fuerzas solo en dos puntos y ningún par, esas fuerzas actúan a lo largo de la recta que une los puntos.',
 'إذا أثرت في عضو قوى عند نقطتين فقط بلا مزدوجات، فإن هذه القوى تؤثر على امتداد الخط الواصل بين النقطتين.',
 'Se un’asta riceve forze solo in due punti e nessuna coppia, quelle forze agiscono lungo la retta che unisce i punti.',
 'אם על איבר פועלים כוחות רק בשתי נקודות וללא זוגות כוחות, הכוחות פועלים לאורך הקו המחבר את הנקודות.'),
'A two-force member: equal, opposite and collinear.': (
 'Une barre à deux forces : égales, opposées et colinéaires.', 'Un elemento de dos fuerzas: iguales, opuestas y colineales.', 'عضو ثنائي القوة: قوتان متساويتان ومتعاكستان وعلى خط واحد.', 'Un’asta a due forze: uguali, opposte e collineari.', 'איבר דו-כוחי: שווים, מנוגדים ועל קו אחד.'),
'A 10 kN load sits 4 m from A on a 5 m simple beam. R_A is…': (
 'Une charge de 10 kN se trouve à 4 m de A sur une poutre simple de 5 m. R_A vaut…', 'Una carga de 10 kN está a 4 m de A en una viga simple de 5 m. R_A es…', 'حمل مقداره 10 kN على بعد 4 m من A على عتبة بسيطة طولها 5 m. ‏R_A يساوي…', 'Un carico di 10 kN si trova a 4 m da A su una trave semplice di 5 m. R_A è…', 'עומס של 10 kN נמצא 4 m מ-A על קורה פשוטה באורך 5 m. ‏R_A הוא…'),
'The best point for the first moment equation is usually…': ('Le meilleur point pour la première équation des moments est généralement…', 'El mejor punto para la primera ecuación de momentos suele ser…', 'أفضل نقطة لمعادلة العزوم الأولى عادةً هي…', 'Il punto migliore per la prima equazione dei momenti è di solito…', 'הנקודה הטובה ביותר למשוואת המומנטים הראשונה היא בדרך כלל…'),
'where the most unknown forces act': ('là où agissent le plus de forces inconnues', 'donde actúan más fuerzas desconocidas', 'حيث تؤثر أكثر القوى المجهولة', 'dove agiscono più forze incognite', 'היכן שפועלים הכי הרבה כוחות לא ידועים'),
'the middle of the beam': ('le milieu de la poutre', 'el centro de la viga', 'منتصف العتبة', 'il centro della trave', 'אמצע הקורה'),
'where the largest load acts': ('là où agit la plus grande charge', 'donde actúa la carga mayor', 'حيث يؤثر أكبر حمل', 'dove agisce il carico maggiore', 'היכן שפועל העומס הגדול ביותר'),
'any point at random': ('n’importe quel point au hasard', 'cualquier punto al azar', 'أي نقطة عشوائيًّا', 'un punto qualsiasi a caso', 'כל נקודה אקראית'),
'Unknowns through that point drop out of the equation.': ('Les inconnues passant par ce point disparaissent de l’équation.', 'Las incógnitas que pasan por ese punto desaparecen de la ecuación.', 'المجاهيل المارة بتلك النقطة تختفي من المعادلة.', 'Le incognite che passano per quel punto spariscono dall’equazione.', 'נעלמים העוברים דרך הנקודה הזו נעלמים מהמשוואה.'),
'A negative reaction in your answer means the problem is wrong.': (
 'Une réaction négative dans votre réponse signifie que le problème est faux.', 'Una reacción negativa en tu respuesta significa que el problema está mal.', 'رد الفعل السالب في إجابتك يعني أن المسألة خاطئة.', 'Una reazione negativa nella tua risposta significa che il problema è sbagliato.', 'ריאקציה שלילית בתשובה פירושה שהבעיה שגויה.'),
'It means the reaction points opposite to the way you drew it.': (
 'Cela signifie que la réaction est orientée à l’inverse de votre dessin.', 'Significa que la reacción apunta al revés de como la dibujaste.', 'يعني أن رد الفعل يشير عكس الاتجاه الذي رسمته.', 'Significa che la reazione punta al contrario di come l’hai disegnata.', 'פירושה שהריאקציה מכוונת הפוך מהאופן ששרטטתם.'),
'A uniform 4 m beam weighs 800 N. In a free-body diagram its weight acts…': (
 'Une poutre uniforme de 4 m pèse 800 N. Dans un diagramme du corps libre, son poids agit…', 'Una viga uniforme de 4 m pesa 800 N. En un diagrama de cuerpo libre su peso actúa…', 'عتبة منتظمة طولها 4 m تزن 800 N. في مخطط الجسم الحر يؤثر وزنها…', 'Una trave uniforme di 4 m pesa 800 N. In un diagramma di corpo libero il suo peso agisce…', 'קורה אחידה באורך 4 m שוקלת 800 N. בתרשים גוף חופשי משקלה פועל…'),
'at its midpoint, 2 m from either end': ('en son milieu, à 2 m de chaque extrémité', 'en su punto medio, a 2 m de cada extremo', 'عند منتصفها، على بعد 2 m من كل طرف', 'nel suo punto medio, a 2 m da ciascuna estremità', 'באמצעה, 2 m מכל קצה'),
'at each end, 400 N': ('à chaque extrémité, 400 N', 'en cada extremo, 400 N', 'عند كل طرف، 400 N', 'a ogni estremità, 400 N', 'בכל קצה, 400 N'),
'at the supports': ('aux appuis', 'en los apoyos', 'عند المساند', 'sui vincoli', 'בסמכים'),
'spread as a couple': ('réparti comme un couple', 'repartido como un par', 'موزعًا كمزدوجة', 'distribuito come una coppia', 'מפוזר כזוג כוחות'),
'The weight of a uniform body acts at its center of gravity.': (
 'Le poids d’un corps uniforme agit en son centre de gravité.', 'El peso de un cuerpo uniforme actúa en su centro de gravedad.', 'وزن الجسم المنتظم يؤثر عند مركز ثقله.', 'Il peso di un corpo uniforme agisce nel suo baricentro.', 'המשקל של גוף אחיד פועל במרכז הכובד שלו.'),
'A fixed support in 2D provides…': ('Un encastrement en 2D fournit…', 'Un empotramiento en 2D proporciona…', 'المسند المثبّت في 2D يقدّم…', 'Un incastro in 2D fornisce…', 'ריתום ב-2D מספק…'),
'two forces only': ('deux forces seulement', 'solo dos fuerzas', 'قوتين فقط', 'solo due forze', 'שני כוחות בלבד'),
'a couple only': ('un couple seulement', 'solo un par', 'مزدوجة فقط', 'solo una coppia', 'זוג כוחות בלבד'),
'It stops translation in both directions and rotation.': (
 'Il empêche la translation dans les deux directions et la rotation.', 'Impide la traslación en ambas direcciones y el giro.', 'يمنع الانتقال في الاتجاهين والدوران.', 'Impedisce la traslazione in entrambe le direzioni e la rotazione.', 'הוא מונע העתקה בשני הכיוונים וגם סיבוב.'),
'A beam rests on two rollers only, both vertical, with a sloping load. It…': (
 'Une poutre repose sur deux rouleaux seulement, tous deux verticaux, avec une charge inclinée. Elle…', 'Una viga descansa solo sobre dos rodillos, ambos verticales, con una carga inclinada. La viga…', 'ترتكز عتبة على مسندين أسطوانيين فقط، كلاهما رأسي، مع حمل مائل. إنها…', 'Una trave poggia solo su due carrelli, entrambi verticali, con un carico inclinato. La trave…', 'קורה נשענת על שתי גלגלות בלבד, שתיהן אנכיות, עם עומס משופע. היא…'),
'slides: nothing resists the horizontal part of the load': ('glisse : rien ne s’oppose à la partie horizontale de la charge', 'desliza: nada resiste la parte horizontal de la carga', 'تنزلق: لا شيء يقاوم الجزء الأفقي من الحمل', 'scivola: nulla si oppone alla parte orizzontale del carico', 'מחליקה: שום דבר לא מתנגד לחלק האופקי של העומס'),
'is in equilibrium': ('est en équilibre', 'está en equilibrio', 'تكون متزنة', 'è in equilibrio', 'נמצאת בשיווי משקל'),
'is indeterminate': ('est hyperstatique', 'es indeterminada', 'تكون غير محددة', 'è iperstatica', 'אינה מסוימת'),
'tips but does not slide': ('bascule mais ne glisse pas', 'vuelca pero no desliza', 'تنقلب لكنها لا تنزلق', 'si ribalta ma non scivola', 'מתהפכת אך לא מחליקה'),
'Improper constraint: no reaction can balance a horizontal force.': (
 'Liaison impropre : aucune réaction ne peut équilibrer une force horizontale.', 'Vínculo impropio: ninguna reacción puede equilibrar una fuerza horizontal.', 'تقييد غير سليم: لا يوجد رد فعل يوازن قوة أفقية.', 'Vincolo improprio: nessuna reazione può bilanciare una forza orizzontale.', 'ריסון לא תקין: אין ריאקציה שיכולה לאזן כוח אופקי.'),
'A wheelbarrow has its 600 N load 0.5 m behind the wheel axle; the handles are 1.5 m behind the axle. The lifting force is…': (
 'Une brouette porte sa charge de 600 N à 0.5 m derrière l’axe de la roue ; les poignées sont à 1.5 m derrière l’axe. La force de levage vaut…',
 'Una carretilla tiene su carga de 600 N a 0.5 m detrás del eje de la rueda; los mangos están a 1.5 m detrás del eje. La fuerza para levantarla es…',
 'عربة يد حملها 600 N على بعد 0.5 m خلف محور العجلة؛ والمقبضان على بعد 1.5 m خلف المحور. قوة الرفع تساوي…',
 'Una carriola ha il suo carico di 600 N a 0.5 m dietro l’asse della ruota; le maniglie sono a 1.5 m dietro l’asse. La forza di sollevamento è…',
 'במריצה העומס של 600 N נמצא 0.5 m מאחורי ציר הגלגל; הידיות 1.5 m מאחורי הציר. כוח ההרמה הוא…'),
'Moments about the axle: F × 1.5 = 600 × 0.5': (
 'Moments par rapport à l’axe : F × 1.5 = 600 × 0.5', 'Momentos respecto al eje: F × 1.5 = 600 × 0.5', 'العزوم حول المحور: F × 1.5 = 600 × 0.5', 'Momenti rispetto all’asse: F × 1.5 = 600 × 0.5', 'מומנטים סביב הציר: F × 1.5 = 600 × 0.5'),
'A three-force body in equilibrium has its three forces…': ('Un corps à trois forces en équilibre a ses trois forces…', 'Un cuerpo de tres fuerzas en equilibrio tiene sus tres fuerzas…', 'الجسم ثلاثي القوى المتزن تكون قواه الثلاث…', 'Un corpo a tre forze in equilibrio ha le sue tre forze…', 'בגוף תלת-כוחי בשיווי משקל שלושת הכוחות…'),
'meeting at one point, or all parallel': ('concourantes en un point, ou toutes parallèles', 'concurrentes en un punto, o todas paralelas', 'تلتقي في نقطة واحدة، أو كلها متوازية', 'concorrenti in un punto, o tutte parallele', 'נפגשים בנקודה אחת, או כולם מקבילים'),
'all equal': ('toutes égales', 'todas iguales', 'كلها متساوية', 'tutte uguali', 'כולם שווים'),
'all perpendicular': ('toutes perpendiculaires', 'todas perpendiculares', 'كلها متعامدة', 'tutte perpendicolari', 'כולם מאונכים'),
'with no moment about any point only if equal': ('sans moment par rapport à un point seulement si elles sont égales', 'sin momento respecto a ningún punto solo si son iguales', 'بلا عزم حول أي نقطة فقط إذا كانت متساوية', 'senza momento rispetto a un punto solo se uguali', 'ללא מומנט סביב שום נקודה רק אם הם שווים'),
'If two lines cross, the third must pass through that point too, or it would make a moment there.': (
 'Si deux lignes se croisent, la troisième doit aussi passer par ce point, sinon elle y créerait un moment.',
 'Si dos líneas se cruzan, la tercera también debe pasar por ese punto, o crearía un momento allí.',
 'إذا تقاطع خطان، فيجب أن يمر الثالث بتلك النقطة أيضًا، وإلا أحدث عزمًا عندها.',
 'Se due rette si incrociano, anche la terza deve passare per quel punto, altrimenti vi creerebbe un momento.',
 'אם שני קווים נחתכים, השלישי חייב לעבור גם הוא דרך אותה נקודה, אחרת ייצור שם מומנט.'),
'2D rigid-body equations': ('Équations du solide en 2D', 'Ecuaciones del cuerpo rígido en 2D', 'معادلات الجسم الجاسئ في 2D', 'Equazioni del corpo rigido in 2D', 'משוואות גוף קשיח ב-2D'),
'Roller reaction': ('Réaction d’un appui à rouleau', 'Reacción de un rodillo', 'رد فعل المسند الأسطواني', 'Reazione di un carrello', 'ריאקציה של גלגלת'),
'One force, perpendicular to the surface': ('Une force, perpendiculaire à la surface', 'Una fuerza, perpendicular a la superficie', 'قوة واحدة، عمودية على السطح', 'Una forza, perpendicolare alla superficie', 'כוח אחד, ניצב למשטח'),
'Pin reaction': ('Réaction d’une articulation', 'Reacción de un pasador', 'رد فعل المفصل', 'Reazione di una cerniera', 'ריאקציה של פין'),
'Two force components; free to rotate': ('Deux composantes de force ; rotation libre', 'Dos componentes de fuerza; giro libre', 'مركّبتا قوة؛ حرّ الدوران', 'Due componenti di forza; rotazione libera', 'שני רכיבי כוח; חופשי להסתובב'),
'Fixed support (2D)': ('Encastrement (2D)', 'Empotramiento (2D)', 'المسند المثبّت (2D)', 'Incastro (2D)', 'ריתום (2D)'),
'Two force components and a couple': ('Deux composantes de force et un couple', 'Dos componentes de fuerza y un par', 'مركّبتا قوة ومزدوجة', 'Due componenti di forza e una coppia', 'שני רכיבי כוח וזוג כוחות'),
'Cable or link': ('Câble ou biellette', 'Cable o eslabón', 'كابل أو وصلة', 'Cavo o biella', 'כבל או חוליה'),
'One force along the cable or link': ('Une force le long du câble ou de la biellette', 'Una fuerza a lo largo del cable o del eslabón', 'قوة واحدة على امتداد الكابل أو الوصلة', 'Una forza lungo il cavo o la biella', 'כוח אחד לאורך הכבל או החוליה'),
'Smooth surface contact': ('Contact avec une surface lisse', 'Contacto con una superficie lisa', 'التلامس مع سطح أملس', 'Contatto con una superficie liscia', 'מגע עם משטח חלק'),
'Weight on a free-body diagram': ('Le poids dans un diagramme du corps libre', 'El peso en un diagrama de cuerpo libre', 'الوزن في مخطط الجسم الحر', 'Il peso in un diagramma di corpo libero', 'משקל בתרשים גוף חופשי'),
'One force at the center of gravity': ('Une force au centre de gravité', 'Una fuerza en el centro de gravedad', 'قوة واحدة عند مركز الثقل', 'Una forza nel baricentro', 'כוח אחד במרכז הכובד'),
'Two-force member: force direction': ('Barre à deux forces : direction de la force', 'Elemento de dos fuerzas: dirección de la fuerza', 'العضو ثنائي القوة: اتجاه القوة', 'Asta a due forze: direzione della forza', 'איבר דו-כוחי: כיוון הכוח'),
'Forces equal, opposite and along the line between the two points': (
 'Forces égales, opposées et selon la droite entre les deux points', 'Fuerzas iguales, opuestas y a lo largo de la recta entre los dos puntos', 'قوتان متساويتان ومتعاكستان وعلى امتداد الخط بين النقطتين', 'Forze uguali, opposte e lungo la retta tra i due punti', 'כוחות שווים, מנוגדים ולאורך הקו שבין שתי הנקודות'),
'Three-force member': ('Barre à trois forces', 'Elemento de tres fuerzas', 'العضو ثلاثي القوى', 'Asta a tre forze', 'איבר תלת-כוחי'),
'The three forces meet at a point or are parallel': ('Les trois forces concourent en un point ou sont parallèles', 'Las tres fuerzas concurren en un punto o son paralelas', 'تلتقي القوى الثلاث في نقطة أو تكون متوازية', 'Le tre forze concorrono in un punto o sono parallele', 'שלושת הכוחות נפגשים בנקודה או מקבילים'),
'Simple beam reaction': ('Réaction d’une poutre simple', 'Reacción de una viga simple', 'رد فعل العتبة البسيطة', 'Reazione di una trave semplice', 'ריאקציה של קורה פשוטה'),
'Moment-point choice': ('Choix du point de moment', 'Elección del punto de momentos', 'اختيار نقطة العزوم', 'Scelta del polo dei momenti', 'בחירת נקודת המומנט'),
'Where the most unknowns meet': ('Là où se rencontrent le plus d’inconnues', 'Donde se juntan más incógnitas', 'حيث تلتقي أكثر المجاهيل', 'Dove si incontrano più incognite', 'היכן שנפגשים הכי הרבה נעלמים'),
'Check equation': ('Équation de contrôle', 'Ecuación de comprobación', 'معادلة التحقق', 'Equazione di verifica', 'משוואת בדיקה'),
'A moment sum about a second point must be zero': ('Une somme des moments par rapport à un second point doit être nulle', 'Una suma de momentos respecto a un segundo punto debe ser cero', 'يجب أن يكون مجموع العزوم حول نقطة ثانية صفرًا', 'Una somma dei momenti rispetto a un secondo punto deve essere zero', 'סכום מומנטים סביב נקודה שנייה חייב להיות אפס'),
'Determinate (2D)': ('Isostatique (2D)', 'Determinado (2D)', 'محدد استاتيكيًّا (2D)', 'Isostatico (2D)', 'מסוים סטטית (2D)'),
'Three independent reactions, properly placed': ('Trois réactions indépendantes, bien placées', 'Tres reacciones independientes, bien colocadas', 'ثلاثة ردود أفعال مستقلة، موضوعة بشكل سليم', 'Tre reazioni indipendenti, ben disposte', 'שלוש ריאקציות בלתי תלויות, ממוקמות כראוי'),
'Negative reaction': ('Réaction négative', 'Reacción negativa', 'رد فعل سالب', 'Reazione negativa', 'ריאקציה שלילית'),
'It acts the other way from your drawing': ('Elle agit dans le sens inverse de votre dessin', 'Actúa al revés de tu dibujo', 'يؤثر عكس اتجاه رسمك', 'Agisce al contrario del tuo disegno', 'היא פועלת הפוך מהשרטוט שלכם'),
'Find the support forces and moments that keep a plank level.': (
 'Trouvez les forces d’appui et les moments qui gardent une planche horizontale.', 'Halla las fuerzas de apoyo y los momentos que mantienen nivelada una tabla.', 'أوجد قوى الإسناد والعزوم التي تُبقي لوحًا أفقيًّا.', 'Trova le forze dei vincoli e i momenti che tengono in piano un’asse.', 'מצאו את כוחות התמיכה והמומנטים ששומרים על קרש מאוזן.'),
'The free textbook chapter, with worked examples.': (
 'Le chapitre du manuel gratuit, avec des exemples corrigés.', 'El capítulo del libro gratuito, con ejemplos resueltos.', 'فصل الكتاب المجاني، مع أمثلة محلولة.', 'Il capitolo del libro gratuito, con esempi svolti.', 'הפרק בספר החינמי, עם דוגמאות פתורות.'),
}
