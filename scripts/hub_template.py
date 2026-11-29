#!/usr/bin/env python3
"""One hub title for all ten hubs, in all six languages.

The four-sentence BLUF is built only from that page's impact paragraphs.
The photo strip and its credit lines come out of the title. The impact
statement itself comes off the page: the BLUF under the title replaces it.
The showcase line stays, and sits flush under the Quick Quiz. A hub with
no quiz (Polar) keeps that same line under the missions group.
Topics pages gain the shared light field.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUBS = [
    "Earth_Observation.html",
    "Deforestation.html",
    "Lakes.html",
    "Oceans.html",
    "Planetary_Defense.html",
    "Polar.html",
    "Rivers.html",
    "Space.html",
    "Space_Disposal.html",
    "Space_Weather.html",
]
LANGS = ["", "fr", "es", "it", "ar", "he"]
CONJ = {
    "": ["; ", " and "],
    "fr": ["; ", " ; ", " et "],
    "es": ["; ", " y "],
    "it": ["; ", " e "],
    "ar": ["؛ ", " و"],
    "he": ["; ", " ו"],
}
END = ".!?؟۔"
# The impact statement heading in each language. Other sections reuse the
# impact class (Space Weather's shields, for example) and stay.
STATEMENT = {
    "Impact Statement",
    "Déclaration d'impact",
    "Declaración de impacto",
    "Dichiarazione d'impatto",
    "بيان الأثر",
    "הצהרת השפעה",
}


def sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?؟۔])\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def impact_paragraphs(section: str) -> list[str]:
    out = []
    for m in re.finditer(r"<p\b([^>]*)>([\s\S]*?)</p>", section):
        attrs, body = m.group(1), m.group(2)
        if "sol-top" in attrs or "fact-source" in attrs or "amazing-fact" in attrs:
            continue
        text = re.sub(r"<[^>]+>", " ", body)
        text = html.unescape(text)
        text = re.sub(r"\s+", " ", text).strip()
        if not text or text.lower() in ("back to top", "retour en haut", "volver arriba"):
            continue
        out.append(text)
    return out


# Hubs whose impact is two or three sentences. Each line is a clause already
# in that page's impact text, closed into its own sentence. No new figures.
HAND = {
    ("", "Earth_Observation.html"): [
        "You can't protect what you can't measure.",
        "These satellites map moving ground, forest carbon and methane leaks.",
        "They map the ozone over the whole planet.",
        "Much of their data is free for anyone to use.",
    ],
    ("fr", "Earth_Observation.html"): [
        "On ne peut pas protéger ce qu'on ne peut pas mesurer.",
        "Ces satellites cartographient les mouvements du sol, le carbone forestier et les fuites de méthane.",
        "Ils cartographient l'ozone sur toute la planète.",
        "Une grande partie de leurs données est libre d'accès pour tous.",
    ],
    ("es", "Earth_Observation.html"): [
        "No se puede proteger lo que no se puede medir.",
        "Estos satélites cartografían el movimiento del suelo, el carbono forestal y las fugas de metano.",
        "Cartografían el ozono en todo el planeta.",
        "Muchos de sus datos son libres para cualquiera.",
    ],
    ("it", "Earth_Observation.html"): [
        "Non si può proteggere ciò che non si può misurare.",
        "Questi satelliti mappano i movimenti del suolo, il carbonio delle foreste e le perdite di metano.",
        "Mappano l'ozono di tutto il pianeta.",
        "Gran parte dei loro dati è gratuita per tutti.",
    ],
    ("ar", "Earth_Observation.html"): [
        "لا يمكنك حماية ما لا يمكنك قياسه.",
        "ترسم هذه الأقمار الصناعية خرائط تحرك الأرض وكربون الغابات وتسربات الميثان.",
        "وترسم الأوزون فوق الكوكب كله.",
        "وكثير من بياناتها متاح مجانًا للجميع.",
    ],
    ("", "Deforestation.html"): [
        "Forests come back when people plant and protect them.",
        "Life Terra reports more than 36 million trees planted with partners.",
        "Terraformation restores native, biodiverse forests from seed.",
        "Saving Planets' Three Trees rule replaces every tree removed with three.",
    ],
    ("fr", "Deforestation.html"): [
        "Les forêts reviennent quand on les plante et qu'on les protège.",
        "Life Terra déclare plus de 36 millions d'arbres plantés avec ses partenaires.",
        "Terraformation restaure des forêts natives et biodiversifiées à partir de graines.",
        "La règle Three Trees de Saving Planets remplace chaque arbre abattu par trois.",
    ],
    ("es", "Deforestation.html"): [
        "Los bosques vuelven cuando la gente los planta y los protege.",
        "Life Terra informa de más de 36 millones de árboles plantados con sus socios.",
        "Terraformation restaura bosques nativos y biodiversos a partir de semillas.",
        "La regla Three Trees de Saving Planets sustituye cada árbol talado por tres.",
    ],
    ("it", "Deforestation.html"): [
        "Le foreste tornano quando le persone le piantano e le proteggono.",
        "Life Terra dichiara oltre 36 milioni di alberi piantati con i suoi partner.",
        "Terraformation ripristina foreste autoctone e ricche di biodiversità partendo dal seme.",
        "La regola Tre Alberi di Saving Planets sostituisce ogni albero rimosso con tre.",
    ],
    ("ar", "Deforestation.html"): [
        "تعود الغابات حين يزرعها الناس ويحمونها.",
        "وتفيد Life Terra بزراعة أكثر من 36 مليون شجرة مع شركائها.",
        "تستعيد Terraformation غابات محلية متنوعة بيولوجيًا من البذور.",
        "وتستبدل قاعدة Three Trees الخاصة بـ Saving Planets كل شجرة تُزال بثلاث.",
    ],
    ("he", "Deforestation.html"): [
        "יערות חוזרים כשאנשים שותלים ומגינים עליהם.",
        "Life Terra מדווחת על יותר מ-36 מיליון עצים שנשתלו עם שותפים.",
        "Terraformation משקמת יערות מקומיים ומגוונים מזרע.",
        "כלל \"שלושה עצים\" של Saving Planets מחליף כל עץ שנכרת בשלושה.",
    ],
    ("he", "Earth_Observation.html"): [
        "אי אפשר להגן על מה שאי אפשר למדוד.",
        "הלוויינים האלה ממפים קרקע זזה, פחמן ביערות ודליפות מתאן.",
        "הם ממפים את האוזון מעל כל כדור הארץ.",
        "הרבה מהנתונים שלהם חופשיים לשימוש לכל אחד.",
    ],
    ("", "Rivers.html"): [
        "Rivers carry plastic from land to the sea.",
        "Catching it in the river is one of the most direct fixes.",
        "This hub covers The Ocean Cleanup's Interceptors, Sungai Watch's trash barriers in Indonesia and The Great Bubble Barrier in the Netherlands.",
        "Each solution page lists its own sourced figures.",
    ],
    ("fr", "Rivers.html"): [
        "Les rivières transportent le plastique de la terre vers la mer.",
        "Le capter dans la rivière est l'une des solutions les plus directes.",
        "Ce pôle couvre les Interceptors de The Ocean Cleanup, les barrages à déchets de Sungai Watch en Indonésie et The Great Bubble Barrier aux Pays-Bas.",
        "Chaque page de solution indique ses propres chiffres sourcés.",
    ],
    ("es", "Rivers.html"): [
        "Los ríos llevan plástico de la tierra al mar.",
        "Atraparlo en el río es una de las soluciones más directas.",
        "Este centro temático cubre los Interceptors de The Ocean Cleanup, las barreras de basura de Sungai Watch en Indonesia y The Great Bubble Barrier en los Países Bajos.",
        "Cada página de solución incluye sus propias cifras con fuentes.",
    ],
    ("it", "Rivers.html"): [
        "I fiumi portano la plastica dalla terra al mare.",
        "Catturarla nel fiume è una delle soluzioni più dirette.",
        "Questa sezione presenta gli Interceptor di The Ocean Cleanup, le barriere per rifiuti di Sungai Watch in Indonesia e The Great Bubble Barrier nei Paesi Bassi.",
        "Ogni pagina riporta i propri dati con le fonti.",
    ],
    ("ar", "Rivers.html"): [
        "تنقل الأنهار البلاستيك من اليابسة إلى البحر.",
        "فالتقاطه في النهر من أكثر الحلول مباشرة.",
        "ويغطي هذا المحور أجهزة Interceptor التابعة لـ The Ocean Cleanup، وحواجز النفايات لدى Sungai Watch في إندونيسيا، وThe Great Bubble Barrier في هولندا.",
        "وتذكر كل صفحة حل أرقامها الموثقة بمصادرها.",
    ],
    ("he", "Rivers.html"): [
        "נהרות נושאים פלסטיק מהיבשה אל הים.",
        "לכידתו בנהר היא אחד הפתרונות הישירים ביותר.",
        "המרכז הזה מכסה את המיירטים של The Ocean Cleanup, את מחסומי האשפה של Sungai Watch באינדונזיה ואת The Great Bubble Barrier בהולנד.",
        "בכל דף פתרון מופיעים הנתונים שלו עם מקורות.",
    ],
    ("", "Space.html"): [
        "Space is part of Earth's environment.",
        "This hub collects work that keeps orbit usable and moves some of Earth's load off the ground.",
        "That work is debris-removal companies Astroscale and ClearSpace, orbital data centers, and Jupiter, the natural debris shield.",
        "Each solution page carries its own sourced figures, with company figures labeled.",
    ],
    ("fr", "Space.html"): [
        "L'espace fait partie de l'environnement de la Terre.",
        "Ce pôle rassemble les travaux qui gardent l'orbite utilisable et déplacent une partie de la charge de la Terre hors du sol.",
        "Ces travaux sont les entreprises de retrait de débris Astroscale et ClearSpace, les centres de données orbitaux et Jupiter, le bouclier naturel contre les débris.",
        "Chaque page de solution porte ses propres chiffres sourcés, les chiffres d'entreprise étant signalés.",
    ],
    ("es", "Space.html"): [
        "El espacio forma parte del entorno de la Tierra.",
        "Este centro temático reúne el trabajo que mantiene la órbita utilizable y saca parte de la carga de la Tierra del suelo.",
        "Ese trabajo son las empresas de retirada de basura Astroscale y ClearSpace, los centros de datos orbitales y Júpiter, el escudo natural contra los residuos.",
        "Cada página de solución incluye sus propias cifras con fuentes, con las cifras de empresas señaladas.",
    ],
    ("it", "Space.html"): [
        "Lo spazio fa parte dell'ambiente terrestre.",
        "Questa sezione raccoglie il lavoro che mantiene l'orbita utilizzabile e alleggerisce un po' il carico sulla Terra.",
        "Quel lavoro sono le aziende di rimozione dei detriti Astroscale e ClearSpace, i data center orbitali e Giove, lo scudo naturale contro i detriti.",
        "Ogni pagina riporta i propri dati con le fonti, con i dati aziendali indicati come tali.",
    ],
    ("ar", "Space.html"): [
        "الفضاء جزء من بيئة الأرض.",
        "يجمع هذا المحور الأعمال التي تُبقي المدار صالحًا للاستخدام وتنقل بعض أعباء الأرض بعيدًا عن سطحها.",
        "وهذه الأعمال هي شركتا إزالة الحطام Astroscale وClearSpace، ومراكز البيانات المدارية، والمشتري، درع الحطام الطبيعي.",
        "وتحمل كل صفحة حل أرقامها الموثقة بمصادرها، مع الإشارة إلى أرقام الشركات.",
    ],
    ("he", "Space.html"): [
        "החלל הוא חלק מהסביבה של כדור הארץ.",
        "המרכז הזה מרכז עבודה ששומרת על המסלול שמיש ומעבירה חלק מהעומס של כדור הארץ מהקרקע.",
        "העבודה הזו היא חברות הסרת הפסולת Astroscale ו-ClearSpace, מרכזי נתונים במסלול, וצדק, מגן הפסולת הטבעי.",
        "בכל דף פתרון מופיעים הנתונים שלו עם מקורות, ונתוני חברות מסומנים.",
    ],
    ("", "Space_Weather.html"): [
        "Earth is protected by layers.",
        "The layers are the Sun's own bubble, our planet's magnetic field, and the air itself.",
        "Space weather is what happens when the Sun pushes on those shields.",
        "The missions on this page watch the Sun so power grids, satellites and astronauts get warning in time.",
    ],
    ("fr", "Space_Weather.html"): [
        "La Terre est protégée par des couches.",
        "Ces couches sont la bulle du Soleil lui-même, le champ magnétique de notre planète et l'air lui-même.",
        "La météo spatiale, c'est ce qui arrive quand le Soleil pousse sur ces boucliers.",
        "Les missions de cette page observent le Soleil pour que réseaux électriques, satellites et astronautes soient avertis à temps.",
    ],
    ("es", "Space_Weather.html"): [
        "La Tierra está protegida por capas.",
        "Esas capas son la propia burbuja del Sol, el campo magnético de nuestro planeta y el propio aire.",
        "El clima espacial es lo que ocurre cuando el Sol empuja esos escudos.",
        "Las misiones de esta página vigilan el Sol para que redes eléctricas, satélites y astronautas reciban aviso a tiempo.",
    ],
    ("it", "Space_Weather.html"): [
        "La Terra è protetta da più strati.",
        "Gli strati sono la bolla del Sole stesso, il campo magnetico del pianeta e l'aria.",
        "Il meteo spaziale è ciò che accade quando il Sole spinge contro questi scudi.",
        "Le missioni di questa pagina osservano il Sole perché reti elettriche, satelliti e astronauti ricevano l'allerta in tempo.",
    ],
    ("ar", "Space_Weather.html"): [
        "الأرض محمية بطبقات.",
        "وهذه الطبقات هي فقاعة الشمس نفسها، والمجال المغناطيسي لكوكبنا، والهواء ذاته.",
        "والطقس الفضائي هو ما يحدث حين تضغط الشمس على هذه الدروع.",
        "وتراقب المهام في هذه الصفحة الشمس كي تتلقى شبكات الكهرباء والأقمار الصناعية ورواد الفضاء الإنذار في الوقت المناسب.",
    ],
    ("he", "Space_Weather.html"): [
        "כדור הארץ מוגן בשכבות.",
        "השכבות הן הבועה של השמש עצמה, השדה המגנטי של כוכב הלכת שלנו, והאוויר עצמו.",
        "מזג אוויר בחלל הוא מה שקורה כשהשמש לוחצת על המגנים האלה.",
        "המשימות בדף הזה צופות בשמש כדי שרשתות חשמל, לוויינים ואסטרונאוטים יקבלו התרעה בזמן.",
    ],
}


def four(paragraphs: list[str], lang: str, name: str) -> list[str]:
    picked = HAND.get((lang, name))
    if picked:
        return picked
    sents: list[str] = []
    for p in paragraphs:
        sents.extend(sentences(p))
    if len(sents) > 4:
        sents = sents[:4]
    return sents


def strip_hero(section: str, bluf: str) -> str:
    section = re.sub(r'<div class="spx-slide[\s\S]*?</div>', "", section)
    section = re.sub(r'<span class="spb-sweep"[^>]*></span>', "", section)
    section = re.sub(r'<span class="hero-credit[\s\S]*?</span>', "", section)
    section = re.sub(r'<button type="button" class="spb-pause"[\s\S]*?</button>', "", section)
    section = re.sub(r'<p class="sp-art-credit">[\s\S]*?</p>', "", section)
    section = section.replace("<!-- ANIMBAN:START -->", "").replace("<!-- ANIMBAN:END -->", "")
    if "hub-bluf" not in section and bluf:
        section = section.replace("</h1>", "</h1><p class=\"hub-bluf\">" + bluf + "</p>", 1)
    return section


def hub_file(lang: str, name: str) -> Path:
    return ROOT / lang / name if lang else ROOT / name


def statement_section(text: str):
    match = re.search(r'<section\b[^>]*\bimpact\b[^>]*>[\s\S]*?</section>', text)
    if not match:
        return None
    heading = re.search(r'<h2[^>]*>([^<]+)', match.group(0))
    if not heading or heading.group(1).strip() not in STATEMENT:
        return None
    return match


def place_showcase(text: str) -> str:
    """Keep the feature-policy line, and sit it flush under the quiz.

    The words stay. On a hub with no quiz the same line sits in the
    equivalent spot: immediately after the missions group, before the
    next-hub link.
    """
    match = re.search(r'<!-- FEATPOL:START -->.*?<!-- FEATPOL:END -->', text, re.S)
    if not match:
        return text
    block = match.group(0).strip()
    quiz = re.search(r'<!-- QUIZ:END -->', text)
    if quiz and quiz.end() <= match.start() and text[quiz.end():match.start()].strip() == '':
        return text
    nxt = re.search(r'<section class="donate-banner|<section class="next-solutions"', text)
    if not quiz and nxt and match.end() <= nxt.start() and text[match.end():nxt.start()].strip() == '':
        return text
    text = text[:match.start()] + text[match.end():]
    if quiz and quiz.start() < match.start():
        at = quiz.end()
    else:
        nxt = re.search(r'<section class="donate-banner|<section class="next-solutions"', text)
        at = nxt.start() if nxt else match.start()
    piece = '\n' + block + '\n'
    return text[:at] + piece + text[at:]


def apply_hub(path: Path, lang: str) -> str:
    text = path.read_text(encoding="utf-8")
    imp = statement_section(text)
    bluf = ""
    if imp and "hub-bluf" not in text:
        sents = four(impact_paragraphs(imp.group(0)), lang, path.name)
        if len(sents) != 4:
            return f"short:{len(sents)}"
        bluf = " ".join(html.escape(s, quote=False) for s in sents)
    hero = re.search(r'<section class="page-hero[\s\S]*?</section>', text)
    if not hero:
        return "no-hero"
    text = text[:hero.start()] + strip_hero(hero.group(0), bluf) + text[hero.end():]
    imp = statement_section(text)
    removed = False
    if imp:
        text = text[:imp.start()] + text[imp.end():]
        removed = True
    text = place_showcase(text)
    path.write_text(text, encoding="utf-8")
    if removed:
        return "removed"
    return "ok" if "hub-bluf" in text else "no-impact"


def apply_topics(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    if "topics-page" not in text:
        text = text.replace('class="toc-sub"', 'class="toc-sub pranjay topics-page"', 1)
    hero = re.search(r'<section class="page-hero[\s\S]*?</section>', text)
    if hero:
        text = text[:hero.start()] + strip_hero(hero.group(0), "") + text[hero.end():]
    prefix = "../" if path.parent != ROOT else ""
    href = prefix + "assets/pranjay.css?v=PRANJAYHASH"
    if "pranjay.css" not in text:
        link = (
            f'<link rel="preload" as="style" href="{href}" onload="this.onload=null;this.rel=\'stylesheet\'">'
            f'<noscript class="crit-ns"><link rel="stylesheet" href="{href}"></noscript>\n'
        )
        marker = "extras.css?v="
        at = text.find(marker)
        if at < 0:
            raise SystemExit(f"no extras.css in {path}")
        end = text.find("\n", at)
        text = text[:end + 1] + link + text[end + 1:]
    path.write_text(text, encoding="utf-8")


def main() -> None:
    for lang in LANGS:
        for name in HUBS:
            path = hub_file(lang, name)
            print(f"{lang or 'en':2} {name:28} {apply_hub(path, lang)}")
    for lang in LANGS:
        path = hub_file(lang, "Topics.html")
        apply_topics(path)
        print("topics", lang or "en")


if __name__ == "__main__":
    main()
