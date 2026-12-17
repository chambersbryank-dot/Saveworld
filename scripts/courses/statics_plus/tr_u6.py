"""Statics translation pass (Dec 17 2026): Unit 6. English -> (fr, es, ar, it, he).
Terms as the unit titles on the fr, es, ar, it, he pages: treillis / armaduras / الجملونات / travature reticolari / מסבכים."""
TR = {
'Trusses: Method of Joints and Method of Sections': (
 'Treillis : méthode des nœuds et méthode des sections', 'Armaduras: método de los nodos y método de las secciones', 'الجملونات: طريقة العقد وطريقة المقاطع', 'Travature reticolari: metodo dei nodi e metodo delle sezioni', 'מסבכים: שיטת הצמתים ושיטת החתכים'),
'Find the support reactions from the whole truss first (ΣM about one support, then ΣF).': (
 'Trouvez d’abord les réactions d’appui à partir du treillis entier (ΣM autour d’un appui, puis ΣF).',
 'Halla primero las reacciones de apoyo con la armadura completa (ΣM respecto a un apoyo, luego ΣF).',
 'أوجد ردود أفعال المساند أولًا من الجملون كله (ΣM حول أحد المساند، ثم ΣF).',
 'Trova prima le reazioni vincolari dall’intera travatura (ΣM rispetto a un vincolo, poi ΣF).',
 'מצאו קודם את ריאקציות הסמכים מהמסבך כולו (ΣM סביב סמך אחד, ואז ΣF).'),
'Spot zero-force members: at an unloaded joint with two non-collinear members, both are zero; with two collinear members and a third, the third is zero.': (
 'Repérez les barres à effort nul : à un nœud non chargé avec deux barres non colinéaires, les deux sont nulles ; avec deux barres colinéaires et une troisième, la troisième est nulle.',
 'Detecta los elementos de fuerza nula: en un nodo sin carga con dos elementos no colineales, ambos son nulos; con dos colineales y un tercero, el tercero es nulo.',
 'حدّد الأعضاء صفرية القوة: عند عقدة غير محمّلة بعضوين غير متسامتين، يكون كلاهما صفرًا؛ ومع عضوين متسامتين وثالث، يكون الثالث صفرًا.',
 'Individua le aste scariche: in un nodo non caricato con due aste non allineate, entrambe sono nulle; con due aste allineate e una terza, la terza è nulla.',
 'זהו איברי אפס: בצומת לא עמוס עם שני איברים שאינם על קו אחד, שניהם אפס; עם שני איברים על קו אחד ושלישי, השלישי אפס.'),
'Method of joints: start at a joint with at most two unknown members, assume every member in tension (pulling away from the joint), and write ΣF_x = 0, ΣF_y = 0.': (
 'Méthode des nœuds : commencez par un nœud avec au plus deux barres inconnues, supposez toutes les barres en traction (tirant en s’éloignant du nœud) et écrivez ΣF_x = 0, ΣF_y = 0.',
 'Método de los nodos: empieza en un nodo con como mucho dos elementos desconocidos, supón todos los elementos a tracción (tirando hacia fuera del nodo) y escribe ΣF_x = 0, ΣF_y = 0.',
 'طريقة العقد: ابدأ بعقدة فيها عضوان مجهولان على الأكثر، وافترض أن كل عضو في حالة شد (يسحب بعيدًا عن العقدة)، واكتب ΣF_x = 0 وΣF_y = 0.',
 'Metodo dei nodi: parti da un nodo con al massimo due aste incognite, supponi tutte le aste tese (che tirano lontano dal nodo) e scrivi ΣF_x = 0, ΣF_y = 0.',
 'שיטת הצמתים: התחילו בצומת עם לכל היותר שני איברים לא ידועים, הניחו שכל איבר במתיחה (מושך הרחק מהצומת), וכתבו ΣF_x = 0, ‏ΣF_y = 0.'),
'Method of sections: to find one member deep in the truss, cut through at most three members and take moments about the point where the other two meet.': (
 'Méthode des sections : pour trouver une barre au cœur du treillis, coupez au plus trois barres et prenez les moments par rapport au point où les deux autres se rencontrent.',
 'Método de las secciones: para hallar un elemento en el interior de la armadura, corta como mucho tres elementos y toma momentos respecto al punto donde se juntan los otros dos.',
 'طريقة المقاطع: لإيجاد عضو في عمق الجملون، اقطع ثلاثة أعضاء على الأكثر وخذ العزوم حول النقطة التي يلتقي عندها العضوان الآخران.',
 'Metodo delle sezioni: per trovare un’asta all’interno della travatura, taglia al massimo tre aste e prendi i momenti rispetto al punto in cui si incontrano le altre due.',
 'שיטת החתכים: כדי למצוא איבר עמוק במסבך, חתכו לכל היותר שלושה איברים וקחו מומנטים סביב הנקודה שבה נפגשים שני האחרים.'),
'Check: a positive answer is tension (T), negative is compression (C), and the last joint must balance with the forces already found.': (
 'Vérifiez : une réponse positive est une traction (T), négative une compression (C), et le dernier nœud doit s’équilibrer avec les forces déjà trouvées.',
 'Comprueba: una respuesta positiva es tracción (T), negativa es compresión (C), y el último nodo debe equilibrarse con las fuerzas ya halladas.',
 'تحقّق: الإجابة الموجبة شد (T)، والسالبة ضغط (C)، ويجب أن تتزن العقدة الأخيرة بالقوى التي وُجدت.',
 'Verifica: una risposta positiva è trazione (T), negativa è compressione (C), e l’ultimo nodo deve bilanciarsi con le forze già trovate.',
 'בדקו: תשובה חיובית היא מתיחה (T), שלילית היא לחיצה (C), והצומת האחרון חייב להתאזן בכוחות שכבר נמצאו.'),
'A triangular truss ABC spans 8 m (A pin, B roller) with apex C 3 m above the midpoint. 12 kN hangs at C. Find the member forces.': (
 'Un treillis triangulaire ABC a une portée de 8 m (articulation en A, rouleau en B) avec un sommet C à 3 m au-dessus du milieu. 12 kN sont suspendus en C. Trouvez les efforts dans les barres.',
 'Una armadura triangular ABC tiene una luz de 8 m (pasador en A, rodillo en B) con el vértice C 3 m por encima del punto medio. En C cuelgan 12 kN. Halla las fuerzas en los elementos.',
 'جملون مثلثي ABC بحر 8 m (مفصل عند A ومسند أسطواني عند B) ورأسه C على ارتفاع 3 m فوق المنتصف. يتدلّى 12 kN عند C. أوجد قوى الأعضاء.',
 'Una travatura triangolare ABC ha una luce di 8 m (cerniera in A, carrello in B) con il vertice C 3 m sopra il punto medio. In C sono appesi 12 kN. Trova gli sforzi nelle aste.',
 'מסבך משולש ABC בטווח 8 m ‏(פין ב-A, גלגלת ב-B) עם קודקוד C בגובה 3 m מעל האמצע. ב-C תלויים 12 kN. מצאו את הכוחות באיברים.'),
'R_A = R_B = 6 kN (symmetry)': ('R_A = R_B = 6 kN (symétrie)', 'R_A = R_B = 6 kN (simetría)', 'R_A = R_B = 6 kN (التماثل)', 'R_A = R_B = 6 kN (simmetria)', 'R_A = R_B = 6 kN (סימטריה)'),
'Members AC and BC are 5 m long (3–4–5 triangle)': (
 'Les barres AC et BC mesurent 5 m (triangle 3–4–5)', 'Los elementos AC y BC miden 5 m (triángulo 3–4–5)', 'طول كلٍّ من العضوين AC وBC يساوي 5 m (مثلث 3–4–5)', 'Le aste AC e BC sono lunghe 5 m (triangolo 3–4–5)', 'האיברים AC ו-BC באורך 5 m ‏(משולש 3–4–5)'),
'Joint A: F_AC (3/5) + 6 = 0;  F_AB + F_AC (4/5) = 0': (
 'Nœud A : F_AC (3/5) + 6 = 0 ;  F_AB + F_AC (4/5) = 0', 'Nodo A: F_AC (3/5) + 6 = 0;  F_AB + F_AC (4/5) = 0', 'العقدة A: ‏F_AC (3/5) + 6 = 0؛  F_AB + F_AC (4/5) = 0', 'Nodo A: F_AC (3/5) + 6 = 0;  F_AB + F_AC (4/5) = 0', 'צומת A: ‏F_AC (3/5) + 6 = 0;  F_AB + F_AC (4/5) = 0'),
'At joint A, only AC has a vertical part, so it must balance the 6 kN reaction.': (
 'Au nœud A, seule AC a une partie verticale, elle doit donc équilibrer la réaction de 6 kN.', 'En el nodo A, solo AC tiene parte vertical, así que debe equilibrar la reacción de 6 kN.', 'عند العقدة A، للعضو AC وحده جزء رأسي، لذا يجب أن يوازن رد الفعل 6 kN.', 'Nel nodo A solo AC ha una parte verticale, quindi deve bilanciare la reazione di 6 kN.', 'בצומת A רק ל-AC יש חלק אנכי, ולכן הוא חייב לאזן את הריאקציה של 6 kN.'),
'F_AC × 3/5 = −6, so F_AC = −10 kN: 10 kN compression': (
 'F_AC × 3/5 = −6, donc F_AC = −10 kN : 10 kN de compression', 'F_AC × 3/5 = −6, así que F_AC = −10 kN: 10 kN de compresión', 'F_AC × 3/5 = −6، إذن F_AC = −10 kN: ضغط مقداره 10 kN', 'F_AC × 3/5 = −6, quindi F_AC = −10 kN: 10 kN di compressione', 'F_AC × 3/5 = −6, ולכן F_AC = −10 kN: לחיצה של 10 kN'),
'F_AB = −(−10)(4/5) = 8 kN: tension': ('F_AB = −(−10)(4/5) = 8 kN : traction', 'F_AB = −(−10)(4/5) = 8 kN: tracción', 'F_AB = −(−10)(4/5) = 8 kN: شد', 'F_AB = −(−10)(4/5) = 8 kN: trazione', 'F_AB = −(−10)(4/5) = 8 kN: מתיחה'),
'By symmetry F_BC = 10 kN (C); check at C: 2 × 10 × 3/5 = 12 kN': (
 'Par symétrie F_BC = 10 kN (C) ; vérification en C : 2 × 10 × 3/5 = 12 kN', 'Por simetría F_BC = 10 kN (C); comprobación en C: 2 × 10 × 3/5 = 12 kN', 'بالتماثل F_BC = 10 kN (C)؛ والتحقق عند C: ‏2 × 10 × 3/5 = 12 kN', 'Per simmetria F_BC = 10 kN (C); verifica in C: 2 × 10 × 3/5 = 12 kN', 'מסימטריה F_BC = 10 kN ‏(C); בדיקה ב-C: ‏2 × 10 × 3/5 = 12 kN'),
'AC and BC: 10 kN compression; AB: 8 kN tension': (
 'AC et BC : 10 kN de compression ; AB : 8 kN de traction', 'AC y BC: 10 kN de compresión; AB: 8 kN de tracción', 'AC وBC: ضغط 10 kN؛ AB: شد 8 kN', 'AC e BC: 10 kN di compressione; AB: 8 kN di trazione', 'AC ו-BC: לחיצה של 10 kN; ‏AB: מתיחה של 8 kN'),
'Start at a support joint: the reaction and two members meet there.': (
 'Commencez par un nœud d’appui : la réaction et deux barres s’y rencontrent.', 'Empieza en un nodo de apoyo: allí se juntan la reacción y dos elementos.', 'ابدأ بعقدة مسند: يلتقي عندها رد الفعل وعضوان.', 'Parti da un nodo di vincolo: lì si incontrano la reazione e due aste.', 'התחילו בצומת סמך: שם נפגשים הריאקציה ושני איברים.'),
'Compare m + r with 2j.': ('Comparez m + r avec 2j.', 'Compara m + r con 2j.', 'قارن m + r بـ 2j.', 'Confronta m + r con 2j.', 'השוו את m + r ל-2j.'),
'What happens to a slender compression member that has no bracing?': (
 'Qu’arrive-t-il à une barre comprimée élancée sans contreventement ?', '¿Qué le pasa a un elemento esbelto a compresión sin arriostramiento?', 'ماذا يحدث لعضو نحيف معرّض للضغط بلا تدعيم؟', 'Che cosa succede a un’asta snella compressa senza controventi?', 'מה קורה לאיבר דק בלחיצה שאין לו חיזוק?'),
'Divide the truss length by the station length.': ('Divisez la longueur du treillis par la longueur de la station.', 'Divide la longitud de la armadura entre la longitud de la estación.', 'اقسم طول الجملون على طول المحطة.', 'Dividi la lunghezza della travatura per la lunghezza della stazione.', 'חלקו את אורך המסבך באורך התחנה.'),
'In the Try it, the bottom chord AB carries…': ('Dans « À vous de jouer », la membrure inférieure AB porte…', 'En «Inténtalo», el cordón inferior AB soporta…', 'في «جرّبه بنفسك»، يحمل الوتر السفلي AB…', 'In «Prova tu», il corrente inferiore AB porta…', 'ב"נסו בעצמכם", הפס התחתון AB נושא…'),
'8 kN tension': ('8 kN de traction', '8 kN de tracción', 'شد 8 kN', '8 kN di trazione', 'מתיחה של 8 kN'),
'8 kN compression': ('8 kN de compression', '8 kN de compresión', 'ضغط 8 kN', '8 kN di compressione', 'לחיצה של 8 kN'),
'10 kN tension': ('10 kN de traction', '10 kN de tracción', 'شد 10 kN', '10 kN di trazione', 'מתיחה של 10 kN'),
'6 kN tension': ('6 kN de traction', '6 kN de tracción', 'شد 6 kN', '6 kN di trazione', 'מתיחה של 6 kN'),
'F_AB = 10 × 4/5 = 8 kN, pulling: tension': ('F_AB = 10 × 4/5 = 8 kN, qui tire : traction', 'F_AB = 10 × 4/5 = 8 kN, tirando: tracción', 'F_AB = 10 × 4/5 = 8 kN، يسحب: شد', 'F_AB = 10 × 4/5 = 8 kN, che tira: trazione', 'F_AB = 10 × 4/5 = 8 kN, מושך: מתיחה'),
'…and each sloping member carries…': ('…et chaque barre inclinée porte…', '…y cada elemento inclinado soporta…', '…وكل عضو مائل يحمل…', '…e ogni asta inclinata porta…', '…וכל איבר משופע נושא…'),
'10 kN compression': ('10 kN de compression', '10 kN de compresión', 'ضغط 10 kN', '10 kN di compressione', 'לחיצה של 10 kN'),
'6 kN compression': ('6 kN de compression', '6 kN de compresión', 'ضغط 6 kN', '6 kN di compressione', 'לחיצה של 6 kN'),
'12 kN compression': ('12 kN de compression', '12 kN de compresión', 'ضغط 12 kN', '12 kN di compressione', 'לחיצה של 12 kN'),
'In an ideal truss every member is a two-force member.': ('Dans un treillis idéal, chaque barre est une barre à deux forces.', 'En una armadura ideal todo elemento es de dos fuerzas.', 'في الجملون المثالي كل عضو ثنائي القوة.', 'In una travatura ideale ogni asta è un’asta a due forze.', 'במסבך אידאלי כל איבר הוא איבר דו-כוחי.'),
'Members are pinned at their ends and loaded only at the joints.': (
 'Les barres sont articulées à leurs extrémités et chargées seulement aux nœuds.', 'Los elementos están articulados en sus extremos y cargados solo en los nodos.', 'الأعضاء مربوطة بمفاصل عند أطرافها ومحمّلة عند العقد فقط.', 'Le aste sono incernierate alle estremità e caricate solo nei nodi.', 'האיברים מחוברים בפינים בקצותיהם ועמוסים רק בצמתים.'),
'A plane truss has 13 members, 8 joints and 3 reactions. It is…': (
 'Un treillis plan a 13 barres, 8 nœuds et 3 réactions. Il est…', 'Una armadura plana tiene 13 elementos, 8 nodos y 3 reacciones. Es…', 'جملون مستوٍ له 13 عضوًا و8 عقد و3 ردود أفعال. إنه…', 'Una travatura piana ha 13 aste, 8 nodi e 3 reazioni. È…', 'למסבך מישורי 13 איברים, 8 צמתים ו-3 ריאקציות. הוא…'),
'determinate if stable (m + r = 16 = 2j)': ('isostatique s’il est stable (m + r = 16 = 2j)', 'determinada si es estable (m + r = 16 = 2j)', 'محدد إن كان مستقرًّا (m + r = 16 = 2j)', 'isostatica se stabile (m + r = 16 = 2j)', 'מסוים אם הוא יציב (m + r = 16 = 2j)'),
'impossible to analyze': ('impossible à analyser', 'imposible de analizar', 'مستحيل التحليل', 'impossibile da analizzare', 'בלתי אפשרי לניתוח'),
'At an unloaded joint with only two members that are not in line, the members carry…': (
 'À un nœud non chargé avec seulement deux barres non alignées, les barres portent…', 'En un nodo sin carga con solo dos elementos no alineados, los elementos soportan…', 'عند عقدة غير محمّلة بعضوين فقط غير متسامتين، يحمل العضوان…', 'In un nodo non caricato con solo due aste non allineate, le aste portano…', 'בצומת לא עמוס עם שני איברים בלבד שאינם על קו אחד, האיברים נושאים…'),
'zero force': ('un effort nul', 'fuerza nula', 'قوة صفرية', 'sforzo nullo', 'כוח אפס'),
'equal tension': ('une traction égale', 'igual tracción', 'شدًّا متساويًا', 'uguale trazione', 'מתיחה שווה'),
'equal compression': ('une compression égale', 'igual compresión', 'ضغطًا متساويًا', 'uguale compressione', 'לחיצה שווה'),
'the full load': ('toute la charge', 'toda la carga', 'الحمل كاملًا', 'tutto il carico', 'את כל העומס'),
'Neither can balance the other’s sideways part, so both are zero.': (
 'Aucune ne peut équilibrer la partie latérale de l’autre, donc les deux sont nulles.', 'Ninguno puede equilibrar la parte lateral del otro, así que ambos son nulos.', 'لا يستطيع أي منهما موازنة الجزء الجانبي للآخر، لذا كلاهما صفر.', 'Nessuna può bilanciare la parte laterale dell’altra, quindi entrambe sono nulle.', 'אף אחד אינו יכול לאזן את החלק הצידי של השני, ולכן שניהם אפס.'),
'At an unloaded joint where two members are in line and a third joins at an angle, the third member carries…': (
 'À un nœud non chargé où deux barres sont alignées et une troisième arrive en biais, la troisième porte…', 'En un nodo sin carga donde dos elementos están alineados y un tercero llega en ángulo, el tercero soporta…', 'عند عقدة غير محمّلة فيها عضوان متسامتان وثالث يتصل بزاوية، يحمل العضو الثالث…', 'In un nodo non caricato dove due aste sono allineate e una terza arriva inclinata, la terza porta…', 'בצומת לא עמוס שבו שני איברים על קו אחד ושלישי מתחבר בזווית, האיבר השלישי נושא…'),
'the same as the others': ('autant que les autres', 'lo mismo que los otros', 'ما يحمله الآخران', 'quanto le altre', 'כמו האחרים'),
'twice the others': ('deux fois les autres', 'el doble que los otros', 'ضعف الآخرين', 'il doppio delle altre', 'פי שניים מהאחרים'),
'all the load': ('toute la charge', 'toda la carga', 'الحمل كله', 'tutto il carico', 'את כל העומס'),
'Across the line of the two, only the third has a component, so it must be zero.': (
 'Perpendiculairement à la ligne des deux, seule la troisième a une composante, elle doit donc être nulle.', 'En dirección transversal a la línea de los dos, solo el tercero tiene componente, así que debe ser nulo.', 'في الاتجاه العمودي على خط العضوين، للثالث وحده مركّبة، لذا يجب أن تكون صفرًا.', 'In direzione trasversale alla retta delle due, solo la terza ha una componente, quindi deve essere nulla.', 'בניצב לקו של השניים, רק לשלישי יש רכיב, ולכן הוא חייב להיות אפס.'),
'The method of sections is best when you need…': ('La méthode des sections est la meilleure quand il vous faut…', 'El método de las secciones es mejor cuando necesitas…', 'طريقة المقاطع هي الأفضل عندما تحتاج إلى…', 'Il metodo delle sezioni è il migliore quando ti serve…', 'שיטת החתכים עדיפה כשצריך…'),
'the force in one member near the middle of a large truss': ('l’effort dans une barre près du milieu d’un grand treillis', 'la fuerza en un elemento cerca del centro de una armadura grande', 'القوة في عضو قرب منتصف جملون كبير', 'lo sforzo in un’asta vicino al centro di una grande travatura', 'את הכוח באיבר אחד קרוב לאמצע מסבך גדול'),
'every member force': ('tous les efforts dans les barres', 'todas las fuerzas en los elementos', 'قوى كل الأعضاء', 'tutti gli sforzi nelle aste', 'את הכוחות בכל האיברים'),
'only the reactions': ('seulement les réactions', 'solo las reacciones', 'ردود الأفعال فقط', 'solo le reazioni', 'רק את הריאקציות'),
'the truss weight': ('le poids du treillis', 'el peso de la armadura', 'وزن الجملون', 'il peso della travatura', 'את משקל המסבך'),
'One cut and one moment equation can give the member directly.': ('Une coupe et une équation des moments peuvent donner la barre directement.', 'Un corte y una ecuación de momentos pueden dar el elemento directamente.', 'قطع واحد ومعادلة عزوم واحدة يمكن أن يعطيا العضو مباشرة.', 'Un taglio e un’equazione dei momenti possono dare l’asta direttamente.', 'חתך אחד ומשוואת מומנטים אחת יכולים לתת את האיבר ישירות.'),
'A section should cut no more than…': ('Une coupe ne doit pas traverser plus de…', 'Una sección no debe cortar más de…', 'يجب ألا يقطع المقطع أكثر من…', 'Una sezione non deve tagliare più di…', 'חתך לא צריך לחתוך יותר מ…'),
'three members with unknown forces': ('trois barres aux efforts inconnus', 'tres elementos con fuerzas desconocidas', 'ثلاثة أعضاء قواها مجهولة', 'tre aste con sforzi incogniti', 'שלושה איברים עם כוחות לא ידועים'),
'one member': ('une barre', 'un elemento', 'عضو واحد', 'un’asta', 'איבר אחד'),
'five members': ('cinq barres', 'cinco elementos', 'خمسة أعضاء', 'cinque aste', 'חמישה איברים'),
'two joints': ('deux nœuds', 'dos nodos', 'عقدتين', 'due nodi', 'שני צמתים'),
'A rigid section gives only three equations.': ('Une section rigide ne donne que trois équations.', 'Una sección rígida solo da tres ecuaciones.', 'المقطع الجاسئ يعطي ثلاث معادلات فقط.', 'Una sezione rigida dà solo tre equazioni.', 'חתך קשיח נותן רק שלוש משוואות.'),
'A positive member force (assumed tension) means the member is being stretched.': (
 'Un effort positif dans une barre (traction supposée) signifie que la barre est étirée.', 'Una fuerza positiva en un elemento (tracción supuesta) significa que el elemento se estira.', 'قوة العضو الموجبة (بافتراض الشد) تعني أن العضو يُشدّ.', 'Uno sforzo positivo in un’asta (trazione assunta) significa che l’asta viene allungata.', 'כוח חיובי באיבר (בהנחת מתיחה) פירושו שהאיבר נמתח.'),
'Tension pulls on the joints; compression pushes.': ('La traction tire sur les nœuds ; la compression pousse.', 'La tracción tira de los nodos; la compresión empuja.', 'الشد يسحب العقد؛ والضغط يدفعها.', 'La trazione tira i nodi; la compressione spinge.', 'מתיחה מושכת את הצמתים; לחיצה דוחפת.'),
'In a section, to find the bottom chord force, take moments about…': ('Dans une coupe, pour trouver l’effort de la membrure inférieure, prenez les moments par rapport à…', 'En una sección, para hallar la fuerza del cordón inferior, toma momentos respecto a…', 'في المقطع، لإيجاد قوة الوتر السفلي، خذ العزوم حول…', 'In una sezione, per trovare lo sforzo nel corrente inferiore, prendi i momenti rispetto a…', 'בחתך, כדי למצוא את הכוח בפס התחתון, קחו מומנטים סביב…'),
'the joint where the other two cut members meet': ('le nœud où se rencontrent les deux autres barres coupées', 'el nodo donde se juntan los otros dos elementos cortados', 'العقدة التي يلتقي عندها العضوان المقطوعان الآخران', 'il nodo in cui si incontrano le altre due aste tagliate', 'הצומת שבו נפגשים שני האיברים החתוכים האחרים'),
'a support': ('un appui', 'un apoyo', 'مسند', 'un vincolo', 'סמך'),
'the load': ('la charge', 'la carga', 'الحمل', 'il carico', 'העומס'),
'the middle of the cut chord': ('le milieu de la membrure coupée', 'el centro del cordón cortado', 'منتصف الوتر المقطوع', 'il centro del corrente tagliato', 'אמצע הפס החתוך'),
'The two other unknown forces pass through that joint and drop out.': ('Les deux autres forces inconnues passent par ce nœud et disparaissent.', 'Las otras dos fuerzas desconocidas pasan por ese nodo y desaparecen.', 'تمر القوتان المجهولتان الأخريان بتلك العقدة فتختفيان.', 'Le altre due forze incognite passano per quel nodo e spariscono.', 'שני הכוחות הלא ידועים האחרים עוברים דרך הצומת הזה ונעלמים.'),
'Triangles are the basic unit of a truss because…': ('Les triangles sont l’unité de base d’un treillis parce que…', 'Los triángulos son la unidad básica de una armadura porque…', 'المثلثات هي الوحدة الأساسية للجملون لأن…', 'I triangoli sono l’unità base di una travatura perché…', 'משולשים הם היחידה הבסיסית של מסבך משום ש…'),
'a triangle of pinned bars cannot change shape': ('un triangle de barres articulées ne peut pas changer de forme', 'un triángulo de barras articuladas no puede cambiar de forma', 'المثلث المكوّن من قضبان بمفاصل لا يمكن أن يغيّر شكله', 'un triangolo di aste incernierate non può cambiare forma', 'משולש של מוטות בפינים אינו יכול לשנות צורה'),
'they use the least steel': ('ils utilisent le moins d’acier', 'usan menos acero', 'تستهلك أقل قدر من الفولاذ', 'usano meno acciaio', 'הם משתמשים בהכי מעט פלדה'),
'they look good': ('ils sont jolis', 'se ven bien', 'تبدو جميلة', 'sono belli da vedere', 'הם נראים טוב'),
'they have no forces': ('ils n’ont pas d’efforts', 'no tienen fuerzas', 'لا قوى فيها', 'non hanno sforzi', 'אין בהם כוחות'),
'A pinned rectangle can fold into a parallelogram; a triangle stays rigid.': (
 'Un rectangle articulé peut se replier en parallélogramme ; un triangle reste rigide.', 'Un rectángulo articulado puede plegarse en un paralelogramo; un triángulo sigue rígido.', 'المستطيل ذو المفاصل يمكن أن ينطوي إلى متوازي أضلاع؛ أما المثلث فيبقى جاسئًا.', 'Un rettangolo incernierato può piegarsi in un parallelogramma; un triangolo resta rigido.', 'מלבן בפינים יכול להתקפל למקבילית; משולש נשאר קשיח.'),
'A member at 30° to horizontal carries 20 kN. Its vertical component is…': (
 'Une barre à 30° de l’horizontale porte 20 kN. Sa composante verticale vaut…', 'Un elemento a 30° de la horizontal soporta 20 kN. Su componente vertical es…', 'عضو بزاوية 30° مع الأفقي يحمل 20 kN. مركّبته الرأسية تساوي…', 'Un’asta a 30° dall’orizzontale porta 20 kN. La sua componente verticale è…', 'איבר בזווית 30° לאופק נושא 20 kN. הרכיב האנכי שלו הוא…'),
'Zero-force members can be removed from a real bridge with no effect.': (
 'On peut retirer les barres à effort nul d’un vrai pont sans aucun effet.', 'Los elementos de fuerza nula pueden quitarse de un puente real sin efecto alguno.', 'يمكن إزالة الأعضاء صفرية القوة من جسر حقيقي دون أي أثر.', 'Le aste scariche si possono togliere da un ponte reale senza alcun effetto.', 'אפשר להסיר איברי אפס מגשר אמיתי בלי שום השפעה.'),
'They brace compression members against buckling and carry load when the load moves.': (
 'Elles empêchent le flambement des barres comprimées et portent de la charge quand la charge se déplace.', 'Arriostran los elementos a compresión contra el pandeo y soportan carga cuando la carga se mueve.', 'إنها تدعم الأعضاء المضغوطة ضد الانبعاج وتحمل جزءًا من الحمل عندما يتحرك الحمل.', 'Controventano le aste compresse contro l’instabilità e portano carico quando il carico si sposta.', 'הם מחזקים איברים בלחיצה נגד קריסה ונושאים עומס כשהעומס זז.'),
'A simply supported truss under downward loads usually has its top chord in…': (
 'Un treillis simplement appuyé sous des charges vers le bas a généralement sa membrure supérieure en…', 'Una armadura simplemente apoyada con cargas hacia abajo suele tener su cordón superior a…', 'الجملون البسيط الارتكاز تحت أحمال إلى الأسفل يكون وتره العلوي عادةً في حالة…', 'Una travatura semplicemente appoggiata sotto carichi verso il basso ha di solito il corrente superiore in…', 'במסבך נתמך פשוט תחת עומסים כלפי מטה הפס העליון בדרך כלל ב…'),
'compression': ('compression', 'compresión', 'ضغط', 'compressione', 'לחיצה'),
'tension': ('traction', 'tracción', 'شد', 'trazione', 'מתיחה'),
'bending': ('flexion', 'flexión', 'انحناء', 'flessione', 'כפיפה'),
'Like the top of a bent beam, the top chord is squeezed.': ('Comme le haut d’une poutre fléchie, la membrure supérieure est comprimée.', 'Como la parte superior de una viga flexionada, el cordón superior se comprime.', 'مثل أعلى عتبة منحنية، ينضغط الوتر العلوي.', 'Come la parte alta di una trave inflessa, il corrente superiore è compresso.', 'כמו החלק העליון של קורה כפופה, הפס העליון נלחץ.'),
'NASA lists the ISS integrated truss as 94 m long. A 109 m station end to end is how much longer than its truss?': (
 'La NASA indique que la poutre intégrée de l’ISS mesure 94 m. De combien une station de 109 m de bout en bout est-elle plus longue que sa poutre ?',
 'La NASA da 94 m de longitud a la armadura integrada de la ISS. ¿Cuánto más larga que su armadura es una estación de 109 m de extremo a extremo?',
 'تذكر ناسا أن طول الجملون المتكامل لمحطة الفضاء الدولية 94 m. بكم تزيد محطة طولها 109 m من طرف إلى طرف على طول جملونها؟',
 'La NASA indica una lunghezza di 94 m per la travatura integrata della ISS. Di quanto una stazione lunga 109 m da un capo all’altro è più lunga della sua travatura?',
 'נאס״א מציינת שאורך המסבך המשולב של תחנת החלל הבינלאומית הוא 94 m. בכמה ארוכה תחנה של 109 m מקצה לקצה מהמסבך שלה?'),
'109 − 94 = 15 m (NASA figures quoted in the unit)': (
 '109 − 94 = 15 m (chiffres de la NASA cités dans l’unité)', '109 − 94 = 15 m (cifras de la NASA citadas en la unidad)', '109 − 94 = 15 m (أرقام ناسا المذكورة في الوحدة)', '109 − 94 = 15 m (dati NASA citati nell’unità)', '109 − 94 = 15 m (נתוני נאס״א המצוטטים ביחידה)'),
'For a space (3D) truss the determinacy count is…': ('Pour un treillis spatial (3D), le décompte d’isostaticité est…', 'Para una armadura espacial (3D) el conteo de determinación es…', 'لجملون فراغي (3D) يكون عدّ التحديد…', 'Per una travatura spaziale (3D) il conteggio di isostaticità è…', 'למסבך מרחבי (3D) ספירת המסוימות היא…'),
'Each 3D joint gives three equations.': ('Chaque nœud en 3D donne trois équations.', 'Cada nodo en 3D da tres ecuaciones.', 'كل عقدة في 3D تعطي ثلاث معادلات.', 'Ogni nodo in 3D dà tre equazioni.', 'כל צומת ב-3D נותן שלוש משוואות.'),
'Ideal truss assumptions': ('Hypothèses du treillis idéal', 'Hipótesis de la armadura ideal', 'فرضيات الجملون المثالي', 'Ipotesi della travatura ideale', 'הנחות המסבך האידאלי'),
'Pinned joints, loads only at joints, members weightless': ('Nœuds articulés, charges seulement aux nœuds, barres sans poids', 'Nodos articulados, cargas solo en los nodos, elementos sin peso', 'عقد بمفاصل، وأحمال عند العقد فقط، وأعضاء عديمة الوزن', 'Nodi incernierati, carichi solo nei nodi, aste senza peso', 'צמתים בפינים, עומסים רק בצמתים, איברים חסרי משקל'),
'Tension sign': ('Signe de la traction', 'Signo de la tracción', 'إشارة الشد', 'Segno della trazione', 'סימן המתיחה'),
'Assume tension; a negative answer is compression': ('Supposez la traction ; une réponse négative est une compression', 'Supón tracción; una respuesta negativa es compresión', 'افترض الشد؛ والإجابة السالبة ضغط', 'Supponi trazione; una risposta negativa è compressione', 'הניחו מתיחה; תשובה שלילית היא לחיצה'),
'Joint equations': ('Équations d’un nœud', 'Ecuaciones de un nodo', 'معادلات العقدة', 'Equazioni di un nodo', 'משוואות צומת'),
'Start a joint analysis': ('Commencer l’analyse des nœuds', 'Empezar el análisis de nodos', 'بدء تحليل العقد', 'Iniziare l’analisi dei nodi', 'התחלת ניתוח צמתים'),
'At a joint with no more than two unknown members': ('À un nœud avec au plus deux barres inconnues', 'En un nodo con no más de dos elementos desconocidos', 'عند عقدة فيها عضوان مجهولان على الأكثر', 'In un nodo con non più di due aste incognite', 'בצומת עם לא יותר משני איברים לא ידועים'),
'Zero-force rule 1': ('Règle des efforts nuls 1', 'Regla de fuerza nula 1', 'قاعدة القوة الصفرية 1', 'Regola delle aste scariche 1', 'כלל איבר אפס 1'),
'Two non-collinear members at an unloaded joint: both zero': ('Deux barres non colinéaires à un nœud non chargé : toutes deux nulles', 'Dos elementos no colineales en un nodo sin carga: ambos nulos', 'عضوان غير متسامتين عند عقدة غير محمّلة: كلاهما صفر', 'Due aste non allineate in un nodo non caricato: entrambe nulle', 'שני איברים שאינם על קו אחד בצומת לא עמוס: שניהם אפס'),
'Zero-force rule 2': ('Règle des efforts nuls 2', 'Regla de fuerza nula 2', 'قاعدة القوة الصفرية 2', 'Regola delle aste scariche 2', 'כלל איבר אפס 2'),
'Two collinear members plus one: the odd one is zero': ('Deux barres colinéaires plus une : celle qui diffère est nulle', 'Dos elementos colineales más uno: el distinto es nulo', 'عضوان متسامتان وثالث: الثالث المختلف صفر', 'Due aste allineate più una: quella diversa è nulla', 'שני איברים על קו אחד ועוד אחד: היוצא דופן הוא אפס'),
'Section limit': ('Limite d’une coupe', 'Límite de una sección', 'حدّ المقطع', 'Limite di una sezione', 'מגבלת החתך'),
'Cut at most three unknown members': ('Coupez au plus trois barres inconnues', 'Corta como mucho tres elementos desconocidos', 'اقطع ثلاثة أعضاء مجهولة على الأكثر', 'Taglia al massimo tre aste incognite', 'חתכו לכל היותר שלושה איברים לא ידועים'),
'Section moment point': ('Point de moment d’une coupe', 'Punto de momentos de una sección', 'نقطة العزوم في المقطع', 'Polo dei momenti di una sezione', 'נקודת המומנט בחתך'),
'Where two of the cut members meet': ('Là où se rencontrent deux des barres coupées', 'Donde se juntan dos de los elementos cortados', 'حيث يلتقي اثنان من الأعضاء المقطوعة', 'Dove si incontrano due delle aste tagliate', 'היכן שנפגשים שניים מהאיברים החתוכים'),
'Plane truss determinacy': ('Isostaticité d’un treillis plan', 'Determinación de una armadura plana', 'تحديد الجملون المستوي', 'Isostaticità di una travatura piana', 'מסוימות של מסבך מישורי'),
'Space truss determinacy': ('Isostaticité d’un treillis spatial', 'Determinación de una armadura espacial', 'تحديد الجملون الفراغي', 'Isostaticità di una travatura spaziale', 'מסוימות של מסבך מרחבי'),
'Simple truss': ('Treillis simple', 'Armadura simple', 'الجملون البسيط', 'Travatura semplice', 'מסבך פשוט'),
'Built by adding two members and one joint to a triangle': ('Construit en ajoutant deux barres et un nœud à un triangle', 'Construida añadiendo dos elementos y un nodo a un triángulo', 'يُبنى بإضافة عضوين وعقدة إلى مثلث', 'Costruita aggiungendo due aste e un nodo a un triangolo', 'נבנה על ידי הוספת שני איברים וצומת אחד למשולש'),
'Top and bottom chords': ('Membrures supérieure et inférieure', 'Cordones superior e inferior', 'الوتران العلوي والسفلي', 'Correnti superiore e inferiore', 'פסים עליון ותחתון'),
'Under gravity loads: top in compression, bottom in tension': ('Sous charges de gravité : le haut en compression, le bas en traction', 'Con cargas de gravedad: el superior a compresión, el inferior a tracción', 'تحت أحمال الجاذبية: العلوي في ضغط والسفلي في شد', 'Sotto carichi gravitazionali: il superiore compresso, l’inferiore teso', 'תחת עומסי כובד: העליון בלחיצה, התחתון במתיחה'),
'Buckling': ('Flambement', 'Pandeo', 'الانبعاج', 'Instabilità a carico di punta', 'קריסה'),
'Slender compression members can bow out sideways: bracing prevents it': (
 'Les barres comprimées élancées peuvent se courber latéralement : le contreventement l’empêche', 'Los elementos esbeltos a compresión pueden arquearse de lado: el arriostramiento lo impide', 'الأعضاء النحيفة المضغوطة قد تتقوّس جانبيًّا: والتدعيم يمنع ذلك', 'Le aste snelle compresse possono inflettersi lateralmente: i controventi lo impediscono', 'איברים דקים בלחיצה יכולים להתעקם הצידה: חיזוק מונע זאת'),
'3–4–5 triangle': ('Triangle 3–4–5', 'Triángulo 3–4–5', 'مثلث 3–4–5', 'Triangolo 3–4–5', 'משולש 3–4–5'),
'sin = 3/5, cos = 4/5: handy for truss geometry': ('sin = 3/5, cos = 4/5 : pratique pour la géométrie des treillis', 'sin = 3/5, cos = 4/5: útil para la geometría de armaduras', 'sin = 3/5 وcos = 4/5: مفيد لهندسة الجملونات', 'sin = 3/5, cos = 4/5: comodo per la geometria delle travature', 'sin = 3/5, ‏cos = 4/5: שימושי לגאומטריה של מסבכים'),
'Joint-by-joint worked examples with interactive diagrams.': ('Des exemples corrigés nœud par nœud avec des schémas interactifs.', 'Ejemplos resueltos nodo a nodo con diagramas interactivos.', 'أمثلة محلولة عقدةً عقدةً مع رسوم تفاعلية.', 'Esempi svolti nodo per nodo con diagrammi interattivi.', 'דוגמאות פתורות צומת אחר צומת עם תרשימים אינטראקטיביים.'),
'Cutting a truss to find one member force.': ('Couper un treillis pour trouver l’effort dans une barre.', 'Cortar una armadura para hallar la fuerza en un elemento.', 'قطع جملون لإيجاد قوة عضو واحد.', 'Tagliare una travatura per trovare lo sforzo in un’asta.', 'חיתוך מסבך כדי למצוא את הכוח באיבר אחד.'),
}
