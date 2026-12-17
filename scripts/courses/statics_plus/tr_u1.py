"""Statics translation pass (Dec 17 2026): Unit 1. English -> (fr, es, ar, it, he). Numbers are written as in
English; common.num() gives fr, es and it their decimal commas."""
TR = {
'Forces and Vectors in 2D and 3D': (
 'Forces et vecteurs en 2D et 3D', 'Fuerzas y vectores en 2D y 3D', 'القوى والمتجهات في 2D و3D', 'Forze e vettori in 2D e 3D', 'כוחות ווקטורים ב-2D וב-3D'),
'Breaking a vector into components: the step behind almost every statics problem.': (
 'Décomposer un vecteur en composantes : l’étape qui se cache derrière presque tous les problèmes de statique.',
 'Descomponer un vector en componentes: el paso que hay detrás de casi todo problema de estática.',
 'تحليل المتجه إلى مركّبات: الخطوة التي تقف وراء كل مسألة استاتيكا تقريبًا.',
 'Scomporre un vettore in componenti: il passo dietro quasi ogni problema di statica.',
 'פירוק וקטור לרכיבים: הצעד שמאחורי כמעט כל בעיה בסטטיקה.'),
'Sketch the forces from a common point, each with its size and the angle you are given, and mark the x and y (and z) axes.': (
 'Dessinez les forces depuis un point commun, chacune avec sa norme et l’angle donné, et indiquez les axes x et y (et z).',
 'Dibuja las fuerzas desde un punto común, cada una con su módulo y el ángulo dado, y marca los ejes x e y (y z).',
 'ارسم القوى من نقطة مشتركة، كلًّا بمقدارها والزاوية المعطاة، وحدّد المحورين x وy (وz).',
 'Disegna le forze da un punto comune, ognuna con il suo modulo e l’angolo dato, e indica gli assi x e y (e z).',
 'שרטטו את הכוחות מנקודה משותפת, כל אחד עם גודלו והזווית הנתונה, וסמנו את הצירים x ו-y ‏(ו-z).'),
'Resolve each force into components with signs: F_x = F cos θ and F_y = F sin θ when θ is measured from +x; in 3D use the unit vector along the line.': (
 'Décomposez chaque force en composantes avec leurs signes : F_x = F cos θ et F_y = F sin θ quand θ est mesuré depuis +x ; en 3D, utilisez le vecteur unitaire de la ligne d’action.',
 'Descompón cada fuerza en componentes con signo: F_x = F cos θ y F_y = F sin θ cuando θ se mide desde +x; en 3D usa el vector unitario a lo largo de la línea.',
 'حلّل كل قوة إلى مركّبات بإشاراتها: F_x = F cos θ وF_y = F sin θ عندما تُقاس θ من +x؛ وفي 3D استخدم متجه الوحدة على امتداد الخط.',
 'Scomponi ogni forza in componenti con il segno: F_x = F cos θ e F_y = F sin θ quando θ è misurato da +x; in 3D usa il versore lungo la retta.',
 'פרקו כל כוח לרכיבים עם סימנים: F_x = F cos θ ו-F_y = F sin θ כאשר θ נמדדת מ-+x; ב-3D השתמשו בווקטור היחידה לאורך הקו.'),
'Add the components: R_x = ΣF_x, R_y = ΣF_y (and R_z = ΣF_z).': (
 'Additionnez les composantes : R_x = ΣF_x, R_y = ΣF_y (et R_z = ΣF_z).',
 'Suma las componentes: R_x = ΣF_x, R_y = ΣF_y (y R_z = ΣF_z).',
 'اجمع المركّبات: R_x = ΣF_x وR_y = ΣF_y (وR_z = ΣF_z).',
 'Somma le componenti: R_x = ΣF_x, R_y = ΣF_y (e R_z = ΣF_z).',
 'חברו את הרכיבים: R_x = ΣF_x, ‏R_y = ΣF_y ‏(ו-R_z = ΣF_z).'),
'Rebuild the resultant: R = √(R_x² + R_y²) and θ = tan⁻¹(R_y/R_x), choosing the quadrant from the signs.': (
 'Reconstituez la résultante : R = √(R_x² + R_y²) et θ = tan⁻¹(R_y/R_x), en choisissant le quadrant d’après les signes.',
 'Reconstruye la resultante: R = √(R_x² + R_y²) y θ = tan⁻¹(R_y/R_x), eligiendo el cuadrante según los signos.',
 'أعد بناء المحصلة: R = √(R_x² + R_y²) وθ = tan⁻¹(R_y/R_x)، مع اختيار الربع من الإشارات.',
 'Ricostruisci la risultante: R = √(R_x² + R_y²) e θ = tan⁻¹(R_y/R_x), scegliendo il quadrante dai segni.',
 'הרכיבו מחדש את השקול: R = √(R_x² + R_y²) ו-θ = tan⁻¹(R_y/R_x), ובחרו את הרביע לפי הסימנים.'),
'Check with a rough sketch: the resultant should point roughly where the largest forces push, and no component can be bigger than its force.': (
 'Vérifiez avec un croquis rapide : la résultante doit pointer à peu près là où poussent les plus grandes forces, et aucune composante ne peut dépasser sa force.',
 'Comprueba con un esbozo: la resultante debe apuntar más o menos hacia donde empujan las fuerzas mayores, y ninguna componente puede ser mayor que su fuerza.',
 'تحقّق برسم تقريبي: يجب أن تشير المحصلة تقريبًا إلى حيث تدفع القوى الأكبر، ولا يمكن لأي مركّبة أن تكون أكبر من قوتها.',
 'Verifica con uno schizzo: la risultante deve puntare più o meno dove spingono le forze maggiori, e nessuna componente può superare la sua forza.',
 'בדקו בשרטוט גס: השקול צריך להצביע בערך לכיוון שבו דוחפים הכוחות הגדולים, ושום רכיב לא יכול להיות גדול מהכוח שלו.'),
'A 100 N force acts at 30° and an 80 N force at 120°, both measured from +x. Find the resultant.': (
 'Une force de 100 N agit à 30° et une force de 80 N à 120°, toutes deux mesurées depuis +x. Trouvez la résultante.',
 'Una fuerza de 100 N actúa a 30° y una de 80 N a 120°, ambas medidas desde +x. Halla la resultante.',
 'تؤثر قوة مقدارها 100 N بزاوية 30° وقوة مقدارها 80 N بزاوية 120°، وكلتاهما مقيسة من +x. أوجد المحصلة.',
 'Una forza di 100 N agisce a 30° e una di 80 N a 120°, entrambe misurate da +x. Trova la risultante.',
 'כוח של 100 N פועל בזווית 30° וכוח של 80 N בזווית 120°, שתיהן נמדדות מ-+x. מצאו את השקול.'),
'cos 120° is negative: that component points left.': (
 'cos 120° est négatif : cette composante pointe vers la gauche.',
 'cos 120° es negativo: esa componente apunta a la izquierda.',
 'cos 120° سالب: تلك المركّبة تشير إلى اليسار.',
 'cos 120° è negativo: quella componente punta a sinistra.',
 'cos 120° שלילי: הרכיב הזה מצביע שמאלה.'),
'R = √(46.60² + 119.28²) = 128.1 N at tan⁻¹(119.28/46.60) = 68.7°': (
 'R = √(46.60² + 119.28²) = 128.1 N à tan⁻¹(119.28/46.60) = 68.7°',
 'R = √(46.60² + 119.28²) = 128.1 N a tan⁻¹(119.28/46.60) = 68.7°',
 'R = √(46.60² + 119.28²) = 128.1 N بزاوية tan⁻¹(119.28/46.60) = 68.7°',
 'R = √(46.60² + 119.28²) = 128.1 N a tan⁻¹(119.28/46.60) = 68.7°',
 'R = √(46.60² + 119.28²) = 128.1 N בזווית tan⁻¹(119.28/46.60) = 68.7°'),
'128.1 N at 68.7° from +x (the two forces are at right angles, so R = √(100² + 80²) checks)': (
 '128.1 N à 68.7° de +x (les deux forces sont perpendiculaires, donc R = √(100² + 80²) le confirme)',
 '128.1 N a 68.7° de +x (las dos fuerzas son perpendiculares, así que R = √(100² + 80²) lo confirma)',
 '128.1 N بزاوية 68.7° من +x (القوتان متعامدتان، لذا تؤكد ذلك R = √(100² + 80²))',
 '128.1 N a 68.7° da +x (le due forze sono perpendicolari, quindi R = √(100² + 80²) lo conferma)',
 '128.1 N בזווית 68.7° מ-+x (שני הכוחות מאונכים, ולכן R = √(100² + 80²) מאשר זאת)'),
'The component along a unit vector is the dot product F·û.': (
 'La composante selon un vecteur unitaire est le produit scalaire F·û.',
 'La componente a lo largo de un vector unitario es el producto escalar F·û.',
 'المركّبة على امتداد متجه وحدة هي الضرب القياسي F·û.',
 'La componente lungo un versore è il prodotto scalare F·û.',
 'הרכיב לאורך וקטור יחידה הוא המכפלה הסקלרית F·û.'),
'Divide each component by the magnitude to get the direction cosines, then take cos⁻¹.': (
 'Divisez chaque composante par la norme pour obtenir les cosinus directeurs, puis prenez cos⁻¹.',
 'Divide cada componente entre el módulo para obtener los cosenos directores y luego aplica cos⁻¹.',
 'اقسم كل مركّبة على المقدار لتحصل على جيوب التمام الاتجاهية، ثم خذ cos⁻¹.',
 'Dividi ogni componente per il modulo per ottenere i coseni direttori, poi applica cos⁻¹.',
 'חלקו כל רכיב בגודל כדי לקבל את קוסינוסי הכיוון, ואז הפעילו cos⁻¹.'),
'Horizontal part F cos θ, vertical part F sin θ, with θ above the horizontal.': (
 'Partie horizontale F cos θ, partie verticale F sin θ, avec θ au-dessus de l’horizontale.',
 'Parte horizontal F cos θ, parte vertical F sin θ, con θ sobre la horizontal.',
 'الجزء الأفقي F cos θ، والجزء الرأسي F sin θ، حيث θ فوق الأفقي.',
 'Parte orizzontale F cos θ, parte verticale F sin θ, con θ sopra l’orizzontale.',
 'החלק האופקי F cos θ, החלק האנכי F sin θ, כאשר θ מעל האופק.'),
'A 200 N force acts 30° above +x. Its x-component is…': (
 'Une force de 200 N agit à 30° au-dessus de +x. Sa composante x vaut…',
 'Una fuerza de 200 N actúa 30° por encima de +x. Su componente x es…',
 'تؤثر قوة مقدارها 200 N بزاوية 30° فوق +x. مركّبتها x تساوي…',
 'Una forza di 200 N agisce 30° sopra +x. La sua componente x è…',
 'כוח של 200 N פועל 30° מעל +x. רכיב ה-x שלו הוא…'),
'…and its y-component is…': (
 '…et sa composante y vaut…', '…y su componente y es…', '…ومركّبتها y تساوي…', '…e la sua componente y è…', '…ורכיב ה-y שלו הוא…'),
'The magnitude of r = (2, 3, 6) m is…': (
 'La norme de r = (2, 3, 6) m vaut…', 'El módulo de r = (2, 3, 6) m es…', 'مقدار r = (2, 3, 6) m يساوي…', 'Il modulo di r = (2, 3, 6) m è…', 'הגודל של r = (2, 3, 6) m הוא…'),
'The unit vector along r = (2, 3, 6) m is…': (
 'Le vecteur unitaire selon r = (2, 3, 6) m est…', 'El vector unitario a lo largo de r = (2, 3, 6) m es…', 'متجه الوحدة على امتداد r = (2, 3, 6) m هو…', 'Il versore lungo r = (2, 3, 6) m è…', 'וקטור היחידה לאורך r = (2, 3, 6) m הוא…'),
'Divide each component by |r| = 7.': (
 'Divisez chaque composante par |r| = 7.', 'Divide cada componente entre |r| = 7.', 'اقسم كل مركّبة على |r| = 7.', 'Dividi ogni componente per |r| = 7.', 'חלקו כל רכיב ב-|r| = 7.'),
'A 700 N force acts along r = (2, 3, 6) m. As a vector it is…': (
 'Une force de 700 N agit selon r = (2, 3, 6) m. Sous forme vectorielle, elle vaut…',
 'Una fuerza de 700 N actúa a lo largo de r = (2, 3, 6) m. Como vector es…',
 'تؤثر قوة مقدارها 700 N على امتداد r = (2, 3, 6) m. في صورة متجه هي…',
 'Una forza di 700 N agisce lungo r = (2, 3, 6) m. Come vettore è…',
 'כוח של 700 N פועל לאורך r = (2, 3, 6) m. כווקטור הוא…'),
'A force is completely described by its size alone.': (
 'Une force est entièrement décrite par sa seule norme.', 'Una fuerza queda completamente descrita solo por su módulo.', 'تُوصف القوة وصفًا كاملًا بمقدارها وحده.', 'Una forza è descritta completamente dal solo modulo.', 'כוח מתואר במלואו על ידי גודלו בלבד.'),
'A force is a vector: it needs a size, a direction and a point (or line) of action.': (
 'Une force est un vecteur : il lui faut une norme, une direction et un point (ou une ligne) d’action.',
 'Una fuerza es un vector: necesita un módulo, una dirección y un punto (o línea) de acción.',
 'القوة متجه: تحتاج إلى مقدار واتجاه ونقطة (أو خط) تأثير.',
 'Una forza è un vettore: servono un modulo, una direzione e un punto (o una retta) di applicazione.',
 'כוח הוא וקטור: צריך גודל, כיוון ונקודת (או קו) פעולה.'),
'A 10 kg mass weighs about…': (
 'Une masse de 10 kg pèse environ…', 'Una masa de 10 kg pesa aproximadamente…', 'كتلة مقدارها 10 kg تزن تقريبًا…', 'Una massa di 10 kg pesa circa…', 'מסה של 10 kg שוקלת בערך…'),
'A force F = (−30, 40) N points into which quadrant?': (
 'Dans quel quadrant pointe la force F = (−30, 40) N ?', '¿Hacia qué cuadrante apunta la fuerza F = (−30, 40) N?', 'إلى أي ربع تشير القوة F = (−30, 40) N؟', 'In quale quadrante punta la forza F = (−30, 40) N?', 'לאיזה רביע מצביע הכוח F = (−30, 40) N?'),
'the second (x < 0, y > 0)': (
 'le deuxième (x < 0, y > 0)', 'el segundo (x < 0, y > 0)', 'الربع الثاني (x < 0، y > 0)', 'il secondo (x < 0, y > 0)', 'הרביע השני (x < 0, y > 0)'),
'the first': ('le premier', 'el primero', 'الربع الأول', 'il primo', 'הרביע הראשון'),
'the third': ('le troisième', 'el tercero', 'الربع الثالث', 'il terzo', 'הרביע השלישי'),
'the fourth': ('le quatrième', 'el cuarto', 'الربع الرابع', 'il quarto', 'הרביע הרביעי'),
'Negative x and positive y: up and to the left. Its angle from +x is 126.9°.': (
 'x négatif et y positif : vers le haut et vers la gauche. Son angle depuis +x est 126.9°.',
 'x negativa e y positiva: hacia arriba y a la izquierda. Su ángulo desde +x es 126.9°.',
 'x سالبة وy موجبة: إلى الأعلى واليسار. زاويتها من +x هي 126.9°.',
 'x negativa e y positiva: verso l’alto e a sinistra. Il suo angolo da +x è 126.9°.',
 'x שלילי ו-y חיובי: למעלה ושמאלה. הזווית שלו מ-+x היא 126.9°.'),
'The resultant of 6 kN along +x and 8 kN along +y has a size of…': (
 'La résultante de 6 kN selon +x et de 8 kN selon +y a pour norme…',
 'La resultante de 6 kN a lo largo de +x y 8 kN a lo largo de +y tiene un módulo de…',
 'محصلة 6 kN على امتداد +x و8 kN على امتداد +y مقدارها…',
 'La risultante di 6 kN lungo +x e 8 kN lungo +y ha modulo…',
 'השקול של 6 kN לאורך +x ו-8 kN לאורך +y גודלו…'),
'The dot product of two vectors is a vector.': (
 'Le produit scalaire de deux vecteurs est un vecteur.', 'El producto escalar de dos vectores es un vector.', 'الضرب القياسي لمتجهين متجه.', 'Il prodotto scalare di due vettori è un vettore.', 'המכפלה הסקלרית של שני וקטורים היא וקטור.'),
'It is a scalar: A·B = |A||B| cos θ.': (
 'C’est un scalaire : A·B = |A||B| cos θ.', 'Es un escalar: A·B = |A||B| cos θ.', 'إنه كمية قياسية: A·B = |A||B| cos θ.', 'È uno scalare: A·B = |A||B| cos θ.', 'זו סקלר: A·B = |A||B| cos θ.'),
'A force makes direction angles α = 60° and β = 60° with x and y, and points upward. Its angle γ with z is…': (
 'Une force fait des angles directeurs α = 60° et β = 60° avec x et y, et pointe vers le haut. Son angle γ avec z vaut…',
 'Una fuerza forma ángulos directores α = 60° y β = 60° con x e y, y apunta hacia arriba. Su ángulo γ con z es…',
 'تصنع قوة زاويتي اتجاه α = 60° وβ = 60° مع x وy، وتشير إلى الأعلى. زاويتها γ مع z هي…',
 'Una forza forma angoli direttori α = 60° e β = 60° con x e y, e punta verso l’alto. Il suo angolo γ con z è…',
 'כוח יוצר זוויות כיוון α = 60° ו-β = 60° עם x ו-y, ומצביע כלפי מעלה. הזווית γ שלו עם z היא…'),
'Adding vectors graphically (tip to tail) and by components…': (
 'Additionner des vecteurs graphiquement (bout à bout) et par composantes…', 'Sumar vectores gráficamente (punta con cola) y por componentes…', 'جمع المتجهات بيانيًا (الرأس إلى الذيل) وبالمركّبات…', 'Sommare i vettori graficamente (punta-coda) e per componenti…', 'חיבור וקטורים גרפית (ראש לזנב) ולפי רכיבים…'),
'gives the same resultant': ('donne la même résultante', 'da la misma resultante', 'يعطي المحصلة نفسها', 'dà la stessa risultante', 'נותן את אותו שקול'),
'gives different answers': ('donne des réponses différentes', 'da respuestas distintas', 'يعطي إجابات مختلفة', 'dà risposte diverse', 'נותן תשובות שונות'),
'works only in 2D': ('ne marche qu’en 2D', 'solo funciona en 2D', 'لا يصلح إلا في 2D', 'funziona solo in 2D', 'עובד רק ב-2D'),
'works only for perpendicular vectors': ('ne marche que pour des vecteurs perpendiculaires', 'solo funciona con vectores perpendiculares', 'لا يصلح إلا للمتجهات المتعامدة', 'funziona solo per vettori perpendicolari', 'עובד רק לווקטורים מאונכים'),
'Both are vector addition; components are just easier to compute with.': (
 'Les deux sont une addition vectorielle ; les composantes sont simplement plus faciles à calculer.',
 'Ambos son suma vectorial; las componentes solo son más fáciles de calcular.',
 'كلاهما جمع متجهات؛ لكن الحساب بالمركّبات أسهل فحسب.',
 'Entrambi sono somme vettoriali; con le componenti è solo più facile calcolare.',
 'שניהם חיבור וקטורים; עם רכיבים פשוט קל יותר לחשב.'),
'The cross product A × B is…': ('Le produit vectoriel A × B est…', 'El producto vectorial A × B es…', 'الضرب الاتجاهي A × B يكون…', 'Il prodotto vettoriale A × B è…', 'המכפלה הווקטורית A × B היא…'),
'perpendicular to both A and B': ('perpendiculaire à A et à B', 'perpendicular a A y a B', 'عموديًا على كلٍّ من A وB', 'perpendicolare sia ad A sia a B', 'מאונכת גם ל-A וגם ל-B'),
'parallel to A': ('parallèle à A', 'paralelo a A', 'موازيًا لـ A', 'parallelo ad A', 'מקבילה ל-A'),
'a scalar': ('un scalaire', 'un escalar', 'كمية قياسية', 'uno scalare', 'סקלר'),
'zero for perpendicular vectors': ('nul pour des vecteurs perpendiculaires', 'cero para vectores perpendiculares', 'صفرًا للمتجهات المتعامدة', 'nullo per vettori perpendicolari', 'אפס לווקטורים מאונכים'),
'Its direction follows the right-hand rule; its size is |A||B| sin θ.': (
 'Sa direction suit la règle de la main droite ; sa norme vaut |A||B| sin θ.',
 'Su dirección sigue la regla de la mano derecha; su módulo es |A||B| sin θ.',
 'يتبع اتجاهه قاعدة اليد اليمنى؛ ومقداره |A||B| sin θ.',
 'La sua direzione segue la regola della mano destra; il suo modulo è |A||B| sin θ.',
 'כיוונה לפי כלל יד ימין; גודלה |A||B| sin θ.'),
'The SI unit kN means 1,000 newtons.': (
 'L’unité SI kN signifie 1,000 newtons.', 'La unidad SI kN significa 1,000 newtons.', 'وحدة النظام الدولي kN تعني 1,000 نيوتن.', 'L’unità SI kN significa 1,000 newton.', 'יחידת ה-SI ‏kN פירושה 1,000 ניוטון.'),
'k stands for kilo, a factor of 10³.': (
 'k signifie kilo, un facteur 10³.', 'k significa kilo, un factor de 10³.', 'k تعني كيلو، أي معامل 10³.', 'k sta per kilo, un fattore 10³.', 'k מציין קילו, פקטור של 10³.'),
'The component of F = (100, 200, −50) N along the z-axis is…': (
 'La composante de F = (100, 200, −50) N selon l’axe z vaut…', 'La componente de F = (100, 200, −50) N a lo largo del eje z es…', 'مركّبة F = (100, 200, −50) N على امتداد المحور z تساوي…', 'La componente di F = (100, 200, −50) N lungo l’asse z è…', 'הרכיב של F = (100, 200, −50) N לאורך ציר z הוא…'),
'Scalar vs vector': ('Scalaire ou vecteur', 'Escalar frente a vector', 'الكمية القياسية مقابل المتجه', 'Scalare o vettore', 'סקלר מול וקטור'),
'A scalar has size only; a vector has size and direction': (
 'Un scalaire n’a qu’une grandeur ; un vecteur a une norme et une direction', 'Un escalar solo tiene magnitud; un vector tiene módulo y dirección', 'الكمية القياسية لها مقدار فقط؛ أما المتجه فله مقدار واتجاه', 'Uno scalare ha solo un valore; un vettore ha modulo e direzione', 'לסקלר יש גודל בלבד; לווקטור יש גודל וכיוון'),
'Components from an angle': ('Composantes à partir d’un angle', 'Componentes a partir de un ángulo', 'المركّبات من زاوية', 'Componenti da un angolo', 'רכיבים מזווית'),
'Magnitude in 3D': ('Norme en 3D', 'Módulo en 3D', 'المقدار في 3D', 'Modulo in 3D', 'גודל ב-3D'),
'Direction angle in 2D': ('Angle de direction en 2D', 'Ángulo de dirección en 2D', 'زاوية الاتجاه في 2D', 'Angolo di direzione in 2D', 'זווית כיוון ב-2D'),
'θ = tan⁻¹(F_y/F_x), quadrant from the signs': (
 'θ = tan⁻¹(F_y/F_x), quadrant d’après les signes', 'θ = tan⁻¹(F_y/F_x), cuadrante según los signos', 'θ = tan⁻¹(F_y/F_x)، والربع من الإشارات', 'θ = tan⁻¹(F_y/F_x), quadrante dai segni', 'θ = tan⁻¹(F_y/F_x), הרביע לפי הסימנים'),
'Direction cosines': ('Cosinus directeurs', 'Cosenos directores', 'جيوب التمام الاتجاهية', 'Coseni direttori', 'קוסינוסי כיוון'),
'Direction-cosine identity': ('Identité des cosinus directeurs', 'Identidad de los cosenos directores', 'متطابقة جيوب التمام الاتجاهية', 'Identità dei coseni direttori', 'זהות קוסינוסי הכיוון'),
'Position vector from A to B': ('Vecteur position de A à B', 'Vector de posición de A a B', 'متجه الموضع من A إلى B', 'Vettore posizione da A a B', 'וקטור מקום מ-A ל-B'),
'Force along a line AB': ('Force selon une droite AB', 'Fuerza a lo largo de una recta AB', 'قوة على امتداد خط AB', 'Forza lungo una retta AB', 'כוח לאורך קו AB'),
'Angle between vectors': ('Angle entre vecteurs', 'Ángulo entre vectores', 'الزاوية بين متجهين', 'Angolo tra vettori', 'הזווית בין וקטורים'),
'Projection on a line': ('Projection sur une droite', 'Proyección sobre una recta', 'الإسقاط على خط', 'Proiezione su una retta', 'היטל על קו'),
'The scalar component F·û': ('La composante scalaire F·û', 'La componente escalar F·û', 'المركّبة القياسية F·û', 'La componente scalare F·û', 'הרכיב הסקלרי F·û'),
'Cross product size': ('Norme du produit vectoriel', 'Módulo del producto vectorial', 'مقدار الضرب الاتجاهي', 'Modulo del prodotto vettoriale', 'גודל המכפלה הווקטורית'),
'Resultant': ('Résultante', 'Resultante', 'المحصلة', 'Risultante', 'שקול'),
'The single force equal to the sum of all the forces': (
 'La force unique égale à la somme de toutes les forces', 'La fuerza única igual a la suma de todas las fuerzas', 'القوة الواحدة المساوية لمجموع كل القوى', 'L’unica forza uguale alla somma di tutte le forze', 'הכוח היחיד השווה לסכום כל הכוחות'),
'Tip-to-tail rule': ('Règle bout à bout', 'Regla de punta con cola', 'قاعدة الرأس إلى الذيل', 'Regola punta-coda', 'כלל ראש לזנב'),
'Place each vector’s tail at the last one’s tip; the resultant runs from start to finish': (
 'Placez l’origine de chaque vecteur à l’extrémité du précédent ; la résultante va du début à la fin',
 'Coloca la cola de cada vector en la punta del anterior; la resultante va del inicio al final',
 'ضع ذيل كل متجه عند رأس المتجه السابق؛ وتمتد المحصلة من البداية إلى النهاية',
 'Metti la coda di ogni vettore sulla punta del precedente; la risultante va dall’inizio alla fine',
 'שימו את הזנב של כל וקטור בראש הקודם; השקול נמתח מההתחלה עד הסוף'),
'kN and MN': ('kN et MN', 'kN y MN', 'kN وMN', 'kN e MN', 'kN ו-MN'),
'Drag vectors, see their components and the resultant update.': (
 'Faites glisser des vecteurs et voyez leurs composantes et la résultante se mettre à jour.',
 'Arrastra vectores y mira cómo se actualizan sus componentes y la resultante.',
 'اسحب المتجهات وشاهد مركّباتها والمحصلة تتحدّث.',
 'Trascina i vettori e guarda aggiornarsi le componenti e la risultante.',
 'גררו וקטורים וראו את הרכיבים ואת השקול מתעדכנים.'),
'The free textbook chapter, with interactive diagrams.': (
 'Le chapitre du manuel gratuit, avec des schémas interactifs.', 'El capítulo del libro gratuito, con diagramas interactivos.', 'فصل الكتاب المجاني، مع رسوم تفاعلية.', 'Il capitolo del libro gratuito, con diagrammi interattivi.', 'הפרק בספר החינמי, עם תרשימים אינטראקטיביים.'),
}
