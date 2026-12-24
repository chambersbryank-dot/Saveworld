#!/usr/bin/env python3
"""Point share cards that still used the beach at a credited agency photo.

The photo file name is new (…-20261129.jpg) so a previously shared link can refetch.
Og tags stay absolute https URLs. credits.json is the record build-og.py reads.
"""
import html
import json
import os
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://www.savingplanets.com/'
MEDIA = 'https://media.savingplanets.com/'  # Dec 14: share images are served from R2 (r2-og-sync.yml)
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']

def A(en, fr, es, ar, it, he):
    return {'en': en, 'fr': fr, 'es': es, 'ar': ar, 'it': it, 'he': he}

IMAGES = {
    'x59': {
        'file': 'assets/og/share/x59-sunrise-20261129.jpg',
        'webp': 'assets/og/share/x59-sunrise-20261129.webp',
        'credit': 'NASA/Jim Ross',
        'nasa_id': 'AFRC2026-0048-41',
        'date': '2026-03-12',
        'title': 'NASA’s X-59 at Sunrise',
        'source': 'https://images.nasa.gov/details/AFRC2026-0048-41',
        'alt': A(
            'NASA’s X-59 at sunrise. NASA/Jim Ross (AFRC2026-0048-41).',
            'Le X-59 de la NASA au lever du soleil. NASA/Jim Ross (AFRC2026-0048-41).',
            'El X-59 de la NASA al amanecer. NASA/Jim Ross (AFRC2026-0048-41).',
            'طائرة X-59 التابعة لناسا عند الشروق. NASA/Jim Ross (AFRC2026-0048-41).',
            'L’X-59 della NASA all’alba. NASA/Jim Ross (AFRC2026-0048-41).',
            'מטוס ה-X-59 של נאס״א בזריחה. NASA/Jim Ross (AFRC2026-0048-41).',
        ),
    },
    'f15': {
        'file': 'assets/og/share/f15-shock-20261129.jpg',
        'webp': 'assets/og/share/f15-shock-20261129.webp',
        'credit': 'NASA/Steve Freeman',
        'nasa_id': 'AFRC2024-0110-13',
        'date': '2024-08-06',
        'title': 'NASA’s F-15B Conducts Calibration Flight for Shock Sensing Probe',
        'source': 'https://images.nasa.gov/details/AFRC2024-0110-13',
        'alt': A(
            'NASA F-15B in flight. NASA/Steve Freeman (AFRC2024-0110-13).',
            'F-15B de la NASA en vol. NASA/Steve Freeman (AFRC2024-0110-13).',
            'F-15B de la NASA en vuelo. NASA/Steve Freeman (AFRC2024-0110-13).',
            'طائرة F-15B التابعة لناسا في الجو. NASA/Steve Freeman (AFRC2024-0110-13).',
            'F-15B della NASA in volo. NASA/Steve Freeman (AFRC2024-0110-13).',
            'מטוס F-15B של נאס״א בטיסה. NASA/Steve Freeman (AFRC2024-0110-13).',
        ),
    },
    'wing': {
        'file': 'assets/og/share/wing-model-20261129.jpg',
        'webp': 'assets/og/share/wing-model-20261129.webp',
        'credit': 'NASA/Steve Freeman',
        'nasa_id': 'AFRC2024-0142-079',
        'date': '2024-09-26',
        'title': 'NASA Armstrong Competes Efficient Wing Model Tests',
        'source': 'https://images.nasa.gov/details/AFRC2024-0142-079',
        'alt': A(
            'NASA Armstrong wing-model test. NASA/Steve Freeman (AFRC2024-0142-079).',
            'Essai d’une maquette d’aile à la NASA Armstrong. NASA/Steve Freeman (AFRC2024-0142-079).',
            'Ensayo de un modelo de ala en NASA Armstrong. NASA/Steve Freeman (AFRC2024-0142-079).',
            'اختبار نموذج جناح في ناسا أرمسترونغ. NASA/Steve Freeman (AFRC2024-0142-079).',
            'Prova di un modello d’ala alla NASA Armstrong. NASA/Steve Freeman (AFRC2024-0142-079).',
            'ניסוי דגם כנף בנאס״א ארמסטרונג. NASA/Steve Freeman (AFRC2024-0142-079).',
        ),
    },
    'icing': {
        'file': 'assets/og/share/icing-tunnel-20261129.jpg',
        'webp': 'assets/og/share/icing-tunnel-20261129.webp',
        'credit': 'NASA/GRC/Quentin Schwinn',
        'nasa_id': 'GRC-2026-C-02773',
        'date': '2026-06-09',
        'title': 'FY26-2225-SFD Droplet Testing in IRT',
        'source': 'https://images.nasa.gov/details/GRC-2026-C-02773',
        'alt': A(
            'Icing test in NASA Glenn’s tunnel. NASA/GRC/Quentin Schwinn (GRC-2026-C-02773).',
            'Essai de givrage dans la soufflerie du NASA Glenn. NASA/GRC/Quentin Schwinn (GRC-2026-C-02773).',
            'Ensayo de hielo en el túnel del NASA Glenn. NASA/GRC/Quentin Schwinn (GRC-2026-C-02773).',
            'اختبار تجمد في نفق ناسا غلين. NASA/GRC/Quentin Schwinn (GRC-2026-C-02773).',
            'Prova di ghiaccio nella galleria del NASA Glenn. NASA/GRC/Quentin Schwinn (GRC-2026-C-02773).',
            'ניסוי הקרחה במנהרת נאס״א גלן. NASA/GRC/Quentin Schwinn (GRC-2026-C-02773).',
        ),
    },
    'artemis': {
        'file': 'assets/og/share/artemis-ii-pad-20261129.jpg',
        'webp': 'assets/og/share/artemis-ii-pad-20261129.webp',
        'credit': 'NASA/Brandon Hancock',
        'nasa_id': 'KSC_033026_Artemis II at Launch Pad 39B_T-2-4',
        'date': '2026-03-29',
        'title': "NASA's SLS Rocket and Orion Spacecraft at Sunset",
        'source': 'https://images.nasa.gov/details/KSC_033026_Artemis%20II%20at%20Launch%20Pad%2039B_T-2-4',
        'alt': A(
            'NASA’s SLS rocket and Orion spacecraft at Launch Pad 39B. NASA/Brandon Hancock.',
            'La fusée SLS et le vaisseau Orion de la NASA au pas de tir 39B. NASA/Brandon Hancock.',
            'El cohete SLS y la nave Orion de la NASA en la plataforma 39B. NASA/Brandon Hancock.',
            'صاروخ SLS ومركبة Orion التابعين لناسا على منصة الإطلاق 39B. NASA/Brandon Hancock.',
            'Il razzo SLS e la navicella Orion della NASA alla rampa 39B. NASA/Brandon Hancock.',
            'טיל ה-SLS וחללית אוריון של נאס״א בכן השיגור 39B. NASA/Brandon Hancock.',
        ),
    },
    'nozzle': {
        'file': 'assets/og/share/wind-tunnel-20261129.jpg',
        'webp': 'assets/og/share/wind-tunnel-20261129.webp',
        'credit': 'NASA/Brandon Torres',
        'nasa_id': 'ACD25-0156-021',
        'date': '2025-07-31',
        'title': 'NASA, SpaceX Advance Wind Tunnel Tests at NASA Ames',
        'source': 'https://images.nasa.gov/details/ACD25-0156-021',
        'alt': A(
            'Rocket-engine model for a NASA Ames wind-tunnel test. NASA/Brandon Torres (ACD25-0156-021).',
            'Maquette de moteur-fusée pour un essai en soufflerie à la NASA Ames. NASA/Brandon Torres (ACD25-0156-021).',
            'Modelo de motor cohete para un ensayo en túnel de viento en NASA Ames. NASA/Brandon Torres (ACD25-0156-021).',
            'نموذج محرك صاروخي لاختبار نفق رياح في ناسا أيمز. NASA/Brandon Torres (ACD25-0156-021).',
            'Modello di motore a razzo per una prova in galleria del vento alla NASA Ames. NASA/Brandon Torres (ACD25-0156-021).',
            'דגם מנוע רקטי לניסוי מנהרת רוח בנאס״א איימס. NASA/Brandon Torres (ACD25-0156-021).',
        ),
    },
    'cockpit': {
        'file': 'assets/og/share/x59-cockpit-20261129.jpg',
        'webp': 'assets/og/share/x59-cockpit-20261129.webp',
        'credit': 'Garry Tice',
        'nasa_id': 'LRC-2023-H1_P_X-59-71',
        'date': '2023-05-10',
        'title': 'Quesst Mission- NASA Test Pilot Nils Larson Inspects X-59’s Cockpit',
        'source': 'https://images.nasa.gov/details/LRC-2023-H1_P_X-59-71',
        'alt': A(
            'NASA test pilot in the X-59 cockpit. Garry Tice (LRC-2023-H1_P_X-59-71).',
            'Pilote d’essai de la NASA dans le cockpit du X-59. Garry Tice (LRC-2023-H1_P_X-59-71).',
            'Piloto de pruebas de la NASA en la cabina del X-59. Garry Tice (LRC-2023-H1_P_X-59-71).',
            'طيار اختبار في قمرة X-59 التابعة لناسا. Garry Tice (LRC-2023-H1_P_X-59-71).',
            'Pilota collaudatore della NASA nell’abitacolo dell’X-59. Garry Tice (LRC-2023-H1_P_X-59-71).',
            'טייס ניסוי של נאס״א בתא ה-X-59. Garry Tice (LRC-2023-H1_P_X-59-71).',
        ),
    },
    'mission': {
        'file': 'assets/og/share/mission-control-20261129.jpg',
        'webp': 'assets/og/share/mission-control-20261129.webp',
        'credit': 'NASA/Kim Shiflett',
        'nasa_id': 'KSC-20230720-PH-KLS01_0160',
        'date': '2023-07-20',
        'title': 'Artemis II Launch Simulation',
        'source': 'https://images.nasa.gov/details/KSC-20230720-PH-KLS01_0160',
        'alt': A(
            'Artemis II launch simulation. NASA/Kim Shiflett (KSC-20230720-PH-KLS01_0160).',
            'Simulation de lancement d’Artemis II. NASA/Kim Shiflett (KSC-20230720-PH-KLS01_0160).',
            'Simulación del lanzamiento de Artemis II. NASA/Kim Shiflett (KSC-20230720-PH-KLS01_0160).',
            'محاكاة إطلاق Artemis II. NASA/Kim Shiflett (KSC-20230720-PH-KLS01_0160).',
            'Simulazione del lancio di Artemis II. NASA/Kim Shiflett (KSC-20230720-PH-KLS01_0160).',
            'הדמיית שיגור ארטמיס 2. NASA/Kim Shiflett (KSC-20230720-PH-KLS01_0160).',
        ),
    },
    'epic': {
        'file': 'assets/og/share/epic-earth-20261129.jpg',
        'webp': 'assets/og/share/epic-earth-20261129.webp',
        'credit': 'NASA/NOAA DSCOVR EPIC',
        'nasa_id': 'GSFC_20171208_Archive_e000678',
        'date': '2017-12-08',
        'title': 'Earth from DSCOVR EPIC',
        'source': 'https://images.nasa.gov/details/GSFC_20171208_Archive_e000678',
        'alt': A(
            'Earth, from NASA/NOAA DSCOVR EPIC (GSFC_20171208_Archive_e000678).',
            'La Terre, vue par NASA/NOAA DSCOVR EPIC (GSFC_20171208_Archive_e000678).',
            'La Tierra, desde NASA/NOAA DSCOVR EPIC (GSFC_20171208_Archive_e000678).',
            'الأرض من NASA/NOAA DSCOVR EPIC (GSFC_20171208_Archive_e000678).',
            'La Terra, da NASA/NOAA DSCOVR EPIC (GSFC_20171208_Archive_e000678).',
            'כדור הארץ, NASA/NOAA DSCOVR EPIC (GSFC_20171208_Archive_e000678).',
        ),
    },
    'bahamas': {
        'file': 'assets/og/share/bahamas-iss-20261129.jpg',
        'webp': 'assets/og/share/bahamas-iss-20261129.webp',
        'credit': 'NASA (ISS071-E-449837, July 24, 2024)',
        'nasa_id': 'ISS071-E-449837',
        'date': '2024-07-24',
        'title': 'The Bahamas and the Atlantic from the International Space Station',
        'source': 'https://images.nasa.gov/details/iss071e449837',
        'alt': A(
            'The Bahamas and the Atlantic from the International Space Station. NASA (ISS071-E-449837, July 24, 2024).',
            'Les Bahamas et l’Atlantique depuis la Station spatiale internationale. NASA (ISS071-E-449837, July 24, 2024).',
            'Las Bahamas y el Atlántico desde la Estación Espacial Internacional. NASA (ISS071-E-449837, July 24, 2024).',
            'جزر البهاما والمحيط الأطلسي من محطة الفضاء الدولية. NASA (ISS071-E-449837, July 24, 2024).',
            'Le Bahamas e l’Atlantico dalla Stazione Spaziale Internazionale. NASA (ISS071-E-449837, July 24, 2024).',
            'איי בהאמה והאוקיינוס האטלנטי מתחנת החלל הבין-לאומית. NASA (ISS071-E-449837, July 24, 2024).',
        ),
    },
}

# Page -> image key. These were the pages whose share photo was the beach or the beach card.
PAGES = {
    'Undergraduate_Studies.html': 'x59',
    # 'Intro_to_Aerospace_Engineering.html': Dec 24 2026, English and Spanish now use its own course card (scripts/course-og.py); kept on rerun
    'Aircraft_Performance.html': 'x59',
    'Sustainable_Aviation.html': 'x59',
    # 'Physics_I.html': Dec 17 2026, now its own per-language course card (scripts/course-og.py), kept on rerun
    # 'Dynamics.html': Dec 24 2026, English and Spanish now use its own course card (scripts/course-og.py); kept on rerun
    'Aerospace_Structures.html': 'wing',
    # 'Mechanics_of_Materials.html': Dec 24 2026, English and Spanish now use its own course card (scripts/course-og.py); kept on rerun
    # 'Statics.html': Dec 24 2026, English and Spanish now use its own course card (scripts/course-og.py); kept on rerun
    'Capstone_Design.html': 'wing',
    # 'Engineering_Graphics_CAD.html': Dec 24 2026, English and Spanish now use its own course card (scripts/course-og.py); kept on rerun
    'Fluid_Mechanics.html': 'icing',
    'Heat_Transfer.html': 'icing',
    'Propulsion.html': 'nozzle',
    'Aerodynamics_I.html': 'nozzle',
    'Thermodynamics.html': 'artemis',
    'Spacecraft_Design.html': 'artemis',
    'Orbital_Mechanics.html': 'artemis',
    # 'Calculus_I.html', 'Calculus_II.html', 'Calculus_III.html': Dec 17 2026, now their own per-language course cards
    # (scripts/course-og.py), kept below on rerun
    # 'Differential_Equations.html': Dec 24 2026, English and Spanish now use its own course card (scripts/course-og.py); kept on rerun
    'Avionics_Systems_Engineering.html': 'cockpit',
    'Flight_Dynamics_Controls.html': 'cockpit',
    # 'Circuits.html': Dec 24 2026, English and Spanish now use its own course card (scripts/course-og.py); kept on rerun
    'Physics_II.html': 'cockpit',
    # 'Intro_to_Programming.html': Dec 24 2026, English and Spanish now use its own course card (scripts/course-og.py); kept on rerun
    'Numerical_Methods.html': 'mission',
    # 'Linear_Algebra.html': Dec 24 2026, English and Spanish now use its own course card (scripts/course-og.py); kept on rerun
    'index.html': 'epic',
    'Accessibility.html': 'epic',
    'Big_Questions.html': 'epic',
    'Terms.html': 'epic',
    'Earth_Satellite_Explorer.html': 'epic',
    'Probability_Statistics.html': 'epic',
    # 'General_Chemistry_I.html': Dec 24 2026, English and Spanish now use its own course card (scripts/course-og.py); kept on rerun
    '4ocean.html': 'bahamas',
    'Plastic_Bank.html': 'bahamas',
}

TITLES = {
    'Undergraduate_Studies.html': A(
        'B.S. Aerospace Engineering (Self-Study) | Saving Planets',
        'Génie aérospatial, B. Sc. (autoformation) | Saving Planets',
        'Ingeniería aeroespacial, B.S. (autoestudio) | Saving Planets',
        'بكالوريوس هندسة الطيران والفضاء (تعلّم ذاتي) | Saving Planets',
        'Ingegneria aerospaziale, B.S. (autoapprendimento) | Saving Planets',
        'תואר ראשון בהנדסת אווירונאוטיקה וחלל (לימוד עצמי) | Saving Planets',
    ),
}


def sub_attr(text, prop, value):
    esc = html.escape(value, quote=True)
    pat = rf'(<{prop} content=")[^"]*(")'
    n, k = re.subn(pat, rf'\g<1>{esc}\2', text, count=1)
    if k != 1:
        raise SystemExit(f'missing {prop}')
    return n


def patch(path, image_key, lang, title):
    text = path.read_text(encoding='utf-8')
    url = MEDIA + IMAGES[image_key]['file']
    alt = IMAGES[image_key]['alt'][lang]
    text = sub_attr(text, 'meta property="og:image"', url)
    text = sub_attr(text, 'meta name="twitter:image"', url)
    text = sub_attr(text, 'meta property="og:image:alt"', alt)
    if 'og:image:width" content="1200"' not in text or 'og:image:height" content="630"' not in text:
        raise SystemExit('size tags missing ' + str(path))
    if 'twitter:card" content="summary_large_image"' not in text:
        raise SystemExit('twitter card missing ' + str(path))
    if title:
        text = sub_attr(text, 'meta property="og:title"', title)
        text = sub_attr(text, 'meta name="twitter:title"', title)
    path.write_text(text, encoding='utf-8')


def main():
    os.chdir(ROOT)
    for spec in IMAGES.values():
        im = Image.open(spec['file'])
        if im.size != (1200, 630):
            raise SystemExit(f'{spec["file"]} is {im.size}')
        if not Path(spec['webp']).exists():
            raise SystemExit('missing webp ' + spec['webp'])
    n = 0
    for page, key in PAGES.items():
        for lang in LANGS:
            path = ROOT / page if lang == 'en' else ROOT / lang / page
            if not path.exists():
                raise SystemExit('missing ' + str(path))
            title = TITLES.get(page, {}).get(lang)
            patch(path, key, lang, title)
            n += 1
    record = {
        'note': 'Share photos that replaced the beach default. JPG is the og:image. WebP is the same frame.',
        'images': {k: {kk: vv for kk, vv in spec.items() if kk != 'alt'} | {'alt': spec['alt']} for k, spec in IMAGES.items()},
        'pages': {page: {'image': key, 'file': IMAGES[key]['file']} for page, key in PAGES.items()},
    }
    # Dec 17 2026: keep course cards made by their own scripts (entries with per-language 'files', e.g. Calculus III).
    old = Path('assets/og/share/credits.json')
    if old.exists():
        for page, spec in json.loads(old.read_text(encoding='utf-8')).get('pages', {}).items():
            if 'files' in spec and page not in record['pages']:
                record['pages'][page] = spec
    Path('assets/og/share/credits.json').write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    # Remember the new photo so a later card build does not keep the beach as the source.
    man_path = Path('assets/og/manifest.json')
    man = json.loads(man_path.read_text(encoding='utf-8'))
    for page, key in PAGES.items():
        man['src:' + page] = IMAGES[key]['file']
    man_path.write_text(json.dumps(man, indent=0, sort_keys=True), encoding='utf-8')
    print(f'share cards: {n} language pages, {len(IMAGES)} photos')


if __name__ == '__main__':
    main()
