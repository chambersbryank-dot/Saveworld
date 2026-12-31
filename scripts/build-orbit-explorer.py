#!/usr/bin/env python3
"""Orbit explorer for Space.html #satmap (Dec 13 2026, owner request): every satellite solution placed on the orbit it flies,
with LEO / MEO / GEO / HEO / sun-synchronous / L1-L2 lessons, in all six languages.

    python3 scripts/build-orbit-explorer.py            write assets/data/orbit-explorer.<lang>.json and the six Space pages
    python3 scripts/build-orbit-explorer.py --check    build in memory and print what would change

Inputs: assets/data/sat-view.<lang>.json (names, "what it does", pages and orbit-family texts, already translated and sourced,
built by scripts/build-sat-view.py) plus ORBITS below. Every orbit number in ORBITS comes from the official page named in
its 'src' (checked Dec 13 2026). Lap time, speed and laps per day are not stored: assets/orbit-explorer.js calculates them
from the height with Kepler's third law, unless a mission page states the lap time ('period'). Where a page gives no tilt
for a sun-synchronous orbit, the script works it out from the height (J2 formula) and the card says so.
Only the Space pages change; the other hubs keep the older widget (assets/sat-view.js).
"""
import html
import json
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
V = '20261219-map1'
E = lambda s: html.escape(s, quote=False)
EA = lambda s: html.escape(s, quote=True)

# ---------------------------------------------------------------------------------------------------------------------
# Orbit facts. alt = height above Earth in km (circular orbits). peri/apo = closest/farthest height above Earth in km,
# or from Earth's centre when 'centre' is set. inc = tilt to the equator in degrees. sso = sun-synchronous. time = local
# time at the equator crossing, dir = 'd' (southbound) or 'a' (northbound). lon = geostationary longitude (+E, -W).
# period = lap time stated by the source, in minutes. src = [(label, url), ...]
# ---------------------------------------------------------------------------------------------------------------------
ORBITS = {
 'landsat9': dict(alt=705, inc=98.2, sso=True, src=[('NASA, Landsat 9', 'https://science.nasa.gov/mission/landsat-9')]),
 's2c': dict(alt=786, inc=98.62, sso=True, time='10:30', dir='d',
             src=[('ESA, Sentinel-2 facts and figures', 'https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-2/Facts_and_figures'),
                  ('BELSPO, Sentinel-2C', 'https://eo.belspo.be/en/satellites-and-sensors/sentinel-2c')]),
 'nisar': dict(alt=747, inc=98.4, sso=True, time='06:00 / 18:00', src=[('NASA JPL, NISAR quick facts', 'https://nisar.jpl.nasa.gov/nisarmission')]),
 'biomass': dict(alt=666, inc=98, sso=True, time='06:00 / 18:00',
                 src=[('ESA, Biomass facts and figures', 'https://www.esa.int/Applications/Observing_the_Earth/FutureEO/Biomass/Facts_and_figures'),
                      ('ESA Earth Online, Biomass', 'https://earth.esa.int/eogateway/missions/biomass/description')]),
 'alos4': dict(alt=628, inc=97.9, sso=True, time='12:00', dir='d', src=[('JAXA EORC, ALOS-4', 'https://www.eorc.jaxa.jp/ALOS/en/alos-4/a4_about_e.htm')]),
 'smap': dict(alt=685, inc=98.1, sso=True, time='06:00 / 18:00',
              src=[('NASA JPL, SMAP quick facts', 'https://smap.jpl.nasa.gov/observatory/specifications'),
                   ('NASA JPL, SMAP launch press kit', 'https://www.jpl.nasa.gov/news/press_kits/smaplaunch.pdf')]),
 'pace': dict(alt=676.5, inc=98, sso=True, time='13:00', period=98.3,
              src=[('NASA, PACE orbit with swaths', 'https://science.nasa.gov/svs/pace-orbit-with-swaths-and-instrument-fields-of-view/')]),
 'swot': dict(alt=890.6, inc=77.6, src=[('AVISO+ (CNES), SWOT orbit', 'https://www.aviso.altimetry.fr/en/missions/current-missions/swot/orbit.html')]),
 's6': dict(alt=1336, inc=66, src=[('ESA, Sentinel-6 facts and figures', 'https://esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-6/Facts_and_figures')]),
 'eos06': dict(alt=740, inc=98.28, sso=True, time='12:00', dir='d',
               src=[('ISRO MOSDAC, Oceansat-3', 'https://www.mosdac.gov.in/node/2018'), ('eoPortal, Oceansat-3', 'https://www.eoportal.org/satellite-missions/oceansat-3')]),
 's3': dict(alt=814.5, inc=98.65, sso=True, time='10:00', dir='d',
            src=[('ESA, Sentinel-3 mission summary', 'https://sentiwiki.copernicus.eu/web/s3-mission')]),
 'icesat2': dict(alt=500, inc=92, src=[('NASA, ICESat-2 specifications', 'https://icesat-2.gsfc.nasa.gov/science/specs')]),
 'cryosat': dict(alt=717, inc=92, src=[('ESA, CryoSat', 'https://www.esa.int/missions/about-us/directorates/earth-observation-programmes/futureeo/cryosat')]),
 'aws': dict(alt=600, inc=97.79, sso=True,
             src=[('ESA, Arctic Weather Satellite facts and figures', 'https://www.esa.int/Applications/Observing_the_Earth/Meteorological_missions/Arctic_Weather_Satellite/Facts_and_figures'),
                  ('eoPortal, AWS', 'https://www.eoportal.org/satellite-missions/aws')]),
 'prefire': dict(alt=531, inc=97.5, sso=True, src=[('NASA Earthdata, PREFIRE', 'https://www.earthdata.nasa.gov/data/platforms/space-based-platforms/prefire')]),
 'oco2': dict(alt=705, inc=98.2, sso=True, time='13:30', dir='a', period=98.8,
              src=[('NASA, OCO-2 key facts', 'https://eospso.gsfc.nasa.gov/missions/orbiting-carbon-observatory-2'),
                   ('NASA JPL, OCO-2 launch press kit', 'https://www.jpl.nasa.gov/news/press_kits/oco2-launch-press-kit.pdf')]),
 'firesat': dict(alt=600, src=[('Gizmodo, FireSat constellation (2026)', 'https://gizmodo.com/how-a-new-satellite-constellation-is-rewriting-the-rules-of-early-wildfire-detection-2000813833')]),
 'suomi-npp': dict(alt=833, inc=98.79, sso=True, time='13:30', dir='a', period=101.44,
                   src=[('NOAA OSPO, JPSS status', 'https://ospo.noaa.gov/Operations/JPSS/status.html')]),
 'noaa-20': dict(alt=833, inc=98.79, sso=True, time='13:30', dir='a', period=101.44,
                 src=[('NOAA OSPO, JPSS status', 'https://ospo.noaa.gov/Operations/JPSS/status.html')]),
 'noaa-21': dict(alt=833, inc=98.79, sso=True, time='13:30', dir='a', period=101.44,
                 src=[('NOAA OSPO, JPSS status', 'https://ospo.noaa.gov/Operations/JPSS/status.html')]),
 'neossat': dict(alt=800, sso=True, period=100, time='06:00 / 18:00',
                 src=[('Canadian Space Agency, NEOSSat', 'https://www.asc-csa.gc.ca/eng/satellites/neossat'),
                      ('Canadian Space Agency, NEOSSat guest observer programme', 'https://www.asc-csa.gc.ca/eng/funding-programs/funding-opportunities/ao/2019-neossat-science-guest-observation-cycle-1.asp')]),
 'galileo': dict(alt=23222, inc=56, src=[('ESA, Galileo satellites', 'https://www.esa.int/Applications/Satellite_navigation/Galileo/Galileo_satellites')]),
 'hubble': dict(alt=525, inc=28.5, period=95,
                src=[('NASA, Interactive orbiting Hubble', 'https://science.nasa.gov/mission/hubble/multimedia/online-activities/interactive-orbiting-hubble'),
                     ('NASA, Hubble facts for the 25th anniversary', 'https://science.nasa.gov/missions/hubble/a-nasa-refresher-on-hubble-facts-for-the-25th-anniversary')]),
 'goes19': dict(geo=True, lon=-75.2, src=[('NOAA NESDIS, GOES-19 now operational as GOES East', 'https://www.nesdis.noaa.gov/news/noaas-goes-19-now-operational-goes-east-providing-critical-new-data-forecasters')]),
 'insat': dict(geo=True, lon=82, src=[('ISRO MOSDAC, INSAT-3DS', 'https://www.mosdac.gov.in/node/889')]),
 'mtg': dict(geo=True, lon=0, src=[('EUMETSAT, Meteosat series', 'https://www.eumetsat.int/our-satellites/meteosat-series')]),
 'tempo': dict(geo=True, lon=-91, src=[('NASA Earthdata, TEMPO', 'https://www.earthdata.nasa.gov/data/instruments/tempo?level=2')]),
 'chandra': dict(peri=16000, apo=133000, period=64 * 60 + 18, src=[('Chandra X-ray Center, orbit FAQ', 'https://chandra.si.edu/resources/faq/chandra/chandra-40.html')]),
 'tess': dict(peri=108000, apo=376000, centre=True, period=13.7 * 1440,
              src=[('NASA HEASARC, What is TESS?', 'https://heasarc.gsfc.nasa.gov/docs/tess/what-is-tess.html'), ('MIT, TESS science', 'https://tess.mit.edu/science')]),
}
LPOINT = {'l1': 'https://science.nasa.gov/resource/what-is-a-lagrange-point/', 'l2': 'https://science.nasa.gov/mission/webb/orbit/'}

# J2 sun-synchronous tilt for a circular orbit (degrees). Only used where the source gives no tilt.
MU, RE, J2 = 398600.4418, 6378.137, 1.08263e-3
def sso_inc(alt):
    a = RE + alt
    n = math.sqrt(MU / a ** 3)
    rate = 2 * math.pi / (365.2422 * 86400)
    return math.degrees(math.acos(-rate / (1.5 * J2 * n * (RE / a) ** 2)))

# ---------------------------------------------------------------------------------------------------------------------
# Interface text. Every string: en, fr, es, ar (Modern Standard Arabic), it, he.
# ---------------------------------------------------------------------------------------------------------------------
def T(en, fr, es, ar, it, he):
    return dict(en=en, fr=fr, es=es, ar=ar, it=it, he=he)

UI = {
 'kicker': T('Orbit explorer', 'Explorateur d’orbites', 'Explorador de órbitas', 'مستكشف المدارات', 'Esploratore di orbite', 'סייר המסלולים'),
 'title': T('Which orbit does each satellite fly?', 'Sur quelle orbite vole chaque satellite ?', '¿En qué órbita vuela cada satélite?', 'في أي مدار يدور كل قمر صناعي؟', 'Su quale orbita vola ogni satellite?', 'באיזה מסלול טס כל לוויין?'),
 'lead': T('Every satellite solution on this site, placed on the orbit it actually flies. Pick one to see its height, speed and path, then learn why satellites use that orbit.',
           'Chaque solution satellitaire de ce site, placée sur l’orbite qu’elle suit réellement. Choisissez-en une pour voir son altitude, sa vitesse et sa trajectoire, puis découvrez pourquoi les satellites utilisent cette orbite.',
           'Cada solución satelital de este sitio, situada en la órbita que realmente recorre. Elige una para ver su altura, su velocidad y su trayectoria, y descubre por qué los satélites usan esa órbita.',
           'كل حلّ يعتمد على الأقمار الصناعية في هذا الموقع، موضوعًا على المدار الذي يسلكه فعلًا. اختر واحدًا لترى ارتفاعه وسرعته ومساره، ثم تعرّف على سبب استخدام الأقمار الصناعية لذلك المدار.',
           'Ogni soluzione satellitare di questo sito, collocata sull’orbita che percorre davvero. Scegline una per vederne quota, velocità e traiettoria, poi scopri perché i satelliti usano quell’orbita.',
           'כל פתרון לווייני באתר, ממוקם על המסלול שבו הוא באמת טס. בחרו אחד כדי לראות את הגובה, המהירות והמסלול שלו, ואז גלו למה לוויינים משתמשים במסלול הזה.'),
 'search': T('Find a satellite or mission', 'Trouver un satellite ou une mission', 'Buscar un satélite o una misión', 'ابحث عن قمر صناعي أو مهمة', 'Cerca un satellite o una missione', 'חיפוש לוויין או משימה'),
 'noMatch': T('No satellite matches that name yet.', 'Aucun satellite ne correspond à ce nom pour l’instant.', 'Ningún satélite coincide con ese nombre todavía.', 'لا يوجد قمر صناعي بهذا الاسم حتى الآن.', 'Nessun satellite corrisponde ancora a questo nome.', 'עדיין אין לוויין בשם הזה.'),
 'groups': T('Satellite groups', 'Groupes de satellites', 'Grupos de satélites', 'مجموعات الأقمار الصناعية', 'Gruppi di satelliti', 'קבוצות לוויינים'),
 'views': T('Map views', 'Vues de la carte', 'Vistas del mapa', 'طرق عرض الخريطة', 'Viste della mappa', 'תצוגות המפה'),
 'vNear': T('Near Earth', 'Près de la Terre', 'Cerca de la Tierra', 'قرب الأرض', 'Vicino alla Terra', 'קרוב לכדור הארץ'),
 'vNearSub': T('LEO to GEO', 'De LEO à GEO', 'De LEO a GEO', 'من LEO إلى GEO', 'Da LEO a GEO', 'מ-LEO עד GEO'),
 'vHigh': T('High orbits', 'Orbites hautes', 'Órbitas altas', 'المدارات العالية', 'Orbite alte', 'מסלולים גבוהים'),
 'vHighSub': T('HEO and the Moon', 'HEO et la Lune', 'HEO y la Luna', 'HEO والقمر', 'HEO e la Luna', 'HEO והירח'),
 'vSun': T('Sun–Earth line', 'Axe Soleil–Terre', 'Línea Sol–Tierra', 'خط الشمس والأرض', 'Asse Sole–Terra', 'קו השמש–כדור הארץ'),
 'vSunSub': T('L1 and L2', 'L1 et L2', 'L1 y L2', 'L1 وL2', 'L1 e L2', 'L1 ו-L2'),
 'scaleRead': T('Readable scale', 'Échelle lisible', 'Escala legible', 'مقياس مقروء', 'Scala leggibile', 'קנה מידה קריא'),
 'scaleTrue': T('True scale', 'Échelle réelle', 'Escala real', 'المقياس الحقيقي', 'Scala reale', 'קנה מידה אמיתי'),
 'noteRead': T('Readable scale stretches the low orbits so you can tell them apart. Switch to true scale to see real distances.',
               'L’échelle lisible étire les orbites basses pour qu’on puisse les distinguer. Passez à l’échelle réelle pour voir les vraies distances.',
               'La escala legible estira las órbitas bajas para poder distinguirlas. Cambia a escala real para ver las distancias verdaderas.',
               'يمدّ المقياس المقروء المدارات المنخفضة حتى يمكن التمييز بينها. انتقل إلى المقياس الحقيقي لترى المسافات الفعلية.',
               'La scala leggibile allarga le orbite basse per poterle distinguere. Passa alla scala reale per vedere le distanze vere.',
               'קנה המידה הקריא מותח את המסלולים הנמוכים כדי שאפשר יהיה להבחין ביניהם. עברו לקנה מידה אמיתי כדי לראות את המרחקים האמיתיים.'),
 'noteTrue': T('True scale: Earth and every orbit are drawn at their real sizes. Low orbits hug the planet.',
               'Échelle réelle : la Terre et chaque orbite sont dessinées à leur vraie taille. Les orbites basses frôlent la planète.',
               'Escala real: la Tierra y cada órbita se dibujan a su tamaño real. Las órbitas bajas casi rozan el planeta.',
               'المقياس الحقيقي: تُرسم الأرض وكل مدار بأحجامها الفعلية. المدارات المنخفضة تكاد تلامس الكوكب.',
               'Scala reale: la Terra e ogni orbita sono disegnate alle loro dimensioni vere. Le orbite basse sfiorano il pianeta.',
               'קנה מידה אמיתי: כדור הארץ וכל מסלול מצוירים בגודלם האמיתי. המסלולים הנמוכים צמודים כמעט לכוכב.'),
 'spread': T('Each orbit’s tilt is real. Where it crosses the equator is spread out so the paths don’t overlap.',
             'L’inclinaison de chaque orbite est réelle. Le point où elle croise l’équateur est réparti pour que les trajectoires ne se superposent pas.',
             'La inclinación de cada órbita es real. El punto donde cruza el ecuador se reparte para que las trayectorias no se superpongan.',
             'ميل كل مدار حقيقي. أما نقطة عبوره لخط الاستواء فموزّعة حتى لا تتداخل المسارات.',
             'L’inclinazione di ogni orbita è reale. Il punto in cui attraversa l’equatore è distribuito perché le traiettorie non si sovrappongano.',
             'הנטייה של כל מסלול אמיתית. הנקודה שבה הוא חוצה את קו המשווה מפוזרת כדי שהמסלולים לא יחפפו.'),
 'noteHigh': T('Drawn to scale, seen from above the orbit. The Moon’s path is shown for comparison.',
               'Dessin à l’échelle, vu au-dessus de l’orbite. La trajectoire de la Lune sert de comparaison.',
               'Dibujado a escala, visto desde arriba de la órbita. La trayectoria de la Luna sirve de comparación.',
               'مرسوم بالمقياس الحقيقي ومن فوق المدار. يظهر مسار القمر للمقارنة.',
               'Disegnato in scala, visto dall’alto dell’orbita. Il percorso della Luna è mostrato per confronto.',
               'מצויר בקנה מידה, במבט מעל המסלול. מסלול הירח מוצג להשוואה.'),
 'noteSun': T('Not to scale. L1 and L2 are each about 1.5 million km from Earth, about four times farther than the Moon.',
              'Pas à l’échelle. L1 et L2 sont chacun à environ 1,5 million de km de la Terre, environ quatre fois plus loin que la Lune.',
              'No está a escala. L1 y L2 están cada uno a unos 1,5 millones de km de la Tierra, unas cuatro veces más lejos que la Luna.',
              'ليس بالمقياس الحقيقي. تبعد كلٌّ من L1 وL2 نحو 1.5 مليون كم عن الأرض، أي نحو أربعة أضعاف بُعد القمر.',
              'Non in scala. L1 e L2 distano ciascuno circa 1,5 milioni di km dalla Terra, circa quattro volte più della Luna.',
              'לא בקנה מידה. L1 ו-L2 נמצאות כל אחת כ-1.5 מיליון ק״מ מכדור הארץ, בערך פי ארבעה מהמרחק לירח.'),
 'play': T('Play motion', 'Lancer le mouvement', 'Iniciar movimiento', 'تشغيل الحركة', 'Avvia il movimento', 'הפעלת התנועה'),
 'pause': T('Pause motion', 'Mettre en pause', 'Pausar movimiento', 'إيقاف الحركة مؤقتًا', 'Metti in pausa', 'השהיית התנועה'),
 'clockMin': T('1 second here = {n} minutes in orbit', '1 seconde ici = {n} minutes en orbite', '1 segundo aquí = {n} minutos en órbita', 'ثانية واحدة هنا = {n} دقائق في المدار', '1 secondo qui = {n} minuti in orbita', 'שנייה אחת כאן = {n} דקות במסלול'),
 'clockHour': T('1 second here = {n} hours in orbit', '1 seconde ici = {n} heures en orbite', '1 segundo aquí = {n} horas en órbita', 'ثانية واحدة هنا = {n} ساعات في المدار', '1 secondo qui = {n} ore in orbita', 'שנייה אחת כאן = {n} שעות במסלול'),
 'pick': T('Pick a satellite on the map, in a group or in the search box.', 'Choisissez un satellite sur la carte, dans un groupe ou dans la recherche.', 'Elige un satélite en el mapa, en un grupo o en el buscador.', 'اختر قمرًا صناعيًا من الخريطة أو من إحدى المجموعات أو من مربع البحث.', 'Scegli un satellite sulla mappa, in un gruppo o nella ricerca.', 'בחרו לוויין במפה, בקבוצה או בתיבת החיפוש.'),
 'count': T('Satellites in this view: {n}', 'Satellites dans cette vue : {n}', 'Satélites en esta vista: {n}', 'عدد الأقمار الصناعية في هذا العرض: {n}', 'Satelliti in questa vista: {n}', 'לוויינים בתצוגה הזו: {n}'),
 'fOrbit': T('Orbit', 'Orbite', 'Órbita', 'المدار', 'Orbita', 'מסלול'),
 'fAlt': T('Height above Earth', 'Altitude', 'Altura sobre la Tierra', 'الارتفاع عن سطح الأرض', 'Quota sopra la Terra', 'גובה מעל כדור הארץ'),
 'fRange': T('Closest and farthest', 'Point le plus proche et le plus lointain', 'Punto más cercano y más lejano', 'أقرب نقطة وأبعد نقطة', 'Punto più vicino e più lontano', 'הנקודה הקרובה והרחוקה'),
 'fRangeC': T('From Earth’s centre, closest and farthest', 'Depuis le centre de la Terre, au plus près et au plus loin', 'Desde el centro de la Tierra, lo más cerca y lo más lejos', 'من مركز الأرض، أقرب نقطة وأبعد نقطة', 'Dal centro della Terra, il punto più vicino e il più lontano', 'ממרכז כדור הארץ, הנקודה הקרובה והרחוקה'),
 'fInc': T('Tilt to the equator', 'Inclinaison sur l’équateur', 'Inclinación respecto al ecuador', 'الميل عن خط الاستواء', 'Inclinazione sull’equatore', 'נטייה ביחס לקו המשווה'),
 'fPeriod': T('One lap takes', 'Durée d’un tour', 'Una vuelta dura', 'مدة الدورة الواحدة', 'Un giro dura', 'הקפה אחת נמשכת'),
 'fSpeed': T('Speed', 'Vitesse', 'Velocidad', 'السرعة', 'Velocità', 'מהירות'),
 'fLaps': T('Laps per day', 'Tours par jour', 'Vueltas por día', 'عدد الدورات يوميًا', 'Giri al giorno', 'הקפות ביום'),
 'fTime': T('Crosses the equator at (local time)', 'Passage à l’équateur (heure locale)', 'Cruza el ecuador a las (hora local)', 'يعبر خط الاستواء في (بالتوقيت المحلي)', 'Attraversa l’equatore alle (ora locale)', 'חוצה את קו המשווה בשעה (שעה מקומית)'),
 'fLon': T('Parked above', 'Placé au-dessus de', 'Situado sobre', 'يتمركز فوق', 'Posizionato sopra', 'ממוקם מעל'),
 'fDist': T('Distance from Earth', 'Distance de la Terre', 'Distancia a la Tierra', 'المسافة عن الأرض', 'Distanza dalla Terra', 'מרחק מכדור הארץ'),
 'geoStays': T('It turns with Earth, so it stays above the same spot on the equator.', 'Elle tourne avec la Terre et reste donc au-dessus du même point de l’équateur.', 'Gira con la Tierra, así que se mantiene sobre el mismo punto del ecuador.', 'يدور مع الأرض، لذلك يبقى فوق النقطة نفسها على خط الاستواء.', 'Gira con la Terra, quindi resta sopra lo stesso punto dell’equatore.', 'הוא מסתובב יחד עם כדור הארץ, ולכן נשאר מעל אותה נקודה בקו המשווה.'),
 'lpoint': T('It loops around this point and keeps pace with Earth as Earth circles the Sun.', 'Il tourne autour de ce point et suit le rythme de la Terre autour du Soleil.', 'Da vueltas alrededor de este punto y sigue el ritmo de la Tierra alrededor del Sol.', 'يدور حول هذه النقطة ويواكب الأرض في دورانها حول الشمس.', 'Gira attorno a questo punto e tiene il passo della Terra intorno al Sole.', 'הוא חג סביב הנקודה הזו ושומר על קצב כדור הארץ בהקפתו את השמש.'),
 'lpDist': T('≈ 1.5 million km', '≈ 1,5 million de km', '≈ 1,5 millones de km', '≈ 1.5 مليون كم', '≈ 1,5 milioni di km', '≈ 1.5 מיליון ק״מ'),
 'planned': T('Planned', 'Prévu', 'Previsto', 'مُخطَّط', 'Previsto', 'מתוכנן'),
 'cruise': T('On its way. It does not orbit Earth.', 'En route. Il ne tourne pas autour de la Terre.', 'En camino. No orbita la Tierra.', 'في طريقه. لا يدور حول الأرض.', 'In viaggio. Non orbita attorno alla Terra.', 'בדרך. הוא אינו מקיף את כדור הארץ.'),
 'read': T('Open the solution page', 'Ouvrir la page de la solution', 'Abrir la página de la solución', 'افتح صفحة الحل', 'Apri la pagina della soluzione', 'לדף הפתרון'),
 'src': T('Orbit figures:', 'Chiffres de l’orbite :', 'Datos de la órbita:', 'أرقام المدار:', 'Dati dell’orbita:', 'נתוני המסלול:'),
 'calc': T('Lap time, speed and laps per day are calculated from the height with Kepler’s third law.',
           'La durée d’un tour, la vitesse et le nombre de tours par jour sont calculés à partir de l’altitude avec la troisième loi de Kepler.',
           'La duración de la vuelta, la velocidad y las vueltas por día se calculan a partir de la altura con la tercera ley de Kepler.',
           'تُحسب مدة الدورة والسرعة وعدد الدورات اليومية من الارتفاع باستخدام قانون كبلر الثالث.',
           'Durata del giro, velocità e giri al giorno sono calcolati dalla quota con la terza legge di Keplero.',
           'משך ההקפה, המהירות ומספר ההקפות ביום מחושבים מהגובה בעזרת החוק השלישי של קפלר.'),
 'calcInc': T('Tilt calculated for a sun-synchronous orbit at this height.', 'Inclinaison calculée pour une orbite héliosynchrone à cette altitude.', 'Inclinación calculada para una órbita heliosíncrona a esta altura.', 'الميل محسوب لمدار متزامن مع الشمس عند هذا الارتفاع.', 'Inclinazione calcolata per un’orbita eliosincrona a questa quota.', 'הנטייה חושבה עבור מסלול סינכרוני-שמש בגובה הזה.'),
 'south': T('southbound', 'vers le sud', 'hacia el sur', 'باتجاه الجنوب', 'verso sud', 'בכיוון דרום'),
 'north': T('northbound', 'vers le nord', 'hacia el norte', 'باتجاه الشمال', 'verso nord', 'בכיוון צפון'),
 'lonE': T('{n}° E', '{n}° E', '{n}° E', '{n}° شرقًا', '{n}° E', '{n}° מזרח'),
 'lonW': T('{n}° W', '{n}° O', '{n}° O', '{n}° غربًا', '{n}° O', '{n}° מערב'),
 'km': T('km', 'km', 'km', 'كم', 'km', 'ק״מ'),
 'kms': T('km/s', 'km/s', 'km/s', 'كم/ث', 'km/s', 'ק״מ/ש׳'),
 'min': T('min', 'min', 'min', 'دقيقة', 'min', 'דק׳'),
 'h': T('h', 'h', 'h', 'ساعة', 'h', 'שע׳'),
 'days': T('days', 'jours', 'días', 'يومًا', 'giorni', 'ימים'),
 'earth': T('Earth', 'Terre', 'Tierra', 'الأرض', 'Terra', 'כדור הארץ'),
 'moon': T('Moon', 'Lune', 'Luna', 'القمر', 'Luna', 'הירח'),
 'sun': T('Sun', 'Soleil', 'Sol', 'الشمس', 'Sole', 'השמש'),
 'moonPath': T('Moon’s path', 'Orbite de la Lune', 'Órbita de la Luna', 'مدار القمر', 'Orbita della Luna', 'מסלול הירח'),
 'canvas': T('Diagram of Earth and the orbits of the satellites in this view. The same facts are in the card and in the table below.',
             'Schéma de la Terre et des orbites des satellites de cette vue. Les mêmes informations sont dans la fiche et dans le tableau ci-dessous.',
             'Diagrama de la Tierra y de las órbitas de los satélites de esta vista. Los mismos datos están en la ficha y en la tabla de abajo.',
             'رسم للأرض ولمدارات الأقمار الصناعية في هذا العرض. المعلومات نفسها موجودة في البطاقة وفي الجدول أدناه.',
             'Schema della Terra e delle orbite dei satelliti in questa vista. Le stesse informazioni sono nella scheda e nella tabella qui sotto.',
             'תרשים של כדור הארץ ושל המסלולים של הלוויינים בתצוגה הזו. אותם נתונים מופיעים בכרטיס ובטבלה שלמטה.'),
 'lessonsH': T('The orbit families', 'Les familles d’orbites', 'Las familias de órbitas', 'عائلات المدارات', 'Le famiglie di orbite', 'משפחות המסלולים'),
 'lessonsLead': T('Each family trades height, speed and view. Pick one to see what it is good for and which of our satellites use it.',
                  'Chaque famille fait un compromis entre altitude, vitesse et champ de vue. Choisissez-en une pour voir à quoi elle sert et quels satellites du site l’utilisent.',
                  'Cada familia equilibra altura, velocidad y vista. Elige una para ver para qué sirve y qué satélites del sitio la usan.',
                  'كل عائلة توازن بين الارتفاع والسرعة ومدى الرؤية. اختر إحداها لترى فيمَ تُستخدم وأيّ أقمار الموقع تسلكها.',
                  'Ogni famiglia bilancia quota, velocità e visuale. Scegline una per vedere a cosa serve e quali satelliti del sito la usano.',
                  'כל משפחה מאזנת בין גובה, מהירות ושדה ראייה. בחרו אחת כדי לראות למה היא טובה ואילו לוויינים מהאתר משתמשים בה.'),
 'typLap': T('At {h} a lap takes about {p}, calculated with Kepler’s third law.', 'À {h}, un tour dure environ {p}, d’après la troisième loi de Kepler.', 'A {h}, una vuelta dura unos {p}, según la tercera ley de Kepler.', 'على ارتفاع {h} تستغرق الدورة نحو {p}، وفق قانون كبلر الثالث.', 'A {h} un giro dura circa {p}, secondo la terza legge di Keplero.', 'בגובה {h} הקפה נמשכת כ-{p}, לפי החוק השלישי של קפלר.'),
 'usedBy': T('Our satellites in this orbit:', 'Nos satellites sur cette orbite :', 'Nuestros satélites en esta órbita:', 'أقمارنا الصناعية في هذا المدار:', 'I nostri satelliti su questa orbita:', 'הלוויינים שלנו במסלול הזה:'),
 'onWay': T('On the way to other worlds', 'En route vers d’autres mondes', 'Rumbo a otros mundos', 'في الطريق إلى عوالم أخرى', 'In viaggio verso altri mondi', 'בדרך לעולמות אחרים'),
 'tableCap': T('All satellites and their orbits', 'Tous les satellites et leurs orbites', 'Todos los satélites y sus órbitas', 'جميع الأقمار الصناعية ومداراتها', 'Tutti i satelliti e le loro orbite', 'כל הלוויינים והמסלולים שלהם'),
 'colSat': T('Satellite', 'Satellite', 'Satélite', 'القمر الصناعي', 'Satellite', 'לוויין'),
 'credit': T('Orbit figures come from each mission’s official page, linked in its card. Orbit families: ESA, Types of orbits. Earth: NASA Visible Earth, Blue Marble Next Generation. Nothing here is a live position.',
             'Les chiffres d’orbite viennent de la page officielle de chaque mission, en lien dans sa fiche. Familles d’orbites : ESA, Types of orbits. Terre : NASA Visible Earth, Blue Marble Next Generation. Rien ici n’est une position en direct.',
             'Los datos de órbita vienen de la página oficial de cada misión, enlazada en su ficha. Familias de órbitas: ESA, Types of orbits. Tierra: NASA Visible Earth, Blue Marble Next Generation. Nada aquí es una posición en vivo.',
             'أرقام المدارات مأخوذة من الصفحة الرسمية لكل مهمة، والرابط في بطاقتها. عائلات المدارات: ESA، Types of orbits. الأرض: NASA Visible Earth، Blue Marble Next Generation. لا شيء هنا موقع مباشر.',
             'I dati delle orbite vengono dalla pagina ufficiale di ogni missione, collegata nella sua scheda. Famiglie di orbite: ESA, Types of orbits. Terra: NASA Visible Earth, Blue Marble Next Generation. Nulla qui è una posizione in tempo reale.',
             'נתוני המסלולים לקוחים מהדף הרשמי של כל משימה, המקושר בכרטיס שלה. משפחות המסלולים: ESA, Types of orbits. כדור הארץ: NASA Visible Earth, Blue Marble Next Generation. שום דבר כאן אינו מיקום חי.'),
 'hero': T('Pick any satellite below to see the orbit it flies, from low Earth orbit out to geostationary and beyond. Nothing on the map is a live position.',
           'Choisissez un satellite ci-dessous pour voir l’orbite qu’il suit, de l’orbite basse jusqu’à l’orbite géostationnaire et au-delà. Rien sur la carte n’est une position en direct.',
           'Elige un satélite abajo para ver la órbita que recorre, desde la órbita baja hasta la geoestacionaria y más allá. Nada en el mapa es una posición en vivo.',
           'اختر أي قمر صناعي أدناه لترى المدار الذي يسلكه، من المدار الأرضي المنخفض إلى المدار الثابت بالنسبة للأرض وما بعده. لا شيء على الخريطة موقع مباشر.',
           'Scegli un satellite qui sotto per vedere l’orbita che percorre, dall’orbita bassa fino a quella geostazionaria e oltre. Nulla sulla mappa è una posizione in tempo reale.',
           'בחרו לוויין למטה כדי לראות באיזה מסלול הוא טס, ממסלול נמוך ועד מסלול גיאוסטציונרי ומעבר לו. שום דבר במפה אינו מיקום חי.'),
}
# The hero sentence this build replaces (one per language, from the Dec 13 2026 pages).
OLD_HERO = {
 'en': 'Each icon shows the orbit its mission uses, from low Earth orbit on the inner ring out to geostationary and highly elliptical. Distances aren&#x27;t to scale, and nothing here is a live position.',
 'fr': 'Chaque icône montre l’orbite qu’utilise sa mission, de l’orbite basse sur l’anneau intérieur jusqu’à l’orbite géostationnaire et aux orbites très elliptiques.',
 'es': 'Cada icono muestra la órbita que usa su misión, desde la órbita baja en el anillo interior hasta la geoestacionaria y las muy elípticas.',
 'ar': 'كل أيقونة تُظهر المدار الذي تستخدمه مهمتها، من المدار الأرضي المنخفض على الحلقة الداخلية إلى المدار الثابت جغرافيًا والمدارات شديدة الإهليلجية.',
 'it': 'Ogni icona mostra l’orbita usata dalla sua missione, dall’orbita bassa sull’anello interno fino a quella geostazionaria e a quelle molto ellittiche.',
 'he': 'כל סמל מראה את המסלול שהמשימה משתמשת בו, ממסלול נמוך על הטבעת הפנימית ועד למסלול גיאוסטציונרי ולמסלולים אליפטיים מאוד.',
}
CHIPS = ['all', 'weather', 'land', 'ocean', 'ice', 'fire', 'defense', 'science', 'beyond']
LESSONS = ['leo', 'meo', 'geo', 'heo', 'sso', 'lp', 'beyond']
LESSON_LAP = {'leo': 700, 'meo': 23222, 'geo': 35786, 'sso': 800}


def page_path(lang, page):
    return page if lang == 'en' else f'{lang}/{page}'


# Orbit Explorer-specific mission summaries. Keep the weather mission distinct from its solar instrument.
# The shared satellite-view catalogue has a separate mission-page-derived summary.
GOES19_EXPLORER = {
    'en': ('GOES-19 (NOAA)', 'NOAA’s GOES-19 monitors Earth’s weather from geostationary orbit, including storms and cloud systems. Its separate CCOR-1 coronagraph observes the Sun’s corona to support space-weather monitoring.'),
    'fr': ('GOES-19 (NOAA)', 'GOES-19 de la NOAA surveille la météo terrestre depuis une orbite géostationnaire, notamment les tempêtes et les systèmes nuageux. Son coronographe CCOR-1 observe séparément la couronne solaire pour contribuer à la surveillance de la météo spatiale.'),
    'es': ('GOES-19 (NOAA)', 'GOES-19 de la NOAA vigila el tiempo terrestre desde una órbita geoestacionaria, incluidas las tormentas y los sistemas nubosos. Su coronógrafo CCOR-1 observa por separado la corona solar para contribuir a la vigilancia del clima espacial.'),
    'ar': ('GOES-19 (NOAA)', 'يرصد القمر GOES-19 التابع للإدارة الوطنية للمحيطات والغلاف الجوي طقس الأرض من مدار ثابت بالنسبة إلى الأرض، بما في ذلك العواصف والأنظمة السحابية. ويرصد جهاز تصوير الإكليل الشمسي CCOR-1 إكليل الشمس بصورة منفصلة للمساعدة في مراقبة طقس الفضاء.'),
    'it': ('GOES-19 (NOAA)', 'GOES-19 della NOAA monitora il meteo terrestre da un’orbita geostazionaria, comprese le tempeste e i sistemi nuvolosi. Il suo coronografo CCOR-1 osserva separatamente la corona solare per contribuire al monitoraggio della meteorologia spaziale.'),
    'he': ('GOES-19 (NOAA)', 'הלוויין GOES-19 של NOAA מנטר את מזג האוויר בכדור הארץ ממסלול גאוסטציונרי, כולל סערות ומערכות עננים. מכשיר הקורונוגרף CCOR-1 שעליו צופה בנפרד בעטרת השמש כדי לסייע בניטור מזג האוויר בחלל.'),
}


def build_data(lang):
    sv = json.load(open(f'assets/data/sat-view.{lang}.json', encoding='utf8'))
    sats = []
    for s in sv['sats']:
        o = dict(ORBITS.get(s['id'], {}))
        reg = s['regime']
        if o.get('geo'):
            reg = 'geo'
        if s['regime'] == 'sso':
            reg = 'leo'
        rec = dict(id=s['id'], name=s['name'], fn=s['fn'], page=s['page'], agency=s.get('agency', ''), does=s['does'],
                   when=s.get('when', ''), reg=reg)
        if s['id'] == 'goes19':
            rec['name'], rec['does'] = GOES19_EXPLORER[lang]
        if reg in ('leo', 'meo'):
            assert 'alt' in o, s['id']
            rec['alt'] = o['alt']
            if 'inc' in o:
                rec['inc'] = o['inc']
            elif o.get('sso'):
                rec['inc'] = round(sso_inc(o['alt']), 1)
                rec['incCalc'] = True
            if o.get('sso'):
                rec['sso'] = True
        elif reg == 'geo':
            rec['lon'] = o['lon']
        elif reg == 'heo':
            rec['peri'], rec['apo'] = o['peri'], o['apo']
            if o.get('centre'):
                rec['centre'] = True
        for k in ('time', 'dir', 'period'):
            if k in o:
                rec[k] = o[k]
        if reg in ('l1', 'l2'):
            o.setdefault('src', [('NASA, What is a Lagrange point?', LPOINT['l1'])] + ([('NASA, Webb’s orbit', LPOINT['l2'])] if reg == 'l2' else []))
        if 'src' in o:
            rec['src'] = [dict(t=a, u=b) for a, b in o['src']]
        sats.append(rec)
    missing = [s['id'] for s in sats if s['reg'] in ('leo', 'meo', 'geo', 'heo') and 'src' not in s]
    assert not missing, missing
    ui = {k: v[lang] for k, v in UI.items()}
    for k in ('all', 'weather', 'land', 'ocean', 'ice', 'fire', 'defense', 'science', 'beyond', 'lagrange', 'does'):
        ui['c_' + k] = sv['ui'][k]
    with open(os.path.join(os.path.dirname(__file__), 'orbit-explorer-guided.json'), encoding='utf8') as source:
        guided = json.load(source)[lang]
    return dict(lang=lang, ui=ui, bands=sv['bands'], sats=sats, guidedLesson=guided)


def fmt_num(lang, x, nd=0):
    s = f'{x:,.{nd}f}'
    if lang in ('fr',):
        s = s.replace(',', ' ').replace('.', ',')
    elif lang in ('es', 'it'):
        s = s.replace(',', '.') if nd == 0 else s.replace(',', 'X').replace('.', ',').replace('X', '.')
    return s


def period_min(alt):
    a = RE + alt
    return 2 * math.pi * math.sqrt(a ** 3 / MU) / 60


def fmt_period(lang, m):
    u = UI
    if m < 120:
        return f'{fmt_num(lang, m)} {u["min"][lang]}'
    if m < 72 * 60:
        h, mm = divmod(round(m), 60)
        return f'{h} {u["h"][lang]} {mm} {u["min"][lang]}'
    return f'{fmt_num(lang, m / 1440, 1)} {u["days"][lang]}'


def section(lang, data, old_block):
    ui, pre = data['ui'], ('' if lang == 'en' else '../')
    U = lambda k: E(ui[k])
    bands = data['bands']
    # reuse the translated, sourced pieces of the old widget: the Europa Clipper journey, the Lagrange explainer, the credit line
    cruise = re.search(r'<section class="sat-cruise".*?</section>', old_block, re.S).group(0).replace(' hidden ', ' ').replace(' hidden>', '>')
    lagr = re.search(r'<div class="sat-explain" id="lagrange-explainer">.*?</p></div>', old_block, re.S).group(0)
    scale = re.search(r'<p class="sat-scale">.*?</p>', old_block, re.S).group(0)
    chips = ''.join(f'<button type="button" class="oe-chip" data-cat="{c}" aria-pressed="{"true" if c == "all" else "false"}" style="--i:{i}">{E(ui["c_" + c])}</button>'
                    for i, c in enumerate(CHIPS))
    views = ''.join(f'<button type="button" role="tab" class="oe-view" id="oe-tab-{v}" aria-selected="{"true" if v == "near" else "false"}" data-view="{v}">'
                    f'<b>{U(t)}</b><small>{U(t + "Sub")}</small></button>'
                    for v, t in (('near', 'vNear'), ('high', 'vHigh'), ('sun', 'vSun')))
    by_reg = {}
    for s in data['sats']:
        key = 'lp' if s['reg'] in ('l1', 'l2') else ('beyond' if s['reg'] == 'cruise' else s['reg'])
        by_reg.setdefault(key, []).append(s)
        if s.get('sso'):
            by_reg.setdefault('sso', []).append(s)
    tabs, panels = '', ''
    names = {'lp': 'L1 · L2', 'beyond': ui['c_beyond']}
    for k in LESSONS:
        lab = names.get(k, k.upper())
        tabs += (f'<button type="button" role="tab" class="oe-ltab" id="oe-ltab-{k}" aria-controls="oe-lesson-{k}" '
                 f'aria-selected="{"true" if k == "leo" else "false"}" data-lesson="{k}">{E(lab)}</button>')
        body = ''
        if k in bands:
            b = bands[k]
            body += (f'<h4>{E(b["t"])}</h4><p>{E(b["alt"])} {E(b["use"])} <a href="{EA(b["url"])}" rel="noopener">{E(b["src"])}</a></p>')
        if k in LESSON_LAP:
            h = LESSON_LAP[k]
            body += '<p class="oe-typ">' + E(ui['typLap'].replace('{h}', f'{fmt_num(lang, h)} {ui["km"]}').replace('{p}', fmt_period(lang, period_min(h)))) + '</p>'
        if k == 'lp':
            l1 = bands.get('l1')
            if l1:
                body += f'<h4>{E(l1["t"])}</h4><p>{E(l1["alt"])} {E(l1["use"])}</p>'
            body += lagr
        if k == 'beyond':
            body += f'<h4>{U("onWay")}</h4>' + cruise
        sats = by_reg.get(k, [])
        if sats:
            body += (f'<p class="oe-used">{U("usedBy")}</p><ul class="oe-used-list">'
                     + ''.join(f'<li><button type="button" class="oe-pill" data-sat="{EA(s["id"])}"><bdi>{E(s["name"])}</bdi></button></li>' for s in sats) + '</ul>')
        panels += (f'<div class="oe-lesson" role="tabpanel" id="oe-lesson-{k}" aria-labelledby="oe-ltab-{k}"'
                   f'{"" if k == "leo" else " hidden"}>{body}</div>')
    rows = ''
    for s in data['sats']:
        if s['reg'] in ('leo', 'meo'):
            h = f'{fmt_num(lang, s["alt"])} {ui["km"]}'
            p = fmt_period(lang, s.get('period') or period_min(s['alt']))
            orb = s['reg'].upper() + (' · SSO' if s.get('sso') else '')
        elif s['reg'] == 'geo':
            h, p, orb = f'{fmt_num(lang, 35786)} {ui["km"]}', fmt_period(lang, 1436.07), 'GEO'
        elif s['reg'] == 'heo':
            h = f'{fmt_num(lang, s["peri"])}–{fmt_num(lang, s["apo"])} {ui["km"]}'
            p, orb = fmt_period(lang, s['period']), 'HEO'
        elif s['reg'] in ('l1', 'l2'):
            h, p, orb = ui['lpDist'], '—', s['reg'].upper()
        else:
            h, p, orb = '—', '—', ui['c_beyond']
        rows += (f'<tr><th scope="row"><a href="{EA(s["page"])}"><bdi>{E(s["name"])}</bdi></a></th><td>{E(orb)}</td>'
                 f'<td><bdi>{E(h)}</bdi></td><td><bdi>{E(p)}</bdi></td></tr>')
    return (
        f'<section class="oe" id="satmap" data-src="{pre}assets/data/orbit-explorer.{lang}.json?v={V}" '
        f'data-tex="{pre}assets/earth/blue-marble-800.jpg" data-sun="{pre}assets/earth/cut/sun.webp" data-moon="{pre}assets/earth/cut/moon.webp" '
        f'aria-labelledby="oe-title"><span id="lagrange" class="oe-anchor"></span><span id="beyond" class="oe-anchor"></span>'
        f'<header class="oe-head"><p class="oe-kicker">{U("kicker")}</p><h2 id="oe-title">{U("title")}</h2><p class="oe-lead">{U("lead")}</p></header>'
        f'<div class="oe-find"><div class="oe-chips" role="group" aria-label="{EA(ui["groups"])}">{chips}</div>'
        f'<div class="oe-search"><label class="oe-sr" for="oe-q">{U("search")}</label>'
        f'<svg class="oe-search-ico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>'
        f'<input id="oe-q" type="search" autocomplete="off" spellcheck="false" placeholder="{EA(ui["search"])}" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="oe-sugg">'
        f'<ul id="oe-sugg" class="oe-sugg" role="listbox" hidden></ul></div></div>'
        f'<div class="oe-main"><div class="oe-stage"><div class="oe-views" role="tablist" aria-label="{EA(ui["views"])}">{views}</div>'
        f'<div class="oe-canvas-wrap"><canvas class="oe-canvas" role="img" aria-label="{EA(ui["canvas"])}" width="900" height="900"></canvas>'
        f'<noscript><img src="{pre}assets/earth/cut/earth.webp" alt="" width="400" height="400"></noscript></div>'
        f'<div class="oe-ctrl"><div class="oe-scale" role="group"><button type="button" class="oe-scale-btn" data-scale="read" aria-pressed="true">{U("scaleRead")}</button>'
        f'<button type="button" class="oe-scale-btn" data-scale="true" aria-pressed="false">{U("scaleTrue")}</button></div>'
        f'<button type="button" class="oe-play" aria-pressed="true" data-play="{EA(ui["play"])}" data-pause="{EA(ui["pause"])}">{U("pause")}</button>'
        f'<span class="oe-clock" aria-live="off"></span></div>'
        f'<p class="oe-note">{U("noteRead")} {U("spread")}</p>'
        f'<ul class="oe-key" aria-hidden="true"><li class="k-leo">LEO</li><li class="k-sso">SSO</li><li class="k-meo">MEO</li><li class="k-geo">GEO</li><li class="k-heo">HEO</li><li class="k-lp">L1 · L2</li></ul></div>'
        f'<aside class="oe-card" aria-live="polite"><p class="oe-card-intro">{U("pick")}</p><p class="oe-count"></p></aside></div>'
        f'<div class="oe-lessons"><h3>{U("lessonsH")}</h3><p class="oe-lessons-lead">{U("lessonsLead")}</p>'
        f'<div class="oe-ltabs" role="tablist" aria-label="{EA(ui["lessonsH"])}">{tabs}</div>{panels}</div>'
        f'<details class="oe-table"><summary>{U("tableCap")}</summary><div class="oe-table-scroll"><table><thead><tr><th scope="col">{U("colSat")}</th>'
        f'<th scope="col">{U("fOrbit")}</th><th scope="col">{U("fAlt")}</th><th scope="col">{U("fPeriod")}</th></tr></thead><tbody>{rows}</tbody></table></div></details>'
        f'<p class="oe-credit">{U("credit")}</p>{scale}</section>'
    )


def outer_section(s, start):
    depth = 0
    for m in re.finditer(r'<section\b|</section>', s[start:]):
        depth += 1 if m.group(0) == '<section' else -1
        if depth == 0:
            return start + m.end()
    raise SystemExit('unbalanced section')


def patch_page(lang, data):
    f = page_path(lang, 'Space.html')
    s = open(f, encoding='utf8').read()
    pre = '' if lang == 'en' else '../'
    i = s.find('<section class="sat-view" id="satmap"')
    if i < 0:
        i = s.find('<section class="oe" id="satmap"')
        j = outer_section(s, i)
        # rebuilding: keep the reused blocks from the previous build's markup
        old = s[i:j]
        old = old.replace('<section class="sat-cruise" id="sat-cruise"  aria', '<section class="sat-cruise" id="sat-cruise" hidden aria')
    else:
        j = outer_section(s, i)
        old = s[i:j]
    s = s[:i] + section(lang, data, old) + s[j:]
    hero = OLD_HERO[lang]
    k = s.find(hero, s.find('<main'))  # the same words are in the page's meta tags; only the visible hero paragraph changes
    if k >= 0:
        p0 = max(m.start() for m in re.finditer(r'<p[\s>]', s[:k]))
        p1 = s.find('</p>', k)
        assert s.find('>', p0) < k < p1, lang
        s = s[:p0] + s[p0:s.find('>', p0) + 1] + E(UI['hero'][lang]) + s[p1:]
    s = re.sub(r'<script src="[^"]*assets/sat-view\.js\?v=[^"]*" defer></script>',
               f'<script src="{pre}assets/orbit-explorer.js?v={V}" defer></script>', s)
    s = re.sub(r'(assets/orbit-explorer\.js)\?v=[^"]+', rf'\1?v={V}', s)
    css = f'<link rel="stylesheet" href="{pre}assets/orbit-explorer.css?v={V}">'
    s, css_count = re.subn(r'<link rel="stylesheet" href="[^"]*assets/orbit-explorer\.css\?v=[^"]*">', css, s)
    if not css_count:
        s = s.replace('</head>', css + '\n</head>', 1)
    assert 'orbit-explorer.js' in s, f
    return f, s


def patch_orbit_lab(lang, lesson):
    f = page_path(lang, 'Orbit_Lab.html')
    s = open(f, encoding='utf8').read()
    start = s.index('<!-- OE-GUIDED-RETURN:START -->') if '<!-- OE-GUIDED-RETURN:START -->' in s else -1
    if start != -1:
        end = s.index('<!-- OE-GUIDED-RETURN:END -->', start) + len('<!-- OE-GUIDED-RETURN:END -->')
        s = s[:start] + s[end:]
    hero = s.index('class="page-hero-content"')
    at = s.index('</div></section>', hero)
    link = EA(lesson['links']['explorerPath'])
    label = E(lesson['strings']['returnExplorer'])
    return f, s[:at] + f'<!-- OE-GUIDED-RETURN:START --><p><a class="btn" href="{link}">{label}</a></p><!-- OE-GUIDED-RETURN:END -->' + s[at:]


def main():
    check = '--check' in sys.argv
    for lang in LANGS:
        data = build_data(lang)
        f, s = patch_page(lang, data)
        lab_path, lab = patch_orbit_lab(lang, data['guidedLesson'])
        out = f'assets/data/orbit-explorer.{lang}.json'
        js = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
        if check:
            print(lang, f, len(s), out, len(js))
            continue
        open(out, 'w', encoding='utf8').write(js)
        open(f, 'w', encoding='utf8').write(s)
        open(lab_path, 'w', encoding='utf8').write(lab)
        print('wrote', f, out)


if __name__ == '__main__':
    main()
