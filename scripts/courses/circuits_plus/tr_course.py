"""Circuits translation pass (Dec 20 2026; owner OK on the English, Dec 20 10:13 HST): course-level text (refresher line, Toolkit, how to study)."""
TR = {
'Need a refresher? Review {links} in the Circuits Toolkit.': (
 'Besoin d’un rappel ? Revoyez {links} dans la boîte à outils de Circuits.',
 '¿Necesitas un repaso? Revisa {links} en la caja de herramientas de Circuitos.',
 'تحتاج إلى مراجعة؟ راجع {links} في عُدّة الدوائر الكهربائية.',
 'Ti serve un ripasso? Rivedi {links} nella cassetta degli attrezzi di Circuiti.',
 'צריכים רענון? חזרו על {links} בארגז הכלים של מעגלים חשמליים.'),
'Circuits Toolkit': (
 'Boîte à outils de Circuits',
 'Caja de herramientas de Circuitos',
 'عُدّة الدوائر الكهربائية',
 'Cassetta degli attrezzi di Circuiti',
 'ארגז הכלים של מעגלים חשמליים'),
'Short refreshers on the units, algebra, complex numbers and calculus from Physics and Calculus that Circuits uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one links to the section to read.': (
 'De courts rappels sur les unités, l’algèbre, les nombres complexes et le calcul différentiel de Physique et d’Analyse dont Circuits se sert chaque semaine, avec des exemples résolus et des exercices que vous pouvez vérifier sur cette page. Ils complètent les manuels sans les remplacer : chacun renvoie à la section à lire.',
 'Repasos breves de las unidades, el álgebra, los números complejos y el cálculo de Física y Cálculo que Circuitos usa cada semana, con ejemplos resueltos y práctica que puedes comprobar en esta página. Complementan los libros de texto y no los sustituyen: cada uno enlaza con la sección que hay que leer.',
 'مراجعات قصيرة للوحدات والجبر والأعداد المركبة والتفاضل والتكامل من مقرري الفيزياء والتفاضل والتكامل، التي يستخدمها مقرر الدوائر كل أسبوع، مع أمثلة محلولة وتمارين يمكنك التحقق منها في هذه الصفحة. إنها تكمّل الكتب المقررة ولا تحل محلها: كل واحدة ترتبط بالقسم الذي يجب قراءته.',
 'Brevi ripassi su unità, algebra, numeri complessi e analisi di Fisica e Analisi che Circuiti usa ogni settimana, con esempi svolti ed esercizi che puoi verificare in questa pagina. Integrano i libri di testo senza sostituirli: ognuno rimanda alla sezione da leggere.',
 'רענונים קצרים על יחידות, אלגברה, מספרים מרוכבים וחשבון אינפיניטסימלי מפיזיקה ומחדו״א, שהקורס מעגלים חשמליים משתמש בהם בכל שבוע, עם דוגמאות פתורות ותרגול שאפשר לבדוק בעמוד הזה. הם משלימים את ספרי הלימוד ואינם מחליפים אותם: כל אחד מקשר לסעיף שצריך לקרוא.'),
'Every circuit problem can be worked with the same six steps. Use them in order, every time: they keep the analysis honest and catch most mistakes before they reach your answer.': (
 'Tout problème de circuit se traite avec les six mêmes étapes. Suivez-les dans l’ordre, à chaque fois : elles gardent l’analyse rigoureuse et repèrent la plupart des erreurs avant qu’elles n’atteignent votre réponse.',
 'Todo problema de circuitos se resuelve con los mismos seis pasos. Síguelos en orden, siempre: mantienen el análisis riguroso y detectan la mayoría de los errores antes de que lleguen a tu respuesta.',
 'يمكن حل كل مسألة دوائر بالخطوات الست نفسها. اتبعها بالترتيب في كل مرة: فهي تحافظ على دقة التحليل وتكشف معظم الأخطاء قبل أن تصل إلى إجابتك.',
 'Ogni problema di circuiti si risolve con gli stessi sei passi. Seguili in ordine, ogni volta: mantengono l’analisi rigorosa e intercettano la maggior parte degli errori prima che arrivino alla tua risposta.',
 'כל בעיה במעגלים אפשר לפתור באותם שישה שלבים. עברו עליהם לפי הסדר, בכל פעם: הם שומרים על ניתוח מדויק ותופסים את רוב הטעויות לפני שהן מגיעות לתשובה שלכם.'),
'Read and redraw: say what the problem asks in your own words, then redraw the circuit neatly, label every element, and mark the nodes, the reference (ground) node and the polarity of every source.': (
 'Lire et redessiner : dites avec vos propres mots ce que demande le problème, puis redessinez proprement le circuit, nommez chaque élément et repérez les nœuds, le nœud de référence (masse) et la polarité de chaque source.',
 'Leer y redibujar: di con tus propias palabras qué pide el problema, después redibuja el circuito con limpieza, etiqueta cada elemento y marca los nodos, el nodo de referencia (tierra) y la polaridad de cada fuente.',
 'اقرأ وأعد الرسم: صُغ بكلماتك ما تطلبه المسألة، ثم أعد رسم الدائرة بعناية، وسمِّ كل عنصر، وحدّد العقد والعقدة المرجعية (الأرضي) وقطبية كل مصدر.',
 'Leggi e ridisegna: di’ con parole tue che cosa chiede il problema, poi ridisegna il circuito con ordine, etichetta ogni elemento e segna i nodi, il nodo di riferimento (massa) e la polarità di ogni sorgente.',
 'קראו ושרטטו מחדש: נסחו במילים שלכם מה הבעיה שואלת, ואז שרטטו את המעגל מחדש בצורה מסודרת, תנו שם לכל רכיב וסמנו את הצמתים, את צומת הייחוס (הארקה) ואת הקוטביות של כל מקור.'),
'List what you know and what you want, each with its unit, and convert prefixes first (kΩ to Ω, mA to A, µF to F, mH to H).': (
 'Listez ce que vous savez et ce que vous cherchez, chacun avec son unité, et convertissez d’abord les préfixes (kΩ en Ω, mA en A, µF en F, mH en H).',
 'Anota lo que sabes y lo que buscas, cada cosa con su unidad, y convierte primero los prefijos (kΩ a Ω, mA a A, µF a F, mH a H).',
 'اكتب ما تعرفه وما تريده، كلًّا مع وحدته، وحوّل البادئات أولًا (kΩ إلى Ω، وmA إلى A، وµF إلى F، وmH إلى H).',
 'Elenca ciò che sai e ciò che cerchi, ognuno con la sua unità, e converti prima i prefissi (kΩ in Ω, mA in A, µF in F, mH in H).',
 'רשמו מה ידוע לכם ומה אתם מחפשים, כל אחד עם היחידה שלו, והמירו קודם את התחיליות (kΩ ל־Ω, mA ל־A, µF ל־F, mH ל־H).'),
'Choose the method: Ohm’s law and dividers for a single loop or pair of nodes; node voltages when there are few nodes; mesh currents when there are few loops; Thévenin or superposition to simplify; differential equations for a switch event; phasors for a steady sine wave.': (
 'Choisissez la méthode : loi d’Ohm et diviseurs pour une seule maille ou une seule paire de nœuds ; potentiels de nœuds quand il y a peu de nœuds ; courants de maille quand il y a peu de mailles ; Thévenin ou superposition pour simplifier ; équations différentielles pour une commutation ; phaseurs pour un régime sinusoïdal établi.',
 'Elige el método: ley de Ohm y divisores para una sola malla o un par de nodos; tensiones de nodo cuando hay pocos nodos; corrientes de malla cuando hay pocas mallas; Thévenin o superposición para simplificar; ecuaciones diferenciales para una conmutación; fasores para una onda senoidal en régimen permanente.',
 'اختر الطريقة: قانون أوم والمجزّئات لعروة واحدة أو زوج واحد من العقد؛ وجهود العقد عندما تكون العقد قليلة؛ وتيارات العروات عندما تكون العروات قليلة؛ وثيفينين أو التراكب للتبسيط؛ والمعادلات التفاضلية لحدث تبديل؛ والمتجهات الطورية لموجة جيبية مستقرة.',
 'Scegli il metodo: legge di Ohm e partitori per una sola maglia o una coppia di nodi; tensioni di nodo quando i nodi sono pochi; correnti di maglia quando le maglie sono poche; Thévenin o sovrapposizione per semplificare; equazioni differenziali per una commutazione; fasori per un’onda sinusoidale a regime.',
 'בחרו את השיטה: חוק אוהם ומחלקים ללולאה אחת או לזוג צמתים אחד; מתחי צמתים כשיש מעט צמתים; זרמי לולאות כשיש מעט לולאות; תבנין או סופרפוזיציה כדי לפשט; משוואות דיפרנציאליות לאירוע מיתוג; פאזורים לגל סינוס במצב יציב.'),
'Label the unknowns with directions and polarities (the passive sign convention), and write one equation for each unknown: KCL at nodes, KVL around meshes.': (
 'Nommez les inconnues avec leurs sens et leurs polarités (convention récepteur), et écrivez une équation par inconnue : loi des nœuds aux nœuds, loi des mailles le long des mailles.',
 'Etiqueta las incógnitas con sentidos y polaridades (convención pasiva de signos) y escribe una ecuación por incógnita: LCK en los nodos, LTK en las mallas.',
 'سمِّ المجاهيل مع اتجاهاتها وقطبياتها (اصطلاح الإشارة السلبي)، واكتب معادلة لكل مجهول: قانون التيار عند العقد وقانون الجهد حول العروات.',
 'Etichetta le incognite con versi e polarità (convenzione degli utilizzatori) e scrivi un’equazione per ogni incognita: LKC ai nodi, LKT lungo le maglie.',
 'סמנו את הנעלמים עם כיוונים וקוטביות (מוסכמת הסימן הפסיבית), וכתבו משוואה אחת לכל נעלם: חוק הזרמים בצמתים, חוק המתחים סביב הלולאות.'),
'Solve with symbols first where you can, then put in numbers with their units, keeping one or two extra digits until the end.': (
 'Résolvez d’abord avec les symboles quand c’est possible, puis remplacez par les nombres avec leurs unités, en gardant un ou deux chiffres de plus jusqu’à la fin.',
 'Resuelve primero con símbolos cuando puedas; después pon los números con sus unidades, conservando una o dos cifras de más hasta el final.',
 'حُلّ بالرموز أولًا حيثما أمكن، ثم عوّض بالأرقام مع وحداتها، محتفظًا برقم أو رقمين إضافيين حتى النهاية.',
 'Risolvi prima con i simboli quando puoi, poi inserisci i numeri con le loro unità, tenendo una o due cifre in più fino alla fine.',
 'פתרו קודם עם סמלים כשאפשר, ואז הציבו מספרים עם היחידות שלהם, ושמרו ספרה או שתיים נוספות עד הסוף.'),
'Check: does the answer have the right units, size and sign? Test it a second way: the powers of all elements must add to zero, the currents into every node must add to zero, and a limiting case (a capacitor open at DC, an inductor shorted at DC, t → ∞) must give the answer you expect.': (
 'Vérifiez : la réponse a-t-elle la bonne unité, le bon ordre de grandeur et le bon signe ? Testez-la d’une deuxième façon : les puissances de tous les éléments doivent avoir une somme nulle, les courants entrant dans chaque nœud aussi, et un cas limite (condensateur ouvert en continu, bobine court-circuitée en continu, t → ∞) doit donner la réponse attendue.',
 'Comprueba: ¿tiene la respuesta las unidades, el tamaño y el signo correctos? Pruébala de una segunda forma: las potencias de todos los elementos deben sumar cero, las corrientes que entran en cada nodo también, y un caso límite (un condensador abierto en continua, una bobina en cortocircuito en continua, t → ∞) debe dar la respuesta que esperas.',
 'تحقّق: هل للإجابة الوحدة والحجم والإشارة الصحيحة؟ اختبرها بطريقة ثانية: يجب أن يكون مجموع قدرات كل العناصر صفرًا، وكذلك مجموع التيارات الداخلة إلى كل عقدة، ويجب أن تعطي حالة حدية (مكثف مفتوح في التيار المستمر، وملف مقصور في التيار المستمر، وt → ∞) الإجابة التي تتوقعها.',
 'Controlla: la risposta ha unità, ordine di grandezza e segno giusti? Verificala in un secondo modo: le potenze di tutti gli elementi devono sommarsi a zero, così come le correnti entranti in ogni nodo, e un caso limite (condensatore aperto in continua, induttore in cortocircuito in continua, t → ∞) deve dare la risposta che ti aspetti.',
 'בדקו: האם לתשובה יש את היחידות, הגודל והסימן הנכונים? בדקו אותה בדרך שנייה: סכום ההספקים של כל הרכיבים חייב להיות אפס, וכך גם סכום הזרמים הנכנסים לכל צומת, ומקרה גבולי (קבל פתוח בזרם ישר, סליל מקוצר בזרם ישר, t → ∞) חייב לתת את התשובה שאתם מצפים לה.'),
'Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. If a unit prefix, a determinant or a complex number feels rusty, open the Circuits Toolkit.': (
 'Chaque unité ajoute sa propre feuille de route pour son type de problème, un rappel « L’algèbre dont vous avez besoin » et un exemple « À vous » avec un indice. Si un préfixe d’unité, un déterminant ou un nombre complexe vous semble rouillé, ouvrez la boîte à outils de Circuits.',
 'Cada unidad añade su propia hoja de ruta para su tipo de problema, un repaso «El álgebra que necesitas» y un ejemplo «Tu turno» con una pista. Si un prefijo de unidad, un determinante o un número complejo se te ha oxidado, abre la caja de herramientas de Circuitos.',
 'تضيف كل وحدة خريطة طريق خاصة بنوع مسائلها، ومراجعة «الجبر الذي تحتاجه»، ومثال «جرّب بنفسك» مع تلميح. وإذا بدت لك بادئة وحدة أو محدِّدة أو عدد مركّب غير مألوفة، فافتح عُدّة الدوائر الكهربائية.',
 'Ogni unità aggiunge il proprio percorso per il suo tipo di problema, un ripasso «L’algebra che ti serve» e un esempio «Prova tu» con un suggerimento. Se un prefisso, un determinante o un numero complesso ti sembra arrugginito, apri la cassetta degli attrezzi di Circuiti.',
 'כל יחידה מוסיפה מפת דרכים משלה לסוג הבעיות שלה, רענון ״האלגברה שתצטרכו״ ודוגמה ״נסו בעצמכם״ עם רמז. אם תחילית של יחידה, דטרמיננטה או מספר מרוכב נראים לכם חלודים, פתחו את ארגז הכלים של מעגלים חשמליים.'),
}
