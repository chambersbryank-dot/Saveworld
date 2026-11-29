#!/usr/bin/env python3
"""Discuss-list fixes (Nov 29): Ways to Help counts, merged volunteer cards,
translated blurbs and proper names, Polar chip labels, About 305, Hebrew
Learn heading, donate-check prose, Launches title band, OceanBeach credit,
CAO / New tag from solution-added.json. Stickers and teacher images are checked."""
import hashlib, html, json, re
from collections import OrderedDict
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
LANGS = ['', 'fr', 'es', 'it', 'ar', 'he']
CRED = {
    '': 'Created by the Founder and SI',
    'fr': 'Créé par le fondateur et SI',
    'es': 'Creado por el fundador y SI',
    'ar': 'من إعداد المؤسس وSI',
    'it': 'Creato dal fondatore e da SI',
    'he': 'נוצר על ידי המייסד ו-SI',
}
POLAR = {'es': ('Polar', 'Polos'), 'fr': ('Polaire', 'Pôles'), 'it': ('Polare', 'Poli'),
         'ar': ('القطبية', 'القطبان'), 'he': ('הקוטב', 'הקטבים')}
CAUSE = {
    '': 'Not sure this is your cause? Ways to Help lists {n} organizations you can give to. {v} of them also offer a way to volunteer.',
    'fr': 'Ce n’est pas votre cause ? Comment aider recense {n} organisations auxquelles vous pouvez donner. {v} d’entre elles proposent aussi un moyen de faire du bénévolat.',
    'es': '¿No es esta tu causa? Formas de ayudar reúne {n} organizaciones a las que puedes donar. {v} de ellas también ofrecen una forma de ser voluntario.',
    'it': 'Non è questa la tua causa? Come aiutare elenca {n} organizzazioni a cui puoi donare. {v} di queste offrono anche un modo per fare volontariato.',
    'ar': 'أليست هذه قضيتك؟ تجمع «طرق المساعدة» {n} منظمة يمكن التبرع لها. {v} منها تتيح أيضًا سبيلًا للتطوع.',
    'he': 'זו לא המטרה שלך? «דרכים לעזור» מונה {n} ארגונים שאפשר לתרום להם. {v} מהם מציעים גם דרך להתנדב.',
}
DATES = {
    '': 'November 23, 2026', 'fr': '23 novembre 2026', 'es': '23 de noviembre de 2026',
    'it': '23 novembre 2026', 'ar': '23 نوفمبر 2026', 'he': '23 בנובמבר 2026',
}
PAGES = {
    'fr': '(mêmes pages en fr, es, ar, it, he)',
    'es': '(las mismas páginas en fr, es, ar, it, he)',
    'it': '(le stesse pagine in fr, es, ar, it, he)',
    'ar': '(الصفحات نفسها في fr وes وar وit وhe)',
    'he': '(אותם עמודים ב-fr, ב-es, ב-ar, ב-it וב-he)',
}
# Prose only. EINs, dates, URLs and legal names stay as written.
CELL = {
'Coral Vita': {
 'fr': 'Société commerciale, et non un organisme de bienfaisance. Les pages coralvita.co et adopt-a-coral ont été ouvertes le 2026-11-24. La page de la solution décrit déjà Coral Vita comme une société. Aucun EIN, aucun registre d’organisme et aucun état financier audité n’ont été trouvés. La fiche de Comment aider renvoie maintenant au site de la société (Learn more). Le bouton Donate de la page de la solution est inchangé et n’a pas de bouclier.',
 'es': 'Es una empresa, no una entidad benéfica. Se abrieron coralvita.co y la página adopt-a-coral el 2026-11-24. La página de la solución ya describe Coral Vita como una empresa. No se encontró EIN, registro de entidad ni estados financieros auditados. La ficha de Formas de ayudar ahora enlaza al sitio de la empresa (Learn more). El botón Donate de la página de la solución sigue igual y no tiene escudo.',
 'it': 'È un’azienda, non un ente di beneficenza. Le pagine coralvita.co e adopt-a-coral sono state aperte il 2026-11-24. La pagina della soluzione descrive già Coral Vita come un’azienda. Non risultano un EIN, un registro di enti o bilanci certificati. La scheda di Come aiutare ora rimanda al sito dell’azienda (Learn more). Il pulsante Donate della pagina della soluzione è invariato e non ha scudo.',
 'ar': 'شركة، وليست جمعية خيرية. فُتحت الصفحتان coralvita.co وadopt-a-coral في 2026-11-24. صفحة الحل تصف Coral Vita أصلًا بأنها شركة. لم يُعثر على EIN أو سجل خيري أو بيانات مالية مدققة. بطاقة طرق المساعدة تربط الآن بموقع الشركة (Learn more). زر Donate في صفحة الحل بقي كما هو ومن دون درع.',
 'he': 'חברה, לא ארגון צדקה. העמודים coralvita.co ו-adopt-a-coral נפתחו ב-2026-11-24. עמוד הפתרון כבר מתאר את Coral Vita כחברה. לא נמצאו EIN, רישום במרשם ארגונים או דוחות כספיים מבוקרים. הכרטיס בדרכים לעזור מקשר עכשיו לאתר החברה (Learn more). כפתור Donate בעמוד הפתרון נשאר כפי שהוא ואין לו מגן.',
},
'Plant-for-the-Planet': {
 'fr': 'L’EIN américain 38-3940108 a un profil Charity Navigator trois étoiles, mais pp.eco/donation renvoyait vers donate.plant-for-the-planet.org avec country=de. Cette note américaine n’a pas été appliquée au parcours de don allemand. Aucun audit allemand n’a été ouvert.',
 'es': 'El EIN de Estados Unidos 38-3940108 tiene un perfil de tres estrellas en Charity Navigator, pero pp.eco/donation redirigía a donate.plant-for-the-planet.org con country=de. Esa calificación estadounidense no se aplicó al flujo de donación alemán. No se abrió una auditoría alemana.',
 'it': 'L’EIN statunitense 38-3940108 ha un profilo Charity Navigator a tre stelle, ma pp.eco/donation reindirizzava a donate.plant-for-the-planet.org con country=de. Quella valutazione statunitense non è stata applicata al percorso di donazione tedesco. Nessun bilancio tedesco è stato aperto.',
 'ar': 'رقم EIN الأمريكي 38-3940108 له ملف Charity Navigator بثلاث نجوم، لكن pp.eco/donation أعاد التوجيه إلى donate.plant-for-the-planet.org مع country=de. لم يُطبَّق ذلك التقييم الأمريكي على مسار التبرع الألماني. لم تُفتح مراجعة ألمانية.',
 'he': 'ל-EIN האמריקאי 38-3940108 יש פרופיל שלושה כוכבים ב-Charity Navigator, אבל pp.eco/donation הפנה אל donate.plant-for-the-planet.org עם country=de. הדירוג האמריקאי לא הוחל על מסלול התרומה הגרמני. לא נפתחה ביקורת גרמנית.',
},
'The Ocean Cleanup': {
 'fr': 'La page de don indique que les dons peuvent aller à un 501(c)(3) américain ou à Stichting The Ocean Cleanup. Le profil Charity Navigator trois étoiles concerne American Friends of The Ocean Cleanup Foundation, EIN 81-5132355, un autre nom. Aucun audit néerlandais n’a été ouvert.',
 'es': 'La página de donación dice que los donativos pueden ir a un 501(c)(3) de Estados Unidos o a Stichting The Ocean Cleanup. El perfil de tres estrellas de Charity Navigator es de American Friends of The Ocean Cleanup Foundation, EIN 81-5132355, un nombre distinto. No se abrió una auditoría neerlandesa.',
 'it': 'La pagina delle donazioni dice che i contributi possono andare a un 501(c)(3) statunitense o a Stichting The Ocean Cleanup. Il profilo Charity Navigator a tre stelle è di American Friends of The Ocean Cleanup Foundation, EIN 81-5132355, un nome diverso. Nessun bilancio olandese è stato aperto.',
 'ar': 'صفحة التبرع تقول إن الهبات قد تذهب إلى منظمة أمريكية من نوع 501(c)(3) أو إلى Stichting The Ocean Cleanup. ملف Charity Navigator بثلاث نجوم هو لـ American Friends of The Ocean Cleanup Foundation، وEIN 81-5132355، وهو اسم مختلف. لم تُفتح مراجعة هولندية.',
 'he': 'עמוד התרומה אומר שהמתנות יכולות להגיע לארגון אמריקאי מסוג 501(c)(3) או ל-Stichting The Ocean Cleanup. פרופיל שלושת הכוכבים ב-Charity Navigator הוא של American Friends of The Ocean Cleanup Foundation, EIN 81-5132355, שם אחר. לא נפתחה ביקורת הולנדית.',
},
'Life Terra': {
 'fr': 'Une recherche du nom sur ProPublica n’a pas renvoyé cette organisation. lifeterra.eu/en/support-us s’est ouverte et n’affichait ni EIN, ni numéro d’organisme, ni audit.',
 'es': 'La búsqueda del nombre en ProPublica no devolvió esta organización. lifeterra.eu/en/support-us se abrió y no mostraba EIN, número de entidad ni auditoría.',
 'it': 'La ricerca del nome su ProPublica non ha restituito questa organizzazione. lifeterra.eu/en/support-us si è aperta e non mostrava EIN, numero di ente o bilancio certificato.',
 'ar': 'البحث عن الاسم في ProPublica لم يُرجع هذه المنظمة. فُتحت lifeterra.eu/en/support-us ولم تظهر EIN أو رقم جمعية أو تدقيق.',
 'he': 'חיפוש השם ב-ProPublica לא החזיר את הארגון הזה. lifeterra.eu/en/support-us נפתח ולא הופיעו בו EIN, מספר ארגון או ביקורת.',
},
'International Gorilla Conservation Programme': {
 'fr': 'igcp.org/support-us a été ouverte le 2026-11-24. Aucun EIN ni inscription à un registre d’organismes n’a été trouvé.',
 'es': 'igcp.org/support-us se abrió el 2026-11-24. No se encontró EIN ni inscripción en un registro de entidades.',
 'it': 'igcp.org/support-us è stata aperta il 2026-11-24. Non risultano un EIN né un’iscrizione a un registro di enti.',
 'ar': 'فُتحت igcp.org/support-us في 2026-11-24. لم يُعثر على EIN أو قيد في سجل المنظمات.',
 'he': 'igcp.org/support-us נפתח ב-2026-11-24. לא נמצאו EIN או רישום במרשם ארגונים.',
},
'Environmental Awareness Group': {
 'fr': 'Le lien de don sur Redonda Restoration est une page de collecte 4agc.com. La recherche ProPublica n’a rien renvoyé. Aucune inscription au registre des organismes d’Antigua n’a été ouverte.',
 'es': 'El enlace de donación en Redonda Restoration es una página de recaudación de 4agc.com. La búsqueda en ProPublica no dio resultado. No se abrió una inscripción en el registro de entidades de Antigua.',
 'it': 'Il link per donare su Redonda Restoration è una pagina di raccolta 4agc.com. La ricerca su ProPublica non ha dato risultati. Non è stata aperta un’iscrizione al registro degli enti di Antigua.',
 'ar': 'رابط التبرع في Redonda Restoration صفحة جمع تبرعات على 4agc.com. بحث ProPublica لم يُرجع نتيجة. لم يُفتح قيد في سجل جمعيات أنتيغوا.',
 'he': 'קישור התרומה ב-Redonda Restoration הוא עמוד גיוס של 4agc.com. החיפוש ב-ProPublica לא החזיר תוצאה. לא נפתח רישום במרשם הארגונים של אנטיגואה.',
},
'WeForest': {
 'fr': 'weforest.org/anbi-status décrit le statut néerlandais ANBI, qui ne fait pas partie des registres utilisés pour un bouclier. L’URL des rapports annuels a renvoyé une 404. Aucun PDF d’audit n’a été ouvert.',
 'es': 'weforest.org/anbi-status describe el estatus neerlandés ANBI, que no es uno de los registros usados para un escudo. La URL de los informes anuales devolvió un 404. No se abrió un PDF de auditoría.',
 'it': 'weforest.org/anbi-status descrive lo stato olandese ANBI, che non è uno dei registri usati per uno scudo. L’URL delle relazioni annuali ha restituito un 404. Nessun PDF di bilancio è stato aperto.',
 'ar': 'weforest.org/anbi-status يصف وضع ANBI الهولندي، وهو ليس من السجلات المستخدمة للدرع. عنوان التقارير السنوية أعاد 404. لم يُفتح ملف PDF للتدقيق.',
 'he': 'weforest.org/anbi-status מתאר מעמד ANBI הולנדי, והוא אינו אחד המרשמים שמשמשים למגן. כתובת הדוחות השנתיים החזירה 404. לא נפתח PDF של ביקורת.',
},
'Royal Society for the Conservation of Nature': {
 'fr': 'rscn.org.jo/donation a été ouverte le 2026-11-24. Aucune inscription à un registre ni état financier audité n’a été trouvé.',
 'es': 'rscn.org.jo/donation se abrió el 2026-11-24. No se encontró inscripción en un registro ni estados financieros auditados.',
 'it': 'rscn.org.jo/donation è stata aperta il 2026-11-24. Non risultano un’iscrizione a un registro né bilanci certificati.',
 'ar': 'فُتحت rscn.org.jo/donation في 2026-11-24. لم يُعثر على قيد في سجل أو بيانات مالية مدققة.',
 'he': 'rscn.org.jo/donation נפתח ב-2026-11-24. לא נמצאו רישום במרשם או דוחות כספיים מבוקרים.',
},
'Great Lakes Plastic Cleanup': {
 'fr': 'La page get-involved s’est ouverte comme une coquille de script et n’affichait pas de dossier d’organisme. Aucun numéro d’organisme canadien n’a été confirmé.',
 'es': 'La página get-involved se abrió como un caparazón de script y no mostraba un registro de entidad. No se confirmó un número de entidad canadiense.',
 'it': 'La pagina get-involved si è aperta come un guscio di script e non mostrava un registro di ente. Nessun numero di ente canadese è stato confermato.',
 'ar': 'صفحة get-involved فُتحت كغلاف نصي ولم تُظهر سجلًا خيريًا. لم يُؤكد رقم جمعية كندية.',
 'he': 'עמוד get-involved נפתח כמעטפת סקריפט ולא הציג רישום של ארגון. לא אומת מספר ארגון קנדי.',
},
'Global Nature Fund': {
 'fr': 'globalnature.org/en/donate-help/ a été ouverte. Les résultats ProPublica concernaient une autre organisation et ont été écartés. Aucun audit allemand n’a été ouvert.',
 'es': 'Se abrió globalnature.org/en/donate-help/. Los resultados de ProPublica eran de otra organización y se descartaron. No se abrió una auditoría alemana.',
 'it': 'È stata aperta globalnature.org/en/donate-help/. I risultati di ProPublica riguardavano un’altra organizzazione e sono stati scartati. Nessun bilancio tedesco è stato aperto.',
 'ar': 'فُتحت globalnature.org/en/donate-help/. نتائج ProPublica كانت لمنظمة أخرى ورُفضت. لم تُفتح مراجعة ألمانية.',
 'he': 'globalnature.org/en/donate-help/ נפתח. התוצאות ב-ProPublica היו של ארגון אחר ונדחו. לא נפתחה ביקורת גרמנית.',
},
'Clean Up the Lake': {
 'fr': 'cleanupthelake.org/donate n’a pas pu être chargé (connexion fermée). Les recherches ProPublica n’ont pas renvoyé cette organisation.',
 'es': 'cleanupthelake.org/donate no se pudo cargar (conexión cerrada). Las búsquedas en ProPublica no devolvieron esta organización.',
 'it': 'cleanupthelake.org/donate non si è caricata (connessione chiusa). Le ricerche su ProPublica non hanno restituito questa organizzazione.',
 'ar': 'تعذّر تحميل cleanupthelake.org/donate (أُغلق الاتصال). عمليات البحث في ProPublica لم تُرجع هذه المنظمة.',
 'he': 'cleanupthelake.org/donate לא נטען (החיבור נסגר). החיפושים ב-ProPublica לא החזירו את הארגון הזה.',
},
'Healthy Seas': {
 'fr': 'La page de don mentionne le statut néerlandais ANBI. L’ANBI ne fait pas partie des contrôles utilisés pour un bouclier, et aucun compte audité n’a été ouvert.',
 'es': 'La página de donación menciona el estatus neerlandés ANBI. ANBI no es una de las comprobaciones usadas para un escudo, y no se abrieron cuentas auditadas.',
 'it': 'La pagina delle donazioni cita lo stato olandese ANBI. L’ANBI non è uno dei controlli usati per uno scudo, e nessun bilancio certificato è stato aperto.',
 'ar': 'صفحة التبرع تذكر وضع ANBI الهولندي. ANBI ليس من الفحوص المستخدمة للدرع، ولم تُفتح حسابات مدققة.',
 'he': 'עמוד התרומה מזכיר מעמד ANBI הולנדי. ANBI אינו אחת הבדיקות שמשמשות למגן, ולא נפתחו דוחות מבוקרים.',
},
'MAR Fund': {
 'fr': 'marfund.org/en/donate-now/ a été ouverte. Les résultats ProPublica n’avaient pas de lien et ont été écartés. Aucun audit n’a été ouvert.',
 'es': 'Se abrió marfund.org/en/donate-now/. Los resultados de ProPublica no guardaban relación y se descartaron. No se abrió una auditoría.',
 'it': 'È stata aperta marfund.org/en/donate-now/. I risultati di ProPublica non erano pertinenti e sono stati scartati. Nessun bilancio è stato aperto.',
 'ar': 'فُتحت marfund.org/en/donate-now/. نتائج ProPublica لم تكن ذات صلة ورُفضت. لم تُفتح مراجعة.',
 'he': 'marfund.org/en/donate-now/ נפתח. התוצאות ב-ProPublica לא היו קשורות ונדחו. לא נפתחה ביקורת.',
},
'The SeaCleaners': {
 'fr': 'La page de don indique que les comptes de l’association suisse sont audités chaque année par BDO et sont accessibles au public. Le fichier des comptes lui-même n’a pas été ouvert (des URL de transparence supposées ont renvoyé une 404).',
 'es': 'La página de donación dice que las cuentas de la asociación suiza las audita cada año BDO y son públicas. El archivo de las cuentas no se abrió (unas URL de transparencia supuestas devolvieron 404).',
 'it': 'La pagina delle donazioni dice che i conti dell’associazione svizzera sono certificati ogni anno da BDO e sono pubblici. Il file dei conti non è stato aperto (URL di trasparenza ipotizzati hanno restituito 404).',
 'ar': 'صفحة التبرع تقول إن حسابات الجمعية السويسرية يدققها BDO سنويًا وهي متاحة للعموم. ملف الحسابات نفسه لم يُفتح (عناوين شفافية مُخمَّنة أعادت 404).',
 'he': 'עמוד התרומה אומר שהדוחות של העמותה השווייצרית מבוקרים מדי שנה על ידי BDO ופתוחים לציבור. קובץ הדוחות עצמו לא נפתח (כתובות שקיפות משוערות החזירו 404).',
},
'Crop Trust': {
 'fr': 'La page de gouvernance mentionne des rapports annuels et des états financiers dans le menu. Des URL de rapport annuel supposées ont renvoyé une 404. Les résultats ProPublica n’avaient pas de lien et ont été écartés.',
 'es': 'La página de gobernanza menciona informes anuales y estados financieros en el menú. Unas URL supuestas de informe anual devolvieron 404. Los resultados de ProPublica no guardaban relación y se descartaron.',
 'it': 'La pagina di governance cita relazioni annuali e bilanci nel menu. URL ipotizzati di relazione annuale hanno restituito 404. I risultati di ProPublica non erano pertinenti e sono stati scartati.',
 'ar': 'صفحة الحوكمة تذكر تقارير سنوية وبيانات مالية في القائمة. عناوين تقارير سنوية مُخمَّنة أعادت 404. نتائج ProPublica لم تكن ذات صلة ورُفضت.',
 'he': 'עמוד הממשל מזכיר דוחות שנתיים ודוחות כספיים בתפריט. כתובות משוערות של דוח שנתי החזירו 404. התוצאות ב-ProPublica לא היו קשורות ונדחו.',
},
'Natural Resources Council of Maine (Penobscot)': {
 'fr': 'Le lien de don est act.nrcm.org. La correspondance de nom à l’IRS était Natural Resources Council of Maine Action Fund, un 501(c)(4), ce qui n’est pas la même chose qu’un don 501(c)(3) confirmé. L’URL des états financiers a redirigé sans audit.',
 'es': 'El enlace de donación es act.nrcm.org. La coincidencia de nombre en el IRS fue Natural Resources Council of Maine Action Fund, un 501(c)(4), que no es lo mismo que un donativo 501(c)(3) confirmado. La URL de los estados financieros redirigió sin una auditoría.',
 'it': 'Il link per donare è act.nrcm.org. La corrispondenza del nome all’IRS era Natural Resources Council of Maine Action Fund, un 501(c)(4), che non equivale a un dono 501(c)(3) confermato. L’URL dei bilanci ha reindirizzato senza un bilancio certificato.',
 'ar': 'رابط التبرع هو act.nrcm.org. تطابق الاسم لدى IRS كان Natural Resources Council of Maine Action Fund، وهو 501(c)(4)، وهذا ليس هبة 501(c)(3) مؤكدة. عنوان البيانات المالية أعاد التوجيه من دون تدقيق.',
 'he': 'קישור התרומה הוא act.nrcm.org. ההתאמה בשם אצל ה-IRS הייתה Natural Resources Council of Maine Action Fund, ארגון 501(c)(4), וזה אינו שווה למתנה מאושרת מסוג 501(c)(3). כתובת הדוחות הכספיים הפנתה בלי ביקורת.',
},
'River Cleanup': {
 'fr': 'La navigation de la page de don mentionne ANBI et PBO, mais aucune inscription ni audit n’a été ouvert. Un résultat ProPublica pour Oregon River Cleanup était un autre groupe et a été écarté.',
 'es': 'La navegación de la página de donación menciona ANBI y PBO, pero no se abrió una inscripción ni una auditoría. Un resultado de ProPublica para Oregon River Cleanup era otro grupo y se descartó.',
 'it': 'La navigazione della pagina delle donazioni cita ANBI e PBO, ma non è stata aperta un’iscrizione né un bilancio. Un risultato di ProPublica per Oregon River Cleanup era un altro gruppo ed è stato scartato.',
 'ar': 'تصفح صفحة التبرع يذكر ANBI وPBO، لكن لم يُفتح قيد أو تدقيق. نتيجة ProPublica عن Oregon River Cleanup كانت لمجموعة أخرى ورُفضت.',
 'he': 'הניווט בעמוד התרומה מזכיר ANBI ו-PBO, אבל לא נפתחו רישום או ביקורת. תוצאה ב-ProPublica עבור Oregon River Cleanup הייתה קבוצה אחרת ונדחתה.',
},
'Sungai Watch': {
 'fr': 'La page de don indique que les dons passent par Make A Change World Inc. ProPublica recense Make A Change World Inc., EIN 87-2896289, New York, 501(c)(3). Ce nom légal ne correspond pas à Sungai Watch, donc le dossier n’a pas été utilisé.',
 'es': 'La página de donación dice que los donativos pasan por Make A Change World Inc. ProPublica registra Make A Change World Inc., EIN 87-2896289, Nueva York, 501(c)(3). Ese nombre legal no coincide con Sungai Watch, así que el registro no se usó.',
 'it': 'La pagina delle donazioni dice che i contributi passano da Make A Change World Inc. ProPublica elenca Make A Change World Inc., EIN 87-2896289, New York, 501(c)(3). Quel nome legale non coincide con Sungai Watch, quindi la scheda non è stata usata.',
 'ar': 'صفحة التبرع تقول إن الهبات تمر عبر Make A Change World Inc. تدرج ProPublica‏ Make A Change World Inc.، وEIN 87-2896289، نيويورك، 501(c)(3). هذا الاسم القانوني لا يطابق Sungai Watch، لذا لم يُستخدم السجل.',
 'he': 'עמוד התרומה אומר שהמתנות עוברות דרך Make A Change World Inc. ProPublica מציינת את Make A Change World Inc., EIN 87-2896289, ניו יורק, 501(c)(3). השם המשפטי הזה אינו תואם ל-Sungai Watch, ולכן הרשומה לא שימשה.',
},
'The Great Bubble Barrier': {
 'fr': 'La FAQ de don du groupe, ouverte le 2026-11-24, dit qu’il n’est ni un organisme à but non lucratif ni un ANBI et qu’il fonctionne comme une entreprise sociale. Le bouton Donate reste, sans bouclier.',
 'es': 'Las preguntas frecuentes de donación del grupo, abiertas el 2026-11-24, dicen que no es una entidad sin ánimo de lucro ni un ANBI y que opera como empresa social. El botón Donate se queda, sin escudo.',
 'it': 'Le FAQ sulle donazioni del gruppo, aperte il 2026-11-24, dicono che non è un ente non profit né un ANBI e che opera come impresa sociale. Il pulsante Donate resta, senza scudo.',
 'ar': 'أسئلة التبرع الشائعة لدى المجموعة، وقد فُتحت في 2026-11-24، تقول إنها ليست منظمة غير ربحية ولا ANBI وإنها تعمل كمؤسسة اجتماعية. زر Donate يبقى، من دون درع.',
 'he': 'שאלות התרומה של הקבוצה, שנפתחו ב-2026-11-24, אומרות שהיא אינה ארגון ללא כוונת רווח ואינה ANBI ושהיא פועלת כמיזם חברתי. כפתור Donate נשאר, בלי מגן.',
},
}


def page(lang, name):
    return ROOT / lang / name if lang else ROOT / name


def sentence(lang, href):
    path = page(lang, href)
    if not path.exists():
        return ''
    raw = path.read_text(encoding='utf-8', errors='ignore')
    m = re.search(r'<meta[^>]*name="description"[^>]*content="([^"]*)"', raw) or re.search(
        r'<meta[^>]*content="([^"]*)"[^>]*name="description"', raw)
    if not m:
        return ''
    d = html.unescape(m.group(1)).strip()
    m2 = re.match(r'(.+?[.!?؟。])(\s|$)', d)
    return m2.group(1) if m2 else d


def sol_name(card):
    for a in card.select('a[href]'):
        base = (a.get('href') or '').split('#')[0].split('?')[0]
        if base.endswith('.html') and not base.startswith('http'):
            name = base.split('/')[-1]
            if name != 'Contact.html':
                return name
    return ''


def is_solution_href(href):
    base = (href or '').split('#')[0].split('?')[0]
    return base.endswith('.html') and not base.startswith('http') and not base.endswith('Contact.html')


def build_en_map():
    text = page('', 'Ways_to_Help.html').read_text(encoding='utf-8')
    out = {}
    for ul in re.findall(r'<ul class="wh-grid">.*?</ul>', text, flags=re.S):
        frag = BeautifulSoup(ul, 'html.parser')
        for card in frag.select('.wh-card'):
            href = sol_name(card)
            h3 = card.find('h3')
            if href and h3 and href not in out:
                out[href] = h3.get_text(' ', strip=True)
    return out


def transform_ul(ul_html, volunteer, lang, en_map, stats):
    frag = BeautifulSoup(ul_html, 'html.parser')
    ul = frag.find('ul')
    renamed = 0
    reblur = 0
    for card in ul.select('.wh-card'):
        href = sol_name(card)
        h3 = card.find('h3')
        if href and h3 and href in en_map:
            old = h3.get_text(' ', strip=True)
            if old != en_map[href]:
                h3.clear()
                h3.append(en_map[href])
                renamed += 1
            sro = card.select_one('.sr-only')
            if sro:
                sro.string = ' – ' + en_map[href]
        if href:
            sen = sentence(lang, href)
            p = card.find('p')
            if sen and p is not None and p.get_text(' ', strip=True) != sen:
                p.clear()
                p.append(sen)
                reblur += 1
    merged = 0
    if volunteer:
        groups = OrderedDict()
        for card in list(ul.select('.wh-card')):
            h3 = card.find('h3')
            btn = card.select_one('a.btn')
            key = (h3.get_text(' ', strip=True) if h3 else '', btn.get('href') if btn else '')
            groups.setdefault(key, []).append(card)
        for cards in groups.values():
            if len(cards) < 2:
                continue
            keep = cards[0]
            for p in list(keep.find_all('p', recursive=False)):
                p.decompose()
            btn = keep.select_one('a.btn')
            seen = set()
            links = []
            contacts = []
            for c in cards:
                for a in c.select('a.wh-s'):
                    href = a.get('href') or ''
                    if href in seen:
                        continue
                    seen.add(href)
                    node = a if a.parent is keep else a.extract()
                    (links if is_solution_href(href) else contacts).append(node)
            if btn is not None:
                for a in links:
                    btn.insert_before(a)
                for a in contacts:
                    btn.insert_after(a)
            wheres = {c.get('data-where') for c in cards}
            if len(wheres) == 1 and None not in wheres:
                keep['data-where'] = next(iter(wheres))
            elif keep.has_attr('data-where'):
                del keep['data-where']
            for c in cards[1:]:
                c.decompose()
                merged += 1
    stats['renamed'] += renamed
    stats['reblur'] += reblur
    stats['merged'] += merged
    n = len(ul.select('.wh-card'))
    return str(ul), n


def set_last_whn(chunk, n):
    i = chunk.rfind('<span class="wh-n">')
    if i < 0:
        return chunk
    j = chunk.find('</span>', i)
    inner = chunk[i:j]
    inner2 = re.sub(r'\d+', str(n), inner, count=1)
    return chunk[:i] + inner2 + chunk[j:]


def ways(lang, en_map):
    path = page(lang, 'Ways_to_Help.html')
    text = path.read_text(encoding='utf-8')
    before_don = text.count('id="donations"')
    stats = {'renamed': 0, 'reblur': 0, 'merged': 0}
    parts = re.split(r'(<ul class="wh-grid">.*?</ul>)', text, flags=re.S)
    out = []
    for part in parts:
        if part.startswith('<ul class="wh-grid">'):
            prev = ''.join(out)
            volunteer = prev.rfind('id="roll-up-your-sleeves"') > prev.rfind('id="donations"')
            new_ul, n, = transform_ul(part, volunteer, lang, en_map, stats)[:2]
            if out:
                out[-1] = set_last_whn(out[-1], n)
            out.append(new_ul)
        else:
            out.append(part)
    text = ''.join(out)
    old = '.wh-card .wh-s{font-size:.82rem;opacity:.8}'
    new = '.wh-card .wh-s{display:block;font-size:.82rem;opacity:.8}'
    if old in text and 'display:block;font-size:.82rem;opacity:.8' not in text:
        text = text.replace(old, new, 1)
    if lang in POLAR:
        a, b = POLAR[lang]
        text = re.sub(r'(data-hub="hub-polar"[^>]*>)🧊 ' + re.escape(a) + r'(?=\s*<)',
                      r'\1🧊 ' + b, text)
        text = re.sub(r'(id="[^"]*hub-polar"[^>]*>\s*<summary[^>]*>)🧊 ' + re.escape(a) + r'(?=\s)',
                      r'\1🧊 ' + b, text)
    path.write_text(text, encoding='utf-8')
    soup = BeautifulSoup(text, 'html.parser')
    don = soup.select('#donations .wh-card')
    vol = soup.select('#roll-up-your-sleeves .wh-card')
    dn = {c.find('h3').get_text(' ', strip=True) for c in don if c.find('h3')}
    vn = {c.find('h3').get_text(' ', strip=True) for c in vol if c.find('h3')}
    print(lang or 'en', 'don', len(don), 'vol', len(vol), 'both', len(dn & vn),
          'renamed', stats['renamed'], 'blurbs', stats['reblur'], 'merged-away', stats['merged'],
          'don-marker', before_don)
    return len(don), len(dn & vn)


def cause(lang, n, v):
    sentence = CAUSE[lang].format(n=n, v=v)
    files = list((ROOT / lang).glob('*.html')) if lang else [p for p in ROOT.glob('*.html') if p.parent == ROOT]
    changed = 0
    for path in files:
        text = path.read_text(encoding='utf-8', errors='ignore')
        if 'cause-alt' not in text:
            continue

        def sub(m):
            inner = m.group(2)
            if not re.search(r'(?:78|84)', inner):
                return m.group(0)
            nonlocal changed
            changed += 1
            return m.group(1) + html.escape(sentence, quote=False) + m.group(3)

        new = re.sub(r'(class="cause-alt"[^>]*>\s*<a[^>]*>)(.*?)(</a>)', sub, text, flags=re.S)
        if new != text:
            path.write_text(new, encoding='utf-8')
    print('cause', lang or 'en', changed, n, v)


def about():
    for lang in LANGS:
        path = page(lang, 'About.html')
        text = path.read_text(encoding='utf-8')
        count = text.count('286')
        if count != 2:
            print('ABOUT unexpected', lang or 'en', count)
            continue
        path.write_text(text.replace('286', '305'), encoding='utf-8')
        print('about', lang or 'en', '286 -> 305 x2')


def hebrew_learn():
    path = page('he', 'Play_and_Learn.html')
    text = path.read_text(encoding='utf-8')
    if 'LEARNLINK:START' in text:
        print('hebrew learn already present')
        return
    block = ('<!-- LEARNLINK:START --><aside class="sp-hub sp-stick learn-link card-band" aria-label="להעמיק: למידה" data-stick="general">'
             '<h2>להעמיק: למידה</h2><p class="sol-top"><a class="sol-top-a" href="#top">חזרה למעלה</a></p>'
             '<p>מוכנים לאתגר גדול יותר? למדו איך מסלולים ומטוסים עובדים: '
             '<a href="Learn.html">🎓 למידה: כל המסלולים</a> · '
             '<a href="Orbits_Guide.html">מסלולים בהסבר</a> · '
             '<a href="Orbit_Lab.html">מעבדת מסלולים</a> · '
             '<a href="Aero_Guide.html">איך טיסה עובדת</a> · '
             '<a href="Aero_Lab.html">מעבדת תעופה</a> · '
             '<a href="Physics_Guide.html">פיזיקה בהסבר</a> · '
             '<a href="Physics_Lab.html">מעבדת פיזיקה</a></p></aside><!-- LEARNLINK:END -->')
    mark = '<!-- SP-HUBFAQ:START -->'
    if mark not in text:
        raise SystemExit('hebrew play has no FAQ mark')
    path.write_text(text.replace(mark, block + mark, 1), encoding='utf-8')
    h2 = re.findall(r'<h2[^>]*>([^<]+)', path.read_text(encoding='utf-8'))
    print('hebrew h2', h2)


def donate():
    phrase = '(same pages in fr, es, ar, it, he)'
    for lang in LANGS:
        if not lang:
            continue
        path = page(lang, 'Donate_Checks.html')
        text = path.read_text(encoding='utf-8')
        done = 0
        for org, tr in CELL.items():
            # The org cell is unique. Replace the following explanation cell once.
            m = re.search(r'(<td>' + re.escape(org) + r'</td><td>)(.*?)(</td>)', text)
            if not m:
                print('MISSING org', lang, org)
                continue
            text = text[:m.start(2)] + html.escape(tr[lang], quote=False) + text[m.end(2):]
            done += 1
        text = text.replace(phrase, PAGES[lang])
        path.write_text(text, encoding='utf-8')
        print('donate', lang, done)


UL_CSS = (
'.ul-hero{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;'
'height:auto!important;min-height:0!important;overflow:visible;background:#ebebeb;color:#111;'
'padding:calc(var(--nav-height,88px) + 1.25rem) 1.25rem 1.5rem}'
'.ul-hero-copy{position:relative;z-index:1;text-align:center;padding:0 1.25rem;max-width:900px;margin:0 auto;text-shadow:none}'
'.ul-hero-copy h1,.ul-hero h1{color:#111!important;margin:0 0 .5rem;font-size:clamp(2rem,5vw,3.2rem);'
'text-shadow:0 0 1px #fff,0 1px 0 #fff,0 -1px 0 #fff,1px 0 0 #fff,-1px 0 0 #fff}'
'.ul-hero-tag{margin:0;font-size:clamp(1rem,2.2vw,1.2rem);color:#171717;line-height:1.45;text-shadow:none}'
'.ul-canvas-band{position:relative;width:min(1100px,100%);height:240px;margin:1rem auto 0;border-radius:12px;overflow:hidden;background:#050b18}'
'.ul-hero-canvas{position:absolute;inset:0;width:100%;height:100%;z-index:0;display:block}'
'.ul-hero-pause{position:absolute;left:.75rem;bottom:.55rem;z-index:2;min-height:44px;min-width:44px;padding:.35rem .75rem;'
'border-radius:999px;border:1px solid rgba(255,255,255,.5);background:rgba(0,20,40,.55);color:#fff;'
'font:700 .8rem/1 Montserrat,"Segoe UI",sans-serif;cursor:pointer}'
'.ul-hero-pause:focus-visible{outline:2px solid #8fd3ff;outline-offset:2px}'
'.ul-hero .hero-credit{position:absolute;right:.6rem;bottom:.4rem;z-index:2;font-size:.7rem;color:rgba(255,255,255,.85)}'
'.ul-how .ul-how-list{margin:.75rem 0 0;padding-inline-start:1.2rem}'
'.ul-how .ul-how-list li{margin:.45rem 0;line-height:1.45}'
'@media (max-width:700px){'
'.ul-canvas-band{height:auto;overflow:visible;display:flex;flex-direction:column;align-items:center;background:transparent}'
'.ul-hero-canvas{position:relative;height:180px;border-radius:12px;background:#050b18}'
'.ul-hero-pause,.ul-hero .hero-credit{position:relative;left:auto;right:auto;bottom:auto;width:auto;max-width:100%;margin:.85rem auto 0}'
'.ul-hero .hero-credit{color:#171717;background:transparent;text-shadow:none}}'
'@media (prefers-reduced-motion:reduce){.ul-hero-pause{display:none}}'
)
CRIT_OLD = 'html body.pranjay.ul-page .ul-hero h1,html body.pranjay.ul-page .ul-hero .ul-hero-tag{color:#fff !important}'
CRIT_NEW = ('html body.pranjay.ul-page .ul-hero h1,html body.pranjay.ul-page .ul-hero .ul-hero-tag{color:#111 !important;'
            'text-shadow:0 0 1px #fff,0 1px 0 #fff,0 -1px 0 #fff,1px 0 0 #fff,-1px 0 0 #fff !important}')


def launches():
    for lang in LANGS:
        path = page(lang, 'Upcoming_Launches.html')
        text = path.read_text(encoding='utf-8')
        m = re.search(r'<section[^>]*id="ul-hero"[^>]*>.*?</section>', text, flags=re.S)
        if not m:
            print('NO HERO', lang)
            continue
        sec = BeautifulSoup(m.group(0), 'html.parser').find('section')
        copy = sec.select_one('.ul-hero-copy')
        canvas = sec.select_one('canvas')
        btn = sec.select_one('.ul-hero-pause')
        cred = sec.select_one('.hero-credit')
        band = BeautifulSoup('<div class="ul-canvas-band"></div>', 'html.parser').div
        for el in (canvas, btn, cred):
            if el is not None:
                band.append(el.extract())
        sec.clear()
        if copy is not None:
            sec.append(copy)
        sec.append(band)
        text = text[:m.start()] + str(sec) + text[m.end():]
        text = re.sub(r'(<style id="ul-hero-css">).*?(</style>)',
                      lambda mm: mm.group(1) + UL_CSS + mm.group(2), text, count=1, flags=re.S)
        text = text.replace(CRIT_OLD, CRIT_NEW)
        text = text.replace('launch-hub-hero.js?v=20261027a', 'launch-hub-hero.js?v=20261129e')
        path.write_text(text, encoding='utf-8')
        print('launches', lang or 'en', 'band', 'ul-canvas-band' in text)


def ocean():
    added = 0
    checked = 0
    for lang in LANGS:
        base = ROOT / lang if lang else ROOT
        for path in base.glob('*.html'):
            text = path.read_text(encoding='utf-8', errors='ignore')
            if 'OceanBeach' not in text:
                continue
            hits = list(re.finditer(r'<img\b[^>]*OceanBeach[^>]*>', text))
            if not hits:
                continue
            shift = 0
            for m in hits:
                checked += 1
                start = m.end() + shift
                window = text[start:start + 700]
                if 'photo-credit' in window or CRED[lang] in window or 'Founder and SI' in window or 'fondateur et SI' in window:
                    continue
                # Visible image with no credit in the next block. Place the line after the picture or the img.
                insert_at = start
                pic = text.find('</picture>', start, start + 400)
                if pic != -1:
                    insert_at = pic + len('</picture>')
                credit = '<p class="photo-credit">' + html.escape(CRED[lang]) + '</p>'
                text = text[:insert_at] + credit + text[insert_at:]
                shift += len(credit)
                added += 1
            if shift:
                path.write_text(text, encoding='utf-8')
    print('ocean imgs', checked, 'credits added', added)


def newsol(added):
    since = added['newSince']
    wanted = [k for k, v in added.items() if str(k).endswith('.html') and isinstance(v, str) and v >= since]
    for lang in LANGS:
        path = page(lang, 'Solutions.html')
        text = path.read_text(encoding='utf-8')
        titles = {}
        for art in re.finditer(r'<article class="card sol-card" data-url="([^"]+)"([\s\S]*?)</article>', text):
            fn, body = art.group(1), art.group(2)
            if fn in titles:
                continue
            hm = re.search(r'<h3>\s*<a[^>]*>(.*?)</a>', body)
            if hm:
                titles[fn] = re.sub(r'<[^>]+>', '', hm.group(1))
        items = []
        missing = []
        for fn in wanted:
            title = titles.get(fn)
            if not title:
                missing.append(fn)
                continue
            items.append(f'<li style="margin:0"><a href="{html.escape(fn)}" style="font-size:.92rem">{html.escape(title)}</a></li>')
        text2, n = re.subn(
            r'(<ul class="solution-list"[^>]*>).*?(</ul>)',
            lambda m: m.group(1) + ''.join(items) + m.group(2),
            text, count=1, flags=re.S)
        text = text2
        text = re.sub(r'(<div class="sol-new"[^>]*?)\sdata-new-until="[^"]*"', r'\1', text, count=1)
        date = DATES[lang]
        if f'data-cao' not in text and date in text:
            text = text.replace(date, f'<time data-cao datetime="2026-11-23">{date}</time>', 1)
        path.write_text(text, encoding='utf-8')
        print('newsol', lang or 'en', 'links', len(items), 'missing', missing)


def write_added():
    path = ROOT / 'assets/data/solution-added.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    dates = {k: v for k, v in data.items() if str(k).endswith('.html')}
    out = {'cao': '2026-11-23', 'newSince': '2026-11-16'}
    out.update(dates)
    path.write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    batch = [k for k, v in dates.items() if v >= out['newSince']]
    cao = [k for k, v in dates.items() if v >= out['cao']]
    print('added', len(dates), 'since', len(batch), 'on/after cao', len(cao))
    return out


def bump_assets():
    css = (ROOT / 'assets/pranjay.css').read_bytes()
    digest = hashlib.sha256(css).hexdigest()[:10]
    n = 0
    for path in ROOT.rglob('*.html'):
        text = path.read_text(encoding='utf-8', errors='ignore')
        new = re.sub(r'pranjay\.css\?v=[0-9a-f]+', 'pranjay.css?v=' + digest, text)
        new = re.sub(r'site\.js\?v=[0-9a-z]+', 'site.js?v=20261129e', new)
        if new != text:
            path.write_text(new, encoding='utf-8')
            n += 1
    print('cache', digest, 'html', n)


def teachers():
    stems = sorted({p.name.rsplit('-', 1)[0] for p in (ROOT / 'assets/teachers/cards').glob('*.webp')})
    blob = []
    for path in ROOT.rglob('*'):
        if path.suffix.lower() not in {'.html', '.css', '.js', '.json', '.md', '.py'}:
            continue
        if 'teachers/cards' in str(path):
            continue
        try:
            blob.append(path.read_text(encoding='utf-8', errors='ignore'))
        except OSError:
            pass
    hay = '\n'.join(blob)
    missing = [s for s in stems if s not in hay]
    print('teacher stems', len(stems), 'unreferenced', missing)


def stickers():
    policy = ['Editorial_Policy.html', 'Privacy.html', 'Terms.html', 'Accessibility.html', 'Corrections.html']
    for lang in LANGS:
        for name in ['About.html', 'Ways_to_Help.html'] + policy:
            path = page(lang, name)
            if not path.exists():
                print('missing', lang, name)
                continue
            text = path.read_text(encoding='utf-8', errors='ignore')
            sticks = sorted(set(re.findall(r'data-stick="([^"]+)"', text)))
            print('stick', lang or 'en', name, sticks)


def main():
    added = write_added()
    en_map = build_en_map()
    print('en map', len(en_map))
    counts = {}
    for lang in LANGS:
        counts[lang] = ways(lang, en_map)
    for lang in LANGS:
        n, v = counts[lang]
        cause(lang, n, v)
    about()
    hebrew_learn()
    donate()
    launches()
    ocean()
    newsol(added)
    teachers()
    stickers()
    bump_assets()


if __name__ == '__main__':
    main()
