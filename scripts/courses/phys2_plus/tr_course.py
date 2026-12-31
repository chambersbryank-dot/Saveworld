"""Physics II translation pass (Dec 16 2026): course-level text. English -> (fr, es, ar, it, he)."""
TR = {
'Need a refresher? Review {links} in the Physics II Toolkit.': (
 'Besoin d’un rappel ? Révisez {links} dans la boîte à outils de Physique II.',
 '¿Necesitas un repaso? Revisa {links} en la caja de herramientas de Física II.',
 'تحتاج إلى مراجعة؟ راجع {links} في عُدّة الفيزياء 2.',
 'Ti serve un ripasso? Rivedi {links} nella cassetta degli attrezzi di Fisica II.',
 'צריכים רענון? חזרו על {links} בארגז הכלים של פיזיקה 2.'),
'Physics II Toolkit': (
 'Boîte à outils de Physique II', 'Caja de herramientas de Física II', 'عُدّة الفيزياء 2', 'Cassetta degli attrezzi di Fisica II', 'ארגז הכלים של פיזיקה 2'),
'Short refreshers on the vectors, units and calculus from Physics I and Calculus that Physics II uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one links to the section to read.': (
 'De courts rappels sur les vecteurs, les unités et le calcul de Physique I et d’Analyse que la Physique II utilise chaque semaine, avec des exemples corrigés et des exercices vérifiables sur cette page. Ils complètent les manuels sans les remplacer : chacun renvoie à la section à lire.',
 'Repasos breves de los vectores, las unidades y el cálculo de Física I y Cálculo que la Física II usa cada semana, con ejemplos resueltos y práctica que puedes comprobar en esta página. Complementan los libros de texto sin sustituirlos: cada uno enlaza con la sección que hay que leer.',
 'مراجعات قصيرة للمتجهات والوحدات والتفاضل والتكامل من الفيزياء 1 والتفاضل والتكامل، التي تستخدمها الفيزياء 2 كل أسبوع، مع أمثلة محلولة وتمارين يمكنك التحقق منها في هذه الصفحة. وهي تكمل الكتب المدرسية ولا تحل محلها: كل منها يحيل إلى القسم الذي ينبغي قراءته.',
 'Brevi ripassi di vettori, unità di misura e calcolo di Fisica I e di Analisi che Fisica II usa ogni settimana, con esempi svolti ed esercizi che puoi verificare in questa pagina. Integrano i libri di testo senza sostituirli: ognuno rimanda alla sezione da leggere.',
 'רענונים קצרים בווקטורים, ביחידות ובחשבון מפיזיקה 1 ומחשבון אינפיניטסימלי, שפיזיקה 2 משתמשת בהם בכל שבוע, עם דוגמאות פתורות ותרגול שאפשר לבדוק בדף הזה. הם משלימים את ספרי הלימוד ואינם מחליפים אותם: כל אחד מפנה לסעיף שיש לקרוא.'),
'Every Physics II problem can be worked with the same six steps. Use them in order, every time: they keep the physics honest and catch most mistakes before they reach your answer.': (
 'Chaque problème de Physique II se traite avec les mêmes six étapes. Suivez-les dans l’ordre, à chaque fois : elles gardent la physique rigoureuse et attrapent la plupart des erreurs avant qu’elles n’atteignent votre réponse.',
 'Todo problema de Física II se puede resolver con los mismos seis pasos. Úsalos en orden, siempre: mantienen la física en orden y atrapan la mayoría de los errores antes de que lleguen a tu respuesta.',
 'يمكن حل كل مسألة في الفيزياء 2 بالخطوات الست نفسها. اتبعها بالترتيب في كل مرة: فهي تحفظ دقة الفيزياء وتكشف معظم الأخطاء قبل أن تصل إلى إجابتك.',
 'Ogni problema di Fisica II si risolve con gli stessi sei passi. Usali in ordine, ogni volta: mantengono la fisica corretta e intercettano la maggior parte degli errori prima che arrivino alla risposta.',
 'כל בעיה בפיזיקה 2 אפשר לפתור באותם שישה שלבים. השתמשו בהם לפי הסדר, בכל פעם: הם שומרים על פיזיקה מדויקת ותופסים את רוב הטעויות לפני שהן מגיעות לתשובה.'),
'Read and sketch: say what the problem asks in your own words, then draw the charges, wires, loops or circuit, with the directions and the signs of the charges marked.': (
 'Lire et schématiser : reformulez la question avec vos mots, puis dessinez les charges, les fils, les boucles ou le circuit, en indiquant les sens et les signes des charges.',
 'Lee y dibuja: di con tus palabras qué pide el problema y dibuja las cargas, los cables, las espiras o el circuito, marcando los sentidos y los signos de las cargas.',
 'اقرأ وارسم: صُغ المطلوب بكلماتك، ثم ارسم الشحنات أو الأسلاك أو الحلقات أو الدائرة، مع تحديد الاتجاهات وإشارات الشحنات.',
 'Leggi e disegna: riformula la domanda con parole tue, poi disegna le cariche, i fili, le spire o il circuito, indicando i versi e i segni delle cariche.',
 'קראו ושרטטו: נסחו במילים שלכם מה נשאל, ואז שרטטו את המטענים, החוטים, הלולאות או המעגל, וסמנו את הכיוונים ואת סימני המטענים.'),
'List what you know and what you want, each with its unit and sign, and convert to SI units first (µC to C, cm to m, mT to T).': (
 'Listez ce que vous savez et ce que vous cherchez, chacun avec son unité et son signe, et convertissez d’abord en unités SI (µC en C, cm en m, mT en T).',
 'Anota lo que sabes y lo que buscas, cada dato con su unidad y su signo, y convierte primero a unidades del SI (µC a C, cm a m, mT a T).',
 'اكتب المعطيات والمطلوب، كلًّا بوحدته وإشارته، وحوّل أولًا إلى وحدات النظام الدولي (µC إلى C، وcm إلى m، وmT إلى T).',
 'Elenca ciò che sai e ciò che cerchi, ciascuno con la sua unità e il suo segno, e converti prima in unità SI (µC in C, cm in m, mT in T).',
 'רשמו מה ידוע ומה מבוקש, כל נתון עם היחידה והסימן שלו, והמירו קודם ליחידות SI ‏(µC ל־C, cm ל־m, mT ל־T).'),
'Choose the law: Coulomb or superposition for point charges, Gauss or Ampère when there is symmetry, Kirchhoff’s rules for circuits, F = qv × B or F = IL × B for magnetic forces, Faraday’s law when a flux changes.': (
 'Choisir la loi : Coulomb ou la superposition pour des charges ponctuelles, Gauss ou Ampère s’il y a une symétrie, les lois de Kirchhoff pour les circuits, F = qv × B ou F = IL × B pour les forces magnétiques, la loi de Faraday quand un flux varie.',
 'Elige la ley: Coulomb o la superposición para cargas puntuales, Gauss o Ampère cuando hay simetría, las reglas de Kirchhoff para los circuitos, F = qv × B o F = IL × B para las fuerzas magnéticas, la ley de Faraday cuando cambia un flujo.',
 'اختر القانون: كولوم أو التراكب للشحنات النقطية، وغاوس أو أمبير عند وجود تماثل، وقاعدتا كيرشوف للدوائر، وF = qv × B أو F = IL × B للقوى المغناطيسية، وقانون فاراداي عند تغيّر التدفق.',
 'Scegli la legge: Coulomb o la sovrapposizione per cariche puntiformi, Gauss o Ampère quando c’è simmetria, le leggi di Kirchhoff per i circuiti, F = qv × B o F = IL × B per le forze magnetiche, la legge di Faraday quando un flusso cambia.',
 'בחרו את החוק: קולון או סופרפוזיציה למטענים נקודתיים, גאוס או אמפר כשיש סימטריה, חוקי קירכהוף למעגלים, F = qv × B או F = IL × B לכוחות מגנטיים, וחוק פאראדיי כשהשטף משתנה.'),
'Set up before you compute: pick the Gaussian surface or Ampèrian loop, the direction to walk around each circuit loop, or the area vector for the flux, and write the equation with symbols.': (
 'Poser avant de calculer : choisissez la surface de Gauss ou le contour d’Ampère, le sens de parcours de chaque maille du circuit, ou le vecteur surface pour le flux, et écrivez l’équation avec des symboles.',
 'Plantea antes de calcular: elige la superficie gaussiana o el lazo de Ampère, el sentido en que recorres cada malla del circuito o el vector área para el flujo, y escribe la ecuación con símbolos.',
 'جهّز المسألة قبل الحساب: اختر سطح غاوس أو مسار أمبير، أو اتجاه الدوران حول كل حلقة في الدائرة، أو متجه المساحة للتدفق، واكتب المعادلة بالرموز.',
 'Imposta prima di calcolare: scegli la superficie gaussiana o il percorso di Ampère, il verso in cui percorri ogni maglia del circuito o il vettore area per il flusso, e scrivi l’equazione con i simboli.',
 'הכינו לפני שמחשבים: בחרו את משטח גאוס או את לולאת אמפר, את כיוון ההליכה סביב כל לולאה במעגל, או את וקטור השטח לשטף, וכתבו את המשוואה בסמלים.'),
'Solve with symbols first, then put in numbers with their units, and keep one or two extra digits until the end.': (
 'Résolvez d’abord avec les symboles, puis remplacez par les nombres avec leurs unités, et gardez un ou deux chiffres de plus jusqu’à la fin.',
 'Resuelve primero con símbolos, luego sustituye los números con sus unidades y conserva una o dos cifras de más hasta el final.',
 'حُلّ بالرموز أولًا، ثم عوّض بالأعداد مع وحداتها، واحتفظ برقم أو رقمين إضافيين حتى النهاية.',
 'Risolvi prima con i simboli, poi inserisci i numeri con le loro unità, e tieni una o due cifre in più fino alla fine.',
 'פתרו קודם בסמלים, אחר כך הציבו מספרים עם היחידות שלהם, ושמרו ספרה או שתיים נוספות עד הסוף.'),
'Check: does the answer have the right units, size and sign? Test it a second way: far from a charge distribution with net charge Q ≠ 0 the field must look like kQ/r², the currents into a junction must add to zero, and the direction must agree with Lenz’s law or the right-hand rule.': (
 'Vérifier : la réponse a-t-elle les bonnes unités, le bon ordre de grandeur et le bon signe ? Testez-la autrement : loin d’une distribution de charge nette Q ≠ 0, le champ doit ressembler à kQ/r², les courants qui arrivent à un nœud doivent avoir une somme nulle, et le sens doit être conforme à la loi de Lenz ou à la règle de la main droite.',
 'Comprueba: ¿la respuesta tiene las unidades, el tamaño y el signo correctos? Pruébala de otra forma: lejos de una distribución con carga neta Q ≠ 0, el campo debe parecerse a kQ/r²; las corrientes que llegan a un nudo deben sumar cero, y el sentido debe coincidir con la ley de Lenz o la regla de la mano derecha.',
 'تحقّق: هل للإجابة الوحدات والمقدار والإشارة الصحيحة؟ اختبرها بطريقة ثانية: بعيدًا عن توزيع شحنته الصافية Q ≠ 0 يجب أن يشبه المجال kQ/r²، ويجب أن يكون مجموع التيارات الداخلة إلى عقدة صفرًا، ويجب أن يتفق الاتجاه مع قانون لنز أو قاعدة اليد اليمنى.',
 'Verifica: la risposta ha unità, ordine di grandezza e segno giusti? Controllala in un secondo modo: lontano da una distribuzione con carica netta Q ≠ 0 il campo deve somigliare a kQ/r², le correnti che entrano in un nodo devono avere somma zero, e il verso deve concordare con la legge di Lenz o con la regola della mano destra.',
 'בדקו: האם לתשובה יש היחידות, הגודל והסימן הנכונים? בדקו אותה בדרך נוספת: רחוק מהתפלגות מטען שהמטען הכולל שלה Q ≠ 0 השדה חייב להיראות כמו kQ/r², סכום הזרמים שנכנסים לצומת חייב להיות אפס, והכיוון חייב להתאים לחוק לנץ או לכלל יד ימין.'),
'Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. If a vector, unit or calculus step feels rusty, open the Physics II Toolkit.': (
 'Chaque unité ajoute sa propre feuille de route, un rappel « L’algèbre dont vous avez besoin » et un exemple « À vous » avec un indice. Si un calcul de vecteurs, d’unités ou d’analyse vous semble rouillé, ouvrez la boîte à outils de Physique II.',
 'Cada unidad añade su propia hoja de ruta, un repaso «El álgebra que necesitas» y un ejemplo «Tu turno» con una pista. Si un paso de vectores, unidades o cálculo se te ha olvidado, abre la caja de herramientas de Física II.',
 'تضيف كل وحدة خريطة طريق خاصة بنوع مسائلها، ومراجعة «الجبر الذي تحتاجه»، ومثال «جرّب بنفسك» مع تلميح. إذا شعرت أن خطوة في المتجهات أو الوحدات أو التفاضل والتكامل غابت عنك، فافتح عُدّة الفيزياء 2.',
 'Ogni unità aggiunge il proprio percorso per il suo tipo di problema, un ripasso «L’algebra che ti serve» e un esempio «Prova tu» con suggerimento. Se un passaggio su vettori, unità o calcolo ti sembra arrugginito, apri la cassetta degli attrezzi di Fisica II.',
 'כל יחידה מוסיפה מפת דרכים משלה לסוג הבעיות שלה, רענון «האלגברה שתצטרכו» ודוגמת «נסו בעצמכם» עם רמז. אם צעד בווקטורים, ביחידות או בחשבון נראה לכם חלוד, פתחו את ארגז הכלים של פיזיקה 2.'),
}
