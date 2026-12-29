"""Mechanics of Materials translation pass (Dec 17 2026): Unit 1. English -> (fr, es, ar, it, he). Numbers are written as in
English; common.num() gives fr, es and it their decimal commas. Symbols (σ_allow, A_rod) stay as in the English."""
TR = {
'Stress: Normal, Shear and Bearing; Allowable Stress and Factor of Safety': (
 'Contrainte : normale, de cisaillement et de matage ; contrainte admissible et coefficient de sécurité',
 'Tensión: normal, cortante y de aplastamiento; tensión admisible y factor de seguridad',
 'الإجهاد: العمودي والقص والتحمّل؛ الإجهاد المسموح ومعامل الأمان',
 'Tensione: normale, tangenziale e di rifollamento; tensione ammissibile e coefficiente di sicurezza',
 'מאמץ: נורמלי, גזירה ומעיכה; מאמץ מותר ומקדם ביטחון'),
'Normal stress from the free-body diagram, with a careful review of units.': (
 'La contrainte normale à partir du diagramme du corps libre, avec une révision soignée des unités.',
 'La tensión normal a partir del diagrama de cuerpo libre, con un repaso cuidadoso de las unidades.',
 'الإجهاد العمودي انطلاقًا من مخطط الجسم الحر، مع مراجعة دقيقة للوحدات.',
 'La tensione normale a partire dal diagramma di corpo libero, con un ripasso attento delle unità di misura.',
 'מאמץ נורמלי מתוך תרשים הגוף החופשי, עם חזרה מדוקדקת על היחידות.'),
'Sketch the member and the connection, and mark every load with its size and direction.': (
 'Dessinez l’élément et l’assemblage, et indiquez chaque charge avec son intensité et sa direction.',
 'Dibuja el elemento y la unión, y marca cada carga con su módulo y su dirección.',
 'ارسم العنصر والوصلة، وحدّد كل حمل بمقداره واتجاهه.',
 'Disegna l’elemento e il collegamento, e indica ogni carico con la sua intensità e direzione.',
 'שרטטו את האיבר ואת החיבור, וסמנו כל עומס עם גודלו וכיוונו.'),
'Cut through the part you care about and draw a free-body diagram of one piece: equilibrium gives the internal force (axial P or shear V) on the cut.': (
 'Coupez la partie qui vous intéresse et dessinez le diagramme du corps libre d’un morceau : l’équilibre donne l’effort intérieur (normal P ou tranchant V) dans la coupe.',
 'Corta la parte que te interesa y dibuja el diagrama de cuerpo libre de un trozo: el equilibrio da la fuerza interna (axial P o cortante V) en el corte.',
 'اقطع الجزء الذي يهمك وارسم مخطط الجسم الحر لقطعة واحدة: يعطي التوازن القوة الداخلية (المحورية P أو القص V) عند القطع.',
 'Taglia la parte che ti interessa e disegna il diagramma di corpo libero di un pezzo: l’equilibrio dà la forza interna (normale P o di taglio V) nella sezione.',
 'חתכו בחלק שמעניין אתכם ושרטטו תרשים גוף חופשי של חלק אחד: שיווי המשקל נותן את הכוח הפנימי (צירי P או גזירה V) בחתך.'),
'Find the area that carries it: the cross-section for normal stress, every sheared plane of a pin or bolt for shear stress (two in double shear), and d × t for bearing.': (
 'Trouvez l’aire qui le porte : la section droite pour la contrainte normale, chaque plan cisaillé d’un axe ou d’un boulon pour le cisaillement (deux en double cisaillement), et d × t pour le matage.',
 'Halla el área que la soporta: la sección transversal para la tensión normal, cada plano cortado de un pasador o perno para la cortante (dos en cortante doble) y d × t para el aplastamiento.',
 'جد المساحة التي تحملها: المقطع العرضي للإجهاد العمودي، وكل مستوى قص في المسمار أو البرغي لإجهاد القص (اثنان في القص المزدوج)، وd × t للتحمّل.',
 'Trova l’area che la porta: la sezione trasversale per la tensione normale, ogni piano tranciato di un perno o bullone per il taglio (due nel taglio doppio) e d × t per il rifollamento.',
 'מצאו את השטח שנושא אותו: חתך הרוחב למאמץ נורמלי, כל מישור גזירה של פין או בורג למאמץ גזירה (שניים בגזירה כפולה), ו-d × t למעיכה.'),
'Divide: σ = P/A, τ = V/A, σ_b = P/(d t). Keep forces in N and lengths in mm so the stress comes out in MPa.': (
 'Divisez : σ = P/A, τ = V/A, σ_b = P/(d t). Gardez les forces en N et les longueurs en mm pour obtenir la contrainte en MPa.',
 'Divide: σ = P/A, τ = V/A, σ_b = P/(d t). Deja las fuerzas en N y las longitudes en mm para que la tensión salga en MPa.',
 'اقسم: σ = P/A وτ = V/A وσ_b = P/(d t). أبقِ القوى بوحدة N والأطوال بوحدة mm ليخرج الإجهاد بوحدة MPa.',
 'Dividi: σ = P/A, τ = V/A, σ_b = P/(d t). Tieni le forze in N e le lunghezze in mm, così la tensione esce in MPa.',
 'חלקו: σ = P/A, ‏τ = V/A, ‏σ_b = P/(d t). השאירו כוחות ב-N ואורכים ב-mm כדי שהמאמץ ייצא ב-MPa.'),
'Compare with the allowable stress, or find the factor of safety FS = failure load / working load, and size the part so FS is at least the one you need.': (
 'Comparez avec la contrainte admissible, ou calculez le coefficient de sécurité FS = charge de rupture / charge de service, et dimensionnez la pièce pour que FS soit au moins celui exigé.',
 'Compara con la tensión admisible, o halla el factor de seguridad FS = carga de falla / carga de trabajo, y dimensiona la pieza para que FS sea al menos el que necesitas.',
 'قارن بالإجهاد المسموح، أو احسب معامل الأمان FS = حمل الانهيار / حمل التشغيل، وصمّم القطعة بحيث لا يقل FS عن المطلوب.',
 'Confronta con la tensione ammissibile, o calcola il coefficiente di sicurezza FS = carico di rottura / carico di esercizio, e dimensiona il pezzo perché FS sia almeno quello richiesto.',
 'השוו למאמץ המותר, או חשבו את מקדם הביטחון FS = עומס כשל / עומס עבודה, ותכננו את החלק כך ש-FS יהיה לפחות הנדרש.'),
'A 20 mm steel rod carries 50 kN in tension. It is held by a 16 mm pin in double shear. Find the normal stress in the rod and the average shear stress in the pin.': (
 'Une tige d’acier de 20 mm porte 50 kN en traction. Elle est tenue par un axe de 16 mm en double cisaillement. Trouvez la contrainte normale dans la tige et la contrainte de cisaillement moyenne dans l’axe.',
 'Una barra de acero de 20 mm soporta 50 kN a tracción. La sujeta un pasador de 16 mm a cortante doble. Halla la tensión normal en la barra y la tensión cortante media en el pasador.',
 'قضيب فولاذي قطره 20 mm يحمل 50 kN شدًّا، ويثبّته مسمار قطره 16 mm في قص مزدوج. جد الإجهاد العمودي في القضيب ومتوسط إجهاد القص في المسمار.',
 'Una barra d’acciaio da 20 mm porta 50 kN a trazione. È tenuta da un perno da 16 mm a taglio doppio. Trova la tensione normale nella barra e la tensione tangenziale media nel perno.',
 'מוט פלדה בקוטר 20 mm נושא 50 kN במתיחה. הוא מוחזק בפין בקוטר 16 mm בגזירה כפולה. מצאו את המאמץ הנורמלי במוט ואת מאמץ הגזירה הממוצע בפין.'),
'A_rod = π(20)²/4 mm²': ('A_rod = π(20)²/4 mm²',) * 5,
'A_pin = π(16)²/4 mm², two shear planes': (
 'A_pin = π(16)²/4 mm², deux plans de cisaillement', 'A_pin = π(16)²/4 mm², dos planos de corte', 'A_pin = π(16)²/4 mm²، مستويا قص',
 'A_pin = π(16)²/4 mm², due piani di taglio', 'A_pin = π(16)²/4 mm², שני מישורי גזירה'),
'In double shear each of the two planes carries half the load.': (
 'En double cisaillement, chacun des deux plans porte la moitié de la charge.', 'En cortante doble, cada uno de los dos planos soporta la mitad de la carga.',
 'في القص المزدوج يحمل كل من المستويين نصف الحمل.', 'Nel taglio doppio ciascuno dei due piani porta metà del carico.', 'בגזירה כפולה כל אחד משני המישורים נושא חצי מהעומס.'),
'A_rod = 314.2 mm²; σ = 50,000/314.2 = 159.2 MPa': ('A_rod = 314.2 mm²; σ = 50,000/314.2 = 159.2 MPa',) * 5,
'A_pin = 201.1 mm²; τ = 50,000/(2 × 201.1) = 124.3 MPa': ('A_pin = 201.1 mm²; τ = 50,000/(2 × 201.1) = 124.3 MPa',) * 5,
'σ = 159.2 MPa in the rod; τ = 124.3 MPa in the pin': (
 'σ = 159.2 MPa dans la tige ; τ = 124.3 MPa dans l’axe', 'σ = 159.2 MPa en la barra; τ = 124.3 MPa en el pasador', 'σ = 159.2 MPa في القضيب؛ τ = 124.3 MPa في المسمار',
 'σ = 159.2 MPa nella barra; τ = 124.3 MPa nel perno', 'σ = 159.2 MPa במוט; τ = 124.3 MPa בפין'),
'Stress is force over area: 200,000 N over 100 × 100 mm².': (
 'La contrainte est la force sur l’aire : 200,000 N sur 100 × 100 mm².', 'La tensión es fuerza entre área: 200,000 N entre 100 × 100 mm².',
 'الإجهاد هو القوة على المساحة: 200,000 N على 100 × 100 mm².', 'La tensione è forza su area: 200,000 N su 100 × 100 mm².', 'מאמץ הוא כוח חלקי שטח: 200,000 N חלקי 100 × 100 mm².'),
'A single-shear bolt has one plane: A = πd²/4.': (
 'Un boulon en simple cisaillement a un seul plan : A = πd²/4.', 'Un perno a cortante simple tiene un solo plano: A = πd²/4.',
 'للبرغي في القص المفرد مستوى واحد: A = πd²/4.', 'Un bullone a taglio semplice ha un solo piano: A = πd²/4.', 'לבורג בגזירה יחידה יש מישור אחד: A = πd²/4.'),
'Bearing area is the projected area d × t, not the curved surface.': (
 'L’aire de matage est l’aire projetée d × t, pas la surface courbe.', 'El área de aplastamiento es el área proyectada d × t, no la superficie curva.',
 'مساحة التحمّل هي المساحة المسقطة d × t، لا السطح المنحني.', 'L’area di rifollamento è l’area proiettata d × t, non la superficie curva.', 'שטח המעיכה הוא השטח המוטל d × t, לא המשטח המעוקל.'),
'FS = failure load / working load.': (
 'FS = charge de rupture / charge de service.', 'FS = carga de falla / carga de trabajo.', 'FS = حمل الانهيار / حمل التشغيل.',
 'FS = carico di rottura / carico di esercizio.', 'FS = עומס כשל / עומס עבודה.'),
'A 20 mm rod carries 50 kN in tension. Its normal stress is about…': (
 'Une tige de 20 mm porte 50 kN en traction. Sa contrainte normale vaut environ…', 'Una barra de 20 mm soporta 50 kN a tracción. Su tensión normal es de unos…',
 'قضيب قطره 20 mm يحمل 50 kN شدًّا. إجهاده العمودي نحو…', 'Una barra da 20 mm porta 50 kN a trazione. La sua tensione normale è circa…', 'מוט בקוטר 20 mm נושא 50 kN במתיחה. המאמץ הנורמלי בו בערך…'),
'A 16 mm pin in double shear carries 50 kN. Its average shear stress is about…': (
 'Un axe de 16 mm en double cisaillement porte 50 kN. Sa contrainte de cisaillement moyenne vaut environ…',
 'Un pasador de 16 mm a cortante doble soporta 50 kN. Su tensión cortante media es de unos…',
 'مسمار قطره 16 mm في قص مزدوج يحمل 50 kN. متوسط إجهاد القص فيه نحو…',
 'Un perno da 16 mm a taglio doppio porta 50 kN. La sua tensione tangenziale media è circa…',
 'פין בקוטר 16 mm בגזירה כפולה נושא 50 kN. מאמץ הגזירה הממוצע בו בערך…'),
'Two planes: 50,000/(2 × 201.1) = 124.3 MPa': (
 'Deux plans : 50,000/(2 × 201.1) = 124.3 MPa', 'Dos planos: 50,000/(2 × 201.1) = 124.3 MPa', 'مستويان: 50,000/(2 × 201.1) = 124.3 MPa',
 'Due piani: 50,000/(2 × 201.1) = 124.3 MPa', 'שני מישורים: 50,000/(2 × 201.1) = 124.3 MPa'),
'A 16 mm pin bears on a 10 mm plate with 50 kN. The bearing stress is…': (
 'Un axe de 16 mm appuie sur une tôle de 10 mm avec 50 kN. La contrainte de matage vaut…', 'Un pasador de 16 mm apoya en una placa de 10 mm con 50 kN. La tensión de aplastamiento es…',
 'مسمار قطره 16 mm يرتكز على صفيحة سمكها 10 mm بقوة 50 kN. إجهاد التحمّل هو…', 'Un perno da 16 mm preme su una lamiera da 10 mm con 50 kN. La tensione di rifollamento è…',
 'פין בקוטר 16 mm נשען על לוח בעובי 10 mm בכוח 50 kN. מאמץ המעיכה הוא…'),
'A 12 mm bolt in single shear carries 20 kN. τ is about…': (
 'Un boulon de 12 mm en simple cisaillement porte 20 kN. τ vaut environ…', 'Un perno de 12 mm a cortante simple soporta 20 kN. τ es de unos…',
 'برغي قطره 12 mm في قص مفرد يحمل 20 kN. τ نحو…', 'Un bullone da 12 mm a taglio semplice porta 20 kN. τ è circa…', 'בורג בקוטר 12 mm בגזירה יחידה נושא 20 kN. τ בערך…'),
'A 30 mm × 40 mm bar carries 60 kN in tension. σ = …': (
 'Une barre de 30 mm × 40 mm porte 60 kN en traction. σ = …', 'Una barra de 30 mm × 40 mm soporta 60 kN a tracción. σ = …',
 'قضيب مقطعه 30 mm × 40 mm يحمل 60 kN شدًّا. σ = …', 'Una barra da 30 mm × 40 mm porta 60 kN a trazione. σ = …', 'מוט בחתך 30 mm × 40 mm נושא 60 kN במתיחה. σ = …'),
'A link fails at 250 MPa and works at 100 MPa. Its factor of safety is…': (
 'Une biellette rompt à 250 MPa et travaille à 100 MPa. Son coefficient de sécurité est…', 'Un eslabón falla a 250 MPa y trabaja a 100 MPa. Su factor de seguridad es…',
 'وصلة تنهار عند 250 MPa وتعمل عند 100 MPa. معامل أمانها هو…', 'Una biella cede a 250 MPa e lavora a 100 MPa. Il suo coefficiente di sicurezza è…',
 'חוליה נכשלת ב-250 MPa ועובדת ב-100 MPa. מקדם הביטחון שלה הוא…'),
'A rod must carry 90 kN with σ_allow = 150 MPa. The smallest area is…': (
 'Une tige doit porter 90 kN avec σ_allow = 150 MPa. L’aire minimale est…', 'Una barra debe soportar 90 kN con σ_allow = 150 MPa. El área mínima es…',
 'يجب أن يحمل قضيب 90 kN مع σ_allow = 150 MPa. أصغر مساحة هي…', 'Una barra deve portare 90 kN con σ_allow = 150 MPa. L’area minima è…',
 'מוט צריך לשאת 90 kN עם σ_allow = 150 MPa. השטח הקטן ביותר הוא…'),
'…so the smallest round rod has a diameter of about…': (
 'Une tige ronde doit porter 90 kN avec σ_allow = 150 MPa. Son plus petit diamètre est d’environ…', 'Una barra redonda debe soportar 90 kN con σ_allow = 150 MPa. Su diámetro mínimo es de unos…',
 'يجب أن يحمل قضيب دائري 90 kN مع σ_allow = 150 MPa. أصغر قطر له نحو…', 'Una barra tonda deve portare 90 kN con σ_allow = 150 MPa. Il suo diametro minimo è di circa…', 'מוט עגול צריך לשאת 90 kN עם σ_allow = 150 MPa. הקוטר הקטן ביותר שלו הוא בערך…'),
'A bar in uniaxial tension σ is cut at 45°. The shear stress on that plane is…': (
 'Une barre en traction simple σ est coupée à 45°. La contrainte de cisaillement sur ce plan est…', 'Una barra a tracción uniaxial σ se corta a 45°. La tensión cortante en ese plano es…',
 'يُقطع قضيب تحت شدّ أحادي σ بزاوية 45°. إجهاد القص على ذلك المستوى هو…', 'Una barra a trazione monoassiale σ è tagliata a 45°. La tensione tangenziale su quel piano è…',
 'מוט במתיחה חד-צירית σ נחתך ב-45°. מאמץ הגזירה במישור הזה הוא…'),
'τ = σ sin 45° cos 45° = σ/2, the largest of any plane': (
 'τ = σ sin 45° cos 45° = σ/2, la plus grande de tous les plans', 'τ = σ sin 45° cos 45° = σ/2, la mayor de cualquier plano',
 'τ = σ sin 45° cos 45° = σ/2، وهو الأكبر بين كل المستويات', 'τ = σ sin 45° cos 45° = σ/2, la massima su qualunque piano', 'τ = σ sin 45° cos 45° = σ/2, הגדול מכל המישורים'),
'The same bar cut at 30° from the cross-section (σ = 100 MPa) has a normal stress of…': (
 'La même barre coupée à 30° de la section droite (σ = 100 MPa) a une contrainte normale de…', 'La misma barra cortada a 30° de la sección transversal (σ = 100 MPa) tiene una tensión normal de…',
 'القضيب نفسه مقطوعًا بزاوية 30° عن المقطع العرضي (σ = 100 MPa) إجهاده العمودي…', 'La stessa barra tagliata a 30° dalla sezione trasversale (σ = 100 MPa) ha una tensione normale di…',
 'אותו מוט שנחתך ב-30° מחתך הרוחב (σ = 100 MPa) מאמצו הנורמלי…'),
'Normal stress acts parallel to the cut surface.': (
 'La contrainte normale agit parallèlement à la surface de coupe.', 'La tensión normal actúa paralela a la superficie del corte.',
 'يؤثر الإجهاد العمودي موازيًا لسطح القطع.', 'La tensione normale agisce parallela alla superficie di taglio.', 'מאמץ נורמלי פועל במקביל למשטח החתך.'),
'Normal stress acts perpendicular to the surface; shear stress acts along it.': (
 'La contrainte normale agit perpendiculairement à la surface ; le cisaillement agit le long de celle-ci.', 'La tensión normal actúa perpendicular a la superficie; la cortante actúa a lo largo de ella.',
 'يؤثر الإجهاد العمودي عموديًا على السطح، ويؤثر إجهاد القص على امتداده.', 'La tensione normale agisce perpendicolare alla superficie; quella tangenziale agisce lungo di essa.',
 'מאמץ נורמלי פועל בניצב למשטח; מאמץ גזירה פועל לאורכו.'),
'Average shear stress in a bolt in double shear is half of what it would be in single shear, for the same load.': (
 'Pour la même charge, la contrainte de cisaillement moyenne d’un boulon en double cisaillement est la moitié de celle en simple cisaillement.',
 'Para la misma carga, la tensión cortante media de un perno a cortante doble es la mitad que a cortante simple.',
 'لنفس الحمل، متوسط إجهاد القص في برغي في قص مزدوج نصف قيمته في القص المفرد.',
 'A parità di carico, la tensione tangenziale media di un bullone a taglio doppio è metà di quella a taglio semplice.',
 'לאותו עומס, מאמץ הגזירה הממוצע בבורג בגזירה כפולה הוא חצי מזה שבגזירה יחידה.'),
'Two planes share the load, so each carries half.': (
 'Deux plans se partagent la charge : chacun en porte la moitié.', 'Dos planos se reparten la carga: cada uno lleva la mitad.',
 'يتقاسم مستويان الحمل، فيحمل كل منهما نصفه.', 'Due piani si dividono il carico: ognuno ne porta metà.', 'שני מישורים מתחלקים בעומס, כך שכל אחד נושא חצי.'),
'1 N/mm² is the same as…': ('1 N/mm² équivaut à…', '1 N/mm² equivale a…', '1 N/mm² يساوي…', '1 N/mm² equivale a…', '1 N/mm² שווה ל…'),
'Why do designers use a factor of safety?': (
 'Pourquoi les concepteurs utilisent-ils un coefficient de sécurité ?', '¿Por qué los diseñadores usan un factor de seguridad?',
 'لماذا يستخدم المصممون معامل أمان؟', 'Perché i progettisti usano un coefficiente di sicurezza?', 'מדוע מתכננים משתמשים במקדם ביטחון?'),
'loads, materials and models are uncertain': (
 'charges, matériaux et modèles sont incertains', 'las cargas, los materiales y los modelos son inciertos', 'الأحمال والمواد والنماذج غير مؤكدة',
 'carichi, materiali e modelli sono incerti', 'עומסים, חומרים ומודלים אינם ודאיים'),
'to make parts heavier': ('pour alourdir les pièces', 'para hacer las piezas más pesadas', 'لجعل القطع أثقل', 'per rendere i pezzi più pesanti', 'כדי להכביד על החלקים'),
'stress formulas are exact': ('les formules de contrainte sont exactes', 'las fórmulas de tensión son exactas', 'صيغ الإجهاد دقيقة تمامًا', 'le formule della tensione sono esatte', 'נוסחאות המאמץ מדויקות'),
'it is required only for wood': ('il n’est exigé que pour le bois', 'solo se exige para la madera', 'إنه مطلوب للخشب فقط', 'è richiesto solo per il legno', 'הוא נדרש רק לעץ'),
'It covers scatter in strength, unexpected loads and simplifications in the analysis.': (
 'Il couvre la dispersion de la résistance, les charges imprévues et les simplifications du calcul.', 'Cubre la dispersión de la resistencia, las cargas imprevistas y las simplificaciones del análisis.',
 'يغطي تشتّت المقاومة والأحمال غير المتوقعة وتبسيطات التحليل.', 'Copre la dispersione della resistenza, i carichi imprevisti e le semplificazioni dell’analisi.',
 'הוא מכסה פיזור בחוזק, עומסים לא צפויים ופישוטים בניתוח.'),
'The internal force on a cut is found from…': (
 'L’effort intérieur dans une coupe se trouve par…', 'La fuerza interna en un corte se halla con…', 'تُستخرج القوة الداخلية عند القطع من…',
 'La forza interna in una sezione si trova con…', 'הכוח הפנימי בחתך נמצא מתוך…'),
'equilibrium of one piece': ('l’équilibre d’un morceau', 'el equilibrio de un trozo', 'توازن قطعة واحدة', 'l’equilibrio di un pezzo', 'שיווי משקל של חלק אחד'),
'the material’s strength': ('la résistance du matériau', 'la resistencia del material', 'مقاومة المادة', 'la resistenza del materiale', 'חוזק החומר'),
'the factor of safety': ('le coefficient de sécurité', 'el factor de seguridad', 'معامل الأمان', 'il coefficiente di sicurezza', 'מקדם הביטחון'),
'the area alone': ('l’aire seule', 'el área sola', 'المساحة وحدها', 'l’area da sola', 'השטח לבדו'),
'Cut, draw the free-body diagram of one side, and apply ΣF = 0.': (
 'Coupez, dessinez le diagramme du corps libre d’un côté et appliquez ΣF = 0.', 'Corta, dibuja el diagrama de cuerpo libre de un lado y aplica ΣF = 0.',
 'اقطع وارسم مخطط الجسم الحر لأحد الجانبين وطبّق ΣF = 0.', 'Taglia, disegna il diagramma di corpo libero di un lato e applica ΣF = 0.', 'חתכו, שרטטו תרשים גוף חופשי של צד אחד והפעילו ΣF = 0.'),
'Bearing stress uses the projected area d × t of the hole.': (
 'La contrainte de matage utilise l’aire projetée d × t du trou.', 'La tensión de aplastamiento usa el área proyectada d × t del agujero.',
 'يستخدم إجهاد التحمّل المساحة المسقطة d × t للثقب.', 'La tensione di rifollamento usa l’area proiettata d × t del foro.', 'מאמץ מעיכה משתמש בשטח המוטל d × t של החור.'),
'The contact pressure is averaged over the projected area.': (
 'La pression de contact est moyennée sur l’aire projetée.', 'La presión de contacto se promedia sobre el área proyectada.',
 'يُحسب متوسط ضغط التماس على المساحة المسقطة.', 'La pressione di contatto è mediata sull’area proiettata.', 'לחץ המגע ממוצע על פני השטח המוטל.'),
'Uniaxial stress': ('Contrainte uniaxiale', 'Tensión uniaxial', 'الإجهاد الأحادي المحور', 'Tensione monoassiale', 'מאמץ חד-צירי'),
'Only one normal stress acts; the others are zero': (
 'Une seule contrainte normale agit ; les autres sont nulles', 'Solo actúa una tensión normal; las demás son cero', 'يؤثر إجهاد عمودي واحد فقط، والبقية صفر',
 'Agisce una sola tensione normale; le altre sono nulle', 'פועל רק מאמץ נורמלי אחד; השאר אפס'),
'Shear stress pairs': ('Cisaillements réciproques', 'Cortantes recíprocas', 'أزواج إجهاد القص', 'Tensioni tangenziali reciproche', 'זוגות מאמצי גזירה'),
'Shear on one face comes with equal shear on the face at right angles': (
 'Un cisaillement sur une face s’accompagne d’un cisaillement égal sur la face perpendiculaire', 'La cortante en una cara va con una cortante igual en la cara perpendicular',
 'القص على وجه يصاحبه قص مساوٍ على الوجه العمودي عليه', 'Il taglio su una faccia è accompagnato da un taglio uguale sulla faccia perpendicolare', 'גזירה בפאה אחת באה עם גזירה שווה בפאה הניצבת לה'),
'Single shear': ('Simple cisaillement', 'Cortante simple', 'القص المفرد', 'Taglio semplice', 'גזירה יחידה'),
'One shear plane: τ = V/A': ('Un seul plan de cisaillement : τ = V/A', 'Un solo plano de corte: τ = V/A', 'مستوى قص واحد: τ = V/A', 'Un solo piano di taglio: τ = V/A', 'מישור גזירה אחד: τ = V/A'),
'Bearing area': ('Aire de matage', 'Área de aplastamiento', 'مساحة التحمّل', 'Area di rifollamento', 'שטח מעיכה'),
'The projected area d × t of the pin or bolt hole': (
 'L’aire projetée d × t du trou de l’axe ou du boulon', 'El área proyectada d × t del agujero del pasador o perno', 'المساحة المسقطة d × t لثقب المسمار أو البرغي',
 'L’area proiettata d × t del foro del perno o bullone', 'השטח המוטל d × t של חור הפין או הבורג'),
'Allowable stress': ('Contrainte admissible', 'Tensión admisible', 'الإجهاد المسموح', 'Tensione ammissibile', 'מאמץ מותר'),
'σ_allow = σ_fail/FS': ('σ_allow = σ_fail/FS',) * 5,
'Sizing a tie': ('Dimensionner un tirant', 'Dimensionar un tirante', 'تصميم شدّاد', 'Dimensionare un tirante', 'תכנון מוט מתיחה'),
'A_needed = P/σ_allow': ('A_needed = P/σ_allow',) * 5,
'Stress on an inclined plane': ('Contrainte sur un plan incliné', 'Tensión en un plano inclinado', 'الإجهاد على مستوى مائل', 'Tensione su un piano inclinato', 'מאמץ על מישור משופע'),
'Largest shear in uniaxial tension': (
 'Cisaillement maximal en traction simple', 'Cortante máxima a tracción uniaxial', 'أكبر قص في الشدّ الأحادي', 'Taglio massimo a trazione monoassiale', 'הגזירה הגדולה ביותר במתיחה חד-צירית'),
'σ/2, on planes at 45° to the load': (
 'σ/2, sur les plans à 45° de la charge', 'σ/2, en planos a 45° de la carga', 'σ/2، على مستويات بزاوية 45° مع الحمل', 'σ/2, su piani a 45° rispetto al carico', 'σ/2, במישורים ב-45° לעומס'),
'Tension vs compression': ('Traction ou compression', 'Tracción frente a compresión', 'الشدّ مقابل الضغط', 'Trazione o compressione', 'מתיחה מול לחיצה'),
'Tension pulls the cut faces apart (+); compression pushes them together (−)': (
 'La traction écarte les faces coupées (+) ; la compression les rapproche (−)', 'La tracción separa las caras del corte (+); la compresión las junta (−)',
 'يباعد الشدّ بين وجهي القطع (+)، ويقرّبهما الضغط (−)', 'La trazione allontana le facce del taglio (+); la compressione le avvicina (−)', 'מתיחה מרחיקה את פאות החתך (+); לחיצה מקרבת אותן (−)'),
'Internal force': ('Effort intérieur', 'Fuerza interna', 'القوة الداخلية', 'Forza interna', 'כוח פנימי'),
'Found by cutting the member and applying equilibrium to one piece': (
 'Se trouve en coupant l’élément et en appliquant l’équilibre à un morceau', 'Se halla cortando el elemento y aplicando equilibrio a un trozo',
 'تُستخرج بقطع العنصر وتطبيق التوازن على قطعة واحدة', 'Si trova tagliando l’elemento e applicando l’equilibrio a un pezzo', 'נמצא על ידי חיתוך האיבר והפעלת שיווי משקל על חלק אחד'),
'psi and ksi': ('psi et ksi', 'psi y ksi', 'psi وksi', 'psi e ksi', 'psi ו-ksi'),
'1 ksi = 1000 psi ≈ 6.895 MPa': ('1 ksi = 1000 psi ≈ 6.895 MPa',) * 5,
'Area of a circle': ('Aire d’un cercle', 'Área de un círculo', 'مساحة الدائرة', 'Area di un cerchio', 'שטח מעגל'),
'Saint-Venant’s principle': ('Principe de Saint-Venant', 'Principio de Saint-Venant', 'مبدأ سان فينان', 'Principio di Saint-Venant', 'עקרון סן-ונן'),
'Away from where a load is applied, the stress evens out to P/A': (
 'Loin du point d’application d’une charge, la contrainte s’uniformise vers P/A', 'Lejos de donde se aplica una carga, la tensión se uniformiza a P/A',
 'بعيدًا عن موضع تطبيق الحمل، يتجانس الإجهاد إلى P/A', 'Lontano dal punto di applicazione del carico, la tensione si uniforma a P/A', 'הרחק מנקודת הפעלת העומס, המאמץ מתאזן ל-P/A'),
'Ultimate stress': ('Contrainte de rupture', 'Tensión última', 'إجهاد الانهيار الأقصى', 'Tensione di rottura', 'מאמץ שבירה'),
'The largest stress a material reaches before it breaks': (
 'La plus grande contrainte qu’un matériau atteint avant de rompre', 'La mayor tensión que alcanza un material antes de romperse', 'أكبر إجهاد تبلغه المادة قبل أن تنكسر',
 'La massima tensione che un materiale raggiunge prima di rompersi', 'המאמץ הגדול ביותר שחומר מגיע אליו לפני שהוא נשבר'),
'Lecture notes and problem sets for the whole course.': (
 'Notes de cours et séries d’exercices pour tout le cours.', 'Apuntes de clase y series de problemas de todo el curso.', 'ملاحظات المحاضرات ومجموعات التمارين للمقرر كله.',
 'Appunti delle lezioni ed esercizi per tutto il corso.', 'סיכומי הרצאות ותרגילים לכל הקורס.'),
'Practice the equilibrium that gives every internal force.': (
 'Entraînez-vous à l’équilibre qui donne chaque effort intérieur.', 'Practica el equilibrio que da cada fuerza interna.', 'تدرّب على التوازن الذي يعطي كل قوة داخلية.',
 'Esercitati sull’equilibrio che dà ogni forza interna.', 'תרגלו את שיווי המשקל שנותן כל כוח פנימי.'),
}
