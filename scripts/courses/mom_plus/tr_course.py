"""Mechanics of Materials translation pass (Dec 17 2026): course-level text. English -> (fr, es, ar, it, he).
Course names as on the fr, es, ar, it, he pages: Résistance des matériaux, Mecánica de materiales, ميكانيكا المواد,
Scienza delle costruzioni, חוזק חומרים; other terms as in the Statics and Physics I translations."""
TR = {
'Need a refresher? Review {links} in the Mechanics of Materials Toolkit.': (
 'Besoin d’un rappel ? Révisez {links} dans la boîte à outils de Résistance des matériaux.',
 '¿Necesitas un repaso? Revisa {links} en la caja de herramientas de Mecánica de materiales.',
 'تحتاج إلى مراجعة؟ راجع {links} في عُدّة ميكانيكا المواد.',
 'Ti serve un ripasso? Rivedi {links} nella cassetta degli attrezzi di Scienza delle costruzioni.',
 'צריכים רענון? חזרו על {links} בארגז הכלים של חוזק חומרים.'),
'Mechanics of Materials Toolkit': (
 'Boîte à outils de Résistance des matériaux', 'Caja de herramientas de Mecánica de materiales', 'عُدّة ميكانيكا المواد',
 'Cassetta degli attrezzi di Scienza delle costruzioni', 'ארגז הכלים של חוזק חומרים'),
'Short refreshers on the units, trigonometry, free-body diagrams and algebra from Physics I, Statics and Calculus that Mechanics of Materials uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one links to the section to read.': (
 'De courts rappels sur les unités, la trigonométrie, les diagrammes du corps libre et l’algèbre de Physique I, de Statique et d’Analyse que la Résistance des matériaux utilise chaque semaine, avec des exemples corrigés et des exercices vérifiables sur cette page. Ils complètent les manuels sans les remplacer : chacun renvoie à la section à lire.',
 'Repasos breves de las unidades, la trigonometría, los diagramas de cuerpo libre y el álgebra de Física I, Estática y Cálculo que la Mecánica de materiales usa cada semana, con ejemplos resueltos y práctica que puedes comprobar en esta página. Complementan los libros de texto sin sustituirlos: cada uno enlaza con la sección que hay que leer.',
 'مراجعات قصيرة للوحدات وحساب المثلثات ومخططات الجسم الحر والجبر من الفيزياء 1 والاستاتيكا والتفاضل والتكامل، التي تستخدمها ميكانيكا المواد كل أسبوع، مع أمثلة محلولة وتمارين يمكنك التحقق منها في هذه الصفحة. وهي تكمل الكتب المدرسية ولا تحل محلها: كل منها يحيل إلى القسم الذي ينبغي قراءته.',
 'Brevi ripassi di unità di misura, trigonometria, diagrammi di corpo libero e algebra di Fisica I, Statica e Analisi che la Scienza delle costruzioni usa ogni settimana, con esempi svolti ed esercizi che puoi verificare in questa pagina. Integrano i libri di testo senza sostituirli: ognuno rimanda alla sezione da leggere.',
 'רענונים קצרים ביחידות, בטריגונומטריה, בתרשימי גוף חופשי ובאלגברה מפיזיקה 1, מסטטיקה ומחשבון אינפיניטסימלי, שחוזק חומרים משתמש בהם בכל שבוע, עם דוגמאות פתורות ותרגול שאפשר לבדוק בדף הזה. הם משלימים את ספרי הלימוד ואינם מחליפים אותם: כל אחד מפנה לסעיף שיש לקרוא.'),
'Every mechanics of materials problem can be worked with the same six steps. Use them in order, every time: they keep the mechanics honest and catch most mistakes before they reach your answer.': (
 'Chaque problème de résistance des matériaux se traite avec les mêmes six étapes. Suivez-les dans l’ordre, à chaque fois : elles gardent la mécanique rigoureuse et attrapent la plupart des erreurs avant qu’elles n’atteignent votre réponse.',
 'Todo problema de mecánica de materiales se puede resolver con los mismos seis pasos. Úsalos en orden, siempre: mantienen la mecánica en orden y atrapan la mayoría de los errores antes de que lleguen a tu respuesta.',
 'يمكن حل كل مسألة في ميكانيكا المواد بالخطوات الست نفسها. استخدمها بالترتيب في كل مرة: فهي تحافظ على سلامة الميكانيكا وتلتقط معظم الأخطاء قبل أن تصل إلى إجابتك.',
 'Ogni problema di scienza delle costruzioni si risolve con gli stessi sei passi. Usali in ordine, ogni volta: tengono la meccanica rigorosa e intercettano la maggior parte degli errori prima che arrivino alla risposta.',
 'כל בעיה בחוזק חומרים אפשר לפתור באותם שישה שלבים. השתמשו בהם לפי הסדר, בכל פעם: הם שומרים על המכניקה מדויקת ותופסים את רוב הטעויות לפני שהן מגיעות לתשובה.'),
'Read and sketch: say what the problem asks in your own words, then sketch the member with its dimensions, supports, loads and the material.': (
 'Lisez et dessinez : dites avec vos mots ce que demande le problème, puis dessinez l’élément avec ses dimensions, ses appuis, ses charges et son matériau.',
 'Lee y dibuja: di con tus palabras qué pide el problema y dibuja el elemento con sus dimensiones, apoyos, cargas y material.',
 'اقرأ وارسم: قل بكلماتك ما تطلبه المسألة، ثم ارسم العنصر بأبعاده ومساندِه وأحماله ومادته.',
 'Leggi e disegna: di’ con parole tue che cosa chiede il problema, poi disegna l’elemento con dimensioni, vincoli, carichi e materiale.',
 'קראו ושרטטו: נסחו במילים שלכם מה הבעיה שואלת, ואז שרטטו את האיבר עם מידותיו, תמיכותיו, עומסיו והחומר.'),
'List what you know and what you want, each with its unit, and convert first: kN to N, mm to m (or keep N and mm, so stress comes out in MPa), GPa to MPa.': (
 'Listez ce que vous savez et ce que vous cherchez, chacun avec son unité, et convertissez d’abord : kN en N, mm en m (ou gardez N et mm, la contrainte sort alors en MPa), GPa en MPa.',
 'Anota lo que sabes y lo que buscas, cada cosa con su unidad, y convierte primero: kN a N, mm a m (o conserva N y mm, así la tensión sale en MPa), GPa a MPa.',
 'اكتب ما تعرفه وما تريده، كلًّا بوحدته، وحوّل أولًا: kN إلى N وmm إلى m (أو أبقِ N وmm فيخرج الإجهاد بوحدة MPa) وGPa إلى MPa.',
 'Elenca ciò che sai e ciò che cerchi, ognuno con la sua unità, e converti per prima cosa: kN in N, mm in m (oppure tieni N e mm, così la tensione esce in MPa), GPa in MPa.',
 'רשמו מה ידוע ומה מבוקש, כל אחד עם היחידה שלו, והמירו קודם: kN ל-N, ‏mm ל-m (או השאירו N ו-mm, וכך המאמץ יוצא ב-MPa), ‏GPa ל-MPa.'),
'Find the internal load at the section you care about: cut the member, draw the free-body diagram of one piece, and solve for the axial force, torque, shear and bending moment there.': (
 'Trouvez l’effort intérieur dans la section qui vous intéresse : coupez l’élément, dessinez le diagramme du corps libre d’un morceau et calculez l’effort normal, le moment de torsion, l’effort tranchant et le moment fléchissant.',
 'Halla la carga interna en la sección que te interesa: corta el elemento, dibuja el diagrama de cuerpo libre de un trozo y despeja la fuerza axial, el par torsor, la fuerza cortante y el momento flector.',
 'جد الحمل الداخلي عند المقطع الذي يهمك: اقطع العنصر وارسم مخطط الجسم الحر لقطعة واحدة، ثم احسب القوة المحورية وعزم اللي وقوة القص وعزم الانحناء هناك.',
 'Trova la sollecitazione interna nella sezione che ti interessa: taglia l’elemento, disegna il diagramma di corpo libero di un pezzo e ricava sforzo normale, momento torcente, taglio e momento flettente.',
 'מצאו את העומס הפנימי בחתך שמעניין אתכם: חתכו את האיבר, שרטטו תרשים גוף חופשי של חלק אחד, ופתרו את הכוח הצירי, מומנט הפיתול, כוח הגזירה ומומנט הכפיפה שם.'),
'Choose the formula that matches the load and the shape: σ = P/A for axial load, τ = Tρ/J for torsion, σ = My/I for bending, τ = VQ/(It) for transverse shear, σ = pr/t for a thin vessel.': (
 'Choisissez la formule qui correspond à la charge et à la forme : σ = P/A en traction-compression, τ = Tρ/J en torsion, σ = My/I en flexion, τ = VQ/(It) pour le cisaillement transversal, σ = pr/t pour une enveloppe mince.',
 'Elige la fórmula que corresponde a la carga y a la forma: σ = P/A para carga axial, τ = Tρ/J para torsión, σ = My/I para flexión, τ = VQ/(It) para cortante transversal, σ = pr/t para un recipiente delgado.',
 'اختر الصيغة المناسبة للحمل والشكل: σ = P/A للحمل المحوري، وτ = Tρ/J للّي، وσ = My/I للانحناء، وτ = VQ/(It) للقص العرضي، وσ = pr/t للوعاء الرقيق الجدار.',
 'Scegli la formula adatta al carico e alla forma: σ = P/A per il carico assiale, τ = Tρ/J per la torsione, σ = My/I per la flessione, τ = VQ/(It) per il taglio, σ = pr/t per un recipiente sottile.',
 'בחרו את הנוסחה שמתאימה לעומס ולצורה: σ = P/A לעומס צירי, τ = Tρ/J לפיתול, σ = My/I לכפיפה, τ = VQ/(It) לגזירה רוחבית, σ = pr/t לכלי דק דופן.'),
'If equilibrium leaves more unknowns than equations, add compatibility (how the pieces must deform together) and the force–deformation law, then solve the set.': (
 'Si l’équilibre laisse plus d’inconnues que d’équations, ajoutez la compatibilité (comment les morceaux doivent se déformer ensemble) et la loi effort-déformation, puis résolvez le système.',
 'Si el equilibrio deja más incógnitas que ecuaciones, añade la compatibilidad (cómo deben deformarse juntas las piezas) y la ley fuerza-deformación, y resuelve el sistema.',
 'إذا ترك التوازن مجاهيل أكثر من المعادلات، فأضف شرط التوافق (كيف يجب أن تتشوه القطع معًا) وقانون القوة والتشوه، ثم حُلّ المجموعة.',
 'Se l’equilibrio lascia più incognite che equazioni, aggiungi la congruenza (come i pezzi devono deformarsi insieme) e la legge forza-deformazione, poi risolvi il sistema.',
 'אם שיווי המשקל משאיר יותר נעלמים ממשוואות, הוסיפו תנאי התאמה (איך החלקים חייבים להתעוות יחד) ואת חוק הכוח-עיוות, ופתרו את המערכת.'),
'Check: units come out in Pa (or MPa), the stress is below the allowable one or the factor of safety is above 1, and the size makes sense (steel yields near 250 MPa, so a stress of 25,000 MPa means a lost factor of 10³).': (
 'Vérifiez : les unités sortent en Pa (ou MPa), la contrainte est sous la contrainte admissible ou le coefficient de sécurité est au-dessus de 1, et l’ordre de grandeur a du sens (l’acier se plastifie vers 250 MPa : une contrainte de 25 000 MPa signale un facteur 10³ perdu).',
 'Comprueba: las unidades salen en Pa (o MPa), la tensión está por debajo de la admisible o el factor de seguridad es mayor que 1, y el tamaño tiene sentido (el acero fluye cerca de 250 MPa, así que una tensión de 25 000 MPa indica un factor 10³ perdido).',
 'تحقّق: الوحدات تخرج بوحدة Pa (أو MPa)، والإجهاد أقل من المسموح أو معامل الأمان أكبر من 1، والمقدار معقول (يخضع الفولاذ قرب 250 MPa، فإجهاد قدره 25,000 MPa يعني ضياع عامل 10³).',
 'Controlla: le unità escono in Pa (o MPa), la tensione è sotto quella ammissibile o il coefficiente di sicurezza è sopra 1, e l’ordine di grandezza ha senso (l’acciaio snerva intorno a 250 MPa, quindi una tensione di 25.000 MPa indica un fattore 10³ perso).',
 'בדקו: היחידות יוצאות ב-Pa ‏(או MPa), המאמץ נמוך מהמותר או שמקדם הביטחון גדול מ-1, והגודל הגיוני (פלדה נכנעת סביב 250 MPa, כך שמאמץ של 25,000 MPa מעיד על פקטור 10³ שהלך לאיבוד).'),
'Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. If a unit prefix, a free-body diagram or an antiderivative feels rusty, open the Mechanics of Materials Toolkit.': (
 'Chaque unité ajoute sa propre feuille de route pour son type de problème, un rappel « L’algèbre qu’il vous faut » et un exemple « À vous » avec un indice. Si un préfixe d’unité, un diagramme du corps libre ou une primitive vous semble rouillé, ouvrez la boîte à outils de Résistance des matériaux.',
 'Cada unidad añade su propia hoja de ruta para su tipo de problema, un repaso «El álgebra que necesitas» y un ejemplo «Inténtalo» con una pista. Si un prefijo de unidad, un diagrama de cuerpo libre o una antiderivada se te han oxidado, abre la caja de herramientas de Mecánica de materiales.',
 'تضيف كل وحدة خريطة طريق خاصة بنوع مسائلها، ومراجعة «الجبر الذي تحتاجه»، ومثال «جرّب بنفسك» مع تلميح. وإذا شعرت أن بادئة وحدة أو مخطط جسم حر أو دالة أصلية قد صدئت لديك، فافتح عُدّة ميكانيكا المواد.',
 'Ogni unità aggiunge la propria tabella di marcia per il suo tipo di problema, un ripasso «L’algebra che ti serve» e un esempio «Prova tu» con un suggerimento. Se un prefisso, un diagramma di corpo libero o una primitiva ti sembrano arrugginiti, apri la cassetta degli attrezzi di Scienza delle costruzioni.',
 'כל יחידה מוסיפה מפת דרכים משלה לסוג הבעיות שלה, רענון „האלגברה שצריך” ודוגמה „נסו בעצמכם” עם רמז. אם קידומת של יחידה, תרשים גוף חופשי או פונקציה קדומה נראים לכם חלודים, פתחו את ארגז הכלים של חוזק חומרים.'),
}
