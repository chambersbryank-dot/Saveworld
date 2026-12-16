"""Flight Dynamics & Controls films (Dec 13 2026, work in progress; course.py imports these).

Every film was checked on YouTube on Dec 13 2026 (title, channel, length, upload date, playableInEmbed = true):
- NPTEL "Flight Dynamics II (Stability)", Prof. Nandan Kumar Sinha, IIT Madras: channel nptelhrd, playlist
  PL54A4E6BABF2F90B9; course page https://archive.nptel.ac.in/courses/101/106/101106042/ . NPTEL states on
  https://nptel.ac.in/aboutus: "Distributed under Creative Commons Attribution-NonCommercial-ShareAlike."
- MIT OpenCourseWare 6.003 Signals and Systems (Fall 2011), Prof. Dennis Freeman: playlist PLUl4u3cNGP61kdPAOC7CzFjJZ8f1eMUxs.
- MIT OpenCourseWare 16.885J Aircraft Systems Engineering (Fall 2005), Lecture 16 "Guidance, Navigation and Control"
  (listed on the OCW video gallery https://ocw.mit.edu/courses/16-885j-aircraft-systems-engineering-fall-2005/video_galleries/video-lectures/).
"""
NPTEL = 'Flight Dynamics II (Stability), NPTEL, IIT Madras'
S003 = '6.003 Signals and Systems (Fall 2011), MIT OpenCourseWare'
A885 = '16.885J Aircraft Systems Engineering (Fall 2005), MIT OpenCourseWare'

FILMS = {
    'kdL36aL6bGQ': ('Mod-01 Lec-01 Earth Atmosphere, Aircraft components, Aircraft nomenclature', NPTEL, 2876, '2012-07-17'),
    'tulXbDwGxHQ': ('Mod-08 Lec-24 Derivation of Angular Motion Equations', NPTEL, 3057, '2012-07-17'),
    'mbV-yK-F5QI': ('Mod-03 Lec-05 Criterion for stability, Wing contribution', NPTEL, 2519, '2012-07-17'),
    'DSKqmHQr8WU': ('Mod-03 Lec-07 Wing plus tail contribution', NPTEL, 2970, '2012-07-17'),
    'LLPtUTQOqYg': ('Mod-04 Lec-08 Static margin and CG limits', NPTEL, 2751, '2012-07-17'),
    'V656woRa_nI': ('Mod-05 Lec-12 Elevator', NPTEL, 2480, '2012-07-17'),
    '5Du9Er1ZxtY': ('Mod-07 Lec-18 Lateral-Directional Stability Derivatives, Fuselage/Vertical fin contribution', NPTEL, 3011, '2012-07-17'),
    'kpYXWqzGkNY': ('Mod-07 Lec-20 Dihedral effect, Various contributions', NPTEL, 2696, '2012-07-17'),
    'KrMJ6YOwnLY': ('Mod-07 Lec-21 Power effects, Roll control, Aileron', NPTEL, 2409, '2012-07-17'),
    'BGSm8s1V5fQ': ('Mod-09 Lec-30 Linear Model and Aircraft Dynamics Modes', NPTEL, 3124, '2012-07-17'),
    '1_OOXZ6_cnI': ("Mod-10 Lec-31 Short Period, Phugoid (Lanchester's formulation)", NPTEL, 2907, '2012-07-17'),
    '8h1qxKCjcHA': ('Mod-11 Lec-35 Spiral, Roll, Dutch roll Mode approximations', NPTEL, 2933, '2012-07-17'),
    'oY7-tEeIpBM': ("Mod-11 Lec-36 Lateral directional Flying Qualities, Routh's Stability criterion", NPTEL, 2706, '2012-07-17'),
    'ZRb8aaA1O3k': ('Mod-13 Lec-40 Stability control/Augmentation', NPTEL, 2671, '2012-07-17'),
    'MRy8xxvsZA4': ('6. Laplace Transform', S003, 2724, '2013-03-15'),
    'K3OFb7RlbVE': ('3. Feedback, Poles, and Fundamental Modes', S003, 3077, '2013-03-15'),
    'TeVSxZgIHAA': ('10. Feedback and Control', S003, 2160, '2013-03-15'),
    '2X7o37pfdp8': ('11. Continuous-Time (CT) Frequency Response and Bode Plot', S003, 3201, '2013-03-15'),
    '5w2BvCPuYY0': ('12. Continuous-Time (CT) Feedback and Control, Part 1', S003, 2972, '2013-03-15'),
    'OksC02Xqe7Q': ('Lec 16: Guidance, Navigation and Control', A885, 6529, '2008-02-04'),
}

# unit -> films, in page order
UNIT_FILMS = {
    1: ['kdL36aL6bGQ', 'tulXbDwGxHQ'],
    2: ['mbV-yK-F5QI', 'DSKqmHQr8WU', 'LLPtUTQOqYg'],
    3: ['V656woRa_nI'],
    4: ['5Du9Er1ZxtY', 'kpYXWqzGkNY', 'KrMJ6YOwnLY'],
    5: ['BGSm8s1V5fQ', '1_OOXZ6_cnI', '8h1qxKCjcHA'],
    6: ['MRy8xxvsZA4'],
    7: ['K3OFb7RlbVE'],
    8: ['TeVSxZgIHAA', 'ZRb8aaA1O3k'],
    9: ['2X7o37pfdp8', '5w2BvCPuYY0', 'oY7-tEeIpBM'],
    10: ['OksC02Xqe7Q'],
}


def film_who(source):
    if 'NPTEL' in source:
        return 'Sinha, N. K.', 'nptelhrd (NPTEL)'
    return 'MIT OpenCourseWare', 'YouTube'
