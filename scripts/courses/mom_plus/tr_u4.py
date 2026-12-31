"""Mechanics of Materials translation pass (Dec 17 2026): Unit 4. English -> (fr, es, ar, it, he)."""
TR = {
'Torsion of Circular Shafts and Power Transmission': (
 'Torsion des arbres circulaires et transmission de puissance', 'Torsión de ejes circulares y transmisión de potencia', 'لَيّ الأعمدة الدائرية ونقل القدرة',
 'Torsione degli alberi circolari e trasmissione di potenza', 'פיתול צירים עגולים והעברת הספק'),
'Shear stress from torsion and the polar moment of inertia J.': (
 'La contrainte de cisaillement due à la torsion et le moment quadratique polaire J.', 'La tensión cortante por torsión y el momento polar de inercia J.',
 'إجهاد القص الناتج عن اللّي وعزم القصور الذاتي القطبي J.', 'La tensione tangenziale da torsione e il momento d’inerzia polare J.', 'מאמץ גזירה מפיתול ומומנט האינרציה הקוטבי J.'),
'Find the internal torque in each segment: cut the shaft and balance the torques on one side (use P = Tω first if you are given power and speed).': (
 'Trouvez le moment de torsion intérieur dans chaque tronçon : coupez l’arbre et équilibrez les moments d’un côté (utilisez d’abord P = Tω si on vous donne puissance et vitesse).',
 'Halla el par torsor interno en cada tramo: corta el eje y equilibra los pares de un lado (usa primero P = Tω si te dan potencia y velocidad).',
 'جد عزم اللّي الداخلي في كل جزء: اقطع العمود ووازن العزوم على أحد الجانبين (استخدم P = Tω أولًا إذا أُعطيت القدرة والسرعة).',
 'Trova il momento torcente interno in ogni tratto: taglia l’albero e bilancia i momenti su un lato (usa prima P = Tω se hai potenza e velocità).',
 'מצאו את מומנט הפיתול הפנימי בכל קטע: חתכו את הציר ואזנו את המומנטים בצד אחד (השתמשו קודם ב-P = Tω אם נתונים הספק ומהירות).'),
'Find J for the cross-section: πd⁴/32 for a solid shaft, π(d_o⁴ − d_i⁴)/32 for a hollow one.': (
 'Trouvez J pour la section : πd⁴/32 pour un arbre plein, π(d_o⁴ − d_i⁴)/32 pour un arbre creux.', 'Halla J para la sección: πd⁴/32 para un eje macizo, π(d_o⁴ − d_i⁴)/32 para uno hueco.',
 'جد J للمقطع: πd⁴/32 للعمود المصمت، وπ(d_o⁴ − d_i⁴)/32 للعمود المجوّف.', 'Trova J per la sezione: πd⁴/32 per un albero pieno, π(d_o⁴ − d_i⁴)/32 per uno cavo.',
 'מצאו את J לחתך: πd⁴/32 לציר מלא, π(d_o⁴ − d_i⁴)/32 לציר חלול.'),
'Shear stress grows from zero at the center to its largest value at the surface: τ_max = Tc/J, with c the outer radius.': (
 'La contrainte de cisaillement croît de zéro au centre à sa valeur maximale en surface : τ_max = Tc/J, c étant le rayon extérieur.',
 'La tensión cortante crece de cero en el centro a su valor máximo en la superficie: τ_max = Tc/J, con c el radio exterior.',
 'يزداد إجهاد القص من الصفر في المركز إلى أكبر قيمة عند السطح: τ_max = Tc/J، حيث c نصف القطر الخارجي.',
 'La tensione tangenziale cresce da zero al centro al valore massimo in superficie: τ_max = Tc/J, con c il raggio esterno.',
 'מאמץ הגזירה גדל מאפס במרכז לערכו המרבי בפני השטח: τ_max = Tc/J, כאשר c הרדיוס החיצוני.'),
'Angle of twist for each segment: φ = TL/(GJ) in radians; add the segments with signs for the total.': (
 'Angle de torsion de chaque tronçon : φ = TL/(GJ) en radians ; additionnez les tronçons avec leurs signes pour le total.',
 'Ángulo de giro de cada tramo: φ = TL/(GJ) en radianes; suma los tramos con signo para el total.',
 'زاوية اللّي لكل جزء: φ = TL/(GJ) بالراديان؛ واجمع الأجزاء بإشاراتها للحصول على المجموع.',
 'Angolo di torsione di ogni tratto: φ = TL/(GJ) in radianti; somma i tratti con i segni per il totale.',
 'זווית הפיתול לכל קטע: φ = TL/(GJ) ברדיאנים; חברו את הקטעים עם סימנים לסכום.'),
'Size the shaft from τ_allow (and from a twist limit if there is one) and take the larger diameter.': (
 'Dimensionnez l’arbre avec τ_allow (et avec une limite de torsion s’il y en a une) et prenez le plus grand diamètre.',
 'Dimensiona el eje con τ_allow (y con un límite de giro si lo hay) y toma el diámetro mayor.',
 'صمّم العمود من τ_allow (ومن حدّ اللّي إن وُجد) وخذ القطر الأكبر.',
 'Dimensiona l’albero con τ_allow (e con un limite di torsione se c’è) e prendi il diametro maggiore.',
 'תכננו את הציר לפי τ_allow ‏(ולפי מגבלת פיתול אם יש) וקחו את הקוטר הגדול מביניהם.'),
'A solid steel shaft 50 mm in diameter and 1.2 m long carries a torque of 1.5 kN·m (G = 80 GPa). Find τ_max and the angle of twist.': (
 'Un arbre plein en acier de 50 mm de diamètre et 1.2 m de long transmet un couple de 1.5 kN·m (G = 80 GPa). Trouvez τ_max et l’angle de torsion.',
 'Un eje macizo de acero de 50 mm de diámetro y 1.2 m de largo transmite un par de 1.5 kN·m (G = 80 GPa). Halla τ_max y el ángulo de giro.',
 'عمود فولاذي مصمت قطره 50 mm وطوله 1.2 m ينقل عزمًا قدره 1.5 kN·m ‏(G = 80 GPa). جد τ_max وزاوية اللّي.',
 'Un albero pieno d’acciaio di 50 mm di diametro e 1.2 m di lunghezza trasmette una coppia di 1.5 kN·m (G = 80 GPa). Trova τ_max e l’angolo di torsione.',
 'ציר פלדה מלא בקוטר 50 mm ובאורך 1.2 m נושא מומנט של 1.5 kN·m ‏(G = 80 GPa). מצאו את τ_max ואת זווית הפיתול.'),
'Use metres and newtons here, so τ comes out in Pa and φ in radians.': (
 'Utilisez ici les mètres et les newtons : τ sort en Pa et φ en radians.', 'Usa aquí metros y newtons, así τ sale en Pa y φ en radianes.',
 'استخدم هنا الأمتار والنيوتن ليخرج τ بوحدة Pa وφ بالراديان.', 'Usa qui metri e newton, così τ esce in Pa e φ in radianti.', 'השתמשו כאן במטרים ובניוטונים, וכך τ יוצא ב-Pa ו-φ ברדיאנים.'),
'τ_max = 61.1 MPa and φ = 0.0367 rad (2.10°)': (
 'τ_max = 61.1 MPa et φ = 0.0367 rad (2.10°)', 'τ_max = 61.1 MPa y φ = 0.0367 rad (2.10°)', 'τ_max = 61.1 MPa وφ = 0.0367 rad ‏(2.10°)',
 'τ_max = 61.1 MPa e φ = 0.0367 rad (2.10°)', 'τ_max = 61.1 MPa ו-φ = 0.0367 rad ‏(2.10°)'),
'J = π(d_o⁴ − d_i⁴)/32 in m⁴, then τ = Tc/J with c = 0.03 m.': (
 'J = π(d_o⁴ − d_i⁴)/32 en m⁴, puis τ = Tc/J avec c = 0.03 m.', 'J = π(d_o⁴ − d_i⁴)/32 en m⁴, luego τ = Tc/J con c = 0.03 m.',
 'J = π(d_o⁴ − d_i⁴)/32 بوحدة m⁴، ثم τ = Tc/J مع c = 0.03 m.', 'J = π(d_o⁴ − d_i⁴)/32 in m⁴, poi τ = Tc/J con c = 0.03 m.', 'J = π(d_o⁴ − d_i⁴)/32 ב-m⁴, ואז τ = Tc/J עם c = 0.03 m.'),
'Area fraction 1 − (d_i/d_o)², stiffness fraction 1 − (d_i/d_o)⁴.': (
 'Fraction d’aire 1 − (d_i/d_o)², fraction de rigidité 1 − (d_i/d_o)⁴.', 'Fracción de área 1 − (d_i/d_o)², fracción de rigidez 1 − (d_i/d_o)⁴.',
 'نسبة المساحة 1 − (d_i/d_o)²، ونسبة الجساءة 1 − (d_i/d_o)⁴.', 'Frazione d’area 1 − (d_i/d_o)², frazione di rigidezza 1 − (d_i/d_o)⁴.', 'חלק השטח 1 − (d_i/d_o)², חלק הקשיחות 1 − (d_i/d_o)⁴.'),
'τ = 16T/(πd³), with d in m.': ('τ = 16T/(πd³), avec d en m.', 'τ = 16T/(πd³), con d en m.', 'τ = 16T/(πd³)، مع d بوحدة m.', 'τ = 16T/(πd³), con d in m.', 'τ = 16T/(πd³), עם d ב-m.'),
'ω = 2πn/60, then T = P/ω.': ('ω = 2πn/60, puis T = P/ω.', 'ω = 2πn/60, luego T = P/ω.', 'ω = 2πn/60، ثم T = P/ω.', 'ω = 2πn/60, poi T = P/ω.', 'ω = 2πn/60, ואז T = P/ω.'),
'A solid 50 mm shaft carries 1.5 kN·m. τ_max is about…': (
 'Un arbre plein de 50 mm transmet 1.5 kN·m. τ_max vaut environ…', 'Un eje macizo de 50 mm transmite 1.5 kN·m. τ_max es de unos…', 'عمود مصمت قطره 50 mm ينقل 1.5 kN·m. ‏τ_max نحو…',
 'Un albero pieno da 50 mm trasmette 1.5 kN·m. τ_max è circa…', 'ציר מלא בקוטר 50 mm נושא 1.5 kN·m. ‏τ_max בערך…'),
'…and over 1.2 m (G = 80 GPa) it twists about…': (
 'Un arbre plein de 50 mm de diamètre et de 1.2 m de long transmet 1.5 kN·m (G = 80 GPa). Il tourne d’environ…', 'Un eje macizo de 50 mm de diámetro y 1.2 m de longitud transmite 1.5 kN·m (G = 80 GPa). Gira unos…', 'عمود مصمت قطره 50 mm وطوله 1.2 m ينقل 1.5 kN·m ‏(G = 80 GPa). يلتوي نحو…', 'Un albero pieno di 50 mm di diametro e lungo 1.2 m trasmette 1.5 kN·m (G = 80 GPa). Ruota di circa…', 'גל מלא בקוטר 50 mm ובאורך 1.2 m מעביר 1.5 kN·m ‏(G = 80 GPa). הוא מתפתל בערך…'),
'A motor delivers 30 kW at 1800 rpm. The shaft torque is about…': (
 'Un moteur fournit 30 kW à 1800 tr/min. Le couple sur l’arbre vaut environ…', 'Un motor entrega 30 kW a 1800 rpm. El par en el eje es de unos…', 'محرك يعطي 30 kW عند 1800 rpm. عزم العمود نحو…',
 'Un motore eroga 30 kW a 1800 giri/min. La coppia sull’albero è circa…', 'מנוע מספק 30 kW ב-1800 rpm. המומנט בציר בערך…'),
'A solid shaft must carry 159 N·m with τ_allow = 60 MPa. The smallest diameter is about…': (
 'Un arbre plein doit transmettre 159 N·m avec τ_allow = 60 MPa. Le plus petit diamètre vaut environ…', 'Un eje macizo debe transmitir 159 N·m con τ_allow = 60 MPa. El diámetro mínimo es de unos…',
 'يجب أن ينقل عمود مصمت 159 N·m مع τ_allow = 60 MPa. أصغر قطر نحو…', 'Un albero pieno deve trasmettere 159 N·m con τ_allow = 60 MPa. Il diametro minimo è circa…',
 'ציר מלא צריך לשאת 159 N·m עם τ_allow = 60 MPa. הקוטר הקטן ביותר בערך…'),
'A solid 20 mm shaft carries 100 N·m. τ_max is about…': (
 'Un arbre plein de 20 mm transmet 100 N·m. τ_max vaut environ…', 'Un eje macizo de 20 mm transmite 100 N·m. τ_max es de unos…', 'عمود مصمت قطره 20 mm ينقل 100 N·m. ‏τ_max نحو…',
 'Un albero pieno da 20 mm trasmette 100 N·m. τ_max è circa…', 'ציר מלא בקוטר 20 mm נושא 100 N·m. ‏τ_max בערך…'),
'In a solid shaft, the shear stress halfway out from the center is…': (
 'Dans un arbre plein, la contrainte de cisaillement à mi-rayon est…', 'En un eje macizo, la tensión cortante a mitad del radio es…', 'في عمود مصمت، إجهاد القص في منتصف نصف القطر هو…',
 'In un albero pieno, la tensione tangenziale a metà raggio è…', 'בציר מלא, מאמץ הגזירה בחצי הרדיוס הוא…'),
'half of τ_max': ('la moitié de τ_max', 'la mitad de τ_max', 'نصف τ_max', 'metà di τ_max', 'חצי מ-τ_max'),
'equal to τ_max': ('égale à τ_max', 'igual a τ_max', 'مساوٍ لـ τ_max', 'uguale a τ_max', 'שווה ל-τ_max'),
'twice τ_max': ('le double de τ_max', 'el doble de τ_max', 'ضعف τ_max', 'il doppio di τ_max', 'פי שניים מ-τ_max'),
'τ = Tρ/J grows linearly with ρ.': ('τ = Tρ/J croît linéairement avec ρ.', 'τ = Tρ/J crece linealmente con ρ.', 'τ = Tρ/J يزداد خطيًا مع ρ.', 'τ = Tρ/J cresce linearmente con ρ.', 'τ = Tρ/J גדל באופן ליניארי עם ρ.'),
'A 10 kW motor at 1500 rpm delivers a torque of about…': (
 'Un moteur de 10 kW à 1500 tr/min fournit un couple d’environ…', 'Un motor de 10 kW a 1500 rpm entrega un par de unos…', 'محرك قدرته 10 kW عند 1500 rpm يعطي عزمًا نحو…',
 'Un motore da 10 kW a 1500 giri/min eroga una coppia di circa…', 'מנוע של 10 kW ב-1500 rpm מספק מומנט של בערך…'),
'Plane cross-sections of a circular shaft stay plane and do not warp when it twists.': (
 'Les sections planes d’un arbre circulaire restent planes et ne gauchissent pas en torsion.', 'Las secciones planas de un eje circular siguen planas y no se alabean al torcerse.',
 'تبقى المقاطع المستوية لعمود دائري مستوية ولا تتشوه عند ليّه.', 'Le sezioni piane di un albero circolare restano piane e non si ingobbano in torsione.', 'חתכים מישוריים של ציר עגול נשארים מישוריים ואינם מתעקמים כשהוא מתפתל.'),
'That is why τ grows linearly from the center; it is not true for square shafts.': (
 'C’est pourquoi τ croît linéairement depuis le centre ; ce n’est pas vrai pour les arbres carrés.', 'Por eso τ crece linealmente desde el centro; no ocurre en ejes cuadrados.',
 'ولهذا يزداد τ خطيًا من المركز؛ وهذا لا يصح للأعمدة المربعة.', 'Per questo τ cresce linearmente dal centro; non vale per gli alberi quadrati.', 'לכן τ גדל ליניארית מהמרכז; זה לא נכון לצירים מרובעים.'),
'The angle of twist is proportional to the shaft length.': (
 'L’angle de torsion est proportionnel à la longueur de l’arbre.', 'El ángulo de giro es proporcional a la longitud del eje.', 'زاوية اللّي تتناسب مع طول العمود.',
 'L’angolo di torsione è proporzionale alla lunghezza dell’albero.', 'זווית הפיתול פרופורציונית לאורך הציר.'),
'φ = TL/(GJ): twice as long, twice the twist.': (
 'φ = TL/(GJ) : deux fois plus long, deux fois plus de torsion.', 'φ = TL/(GJ): el doble de largo, el doble de giro.', 'φ = TL/(GJ): ضعف الطول يعني ضعف اللّي.',
 'φ = TL/(GJ): lungo il doppio, torsione doppia.', 'φ = TL/(GJ): פי שניים באורך, פי שניים בפיתול.'),
'Doubling the torque on a shaft changes τ_max by a factor of…': (
 'Doubler le couple sur un arbre multiplie τ_max par…', 'Duplicar el par en un eje multiplica τ_max por…', 'مضاعفة العزم على عمود تغيّر τ_max بمعامل…',
 'Raddoppiare la coppia su un albero moltiplica τ_max per…', 'הכפלת המומנט על ציר משנה את τ_max פי…'),
'τ_max = Tc/J is proportional to T.': ('τ_max = Tc/J est proportionnel à T.', 'τ_max = Tc/J es proporcional a T.', 'τ_max = Tc/J يتناسب مع T.', 'τ_max = Tc/J è proporzionale a T.', 'τ_max = Tc/J פרופורציוני ל-T.'),
'Halving a solid shaft’s diameter (same torque) changes τ_max by a factor of…': (
 'Diviser par deux le diamètre d’un arbre plein (même couple) multiplie τ_max par…', 'Reducir a la mitad el diámetro de un eje macizo (mismo par) multiplica τ_max por…',
 'تنصيف قطر عمود مصمت (العزم نفسه) يغيّر τ_max بمعامل…', 'Dimezzare il diametro di un albero pieno (stessa coppia) moltiplica τ_max per…', 'הקטנת קוטר ציר מלא בחצי (אותו מומנט) משנה את τ_max פי…'),
'τ_max = 16T/(πd³): (1/2)³ in the denominator gives 8.': (
 'τ_max = 16T/(πd³) : (1/2)³ au dénominateur donne 8.', 'τ_max = 16T/(πd³): (1/2)³ en el denominador da 8.', 'τ_max = 16T/(πd³): ‏(1/2)³ في المقام يعطي 8.',
 'τ_max = 16T/(πd³): (1/2)³ al denominatore dà 8.', 'τ_max = 16T/(πd³): ‏(1/2)³ במכנה נותן 8.'),
'The product GJ is called the…': ('Le produit GJ s’appelle la…', 'El producto GJ se llama…', 'يُسمّى الجداء GJ…', 'Il prodotto GJ si chiama…', 'המכפלה GJ נקראת…'),
'torsional rigidity': ('rigidité en torsion', 'rigidez a torsión', 'جساءة اللّي', 'rigidezza torsionale', 'קשיחות פיתולית'),
'polar moment': ('moment polaire', 'momento polar', 'العزم القطبي', 'momento polare', 'המומנט הקוטבי'),
'section modulus': ('module de flexion', 'módulo resistente', 'معامل المقطع', 'modulo di resistenza', 'מודול החתך'),
'shear flow': ('flux de cisaillement', 'flujo cortante', 'تدفق القص', 'flusso di taglio', 'זרם גזירה'),
'It sets how much a shaft twists per unit torque and length.': (
 'Elle fixe de combien un arbre tourne par unité de couple et de longueur.', 'Fija cuánto gira un eje por unidad de par y de longitud.', 'تحدد مقدار التواء العمود لكل وحدة عزم وطول.',
 'Stabilisce quanto ruota un albero per unità di coppia e di lunghezza.', 'היא קובעת כמה ציר מתפתל ליחידת מומנט ואורך.'),
'A shaft carries +400 N·m in one segment and −200 N·m in the next, both with the same L/(GJ) = 0.0005 rad/(N·m). The total twist is…': (
 'Un arbre porte +400 N·m dans un tronçon et −200 N·m dans le suivant, tous deux avec le même L/(GJ) = 0.0005 rad/(N·m). La torsion totale est…',
 'Un eje lleva +400 N·m en un tramo y −200 N·m en el siguiente, ambos con el mismo L/(GJ) = 0.0005 rad/(N·m). El giro total es…',
 'عمود يحمل +400 N·m في جزء و−200 N·m في الجزء التالي، وكلاهما بالقيمة نفسها L/(GJ) = 0.0005 rad/(N·m). اللّي الكلي…',
 'Un albero porta +400 N·m in un tratto e −200 N·m nel successivo, entrambi con lo stesso L/(GJ) = 0.0005 rad/(N·m). La torsione totale è…',
 'ציר נושא +400 N·m בקטע אחד ו-−200 N·m בקטע הבא, שניהם עם אותו L/(GJ) = 0.0005 rad/(N·m). הפיתול הכולל…'),
'Gears in mesh carry equal torques.': ('Des engrenages en prise transmettent des couples égaux.', 'Los engranajes engranados llevan pares iguales.', 'التروس المتعشّقة تحمل عزومًا متساوية.', 'Gli ingranaggi in presa portano coppie uguali.', 'גלגלי שיניים משולבים נושאים מומנטים שווים.'),
'They carry equal tooth forces; the torques are in the ratio of the gear radii.': (
 'Ils transmettent des efforts égaux sur les dents ; les couples sont dans le rapport des rayons.', 'Llevan fuerzas iguales en los dientes; los pares están en la razón de los radios.',
 'تحمل قوى متساوية على الأسنان؛ والعزوم بنسبة أنصاف أقطار التروس.', 'Portano forze uguali sui denti; le coppie stanno nel rapporto dei raggi.', 'הם נושאים כוחות שווים על השיניים; המומנטים ביחס רדיוסי הגלגלים.'),
'A hollow shaft beats a solid one of the same weight because…': (
 'Un arbre creux bat un arbre plein de même poids car…', 'Un eje hueco supera a uno macizo del mismo peso porque…', 'يتفوق العمود المجوّف على المصمت ذي الوزن نفسه لأن…',
 'Un albero cavo batte uno pieno dello stesso peso perché…', 'ציר חלול עדיף על ציר מלא באותו משקל כי…'),
'material far from the center carries more torque': ('la matière loin du centre porte plus de couple', 'el material lejos del centro lleva más par', 'المادة البعيدة عن المركز تحمل عزمًا أكبر', 'il materiale lontano dal centro porta più coppia', 'חומר רחוק מהמרכז נושא יותר מומנט'),
'it has no center to fail': ('il n’a pas de centre qui puisse rompre', 'no tiene centro que pueda fallar', 'ليس له مركز ينهار', 'non ha un centro che possa cedere', 'אין לו מרכז שיכשל'),
'G is larger': ('G est plus grand', 'G es mayor', 'G أكبر', 'G è maggiore', 'G גדול יותר'),
'it twists more': ('il tourne davantage', 'gira más', 'يلتوي أكثر', 'ruota di più', 'הוא מתפתל יותר'),
'J grows with ρ²: moving material outward raises stiffness and strength per kilogram.': (
 'J croît avec ρ² : déplacer la matière vers l’extérieur augmente rigidité et résistance par kilogramme.', 'J crece con ρ²: llevar material hacia fuera aumenta la rigidez y la resistencia por kilogramo.',
 'يزداد J مع ρ²: نقل المادة إلى الخارج يرفع الجساءة والمقاومة لكل كيلوغرام.', 'J cresce con ρ²: spostare il materiale verso l’esterno aumenta rigidezza e resistenza per chilogrammo.',
 'J גדל עם ρ²: הזזת חומר החוצה מגדילה קשיחות וחוזק לכל קילוגרם.'),
'Torque times angular speed gives…': ('Le couple multiplié par la vitesse angulaire donne…', 'El par por la velocidad angular da…', 'العزم مضروبًا في السرعة الزاوية يعطي…', 'La coppia per la velocità angolare dà…', 'מומנט כפול מהירות זוויתית נותן…'),
'power': ('la puissance', 'la potencia', 'القدرة', 'la potenza', 'הספק'),
'energy': ('l’énergie', 'la energía', 'الطاقة', 'l’energia', 'אנרגיה'),
'stress': ('la contrainte', 'la tensión', 'الإجهاد', 'la tensione', 'מאמץ'),
'twist': ('la torsion', 'el giro', 'اللّي', 'la torsione', 'פיתול'),
'P = Tω, in watts when T is in N·m and ω in rad/s.': ('P = Tω, en watts quand T est en N·m et ω en rad/s.', 'P = Tω, en vatios si T está en N·m y ω en rad/s.', 'P = Tω بالواط عندما يكون T بوحدة N·m وω بوحدة rad/s.', 'P = Tω, in watt se T è in N·m e ω in rad/s.', 'P = Tω, בוואטים כאשר T ב-N·m ו-ω ב-rad/s.'),
'Stress at the bore of a hollow shaft': ('Contrainte à l’alésage d’un arbre creux', 'Tensión en el interior de un eje hueco', 'الإجهاد عند التجويف الداخلي لعمود مجوّف', 'Tensione sul foro di un albero cavo', 'מאמץ בקדח של ציר חלול'),
'τ_inner = τ_max × d_i/d_o': ('τ_inner = τ_max × d_i/d_o',) * 5,
'Thin-walled tube in torsion': ('Tube mince en torsion', 'Tubo de pared delgada a torsión', 'أنبوب رقيق الجدار تحت اللّي', 'Tubo in parete sottile a torsione', 'צינור דק דופן בפיתול'),
'τ ≈ T/(2A_m t), A_m inside the mid-wall line': (
 'τ ≈ T/(2A_m t), A_m à l’intérieur de la ligne moyenne de la paroi', 'τ ≈ T/(2A_m t), A_m dentro de la línea media de la pared', 'τ ≈ T/(2A_m t)، حيث A_m المساحة داخل خط منتصف الجدار',
 'τ ≈ T/(2A_m t), A_m all’interno della linea media della parete', 'τ ≈ T/(2A_m t), ‏A_m השטח שבתוך קו אמצע הדופן'),
'Solid shaft, short form': ('Arbre plein, forme courte', 'Eje macizo, forma corta', 'العمود المصمت، الصيغة المختصرة', 'Albero pieno, forma breve', 'ציר מלא, צורה מקוצרת'),
'Polar moment J': ('Moment polaire J', 'Momento polar J', 'العزم القطبي J', 'Momento polare J', 'המומנט הקוטבי J'),
'The cross-section’s resistance to twisting, in m⁴': ('La résistance de la section à la torsion, en m⁴', 'La resistencia de la sección a la torsión, en m⁴', 'مقاومة المقطع للّي، بوحدة m⁴', 'La resistenza della sezione alla torsione, in m⁴', 'התנגדות החתך לפיתול, ב-m⁴'),
'Torsional rigidity': ('Rigidité en torsion', 'Rigidez a torsión', 'جساءة اللّي', 'Rigidezza torsionale', 'קשיחות פיתולית'),
'Twist of a stepped shaft': ('Torsion d’un arbre à gradins', 'Giro de un eje escalonado', 'لَيّ عمود متدرّج', 'Torsione di un albero a gradini', 'פיתול של ציר מדורג'),
'φ = Σ T_iL_i/(G_iJ_i), with signs': ('φ = Σ T_iL_i/(G_iJ_i), avec les signes', 'φ = Σ T_iL_i/(G_iJ_i), con signos', 'φ = Σ T_iL_i/(G_iJ_i)، مع الإشارات', 'φ = Σ T_iL_i/(G_iJ_i), con i segni', 'φ = Σ T_iL_i/(G_iJ_i), עם סימנים'),
'Shaft speed': ('Vitesse de l’arbre', 'Velocidad del eje', 'سرعة العمود', 'Velocità dell’albero', 'מהירות הציר'),
'ω = 2πn/60 rad/s for n in rpm': ('ω = 2πn/60 rad/s pour n en tr/min', 'ω = 2πn/60 rad/s para n en rpm', 'ω = 2πn/60 rad/s لـ n بوحدة rpm', 'ω = 2πn/60 rad/s per n in giri/min', 'ω = 2πn/60 rad/s עבור n ב-rpm'),
'Gear torques': ('Couples des engrenages', 'Pares de los engranajes', 'عزوم التروس', 'Coppie degli ingranaggi', 'מומנטים בגלגלי שיניים'),
'T₂/T₁ = r₂/r₁: the slower gear carries the larger torque': (
 'T₂/T₁ = r₂/r₁ : l’engrenage le plus lent porte le plus grand couple', 'T₂/T₁ = r₂/r₁: el engranaje más lento lleva el par mayor', 'T₂/T₁ = r₂/r₁: الترس الأبطأ يحمل العزم الأكبر',
 'T₂/T₁ = r₂/r₁: l’ingranaggio più lento porta la coppia maggiore', 'T₂/T₁ = r₂/r₁: הגלגל האיטי יותר נושא את המומנט הגדול יותר'),
'Plane sections in torsion': ('Sections planes en torsion', 'Secciones planas a torsión', 'المقاطع المستوية في اللّي', 'Sezioni piane in torsione', 'חתכים מישוריים בפיתול'),
'A circular section stays plane and rotates as a rigid disc': (
 'Une section circulaire reste plane et tourne comme un disque rigide', 'Una sección circular sigue plana y gira como un disco rígido', 'يبقى المقطع الدائري مستويًا ويدور كقرص صلب',
 'Una sezione circolare resta piana e ruota come un disco rigido', 'חתך עגול נשאר מישורי ומסתובב כדיסקה קשיחה'),
'Pure shear on the surface': ('Cisaillement pur en surface', 'Cortante pura en la superficie', 'القص الخالص على السطح', 'Taglio puro in superficie', 'גזירה טהורה בפני השטח'),
'Torsion puts the surface in pure shear; brittle shafts break on a 45° helix': (
 'La torsion met la surface en cisaillement pur ; les arbres fragiles rompent selon une hélice à 45°', 'La torsión pone la superficie en cortante pura; los ejes frágiles rompen en una hélice a 45°',
 'يضع اللّي السطح في قص خالص؛ وتنكسر الأعمدة الهشّة على حلزون بزاوية 45°', 'La torsione mette la superficie in taglio puro; gli alberi fragili si rompono su un’elica a 45°',
 'פיתול מכניס את פני השטח לגזירה טהורה; צירים פריכים נשברים בסליל של 45°'),
'Sizing for stiffness': ('Dimensionner en rigidité', 'Dimensionar por rigidez', 'التصميم وفق الجساءة', 'Dimensionare per rigidezza', 'תכנון לפי קשיחות'),
'Choose d so that φ = TL/(GJ) stays under the allowed twist': (
 'Choisissez d pour que φ = TL/(GJ) reste sous la torsion admise', 'Elige d para que φ = TL/(GJ) quede por debajo del giro permitido', 'اختر d بحيث يبقى φ = TL/(GJ) دون اللّي المسموح',
 'Scegli d in modo che φ = TL/(GJ) resti sotto la torsione ammessa', 'בחרו d כך ש-φ = TL/(GJ) יישאר מתחת לפיתול המותר'),
'Statically indeterminate shaft': ('Arbre hyperstatique', 'Eje hiperestático', 'عمود غير محدد استاتيكيًا', 'Albero iperstatico', 'ציר לא מסוים סטטית'),
'Fixed at both ends: the twists of the two parts must add to zero': (
 'Encastré aux deux bouts : les torsions des deux parties doivent avoir une somme nulle', 'Empotrado en ambos extremos: los giros de las dos partes deben sumar cero',
 'مثبّت من الطرفين: يجب أن يكون مجموع لَيّ الجزأين صفرًا', 'Incastrato ai due estremi: le torsioni delle due parti devono sommare a zero', 'מרותק בשני הקצוות: סכום הפיתולים של שני החלקים חייב להיות אפס'),
'Hollow vs solid': ('Creux ou plein', 'Hueco frente a macizo', 'المجوّف مقابل المصمت', 'Cavo o pieno', 'חלול מול מלא'),
'Same weight, hollow is stiffer and stronger in torsion': (
 'À poids égal, le creux est plus rigide et plus résistant en torsion', 'Con el mismo peso, el hueco es más rígido y resistente a torsión', 'بالوزن نفسه، المجوّف أكثر جساءة ومقاومة في اللّي',
 'A parità di peso, il cavo è più rigido e resistente a torsione', 'באותו משקל, החלול קשיח וחזק יותר בפיתול'),
'Units for twist': ('Unités de la torsion', 'Unidades del giro', 'وحدات اللّي', 'Unità della torsione', 'יחידות לפיתול'),
'φ comes out in radians: multiply by 180/π for degrees': (
 'φ sort en radians : multipliez par 180/π pour les degrés', 'φ sale en radianes: multiplica por 180/π para grados', 'يخرج φ بالراديان: اضرب في 180/π للحصول على الدرجات',
 'φ esce in radianti: moltiplica per 180/π per i gradi', 'φ יוצא ברדיאנים: הכפילו ב-180/π למעלות'),
'Torsion and twisting, worked in the lecture notes.': ('La torsion, traitée dans les notes de cours.', 'La torsión, resuelta en los apuntes.', 'اللّي والالتواء، مشروحان في ملاحظات المحاضرة.', 'La torsione, svolta negli appunti delle lezioni.', 'פיתול, פתור בסיכומי ההרצאה.'),
'Turn a platform and see how force and lever arm make torque.': (
 'Faites tourner un plateau et voyez comment force et bras de levier font un moment.', 'Gira una plataforma y mira cómo la fuerza y el brazo de palanca producen un par.',
 'أدر منصة وشاهد كيف تصنع القوة وذراع الرافعة العزم.', 'Fai ruotare una piattaforma e guarda come forza e braccio fanno un momento.', 'סובבו משטח וראו איך כוח וזרוע מנוף יוצרים מומנט.'),
}
