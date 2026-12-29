# -*- coding: utf-8 -*-
"""Build AERO 101 quiz JSON from the facts already printed on each unit page.

Nothing here is a new number. Worked examples, practice answers, myths,
concepts and the four existing questions are copied out of the six language
pages. Run from the repo root:

    python3 scripts/courses/build_aero_check.py
"""
import html
import os
import re
import sys
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from courses import aero101_bank as B

ROOT = B.ROOT
LANGS = B.LANGS
OUT = os.path.join(ROOT, 'assets', 'courses', 'aero101')

# (kind, index, value, tolerance, unit). kind is w (worked) or p (practice).
# The value is the number the page already prints.
NUM = {
    'u1': [('w', 0, 10791, 50, 'N'), ('w', 2, 3, 0.05, 'm/s'),
           ('p', 0, 686700, 500, 'N'), ('p', 1, 30, 0.5, 'kN')],
    'u2': [('w', 2, 0.78, 0.02, ''), ('p', 0, 0.366, 0.015, 'kg/m³'),
           ('p', 1, 5.3, 0.2, '°C'), ('p', 2, 680, 5, 'm/s'),
           ('p', 3, 1.227, 0.015, 'kg/m³')],
    'u3': [('w', 0, 0.36, 0.02, ''), ('w', 1, 26.1, 0.4, 'm/s'),
           ('w', 2, 5.7, 0.2, 'million'), ('p', 1, 9680, 80, 'Pa'),
           ('p', 2, 962, 20, 'N'), ('p', 3, 7.6, 0.4, '%')],
    'u4': [('w', 0, 0.548, 0.02, ''), ('p', 0, 7.5, 0.15, ''),
           ('p', 1, 4.6, 0.2, '°'), ('p', 2, 0.0319, 0.001, ''),
           ('p', 3, 19.4, 0.4, '')],
    'u5': [('w', 0, 20, 0.5, 'km'), ('w', 1, 5235, 60, 'km'),
           ('w', 2, 52.6, 1, 'kW'), ('p', 0, 10, 0.2, 'm'),
           ('p', 1, 2.8, 0.2, 'm/s'), ('p', 2, 6159, 50, 'km'),
           ('p', 3, 20.6, 0.4, 'km')],
    'u6': [('w', 0, 0.15, 0.02, ''), ('w', 1, 11.25, 0.05, 'cm'),
           ('w', 2, 0.22, 0.02, ''), ('p', 2, 15, 0.2, 'g')],
    'u7': [('w', 0, 35, 0.5, 'kN'), ('w', 2, 4079, 40, 's'),
           ('p', 0, 20, 0.3, 'kN')],
    'u8': [('w', 0, 7102, 50, 'm/s'), ('w', 2, 8157, 50, 'm/s'),
           ('p', 0, 3351, 30, 'm/s'), ('p', 1, 1.53, 0.04, ''),
           ('p', 2, 441, 5, 's')],
    'u9': [('w', 0, 7.67, 0.05, 'km/s'), ('w', 1, 42164, 80, 'km'),
           ('w', 2, 3.90, 0.05, 'km/s'), ('p', 0, 7546, 30, 'm/s')],
    'u10': [('w', 0, 3.16, 0.03, ''), ('w', 1, 1959, 30, 'million t'),
            ('p', 0, 15800, 150, 'kg')],
}

UNIT_WORD = B.S('million', 'million', 'millón', 'مليون', 'milione', 'מיליון')
HINT = B.S(
    ' Give your answer in {u}.',
    ' Donnez la réponse en {u}.',
    ' Da la respuesta en {u}.',
    ' أعطِ الإجابة بـ{u}.',
    ' Dai la risposta in {u}.',
    ' כתבו את התשובה ב-{u}.')
WHY_TRUE = B.S(
    'This is stated in the unit.',
    'C’est écrit dans l’unité.',
    'Esto está escrito en la unidad.',
    'هذا مذكور في الوحدة.',
    'È scritto nell’unità.',
    'זה כתוב ביחידה.')
OBJ_Q = B.S(
    'This unit asks you to: {x}',
    'Cette unité vous demande de : {x}',
    'Esta unidad te pide: {x}',
    'تطلب منك هذه الوحدة: {x}',
    'Questa unità ti chiede di: {x}',
    'היחידה הזו מבקשת מכם: {x}')


# The quiz app shuffles questions, so these carry their own subject or numbers: 'unit.question' -> text (Dec 28 2026)
STANDALONE = {
    "2.6": {
        "en": "In the atmosphere, it gets colder all the way up.",
        "fr": "Dans l’atmosphère, il fait de plus en plus froid tout le long de la montée.",
        "es": "En la atmósfera, hace cada vez más frío a medida que se sube.",
        "ar": "في الغلاف الجوي، يزداد البرد طوال الطريق إلى الأعلى.",
        "it": "Nell’atmosfera fa sempre più freddo salendo.",
        "he": "באטמוספרה נעשה קר יותר כל הדרך למעלה."
    },
    "3.9": {
        "en": "A 1,100 kg airplane has a 16.2 m² wing and C_L,max = 1.6. Find its stall speed at sea level (ρ = 1.227 kg/m³). Give your answer in m/s.",
        "fr": "Un avion de 1100 kg a une aile de 16.2 m² et C_L,max = 1.6. Trouvez sa vitesse de décrochage au niveau de la mer (ρ = 1.227 kg/m³). Donnez la réponse en m/s.",
        "es": "Un avión de 1100 kg tiene un ala de 16.2 m² y C_L,max = 1.6. Halla su velocidad de pérdida a nivel del mar (ρ = 1.227 kg/m³). Da la respuesta en m/s.",
        "ar": "طائرة كتلتها 1100 kg وجناحها 16.2 m² ومعامل رفعها الأقصى C_L,max = 1.6. أوجد سرعة انهيارها عند مستوى سطح البحر (ρ = 1.227 kg/m³). أعطِ الإجابة بـm/s.",
        "it": "Un aereo da 1100 kg ha un’ala di 16.2 m² e C_L,max = 1.6. Trova la sua velocità di stallo al livello del mare (ρ = 1.227 kg/m³). Dai la risposta in m/s.",
        "he": "למטוס במסה 1100 kg יש כנף של 16.2 m² ו-C_L,max = 1.6. מצאו את מהירות ההזדקרות שלו בגובה פני הים (ρ = 1.227 kg/m³). כתבו את התשובה ב-m/s."
    },
    "3.12": {
        "en": "An airplane has a 16.2 m² wing and flies at 55 m/s in air of density 1.227 kg/m³. Find its drag if C_D = 0.032. Give your answer in N.",
        "fr": "Un avion a une aile de 16.2 m² et vole à 55 m/s dans un air de masse volumique 1.227 kg/m³. Trouvez sa traînée si C_D = 0.032. Donnez la réponse en N.",
        "es": "Un avión tiene un ala de 16.2 m² y vuela a 55 m/s en aire de densidad 1.227 kg/m³. Halla su resistencia si C_D = 0.032. Da la respuesta en N.",
        "ar": "لطائرة جناح مساحته 16.2 m² وتطير بسرعة 55 m/s في هواء كثافته 1.227 kg/m³. أوجد سحبها إذا كان C_D = 0.032. أعطِ الإجابة بـN.",
        "it": "Un aereo ha un’ala di 16.2 m² e vola a 55 m/s in aria di densità 1.227 kg/m³. Trova la sua resistenza se C_D = 0.032. Dai la risposta in N.",
        "he": "למטוס יש כנף של 16.2 m² והוא טס ב-55 m/s באוויר שצפיפותו 1.227 kg/m³. מצאו את הגרר שלו אם C_D = 0.032. כתבו את התשובה ב-N."
    },
    "4.11": {
        "en": "An airplane has C_D0 = 0.025, e = 0.8 and AR = 7.5. Find C_D at C_L = 0.36.",
        "fr": "Un avion a C_D0 = 0.025, e = 0.8 et AR = 7.5. Trouvez C_D à C_L = 0.36.",
        "es": "Un avión tiene C_D0 = 0.025, e = 0.8 y AR = 7.5. Halla C_D con C_L = 0.36.",
        "ar": "لطائرة C_D0 = 0.025 وe = 0.8 وAR = 7.5. أوجد C_D عند C_L = 0.36.",
        "it": "Un aereo ha C_D0 = 0.025, e = 0.8 e AR = 7.5. Trova C_D con C_L = 0.36.",
        "he": "למטוס יש C_D0 = 0.025, e = 0.8 ו-AR = 7.5. מצאו את C_D ב-C_L = 0.36."
    },
    "4.12": {
        "en": "A wing has e = 0.8 and C_D0 = 0.025. Its AR rises from 7.5 to 15. What is the new (L/D)max?",
        "fr": "Une aile a e = 0.8 et C_D0 = 0.025. Son AR passe de 7.5 à 15. Que vaut la nouvelle (L/D)max ?",
        "es": "Un ala tiene e = 0.8 y C_D0 = 0.025. Su AR sube de 7.5 a 15. ¿Cuál es la nueva (L/D)max?",
        "ar": "جناح له e = 0.8 وC_D0 = 0.025. ترتفع AR من 7.5 إلى 15. ما قيمة (L/D)max الجديدة؟",
        "it": "Un’ala ha e = 0.8 e C_D0 = 0.025. Il suo AR passa da 7.5 a 15. Quanto vale la nuova (L/D)max?",
        "he": "לכנף יש e = 0.8 ו-C_D0 = 0.025. ה-AR שלה עולה מ-7.5 ל-15. מהו (L/D)max החדש?"
    },
    "5.10": {
        "en": "An airplane has about 957 N of drag at 55 m/s. What power does level flight require? Give your answer in kW.",
        "fr": "Un avion a environ 957 N de traînée à 55 m/s. Quelle puissance le vol en palier exige-t-il ? Donnez la réponse en kW.",
        "es": "Un avión tiene unos 957 N de resistencia a 55 m/s. ¿Qué potencia exige el vuelo nivelado? Da la respuesta en kW.",
        "ar": "لطائرة سحب نحو 957 N عند 55 m/s. ما القدرة التي يتطلبها الطيران الأفقي؟ أعطِ الإجابة بـkW.",
        "it": "Un aereo ha circa 957 N di resistenza a 55 m/s. Quale potenza richiede il volo livellato? Dai la risposta in kW.",
        "he": "למטוס יש כ-957 N גרר ב-55 m/s. איזה הספק דורשת טיסה אופקית? כתבו את התשובה ב-kW."
    },
    "5.13": {
        "en": "A jet flies 5,235 km with L/D = 17. How far does it fly if L/D rises to 20 and nothing else changes? Give your answer in km.",
        "fr": "Un avion à réaction parcourt 5235 km avec L/D = 17. Quelle distance parcourt-il si L/D passe à 20 et que rien d’autre ne change ? Donnez la réponse en km.",
        "es": "Un reactor vuela 5235 km con L/D = 17. ¿Qué distancia vuela si L/D sube a 20 y nada más cambia? Da la respuesta en km.",
        "ar": "تقطع طائرة نفاثة 5235 km مع L/D = 17. ما المسافة التي تقطعها إذا ارتفعت L/D إلى 20 ولم يتغير شيء آخر؟ أعطِ الإجابة بـkm.",
        "it": "Un jet percorre 5235 km con L/D = 17. Quanta strada percorre se L/D sale a 20 e nient’altro cambia? Dai la risposta in km.",
        "he": "מטוס סילון טס 5235 km עם L/D = 17. כמה רחוק הוא טס אם L/D עולה ל-20 ושום דבר אחר לא משתנה? כתבו את התשובה ב-km."
    },
    "5.14": {
        "en": "An airplane’s best L/D is 13.7. How far can it glide from 1,500 m in still air? Give your answer in km.",
        "fr": "La meilleure finesse d’un avion est de 13.7. Jusqu’où peut-il planer depuis 1500 m en air calme ? Donnez la réponse en km.",
        "es": "El mejor L/D de un avión es 13.7. ¿Hasta dónde puede planear desde 1500 m en aire en calma? Da la respuesta en km.",
        "ar": "أفضل L/D لطائرة هي 13.7. إلى أي مسافة يمكنها الانزلاق من 1500 m في هواء ساكن؟ أعطِ الإجابة بـkm.",
        "it": "L’efficienza massima di un aereo è 13.7. Quanto lontano può planare da 1500 m in aria calma? Dai la risposta in km.",
        "he": "ה-L/D הטוב ביותר של מטוס הוא 13.7. כמה רחוק הוא יכול לדאות מגובה 1500 m באוויר שקט? כתבו את התשובה ב-km."
    },
    "6.10": {
        "en": "A glider’s CG is 11.25 cm from its nose and its neutral point is at 13 cm. Its mean chord is 8 cm. Find its static margin.",
        "fr": "Le CG d’un planeur est à 11.25 cm du nez et son point neutre à 13 cm. Sa corde moyenne est de 8 cm. Trouvez sa marge statique.",
        "es": "El CG de un planeador está a 11.25 cm de la nariz y su punto neutro a 13 cm. Su cuerda media es de 8 cm. Halla su margen estático.",
        "ar": "مركز ثقل طائرة شراعية على بعد 11.25 cm من مقدمتها ونقطتها المحايدة عند 13 cm. وترها المتوسط 8 cm. أوجد هامشها الساكن.",
        "it": "Il CG di un aliante è a 11.25 cm dal muso e il suo punto neutro a 13 cm. La sua corda media è 8 cm. Trova il suo margine statico.",
        "he": "ה-CG של דאון נמצא 11.25 cm מהחרטום והנקודה הניטרלית שלו ב-13 cm. המיתר הממוצע שלו 8 cm. מצאו את השוליים הסטטיים שלו."
    },
    "6.11": {
        "en": "A glider has a 50 g wing at x = 10 cm and a 10 g tail at x = 40 cm. How much nose weight m at x = 0 puts the CG at 12 cm? Give your answer in g.",
        "fr": "Un planeur a une aile de 50 g à x = 10 cm et un empennage de 10 g à x = 40 cm. Quelle masse de lest m à x = 0 place le CG à 12 cm ? Donnez la réponse en g.",
        "es": "Un planeador tiene un ala de 50 g en x = 10 cm y una cola de 10 g en x = 40 cm. ¿Qué lastre m en x = 0 coloca el CG a 12 cm? Da la respuesta en g.",
        "ar": "لطائرة شراعية جناح 50 g عند x = 10 cm وذيل 10 g عند x = 40 cm. ما ثقل المقدمة m عند x = 0 الذي يضع CG عند 12 cm؟ أعطِ الإجابة بـg.",
        "it": "Un aliante ha un’ala di 50 g a x = 10 cm e una coda di 10 g a x = 40 cm. Quale zavorra m a x = 0 porta il CG a 12 cm? Dai la risposta in g.",
        "he": "לדאון יש כנף של 50 g ב-x = 10 cm וזנב של 10 g ב-x = 40 cm. איזו משקולת אף m ב-x = 0 מציבה את ה-CG ב-12 cm? כתבו את התשובה ב-g."
    },
    "7.14": {
        "en": "Higher propulsive efficiency is a direct fuel and CO₂ saving: every kilogram of jet fuel burned produces about 3.16 kg of CO₂.",
        "fr": "Un meilleur rendement propulsif économise directement du carburant et du CO₂ : chaque kilogramme de kérosène brûlé produit environ 3.16 kg de CO₂.",
        "es": "Un mayor rendimiento propulsivo ahorra directamente combustible y CO₂: cada kilogramo de queroseno quemado produce unos 3.16 kg de CO₂.",
        "ar": "كفاءة الدفع الأعلى توفير مباشر للوقود وCO₂: كل كيلوغرام من وقود الطائرات يُحرق ينتج نحو 3.16 kg من CO₂.",
        "it": "Un rendimento propulsivo più alto è un risparmio diretto di carburante e di CO₂: ogni chilogrammo di cherosene bruciato produce circa 3.16 kg di CO₂.",
        "he": "נצילות הנעה גבוהה יותר היא חיסכון ישיר בדלק וב-CO₂: כל קילוגרם דלק סילוני שנשרף מייצר כ-3.16 kg של CO₂."
    },
    "7.20": {
        "en": "The thrust of a jet engine comes from giving the air passing through it more momentum.",
        "fr": "La poussée d’un moteur à réaction vient de la quantité de mouvement ajoutée à l’air qui le traverse.",
        "es": "El empuje de un motor a reacción viene de dar más cantidad de movimiento al aire que lo atraviesa.",
        "ar": "يأتي دفع المحرك النفاث من إعطاء الهواء المار عبره كمية حركة أكبر.",
        "it": "La spinta di un motore a getto viene dalla quantità di moto data all’aria che lo attraversa.",
        "he": "הדחף של מנוע סילון נובע מתוספת התנע שהוא נותן לאוויר שעובר דרכו."
    },
    "8.14": {
        "en": "Each extra kilogram of instrument on a satellite needs more propellant to reach orbit, so satellites are built to be light.",
        "fr": "Chaque kilogramme d’instrument en plus sur un satellite demande plus d’ergols pour atteindre l’orbite ; les satellites sont donc conçus pour être légers.",
        "es": "Cada kilogramo más de instrumentos en un satélite necesita más propelente para llegar a la órbita, así que los satélites se construyen ligeros.",
        "ar": "كل كيلوغرام إضافي من الأجهزة على القمر الصناعي يحتاج إلى مزيد من الوقود الدافع لبلوغ المدار، لذلك تُبنى الأقمار الصناعية خفيفة.",
        "it": "Ogni chilogrammo di strumenti in più su un satellite richiede più propellente per raggiungere l’orbita, perciò i satelliti si costruiscono leggeri.",
        "he": "כל קילוגרם נוסף של מכשירים בלוויין דורש יותר חומר הודף כדי להגיע למסלול, ולכן לוויינים נבנים קלים."
    },
    "8.15": {
        "en": "A rocket’s Δv depends on its exhaust speed and on the ratio of its starting mass to its final mass.",
        "fr": "Le Δv d’une fusée dépend de sa vitesse d’éjection et du rapport entre sa masse initiale et sa masse finale.",
        "es": "El Δv de un cohete depende de su velocidad de escape y de la relación entre su masa inicial y su masa final.",
        "ar": "يعتمد Δv للصاروخ على سرعة العادم وعلى نسبة كتلته الابتدائية إلى كتلته النهائية.",
        "it": "Il Δv di un razzo dipende dalla velocità di scarico e dal rapporto tra la massa iniziale e la massa finale.",
        "he": "ה-Δv של רקטה תלוי במהירות הפליטה וביחס בין המסה ההתחלתית למסה הסופית שלה."
    },
    "9.15": {
        "en": "Debris in orbit threatens satellites, so spacecraft are increasingly designed to be disposed of at the end of their lives.",
        "fr": "Les débris en orbite menacent les satellites, si bien que les engins spatiaux sont de plus en plus conçus pour être éliminés en fin de vie.",
        "es": "Los desechos en órbita amenazan a los satélites, así que las naves espaciales se diseñan cada vez más para poder retirarse al final de su vida.",
        "ar": "يهدد الحطام في المدار الأقمار الصناعية، لذلك تُصمم المركبات الفضائية بشكل متزايد بحيث يمكن التخلص منها في نهاية عمرها.",
        "it": "I detriti in orbita minacciano i satelliti, perciò i veicoli spaziali sono progettati sempre più spesso per essere smaltiti a fine vita.",
        "he": "פסולת במסלול מאיימת על לוויינים, ולכן חלליות מתוכננות יותר ויותר כך שאפשר יהיה לסלק אותן בסוף חייהן."
    },
    "10.14": {
        "en": "Less drag, less weight and better engines all cut fuel burn, and less fuel burn means less CO₂.",
        "fr": "Moins de traînée, moins de masse et de meilleurs moteurs réduisent tous la consommation de carburant, et moins de carburant brûlé signifie moins de CO₂.",
        "es": "Menos resistencia, menos peso y mejores motores reducen el consumo de combustible, y quemar menos combustible significa menos CO₂.",
        "ar": "تقليل السحب والوزن وتحسين المحركات كلها تخفض استهلاك الوقود، واستهلاك وقود أقل يعني CO₂ أقل.",
        "it": "Meno resistenza, meno peso e motori migliori riducono tutti il consumo di carburante, e bruciare meno carburante significa meno CO₂.",
        "he": "פחות גרר, פחות משקל ומנועים טובים יותר מקטינים כולם את צריכת הדלק, ופחות דלק שנשרף פירושו פחות CO₂."
    }
}


def txt(fragment):
    fragment = re.sub(r'<[^>]+>', '', fragment)
    return html.unescape(re.sub(r'\s+', ' ', fragment)).strip()


def end(s, start, op, cl):
    i = start + len(op)
    depth = 1
    while depth:
        a = s.find(op, i)
        b = s.find(cl, i)
        if a != -1 and a < b:
            depth += 1
            i = a + len(op)
        else:
            depth -= 1
            i = b + len(cl)
    return i


def unit_html(page, n):
    a = page.find(f'<section class="crs-unit" id="u{n}"')
    b = page.find('<section class="crs-unit"', a + 10)
    if b < 0:
        b = page.find('<section id="psets"', a)
    return page[a:b]


def after_strong(fragment):
    if '</strong>' in fragment:
        return txt(fragment.split('</strong>', 1)[1])
    return txt(fragment)


def lis(block):
    out = []
    i = 0
    while True:
        a = block.find('<li>', i)
        if a < 0:
            break
        b = block.find('</li>', a)
        out.append(block[a:b])
        i = b + 5
    return out


def paras(block):
    return [txt(p) for p in re.findall(r'<p>(.*?)</p>', block, re.S)]


def strip_label(text):
    return re.sub(r'^[^:]{1,24}:\s*', '', text, count=1)


def cloze(text):
    if ':' in text:
        left, right = text.split(':', 1)
        if len(left.strip()) > 8 and len(right.strip()) > 8:
            return left.strip(), right.strip()
    m = re.search(r'-?\d[\d\s.,]*', text)
    if m and len(m.group(0).strip(' .,') ) >= 2:
        front = (text[:m.start()] + '____' + text[m.end():]).strip()
        if front and front != text:
            return front, text
    return None


def unit_name(unit):
    return 'million' if False else unit


def display_unit(lang, unit):
    if unit == 'million':
        return UNIT_WORD[lang]
    if unit == 'million t':
        return UNIT_WORD[lang] + ' t'
    return unit


def pack_q(lang, kind, topic, q, why, src, name, **extra):
    row = {
        'type': kind, 'topic': topic[lang], 'q': q, 'why': why,
        'src': src, 'srcName': name[lang],
    }
    row.update(extra)
    return row


def build_unit(pages, n):
    uid = f'u{n}'
    topic, src, name = B.OLD[uid][0]
    chunks = {lang: unit_html(pages[lang], n) for lang in LANGS}
    en = chunks['en']

    # Existing multiple choice, same order in every language.
    quiz_mc = {lang: [] for lang in LANGS}
    for lang in LANGS:
        form = re.search(r'<form class="crs-quiz" data-quiz="%s".*?</form>' % uid, chunks[lang], re.S).group(0)
        fields = re.findall(r'<fieldset data-ok="(\d+)">(.*?)</fieldset>', form, re.S)
        for i, (ok, body) in enumerate(fields):
            legend = re.search(r'<legend>(.*?)</legend>', body, re.S).group(1)
            q = re.sub(r'^\d+\.\s*', '', txt(legend))
            opts = [txt(x) for x in re.findall(r'</input>|>\s*([^<]+)</label>', body)]
            # labels are `<input ...> text</label>`
            opts = [txt(x) for x in re.findall(r'<label>(.*?)</label>', body, re.S)]
            opts = [re.sub(r'^.*?>', '', html.unescape(re.sub(r'<input[^>]*>', '', x))).strip() for x in re.findall(r'<label>(.*?)</label>', body, re.S)]
            opts = [txt(re.sub(r'<input[^>]*>', '', x)) for x in re.findall(r'<label>(.*?)</label>', body, re.S)]
            why = txt(re.search(r'class="crs-why"[^>]*>(.*?)</p>', body, re.S).group(1))
            t, s, nm = B.OLD[uid][i]
            quiz_mc[lang].append(pack_q(lang, 'mc', t, q, why, s, nm, opts=opts, ok=int(ok)))

    worked = {}
    practice = {}
    myths = {}
    concepts = {}
    cards_old = {}
    jets = {}
    planet = {}
    for lang in LANGS:
        c = chunks[lang]
        w = []
        for block in re.findall(r'<div class="crs-card crs-worked">(.*?)</div>', c, re.S):
            q = after_strong(re.search(r'class="crs-q">(.*?)</p>', block, re.S).group(1))
            a = after_strong(re.search(r'class="crs-ans">(.*?)</p>', block, re.S).group(1))
            w.append((q, a))
        worked[lang] = w
        p = []
        prac = c[c.find('class="crs-prac"'):]
        prac = prac[:prac.find('</ol>')]
        for li in lis(prac):
            ps = paras(li)
            if len(ps) >= 2:
                p.append((ps[0], ps[1]))
        practice[lang] = p
        m = []
        for li in lis(c[c.find('class="crs-mis"'):c.find('</ul>', c.find('class="crs-mis"'))]):
            ps = paras(li)
            if len(ps) >= 2:
                m.append((strip_label(ps[0]), strip_label(ps[1])))
        myths[lang] = m
        key = c[c.find('class="crs-key"'):]
        key = key[:end(key, 0, '<ul', '</ul>')]
        concepts[lang] = [txt(li) for li in lis(key)]
        fc = c[c.find('class="crs-fc"'):]
        fc = fc[:end(fc, 0, '<div', '</div>')]
        keep = []
        old = []
        for li in lis(fc):
            if 'crs-jet' in li:
                keep.append('<li>' + li.split('<li>', 1)[-1] if False else li if li.startswith('<li>') else '<li>' + li)
                # lis() returns the inner content without the <li> wrapper? 
                # Looking at lis(): it returns block[a:b] which INCLUDES <li> but not </li>.
                keep[-1] = li + '</li>'
            else:
                front = txt(re.search(r'class="crs-fc-f">(.*?)</p>', li, re.S).group(1)) if 'crs-fc-f' in li else ''
                back = txt(re.search(r'class="crs-fc-b">(.*?)</p>', li, re.S).group(1)) if 'crs-fc-b' in li else ''
                if front and back:
                    old.append((front, back))
        cards_old[lang] = old
        jets[lang] = keep
        pl = c[c.find('class="crs-planet"'):]
        pl = pl[:pl.find('class="crs-src"')]
        planet[lang] = [txt(x) for x in re.findall(r'<p>(.*?)</p>', pl, re.S)]

    # Questions: existing MC, myths (false), printed numbers, true statements, then concepts.
    questions = {lang: list(quiz_mc[lang]) for lang in LANGS}
    for i, (myth, actually) in enumerate(myths['en']):
        for lang in LANGS:
            mq, aq = myths[lang][i]
            questions[lang].append(pack_q(lang, 'tf', topic, mq, aq, src, name, ok=False))
    num_idx = {'w': set(), 'p': set()}
    for kind, idx, ok, tol, unit in NUM[uid]:
        num_idx[kind].add(idx)
        for lang in LANGS:
            pool = worked[lang] if kind == 'w' else practice[lang]
            q, why = pool[idx]
            shown = display_unit(lang, unit)
            if shown and shown not in q:
                q = q.rstrip() + HINT[lang].replace('{u}', shown)
            questions[lang].append(pack_q(
                lang, 'num', topic, q, why, src, name, ok=ok, tol=tol, unit=shown))
    for lang in LANGS:
        for i, (q, a) in enumerate(practice[lang]):
            if i in num_idx['p']:
                continue
            questions[lang].append(pack_q(lang, 'tf', topic, q + ' ' + a, WHY_TRUE[lang], src, name, ok=True))   # the quiz app shuffles: the question comes first
        for i, (q, a) in enumerate(worked[lang]):
            if i in num_idx['w']:
                continue
            questions[lang].append(pack_q(lang, 'tf', topic, q + ' ' + a, WHY_TRUE[lang], src, name, ok=True))   # the quiz app shuffles: the question comes first
        for para in planet[lang]:
            if len(questions[lang]) >= 20:
                break
            questions[lang].append(pack_q(lang, 'tf', topic, para, WHY_TRUE[lang], src, name, ok=True))
        for concept in concepts[lang]:
            if len(questions[lang]) >= 20:
                break
            questions[lang].append(pack_q(lang, 'tf', topic, concept, WHY_TRUE[lang], src, name, ok=True))
        obj = chunks[lang]
        mark = obj.find('class="crs-obj"')
        block = obj[mark:end(obj, mark, '<ul', '</ul>')]
        for item in lis(block):
            if len(questions[lang]) >= 20:
                break
            goal = txt(item)
            questions[lang].append(pack_q(
                lang, 'tf', topic, OBJ_Q[lang].replace('{x}', goal), WHY_TRUE[lang], src, name, ok=True))
        questions[lang] = questions[lang][:20]
        for i, row in enumerate(questions[lang], 1):
            row['q'] = STANDALONE.get(f'{n}.{i}', {}).get(lang, row['q'])

    # Cards: existing text, myths, worked, practice, concept splits, planet sentences.
    cards = {lang: [] for lang in LANGS}
    seen = {lang: set() for lang in LANGS}

    def add(lang, front, back):
        front, back = front.strip(), back.strip()
        if len(front) < 2 or len(back) < 2:
            return
        key = front.casefold()
        if key in seen[lang]:
            return
        seen[lang].add(key)
        cards[lang].append({'f': front, 'b': back})

    for lang in LANGS:
        for f, b in cards_old[lang]:
            add(lang, f, b)
        for myth, actually in myths[lang]:
            add(lang, myth, actually)
        for q, a in worked[lang]:
            add(lang, q, a)
        for q, a in practice[lang]:
            add(lang, q, a)
        for concept in concepts[lang]:
            pair = cloze(concept)
            if pair:
                add(lang, pair[0], pair[1])
            else:
                add(lang, concept, WHY_TRUE[lang])
        for para in planet[lang]:
            pair = cloze(para)
            if pair:
                add(lang, pair[0], pair[1])
        cards[lang] = cards[lang][:24]

    for lang in LANGS:
        if len(questions[lang]) != 20:
            raise SystemExit(f'{uid} {lang} questions {len(questions[lang])}')
        if not 20 <= len(cards[lang]) <= 30:
            raise SystemExit(f'{uid} {lang} cards {len(cards[lang])}')
    return questions, cards, jets


def splice(lang, page, jets_by_unit, card_counts):
    pre = '' if lang == 'en' else '../'

    def repl(m):
        uid = m.group(1)
        h3 = m.group(2)
        deck, quiz = B.mount(lang, uid, 20, card_counts[uid])
        keep = ''
        jets = jets_by_unit.get(uid) or []
        if jets:
            keep = '<ul class="crs-force-keep">' + ''.join(jets) + '</ul>'
        return keep + deck + f'<h3>{h3}</h3>' + quiz

    pat = re.compile(
        r'<div class="crs-fc" data-fc="(u\d+)">.*?</ul></div><h3>(.*?)</h3><form class="crs-quiz" data-quiz="\1".*?</form>',
        re.S)
    page, n = pat.subn(repl, page)
    if n != 10:
        raise SystemExit(f'{lang} spliced {n}')
    lock = page.find('id="aero101-lock"')
    if lock > 0 and B.CHECK_CSS not in page:
        close = page.find('</style>', lock)
        page = page[:close] + B.CHECK_CSS + page[close:]
    tag = f'<script src="{pre}assets/courses/check.js?v=20261128c" defer></script>'
    needle = f'<script src="{pre}assets/courses/nasa-film.js?v=20261128a" defer></script>'
    if tag not in page:
        if needle not in page:
            raise SystemExit('film script missing ' + lang)
        page = page.replace(needle, needle + tag, 1)
    return page


def main():
    os.makedirs(OUT, exist_ok=True)
    pages = {}
    for lang in LANGS:
        path = os.path.join(ROOT, '' if lang == 'en' else lang, 'Intro_to_Aerospace_Engineering.html')
        pages[lang] = open(path, encoding='utf-8').read()
    jets = {lang: {} for lang in LANGS}
    card_counts = {lang: {} for lang in LANGS}
    for n in range(1, 11):
        questions, cards, jet = build_unit(pages, n)
        for lang in LANGS:
            card_counts[lang][f'u{n}'] = len(cards[lang])
        for lang in LANGS:
            jets[lang][f'u{n}'] = jet[lang]
            path = os.path.join(OUT, f'u{n}.{lang}.json')
            with open(path, 'w', encoding='utf-8') as f:
                json.dump({'quiz': questions[lang], 'cards': cards[lang]}, f, ensure_ascii=False, indent=1)
            print(f'u{n}.{lang} q={len(questions[lang])} c={len(cards[lang])} jets={len(jet[lang])}')
    for lang in LANGS:
        path = os.path.join(ROOT, '' if lang == 'en' else lang, 'Intro_to_Aerospace_Engineering.html')
        text = splice(lang, pages[lang], jets[lang], card_counts[lang])
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
    print('spliced')


if __name__ == '__main__':
    sys.exit('Stopped: the English bank is now written by hand in aero101_plus/bank_en.py (Dec 28 2026). This generator would bring the old one back.')
    main()
