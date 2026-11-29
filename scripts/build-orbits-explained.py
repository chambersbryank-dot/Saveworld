#!/usr/bin/env python3
"""Write Orbits_Explained.html in six languages from each language's Space.html shell.

Facts are ESA's orbit page and NASA's Earth fact sheet, plus example missions already
on the satellite map. Periods are included only where ESA states one.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ESA = 'https://www.esa.int/Enabling_Support/Space_Transportation/Types_of_orbits'
NASA_R = 'https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html'
NASA_L = 'https://science.nasa.gov/resource/what-is-a-lagrange-point/'

# Radii in km, then pixels. Earth is NASA's volumetric mean radius.
R_EARTH, LEO_LO, LEO_HI = 6371, 180, 2000
SSO_LO, SSO_HI, GEO_ALT = 600, 800, 35786
GEO_R = R_EARTH + GEO_ALT
PX = 290
K = PX / GEO_R

def e(s):
    return html.escape(s, quote=False)

COPY = {
 'en': {
  'title': 'Orbits explained',
  'desc': 'Earth and the orbit bands from the satellite map, drawn to scale with ESA altitudes and NASA’s mean Earth radius.',
  'lead': 'Five bands from the satellite map, drawn around one Earth.',
  'back': 'Back to the satellite map',
  'scale': 'The circles share one center. Distances are to scale. The Earth radius is NASA’s volumetric mean, 6,371 km. The heights are the ranges ESA publishes. Low Earth orbit is the thin shell against Earth. Geostationary orbit is the outer circle.',
  'src': 'Source',
  'ex': 'Examples from the satellite map',
  'bands': {
    'leo': ('Low Earth orbit',
            'ESA: about 180 km to 2,000 km above Earth. A satellite here moves at about 7.8 km/s and takes about 90 minutes to go around once. The International Space Station goes around about 16 times a day.',
            'Landsat 9, Copernicus Sentinel-2C, Hubble Space Telescope'),
    'meo': ('Medium Earth orbit',
            'ESA: anywhere above low Earth orbit and below the geostationary height of 35,786 km. Navigation satellites such as Galileo fly here. ESA does not give one altitude or one period for the whole band.',
            'Galileo'),
    'geo': ('Geostationary orbit',
            'ESA: 35,786 km above the equator. The orbit takes 23 hours, 56 minutes and 4 seconds, the same as one turn of Earth, so the satellite stays over one longitude. Speed is about 3 km/s.',
            'GOES-19, Meteosat Third Generation, TEMPO'),
    'heo': ('Highly elliptical orbit',
            'ESA: there is no single height. The satellite’s distance from Earth changes during one orbit. The sketch under this heading is not to scale. A true highly elliptical orbit is not one circle.',
            'Chandra X-ray Observatory, TESS'),
    'sso': ('Sun-synchronous orbit',
            'ESA: usually 600 to 800 km, inside low Earth orbit, so the thin ring sits inside the LEO shell. At 800 km the speed is about 7.5 km/s. ESA does not state one period for this band.',
            'Suomi NPP, NOAA-20, NOAA-21'),
  },
  'sketch': 'Sketch, not to scale. Earth sits near one end of the oval.',
  'lag': 'Lagrange points',
  'lagp': 'L1 and L2 are about 1.5 million km from Earth and do not orbit Earth, so they are not on this diagram. ESA describes them on the same orbits page. L3, L4 and L5 are the other Lagrange points.',
 },
 'fr': {
  'title': 'Les orbites expliquées',
  'desc': 'La Terre et les bandes d’orbite de la carte des satellites, à l’échelle avec les altitudes de l’ESA et le rayon moyen de la Terre donné par la NASA.',
  'lead': 'Cinq bandes de la carte des satellites, dessinées autour d’une seule Terre.',
  'back': 'Retour à la carte des satellites',
  'scale': 'Les cercles ont le même centre. Les distances sont à l’échelle. Le rayon de la Terre est le rayon volumétrique moyen de la NASA, 6 371 km. Les altitudes sont les plages publiées par l’ESA. L’orbite basse est la fine coquille contre la Terre. L’orbite géostationnaire est le cercle extérieur.',
  'src': 'Source',
  'ex': 'Exemples de la carte des satellites',
  'bands': {
    'leo': ('Orbite terrestre basse',
            'ESA : environ 180 km à 2 000 km au-dessus de la Terre. Un satellite y va à environ 7,8 km/s et fait le tour en environ 90 minutes. La Station spatiale internationale fait environ 16 tours par jour.',
            'Landsat 9, Copernicus Sentinel-2C, télescope spatial Hubble'),
    'meo': ('Orbite terrestre moyenne',
            'ESA : partout au-dessus de l’orbite basse et sous l’altitude géostationnaire de 35 786 km. Les satellites de navigation comme Galileo volent ici. L’ESA ne donne pas une seule altitude ni une seule période pour toute la bande.',
            'Galileo'),
    'geo': ('Orbite géostationnaire',
            'ESA : 35 786 km au-dessus de l’équateur. Le tour dure 23 heures, 56 minutes et 4 secondes, comme un tour de la Terre, donc le satellite reste au-dessus d’une longitude. La vitesse est d’environ 3 km/s.',
            'GOES-19, Meteosat troisième génération, TEMPO'),
    'heo': ('Orbite très elliptique',
            'ESA : il n’y a pas une seule altitude. La distance du satellite à la Terre change pendant un tour. Le croquis sous ce titre n’est pas à l’échelle. Une vraie orbite très elliptique n’est pas un cercle.',
            'Observatoire Chandra, TESS'),
    'sso': ('Orbite héliosynchrone',
            'ESA : en général 600 à 800 km, dans l’orbite basse, donc l’anneau fin est dans la coquille LEO. À 800 km la vitesse est d’environ 7,5 km/s. L’ESA n’indique pas une période pour cette bande.',
            'Suomi NPP, NOAA-20, NOAA-21'),
  },
  'sketch': 'Croquis, pas à l’échelle. La Terre est près d’une extrémité de l’ovale.',
  'lag': 'Points de Lagrange',
  'lagp': 'L1 et L2 sont à environ 1,5 million de km de la Terre et ne tournent pas autour de la Terre, donc ils ne sont pas sur ce dessin. L’ESA les décrit sur la même page des orbites. L3, L4 et L5 sont les autres points de Lagrange.',
 },
 'es': {
  'title': 'Las órbitas explicadas',
  'desc': 'La Tierra y las bandas de órbita del mapa de satélites, a escala con las altitudes de la ESA y el radio medio de la Tierra de la NASA.',
  'lead': 'Cinco bandas del mapa de satélites, dibujadas alrededor de una sola Tierra.',
  'back': 'Volver al mapa de satélites',
  'scale': 'Los círculos comparten un centro. Las distancias están a escala. El radio de la Tierra es el radio volumétrico medio de la NASA, 6.371 km. Las alturas son los rangos que publica la ESA. La órbita baja es la capa fina contra la Tierra. La órbita geoestacionaria es el círculo exterior.',
  'src': 'Fuente',
  'ex': 'Ejemplos del mapa de satélites',
  'bands': {
    'leo': ('Órbita terrestre baja',
            'ESA: unos 180 km a 2.000 km sobre la Tierra. Un satélite aquí va a unos 7,8 km/s y da una vuelta en unos 90 minutos. La Estación Espacial Internacional da unas 16 vueltas al día.',
            'Landsat 9, Copernicus Sentinel-2C, telescopio espacial Hubble'),
    'meo': ('Órbita terrestre media',
            'ESA: en cualquier punto por encima de la órbita baja y por debajo de la altura geoestacionaria de 35.786 km. Aquí vuelan satélites de navegación como Galileo. La ESA no da una sola altitud ni un solo periodo para toda la banda.',
            'Galileo'),
    'geo': ('Órbita geoestacionaria',
            'ESA: 35.786 km sobre el ecuador. La órbita tarda 23 horas, 56 minutos y 4 segundos, igual que un giro de la Tierra, así que el satélite se queda sobre una longitud. La velocidad es de unos 3 km/s.',
            'GOES-19, Meteosat de tercera generación, TEMPO'),
    'heo': ('Órbita muy elíptica',
            'ESA: no hay una sola altura. La distancia del satélite a la Tierra cambia durante una órbita. El esquema bajo este título no está a escala. Una órbita muy elíptica de verdad no es un círculo.',
            'Observatorio de rayos X Chandra, TESS'),
    'sso': ('Órbita heliosíncrona',
            'ESA: por lo general de 600 a 800 km, dentro de la órbita baja, así que el anillo fino está dentro de la capa LEO. A 800 km la velocidad es de unos 7,5 km/s. La ESA no indica un periodo para esta banda.',
            'Suomi NPP, NOAA-20, NOAA-21'),
  },
  'sketch': 'Esquema, no a escala. La Tierra queda cerca de un extremo del óvalo.',
  'lag': 'Puntos de Lagrange',
  'lagp': 'L1 y L2 están a unos 1,5 millones de km de la Tierra y no orbitan la Tierra, así que no están en este dibujo. La ESA los describe en la misma página de órbitas. L3, L4 y L5 son los otros puntos de Lagrange.',
 },
 'ar': {
  'title': 'شرح المدارات',
  'desc': 'الأرض ونطاقات المدارات من خريطة الأقمار، بمقياس يستخدم ارتفاعات وكالة الفضاء الأوروبية ومتوسط نصف قطر الأرض من ناسا.',
  'lead': 'خمسة نطاقات من خريطة الأقمار، مرسومة حول أرض واحدة.',
  'back': 'العودة إلى خريطة الأقمار',
  'scale': 'الدوائر لها مركز واحد. المسافات بمقياس صحيح. نصف قطر الأرض هو المتوسط الحجمي لناسا، 6371 كم. الارتفاعات هي النطاقات التي تنشرها وكالة الفضاء الأوروبية. المدار الأرضي المنخفض غلاف رقيق ملاصق للأرض. المدار الثابت بالنسبة إلى الأرض هو الدائرة الخارجية.',
  'src': 'المصدر',
  'ex': 'أمثلة من خريطة الأقمار',
  'bands': {
    'leo': ('مدار أرضي منخفض',
            'وكالة الفضاء الأوروبية: نحو 180 كم إلى 2000 كم فوق الأرض. يتحرك القمر هنا بسرعة نحو 7.8 كم/ث ويكمل دورة في نحو 90 دقيقة. تدور محطة الفضاء الدولية نحو 16 مرة في اليوم.',
            'Landsat 9 وCopernicus Sentinel-2C وتلسكوب هابل'),
    'meo': ('مدار أرضي متوسط',
            'وكالة الفضاء الأوروبية: في أي موضع فوق المدار المنخفض وتحت ارتفاع المدار الثابت 35786 كم. تطير هنا أقمار الملاحة مثل Galileo. لا تعطي الوكالة ارتفاعًا واحدًا أو فترة واحدة للنطاق كله.',
            'Galileo'),
    'geo': ('مدار ثابت بالنسبة إلى الأرض',
            'وكالة الفضاء الأوروبية: 35786 كم فوق خط الاستواء. تستغرق الدورة 23 ساعة و56 دقيقة و4 ثوان، مثل دورة واحدة للأرض، فيبقى القمر فوق خط طول واحد. السرعة نحو 3 كم/ث.',
            'GOES-19 وMeteosat الجيل الثالث وTEMPO'),
    'heo': ('مدار شديد الإهليلجية',
            'وكالة الفضاء الأوروبية: لا يوجد ارتفاع واحد. تتغير مسافة القمر عن الأرض خلال دورة واحدة. الرسم تحت هذا العنوان ليس بمقياس. المدار شديد الإهليلجية ليس دائرة واحدة.',
            'مرصد تشاندرا للأشعة السينية وTESS'),
    'sso': ('مدار متزامن مع الشمس',
            'وكالة الفضاء الأوروبية: عادة من 600 إلى 800 كم، داخل المدار المنخفض، فالحلقة الرفيعة تقع داخل غلاف LEO. عند 800 كم تبلغ السرعة نحو 7.5 كم/ث. لا تذكر الوكالة فترة واحدة لهذا النطاق.',
            'Suomi NPP وNOAA-20 وNOAA-21'),
  },
  'sketch': 'رسم تقريبي، ليس بمقياس. الأرض قرب أحد طرفي الشكل البيضاوي.',
  'lag': 'نقاط لاغرانج',
  'lagp': 'يبعد L1 وL2 نحو 1.5 مليون كم عن الأرض ولا يدوران حول الأرض، لذلك ليسا في هذا الرسم. تصفهما وكالة الفضاء الأوروبية في صفحة المدارات نفسها. L3 وL4 وL5 هي نقاط لاغرانج الأخرى.',
 },
 'it': {
  'title': 'Le orbite spiegate',
  'desc': 'La Terra e le fasce orbitali della mappa dei satelliti, in scala con le quote dell’ESA e il raggio medio della Terra della NASA.',
  'lead': 'Cinque fasce della mappa dei satelliti, disegnate intorno a una sola Terra.',
  'back': 'Torna alla mappa dei satelliti',
  'scale': 'I cerchi hanno lo stesso centro. Le distanze sono in scala. Il raggio della Terra è il raggio volumetrico medio della NASA, 6.371 km. Le quote sono gli intervalli pubblicati dall’ESA. L’orbita bassa è il guscio sottile contro la Terra. L’orbita geostazionaria è il cerchio esterno.',
  'src': 'Fonte',
  'ex': 'Esempi dalla mappa dei satelliti',
  'bands': {
    'leo': ('Orbita terrestre bassa',
            'ESA: circa 180 km fino a 2.000 km sopra la Terra. Un satellite qui viaggia a circa 7,8 km/s e fa un giro in circa 90 minuti. La Stazione spaziale internazionale fa circa 16 giri al giorno.',
            'Landsat 9, Copernicus Sentinel-2C, telescopio spaziale Hubble'),
    'meo': ('Orbita terrestre media',
            'ESA: ovunque sopra l’orbita bassa e sotto la quota geostazionaria di 35.786 km. Qui volano satelliti di navigazione come Galileo. L’ESA non dà una sola quota né un solo periodo per tutta la fascia.',
            'Galileo'),
    'geo': ('Orbita geostazionaria',
            'ESA: 35.786 km sopra l’equatore. L’orbita dura 23 ore, 56 minuti e 4 secondi, come un giro della Terra, quindi il satellite resta sopra una longitudine. La velocità è di circa 3 km/s.',
            'GOES-19, Meteosat di terza generazione, TEMPO'),
    'heo': ('Orbita molto ellittica',
            'ESA: non c’è una sola quota. La distanza del satellite dalla Terra cambia durante un’orbita. Lo schizzo sotto questo titolo non è in scala. Un’orbita molto ellittica vera non è un cerchio.',
            'Osservatorio Chandra, TESS'),
    'sso': ('Orbita eliosincrona',
            'ESA: di solito da 600 a 800 km, dentro l’orbita bassa, quindi l’anello sottile sta nel guscio LEO. A 800 km la velocità è di circa 7,5 km/s. L’ESA non indica un periodo per questa fascia.',
            'Suomi NPP, NOAA-20, NOAA-21'),
  },
  'sketch': 'Schizzo, non in scala. La Terra sta vicino a un’estremità dell’ovale.',
  'lag': 'Punti di Lagrange',
  'lagp': 'L1 e L2 sono a circa 1,5 milioni di km dalla Terra e non orbitano intorno alla Terra, quindi non sono in questo disegno. L’ESA li descrive nella stessa pagina delle orbite. L3, L4 e L5 sono gli altri punti di Lagrange.',
 },
 'he': {
  'title': 'הסבר על המסלולים',
  'desc': 'כדור הארץ ורצועות המסלול ממפת הלוויינים, בקנה מידה לפי גובהי ESA ורדיוס כדור הארץ הממוצע של NASA.',
  'lead': 'חמש רצועות ממפת הלוויינים, מצוירות סביב כדור ארץ אחד.',
  'back': 'חזרה למפת הלוויינים',
  'scale': 'לעיגולים יש מרכז אחד. המרחקים בקנה מידה. רדיוס כדור הארץ הוא הממוצע הנפחי של NASA, 6,371 ק"מ. הגבהים הם הטווחים ש-ESA מפרסמת. מסלול ארץ נמוך הוא הקליפה הדקה הצמודה לכדור הארץ. המסלול הגיאוסטציונרי הוא העיגול החיצוני.',
  'src': 'מקור',
  'ex': 'דוגמאות ממפת הלוויינים',
  'bands': {
    'leo': ('מסלול ארץ נמוך',
            'ESA: בערך 180 ק"מ עד 2,000 ק"מ מעל כדור הארץ. לוויין כאן נע במהירות של כ-7.8 ק"מ/שנ ומשלים הקפה בכ-90 דקות. תחנת החלל הבין-לאומית מקיפה כ-16 פעמים ביום.',
            'Landsat 9, Copernicus Sentinel-2C, טלסקופ החלל האבל'),
    'meo': ('מסלול ארץ בינוני',
            'ESA: בכל מקום מעל המסלול הנמוך ומתחת לגובה הגיאוסטציונרי של 35,786 ק"מ. לווייני ניווט כמו Galileo טסים כאן. ל-ESA אין גובה אחד או מחזור אחד לכל הרצועה.',
            'Galileo'),
    'geo': ('מסלול גיאוסטציונרי',
            'ESA: 35,786 ק"מ מעל קו המשווה. ההקפה נמשכת 23 שעות, 56 דקות ו-4 שניות, כמו סיבוב אחד של כדור הארץ, ולכן הלוויין נשאר מעל קו אורך אחד. המהירות כ-3 ק"מ/שנ.',
            'GOES-19, Meteosat דור שלישי, TEMPO'),
    'heo': ('מסלול אליפטי מאוד',
            'ESA: אין גובה אחד. המרחק של הלוויין מכדור הארץ משתנה במהלך הקפה אחת. הסקיצה מתחת לכותרת אינה בקנה מידה. מסלול אליפטי מאוד אמיתי אינו עיגול אחד.',
            'מצפה קרני הרנטגן צ׳נדרה, TESS'),
    'sso': ('מסלול מסונכרן-שמש',
            'ESA: בדרך כלל 600 עד 800 ק"מ, בתוך המסלול הנמוך, ולכן הטבעת הדקה יושבת בתוך קליפת LEO. בגובה 800 ק"מ המהירות כ-7.5 ק"מ/שנ. ESA אינה מציינת מחזור אחד לרצועה זו.',
            'Suomi NPP, NOAA-20, NOAA-21'),
  },
  'sketch': 'סקיצה, לא בקנה מידה. כדור הארץ קרוב לקצה אחד של האליפסה.',
  'lag': 'נקודות לגראנז׳',
  'lagp': 'L1 ו-L2 נמצאות בערך 1.5 מיליון ק"מ מכדור הארץ ואינן מקיפות את כדור הארץ, ולכן אינן בשרטוט. ESA מתארת אותן באותו עמוד מסלולים. L3, L4 ו-L5 הן נקודות לגראנז׳ האחרות.',
 },
}

def radii():
    return {
        'earth': R_EARTH * K,
        'leo_out': (R_EARTH + LEO_HI) * K,
        'sso': (R_EARTH + (SSO_LO + SSO_HI) / 2) * K,
        'meo_mid': ((R_EARTH + LEO_HI) + GEO_R) / 2 * K,
        'meo_w': (GEO_R - (R_EARTH + LEO_HI)) * K,
        'geo': PX,
    }

def diagram(prefix):
    r = radii()
    earth = f'{prefix}assets/hero/earth-watermark.webp?v=20261129a'
    er = r['earth']
    return f'''<svg viewBox="0 0 640 640" role="img" aria-hidden="true">
<circle data-ring="meo" cx="320" cy="320" r="{r['meo_mid']:.2f}" fill="none" stroke="#ffb703" stroke-width="{r['meo_w']:.2f}" stroke-opacity=".28"/>
<circle data-ring="geo" cx="320" cy="320" r="{r['geo']:.2f}" fill="none" stroke="#7a4ea3" stroke-width="3"/>
<circle data-ring="leo" cx="320" cy="320" r="{r['leo_out']:.2f}" fill="none" stroke="#0a4f78" stroke-width="7"/>
<circle data-ring="sso" cx="320" cy="320" r="{r['sso']:.2f}" fill="none" stroke="#1a7f4b" stroke-width="3"/>
<image href="{earth}" x="{320-er:.2f}" y="{320-er:.2f}" width="{2*er:.2f}" height="{2*er:.2f}" clip-path="circle(50% at 50% 50%)"/>
</svg>'''

def sketch():
    return '''<svg viewBox="0 0 420 180" role="img" aria-hidden="true">
<ellipse cx="210" cy="90" rx="150" ry="62" fill="none" stroke="#b8860b" stroke-width="3"/>
<circle cx="84" cy="90" r="16" fill="#2f6f9f"/>
</svg>'''

def main_html(lang, c, prefix):
    picks = ''.join(
        f'<button type="button" data-band="{bid}">{bid.upper()}</button>'
        for bid in ('leo', 'meo', 'geo', 'heo', 'sso')
    )
    bands = []
    for bid in ('leo', 'meo', 'geo', 'heo', 'sso'):
        name, para, examples = c['bands'][bid]
        extra = ''
        if bid == 'heo':
            extra = f'<figure class="ox-fig" dir="ltr">{sketch()}<figcaption>{e(c["sketch"])}</figcaption></figure>'
        bands.append(
            f'<section class="ox-band" id="{bid}"><h2>{e(name)} ({bid.upper()})</h2>'
            f'<p>{e(para)}</p><p><strong>{e(c["ex"])}:</strong> {e(examples)}</p>'
            f'{extra}<p class="fact-source">{e(c["src"])}: '
            f'<a href="{ESA}">ESA, Types of orbits</a></p></section>'
        )
    bands.append(
        f'<section class="ox-band" id="lagrange"><h2>{e(c["lag"])}</h2><p>{e(c["lagp"])}</p>'
        f'<p class="fact-source">{e(c["src"])}: <a href="{ESA}">ESA, Types of orbits</a> · '
        f'<a href="{NASA_L}">NASA, What is a Lagrange Point?</a></p></section>'
    )
    return (
        '<main id="solution">'
        '<section class="page-hero"><div class="hero-mark" aria-hidden="true"></div>'
        f'<div class="page-hero-content"><h1>{e(c["title"])}</h1><p>{e(c["lead"])}</p></div></section>'
        '<section class="ox">'
        f'<p class="ox-back"><a class="btn" href="Space.html#satmap">{e(c["back"])}</a></p>'
        f'<div class="ox-picks" role="group">{picks}</div>'
        f'<figure class="ox-fig" dir="ltr">{diagram(prefix)}</figure>'
        f'<p class="ox-note">{e(c["scale"])} '
        f'<a href="{NASA_R}">NASA, Earth Fact Sheet</a> · <a href="{ESA}">ESA, Types of orbits</a></p>'
        + ''.join(bands) +
        '</section></main>\n'
        '<script>(function(){var picks=document.querySelectorAll(".ox-picks button");'
        'function show(id){picks.forEach(function(b){b.setAttribute("aria-pressed",b.getAttribute("data-band")===id?"true":"false");});'
        'document.querySelectorAll("[data-ring]").forEach(function(el){el.classList.toggle("is-on",el.getAttribute("data-ring")===id);});'
        'document.querySelectorAll("section.ox-band").forEach(function(s){s.classList.toggle("is-on",s.id===id);});}'
        'picks.forEach(function(b){b.addEventListener("click",function(){show(b.getAttribute("data-band"));'
        'var s=document.getElementById(b.getAttribute("data-band"));if(s)s.scrollIntoView({block:"nearest"});});});'
        'var h=(location.hash||"").replace("#","");if(document.getElementById(h))show(h);else show("leo");})();</script>\n'
    )

def write_pages():
    for lang in ('en', 'fr', 'es', 'ar', 'it', 'he'):
        src = ROOT / ('Space.html' if lang == 'en' else f'{lang}/Space.html')
        text = src.read_text(encoding='utf-8')
        head, rest = text.split('<body', 1)
        head = head.replace('Space.html', 'Orbits_Explained.html')
        c = COPY[lang]
        head = re.sub(r'<title>.*?</title>', f'<title>{e(c["title"])}</title>', head, count=1)
        head = re.sub(r'(<meta name="description" content=")[^"]*', r'\1' + e(c['desc']), head, count=1)
        head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\1' + e(c['title']), head, count=1)
        head = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\1' + e(c['desc']), head, count=1)
        head = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', r'\1' + e(c['title']), head, count=1)
        head = re.sub(r'(<meta name="twitter:title" content=")[^"]*', r'\1' + e(c['title']), head, count=1)
        head = re.sub(r'(<meta name="twitter:description" content=")[^"]*', r'\1' + e(c['desc']), head, count=1)
        head = head.replace('<meta name="sp:type" content="hub">', '<meta name="sp:type" content="page">')
        body = '<body' + rest
        body = re.sub(r'class="[^"]*"', 'class="pranjay orbits-page toc-sub"', body, count=1)
        body = re.sub(r'<main\b.*?</main>', main_html(lang, c, '' if lang == 'en' else '../'), body, count=1, flags=re.S)
        body = re.sub(r'\n<script src="[^"]*sat-view\.js[^"]*" defer></script>', '', body)
        out = ROOT / ('Orbits_Explained.html' if lang == 'en' else f'{lang}/Orbits_Explained.html')
        out.write_text(head + body, encoding='utf-8')
        print('wrote', out.relative_to(ROOT))

def patch_site():
    n_badge = n_help = n_nav = n_mark = 0
    pages = list(ROOT.glob('*.html'))
    for lang in ('fr', 'es', 'ar', 'it', 'he'):
        pages += list((ROOT / lang).glob('*.html'))
    for p in pages:
        t = p.read_text(encoding='utf-8')
        o = t
        t2, k = re.subn(r'<span class="status-badge status-horizon">.*?</span>', '', t)
        n_badge += k
        t = t2
        if p.name == 'World_Map.html':
            if 'wm-hero has-video"><div class="hero-mark"' not in t:
                t = t.replace('<section class="wm-hero has-video">',
                              '<section class="wm-hero has-video"><div class="hero-mark" aria-hidden="true"></div>', 1)
                n_mark += 1
            t2, k = re.subn(r'<a class="sticky-help" href="[^"]*Ways_to_Help\.html">.*?</a>', '', t)
            n_help += k
            t = t2
        if p.name == 'Space.html':
            t2, k = re.subn(r'<li class="spn-cta nav-help"><a href="[^"]*Ways_to_Help\.html#donate"[^>]*>.*?</a></li>', '', t)
            n_nav += k
            t = t2
        t = t.replace('sat-view.js?v=20261129f', 'sat-view.js?v=20261129g')
        if t != o:
            p.write_text(t, encoding='utf-8')
    print('horizon badges removed', n_badge, 'world-map marks', n_mark, 'sticky removed', n_help, 'space nav removed', n_nav)

def sitemaps():
    block = (
        '  <url><loc>https://www.savingplanets.com/{loc}Orbits_Explained.html</loc>'
        '<xhtml:link rel="alternate" hreflang="en" href="https://www.savingplanets.com/Orbits_Explained.html"/>'
        '<xhtml:link rel="alternate" hreflang="fr" href="https://www.savingplanets.com/fr/Orbits_Explained.html"/>'
        '<xhtml:link rel="alternate" hreflang="es" href="https://www.savingplanets.com/es/Orbits_Explained.html"/>'
        '<xhtml:link rel="alternate" hreflang="ar" href="https://www.savingplanets.com/ar/Orbits_Explained.html"/>'
        '<xhtml:link rel="alternate" hreflang="it" href="https://www.savingplanets.com/it/Orbits_Explained.html"/>'
        '<xhtml:link rel="alternate" hreflang="he" href="https://www.savingplanets.com/he/Orbits_Explained.html"/>'
        '<xhtml:link rel="alternate" hreflang="x-default" href="https://www.savingplanets.com/Orbits_Explained.html"/>'
        '<lastmod>2026-11-29</lastmod></url>\n'
    )
    langs = {'en': '', 'fr': 'fr/', 'es': 'es/', 'ar': 'ar/', 'it': 'it/', 'he': 'he/'}
    for lang, loc in langs.items():
        p = ROOT / f'sitemap-{lang}.xml'
        t = p.read_text(encoding='utf-8')
        if 'Orbits_Explained.html' in t:
            continue
        needle = f'https://www.savingplanets.com/{loc}Space.html</loc>'
        i = t.find(needle)
        if i < 0:
            raise SystemExit('sitemap anchor missing ' + lang)
        line_end = t.find('\n', i)
        t = t[:line_end + 1] + block.format(loc=loc) + t[line_end + 1:]
        p.write_text(t, encoding='utf-8')
        print('sitemap', lang)

def notes():
    p = ROOT / 'NOTES.md'
    t = p.read_text(encoding='utf-8')
    extra = (
        '\n\nThe gold “On the horizon” sticker was the card status badge '
        '`<span class="status-badge status-horizon">`. `scripts/build-batch2.py` drew it when '
        '`assets/data/solutions.json` had `status` `horizon` and wrote “On the horizon” instead of “Active”, '
        'beside the hub tag. That data file marks two solutions: PRELUDE (ClearSpace) and LignoSat. '
        'The published cards also carried the same sticker on EnVision, ExoMars Rosalind Franklin, Plato, MMX and Titan, '
        'whose data status is `active`. The sticker is gone from every card in all six languages. '
        'The horizon paragraphs on those solution pages stay. A later badge rebuild skips the horizon sticker.\n\n'
        'Orbits explained (`Orbits_Explained.html`, six languages) is the full-size page for the satellite map’s '
        'LEO, MEO, GEO, HEO and SSO controls. Those controls are links to the matching section. '
        'The offset dotted HEO ellipse is gone from the satellite map; those markers sit on a path centered on Earth. '
        'The explainer draws LEO, MEO, GEO and SSO to scale with ESA altitudes and NASA’s volumetric mean Earth radius, 6,371 km. '
        'HEO is a labeled sketch, not one circle. Periods appear only where ESA states them: about 90 minutes for LEO, '
        'and 23 hours 56 minutes 4 seconds for GEO. The Space page’s top-nav Donate / Help item is omitted on `Space.html` only, '
        'including in `scripts/build-home-nav.py`, so a later nav rebuild does not put it back.\n'
    )
    if 'Orbits explained (`Orbits_Explained.html`' not in t:
        p.write_text(t + extra, encoding='utf-8')

if __name__ == '__main__':
    write_pages()
    patch_site()
    sitemaps()
    notes()
