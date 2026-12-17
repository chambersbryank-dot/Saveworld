"""Mechanics of Materials translation pass (Dec 17 2026): Unit 3. English -> (fr, es, ar, it, he)."""
TR = {
'Axially Loaded Members: Deformation, Indeterminate Bars and Thermal Stress': (
 'Éléments chargés axialement : déformation, barres hyperstatiques et contraintes thermiques',
 'Elementos con carga axial: deformación, barras hiperestáticas y tensión térmica',
 'العناصر المحمّلة محوريًا: التشوه والقضبان غير المحددة استاتيكيًا والإجهاد الحراري',
 'Elementi caricati assialmente: deformazione, aste iperstatiche e tensioni termiche',
 'איברים בעומס צירי: עיוות, מוטות לא מסוימים סטטית ומאמץ תרמי'),
'Compatibility equations for a statically indeterminate composite member.': (
 'Les équations de compatibilité pour un élément composite hyperstatique.', 'Ecuaciones de compatibilidad para un elemento compuesto hiperestático.',
 'معادلات التوافق لعنصر مركّب غير محدد استاتيكيًا.', 'Le equazioni di congruenza per un elemento composito iperstatico.', 'משוואות התאמה לאיבר מרוכב לא מסוים סטטית.'),
'Draw the free-body diagram and find the internal axial force in each segment (cut each one and use equilibrium).': (
 'Dessinez le diagramme du corps libre et trouvez l’effort normal dans chaque tronçon (coupez chacun et utilisez l’équilibre).',
 'Dibuja el diagrama de cuerpo libre y halla la fuerza axial interna en cada tramo (corta cada uno y usa el equilibrio).',
 'ارسم مخطط الجسم الحر وجد القوة المحورية الداخلية في كل جزء (اقطع كلًّا منها واستخدم التوازن).',
 'Disegna il diagramma di corpo libero e trova lo sforzo normale in ogni tratto (taglia ciascuno e usa l’equilibrio).',
 'שרטטו תרשים גוף חופשי ומצאו את הכוח הצירי הפנימי בכל קטע (חתכו כל אחד והשתמשו בשיווי משקל).'),
'For each segment use δ = PL/(AE), with tension positive; add the segments for the total change in length.': (
 'Pour chaque tronçon, utilisez δ = PL/(AE), la traction étant positive ; additionnez les tronçons pour l’allongement total.',
 'Para cada tramo usa δ = PL/(AE), con la tracción positiva; suma los tramos para el cambio total de longitud.',
 'لكل جزء استخدم δ = PL/(AE) مع اعتبار الشدّ موجبًا، واجمع الأجزاء لتحصل على التغيّر الكلي في الطول.',
 'Per ogni tratto usa δ = PL/(AE), con la trazione positiva; somma i tratti per la variazione totale di lunghezza.',
 'לכל קטע השתמשו ב-δ = PL/(AE), כשמתיחה חיובית; חברו את הקטעים לשינוי האורך הכולל.'),
'If supports leave more unknowns than equilibrium equations, write a compatibility condition: how the ends must move (for a bar fixed at both ends, the total δ = 0).': (
 'Si les appuis laissent plus d’inconnues que d’équations d’équilibre, écrivez une condition de compatibilité : comment les extrémités doivent bouger (pour une barre encastrée aux deux bouts, δ total = 0).',
 'Si los apoyos dejan más incógnitas que ecuaciones de equilibrio, escribe una condición de compatibilidad: cómo deben moverse los extremos (para una barra empotrada en ambos extremos, δ total = 0).',
 'إذا تركت المساند مجاهيل أكثر من معادلات التوازن، فاكتب شرط توافق: كيف يجب أن تتحرك الأطراف (لقضيب مثبّت من طرفيه δ الكلي = 0).',
 'Se i vincoli lasciano più incognite che equazioni di equilibrio, scrivi una condizione di congruenza: come devono muoversi gli estremi (per un’asta incastrata ai due estremi, δ totale = 0).',
 'אם התמיכות משאירות יותר נעלמים ממשוואות שיווי משקל, כתבו תנאי התאמה: איך הקצוות חייבים לזוז (למוט מרותק בשני קצותיו, δ הכולל = 0).'),
'Add temperature with δ_T = αΔT L in each segment, then use compatibility again for the stress a restraint causes.': (
 'Ajoutez la température avec δ_T = αΔT L dans chaque tronçon, puis utilisez à nouveau la compatibilité pour la contrainte due au blocage.',
 'Añade la temperatura con δ_T = αΔT L en cada tramo y usa de nuevo la compatibilidad para la tensión que causa una restricción.',
 'أضف أثر الحرارة بـ δ_T = αΔT L في كل جزء، ثم استخدم التوافق مرة أخرى لإيجاد الإجهاد الذي يسببه التقييد.',
 'Aggiungi la temperatura con δ_T = αΔT L in ogni tratto, poi usa di nuovo la congruenza per la tensione dovuta al vincolo.',
 'הוסיפו טמפרטורה עם δ_T = αΔT L בכל קטע, ואז השתמשו שוב בהתאמה כדי למצוא את המאמץ שגורם הריסון.'),
'Solve the equilibrium and compatibility equations together and check that the reactions balance the loads.': (
 'Résolvez ensemble les équations d’équilibre et de compatibilité et vérifiez que les réactions équilibrent les charges.',
 'Resuelve juntas las ecuaciones de equilibrio y compatibilidad y comprueba que las reacciones equilibran las cargas.',
 'حُلّ معادلات التوازن والتوافق معًا وتحقّق من أن ردود الأفعال توازن الأحمال.',
 'Risolvi insieme le equazioni di equilibrio e di congruenza e verifica che le reazioni bilancino i carichi.',
 'פתרו יחד את משוואות שיווי המשקל וההתאמה ובדקו שהריאקציות מאזנות את העומסים.'),
'A steel bar 25 mm in diameter and 1.5 m long carries 60 kN in tension (E = 200 GPa). How much does it stretch?': (
 'Une barre d’acier de 25 mm de diamètre et 1.5 m de long porte 60 kN en traction (E = 200 GPa). De combien s’allonge-t-elle ?',
 'Una barra de acero de 25 mm de diámetro y 1.5 m de largo soporta 60 kN a tracción (E = 200 GPa). ¿Cuánto se alarga?',
 'قضيب فولاذي قطره 25 mm وطوله 1.5 m يحمل 60 kN شدًّا (E = 200 GPa). كم يستطيل؟',
 'Una barra d’acciaio di 25 mm di diametro e 1.5 m di lunghezza porta 60 kN a trazione (E = 200 GPa). Di quanto si allunga?',
 'מוט פלדה בקוטר 25 mm ובאורך 1.5 m נושא 60 kN במתיחה (E = 200 GPa). בכמה הוא מתארך?'),
'Keep N and mm: δ comes out in mm.': ('Gardez N et mm : δ sort en mm.', 'Deja N y mm: δ sale en mm.', 'أبقِ N وmm: يخرج δ بوحدة mm.', 'Tieni N e mm: δ esce in mm.', 'השאירו N ו-mm: ‏δ יוצא ב-mm.'),
'δ_T = αΔT L with α = 12 × 10⁻⁶ /°C and L = 25,000 mm.': (
 'δ_T = αΔT L avec α = 12 × 10⁻⁶ /°C et L = 25,000 mm.', 'δ_T = αΔT L con α = 12 × 10⁻⁶ /°C y L = 25,000 mm.', 'δ_T = αΔT L مع α = 12 × 10⁻⁶ /°C وL = 25,000 mm.',
 'δ_T = αΔT L con α = 12 × 10⁻⁶ /°C e L = 25,000 mm.', 'δ_T = αΔT L עם α = 12 × 10⁻⁶ /°C ו-L = 25,000 mm.'),
'Add the stretch of each segment: δ = Σ PL/(AE).': (
 'Additionnez l’allongement de chaque tronçon : δ = Σ PL/(AE).', 'Suma el alargamiento de cada tramo: δ = Σ PL/(AE).', 'اجمع استطالة كل جزء: δ = Σ PL/(AE).',
 'Somma l’allungamento di ogni tratto: δ = Σ PL/(AE).', 'חברו את ההתארכות של כל קטע: δ = Σ PL/(AE).'),
'ε = σ/E, with E = 70,000 MPa.': ('ε = σ/E, avec E = 70,000 MPa.', 'ε = σ/E, con E = 70,000 MPa.', 'ε = σ/E، مع E = 70,000 MPa.', 'ε = σ/E, con E = 70,000 MPa.', 'ε = σ/E, עם E = 70,000 MPa.'),
'Undo an 83% growth: divide by 1.83.': (
 'Annulez une hausse de 83% : divisez par 1.83.', 'Deshaz un crecimiento del 83%: divide entre 1.83.', 'للتراجع عن نمو بنسبة 83%: اقسم على 1.83.',
 'Annulla una crescita dell’83%: dividi per 1.83.', 'כדי לבטל גידול של 83%: חלקו ב-1.83.'),
'A 25 mm steel bar, 1.5 m long, carries 60 kN (E = 200 GPa). It stretches about…': (
 'Une barre d’acier de 25 mm, longue de 1.5 m, porte 60 kN (E = 200 GPa). Elle s’allonge d’environ…', 'Una barra de acero de 25 mm y 1.5 m de largo soporta 60 kN (E = 200 GPa). Se alarga unos…',
 'قضيب فولاذي قطره 25 mm وطوله 1.5 m يحمل 60 kN ‏(E = 200 GPa). يستطيل نحو…', 'Una barra d’acciaio da 25 mm, lunga 1.5 m, porta 60 kN (E = 200 GPa). Si allunga di circa…',
 'מוט פלדה בקוטר 25 mm ובאורך 1.5 m נושא 60 kN ‏(E = 200 GPa). הוא מתארך בערך…'),
'An aluminum segment (A = 400 mm², L = 1 m, E = 70 GPa) and a steel segment (A = 200 mm², L = 0.5 m, E = 200 GPa) carry 20 kN in series. The total stretch is about…': (
 'Un tronçon d’aluminium (A = 400 mm², L = 1 m, E = 70 GPa) et un tronçon d’acier (A = 200 mm², L = 0.5 m, E = 200 GPa) portent 20 kN en série. L’allongement total vaut environ…',
 'Un tramo de aluminio (A = 400 mm², L = 1 m, E = 70 GPa) y un tramo de acero (A = 200 mm², L = 0.5 m, E = 200 GPa) soportan 20 kN en serie. El alargamiento total es de unos…',
 'جزء من الألومنيوم (A = 400 mm², L = 1 m, E = 70 GPa) وجزء من الفولاذ (A = 200 mm², L = 0.5 m, E = 200 GPa) يحملان 20 kN على التوالي. الاستطالة الكلية نحو…',
 'Un tratto di alluminio (A = 400 mm², L = 1 m, E = 70 GPa) e un tratto d’acciaio (A = 200 mm², L = 0.5 m, E = 200 GPa) portano 20 kN in serie. L’allungamento totale è circa…',
 'קטע אלומיניום (A = 400 mm², L = 1 m, E = 70 GPa) וקטע פלדה (A = 200 mm², L = 0.5 m, E = 200 GPa) נושאים 20 kN בטור. ההתארכות הכוללת בערך…'),
'A fully restrained steel bar (E = 200 GPa, α = 12 × 10⁻⁶ /°C) warms by 40 °C. Its stress is…': (
 'Une barre d’acier entièrement bloquée (E = 200 GPa, α = 12 × 10⁻⁶ /°C) s’échauffe de 40 °C. Sa contrainte est…',
 'Una barra de acero totalmente restringida (E = 200 GPa, α = 12 × 10⁻⁶ /°C) se calienta 40 °C. Su tensión es…',
 'قضيب فولاذي مقيّد تمامًا (E = 200 GPa, α = 12 × 10⁻⁶ /°C) تزداد حرارته 40 °C. إجهاده…',
 'Un’asta d’acciaio completamente vincolata (E = 200 GPa, α = 12 × 10⁻⁶ /°C) si scalda di 40 °C. La sua tensione è…',
 'מוט פלדה מרוסן לגמרי (E = 200 GPa, α = 12 × 10⁻⁶ /°C) מתחמם ב-40 °C. המאמץ בו…'),
'96 MPa compression': ('96 MPa en compression', '96 MPa a compresión', '96 MPa ضغطًا', '96 MPa a compressione', '96 MPa לחיצה'),
'96 MPa tension': ('96 MPa en traction', '96 MPa a tracción', '96 MPa شدًّا', '96 MPa a trazione', '96 MPa מתיחה'),
'480 MPa compression': ('480 MPa en compression', '480 MPa a compresión', '480 MPa ضغطًا', '480 MPa a compressione', '480 MPa לחיצה'),
'A restrained aluminum bar (E = 70 GPa, α = 23 × 10⁻⁶ /°C) warms by 30 °C. Its stress is about…': (
 'Une barre d’aluminium bloquée (E = 70 GPa, α = 23 × 10⁻⁶ /°C) s’échauffe de 30 °C. Sa contrainte vaut environ…',
 'Una barra de aluminio restringida (E = 70 GPa, α = 23 × 10⁻⁶ /°C) se calienta 30 °C. Su tensión es de unos…',
 'قضيب ألومنيوم مقيّد (E = 70 GPa, α = 23 × 10⁻⁶ /°C) تزداد حرارته 30 °C. إجهاده نحو…',
 'Un’asta di alluminio vincolata (E = 70 GPa, α = 23 × 10⁻⁶ /°C) si scalda di 30 °C. La sua tensione è circa…',
 'מוט אלומיניום מרוסן (E = 70 GPa, α = 23 × 10⁻⁶ /°C) מתחמם ב-30 °C. המאמץ בו בערך…'),
'48 MPa compression': ('48 MPa en compression', '48 MPa a compresión', '48 MPa ضغطًا', '48 MPa a compressione', '48 MPa לחיצה'),
'48 MPa tension': ('48 MPa en traction', '48 MPa a tracción', '48 MPa شدًّا', '48 MPa a trazione', '48 MPa מתיחה'),
'21 MPa compression': ('21 MPa en compression', '21 MPa a compresión', '21 MPa ضغطًا', '21 MPa a compressione', '21 MPa לחיצה'),
'161 MPa compression': ('161 MPa en compression', '161 MPa a compresión', '161 MPa ضغطًا', '161 MPa a compressione', '161 MPa לחיצה'),
'A bar fixed at both ends takes 30 kN at one third of its length from the left end. The left wall takes…': (
 'Une barre encastrée aux deux bouts reçoit 30 kN au tiers de sa longueur depuis l’extrémité gauche. Le mur de gauche reprend…',
 'Una barra empotrada en ambos extremos recibe 30 kN a un tercio de su longitud desde el extremo izquierdo. La pared izquierda toma…',
 'قضيب مثبّت من طرفيه يتلقى 30 kN عند ثلث طوله من الطرف الأيسر. يتحمّل الجدار الأيسر…',
 'Un’asta incastrata ai due estremi riceve 30 kN a un terzo della lunghezza dall’estremo sinistro. Il muro di sinistra assorbe…',
 'מוט מרותק בשני קצותיו מקבל 30 kN בשליש אורכו מהקצה השמאלי. הקיר השמאלי נושא…'),
'R_L = P(L − a)/L = 30 × 2/3: the shorter, stiffer piece takes more.': (
 'R_L = P(L − a)/L = 30 × 2/3 : le morceau le plus court, plus rigide, en prend davantage.', 'R_L = P(L − a)/L = 30 × 2/3: el trozo más corto y rígido toma más.',
 'R_L = P(L − a)/L = 30 × 2/3: القطعة الأقصر والأكثر صلابة تتحمّل أكثر.', 'R_L = P(L − a)/L = 30 × 2/3: il pezzo più corto e più rigido ne prende di più.',
 'R_L = P(L − a)/L = 30 × 2/3: החלק הקצר והקשיח יותר נושא יותר.'),
'A 2 m steel rail has a 1 mm gap at its end. The temperature rise that closes the gap is about…': (
 'Un rail d’acier de 2 m a un jeu de 1 mm à son extrémité. La hausse de température qui ferme le jeu vaut environ…',
 'Un riel de acero de 2 m tiene una holgura de 1 mm en su extremo. La subida de temperatura que cierra la holgura es de unos…',
 'سكة فولاذية طولها 2 m بها فجوة 1 mm عند طرفها. ارتفاع الحرارة الذي يغلق الفجوة نحو…',
 'Una rotaia d’acciaio di 2 m ha un gioco di 1 mm all’estremità. L’aumento di temperatura che chiude il gioco è circa…',
 'למסילת פלדה באורך 2 m יש מרווח של 1 mm בקצה. עליית הטמפרטורה שסוגרת את המרווח בערך…'),
'A statically indeterminate bar can be solved with equilibrium alone.': (
 'Une barre hyperstatique peut être résolue avec l’équilibre seul.', 'Una barra hiperestática se puede resolver solo con el equilibrio.',
 'يمكن حل قضيب غير محدد استاتيكيًا بالتوازن وحده.', 'Un’asta iperstatica si può risolvere con il solo equilibrio.', 'אפשר לפתור מוט לא מסוים סטטית בשיווי משקל בלבד.'),
'It needs compatibility and the force–deformation law as well.': (
 'Il faut aussi la compatibilité et la loi effort-déformation.', 'También necesita la compatibilidad y la ley fuerza-deformación.',
 'يحتاج أيضًا إلى التوافق وقانون القوة والتشوه.', 'Servono anche la congruenza e la legge forza-deformazione.', 'צריך גם התאמה ואת חוק הכוח-עיוות.'),
'Free thermal expansion causes no stress.': (
 'Une dilatation thermique libre ne crée aucune contrainte.', 'La dilatación térmica libre no causa tensión.', 'التمدد الحراري الحر لا يسبب إجهادًا.',
 'La dilatazione termica libera non causa tensioni.', 'התפשטות תרמית חופשית אינה גורמת למאמץ.'),
'Stress appears only when something stops the bar from moving.': (
 'La contrainte n’apparaît que si quelque chose empêche la barre de bouger.', 'La tensión aparece solo cuando algo impide que la barra se mueva.',
 'لا يظهر الإجهاد إلا عندما يمنع شيءٌ القضيبَ من الحركة.', 'La tensione compare solo quando qualcosa impedisce all’asta di muoversi.', 'מאמץ מופיע רק כשמשהו מונע מהמוט לזוז.'),
'The axial stiffness of a bar is…': ('La rigidité axiale d’une barre est…', 'La rigidez axial de una barra es…', 'الجساءة المحورية لقضيب هي…', 'La rigidezza assiale di un’asta è…', 'הקשיחות הצירית של מוט היא…'),
'Doubling a bar’s diameter (same load) changes δ by a factor of…': (
 'Doubler le diamètre d’une barre (même charge) multiplie δ par…', 'Duplicar el diámetro de una barra (misma carga) multiplica δ por…',
 'مضاعفة قطر قضيب (الحمل نفسه) تغيّر δ بمعامل…', 'Raddoppiare il diametro di un’asta (stesso carico) moltiplica δ per…', 'הכפלת קוטר המוט (אותו עומס) משנה את δ פי…'),
'Area grows as d², so δ = PL/(AE) falls to a quarter.': (
 'L’aire croît comme d², donc δ = PL/(AE) tombe au quart.', 'El área crece como d², así que δ = PL/(AE) baja a la cuarta parte.',
 'تزداد المساحة مع d²، فينخفض δ = PL/(AE) إلى الربع.', 'L’area cresce come d², quindi δ = PL/(AE) scende a un quarto.', 'השטח גדל כמו d², ולכן δ = PL/(AE) יורד לרבע.'),
'In a stepped bar the internal force in each segment is found by…': (
 'Dans une barre à gradins, l’effort intérieur de chaque tronçon se trouve en…', 'En una barra escalonada, la fuerza interna de cada tramo se halla…',
 'في قضيب متدرّج تُستخرج القوة الداخلية في كل جزء بـ…', 'In un’asta a gradini la forza interna di ogni tratto si trova…', 'במוט מדורג הכוח הפנימי בכל קטע נמצא על ידי…'),
'cutting each segment and using equilibrium': ('coupant chaque tronçon et utilisant l’équilibre', 'cortando cada tramo y usando el equilibrio', 'قطع كل جزء واستخدام التوازن', 'tagliando ogni tratto e usando l’equilibrio', 'חיתוך כל קטע ושימוש בשיווי משקל'),
'dividing the load by the number of segments': ('divisant la charge par le nombre de tronçons', 'dividiendo la carga entre el número de tramos', 'قسمة الحمل على عدد الأجزاء', 'dividendo il carico per il numero di tratti', 'חלוקת העומס במספר הקטעים'),
'the largest area': ('la plus grande aire', 'el área mayor', 'أكبر مساحة', 'l’area più grande', 'השטח הגדול ביותר'),
'compatibility alone': ('la compatibilité seule', 'solo la compatibilidad', 'التوافق وحده', 'la sola congruenza', 'התאמה בלבד'),
'Cut through the segment and balance the free-body diagram of one side.': (
 'Coupez le tronçon et équilibrez le diagramme du corps libre d’un côté.', 'Corta el tramo y equilibra el diagrama de cuerpo libre de un lado.',
 'اقطع الجزء ووازن مخطط الجسم الحر لأحد الجانبين.', 'Taglia il tratto e bilancia il diagramma di corpo libero di un lato.', 'חתכו את הקטע ואזנו את תרשים הגוף החופשי של צד אחד.'),
'A stress concentration factor K means the peak stress at a hole or notch is…': (
 'Un coefficient de concentration de contrainte K signifie que la contrainte maximale près d’un trou ou d’une entaille est…',
 'Un factor de concentración de tensiones K significa que la tensión máxima en un agujero o entalla es…',
 'معامل تركّز الإجهاد K يعني أن الإجهاد الأقصى عند ثقب أو حزّ هو…',
 'Un fattore di concentrazione delle tensioni K significa che la tensione massima in un foro o intaglio è…',
 'מקדם ריכוז מאמצים K פירושו שהמאמץ המרבי ליד חור או חריץ הוא…'),
'K times the average': ('K fois la moyenne', 'K veces la media', 'K ضعف المتوسط', 'K volte la media', 'פי K מהממוצע'),
'the average divided by K': ('la moyenne divisée par K', 'la media dividida entre K', 'المتوسط مقسومًا على K', 'la media divisa per K', 'הממוצע חלקי K'),
'unchanged': ('inchangée', 'sin cambios', 'دون تغيير', 'invariata', 'ללא שינוי'),
'zero': ('nulle', 'cero', 'صفر', 'nulla', 'אפס'),
'σ_max = K σ_avg; K near 3 is typical for a small round hole in a wide plate.': (
 'σ_max = K σ_avg ; K proche de 3 est typique d’un petit trou rond dans une plaque large.', 'σ_max = K σ_avg; K cerca de 3 es típico de un agujero redondo pequeño en una placa ancha.',
 'σ_max = K σ_avg؛ وقيمة K قرب 3 نموذجية لثقب دائري صغير في صفيحة عريضة.', 'σ_max = K σ_avg; K vicino a 3 è tipico di un piccolo foro tondo in una piastra larga.',
 'σ_max = K σ_avg; ‏K קרוב ל-3 אופייני לחור עגול קטן בלוח רחב.'),
'A copper bar and a steel bar bonded side by side and heated together end up with stress in both.': (
 'Une barre de cuivre et une barre d’acier collées côte à côte et chauffées ensemble finissent toutes deux sous contrainte.',
 'Una barra de cobre y una de acero unidas lado a lado y calentadas juntas acaban ambas con tensión.',
 'قضيب نحاسي وقضيب فولاذي ملتصقان جنبًا إلى جنب ويُسخّنان معًا ينتهي كلاهما تحت إجهاد.',
 'Una barra di rame e una d’acciaio unite fianco a fianco e scaldate insieme finiscono entrambe sotto tensione.',
 'מוט נחושת ומוט פלדה מודבקים זה לצד זה ומחוממים יחד מסיימים שניהם תחת מאמץ.'),
'Copper wants to grow more than steel; each holds the other back, so one is in compression and the other in tension.': (
 'Le cuivre veut s’allonger plus que l’acier ; chacun retient l’autre, l’un est donc comprimé et l’autre tendu.',
 'El cobre quiere crecer más que el acero; cada uno frena al otro, así que uno queda a compresión y el otro a tracción.',
 'يميل النحاس إلى التمدد أكثر من الفولاذ؛ فيعيق كل منهما الآخر، فيكون أحدهما مضغوطًا والآخر مشدودًا.',
 'Il rame vuole allungarsi più dell’acciaio; ognuno trattiene l’altro, quindi uno è compresso e l’altro teso.',
 'נחושת רוצה להתארך יותר מפלדה; כל אחד מעכב את השני, כך שאחד בלחיצה והשני במתיחה.'),
'Compatibility for a bar fixed at both ends says…': (
 'La compatibilité d’une barre encastrée aux deux bouts dit que…', 'La compatibilidad de una barra empotrada en ambos extremos dice que…',
 'ينصّ التوافق لقضيب مثبّت من طرفيه على أن…', 'La congruenza per un’asta incastrata ai due estremi dice che…', 'תנאי ההתאמה למוט מרותק בשני קצותיו אומר ש…'),
'the total change in length is zero': ('la variation totale de longueur est nulle', 'el cambio total de longitud es cero', 'التغيّر الكلي في الطول صفر', 'la variazione totale di lunghezza è nulla', 'שינוי האורך הכולל הוא אפס'),
'the reactions are equal': ('les réactions sont égales', 'las reacciones son iguales', 'ردود الأفعال متساوية', 'le reazioni sono uguali', 'הריאקציות שוות'),
'the stress is zero': ('la contrainte est nulle', 'la tensión es cero', 'الإجهاد صفر', 'la tensione è nulla', 'המאמץ אפס'),
'the strain is constant': ('la déformation est constante', 'la deformación es constante', 'الانفعال ثابت', 'la deformazione è costante', 'העיבור קבוע'),
'Neither end can move, so the stretches of the pieces must add to zero.': (
 'Aucune extrémité ne peut bouger : les allongements des morceaux doivent donc avoir une somme nulle.', 'Ningún extremo puede moverse, así que los alargamientos de los trozos deben sumar cero.',
 'لا يستطيع أي طرف أن يتحرك، فيجب أن يكون مجموع استطالات القطع صفرًا.', 'Nessun estremo può muoversi, quindi gli allungamenti dei pezzi devono sommare a zero.',
 'אף קצה לא יכול לזוז, ולכן סכום ההתארכויות של החלקים חייב להיות אפס.'),
'The strain from a temperature change alone is…': (
 'La déformation due seulement à une variation de température est…', 'La deformación debida solo a un cambio de temperatura es…',
 'الانفعال الناتج عن تغيّر الحرارة وحده هو…', 'La deformazione dovuta solo a una variazione di temperatura è…', 'העיבור משינוי טמפרטורה בלבד הוא…'),
'ε_T = αΔT, with no stress if the bar is free.': (
 'ε_T = αΔT, sans contrainte si la barre est libre.', 'ε_T = αΔT, sin tensión si la barra está libre.', 'ε_T = αΔT، دون إجهاد إذا كان القضيب حرًّا.',
 'ε_T = αΔT, senza tensione se l’asta è libera.', 'ε_T = αΔT, ללא מאמץ אם המוט חופשי.'),
'A bar shortens 0.5 mm under load and lengthens 0.3 mm from heating. Its net change is…': (
 'Une barre se raccourcit de 0.5 mm sous charge et s’allonge de 0.3 mm à la chaleur. Sa variation nette est…',
 'Una barra se acorta 0.5 mm por la carga y se alarga 0.3 mm por el calor. Su cambio neto es…',
 'يقصر قضيب 0.5 mm تحت الحمل ويستطيل 0.3 mm بالتسخين. تغيّره الصافي…',
 'Un’asta si accorcia di 0.5 mm sotto carico e si allunga di 0.3 mm per il calore. La sua variazione netta è…',
 'מוט מתקצר ב-0.5 mm תחת עומס ומתארך ב-0.3 mm מחימום. השינוי נטו שלו…'),
'0.2 mm shorter': ('0.2 mm plus court', '0.2 mm más corta', 'أقصر بمقدار 0.2 mm', '0.2 mm più corta', 'קצר יותר ב-0.2 mm'),
'0.8 mm shorter': ('0.8 mm plus court', '0.8 mm más corta', 'أقصر بمقدار 0.8 mm', '0.8 mm più corta', 'קצר יותר ב-0.8 mm'),
'0.2 mm longer': ('0.2 mm plus long', '0.2 mm más larga', 'أطول بمقدار 0.2 mm', '0.2 mm più lunga', 'ארוך יותר ב-0.2 mm'),
'0.8 mm longer': ('0.8 mm plus long', '0.8 mm más larga', 'أطول بمقدار 0.8 mm', '0.8 mm più lunga', 'ארוך יותר ב-0.8 mm'),
'Add with signs: −0.5 + 0.3 = −0.2 mm.': ('Additionnez avec les signes : −0.5 + 0.3 = −0.2 mm.', 'Suma con signos: −0.5 + 0.3 = −0.2 mm.', 'اجمع مع الإشارات: −0.5 + 0.3 = −0.2 mm.', 'Somma con i segni: −0.5 + 0.3 = −0.2 mm.', 'חברו עם סימנים: −0.5 + 0.3 = −0.2 mm.'),
'Flexibility': ('Souplesse', 'Flexibilidad', 'المرونة (المطاوعة)', 'Cedevolezza', 'גמישות'),
'f = L/(AE): the stretch per newton': ('f = L/(AE) : l’allongement par newton', 'f = L/(AE): el alargamiento por newton', 'f = L/(AE): الاستطالة لكل نيوتن', 'f = L/(AE): l’allungamento per newton', 'f = L/(AE): ההתארכות לכל ניוטון'),
'Axial stiffness': ('Rigidité axiale', 'Rigidez axial', 'الجساءة المحورية', 'Rigidezza assiale', 'קשיחות צירית'),
'Statically indeterminate': ('Hyperstatique', 'Hiperestático', 'غير محدد استاتيكيًا', 'Iperstatico', 'לא מסוים סטטית'),
'More unknown reactions than equilibrium equations': (
 'Plus de réactions inconnues que d’équations d’équilibre', 'Más reacciones desconocidas que ecuaciones de equilibrio', 'ردود أفعال مجهولة أكثر من معادلات التوازن',
 'Più reazioni incognite che equazioni di equilibrio', 'יותר ריאקציות לא ידועות ממשוואות שיווי משקל'),
'Force–deformation law': ('Loi effort-déformation', 'Ley fuerza-deformación', 'قانون القوة والتشوه', 'Legge forza-deformazione', 'חוק כוח-עיוות'),
'Links each member’s force to its stretch: δ = PL/(AE)': (
 'Relie l’effort de chaque élément à son allongement : δ = PL/(AE)', 'Relaciona la fuerza de cada elemento con su alargamiento: δ = PL/(AE)',
 'يربط قوة كل عنصر باستطالته: δ = PL/(AE)', 'Collega la forza di ogni elemento al suo allungamento: δ = PL/(AE)', 'קושר את הכוח בכל איבר להתארכותו: δ = PL/(AE)'),
'Fixed–fixed bar with a load': ('Barre bi-encastrée chargée', 'Barra biempotrada con carga', 'قضيب مثبّت الطرفين تحت حمل', 'Asta doppiamente incastrata con carico', 'מוט מרותק-מרותק עם עומס'),
'Expansion joints': ('Joints de dilatation', 'Juntas de dilatación', 'فواصل التمدد', 'Giunti di dilatazione', 'מפרקי התפשטות'),
'Gaps that let bridges and rails grow without stress': (
 'Des jeux qui laissent ponts et rails s’allonger sans contrainte', 'Holguras que dejan crecer puentes y rieles sin tensión', 'فجوات تسمح للجسور والسكك بالتمدد دون إجهاد',
 'Giochi che lasciano allungare ponti e rotaie senza tensioni', 'מרווחים שמאפשרים לגשרים ולמסילות להתארך בלי מאמץ'),
'Partly restrained heating': ('Échauffement partiellement bloqué', 'Calentamiento con restricción parcial', 'تسخين مع تقييد جزئي', 'Riscaldamento parzialmente vincolato', 'חימום עם ריסון חלקי'),
'A gap or a flexible support lowers the stress below EαΔT': (
 'Un jeu ou un appui souple abaisse la contrainte sous EαΔT', 'Una holgura o un apoyo flexible bajan la tensión por debajo de EαΔT', 'الفجوة أو المسند المرن يخفض الإجهاد إلى أقل من EαΔT',
 'Un gioco o un vincolo cedevole abbassa la tensione sotto EαΔT', 'מרווח או תמיכה גמישה מורידים את המאמץ אל מתחת ל-EαΔT'),
'Closing a gap': ('Fermeture d’un jeu', 'Cierre de una holgura', 'إغلاق فجوة', 'Chiusura di un gioco', 'סגירת מרווח'),
'Free expansion until the gap closes; stress only after that': (
 'Dilatation libre jusqu’à la fermeture du jeu ; contrainte seulement ensuite', 'Dilatación libre hasta que se cierra la holgura; tensión solo después',
 'تمدد حر حتى تنغلق الفجوة؛ ولا إجهاد إلا بعد ذلك', 'Dilatazione libera finché il gioco si chiude; tensione solo dopo', 'התפשטות חופשית עד שהמרווח נסגר; מאמץ רק אחר כך'),
'Superposition for axial loads': ('Superposition pour les charges axiales', 'Superposición para cargas axiales', 'التراكب للأحمال المحورية', 'Sovrapposizione per carichi assiali', 'סופרפוזיציה לעומסים ציריים'),
'Add the stretches from each load (and from temperature) acting alone': (
 'Additionnez les allongements dus à chaque charge (et à la température) agissant seule', 'Suma los alargamientos de cada carga (y de la temperatura) actuando sola',
 'اجمع الاستطالات الناتجة عن كل حمل (وعن الحرارة) مؤثرًا وحده', 'Somma gli allungamenti dovuti a ogni carico (e alla temperatura) agente da solo', 'חברו את ההתארכויות מכל עומס (ומהטמפרטורה) הפועל לבדו'),
'Sign convention': ('Convention de signe', 'Convenio de signos', 'اصطلاح الإشارات', 'Convenzione dei segni', 'מוסכמת סימנים'),
'Tension and lengthening positive; compression and shortening negative': (
 'Traction et allongement positifs ; compression et raccourcissement négatifs', 'Tracción y alargamiento positivos; compresión y acortamiento negativos',
 'الشدّ والاستطالة موجبان؛ والضغط والقِصَر سالبان', 'Trazione e allungamento positivi; compressione e accorciamento negativi', 'מתיחה והתארכות חיוביות; לחיצה והתקצרות שליליות'),
'Steel α': ('α de l’acier', 'α del acero', 'α للفولاذ', 'α dell’acciaio', 'α של פלדה'),
'About 12 × 10⁻⁶ per °C': ('Environ 12 × 10⁻⁶ par °C', 'Unos 12 × 10⁻⁶ por °C', 'نحو 12 × 10⁻⁶ لكل °C', 'Circa 12 × 10⁻⁶ per °C', 'כ-12 × 10⁻⁶ לכל °C'),
'Aluminum α': ('α de l’aluminium', 'α del aluminio', 'α للألومنيوم', 'α dell’alluminio', 'α של אלומיניום'),
'About 23 × 10⁻⁶ per °C': ('Environ 23 × 10⁻⁶ par °C', 'Unos 23 × 10⁻⁶ por °C', 'نحو 23 × 10⁻⁶ لكل °C', 'Circa 23 × 10⁻⁶ per °C', 'כ-23 × 10⁻⁶ לכל °C'),
'Hole in a wide plate': ('Trou dans une plaque large', 'Agujero en una placa ancha', 'ثقب في صفيحة عريضة', 'Foro in una piastra larga', 'חור בלוח רחב'),
'Peak stress about 3 times the average': ('Contrainte maximale d’environ 3 fois la moyenne', 'Tensión máxima de unas 3 veces la media', 'الإجهاد الأقصى نحو 3 أضعاف المتوسط', 'Tensione massima circa 3 volte la media', 'מאמץ מרבי כפי 3 מהממוצע'),
'Bimetal members': ('Éléments bimétalliques', 'Elementos bimetálicos', 'العناصر ثنائية المعدن', 'Elementi bimetallici', 'איברים דו-מתכתיים'),
'Different α: heating puts one material in tension and the other in compression': (
 'α différents : l’échauffement tend un matériau et comprime l’autre', 'α distintos: el calor pone un material a tracción y el otro a compresión',
 'اختلاف α: يضع التسخين إحدى المادتين تحت شدّ والأخرى تحت ضغط', 'α diversi: il calore mette un materiale in trazione e l’altro in compressione', 'α שונים: חימום מכניס חומר אחד למתיחה ואת השני ללחיצה'),
'Force–deformation relationships and static indeterminacy, worked in the lecture notes.': (
 'Relations effort-déformation et hyperstaticité, traitées dans les notes de cours.', 'Relaciones fuerza-deformación e hiperestaticidad, resueltas en los apuntes.',
 'علاقات القوة والتشوه وعدم التحديد الاستاتيكي، مشروحة في ملاحظات المحاضرة.', 'Relazioni forza-deformazione e iperstaticità, svolte negli appunti delle lezioni.', 'קשרי כוח-עיוות ואי-מסוימות סטטית, פתורים בסיכומי ההרצאה.'),
'Expansion coefficients and thermal stress.': ('Coefficients de dilatation et contraintes thermiques.', 'Coeficientes de dilatación y tensión térmica.', 'معاملات التمدد والإجهاد الحراري.', 'Coefficienti di dilatazione e tensioni termiche.', 'מקדמי התפשטות ומאמץ תרמי.'),
}
