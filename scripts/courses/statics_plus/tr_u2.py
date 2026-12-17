"""Statics translation pass (Dec 17 2026): Unit 2. English -> (fr, es, ar, it, he)."""
TR = {
'Equilibrium of a Particle': (
 'Équilibre d’un point matériel', 'Equilibrio de una partícula', 'اتزان الجسيم', 'Equilibrio di un punto materiale', 'שיווי משקל של חלקיק'),
'A worked example: free-body diagrams for a window washer, one body at a time.': (
 'Un exemple corrigé : les diagrammes du corps libre d’un laveur de vitres, un corps à la fois.',
 'Un ejemplo resuelto: diagramas de cuerpo libre para un limpiador de ventanas, un cuerpo cada vez.',
 'مثال محلول: مخططات الجسم الحر لعامل تنظيف النوافذ، جسمًا جسمًا.',
 'Un esempio svolto: diagrammi di corpo libero per un lavavetri, un corpo alla volta.',
 'דוגמה פתורה: תרשימי גוף חופשי לשוטף חלונות, גוף אחד בכל פעם.'),
'The ideal rope: why the tension is the same all along a light rope.': (
 'La corde idéale : pourquoi la tension est la même tout le long d’une corde légère.',
 'La cuerda ideal: por qué la tensión es la misma a lo largo de una cuerda ligera.',
 'الحبل المثالي: لماذا يكون الشد هو نفسه على طول حبل خفيف.',
 'La fune ideale: perché la tensione è la stessa lungo tutta una fune leggera.',
 'החבל האידאלי: מדוע המתיחות זהה לאורך כל חבל קל.'),
'Pick the point where the forces meet (a ring, a knot, a pin) and draw its free-body diagram with every force on it.': (
 'Choisissez le point où les forces se rencontrent (un anneau, un nœud, une articulation) et tracez son diagramme du corps libre avec toutes les forces qui s’y exercent.',
 'Elige el punto donde se encuentran las fuerzas (un anillo, un nudo, un pasador) y dibuja su diagrama de cuerpo libre con todas las fuerzas sobre él.',
 'اختر النقطة التي تلتقي عندها القوى (حلقة أو عقدة أو مسمار مفصلي) وارسم مخطط الجسم الحر لها بكل القوى المؤثرة فيها.',
 'Scegli il punto in cui le forze si incontrano (un anello, un nodo, un perno) e disegna il suo diagramma di corpo libero con tutte le forze che agiscono su di esso.',
 'בחרו את הנקודה שבה הכוחות נפגשים (טבעת, קשר, פין) ושרטטו את תרשים הגוף החופשי שלה עם כל הכוחות הפועלים עליה.'),
'Give each unknown cable a tension pulling away from the point, along the cable.': (
 'Donnez à chaque câble inconnu une tension qui tire en s’éloignant du point, le long du câble.',
 'Asigna a cada cable desconocido una tensión que tira alejándose del punto, a lo largo del cable.',
 'أعطِ كل كابل مجهول شدًّا يسحب مبتعدًا عن النقطة، على امتداد الكابل.',
 'Dai a ogni cavo incognito una tensione che tira allontanandosi dal punto, lungo il cavo.',
 'תנו לכל כבל לא ידוע מתיחות המושכת הרחק מהנקודה, לאורך הכבל.'),
'Write ΣF_x = 0 and ΣF_y = 0 (and ΣF_z = 0 in 3D), resolving each force with its angle or unit vector.': (
 'Écrivez ΣF_x = 0 et ΣF_y = 0 (et ΣF_z = 0 en 3D), en décomposant chaque force avec son angle ou son vecteur unitaire.',
 'Escribe ΣF_x = 0 y ΣF_y = 0 (y ΣF_z = 0 en 3D), descomponiendo cada fuerza con su ángulo o su vector unitario.',
 'اكتب ΣF_x = 0 وΣF_y = 0 (وΣF_z = 0 في 3D)، محلِّلًا كل قوة بزاويتها أو متجه وحدتها.',
 'Scrivi ΣF_x = 0 e ΣF_y = 0 (e ΣF_z = 0 in 3D), scomponendo ogni forza con il suo angolo o il suo versore.',
 'כתבו ΣF_x = 0 ו-ΣF_y = 0 ‏(ו-ΣF_z = 0 ב-3D), ופרקו כל כוח לפי הזווית או וקטור היחידה שלו.'),
'Solve the two (or three) equations for the unknowns; Cramer’s rule or substitution both work.': (
 'Résolvez les deux (ou trois) équations pour trouver les inconnues ; la règle de Cramer ou la substitution conviennent toutes deux.',
 'Resuelve las dos (o tres) ecuaciones para las incógnitas; sirven tanto la regla de Cramer como la sustitución.',
 'حلّ المعادلتين (أو المعادلات الثلاث) لإيجاد المجاهيل؛ تصلح قاعدة كرامر والتعويض كلاهما.',
 'Risolvi le due (o tre) equazioni per le incognite; vanno bene sia la regola di Cramer sia la sostituzione.',
 'פתרו את שתי (או שלוש) המשוואות עבור הנעלמים; גם כלל קרמר וגם הצבה עובדים.'),
'Check: every cable tension must come out positive (a cable cannot push), and the forces drawn tip to tail must close.': (
 'Vérifiez : chaque tension de câble doit être positive (un câble ne peut pas pousser), et les forces dessinées bout à bout doivent former un polygone fermé.',
 'Comprueba: toda tensión de cable debe salir positiva (un cable no puede empujar), y las fuerzas dibujadas punta con cola deben cerrarse.',
 'تحقّق: يجب أن يخرج شد كل كابل موجبًا (فالكابل لا يدفع)، ويجب أن تنغلق القوى المرسومة من الرأس إلى الذيل.',
 'Verifica: ogni tensione di cavo deve risultare positiva (un cavo non può spingere) e le forze disegnate punta-coda devono chiudersi.',
 'בדקו: כל מתיחות בכבל חייבת לצאת חיובית (כבל אינו יכול לדחוף), והכוחות המשורטטים ראש לזנב חייבים להיסגר.'),
'A 100 N lamp hangs from two cables: cable A at 30° above horizontal to the left, cable B at 60° above horizontal to the right. Find both tensions.': (
 'Une lampe de 100 N est suspendue à deux câbles : le câble A à 30° au-dessus de l’horizontale vers la gauche, le câble B à 60° au-dessus de l’horizontale vers la droite. Trouvez les deux tensions.',
 'Una lámpara de 100 N cuelga de dos cables: el cable A a 30° sobre la horizontal hacia la izquierda y el cable B a 60° sobre la horizontal hacia la derecha. Halla ambas tensiones.',
 'يتدلّى مصباح وزنه 100 N من كابلين: الكابل A بزاوية 30° فوق الأفقي إلى اليسار، والكابل B بزاوية 60° فوق الأفقي إلى اليمين. أوجد الشدّين.',
 'Una lampada di 100 N è appesa a due cavi: il cavo A a 30° sopra l’orizzontale verso sinistra, il cavo B a 60° sopra l’orizzontale verso destra. Trova le due tensioni.',
 'מנורה של 100 N תלויה על שני כבלים: כבל A בזווית 30° מעל האופק שמאלה, כבל B בזווית 60° מעל האופק ימינה. מצאו את שתי המתיחויות.'),
'From x: T_B = T_A cos 30°/cos 60° = 1.732 T_A. Put it into y.': (
 'D’après x : T_B = T_A cos 30°/cos 60° = 1.732 T_A. Remplacez dans y.',
 'De x: T_B = T_A cos 30°/cos 60° = 1.732 T_A. Sustitúyelo en y.',
 'من x: ‏T_B = T_A cos 30°/cos 60° = 1.732 T_A. عوّض بها في y.',
 'Da x: T_B = T_A cos 30°/cos 60° = 1.732 T_A. Sostituiscilo in y.',
 'מ-x: ‏T_B = T_A cos 30°/cos 60° = 1.732 T_A. הציבו ב-y.'),
'T_A = 50.0 N, T_B = 86.6 N: the steeper cable carries more': (
 'T_A = 50.0 N, T_B = 86.6 N : le câble le plus incliné porte davantage',
 'T_A = 50.0 N, T_B = 86.6 N: el cable más empinado soporta más',
 'T_A = 50.0 N وT_B = 86.6 N: الكابل الأكثر انحدارًا يحمل أكثر',
 'T_A = 50.0 N, T_B = 86.6 N: il cavo più ripido porta di più',
 'T_A = 50.0 N, ‏T_B = 86.6 N: הכבל התלול יותר נושא יותר'),
'Along the slope T = mg sin θ; across it N = mg cos θ.': (
 'Le long de la pente T = mg sin θ ; perpendiculairement N = mg cos θ.',
 'A lo largo de la pendiente T = mg sin θ; perpendicular a ella N = mg cos θ.',
 'على امتداد المنحدر T = mg sin θ؛ وعموديًا عليه N = mg cos θ.',
 'Lungo il pendio T = mg sin θ; perpendicolarmente N = mg cos θ.',
 'לאורך המדרון T = mg sin θ; בניצב אליו N = mg cos θ.'),
'By symmetry the three tensions are equal; their vertical parts add to 600 N.': (
 'Par symétrie, les trois tensions sont égales ; leurs parties verticales totalisent 600 N.',
 'Por simetría las tres tensiones son iguales; sus partes verticales suman 600 N.',
 'بالتماثل تتساوى الشدود الثلاثة؛ ومجموع أجزائها الرأسية 600 N.',
 'Per simmetria le tre tensioni sono uguali; le loro parti verticali sommano 600 N.',
 'מסימטריה שלוש המתיחויות שוות; החלקים האנכיים שלהן מסתכמים ב-600 N.'),
'Each sling carries half the weight in its vertical part: T sin 60° = W/2.': (
 'Chaque élingue porte la moitié du poids par sa partie verticale : T sin 60° = W/2.',
 'Cada eslinga soporta la mitad del peso con su parte vertical: T sin 60° = W/2.',
 'يحمل كل حبل رفع نصف الوزن في جزئه الرأسي: T sin 60° = W/2.',
 'Ogni braca porta metà del peso con la sua parte verticale: T sin 60° = W/2.',
 'כל רצועת הרמה נושאת חצי מהמשקל בחלק האנכי שלה: T sin 60° = W/2.'),
'T = W/(2 sin θ): what happens to sin θ as θ shrinks?': (
 'T = W/(2 sin θ) : que devient sin θ quand θ diminue ?',
 'T = W/(2 sin θ): ¿qué le pasa a sin θ cuando θ disminuye?',
 'T = W/(2 sin θ): ماذا يحدث لـ sin θ عندما تصغر θ؟',
 'T = W/(2 sin θ): che cosa succede a sin θ quando θ diminuisce?',
 'T = W/(2 sin θ): מה קורה ל-sin θ כש-θ קטנה?'),
'In the Try it, the steeper cable (60°) carries…': (
 'Dans « À vous de jouer », le câble le plus incliné (60°) porte…',
 'En «Inténtalo», el cable más empinado (60°) soporta…',
 'في «جرّبه بنفسك»، يحمل الكابل الأكثر انحدارًا (60°)…',
 'In «Prova tu», il cavo più ripido (60°) porta…',
 'ב"נסו בעצמכם", הכבל התלול יותר (60°) נושא…'),
'A 500 kg load hangs from two symmetric cables, each 45° above horizontal. Each tension is…': (
 'Une charge de 500 kg est suspendue à deux câbles symétriques, chacun à 45° au-dessus de l’horizontale. Chaque tension vaut…',
 'Una carga de 500 kg cuelga de dos cables simétricos, cada uno a 45° sobre la horizontal. Cada tensión es…',
 'يتدلّى حمل كتلته 500 kg من كابلين متماثلين، كلٌّ منهما بزاوية 45° فوق الأفقي. كل شد يساوي…',
 'Un carico di 500 kg è appeso a due cavi simmetrici, ciascuno a 45° sopra l’orizzontale. Ogni tensione è…',
 'מטען של 500 kg תלוי על שני כבלים סימטריים, כל אחד בזווית 45° מעל האופק. כל מתיחות היא…'),
'…and at 30° above horizontal each tension becomes…': (
 '…et à 30° au-dessus de l’horizontale, chaque tension devient…', '…y a 30° sobre la horizontal cada tensión pasa a ser…', '…وبزاوية 30° فوق الأفقي يصبح كل شد…', '…e a 30° sopra l’orizzontale ogni tensione diventa…', '…ובזווית 30° מעל האופק כל מתיחות הופכת ל…'),
'A 20 kg crate on a smooth 30° ramp is held by a rope parallel to the ramp. The rope tension is…': (
 'Une caisse de 20 kg sur une rampe lisse à 30° est retenue par une corde parallèle à la rampe. La tension de la corde vaut…',
 'Un cajón de 20 kg sobre una rampa lisa de 30° está sujeto por una cuerda paralela a la rampa. La tensión de la cuerda es…',
 'صندوق كتلته 20 kg على منحدر أملس بزاوية 30° يمسكه حبل موازٍ للمنحدر. شد الحبل يساوي…',
 'Una cassa di 20 kg su una rampa liscia a 30° è trattenuta da una fune parallela alla rampa. La tensione della fune è…',
 'ארגז של 20 kg על רמפה חלקה בזווית 30° מוחזק בחבל המקביל לרמפה. המתיחות בחבל היא…'),
'A particle in equilibrium may be moving.': (
 'Un point matériel en équilibre peut être en mouvement.', 'Una partícula en equilibrio puede estar moviéndose.', 'قد يكون الجسيم المتزن متحركًا.', 'Un punto materiale in equilibrio può essere in moto.', 'חלקיק בשיווי משקל יכול לנוע.'),
'Equilibrium means zero acceleration: at rest, or at constant velocity.': (
 'L’équilibre signifie une accélération nulle : au repos, ou à vitesse constante.', 'Equilibrio significa aceleración cero: en reposo o a velocidad constante.', 'الاتزان يعني تسارعًا صفريًّا: ساكنًا أو بسرعة ثابتة.', 'Equilibrio significa accelerazione nulla: fermo, o a velocità costante.', 'שיווי משקל פירושו תאוצה אפס: במנוחה או במהירות קבועה.'),
'A spring with k = 2,000 N/m holds a 400 N load. It stretches…': (
 'Un ressort de raideur k = 2,000 N/m retient une charge de 400 N. Il s’allonge de…',
 'Un resorte con k = 2,000 N/m sostiene una carga de 400 N. Se estira…',
 'نابض ثابته k = 2,000 N/m يحمل حملًا مقداره 400 N. يستطيل بمقدار…',
 'Una molla con k = 2,000 N/m regge un carico di 400 N. Si allunga di…',
 'קפיץ עם k = 2,000 N/m מחזיק עומס של 400 N. הוא מתארך ב…'),
'In a free-body diagram you draw…': (
 'Dans un diagramme du corps libre, on dessine…', 'En un diagrama de cuerpo libre se dibujan…', 'في مخطط الجسم الحر ترسم…', 'In un diagramma di corpo libero si disegnano…', 'בתרשים גוף חופשי משרטטים…'),
'only the forces acting on the chosen body': (
 'seulement les forces qui agissent sur le corps choisi', 'solo las fuerzas que actúan sobre el cuerpo elegido', 'القوى المؤثرة في الجسم المختار فقط', 'solo le forze che agiscono sul corpo scelto', 'רק את הכוחות הפועלים על הגוף שנבחר'),
'every force in the problem': ('toutes les forces du problème', 'todas las fuerzas del problema', 'كل قوة في المسألة', 'tutte le forze del problema', 'כל כוח בבעיה'),
'the forces the body exerts on others': ('les forces que le corps exerce sur les autres', 'las fuerzas que el cuerpo ejerce sobre otros', 'القوى التي يؤثر بها الجسم في غيره', 'le forze che il corpo esercita sugli altri', 'את הכוחות שהגוף מפעיל על אחרים'),
'only the known forces': ('seulement les forces connues', 'solo las fuerzas conocidas', 'القوى المعلومة فقط', 'solo le forze note', 'רק את הכוחות הידועים'),
'Isolate the body; show only what acts on it, known and unknown.': (
 'Isolez le corps ; ne montrez que ce qui agit sur lui, connu ou inconnu.', 'Aísla el cuerpo; muestra solo lo que actúa sobre él, conocido o desconocido.', 'اعزل الجسم؛ وأظهر فقط ما يؤثر فيه، معلومًا كان أو مجهولًا.', 'Isola il corpo; mostra solo ciò che agisce su di esso, noto o incognito.', 'בודדו את הגוף; הראו רק את מה שפועל עליו, ידוע ולא ידוע.'),
'Three forces in equilibrium, drawn tip to tail, form…': (
 'Trois forces en équilibre, dessinées bout à bout, forment…', 'Tres fuerzas en equilibrio, dibujadas punta con cola, forman…', 'ثلاث قوى متزنة، مرسومة من الرأس إلى الذيل، تشكّل…', 'Tre forze in equilibrio, disegnate punta-coda, formano…', 'שלושה כוחות בשיווי משקל, משורטטים ראש לזנב, יוצרים…'),
'a closed triangle': ('un triangle fermé', 'un triángulo cerrado', 'مثلثًا مغلقًا', 'un triangolo chiuso', 'משולש סגור'),
'a straight line': ('une ligne droite', 'una línea recta', 'خطًّا مستقيمًا', 'una linea retta', 'קו ישר'),
'an open path': ('un chemin ouvert', 'un camino abierto', 'مسارًا مفتوحًا', 'un percorso aperto', 'מסלול פתוח'),
'a right angle always': ('toujours un angle droit', 'siempre un ángulo recto', 'زاوية قائمة دائمًا', 'sempre un angolo retto', 'תמיד זווית ישרה'),
'Their sum is zero, so the path returns to its start.': (
 'Leur somme est nulle, donc le chemin revient à son point de départ.', 'Su suma es cero, así que el camino vuelve a su inicio.', 'مجموعها صفر، لذا يعود المسار إلى بدايته.', 'La loro somma è zero, quindi il percorso torna al punto di partenza.', 'סכומם אפס, ולכן המסלול חוזר לנקודת ההתחלה.'),
'A solved cable tension of −200 N means the cable is pushing.': (
 'Une tension de câble calculée de −200 N signifie que le câble pousse.', 'Una tensión de cable calculada de −200 N significa que el cable empuja.', 'شد كابل محسوب مقداره −200 N يعني أن الكابل يدفع.', 'Una tensione di cavo calcolata di −200 N significa che il cavo spinge.', 'מתיחות כבל מחושבת של −200 N פירושה שהכבל דוחף.'),
'A cable can only pull. A negative answer means the setup cannot be in equilibrium as drawn, or the direction was assumed wrong for a strut.': (
 'Un câble ne peut que tirer. Une réponse négative signifie que le montage ne peut pas être en équilibre tel qu’il est dessiné, ou que le sens a été mal supposé pour une bielle.',
 'Un cable solo puede tirar. Una respuesta negativa significa que el montaje no puede estar en equilibrio tal como está dibujado, o que se supuso mal el sentido en un puntal.',
 'الكابل لا يستطيع إلا السحب. الإجابة السالبة تعني أن الترتيب لا يمكن أن يكون متزنًا كما رُسم، أو أن الاتجاه افتُرض خطأً في حالة دعامة.',
 'Un cavo può solo tirare. Una risposta negativa significa che il sistema non può essere in equilibrio così come è disegnato, oppure che il verso è stato assunto male per un puntone.',
 'כבל יכול רק למשוך. תשובה שלילית פירושה שהמערכת אינה יכולה להיות בשיווי משקל כפי ששורטטה, או שהכיוון הונח בטעות עבור תומכה.'),
'A smooth pulley turns a rope through 90°. If one side has 300 N, the other side has…': (
 'Une poulie lisse fait tourner une corde de 90°. Si un côté porte 300 N, l’autre porte…',
 'Una polea lisa desvía una cuerda 90°. Si un lado tiene 300 N, el otro tiene…',
 'بكرة ملساء تحرف حبلًا بزاوية 90°. إذا كان في جانب 300 N، ففي الجانب الآخر…',
 'Una puleggia liscia devia una fune di 90°. Se un lato ha 300 N, l’altro ha…',
 'גלגלת חלקה מסובבת חבל ב-90°. אם בצד אחד 300 N, בצד השני…'),
'An ideal (frictionless) pulley only changes the direction of the tension.': (
 'Une poulie idéale (sans frottement) ne change que la direction de la tension.', 'Una polea ideal (sin fricción) solo cambia la dirección de la tensión.', 'البكرة المثالية (عديمة الاحتكاك) تغيّر اتجاه الشد فقط.', 'Una puleggia ideale (senza attrito) cambia solo la direzione della tensione.', 'גלגלת אידאלית (ללא חיכוך) משנה רק את כיוון המתיחות.'),
'The force that pulley’s axle must supply is…': (
 'La force que l’axe de cette poulie doit fournir vaut…', 'La fuerza que debe dar el eje de esa polea es…', 'القوة التي يجب أن يقدمها محور تلك البكرة هي…', 'La forza che l’asse di quella puleggia deve fornire è…', 'הכוח שציר הגלגלת חייב לספק הוא…'),
'424 N at 45°': ('424 N à 45°', '424 N a 45°', '424 N بزاوية 45°', '424 N a 45°', '424 N בזווית 45°'),
'Two 300 N pulls at 90°: √2 × 300 = 424 N': (
 'Deux tractions de 300 N à 90° : √2 × 300 = 424 N', 'Dos tirones de 300 N a 90°: √2 × 300 = 424 N', 'سحبتان مقدار كلٍّ منهما 300 N بزاوية 90°: √2 × 300 = 424 N', 'Due trazioni di 300 N a 90°: √2 × 300 = 424 N', 'שתי משיכות של 300 N בזווית 90°: √2 × 300 = 424 N'),
'A 3D particle problem with three unknown cable tensions needs…': (
 'Un problème de point matériel en 3D avec trois tensions de câble inconnues nécessite…', 'Un problema de partícula en 3D con tres tensiones de cable desconocidas necesita…', 'مسألة جسيم في 3D بثلاثة شدود كابلات مجهولة تحتاج إلى…', 'Un problema di punto materiale in 3D con tre tensioni di cavo incognite richiede…', 'בעיית חלקיק ב-3D עם שלוש מתיחויות כבל לא ידועות דורשת…'),
'ΣF_x = 0, ΣF_y = 0 and ΣF_z = 0': ('ΣF_x = 0, ΣF_y = 0 et ΣF_z = 0', 'ΣF_x = 0, ΣF_y = 0 y ΣF_z = 0', 'ΣF_x = 0 وΣF_y = 0 وΣF_z = 0', 'ΣF_x = 0, ΣF_y = 0 e ΣF_z = 0', 'ΣF_x = 0, ‏ΣF_y = 0 ו-ΣF_z = 0'),
'one moment equation': ('une équation des moments', 'una ecuación de momentos', 'معادلة عزوم واحدة', 'un’equazione dei momenti', 'משוואת מומנטים אחת'),
'only ΣF_z = 0': ('seulement ΣF_z = 0', 'solo ΣF_z = 0', 'ΣF_z = 0 فقط', 'solo ΣF_z = 0', 'רק ΣF_z = 0'),
'four equations': ('quatre équations', 'cuatro ecuaciones', 'أربع معادلات', 'quattro equazioni', 'ארבע משוואות'),
'Three equations for three unknowns.': ('Trois équations pour trois inconnues.', 'Tres ecuaciones para tres incógnitas.', 'ثلاث معادلات لثلاثة مجاهيل.', 'Tre equazioni per tre incognite.', 'שלוש משוואות לשלושה נעלמים.'),
'Cable AB runs from A = (0, 0, 0) to B = (3, 0, 4) m. The unit vector from A to B is…': (
 'Le câble AB va de A = (0, 0, 0) à B = (3, 0, 4) m. Le vecteur unitaire de A vers B est…',
 'El cable AB va de A = (0, 0, 0) a B = (3, 0, 4) m. El vector unitario de A a B es…',
 'يمتد الكابل AB من A = (0, 0, 0) إلى B = (3, 0, 4) m. متجه الوحدة من A إلى B هو…',
 'Il cavo AB va da A = (0, 0, 0) a B = (3, 0, 4) m. Il versore da A a B è…',
 'כבל AB נמתח מ-A = (0, 0, 0) ל-B = (3, 0, 4) m. וקטור היחידה מ-A ל-B הוא…'),
'|AB| = 5 m; divide each component by 5.': (
 '|AB| = 5 m ; divisez chaque composante par 5.', '|AB| = 5 m; divide cada componente entre 5.', '|AB| = 5 m؛ اقسم كل مركّبة على 5.', '|AB| = 5 m; dividi ogni componente per 5.', '|AB| = 5 m; חלקו כל רכיב ב-5.'),
'For a particle there is no need for a moment equation.': (
 'Pour un point matériel, une équation des moments n’est pas nécessaire.', 'Para una partícula no hace falta una ecuación de momentos.', 'لا حاجة لمعادلة عزوم في حالة الجسيم.', 'Per un punto materiale non serve un’equazione dei momenti.', 'לחלקיק אין צורך במשוואת מומנטים.'),
'All the forces pass through one point, so they produce no moment about it.': (
 'Toutes les forces passent par un même point, elles ne produisent donc aucun moment autour de lui.', 'Todas las fuerzas pasan por un punto, así que no producen momento respecto a él.', 'تمر كل القوى بنقطة واحدة، فلا تنتج عزمًا حولها.', 'Tutte le forze passano per un punto, quindi non producono momento rispetto a esso.', 'כל הכוחות עוברים דרך נקודה אחת, ולכן אינם יוצרים מומנט סביבה.'),
'A sign weighing 200 N hangs from one horizontal cable and one cable at 45°. The 45° cable’s tension is…': (
 'Un panneau de 200 N est suspendu à un câble horizontal et à un câble à 45°. La tension du câble à 45° vaut…',
 'Un letrero de 200 N cuelga de un cable horizontal y de un cable a 45°. La tensión del cable a 45° es…',
 'لافتة وزنها 200 N معلقة بكابل أفقي وكابل بزاوية 45°. شد الكابل ذي الزاوية 45° يساوي…',
 'Un cartello di 200 N è appeso a un cavo orizzontale e a un cavo a 45°. La tensione del cavo a 45° è…',
 'שלט במשקל 200 N תלוי על כבל אופקי אחד ועל כבל בזווית 45°. המתיחות בכבל ה-45° היא…'),
'Only the 45° cable holds weight: T sin 45° = 200, T = 283 N (and the horizontal cable carries 200 N).': (
 'Seul le câble à 45° porte le poids : T sin 45° = 200, T = 283 N (et le câble horizontal porte 200 N).',
 'Solo el cable a 45° sostiene el peso: T sin 45° = 200, T = 283 N (y el cable horizontal lleva 200 N).',
 'الكابل ذو الزاوية 45° وحده يحمل الوزن: T sin 45° = 200، فيكون T = 283 N (ويحمل الكابل الأفقي 200 N).',
 'Solo il cavo a 45° regge il peso: T sin 45° = 200, T = 283 N (e il cavo orizzontale porta 200 N).',
 'רק כבל ה-45° נושא משקל: T sin 45° = 200, ‏T = 283 N ‏(והכבל האופקי נושא 200 N).'),
'Rigging crews keep sling angles steep mainly because…': (
 'Les équipes de levage gardent des élingues très inclinées surtout parce que…', 'Los equipos de izaje mantienen las eslingas empinadas sobre todo porque…', 'تحافظ فرق الرفع على زوايا حبال الرفع حادّة أساسًا لأن…', 'Le squadre di sollevamento tengono le brache ripide soprattutto perché…', 'צוותי הרמה שומרים על זוויות רצועות תלולות בעיקר משום ש…'),
'flatter slings carry much larger tensions': ('des élingues plus plates subissent des tensions bien plus grandes', 'las eslingas más planas soportan tensiones mucho mayores', 'الحبال الأكثر انبساطًا تحمل شدودًا أكبر بكثير', 'le brache più piatte portano tensioni molto maggiori', 'רצועות שטוחות יותר נושאות מתיחויות גדולות בהרבה'),
'steep slings are lighter': ('les élingues inclinées sont plus légères', 'las eslingas empinadas son más ligeras', 'الحبال الحادّة أخف وزنًا', 'le brache ripide sono più leggere', 'רצועות תלולות קלות יותר'),
'the weight changes with angle': ('le poids change avec l’angle', 'el peso cambia con el ángulo', 'الوزن يتغير مع الزاوية', 'il peso cambia con l’angolo', 'המשקל משתנה עם הזווית'),
'flat slings cannot hold any load': ('les élingues plates ne peuvent porter aucune charge', 'las eslingas planas no pueden sostener ninguna carga', 'الحبال المنبسطة لا تحمل أي حمل', 'le brache piatte non reggono alcun carico', 'רצועות שטוחות אינן יכולות לשאת שום עומס'),
'T = W/(2 sin θ) grows quickly as θ gets small.': (
 'T = W/(2 sin θ) augmente vite quand θ devient petit.', 'T = W/(2 sin θ) crece rápido cuando θ se hace pequeño.', 'T = W/(2 sin θ) تكبر بسرعة عندما تصغر θ.', 'T = W/(2 sin θ) cresce in fretta quando θ diventa piccolo.', 'T = W/(2 sin θ) גדל מהר כש-θ קטנה.'),
'Equilibrium of a particle': ('Équilibre d’un point matériel', 'Equilibrio de una partícula', 'اتزان الجسيم', 'Equilibrio di un punto materiale', 'שיווי משקל של חלקיק'),
'2D equations': ('Équations en 2D', 'Ecuaciones en 2D', 'معادلات 2D', 'Equazioni in 2D', 'משוואות ב-2D'),
'3D equations': ('Équations en 3D', 'Ecuaciones en 3D', 'معادلات 3D', 'Equazioni in 3D', 'משוואות ב-3D'),
'Tension direction': ('Sens de la tension', 'Sentido de la tensión', 'اتجاه الشد', 'Verso della tensione', 'כיוון המתיחות'),
'Always pulling away from the body, along the cable': (
 'Toujours en tirant loin du corps, le long du câble', 'Siempre tirando hacia fuera del cuerpo, a lo largo del cable', 'يسحب دائمًا بعيدًا عن الجسم، على امتداد الكابل', 'Tira sempre lontano dal corpo, lungo il cavo', 'תמיד מושכת הרחק מהגוף, לאורך הכבל'),
'Smooth incline': ('Plan incliné lisse', 'Plano inclinado liso', 'المستوى المائل الأملس', 'Piano inclinato liscio', 'מישור משופע חלק'),
'N = W cos θ, along-slope force W sin θ': (
 'N = W cos θ, force le long de la pente W sin θ', 'N = W cos θ, fuerza a lo largo de la pendiente W sin θ', 'N = W cos θ، والقوة على امتداد المنحدر W sin θ', 'N = W cos θ, forza lungo il pendio W sin θ', 'N = W cos θ, הכוח לאורך המדרון W sin θ'),
'Symmetric two-cable lift': ('Levage symétrique à deux câbles', 'Izaje simétrico con dos cables', 'الرفع المتماثل بكابلين', 'Sollevamento simmetrico con due cavi', 'הרמה סימטרית בשני כבלים'),
'Ideal pulley: the tensions': ('Poulie idéale : les tensions', 'Polea ideal: las tensiones', 'البكرة المثالية: الشدود', 'Puleggia ideale: le tensioni', 'גלגלת אידאלית: המתיחויות'),
'Same tension on both sides; it only turns the rope': (
 'Même tension des deux côtés ; elle ne fait que dévier la corde', 'La misma tensión a ambos lados; solo desvía la cuerda', 'الشد نفسه على الجانبين؛ إنها تحرف الحبل فقط', 'Stessa tensione su entrambi i lati; devia solo la fune', 'אותה מתיחות בשני הצדדים; היא רק מסובבת את החבל'),
'Linear spring': ('Ressort linéaire', 'Resorte lineal', 'النابض الخطي', 'Molla lineare', 'קפיץ ליניארי'),
'Force polygon': ('Polygone des forces', 'Polígono de fuerzas', 'مضلع القوى', 'Poligono delle forze', 'מצולע כוחות'),
'Forces in equilibrium close tip to tail': (
 'Des forces en équilibre se referment bout à bout', 'Las fuerzas en equilibrio se cierran punta con cola', 'القوى المتزنة تنغلق من الرأس إلى الذيل', 'Le forze in equilibrio si chiudono punta-coda', 'כוחות בשיווי משקל נסגרים ראש לזנב'),
'Three-force rule': ('Règle des trois forces', 'Regla de las tres fuerzas', 'قاعدة القوى الثلاث', 'Regola delle tre forze', 'כלל שלושת הכוחות'),
'Three forces in equilibrium meet at one point (or are parallel)': (
 'Trois forces en équilibre concourent en un point (ou sont parallèles)', 'Tres fuerzas en equilibrio concurren en un punto (o son paralelas)', 'ثلاث قوى متزنة تلتقي في نقطة واحدة (أو تكون متوازية)', 'Tre forze in equilibrio concorrono in un punto (o sono parallele)', 'שלושה כוחות בשיווי משקל נפגשים בנקודה אחת (או מקבילים)'),
'Unit vector along a cable': ('Vecteur unitaire le long d’un câble', 'Vector unitario a lo largo de un cable', 'متجه الوحدة على امتداد كابل', 'Versore lungo un cavo', 'וקטור יחידה לאורך כבל'),
'Lami’s theorem': ('Théorème de Lami', 'Teorema de Lami', 'مبرهنة لامي', 'Teorema di Lami', 'משפט לאמי'),
'F₁/sin α = F₂/sin β = F₃/sin γ (opposite angles)': (
 'F₁/sin α = F₂/sin β = F₃/sin γ (angles opposés)', 'F₁/sin α = F₂/sin β = F₃/sin γ (ángulos opuestos)', 'F₁/sin α = F₂/sin β = F₃/sin γ (الزوايا المقابلة)', 'F₁/sin α = F₂/sin β = F₃/sin γ (angoli opposti)', 'F₁/sin α = F₂/sin β = F₃/sin γ (הזוויות שממול)'),
'Equilibrium and motion': ('Équilibre et mouvement', 'Equilibrio y movimiento', 'الاتزان والحركة', 'Equilibrio e moto', 'שיווי משקל ותנועה'),
'Zero acceleration: at rest or at constant velocity': (
 'Accélération nulle : au repos ou à vitesse constante', 'Aceleración cero: en reposo o a velocidad constante', 'تسارع صفري: ساكن أو بسرعة ثابتة', 'Accelerazione nulla: fermo o a velocità costante', 'תאוצה אפס: במנוחה או במהירות קבועה'),
'Unknown count': ('Nombre d’inconnues', 'Número de incógnitas', 'عدد المجاهيل', 'Numero di incognite', 'מספר הנעלמים'),
'2 equations in 2D and 3 in 3D for a particle': (
 '2 équations en 2D et 3 en 3D pour un point matériel', '2 ecuaciones en 2D y 3 en 3D para una partícula', 'معادلتان في 2D وثلاث في 3D للجسيم', '2 equazioni in 2D e 3 in 3D per un punto materiale', '2 משוואות ב-2D ו-3 ב-3D לחלקיק'),
'Balance forces on a cart and see the net force go to zero.': (
 'Équilibrez les forces sur un chariot et voyez la force nette s’annuler.', 'Equilibra las fuerzas sobre un carrito y mira cómo la fuerza neta llega a cero.', 'وازن القوى على عربة وشاهد القوة المحصلة تصل إلى الصفر.', 'Bilancia le forze su un carrello e guarda la forza netta andare a zero.', 'אזנו כוחות על עגלה וראו את הכוח השקול יורד לאפס.'),
'The free textbook chapter, with interactive examples.': (
 'Le chapitre du manuel gratuit, avec des exemples interactifs.', 'El capítulo del libro gratuito, con ejemplos interactivos.', 'فصل الكتاب المجاني، مع أمثلة تفاعلية.', 'Il capitolo del libro gratuito, con esempi interattivi.', 'הפרק בספר החינמי, עם דוגמאות אינטראקטיביות.'),
}
