"""Physics II translation pass (Dec 16 2026): Unit 1. English -> (fr, es, ar, it, he). Numbers are written as in
English; common.num() gives fr, es and it their decimal commas."""
TR = {
'Charge, Coulomb’s Law and Electric Fields': (
 'Charge, loi de Coulomb et champs électriques', 'Carga, ley de Coulomb y campos eléctricos', 'الشحنة وقانون كولوم والمجالات الكهربائية',
 'Carica, legge di Coulomb e campi elettrici', 'מטען, חוק קולון ושדות חשמליים'),
'Charge and Coulomb’s law: why like charges repel, and how the forces from many charges add.': (
 'La charge et la loi de Coulomb : pourquoi les charges de même signe se repoussent, et comment s’additionnent les forces de plusieurs charges.',
 'La carga y la ley de Coulomb: por qué las cargas del mismo signo se repelen y cómo se suman las fuerzas de muchas cargas.',
 'الشحنة وقانون كولوم: لماذا تتنافر الشحنات المتشابهة، وكيف تُجمع القوى الناتجة عن شحنات كثيرة.',
 'La carica e la legge di Coulomb: perché cariche dello stesso segno si respingono e come si sommano le forze di molte cariche.',
 'מטען וחוק קולון: מדוע מטענים זהים דוחים זה את זה, וכיצד מחברים את הכוחות של מטענים רבים.'),
'The electric field: field lines, the field of a dipole and the dipole moment.': (
 'Le champ électrique : les lignes de champ, le champ d’un dipôle et le moment dipolaire.',
 'El campo eléctrico: las líneas de campo, el campo de un dipolo y el momento dipolar.',
 'المجال الكهربائي: خطوط المجال، ومجال ثنائي القطب، وعزم ثنائي القطب.',
 'Il campo elettrico: le linee di campo, il campo di un dipolo e il momento di dipolo.',
 'השדה החשמלי: קווי שדה, השדה של דיפול ומומנט הדיפול.'),
'Sketch the charges and the point where you want the force or the field, and mark the sign of every charge.': (
 'Dessinez les charges et le point où vous cherchez la force ou le champ, et indiquez le signe de chaque charge.',
 'Dibuja las cargas y el punto donde buscas la fuerza o el campo, y marca el signo de cada carga.',
 'ارسم الشحنات والنقطة التي تريد عندها القوة أو المجال، وحدّد إشارة كل شحنة.',
 'Disegna le cariche e il punto in cui cerchi la forza o il campo, e indica il segno di ogni carica.',
 'שרטטו את המטענים ואת הנקודה שבה מבוקשים הכוח או השדה, וסמנו את הסימן של כל מטען.'),
'Convert to SI units first: 1 µC = 10⁻⁶ C, 1 nC = 10⁻⁹ C, 1 cm = 0.01 m.': (
 'Convertissez d’abord en unités SI : 1 µC = 10⁻⁶ C, 1 nC = 10⁻⁹ C, 1 cm = 0.01 m.',
 'Convierte primero a unidades del SI: 1 µC = 10⁻⁶ C, 1 nC = 10⁻⁹ C, 1 cm = 0.01 m.',
 'حوّل أولًا إلى وحدات النظام الدولي: 1 µC = 10⁻⁶ C، و1 nC = 10⁻⁹ C، و1 cm = 0.01 m.',
 'Converti prima in unità SI: 1 µC = 10⁻⁶ C, 1 nC = 10⁻⁹ C, 1 cm = 0.01 m.',
 'המירו קודם ליחידות SI: ‏1 µC = 10⁻⁶ C, ‏1 nC = 10⁻⁹ C, ‏1 cm = 0.01 m.'),
'For each charge, find the size kq/r² (or k|q₁q₂|/r² for a force) and draw its direction: away from a positive charge, toward a negative one.': (
 'Pour chaque charge, trouvez la norme kq/r² (ou k|q₁q₂|/r² pour une force) et dessinez sa direction : en s’éloignant d’une charge positive, vers une charge négative.',
 'Para cada carga, halla el módulo kq/r² (o k|q₁q₂|/r² para una fuerza) y dibuja su sentido: alejándose de una carga positiva, hacia una negativa.',
 'لكل شحنة، أوجد المقدار kq/r² (أو k|q₁q₂|/r² للقوة) وارسم اتجاهه: مبتعدًا عن الشحنة الموجبة ونحو الشحنة السالبة.',
 'Per ogni carica, trova il modulo kq/r² (o k|q₁q₂|/r² per una forza) e disegna il verso: lontano da una carica positiva, verso una negativa.',
 'לכל מטען, מצאו את הגודל kq/r² ‏(או k|q₁q₂|/r² לכוח) ושרטטו את הכיוון: הרחק ממטען חיובי, ואל מטען שלילי.'),
'Split every vector into x and y components and add the components. This is superposition.': (
 'Décomposez chaque vecteur en composantes x et y et additionnez les composantes. C’est la superposition.',
 'Descompón cada vector en componentes x e y y suma las componentes. Esto es la superposición.',
 'حلّل كل متجه إلى مركبتين x وy واجمع المركبات. هذا هو مبدأ التراكب.',
 'Scomponi ogni vettore nelle componenti x e y e somma le componenti. Questa è la sovrapposizione.',
 'פרקו כל וקטור לרכיבי x ו־y וחברו את הרכיבים. זו הסופרפוזיציה.'),
'Check the units (N or N/C) and the limit: far from a group of charges, the field looks like that of one charge equal to their sum (if that sum is not zero).': (
 'Vérifiez les unités (N ou N/C) et la limite : loin d’un groupe de charges, le champ ressemble à celui d’une seule charge égale à leur somme (si cette somme n’est pas nulle).',
 'Comprueba las unidades (N o N/C) y el límite: lejos de un grupo de cargas, el campo se parece al de una sola carga igual a su suma (si esa suma no es cero).',
 'تحقّق من الوحدات (N أو N/C) ومن الحالة الحدّية: بعيدًا عن مجموعة شحنات، يشبه المجال مجال شحنة واحدة تساوي مجموعها (إذا لم يكن هذا المجموع صفرًا).',
 'Controlla le unità (N o N/C) e il limite: lontano da un gruppo di cariche, il campo somiglia a quello di una sola carica pari alla loro somma (se quella somma non è zero).',
 'בדקו את היחידות (N או N/C) ואת הגבול: רחוק מקבוצת מטענים, השדה נראה כמו שדה של מטען יחיד השווה לסכומם (אם הסכום אינו אפס).'),
'Charges of +2.0 nC sit at x = 0 and at x = 0.40 m on the x-axis. Find the electric field at x = 0.10 m.': (
 'Des charges de +2.0 nC sont placées en x = 0 et en x = 0.40 m sur l’axe des x. Trouvez le champ électrique en x = 0.10 m.',
 'Hay cargas de +2.0 nC en x = 0 y en x = 0.40 m sobre el eje x. Halla el campo eléctrico en x = 0.10 m.',
 'توجد شحنتان مقدار كل منهما +2.0 nC عند x = 0 وعند x = 0.40 m على المحور x. أوجد المجال الكهربائي عند x = 0.10 m.',
 'Due cariche di +2.0 nC si trovano in x = 0 e in x = 0.40 m sull’asse x. Trova il campo elettrico in x = 0.10 m.',
 'מטענים של ‎+2.0 nC נמצאים ב־x = 0 וב־x = 0.40 m על ציר x. מצאו את השדה החשמלי ב־x = 0.10 m.'),
'q₁ = q₂ = 2.0 × 10⁻⁹ C; the point is 0.10 m from q₁ and 0.30 m from q₂': (
 'q₁ = q₂ = 2.0 × 10⁻⁹ C ; le point est à 0.10 m de q₁ et à 0.30 m de q₂',
 'q₁ = q₂ = 2.0 × 10⁻⁹ C; el punto está a 0.10 m de q₁ y a 0.30 m de q₂',
 'q₁ = q₂ = 2.0 × 10⁻⁹ C؛ تبعد النقطة 0.10 m عن q₁ و0.30 m عن q₂',
 'q₁ = q₂ = 2.0 × 10⁻⁹ C; il punto è a 0.10 m da q₁ e a 0.30 m da q₂',
 'q₁ = q₂ = 2.0 × 10⁻⁹ C; הנקודה נמצאת 0.10 m מ־q₁ ו־0.30 m מ־q₂'),
'E = kq/r² from each charge, pointing away from it': (
 'E = kq/r² pour chaque charge, en s’éloignant d’elle', 'E = kq/r² de cada carga, alejándose de ella', 'E = kq/r² من كل شحنة، متجهًا بعيدًا عنها',
 'E = kq/r² da ogni carica, diretto lontano da essa', 'E = kq/r² מכל מטען, מכוון הרחק ממנו'),
'Both fields point away from their own charge, so at x = 0.10 m they point in opposite directions: subtract them.': (
 'Les deux champs s’éloignent de leur propre charge : en x = 0.10 m, ils sont donc de sens opposés. Soustrayez-les.',
 'Ambos campos se alejan de su propia carga, así que en x = 0.10 m apuntan en sentidos opuestos: réstalos.',
 'يتجه كل من المجالين بعيدًا عن شحنته، لذا يكونان عند x = 0.10 m في اتجاهين متعاكسين: اطرحهما.',
 'Entrambi i campi sono diretti lontano dalla propria carica, quindi in x = 0.10 m hanno versi opposti: sottraili.',
 'כל אחד מהשדות מכוון הרחק מהמטען שלו, ולכן ב־x = 0.10 m הם בכיוונים מנוגדים: חסרו אותם.'),
'E₁ = (8.99 × 10⁹)(2.0 × 10⁻⁹)/0.10² = 1.80 × 10³ N/C, toward +x': (
 'E₁ = (8.99 × 10⁹)(2.0 × 10⁻⁹)/0.10² = 1.80 × 10³ N/C, vers +x', 'E₁ = (8.99 × 10⁹)(2.0 × 10⁻⁹)/0.10² = 1.80 × 10³ N/C, hacia +x',
 'E₁ = (8.99 × 10⁹)(2.0 × 10⁻⁹)/0.10² = 1.80 × 10³ N/C، نحو +x', 'E₁ = (8.99 × 10⁹)(2.0 × 10⁻⁹)/0.10² = 1.80 × 10³ N/C, verso +x',
 'E₁ = (8.99 × 10⁹)(2.0 × 10⁻⁹)/0.10² = 1.80 × 10³ N/C, לכיוון ‎+x'),
'E₂ = (8.99 × 10⁹)(2.0 × 10⁻⁹)/0.30² = 2.00 × 10² N/C, toward −x': (
 'E₂ = (8.99 × 10⁹)(2.0 × 10⁻⁹)/0.30² = 2.00 × 10² N/C, vers −x', 'E₂ = (8.99 × 10⁹)(2.0 × 10⁻⁹)/0.30² = 2.00 × 10² N/C, hacia −x',
 'E₂ = (8.99 × 10⁹)(2.0 × 10⁻⁹)/0.30² = 2.00 × 10² N/C، نحو −x', 'E₂ = (8.99 × 10⁹)(2.0 × 10⁻⁹)/0.30² = 2.00 × 10² N/C, verso −x',
 'E₂ = (8.99 × 10⁹)(2.0 × 10⁻⁹)/0.30² = 2.00 × 10² N/C, לכיוון ‎−x'),
'1.60 × 10³ N/C, in the +x direction': (
 '1.60 × 10³ N/C, dans le sens +x', '1.60 × 10³ N/C, en el sentido +x', '1.60 × 10³ N/C، في الاتجاه +x', '1.60 × 10³ N/C, nel verso +x',
 '1.60 × 10³ N/C, בכיוון ‎+x'),
'Use F = ke²/r² with e = 1.602 × 10⁻¹⁹ C. Square e and r before you divide.': (
 'Utilisez F = ke²/r² avec e = 1.602 × 10⁻¹⁹ C. Élevez e et r au carré avant de diviser.',
 'Usa F = ke²/r² con e = 1.602 × 10⁻¹⁹ C. Eleva e y r al cuadrado antes de dividir.',
 'استخدم F = ke²/r² مع e = 1.602 × 10⁻¹⁹ C. ربّع e وr قبل القسمة.',
 'Usa F = ke²/r² con e = 1.602 × 10⁻¹⁹ C. Eleva al quadrato e e r prima di dividere.',
 'השתמשו ב־F = ke²/r² עם e = 1.602 × 10⁻¹⁹ C. העלו את e ואת r בריבוע לפני החילוק.'),
'Divide ke² by Gmₚ²: the r² cancels. Use G = 6.674 × 10⁻¹¹ N·m²/kg² and mₚ = 1.673 × 10⁻²⁷ kg.': (
 'Divisez ke² par Gmₚ² : r² se simplifie. Utilisez G = 6.674 × 10⁻¹¹ N·m²/kg² et mₚ = 1.673 × 10⁻²⁷ kg.',
 'Divide ke² entre Gmₚ²: r² se cancela. Usa G = 6.674 × 10⁻¹¹ N·m²/kg² y mₚ = 1.673 × 10⁻²⁷ kg.',
 'اقسم ke² على Gmₚ²: يُختصر r². استخدم G = 6.674 × 10⁻¹¹ N·m²/kg² وmₚ = 1.673 × 10⁻²⁷ kg.',
 'Dividi ke² per Gmₚ²: r² si semplifica. Usa G = 6.674 × 10⁻¹¹ N·m²/kg² e mₚ = 1.673 × 10⁻²⁷ kg.',
 'חלקו את ke² ב־Gmₚ²: ה־r² מצטמצם. השתמשו ב־G = 6.674 × 10⁻¹¹ N·m²/kg² וב־mₚ = 1.673 × 10⁻²⁷ kg.'),
'F = eE, then a = F/mₑ with mₑ = 9.11 × 10⁻³¹ kg. The electron is negative, so the force points opposite to E.': (
 'F = eE, puis a = F/mₑ avec mₑ = 9.11 × 10⁻³¹ kg. L’électron est négatif : la force est donc opposée à E.',
 'F = eE, y luego a = F/mₑ con mₑ = 9.11 × 10⁻³¹ kg. El electrón es negativo, así que la fuerza apunta en sentido opuesto a E.',
 'F = eE، ثم a = F/mₑ مع mₑ = 9.11 × 10⁻³¹ kg. الإلكترون سالب، لذا تتجه القوة عكس E.',
 'F = eE, poi a = F/mₑ con mₑ = 9.11 × 10⁻³¹ kg. L’elettrone è negativo, quindi la forza ha verso opposto a E.',
 'F = eE, ואחר כך a = F/mₑ עם mₑ = 9.11 × 10⁻³¹ kg. האלקטרון שלילי, ולכן הכוח מכוון נגד E.'),
'Call the point’s distance from +q x. Set the two field sizes equal, kq/x² = k(4q)/(d − x)², and take square roots.': (
 'Appelez x la distance du point à +q. Égalez les deux normes de champ, kq/x² = k(4q)/(d − x)², et prenez les racines carrées.',
 'Llama x a la distancia del punto a +q. Iguala los dos módulos de campo, kq/x² = k(4q)/(d − x)², y saca raíces cuadradas.',
 'سمِّ بُعد النقطة عن +q بالرمز x. ساوِ بين مقداري المجالين، kq/x² = k(4q)/(d − x)²، ثم خذ الجذر التربيعي.',
 'Chiama x la distanza del punto da +q. Uguaglia i due moduli del campo, kq/x² = k(4q)/(d − x)², ed estrai le radici quadrate.',
 'סמנו ב־x את מרחק הנקודה מ־‎+q. השוו את גודלי שני השדות, kq/x² = k(4q)/(d − x)², והוציאו שורש ריבועי.'),
'F ∝ 1/r², so doubling r gives ¼ of the force.': (
 'F ∝ 1/r² : doubler r donne ¼ de la force.', 'F ∝ 1/r², así que duplicar r da ¼ de la fuerza.', 'F ∝ 1/r²، لذا فمضاعفة r تعطي ¼ القوة.',
 'F ∝ 1/r², quindi raddoppiare r dà ¼ della forza.', 'F ∝ 1/r², ולכן הכפלת r נותנת ¼ מהכוח.'),
'Two 1.0 µC charges are 1.0 m apart. The force between them is…': (
 'Deux charges de 1.0 µC sont à 1.0 m l’une de l’autre. La force entre elles vaut…', 'Dos cargas de 1.0 µC están a 1.0 m. La fuerza entre ellas es…',
 'شحنتان مقدار كل منهما 1.0 µC تبعدان 1.0 m. القوة بينهما…', 'Due cariche di 1.0 µC distano 1.0 m. La forza tra loro è…',
 'שני מטענים של 1.0 µC נמצאים במרחק 1.0 m זה מזה. הכוח ביניהם הוא…'),
'Both charges are tripled and the distance stays the same. The force changes by…': (
 'Les deux charges sont triplées et la distance ne change pas. La force est multipliée par…',
 'Se triplican ambas cargas y la distancia no cambia. La fuerza cambia en un factor…',
 'ضُوعفت كلتا الشحنتين ثلاث مرات وبقيت المسافة نفسها. تتغير القوة بمعامل…',
 'Entrambe le cariche vengono triplicate e la distanza resta la stessa. La forza cambia di un fattore…',
 'שני המטענים גדלו פי שלושה והמרחק לא השתנה. הכוח משתנה פי…'),
'F ∝ q₁q₂, and 3 × 3 = 9.': (
 'F ∝ q₁q₂, et 3 × 3 = 9.', 'F ∝ q₁q₂, y 3 × 3 = 9.', 'F ∝ q₁q₂، و3 × 3 = 9.', 'F ∝ q₁q₂, e 3 × 3 = 9.', 'F ∝ q₁q₂, ו־3 × 3 = 9.'),
'The field 2.0 m from a 4.0 µC point charge is…': (
 'Le champ à 2.0 m d’une charge ponctuelle de 4.0 µC vaut…', 'El campo a 2.0 m de una carga puntual de 4.0 µC es…',
 'المجال على بعد 2.0 m من شحنة نقطية مقدارها 4.0 µC…', 'Il campo a 2.0 m da una carica puntiforme di 4.0 µC è…',
 'השדה במרחק 2.0 m ממטען נקודתי של 4.0 µC הוא…'),
'A 3.0 nC charge sits where E = 500 N/C. The force on it is…': (
 'Une charge de 3.0 nC se trouve là où E = 500 N/C. La force sur elle vaut…', 'Una carga de 3.0 nC está donde E = 500 N/C. La fuerza sobre ella es…',
 'شحنة مقدارها 3.0 nC موضوعة حيث E = 500 N/C. القوة المؤثرة فيها…', 'Una carica di 3.0 nC si trova dove E = 500 N/C. La forza su di essa è…',
 'מטען של 3.0 nC נמצא במקום שבו E = 500 N/C. הכוח הפועל עליו הוא…'),
'A proton is released in a field of 1.0 × 10⁴ N/C. Its acceleration is about…': (
 'Un proton est lâché dans un champ de 1.0 × 10⁴ N/C. Son accélération vaut environ…', 'Se suelta un protón en un campo de 1.0 × 10⁴ N/C. Su aceleración es aproximadamente…',
 'يُترك بروتون في مجال مقداره 1.0 × 10⁴ N/C. تسارعه تقريبًا…', 'Un protone viene lasciato libero in un campo di 1.0 × 10⁴ N/C. La sua accelerazione è circa…',
 'פרוטון משוחרר בשדה של 1.0 × 10⁴ N/C. התאוצה שלו היא בערך…'),
'a = eE/mₚ = (1.602 × 10⁻¹⁹)(1.0 × 10⁴)/(1.673 × 10⁻²⁷) ≈ 9.6 × 10¹¹ m/s². (1.8 × 10¹⁵ m/s² is what an electron would get.)': (
 'a = eE/mₚ = (1.602 × 10⁻¹⁹)(1.0 × 10⁴)/(1.673 × 10⁻²⁷) ≈ 9.6 × 10¹¹ m/s². (1.8 × 10¹⁵ m/s² serait l’accélération d’un électron.)',
 'a = eE/mₚ = (1.602 × 10⁻¹⁹)(1.0 × 10⁴)/(1.673 × 10⁻²⁷) ≈ 9.6 × 10¹¹ m/s². (1.8 × 10¹⁵ m/s² es lo que obtendría un electrón.)',
 'a = eE/mₚ = (1.602 × 10⁻¹⁹)(1.0 × 10⁴)/(1.673 × 10⁻²⁷) ≈ 9.6 × 10¹¹ m/s². (أما 1.8 × 10¹⁵ m/s² فهو تسارع الإلكترون.)',
 'a = eE/mₚ = (1.602 × 10⁻¹⁹)(1.0 × 10⁴)/(1.673 × 10⁻²⁷) ≈ 9.6 × 10¹¹ m/s². (1.8 × 10¹⁵ m/s² è ciò che otterrebbe un elettrone.)',
 'a = eE/mₚ = (1.602 × 10⁻¹⁹)(1.0 × 10⁴)/(1.673 × 10⁻²⁷) ≈ 9.6 × 10¹¹ m/s². ‏(1.8 × 10¹⁵ m/s² היא התאוצה שאלקטרון היה מקבל.)'),
'Electric field lines can cross each other.': (
 'Des lignes de champ électrique peuvent se croiser.', 'Las líneas de campo eléctrico pueden cruzarse.', 'يمكن أن تتقاطع خطوط المجال الكهربائي.',
 'Le linee di campo elettrico possono incrociarsi.', 'קווי שדה חשמלי יכולים לחצות זה את זה.'),
'At a crossing the field would point two ways at once, which cannot happen.': (
 'À un croisement, le champ aurait deux directions à la fois, ce qui est impossible.', 'En un cruce el campo apuntaría en dos direcciones a la vez, lo que no puede ocurrir.',
 'عند التقاطع سيكون للمجال اتجاهان في آن واحد، وهذا مستحيل.', 'In un incrocio il campo avrebbe due direzioni insieme, cosa impossibile.',
 'בנקודת חיתוך השדה היה מכוון לשני כיוונים בבת אחת, וזה בלתי אפשרי.'),
'Rubbing a balloon on your hair moves electrons but creates no new charge.': (
 'Frotter un ballon sur vos cheveux déplace des électrons mais ne crée aucune charge nouvelle.', 'Frotar un globo contra el pelo mueve electrones pero no crea carga nueva.',
 'دلك بالون بالشعر ينقل الإلكترونات لكنه لا يولّد شحنة جديدة.', 'Strofinare un palloncino sui capelli sposta elettroni ma non crea nuova carica.',
 'שפשוף בלון בשיער מעביר אלקטרונים אבל אינו יוצר מטען חדש.'),
'Charge is conserved: the balloon gains exactly the electrons the hair loses.': (
 'La charge se conserve : le ballon gagne exactement les électrons que perdent les cheveux.', 'La carga se conserva: el globo gana exactamente los electrones que pierde el pelo.',
 'الشحنة محفوظة: يكتسب البالون بالضبط الإلكترونات التي يفقدها الشعر.', 'La carica si conserva: il palloncino acquista esattamente gli elettroni che i capelli perdono.',
 'המטען נשמר: הבלון מקבל בדיוק את האלקטרונים שהשיער מאבד.'),
'An object carries a charge of −3.2 × 10⁻¹⁸ C. How many extra electrons does it have?': (
 'Un objet porte une charge de −3.2 × 10⁻¹⁸ C. Combien d’électrons en excès possède-t-il ?', 'Un objeto tiene una carga de −3.2 × 10⁻¹⁸ C. ¿Cuántos electrones de más tiene?',
 'يحمل جسم شحنة مقدارها −3.2 × 10⁻¹⁸ C. كم إلكترونًا زائدًا يحمل؟', 'Un oggetto porta una carica di −3.2 × 10⁻¹⁸ C. Quanti elettroni in eccesso ha?',
 'על גוף יש מטען של ‎−3.2 × 10⁻¹⁸ C. כמה אלקטרונים עודפים יש עליו?'),
'You move to half the distance from a point charge. The field becomes…': (
 'Vous vous rapprochez à la moitié de la distance d’une charge ponctuelle. Le champ devient…', 'Te acercas a la mitad de la distancia de una carga puntual. El campo se vuelve…',
 'تقترب إلى نصف المسافة من شحنة نقطية. يصبح المجال…', 'Ti avvicini a metà della distanza da una carica puntiforme. Il campo diventa…',
 'אתם מתקרבים למחצית המרחק ממטען נקודתי. השדה נעשה…'),
'4 times larger': ('4 fois plus grand', '4 veces mayor', 'أكبر 4 مرات', '4 volte più grande', 'גדול פי 4'),
'2 times larger': ('2 fois plus grand', '2 veces mayor', 'أكبر مرتين', '2 volte più grande', 'גדול פי 2'),
'half as large': ('moitié moins grand', 'la mitad', 'نصف ما كان', 'la metà', 'קטן פי 2'),
'a quarter as large': ('quatre fois plus petit', 'la cuarta parte', 'ربع ما كان', 'un quarto', 'קטן פי 4'),
'E ∝ 1/r², and 1/(½)² = 4.': ('E ∝ 1/r², et 1/(½)² = 4.', 'E ∝ 1/r², y 1/(½)² = 4.', 'E ∝ 1/r²، و1/(½)² = 4.', 'E ∝ 1/r², e 1/(½)² = 4.', 'E ∝ 1/r², ו־1/(½)² = 4.'),
'Equal positive charges sit at x = −a and x = +a. The field at the origin is…': (
 'Des charges positives égales sont placées en x = −a et x = +a. Le champ à l’origine vaut…', 'Cargas positivas iguales están en x = −a y x = +a. El campo en el origen es…',
 'شحنتان موجبتان متساويتان عند x = −a وx = +a. المجال عند نقطة الأصل…', 'Cariche positive uguali si trovano in x = −a e x = +a. Il campo nell’origine è…',
 'מטענים חיוביים שווים נמצאים ב־x = −a וב־x = +a. השדה בראשית הצירים הוא…'),
'zero': ('nul', 'cero', 'صفر', 'nullo', 'אפס'),
'2kq/a², toward +x': ('2kq/a², vers +x', '2kq/a², hacia +x', '2kq/a²، نحو +x', '2kq/a², verso +x', '2kq/a², לכיוון ‎+x'),
'kq/a², toward +x': ('kq/a², vers +x', 'kq/a², hacia +x', 'kq/a²، نحو +x', 'kq/a², verso +x', 'kq/a², לכיוון ‎+x'),
'2kq/a², toward −x': ('2kq/a², vers −x', '2kq/a², hacia −x', '2kq/a²، نحو −x', '2kq/a², verso −x', '2kq/a², לכיוון ‎−x'),
'The two fields there are equal in size and opposite in direction.': (
 'Les deux champs y ont la même norme et des sens opposés.', 'Allí los dos campos tienen igual módulo y sentidos opuestos.',
 'المجالان هناك متساويان في المقدار ومتعاكسان في الاتجاه.', 'Lì i due campi hanno lo stesso modulo e versi opposti.',
 'שם שני השדות שווים בגודלם והפוכים בכיוונם.'),
'A dipole has charges of ±2.0 nC that are 3.0 mm apart. Its dipole moment is…': (
 'Un dipôle a des charges de ±2.0 nC distantes de 3.0 mm. Son moment dipolaire vaut…', 'Un dipolo tiene cargas de ±2.0 nC separadas 3.0 mm. Su momento dipolar es…',
 'ثنائي قطب شحنتاه ±2.0 nC والمسافة بينهما 3.0 mm. عزمه…', 'Un dipolo ha cariche di ±2.0 nC distanti 3.0 mm. Il suo momento di dipolo è…',
 'לדיפול יש מטענים של ±2.0 nC במרחק 3.0 mm זה מזה. מומנט הדיפול שלו הוא…'),
'An electron and a proton in the same field feel forces of the same size.': (
 'Un électron et un proton dans le même champ subissent des forces de même norme.', 'Un electrón y un protón en el mismo campo sienten fuerzas del mismo módulo.',
 'يتأثر إلكترون وبروتون في المجال نفسه بقوتين متساويتين في المقدار.', 'Un elettrone e un protone nello stesso campo subiscono forze dello stesso modulo.',
 'אלקטרון ופרוטון באותו שדה חשים כוחות שווים בגודלם.'),
'Both carry a charge of size e, so |F| = eE. Their accelerations differ because their masses differ.': (
 'Tous deux portent une charge de valeur e, donc |F| = eE. Leurs accélérations diffèrent parce que leurs masses diffèrent.',
 'Ambos tienen una carga de valor e, así que |F| = eE. Sus aceleraciones difieren porque sus masas difieren.',
 'كلاهما يحمل شحنة مقدارها e، لذا |F| = eE. ويختلف تسارعاهما لأن كتلتيهما مختلفتان.',
 'Entrambi hanno una carica di valore e, quindi |F| = eE. Le loro accelerazioni differiscono perché le masse sono diverse.',
 'לשניהם מטען שגודלו e, ולכן ‎|F| = eE. התאוצות שלהם שונות משום שהמסות שלהם שונות.'),
'Two +1.0 µC charges are 0.30 m apart. A third charge placed exactly midway feels a net force that is…': (
 'Deux charges de +1.0 µC sont distantes de 0.30 m. Une troisième charge placée exactement au milieu subit une force résultante…',
 'Dos cargas de +1.0 µC están a 0.30 m. Una tercera carga colocada justo en el punto medio siente una fuerza neta que es…',
 'شحنتان مقدار كل منهما +1.0 µC تبعدان 0.30 m. شحنة ثالثة توضع في المنتصف تمامًا تتأثر بقوة محصلة…',
 'Due cariche di +1.0 µC distano 0.30 m. Una terza carica posta esattamente a metà subisce una forza risultante…',
 'שני מטענים של ‎+1.0 µC נמצאים במרחק 0.30 m זה מזה. מטען שלישי שמוצב בדיוק באמצע חש כוח שקול ש…'),
'twice the force from one charge': ('double de la force due à une charge', 'el doble de la fuerza de una carga', 'ضعف القوة الناتجة عن شحنة واحدة',
 'il doppio della forza di una carica', 'כפול מהכוח של מטען אחד'),
'equal to the force from one charge': ('égale à la force due à une charge', 'igual a la fuerza de una carga', 'مساوية للقوة الناتجة عن شحنة واحدة',
 'uguale alla forza di una carica', 'שווה לכוח של מטען אחד'),
'four times the force from one charge': ('quatre fois la force due à une charge', 'cuatro veces la fuerza de una carga', 'أربعة أضعاف القوة الناتجة عن شحنة واحدة',
 'quattro volte la forza di una carica', 'פי ארבעה מהכוח של מטען אחד'),
'At the midpoint the two pushes are equal and opposite, so they cancel.': (
 'Au milieu, les deux poussées sont égales et opposées : elles s’annulent.', 'En el punto medio los dos empujes son iguales y opuestos, así que se anulan.',
 'في المنتصف تكون الدفعتان متساويتين ومتعاكستين، فتلغي إحداهما الأخرى.', 'Nel punto medio le due spinte sono uguali e opposte, quindi si annullano.',
 'באמצע שתי הדחיפות שוות והפוכות, ולכן הן מבטלות זו את זו.'),
'The constant k in Coulomb’s law equals…': (
 'La constante k de la loi de Coulomb vaut…', 'La constante k de la ley de Coulomb es igual a…', 'الثابت k في قانون كولوم يساوي…',
 'La costante k della legge di Coulomb è uguale a…', 'הקבוע k בחוק קולון שווה ל…'),
'A uniform field points in the +y direction. A negative charge in it is pushed toward…': (
 'Un champ uniforme est orienté selon +y. Une charge négative qui s’y trouve est poussée vers…', 'Un campo uniforme apunta en el sentido +y. Una carga negativa en él es empujada hacia…',
 'مجال منتظم يتجه نحو +y. شحنة سالبة فيه تُدفع نحو…', 'Un campo uniforme è diretto verso +y. Una carica negativa al suo interno è spinta verso…',
 'שדה אחיד מכוון לכיוון ‎+y. מטען שלילי בתוכו נדחף לכיוון…'),
'nowhere': ('nulle part', 'ningún lado', 'لا اتجاه', 'nessuna parte', 'שום כיוון'),
'F = qE, and a negative q reverses the direction.': (
 'F = qE, et une charge q négative inverse le sens.', 'F = qE, y una q negativa invierte el sentido.', 'F = qE، والشحنة q السالبة تعكس الاتجاه.',
 'F = qE, e una q negativa inverte il verso.', 'F = qE, ו־q שלילי הופך את הכיוון.'),
'The electric force between two point charges acts along the line that joins them.': (
 'La force électrique entre deux charges ponctuelles agit le long de la droite qui les joint.', 'La fuerza eléctrica entre dos cargas puntuales actúa a lo largo de la recta que las une.',
 'تؤثر القوة الكهربائية بين شحنتين نقطيتين على امتداد الخط الواصل بينهما.', 'La forza elettrica tra due cariche puntiformi agisce lungo la retta che le unisce.',
 'הכוח החשמלי בין שני מטענים נקודתיים פועל לאורך הקו המחבר ביניהם.'),
'Coulomb’s law gives a force along the line from one charge to the other.': (
 'La loi de Coulomb donne une force dirigée selon la droite qui va d’une charge à l’autre.', 'La ley de Coulomb da una fuerza a lo largo de la recta que va de una carga a la otra.',
 'يعطي قانون كولوم قوة على امتداد الخط من إحدى الشحنتين إلى الأخرى.', 'La legge di Coulomb dà una forza lungo la retta che va da una carica all’altra.',
 'חוק קולון נותן כוח לאורך הקו ממטען אחד לשני.'),
'Coulomb’s constant': ('Constante de Coulomb', 'Constante de Coulomb', 'ثابت كولوم', 'Costante di Coulomb', 'קבוע קולון'),
'Permittivity of free space': ('Permittivité du vide', 'Permitividad del vacío', 'سماحية الفراغ', 'Permittività del vuoto', 'המקדם הדיאלקטרי של הריק'),
'Charge is quantized': ('La charge est quantifiée', 'La carga está cuantizada', 'الشحنة مُكمّاة', 'La carica è quantizzata', 'המטען מקוונטט'),
'q = ne, where n is a whole number': ('q = ne, où n est un nombre entier', 'q = ne, donde n es un número entero', 'q = ne، حيث n عدد صحيح', 'q = ne, dove n è un numero intero', 'q = ne, כאשר n מספר שלם'),
'Charge is conserved': ('La charge se conserve', 'La carga se conserva', 'الشحنة محفوظة', 'La carica si conserva', 'המטען נשמר'),
'The total charge of an isolated system never changes.': (
 'La charge totale d’un système isolé ne change jamais.', 'La carga total de un sistema aislado nunca cambia.', 'الشحنة الكلية لنظام معزول لا تتغير أبدًا.',
 'La carica totale di un sistema isolato non cambia mai.', 'המטען הכולל של מערכת מבודדת אינו משתנה לעולם.'),
'Force on a charge in a field': ('Force sur une charge dans un champ', 'Fuerza sobre una carga en un campo', 'القوة على شحنة في مجال', 'Forza su una carica in un campo', 'הכוח על מטען בשדה'),
'Field of a negative point charge': ('Champ d’une charge ponctuelle négative', 'Campo de una carga puntual negativa', 'مجال شحنة نقطية سالبة', 'Campo di una carica puntiforme negativa', 'השדה של מטען נקודתי שלילי'),
'Points toward the charge': ('Dirigé vers la charge', 'Apunta hacia la carga', 'يتجه نحو الشحنة', 'Diretto verso la carica', 'מכוון אל המטען'),
'Inverse-square law': ('Loi en inverse du carré', 'Ley del inverso del cuadrado', 'قانون التربيع العكسي', 'Legge dell’inverso del quadrato', 'חוק הריבוע ההפוך'),
'Double the distance and the force or field drops to a quarter.': (
 'Doublez la distance : la force ou le champ tombe au quart.', 'Duplica la distancia y la fuerza o el campo baja a la cuarta parte.',
 'ضاعف المسافة فتنخفض القوة أو المجال إلى الربع.', 'Raddoppia la distanza e la forza o il campo scende a un quarto.',
 'הכפילו את המרחק, והכוח או השדה יורדים לרבע.'),
'Electron mass': ('Masse de l’électron', 'Masa del electrón', 'كتلة الإلكترون', 'Massa dell’elettrone', 'מסת האלקטרון'),
'Proton mass': ('Masse du proton', 'Masa del protón', 'كتلة البروتون', 'Massa del protone', 'מסת הפרוטון'),
'Electric dipole moment': ('Moment dipolaire électrique', 'Momento dipolar eléctrico', 'عزم ثنائي القطب الكهربائي', 'Momento di dipolo elettrico', 'מומנט דיפול חשמלי'),
'p = qd, pointing from the negative charge to the positive one': (
 'p = qd, orienté de la charge négative vers la charge positive', 'p = qd, dirigido de la carga negativa a la positiva', 'p = qd، ويتجه من الشحنة السالبة إلى الموجبة',
 'p = qd, diretto dalla carica negativa a quella positiva', 'p = qd, מכוון מהמטען השלילי אל החיובי'),
'Field of a continuous charge': ('Champ d’une charge continue', 'Campo de una carga continua', 'مجال شحنة متصلة', 'Campo di una carica continua', 'השדה של מטען רציף'),
'E = ∫ k dq/r², added as vectors': ('E = ∫ k dq/r², additionnés comme des vecteurs', 'E = ∫ k dq/r², sumados como vectores', 'E = ∫ k dq/r²، تُجمع جمعًا متجهيًا',
 'E = ∫ k dq/r², sommati come vettori', 'E = ∫ k dq/r², בחיבור וקטורי'),
'Conductor': ('Conducteur', 'Conductor', 'موصل', 'Conduttore', 'מוליך'),
'A material in which charges move freely, such as a metal': (
 'Un matériau où les charges se déplacent librement, comme un métal', 'Un material en el que las cargas se mueven libremente, como un metal',
 'مادة تتحرك فيها الشحنات بحرية، مثل الفلز', 'Un materiale in cui le cariche si muovono liberamente, come un metallo', 'חומר שבו מטענים נעים בחופשיות, כמו מתכת'),
'Insulator': ('Isolant', 'Aislante', 'عازل', 'Isolante', 'מבודד'),
'A material in which charges stay in place, such as glass or plastic': (
 'Un matériau où les charges restent en place, comme le verre ou le plastique', 'Un material en el que las cargas permanecen fijas, como el vidrio o el plástico',
 'مادة تبقى فيها الشحنات في مكانها، مثل الزجاج أو البلاستيك', 'Un materiale in cui le cariche restano ferme, come il vetro o la plastica', 'חומר שבו המטענים נשארים במקומם, כמו זכוכית או פלסטיק'),
'Charging by induction': ('Charge par influence', 'Carga por inducción', 'الشحن بالحث', 'Carica per induzione', 'טעינה באינדוקציה'),
'A nearby charge pulls charges apart in a conductor; grounding it then leaves it with one sign of charge.': (
 'Une charge voisine sépare les charges dans un conducteur ; le relier à la terre lui laisse alors des charges d’un seul signe.',
 'Una carga cercana separa las cargas de un conductor; al conectarlo a tierra queda con carga de un solo signo.',
 'شحنة قريبة تفصل الشحنات في موصل؛ ثم يتركه تأريضه بشحنة من إشارة واحدة.',
 'Una carica vicina separa le cariche in un conduttore; collegandolo a terra gli resta carica di un solo segno.',
 'מטען סמוך מפריד בין המטענים במוליך; הארקתו משאירה עליו אז מטען מסימן אחד.'),
'Change two charges and the distance between them, and read the force.': (
 'Modifiez deux charges et la distance qui les sépare, et lisez la force.', 'Cambia dos cargas y la distancia entre ellas, y lee la fuerza.',
 'غيّر شحنتين والمسافة بينهما واقرأ القوة.', 'Cambia due cariche e la distanza tra loro, e leggi la forza.', 'שנו שני מטענים ואת המרחק ביניהם, וקראו את הכוח.'),
'Place charges and watch the field vectors and the equipotential lines.': (
 'Placez des charges et observez les vecteurs champ et les lignes équipotentielles.', 'Coloca cargas y observa los vectores de campo y las líneas equipotenciales.',
 'ضع شحنات وراقب متجهات المجال وخطوط تساوي الجهد.', 'Posiziona cariche e osserva i vettori del campo e le linee equipotenziali.', 'הציבו מטענים וצפו בווקטורי השדה ובקווים שווי הפוטנציאל.'),
'The full course, with lecture videos, transcripts and problem sets.': (
 'Le cours complet, avec les vidéos des cours, les transcriptions et les séries d’exercices.', 'El curso completo, con videos de las clases, transcripciones y series de problemas.',
 'المقرر كاملًا، مع فيديوهات المحاضرات ونصوصها ومجموعات المسائل.', 'Il corso completo, con video delle lezioni, trascrizioni ed esercizi.',
 'הקורס המלא, עם סרטוני ההרצאות, תמלילים ותרגילים.'),
}
