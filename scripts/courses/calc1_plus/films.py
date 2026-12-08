"""Calculus I films (Dec 7 2026). All MIT OpenCourseWare, CC BY-NC-SA 4.0.
Every id was checked: YouTube oEmbed HTTP 200, playableInEmbed true, not unlisted. Lengths are the
lengthSeconds YouTube reports for each video; dates are the YouTube upload dates."""
STRANG = 'MIT RES.18-005 Highlights of Calculus (Spring 2010), MIT OpenCourseWare'
SC = 'MIT 18.01SC Single Variable Calculus (Fall 2010), MIT OpenCourseWare'
F06 = 'MIT 18.01 Single Variable Calculus (Fall 2006), MIT OpenCourseWare'
# id: (title, source, seconds, upload date)
FILMS = {
    'X9t-u87df3o': ('Gil Strang’s Introduction to Calculus for Highlights for High School', STRANG, 297, '2010-05-05'),
    'UcWsDwg1XwM': ('Big Picture of Calculus', STRANG, 2266, '2010-05-05'),
    'I_ril7ToAi4': ('Inverse Functions f⁻¹(y) and the Logarithm x = ln y', STRANG, 2050, '2010-09-15'),
    'kAv5pahIevE': ('Limits and Continuous Functions', STRANG, 2186, '2010-09-15'),
    'ryLdyDrBfvI': ('Lecture 2: Limits, Continuity; Trigonometric Limits', F06, 3166, '2009-01-16'),
    'Fj7pbLwbSmU': ('Smoothing a Piece-wise Function', SC, 555, '2011-01-07'),
    'WU1m2QQrlho': ('Growth Rate and Log Graphs', STRANG, 1979, '2010-10-27'),
    'aYMt2ZVGd7g': ('Graphing the Arctan Function', SC, 264, '2011-01-10'),
    '_nbtaQtX6JA': ('Definition of the Derivative', SC, 747, '2011-01-07'),
    '55ncRlBZstA': ('Product Rule', SC, 427, '2011-01-07'),
    'yQrKXo89nHA': ('Chains f(g(x)) and the Chain Rule', STRANG, 2120, '2010-09-15'),
    'fK6cu99OSEU': ('Implicit Differentiation', SC, 496, '2011-01-07'),
    'wezQdmwolMU': ('Log and Exponent Derivatives', SC, 419, '2011-01-07'),
    '5q_3FDOkVRQ': ('Lecture 5: Implicit Differentiation, Inverses', F06, 2940, '2009-01-16'),
    'RiRQDZjYkzo': ('Related Rates 1', SC, 471, '2011-01-07'),
    'U0xlKuFqCuI': ('Linear Approximation/Newton’s Method', STRANG, 1901, '2010-09-15'),
    'aWV4khIBvCM': ('Sketching a Curve', SC, 740, '2011-01-07'),
    '-CsEPYeSBsg': ('Closest Point to the Origin', SC, 399, '2011-01-07'),
    'v90JNWCTupk': ('Computing Antiderivatives', SC, 531, '2011-01-07'),
    'twzGBqPeW0M': ('Lecture 11: Max-Min Problems', F06, 2982, '2009-02-19'),
    '2qxY859dzzQ': ('Big Picture: Integrals', STRANG, 2241, '2010-05-05'),
}


def length(sec):
    h, r = divmod(sec, 3600)
    m, s = divmod(r, 60)
    return f'{h}:{m:02d}:{s:02d}' if h else f'{m}:{s:02d}'
