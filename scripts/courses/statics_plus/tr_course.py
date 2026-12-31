"""Statics translation pass (Dec 17 2026): course-level text. English -> (fr, es, ar, it, he).
Terms follow the unit titles already on the fr, es, ar, it, he Statics pages and the Physics I toolkit panels."""
TR = {
'Need a refresher? Review {links} in the Statics Toolkit.': (
 'Besoin d’un rappel ? Révisez {links} dans la boîte à outils de Statique.',
 '¿Necesitas un repaso? Revisa {links} en la caja de herramientas de Estática.',
 'تحتاج إلى مراجعة؟ راجع {links} في عُدّة الاستاتيكا.',
 'Ti serve un ripasso? Rivedi {links} nella cassetta degli attrezzi di Statica.',
 'צריכים רענון? חזרו על {links} בארגז הכלים של סטטיקה.'),
'Statics Toolkit': (
 'Boîte à outils de Statique', 'Caja de herramientas de Estática', 'عُدّة الاستاتيكا', 'Cassetta degli attrezzi di Statica', 'ארגז הכלים של סטטיקה'),
'Short refreshers on the units, trigonometry, vectors, free-body diagrams and algebra from Physics I and Calculus that Statics uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one links to the section to read.': (
 'De courts rappels sur les unités, la trigonométrie, les vecteurs, les diagrammes du corps libre et l’algèbre de Physique I et d’Analyse que la Statique utilise chaque semaine, avec des exemples corrigés et des exercices vérifiables sur cette page. Ils complètent les manuels sans les remplacer : chacun renvoie à la section à lire.',
 'Repasos breves de las unidades, la trigonometría, los vectores, los diagramas de cuerpo libre y el álgebra de Física I y Cálculo que la Estática usa cada semana, con ejemplos resueltos y práctica que puedes comprobar en esta página. Complementan los libros de texto sin sustituirlos: cada uno enlaza con la sección que hay que leer.',
 'مراجعات قصيرة للوحدات وحساب المثلثات والمتجهات ومخططات الجسم الحر والجبر من الفيزياء 1 والتفاضل والتكامل، التي تستخدمها الاستاتيكا كل أسبوع، مع أمثلة محلولة وتمارين يمكنك التحقق منها في هذه الصفحة. وهي تكمل الكتب المدرسية ولا تحل محلها: كل منها يحيل إلى القسم الذي ينبغي قراءته.',
 'Brevi ripassi di unità di misura, trigonometria, vettori, diagrammi di corpo libero e algebra di Fisica I e di Analisi che la Statica usa ogni settimana, con esempi svolti ed esercizi che puoi verificare in questa pagina. Integrano i libri di testo senza sostituirli: ognuno rimanda alla sezione da leggere.',
 'רענונים קצרים ביחידות, בטריגונומטריה, בווקטורים, בתרשימי גוף חופשי ובאלגברה מפיזיקה 1 ומחשבון אינפיניטסימלי, שהסטטיקה משתמשת בהם בכל שבוע, עם דוגמאות פתורות ותרגול שאפשר לבדוק בדף הזה. הם משלימים את ספרי הלימוד ואינם מחליפים אותם: כל אחד מפנה לסעיף שיש לקרוא.'),
'Every statics problem can be worked with the same six steps. Use them in order, every time: they keep the mechanics honest and catch most mistakes before they reach your answer.': (
 'Chaque problème de statique se traite avec les mêmes six étapes. Suivez-les dans l’ordre, à chaque fois : elles gardent la mécanique rigoureuse et attrapent la plupart des erreurs avant qu’elles n’atteignent votre réponse.',
 'Todo problema de estática se puede resolver con los mismos seis pasos. Úsalos en orden, siempre: mantienen la mecánica en orden y atrapan la mayoría de los errores antes de que lleguen a tu respuesta.',
 'يمكن حل كل مسألة في الاستاتيكا بالخطوات الست نفسها. اتبعها بالترتيب في كل مرة: فهي تحفظ دقة الميكانيكا وتكشف معظم الأخطاء قبل أن تصل إلى إجابتك.',
 'Ogni problema di statica si risolve con gli stessi sei passi. Usali in ordine, ogni volta: mantengono la meccanica corretta e intercettano la maggior parte degli errori prima che arrivino alla risposta.',
 'כל בעיה בסטטיקה אפשר לפתור באותם שישה שלבים. השתמשו בהם לפי הסדר, בכל פעם: הם שומרים על מכניקה מדויקת ותופסים את רוב הטעויות לפני שהן מגיעות לתשובה.'),
'Read and sketch: say what the problem asks in your own words, then sketch the body or structure with its dimensions, supports and loads.': (
 'Lire et schématiser : reformulez la question avec vos mots, puis esquissez le corps ou la structure avec ses dimensions, ses appuis et ses charges.',
 'Lee y dibuja: di con tus palabras qué pide el problema y dibuja el cuerpo o la estructura con sus dimensiones, apoyos y cargas.',
 'اقرأ وارسم: صُغ المطلوب بكلماتك، ثم ارسم الجسم أو المنشأ بأبعاده ومساند ارتكازه وأحماله.',
 'Leggi e disegna: riformula la domanda con parole tue, poi disegna il corpo o la struttura con le sue dimensioni, i vincoli e i carichi.',
 'קראו ושרטטו: נסחו במילים שלכם מה נשאל, ואז שרטטו את הגוף או המבנה עם המידות, הסמכים והעומסים.'),
'List what you know and what you want, each with its unit, and convert first (kN to N, mm to m, kg to N of weight with W = mg).': (
 'Listez ce que vous savez et ce que vous cherchez, chacun avec son unité, et convertissez d’abord (kN en N, mm en m, kg en N de poids avec W = mg).',
 'Anota lo que sabes y lo que buscas, cada cosa con su unidad, y convierte primero (kN a N, mm a m, kg a N de peso con W = mg).',
 'اكتب ما تعرفه وما تريده، كلًّا بوحدته، وحوّل أولًا (kN إلى N، وmm إلى m، وkg إلى N من الوزن بالعلاقة W = mg).',
 'Elenca ciò che sai e ciò che cerchi, ognuno con la sua unità, e converti prima (kN in N, mm in m, kg in N di peso con W = mg).',
 'רשמו מה ידוע ומה מבוקש, כל אחד עם היחידה שלו, והמירו קודם (kN ל-N, ‏mm ל-m, ‏kg ל-N של משקל לפי W = mg).'),
'Isolate the body and draw its free-body diagram: every load, and at each support the reactions it can supply (a roller one force, a pin two, a fixed support two forces and a couple).': (
 'Isolez le corps et tracez son diagramme du corps libre : toutes les charges et, à chaque appui, les réactions qu’il peut fournir (un appui à rouleau une force, une articulation deux, un encastrement deux forces et un couple).',
 'Aísla el cuerpo y dibuja su diagrama de cuerpo libre: todas las cargas y, en cada apoyo, las reacciones que puede dar (un rodillo una fuerza, un pasador dos, un empotramiento dos fuerzas y un par).',
 'اعزل الجسم وارسم مخطط الجسم الحر له: كل الأحمال، وعند كل مسند ردود الأفعال التي يستطيع تقديمها (المسند الأسطواني قوة واحدة، والمفصل قوتين، والمسند المثبّت قوتين ومزدوجة).',
 'Isola il corpo e disegna il suo diagramma di corpo libero: tutti i carichi e, a ogni vincolo, le reazioni che può fornire (un carrello una forza, una cerniera due, un incastro due forze e una coppia).',
 'בודדו את הגוף ושרטטו את תרשים הגוף החופשי שלו: כל העומסים, ובכל סמך את הריאקציות שהוא יכול לספק (גלגלת כוח אחד, פין שניים, ריתום שני כוחות וזוג כוחות).'),
'Choose axes and a moment point: put the moment point where the most unknown forces act, so they drop out of the moment equation.': (
 'Choisissez les axes et un point de moment : placez-le là où agissent le plus de forces inconnues, pour qu’elles disparaissent de l’équation des moments.',
 'Elige los ejes y un punto de momentos: ponlo donde actúan más fuerzas desconocidas, para que desaparezcan de la ecuación de momentos.',
 'اختر المحاور ونقطة العزوم: ضعها حيث تؤثر أكثر القوى المجهولة، حتى تختفي من معادلة العزوم.',
 'Scegli gli assi e un polo per i momenti: mettilo dove agiscono più forze incognite, così spariscono dall’equazione dei momenti.',
 'בחרו צירים ונקודת מומנט: שימו אותה במקום שבו פועלים הכי הרבה כוחות לא ידועים, כך שהם ייעלמו ממשוואת המומנטים.'),
'Write ΣF_x = 0, ΣF_y = 0 and ΣM = 0 (six equations in 3D), solve with symbols first, then put in numbers with their units.': (
 'Écrivez ΣF_x = 0, ΣF_y = 0 et ΣM = 0 (six équations en 3D), résolvez d’abord avec les symboles, puis remplacez par les nombres avec leurs unités.',
 'Escribe ΣF_x = 0, ΣF_y = 0 y ΣM = 0 (seis ecuaciones en 3D), resuelve primero con símbolos y luego sustituye los números con sus unidades.',
 'اكتب ΣF_x = 0 وΣF_y = 0 وΣM = 0 (ست معادلات في 3D)، وحلّ بالرموز أولًا، ثم عوّض بالأعداد مع وحداتها.',
 'Scrivi ΣF_x = 0, ΣF_y = 0 e ΣM = 0 (sei equazioni in 3D), risolvi prima con i simboli, poi sostituisci i numeri con le loro unità.',
 'כתבו ΣF_x = 0, ‏ΣF_y = 0 ו-ΣM = 0 (שש משוואות ב-3D), פתרו קודם בסמלים, ואז הציבו מספרים עם היחידות שלהם.'),
'Check: a second moment equation about another point must also give zero, a negative answer means the force points the other way, and a two-force member carries its load along its own axis.': (
 'Vérifiez : une seconde équation des moments autour d’un autre point doit aussi donner zéro, une réponse négative signifie que la force est orientée dans l’autre sens, et une barre à deux forces transmet sa charge le long de son propre axe.',
 'Comprueba: una segunda ecuación de momentos respecto a otro punto también debe dar cero, una respuesta negativa significa que la fuerza apunta en sentido contrario, y un elemento de dos fuerzas lleva su carga a lo largo de su propio eje.',
 'تحقّق: معادلة عزوم ثانية حول نقطة أخرى يجب أن تعطي صفرًا أيضًا، والإجابة السالبة تعني أن القوة في الاتجاه المعاكس، والعضو ثنائي القوة يحمل حمله على امتداد محوره.',
 'Verifica: una seconda equazione dei momenti rispetto a un altro punto deve dare anch’essa zero, una risposta negativa significa che la forza è diretta al contrario, e un’asta a due forze porta il carico lungo il proprio asse.',
 'בדקו: משוואת מומנטים שנייה סביב נקודה אחרת חייבת לתת גם היא אפס, תשובה שלילית פירושה שהכוח מכוון לצד השני, ואיבר דו-כוחי נושא את העומס לאורך הציר שלו.'),
'Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. If a component, a vector or a determinant feels rusty, open the Statics Toolkit.': (
 'Chaque unité ajoute sa propre feuille de route pour son type de problème, un rappel « L’algèbre qu’il vous faut » et un exemple « À vous de jouer » avec un indice. Si une composante, un vecteur ou un déterminant vous semble rouillé, ouvrez la boîte à outils de Statique.',
 'Cada unidad añade su propia hoja de ruta para su tipo de problema, un repaso «Álgebra que necesitas» y un ejemplo «Inténtalo» con una pista. Si una componente, un vector o un determinante te parecen oxidados, abre la caja de herramientas de Estática.',
 'تضيف كل وحدة خريطة طريق خاصة بنوع مسائلها، ومراجعة «الجبر الذي تحتاجه»، ومثال «جرّبه بنفسك» مع تلميح. وإذا شعرت أن المركّبات أو المتجهات أو المحددات قد صدئت، فافتح عُدّة الاستاتيكا.',
 'Ogni unità aggiunge la propria mappa per il suo tipo di problema, un ripasso «L’algebra che ti serve» e un esempio «Prova tu» con un suggerimento. Se una componente, un vettore o un determinante ti sembrano arrugginiti, apri la cassetta degli attrezzi di Statica.',
 'כל יחידה מוסיפה מפת דרכים משלה לסוג הבעיות שלה, רענון "האלגברה שצריך" ודוגמת "נסו בעצמכם" עם רמז. אם רכיב, וקטור או דטרמיננטה מרגישים חלודים, פתחו את ארגז הכלים של סטטיקה.'),
}
