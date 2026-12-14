"""Engineering Graphics & CAD films (Dec 13 2026, work in progress; course.py will import these).

Every film was checked on YouTube on Dec 13 2026 (title, channel, length, upload date, playableInEmbed = true, listed):
- NPTEL "Engineering Graphics and Design", Prof. Naresh V. Datla and Prof. S. R. Kale, IIT Delhi: channel "NPTEL IIT Delhi",
  playlist PLp6ek2hDcoNCjoRLQ4rjpCozisCACBxKA; course page https://nptel.ac.in/courses/112102304 .
- NPTEL "Fundamentals of Additive Manufacturing Technologies", Prof. Sajan Kapil, IIT Guwahati: channel "NPTEL IIT Guwahati",
  playlist PLwdnzlV3ogoWI8QEu4hsT-n_r8UbWbquy; course page https://archive.nptel.ac.in/noc/courses/noc21/SEM2/noc21-me115/ .
  (Lectures 1, 2 and 18 are unlisted on YouTube, so they are not used.)
- NPTEL "System Design for Sustainability", Prof. Sharmistha Banerjee, IIT Guwahati: channel "NPTEL IIT Guwahati"; course page
  https://nptel.ac.in/courses/107103081 (its week 12 lists "Design for Sustainability – Engineering Design Criteria and Guidelines"; the course page
  says "Distributed under Creative Commons Attribution-NonCommercial-ShareAlike"). Both videos checked on YouTube Dec 13 2026 (embeddable, listed).
NPTEL states on https://nptel.ac.in/aboutus: "Distributed under Creative Commons Attribution-NonCommercial-ShareAlike."
"""
EGD = 'Engineering Graphics and Design, NPTEL, IIT Delhi'
AMT = 'Fundamentals of Additive Manufacturing Technologies, NPTEL, IIT Guwahati'
SDS = 'System Design for Sustainability, NPTEL, IIT Guwahati'

FILMS = {
    'jEo6VZkaPdI': ('W1 L4 Visualization and drawing', EGD, 4393, '2021-07-16'),
    'S0aPzfgLdk8': ('W2 L4 Sketching', EGD, 2499, '2021-07-29'),
    'YaxmcE1Yx8I': ('W2 L2 Multiview projections', EGD, 1253, '2021-07-29'),
    'OgyP6OgHEIo': ('W2 L3 1st and 3rd angle projections', EGD, 1484, '2021-07-29'),
    'nLX2bMrmn7o': ('W6 L2 Construction of Isometric Drawings', EGD, 1941, '2021-08-27'),
    'E2jFQEhPw9E': ('W5 L1 Section views', EGD, 2544, '2021-08-19'),
    '-wa_PNLvKAE': ('W5 L2 Sectioning practices', EGD, 1564, '2021-08-19'),
    '599ThWCvMVA': ('W5 L3 Auxiliary views', EGD, 1883, '2021-08-19'),
    'P2I1xxBl6Gk': ('W3 L3 Dimensioning', EGD, 2394, '2021-08-05'),
    'g8cFBMc9qcQ': ('W3 L2 Lines', EGD, 1270, '2021-08-05'),
    '5Pj7vkcolXk': ('W7 L1 Working Drawing', EGD, 1758, '2021-09-03'),
    'RqC1SDU7JoI': ('W8 L1 Computer Aided Design', EGD, 1641, '2021-09-10'),
    'CT4rEcUB6Xk': ('W8 L3 Sketching for Solid Modelling', EGD, 2549, '2021-09-10'),
    'oIveOOcF-DA': ('W8 L4 Example 1 Extrude Hole Fillet Chamfer', EGD, 1338, '2021-09-10'),
    '9P8deqSGef4': ('W11 L1 Assembly with constraints', EGD, 1461, '2021-10-01'),
    'Om5FrY7LEos': ('W10 L4 Drawing from Solid Model', EGD, 1352, '2021-09-24'),
    'VRi2LMm6jHU': ('W7 L2 Example Sectional View of Assembly', EGD, 2032, '2021-09-03'),
    'Neb9IdIctmI': ('Lec 4: Slicing Methods (Part A)', AMT, 2558, '2021-08-30'),
    '00bKZfQaHDI': ('Lec 35: Design for Sustainability – Engineering Design Criteria and Guidelines', SDS, 2941, '2024-07-25'),
    'leLWXH_D8mM': ('Lec 6: Diverse Approaches to Design for Sustainability (Part A)', SDS, 4436, '2018-08-04'),
}

# unit -> films, in page order (u5: the working-drawing lecture has no tolerance teaching; u5 says so)
UNIT_FILMS = {
    1: ['jEo6VZkaPdI', 'S0aPzfgLdk8'],
    2: ['YaxmcE1Yx8I', 'OgyP6OgHEIo', 'nLX2bMrmn7o'],
    3: ['E2jFQEhPw9E', '-wa_PNLvKAE', '599ThWCvMVA'],
    4: ['P2I1xxBl6Gk', 'g8cFBMc9qcQ'],
    5: ['5Pj7vkcolXk'],
    6: ['RqC1SDU7JoI', 'CT4rEcUB6Xk', 'oIveOOcF-DA'],
    7: ['9P8deqSGef4', 'Om5FrY7LEos', 'VRi2LMm6jHU'],
    8: ['Neb9IdIctmI'],
    9: ['00bKZfQaHDI', 'leLWXH_D8mM'],
}


def film_who(source):
    if 'IIT Guwahati' in source:
        return 'NPTEL IIT Guwahati', 'YouTube'
    return 'NPTEL IIT Delhi', 'YouTube'
