"""Mechanics of Materials translation pass (Dec 17 2026): Unit 2. English -> (fr, es, ar, it, he)."""
TR = {
'Strain and Material Behavior: Hooke’s Law, Poisson’s Ratio and the Stress–Strain Curve': (
 'Déformation et comportement des matériaux : loi de Hooke, coefficient de Poisson et courbe contrainte-déformation',
 'Deformación y comportamiento de los materiales: ley de Hooke, coeficiente de Poisson y curva tensión-deformación',
 'الانفعال وسلوك المواد: قانون هوك ونسبة بواسون ومنحنى الإجهاد والانفعال',
 'Deformazione e comportamento dei materiali: legge di Hooke, coefficiente di Poisson e curva tensione-deformazione',
 'עיבור והתנהגות חומרים: חוק הוק, מקדם פואסון ועקומת מאמץ-עיבור'),
'Reading the stress–strain diagram: elastic range, yield, ultimate and fracture.': (
 'Lire le diagramme contrainte-déformation : domaine élastique, limite d’élasticité, résistance maximale et rupture.',
 'Leer el diagrama tensión-deformación: zona elástica, fluencia, tensión última y rotura.',
 'قراءة مخطط الإجهاد والانفعال: المدى المرن والخضوع والإجهاد الأقصى والكسر.',
 'Leggere il diagramma tensione-deformazione: campo elastico, snervamento, rottura massima e frattura.',
 'קריאת דיאגרמת מאמץ-עיבור: התחום האלסטי, כניעה, מאמץ מרבי ושבר.'),
'Find the stress first (σ = P/A or τ = V/A) and check it is below the yield stress, so the material is still elastic.': (
 'Trouvez d’abord la contrainte (σ = P/A ou τ = V/A) et vérifiez qu’elle est sous la limite d’élasticité : le matériau reste élastique.',
 'Halla primero la tensión (σ = P/A o τ = V/A) y comprueba que está por debajo del límite elástico, para que el material siga siendo elástico.',
 'جد الإجهاد أولًا (σ = P/A أو τ = V/A) وتحقق من أنه أقل من إجهاد الخضوع، لتبقى المادة مرنة.',
 'Trova prima la tensione (σ = P/A o τ = V/A) e verifica che sia sotto lo snervamento, così il materiale resta elastico.',
 'מצאו קודם את המאמץ (σ = P/A או τ = V/A) ובדקו שהוא מתחת למאמץ הכניעה, כך שהחומר עדיין אלסטי.'),
'Use Hooke’s law for the strain: ε = σ/E along the load, γ = τ/G in shear.': (
 'Utilisez la loi de Hooke pour la déformation : ε = σ/E selon la charge, γ = τ/G en cisaillement.',
 'Usa la ley de Hooke para la deformación: ε = σ/E en la dirección de la carga, γ = τ/G en cortante.',
 'استخدم قانون هوك للانفعال: ε = σ/E على امتداد الحمل، وγ = τ/G في القص.',
 'Usa la legge di Hooke per la deformazione: ε = σ/E lungo il carico, γ = τ/G a taglio.',
 'השתמשו בחוק הוק לעיבור: ε = σ/E לאורך העומס, γ = τ/G בגזירה.'),
'Get the change in length from the strain: δ = εL (and the change in width from the lateral strain −νε times the width).': (
 'Déduisez l’allongement de la déformation : δ = εL (et la variation de largeur de la déformation latérale −νε fois la largeur).',
 'Obtén el cambio de longitud a partir de la deformación: δ = εL (y el cambio de ancho con la deformación lateral −νε por el ancho).',
 'استخرج تغيّر الطول من الانفعال: δ = εL (وتغيّر العرض من الانفعال الجانبي −νε مضروبًا في العرض).',
 'Ricava la variazione di lunghezza dalla deformazione: δ = εL (e quella di larghezza dalla deformazione laterale −νε per la larghezza).',
 'קבלו את שינוי האורך מהעיבור: δ = εL ‏(ואת שינוי הרוחב מהעיבור הצידי −νε כפול הרוחב).'),
'Relate the three elastic constants when you need the third: G = E/[2(1 + ν)].': (
 'Reliez les trois constantes élastiques quand il vous faut la troisième : G = E/[2(1 + ν)].',
 'Relaciona las tres constantes elásticas cuando necesites la tercera: G = E/[2(1 + ν)].',
 'اربط الثوابت المرنة الثلاثة عندما تحتاج الثالث: G = E/[2(1 + ν)].',
 'Collega le tre costanti elastiche quando ti serve la terza: G = E/[2(1 + ν)].',
 'קשרו בין שלושת הקבועים האלסטיים כשצריך את השלישי: G = E/[2(1 + ν)].'),
'Check the size: steel strains are about 10⁻³ at working stress, so a strain near 1 means a lost factor of 10³ in the units.': (
 'Vérifiez l’ordre de grandeur : en service, l’acier se déforme d’environ 10⁻³ ; une déformation proche de 1 signale un facteur 10³ perdu dans les unités.',
 'Comprueba el tamaño: el acero se deforma unos 10⁻³ en servicio, así que una deformación cercana a 1 indica un factor 10³ perdido en las unidades.',
 'تحقّق من المقدار: انفعالات الفولاذ نحو 10⁻³ عند إجهاد التشغيل، فانفعال قريب من 1 يعني ضياع عامل 10³ في الوحدات.',
 'Controlla l’ordine di grandezza: in esercizio l’acciaio si deforma circa 10⁻³, quindi una deformazione vicina a 1 indica un fattore 10³ perso nelle unità.',
 'בדקו את הגודל: עיבורים בפלדה הם כ-10⁻³ במאמץ עבודה, כך שעיבור קרוב ל-1 מעיד על פקטור 10³ שאבד ביחידות.'),
'A 10 mm steel rod, 2 m long, carries 20 kN in tension. With E = 200 GPa, find the stress and how much the rod stretches.': (
 'Une tige d’acier de 10 mm, longue de 2 m, porte 20 kN en traction. Avec E = 200 GPa, trouvez la contrainte et l’allongement de la tige.',
 'Una barra de acero de 10 mm y 2 m de largo soporta 20 kN a tracción. Con E = 200 GPa, halla la tensión y cuánto se alarga.',
 'قضيب فولاذي قطره 10 mm وطوله 2 m يحمل 20 kN شدًّا. مع E = 200 GPa، جد الإجهاد ومقدار استطالة القضيب.',
 'Una barra d’acciaio da 10 mm, lunga 2 m, porta 20 kN a trazione. Con E = 200 GPa, trova la tensione e di quanto si allunga.',
 'מוט פלדה בקוטר 10 mm ובאורך 2 m נושא 20 kN במתיחה. עם E = 200 GPa, מצאו את המאמץ ובכמה המוט מתארך.'),
'Find σ first, then ε = σ/E, then δ = εL with L in mm.': (
 'Trouvez σ d’abord, puis ε = σ/E, puis δ = εL avec L en mm.', 'Halla primero σ, luego ε = σ/E y después δ = εL con L en mm.',
 'جد σ أولًا، ثم ε = σ/E، ثم δ = εL مع L بوحدة mm.', 'Trova prima σ, poi ε = σ/E, poi δ = εL con L in mm.', 'מצאו קודם את σ, אחר כך ε = σ/E, ואז δ = εL עם L ב-mm.'),
'σ = 254.6 MPa and δ = 2.55 mm (check that 254.6 MPa is below this steel’s yield stress before trusting Hooke’s law)': (
 'σ = 254.6 MPa et δ = 2.55 mm (vérifiez que 254.6 MPa est sous la limite d’élasticité de cet acier avant de vous fier à la loi de Hooke)',
 'σ = 254.6 MPa y δ = 2.55 mm (comprueba que 254.6 MPa está por debajo del límite elástico de este acero antes de confiar en la ley de Hooke)',
 'σ = 254.6 MPa وδ = 2.55 mm (تحقّق من أن 254.6 MPa أقل من إجهاد خضوع هذا الفولاذ قبل الاعتماد على قانون هوك)',
 'σ = 254.6 MPa e δ = 2.55 mm (verifica che 254.6 MPa sia sotto lo snervamento di questo acciaio prima di fidarti della legge di Hooke)',
 'σ = 254.6 MPa ו-δ = 2.55 mm ‏(בדקו ש-254.6 MPa נמוך ממאמץ הכניעה של הפלדה הזו לפני שסומכים על חוק הוק)'),
'Divide each E by its density: E/ρ.': (
 'Divisez chaque E par sa masse volumique : E/ρ.', 'Divide cada E por su densidad: E/ρ.', 'اقسم كل E على كثافته: E/ρ.', 'Dividi ogni E per la sua densità: E/ρ.', 'חלקו כל E בצפיפות שלו: E/ρ.'),
'Elongation at break = (final length − gauge length)/gauge length.': (
 'Allongement à la rupture = (longueur finale − longueur de mesure)/longueur de mesure.', 'Alargamiento a la rotura = (longitud final − longitud calibrada)/longitud calibrada.',
 'الاستطالة عند الكسر = (الطول النهائي − طول القياس)/طول القياس.', 'Allungamento a rottura = (lunghezza finale − lunghezza di misura)/lunghezza di misura.',
 'התארכות בשבר = (אורך סופי − אורך מדידה)/אורך מדידה.'),
'u_r = σ_Y²/(2E); keep both in MPa.': (
 'u_r = σ_Y²/(2E) ; gardez les deux en MPa.', 'u_r = σ_Y²/(2E); deja ambos en MPa.', 'u_r = σ_Y²/(2E)؛ أبقِ الاثنين بوحدة MPa.', 'u_r = σ_Y²/(2E); tieni entrambi in MPa.', 'u_r = σ_Y²/(2E); השאירו את שניהם ב-MPa.'),
'Multiply the mileage by 1.06 and by 1.08.': (
 'Multipliez la consommation (en mpg) par 1.06 et par 1.08.', 'Multiplica el rendimiento (en mpg) por 1.06 y por 1.08.', 'اضرب المسافة لكل غالون (mpg) في 1.06 وفي 1.08.',
 'Moltiplica la percorrenza (in mpg) per 1.06 e per 1.08.', 'הכפילו את התצרוכת (ב-mpg) ב-1.06 וב-1.08.'),
'A 250 mm gauge length stretches 0.5 mm. The normal strain is…': (
 'Une longueur de mesure de 250 mm s’allonge de 0.5 mm. La déformation normale est…', 'Una longitud calibrada de 250 mm se alarga 0.5 mm. La deformación normal es…',
 'طول قياس قدره 250 mm يستطيل 0.5 mm. الانفعال العمودي هو…', 'Una lunghezza di misura di 250 mm si allunga di 0.5 mm. La deformazione normale è…', 'אורך מדידה של 250 mm מתארך ב-0.5 mm. העיבור הנורמלי הוא…'),
'A stress of 200 MPa gives a strain of 0.001. E is…': (
 'Une contrainte de 200 MPa donne une déformation de 0.001. E vaut…', 'Una tensión de 200 MPa da una deformación de 0.001. E es…', 'إجهاد قدره 200 MPa يعطي انفعالًا قدره 0.001. قيمة E…',
 'Una tensione di 200 MPa dà una deformazione di 0.001. E vale…', 'מאמץ של 200 MPa נותן עיבור של 0.001. ‏E הוא…'),
'With ν = 0.3, an axial strain of 0.002 gives a lateral strain of…': (
 'Avec ν = 0.3, une déformation axiale de 0.002 donne une déformation latérale de…', 'Con ν = 0.3, una deformación axial de 0.002 da una deformación lateral de…',
 'مع ν = 0.3، يعطي انفعال محوري قدره 0.002 انفعالًا جانبيًا قدره…', 'Con ν = 0.3, una deformazione assiale di 0.002 dà una deformazione laterale di…', 'עם ν = 0.3, עיבור צירי של 0.002 נותן עיבור צידי של…'),
'ε_lat = −0.3 × 0.002': ('ε_lat = −0.3 × 0.002',) * 5,
'An aluminum alloy has E = 70 GPa and ν = 0.33. Its shear modulus is about…': (
 'Un alliage d’aluminium a E = 70 GPa et ν = 0.33. Son module de cisaillement vaut environ…', 'Una aleación de aluminio tiene E = 70 GPa y ν = 0.33. Su módulo de cortante es de unos…',
 'سبيكة ألومنيوم لها E = 70 GPa وν = 0.33. معامل القص لها نحو…', 'Una lega di alluminio ha E = 70 GPa e ν = 0.33. Il suo modulo di taglio è circa…', 'לסגסוגת אלומיניום E = 70 GPa ו-ν = 0.33. מודול הגזירה שלה בערך…'),
'A shear stress of 40 MPa in steel (G = 80 GPa) gives a shear strain of…': (
 'Une contrainte de cisaillement de 40 MPa dans l’acier (G = 80 GPa) donne une distorsion de…', 'Una tensión cortante de 40 MPa en acero (G = 80 GPa) da una deformación angular de…',
 'إجهاد قص قدره 40 MPa في الفولاذ (G = 80 GPa) يعطي انفعال قص قدره…', 'Una tensione tangenziale di 40 MPa nell’acciaio (G = 80 GPa) dà uno scorrimento di…', 'מאמץ גזירה של 40 MPa בפלדה (G = 80 GPa) נותן עיבור גזירה של…'),
'A 10 mm steel rod, 2 m long, carries 20 kN (E = 200 GPa). It stretches about…': (
 'Une tige d’acier de 10 mm, longue de 2 m, porte 20 kN (E = 200 GPa). Elle s’allonge d’environ…', 'Una barra de acero de 10 mm y 2 m de largo soporta 20 kN (E = 200 GPa). Se alarga unos…',
 'قضيب فولاذي قطره 10 mm وطوله 2 m يحمل 20 kN ‏(E = 200 GPa). يستطيل نحو…', 'Una barra d’acciaio da 10 mm, lunga 2 m, porta 20 kN (E = 200 GPa). Si allunga di circa…', 'מוט פלדה בקוטר 10 mm ובאורך 2 m נושא 20 kN ‏(E = 200 GPa). הוא מתארך בערך…'),
'In the elastic range a part returns to its original length when the load is removed.': (
 'Dans le domaine élastique, une pièce reprend sa longueur initiale quand on retire la charge.', 'En la zona elástica una pieza recupera su longitud original al quitar la carga.',
 'في المدى المرن تعود القطعة إلى طولها الأصلي عند إزالة الحمل.', 'Nel campo elastico un pezzo torna alla lunghezza iniziale quando si toglie il carico.', 'בתחום האלסטי חלק חוזר לאורכו המקורי כשמסירים את העומס.'),
'Elastic deformation is fully recovered; plastic deformation is not.': (
 'La déformation élastique est entièrement récupérée ; la déformation plastique ne l’est pas.', 'La deformación elástica se recupera por completo; la plástica no.',
 'يُسترد التشوه المرن كاملًا، أما التشوه اللدن فلا.', 'La deformazione elastica si recupera del tutto; quella plastica no.', 'עיוות אלסטי חוזר במלואו; עיוות פלסטי לא.'),
'The ultimate stress is always lower than the yield stress.': (
 'La résistance maximale est toujours inférieure à la limite d’élasticité.', 'La tensión última siempre es menor que el límite elástico.',
 'الإجهاد الأقصى دائمًا أقل من إجهاد الخضوع.', 'La tensione di rottura è sempre minore di quella di snervamento.', 'המאמץ המרבי תמיד נמוך ממאמץ הכניעה.'),
'A ductile metal hardens after yield and reaches its ultimate stress later.': (
 'Un métal ductile s’écrouit après la limite d’élasticité et atteint sa résistance maximale plus tard.', 'Un metal dúctil se endurece tras la fluencia y alcanza su tensión última después.',
 'يتصلّد المعدن المطيل بعد الخضوع ويبلغ إجهاده الأقصى لاحقًا.', 'Un metallo duttile si incrudisce dopo lo snervamento e raggiunge la tensione di rottura più tardi.', 'מתכת משיכה מתקשה אחרי הכניעה ומגיעה למאמץ המרבי שלה מאוחר יותר.'),
'The 0.2% offset method is used to find…': (
 'La méthode du décalage de 0.2% sert à trouver…', 'El método del desplazamiento del 0.2% sirve para hallar…', 'تُستخدم طريقة الإزاحة 0.2% لإيجاد…',
 'Il metodo dello scostamento dello 0.2% serve a trovare…', 'שיטת ההיסט של 0.2% משמשת למציאת…'),
'the yield stress of a metal with no sharp yield point': (
 'la limite d’élasticité d’un métal sans palier net', 'el límite elástico de un metal sin punto de fluencia nítido', 'إجهاد خضوع معدن ليس له نقطة خضوع واضحة',
 'lo snervamento di un metallo senza un punto di snervamento netto', 'מאמץ הכניעה של מתכת ללא נקודת כניעה חדה'),
'Young’s modulus': ('le module d’Young', 'el módulo de Young', 'معامل يونغ', 'il modulo di Young', 'מודול יאנג'),
'Poisson’s ratio': ('le coefficient de Poisson', 'el coeficiente de Poisson', 'نسبة بواسون', 'il coefficiente di Poisson', 'מקדם פואסון'),
'the fracture stress': ('la contrainte de rupture', 'la tensión de rotura', 'إجهاد الكسر', 'la tensione di frattura', 'מאמץ השבר'),
'Draw a line of slope E from ε = 0.002; where it meets the curve is the yield stress.': (
 'Tracez une droite de pente E depuis ε = 0.002 ; son intersection avec la courbe donne la limite d’élasticité.', 'Traza una recta de pendiente E desde ε = 0.002; donde corta la curva está el límite elástico.',
 'ارسم خطًا ميله E من ε = 0.002؛ حيث يلتقي بالمنحنى يكون إجهاد الخضوع.', 'Traccia una retta di pendenza E da ε = 0.002; dove incontra la curva c’è lo snervamento.',
 'שרטטו קו בשיפוע E מ-ε = 0.002; היכן שהוא פוגש את העקומה נמצא מאמץ הכניעה.'),
'A material that stretches a lot before it breaks is…': (
 'Un matériau qui s’allonge beaucoup avant de rompre est…', 'Un material que se alarga mucho antes de romperse es…', 'المادة التي تستطيل كثيرًا قبل أن تنكسر هي…',
 'Un materiale che si allunga molto prima di rompersi è…', 'חומר שמתארך הרבה לפני שהוא נשבר הוא…'),
'ductile': ('ductile', 'dúctil', 'مطيلة', 'duttile', 'משיך'),
'brittle': ('fragile', 'frágil', 'هشّة', 'fragile', 'פריך'),
'elastic only': ('élastique seulement', 'solo elástico', 'مرنة فقط', 'solo elastico', 'אלסטי בלבד'),
'anisotropic': ('anisotrope', 'anisótropo', 'متباينة الخواص', 'anisotropo', 'אנאיזוטרופי'),
'Steel and aluminum are ductile; cast iron and glass are brittle.': (
 'L’acier et l’aluminium sont ductiles ; la fonte et le verre sont fragiles.', 'El acero y el aluminio son dúctiles; la fundición y el vidrio son frágiles.',
 'الفولاذ والألومنيوم مطيلان؛ والحديد الزهر والزجاج هشّان.', 'Acciaio e alluminio sono duttili; ghisa e vetro sono fragili.', 'פלדה ואלומיניום משיכים; ברזל יצוק וזכוכית פריכים.'),
'Necking happens…': ('La striction se produit…', 'La estricción ocurre…', 'يحدث التخصّر…', 'La strizione avviene…', 'היצרות מתרחשת…'),
'after the ultimate stress': ('après la résistance maximale', 'después de la tensión última', 'بعد الإجهاد الأقصى', 'dopo la tensione di rottura', 'אחרי המאמץ המרבי'),
'before yield': ('avant la limite d’élasticité', 'antes de la fluencia', 'قبل الخضوع', 'prima dello snervamento', 'לפני הכניעה'),
'only in compression': ('seulement en compression', 'solo a compresión', 'في الضغط فقط', 'solo a compressione', 'רק בלחיצה'),
'in brittle materials': ('dans les matériaux fragiles', 'en materiales frágiles', 'في المواد الهشّة', 'nei materiali fragili', 'בחומרים פריכים'),
'Past the ultimate stress the cross-section narrows locally and the engineering stress falls.': (
 'Au-delà de la résistance maximale, la section se rétrécit localement et la contrainte nominale diminue.', 'Pasada la tensión última, la sección se estrecha localmente y la tensión ingenieril cae.',
 'بعد الإجهاد الأقصى يضيق المقطع موضعيًا ويهبط الإجهاد الهندسي.', 'Oltre la tensione di rottura la sezione si restringe localmente e la tensione nominale cala.', 'אחרי המאמץ המרבי החתך מצטמצם מקומית והמאמץ ההנדסי יורד.'),
'A 20 mm bar with ν = 0.3 has an axial strain of 0.001. Its diameter changes by…': (
 'Une barre de 20 mm avec ν = 0.3 a une déformation axiale de 0.001. Son diamètre varie de…', 'Una barra de 20 mm con ν = 0.3 tiene una deformación axial de 0.001. Su diámetro cambia…',
 'قضيب قطره 20 mm مع ν = 0.3 انفعاله المحوري 0.001. يتغير قطره بمقدار…', 'Una barra da 20 mm con ν = 0.3 ha una deformazione assiale di 0.001. Il suo diametro varia di…', 'למוט בקוטר 20 mm עם ν = 0.3 עיבור צירי של 0.001. הקוטר שלו משתנה ב…'),
'Poisson’s ratio for ordinary materials lies between 0 and 0.5.': (
 'Le coefficient de Poisson des matériaux courants est compris entre 0 et 0.5.', 'El coeficiente de Poisson de los materiales comunes está entre 0 y 0.5.',
 'نسبة بواسون للمواد العادية بين 0 و0.5.', 'Il coefficiente di Poisson dei materiali comuni è compreso tra 0 e 0.5.', 'מקדם פואסון של חומרים רגילים הוא בין 0 ל-0.5.'),
'Most metals are near 0.3; rubber approaches 0.5.': (
 'La plupart des métaux sont proches de 0.3 ; le caoutchouc approche 0.5.', 'La mayoría de los metales rondan 0.3; el caucho se acerca a 0.5.',
 'معظم المعادن قريبة من 0.3؛ ويقترب المطاط من 0.5.', 'La maggior parte dei metalli è vicina a 0.3; la gomma si avvicina a 0.5.', 'רוב המתכות קרובות ל-0.3; גומי מתקרב ל-0.5.'),
'Strain has the units…': ('La déformation a pour unités…', 'La deformación tiene unidades de…', 'وحدات الانفعال هي…', 'La deformazione ha per unità…', 'היחידות של עיבור הן…'),
'none (mm/mm)': ('aucune (mm/mm)', 'ninguna (mm/mm)', 'لا وحدة (mm/mm)', 'nessuna (mm/mm)', 'ללא יחידות (mm/mm)'),
'It is a length over a length.': ('C’est une longueur sur une longueur.', 'Es una longitud entre una longitud.', 'إنه طول على طول.', 'È una lunghezza su una lunghezza.', 'זה אורך חלקי אורך.'),
'The area under the elastic part of the stress–strain curve is the…': (
 'L’aire sous la partie élastique de la courbe contrainte-déformation est le…', 'El área bajo la parte elástica de la curva tensión-deformación es el…',
 'المساحة تحت الجزء المرن من منحنى الإجهاد والانفعال هي…', 'L’area sotto la parte elastica della curva tensione-deformazione è il…', 'השטח מתחת לחלק האלסטי של עקומת מאמץ-עיבור הוא…'),
'modulus of resilience': ('module de résilience', 'módulo de resiliencia', 'معامل الرجوعية', 'modulo di resilienza', 'מודול החוסן'),
'modulus of toughness': ('module de ténacité', 'módulo de tenacidad', 'معامل المتانة', 'modulo di tenacità', 'מודול הקשיחות'),
'yield stress': ('limite d’élasticité', 'límite elástico', 'إجهاد الخضوع', 'tensione di snervamento', 'מאמץ כניעה'),
'shear modulus': ('module de cisaillement', 'módulo de cortante', 'معامل القص', 'modulo di taglio', 'מודול גזירה'),
'Strain energy per unit volume stored up to yield: σ_Y²/(2E).': (
 'Énergie de déformation par unité de volume stockée jusqu’à la limite d’élasticité : σ_Y²/(2E).', 'Energía de deformación por unidad de volumen almacenada hasta la fluencia: σ_Y²/(2E).',
 'طاقة الانفعال لكل وحدة حجم المختزنة حتى الخضوع: σ_Y²/(2E).', 'Energia di deformazione per unità di volume immagazzinata fino allo snervamento: σ_Y²/(2E).', 'אנרגיית עיבור ליחידת נפח הנאגרת עד הכניעה: σ_Y²/(2E).'),
'Doubling the load on an elastic bar (same bar) changes its stretch by a factor of…': (
 'Doubler la charge sur une barre élastique (même barre) multiplie son allongement par…', 'Duplicar la carga sobre una barra elástica (la misma) multiplica su alargamiento por…',
 'مضاعفة الحمل على قضيب مرن (القضيب نفسه) تغيّر استطالته بمعامل…', 'Raddoppiare il carico su una barra elastica (la stessa) moltiplica il suo allungamento per…', 'הכפלת העומס על מוט אלסטי (אותו מוט) משנה את ההתארכות שלו פי…'),
'δ = PL/(AE) is proportional to P.': ('δ = PL/(AE) est proportionnel à P.', 'δ = PL/(AE) es proporcional a P.', 'δ = PL/(AE) يتناسب مع P.', 'δ = PL/(AE) è proporzionale a P.', 'δ = PL/(AE) פרופורציוני ל-P.'),
'Shear strain': ('Distorsion', 'Deformación angular', 'انفعال القص', 'Scorrimento angolare', 'עיבור גזירה'),
'The change in a right angle, in radians: γ': (
 'La variation d’un angle droit, en radians : γ', 'El cambio de un ángulo recto, en radianes: γ', 'التغيّر في زاوية قائمة بالراديان: γ', 'La variazione di un angolo retto, in radianti: γ', 'השינוי בזווית ישרה, ברדיאנים: γ'),
'Hooke’s law in shear': ('Loi de Hooke en cisaillement', 'Ley de Hooke en cortante', 'قانون هوك في القص', 'Legge di Hooke a taglio', 'חוק הוק בגזירה'),
'Volume change in tension': ('Variation de volume en traction', 'Cambio de volumen a tracción', 'تغيّر الحجم في الشدّ', 'Variazione di volume a trazione', 'שינוי נפח במתיחה'),
'Proportional limit': ('Limite de proportionnalité', 'Límite de proporcionalidad', 'حد التناسب', 'Limite di proporzionalità', 'גבול היחסיות'),
'The highest stress at which σ is still proportional to ε': (
 'La plus grande contrainte pour laquelle σ reste proportionnelle à ε', 'La mayor tensión a la que σ sigue siendo proporcional a ε', 'أعلى إجهاد يبقى عنده σ متناسبًا مع ε',
 'La tensione più alta alla quale σ è ancora proporzionale a ε', 'המאמץ הגבוה ביותר שבו σ עדיין פרופורציוני ל-ε'),
'Elastic region': ('Domaine élastique', 'Zona elástica', 'المنطقة المرنة', 'Campo elastico', 'התחום האלסטי'),
'Stress proportional to strain; unloading returns the part to its length': (
 'Contrainte proportionnelle à la déformation ; au déchargement, la pièce reprend sa longueur', 'Tensión proporcional a la deformación; al descargar, la pieza recupera su longitud',
 'الإجهاد متناسب مع الانفعال؛ وإزالة الحمل تعيد القطعة إلى طولها', 'Tensione proporzionale alla deformazione; scaricando, il pezzo torna alla sua lunghezza', 'מאמץ פרופורציוני לעיבור; פריקה מחזירה את החלק לאורכו'),
'Plastic region': ('Domaine plastique', 'Zona plástica', 'المنطقة اللدنة', 'Campo plastico', 'התחום הפלסטי'),
'Past yield: part of the strain stays when the load comes off': (
 'Au-delà de la limite d’élasticité : une partie de la déformation reste après déchargement', 'Pasada la fluencia: parte de la deformación queda al quitar la carga',
 'بعد الخضوع: يبقى جزء من الانفعال عند إزالة الحمل', 'Oltre lo snervamento: parte della deformazione resta quando si toglie il carico', 'אחרי הכניעה: חלק מהעיבור נשאר כשהעומס מוסר'),
'0.2% offset yield': ('Limite d’élasticité à 0.2%', 'Límite elástico al 0.2%', 'إجهاد الخضوع بإزاحة 0.2%', 'Snervamento allo 0.2%', 'כניעה בהיסט 0.2%'),
'Line of slope E from ε = 0.002; its crossing with the curve': (
 'Droite de pente E depuis ε = 0.002 ; son intersection avec la courbe', 'Recta de pendiente E desde ε = 0.002; su corte con la curva', 'خط ميله E من ε = 0.002؛ نقطة تقاطعه مع المنحنى',
 'Retta di pendenza E da ε = 0.002; la sua intersezione con la curva', 'קו בשיפוע E מ-ε = 0.002; נקודת החיתוך שלו עם העקומה'),
'Strain hardening': ('Écrouissage', 'Endurecimiento por deformación', 'التصلّد بالانفعال', 'Incrudimento', 'התקשות עיבור'),
'After yield, more stress is needed to keep straining a ductile metal': (
 'Après la limite d’élasticité, il faut plus de contrainte pour continuer à déformer un métal ductile', 'Tras la fluencia, hace falta más tensión para seguir deformando un metal dúctil',
 'بعد الخضوع يلزم إجهاد أكبر لمواصلة تشويه معدن مطيل', 'Dopo lo snervamento serve più tensione per continuare a deformare un metallo duttile', 'אחרי הכניעה צריך יותר מאמץ כדי להמשיך לעוות מתכת משיכה'),
'Necking': ('Striction', 'Estricción', 'التخصّر', 'Strizione', 'היצרות'),
'Local narrowing after the ultimate stress, just before fracture': (
 'Rétrécissement local après la résistance maximale, juste avant la rupture', 'Estrechamiento local tras la tensión última, justo antes de la rotura',
 'تضيّق موضعي بعد الإجهاد الأقصى، قبيل الكسر مباشرة', 'Restringimento locale dopo la tensione di rottura, appena prima della frattura', 'היצרות מקומית אחרי המאמץ המרבי, ממש לפני השבר'),
'Ductile vs brittle': ('Ductile ou fragile', 'Dúctil frente a frágil', 'مطيل مقابل هشّ', 'Duttile o fragile', 'משיך מול פריך'),
'Ductile: large strain before fracture. Brittle: little or none': (
 'Ductile : grande déformation avant rupture. Fragile : peu ou pas', 'Dúctil: gran deformación antes de la rotura. Frágil: poca o ninguna',
 'المطيل: انفعال كبير قبل الكسر. الهشّ: قليل أو لا شيء', 'Duttile: grande deformazione prima della frattura. Fragile: poca o nessuna', 'משיך: עיבור גדול לפני השבר. פריך: מעט או בכלל לא'),
'Modulus of resilience': ('Module de résilience', 'Módulo de resiliencia', 'معامل الرجوعية', 'Modulo di resilienza', 'מודול החוסן'),
'Modulus of toughness': ('Module de ténacité', 'Módulo de tenacidad', 'معامل المتانة', 'Modulo di tenacità', 'מודול הקשיחות'),
'The whole area under the stress–strain curve, to fracture': (
 'Toute l’aire sous la courbe contrainte-déformation, jusqu’à la rupture', 'Toda el área bajo la curva tensión-deformación, hasta la rotura',
 'كامل المساحة تحت منحنى الإجهاد والانفعال حتى الكسر', 'Tutta l’area sotto la curva tensione-deformazione, fino alla frattura', 'כל השטח מתחת לעקומת מאמץ-עיבור, עד השבר'),
'Stretch of a bar': ('Allongement d’une barre', 'Alargamiento de una barra', 'استطالة قضيب', 'Allungamento di una barra', 'התארכות מוט'),
'Typical E': ('E typique', 'E típico', 'قيم E النموذجية', 'E tipico', 'ערכי E אופייניים'),
'Steel about 200 GPa, aluminum about 70 GPa': (
 'Acier environ 200 GPa, aluminium environ 70 GPa', 'Acero unos 200 GPa, aluminio unos 70 GPa', 'الفولاذ نحو 200 GPa، والألومنيوم نحو 70 GPa',
 'Acciaio circa 200 GPa, alluminio circa 70 GPa', 'פלדה כ-200 GPa, אלומיניום כ-70 GPa'),
'Stretch springs and see force grow in proportion to extension.': (
 'Étirez des ressorts et voyez la force croître proportionnellement à l’allongement.', 'Estira resortes y mira cómo la fuerza crece en proporción al alargamiento.',
 'شُدّ النوابض وشاهد القوة تزداد بالتناسب مع الاستطالة.', 'Allunga delle molle e guarda la forza crescere in proporzione all’allungamento.', 'מתחו קפיצים וראו את הכוח גדל ביחס להתארכות.'),
'Lecture 8 covers uniaxial loading and material properties.': (
 'Le cours 8 traite de la charge uniaxiale et des propriétés des matériaux.', 'La clase 8 trata la carga uniaxial y las propiedades de los materiales.',
 'تتناول المحاضرة 8 التحميل الأحادي المحور وخواص المواد.', 'La lezione 8 tratta il carico monoassiale e le proprietà dei materiali.', 'הרצאה 8 עוסקת בעומס חד-צירי ובתכונות חומרים.'),
}
