"""Template+ content on the owner-approved MATH 230 Phase 1 design."""
from .common import T
from courses.linalg import _MIT, _MITSC, _HEF, _GS, _GPSS, _GPST, _L9, _NOAA, _EIO, _SL, _BLD, _MSW, _EMIT

ILA = 'https://textbooks.math.gatech.edu/ila/'
OCW = _MIT[1]
SECS = {
 '1.1': ('Systems of linear equations','systems-of-eqns.html'),
 '1.2': ('Row reduction','row-reduction.html'),
 '1.3': ('Parametric form','parametric-form.html'),
 '2.1': ('Vectors','vectors.html'),
 '2.2': ('Vector equations and spans','spans.html'),
 '2.3': ('Matrix equations','matrix-equations.html'),
 '2.5': ('Linear independence','linear-independence.html'),
 '2.6': ('Subspaces','subspaces.html'),
 '2.7': ('Basis and dimension','dimension.html'),
 '2.8': ('Bases as coordinate systems','bases-as-coord-systems.html'),
 '2.9': ('The rank theorem','rank-thm.html'),
 '3.1': ('Matrix transformations','matrix-transformations.html'),
 '3.4': ('Matrix multiplication','matrix-multiplication.html'),
 '3.5': ('Matrix inverses','matrix-inverses.html'),
 '4.1': ('Determinants: Definition','determinants-definitions-properties.html'),
 '4.2': ('Cofactor expansions','determinants-cofactors.html'),
 '4.3': ('Determinants and volumes','determinants-volumes.html'),
 '5.1': ('Eigenvalues and eigenvectors','eigenvectors.html'),
 '5.2': ('The characteristic polynomial','characteristic-polynomial.html'),
 '5.4': ('Diagonalization','diagonalization.html'),
 '5.5': ('Complex eigenvalues','complex-eigenvalues.html'),
 '5.6': ('Stochastic matrices','stochastic-matrices.html'),
 '6.1': ('Dot products and orthogonality','dot-product.html'),
 '6.2': ('Orthogonal complements','orthogonal-complements.html'),
 '6.3': ('Orthogonal projection','projections.html'),
 '6.4': ('Orthogonal sets','orthogonal-sets.html'),
 '6.5': ('The method of least squares','least-squares.html'),
}
def lecture(number, title, slug):
    return (f'Lecture {number}: {title}', number, OCW + f'resources/lecture-{number}-{slug}/')

MIT_LESSONS = {
 1: lecture(1,'The geometry of linear equations','the-geometry-of-linear-equations'),
 2: lecture(2,'Elimination with matrices','elimination-with-matrices'),
 3: lecture(4,'Factorization into A = LU','factorization-into-a-lu'),
 4: lecture(12,'Graphs, networks, incidence matrices','graphs-networks-incidence-matrices'),
 5: lecture(10,'The four fundamental subspaces','the-four-fundamental-subspaces'),
 6: lecture(16,'Projection matrices and least squares','projection-matrices-and-least-squares'),
 7: lecture(20,'Cramer’s rule, inverse matrix, and volume','cramers-rule-inverse-matrix-and-volume'),
 8: lecture(21,'Eigenvalues and eigenvectors','eigenvalues-and-eigenvectors'),
 9: lecture(24,'Markov matrices; Fourier series','markov-matrices-fourier-series'),
 10: lecture(29,'Singular value decomposition','singular-value-decomposition'),
}
TIPS = {
 1:'Compare the row view of two lines with the column view of a vector combination.',
 2:'Track how elimination changes the equations while preserving the solution set.',
 3:'See which multipliers are recorded in L and which entries become U.',
 4:'Read the signs in an incidence matrix and relate each row to a flow balance.',
 5:'Locate the four subspaces and distinguish the input dimensions from the output dimensions.',
 6:'Follow the derivation from a perpendicular residual to the normal equations.',
 7:'Connect the sign of a determinant to orientation and its absolute value to area or volume.',
 8:'Identify directions that a matrix stretches or reverses without changing their line.',
 9:'Use the stable eigenvector to describe a long-run distribution; distinguish a fixed distribution from convergence.',
 10:'Follow how Vᵀ, Σ, and U turn a general linear map into coordinate changes and stretches.',
}
# Populated only when the YouTube title, publication date and runtime are verified.
VERIFIED_FILMS = {}
SERIES = 'MIT 18.06 Linear Algebra (Spring 2010), MIT OpenCourseWare'
WEB = {
 ILA: ('Margalit, D., & Rabinoff, J.', '2019', 'Interactive linear algebra', '[Open textbook]. Georgia Institute of Technology', ''),
 OCW: ('Strang, G.', '2010', '18.06 Linear algebra (Spring 2010)', '[Course materials]. MIT OpenCourseWare', 'ccncsa'),
 _MITSC[1]: ('Massachusetts Institute of Technology', '2011', '18.06SC linear algebra (Fall 2011)', '[Course materials]. MIT OpenCourseWare', 'ccncsa'),
 _HEF[1]: ('Hefferon, J.', 'n.d.', 'Linear algebra', '[Open textbook]', ''),
 _GS[1]: ('Strang, G.', 'n.d.', 'Introduction to linear algebra', '[Textbook companion site]. Massachusetts Institute of Technology', ''),
 _GPSS[1]: ('National Coordination Office for Space-Based Positioning, Navigation, and Timing', 'n.d.', 'Space segment', '', ''),
 _GPST[1]: ('National Coordination Office for Space-Based Positioning, Navigation, and Timing', 'n.d.', 'Trilateration', '[Classroom activity]', ''),
 _L9[1]: ('U.S. Geological Survey', 'n.d.', 'Landsat 9', '', ''),
 _NOAA[1]: ('National Oceanic and Atmospheric Administration', '2023, August 10', 'NOAA completes upgrade to weather and climate supercomputer system', '[News release]', ''),
 _EIO[1]: ('U.S. Environmental Protection Agency', 'n.d.', 'U.S. environmentally-extended input-output (USEEIO) models', '', ''),
 _SL[1]: ('National Aeronautics and Space Administration', 'n.d.', 'Global mean sea level', '', ''),
 _BLD[1]: ('Çelebi, M.', '2022', 'Preliminary study of correlation of natural periods and damping percentages of tall buildings in several countries', '. U.S. Geological Survey', ''),
 _MSW[1]: ('U.S. Environmental Protection Agency', 'n.d.', 'National overview: Facts and figures on materials, wastes and recycling', '', ''),
 _EMIT[1]: ('NASA Jet Propulsion Laboratory', 'n.d.', 'EMIT: Earth Surface Mineral Dust Source Investigation', '', ''),
 'https://phet.colorado.edu/en/simulations/vector-addition': ('PhET Interactive Simulations, University of Colorado Boulder','n.d.','Vector addition','[Interactive simulation]',''),
 'https://ocw.mit.edu/pages/privacy-and-terms-of-use/': ('MIT OpenCourseWare','n.d.','Privacy and terms of use','',''),
 'https://www.gnu.org/licenses/fdl.html': ('Free Software Foundation','2008','GNU Free Documentation License, version 1.3','',''),
 'https://www.osha.gov/etools/computer-workstations': ('Occupational Safety and Health Administration','n.d.','Computer workstations','',''),
 'https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9': ('National Institute of Standards and Technology','n.d.','Guide to the SI: Appendix B.9, factors for units listed by kind of quantity','',''),
}
for label, slug in SECS.values():
    WEB[ILA + slug] = ('Margalit, D., & Rabinoff, J.', '2019', label, '. Interactive Linear Algebra, Georgia Institute of Technology', '')
for number, title, slug in [(3,'Multiplication and inverse matrices','multiplication-and-inverse-matrices'),(22,'Diagonalization and powers of A','diagonalization-and-powers-of-a'),(25,'Symmetric matrices and positive definiteness','symmetric-matrices-and-positive-definiteness')]:
    nm, _, url = lecture(number, title, slug)
    WEB[url] = ('Strang, G.', '2010', nm, '[Video lecture]. MIT OpenCourseWare', 'ccncsa')
for nm, _, url in MIT_LESSONS.values():
    WEB[url] = ('Strang, G.', '2010', nm, '[Video lecture]. MIT OpenCourseWare', 'ccncsa')

CFG = dict(
 page='Linear_Algebra.html', base='8319e880a03a26c6311e42f31e0c153ca40d058a', units=10,
 book={'kind':'notes','name':'Georgia Tech Interactive Linear Algebra','short':'Interactive Linear Algebra','secs':{key:(nm,ILA + slug) for key,(nm,slug) in SECS.items()}},
 films={row['id']:(row['title'],SERIES,row['seconds'],row['upload_date']) for row in VERIFIED_FILMS.values()},
 film_who=lambda source: ('MIT OpenCourseWare','YouTube'), posters={}, other_books={},
 web=WEB, spread_ok='balance', subs=True, guide=None, **{'and':T(' and ')},
 refresh=T('Need a refresher? Review {links} in the Linear Algebra Toolkit.'),
 toolkit=dict(id='linalg-toolkit',title=T('Linear Algebra Toolkit'),
   intro=T('Refresh the calculations and reasoning used in the units. Try each short check before opening its answer. The assigned textbook and MIT lectures give more depth.')),
 how=dict(lead=T('Use the meaning of the inputs and outputs to decide which calculation makes sense.'),
   steps=list(map(T,[
       'State what the model gives you and what you need to find. Include units if these are observations.',
       'Choose a column order and check every dimension before forming a product.',
       'Decide whether to solve an exact system, find a closest fit, or analyze what repeats under a matrix.',
       'Work with exact values when you can. If computing, use a method suited to the problem instead of forming an inverse by default.',
       'Substitute to verify an exact solution, dot a residual with the model columns for a fit, or test the defining equation for an eigenpair.',
       'Report what the result says and what it cannot establish about the real-world system.',
   ])),after=T('Each unit has a short roadmap, a partially worked problem, and a refresher link.')),
)

# Correct mathematically imprecise wording inherited from the approved shell.
# English strings only; the other Phase 1 pages are intentionally left unchanged.
CFG['base_fix'] = [
 # Unit 8 wording of #840 (Dec 20 2026): the base page predates it, so a rebuild would bring the old text back without these four
 ('Checks: the eigenvalues sum to the trace (sum of the diagonal) and multiply to det A.',
  'For a square matrix A, list all eigenvalues over ℂ, each counted with its algebraic multiplicity. Their sum equals the trace (sum of the diagonal entries), and their product equals det A.'),
 ('Trace check.</p>', 'List all eigenvalues over ℂ with algebraic multiplicity; their sum equals the trace.</p>'),
 ('Σλ = trace.</p>', 'Σλ = trace, counting all eigenvalues over ℂ with algebraic multiplicity.</p>'),
 ('Πλ = det A.</p>', 'Πλ = det A, counting all eigenvalues over ℂ with algebraic multiplicity.</p>'),
 ('Solution of x_{k+1} = Ax_k', 'Solution of x<sub>k+1</sub> = Ax<sub>k</sub>'),
 ('A column without a pivot gives a free variable and infinitely many solutions.',
  'In a consistent system, each coefficient column without a pivot gives a free variable; at least one free variable gives infinitely many solutions.'),
 ('A pivot-free column gives…', 'In a consistent system, a coefficient column without a pivot gives…'),
 ('A row 0 = c with c ≠ 0 does; 0 = 0 just means a free variable.',
  'A row 0 = c with c ≠ 0 does; 0 = 0 merely adds no new constraint.'),
 ('Only a row 0 = c with c ≠ 0 does; 0 = 0 just means a free variable.',
  'Only a row 0 = c with c ≠ 0 does; 0 = 0 merely adds no new constraint.'),
 ('and distances from at least 3 satellites fix a 3D position.',
  'and that comparing ranges can constrain a position. In three dimensions, three ideal ranges do not always determine a unique position.'),
 ('differencing the range equations, as in the worked example, turns them into a linear system.',
  'the worked example applies only to ideal squared distances in two dimensions. A GPS receiver typically solves its nonlinear range-and-clock equations with an iterative numerical method.'),
 ('Column sums must be below 1 for (I − A)⁻¹ to have nonnegative entries.',
  'For a nonnegative A, column sums below 1 are sufficient, not necessary, for (I − A)⁻¹ to exist with nonnegative entries.'),
 ('the eigenvector v keeps its direction and is scaled by the eigenvalue λ.',
  'the image stays on the span of v; negative λ reverses the vector and λ = 0 sends it to zero.'),
 ('Rotation matrices have complex eigenvalues.',
  'A plane rotation has complex eigenvalues unless its angle is a multiple of 180°.'),
 ('it lines up with the eigenvector of the largest |λ|.',
  'it approaches a dominant eigenline when one simple eigenvalue has strictly largest magnitude and the start has a component in that mode.'),
 ('Power iteration finds…', 'With one simple eigenvalue of strictly largest magnitude and a suitable start, power iteration estimates…'),
 ('Largest |λ| wins.', 'Repeated multiplication makes the dominant mode grow or decay more slowly relative to the other modes.'),
 ('Repeated multiplication finds the top eigenvector.', 'Normalized iteration approaches the dominant eigenline when one simple eigenvalue has strictly largest magnitude and the start has a component in that mode.'),
 ('The condition number σ₁/σₙ measures how much errors in b can be amplified when solving Ax = b.',
  'For an invertible n × n matrix, the 2-norm condition number σ₁/σₙ bounds relative amplification of perturbations in b when solving Ax = b.'),
 ('and σᵢ² measures the variance each explains.',
  'and each sample covariance eigenvalue is σᵢ²/(N − 1) for N centered observations stored as rows, with N > 1.'),
 ('Center the data first, and scale variables measured in different units.',
  'Center the data first. Consider standardization when units or scales differ, and report that choice because it changes the analysis.'),
]
# Preserve the Phase 1 design: this hook only ensures an obvious external lecture
# link per unit while verified embed lengths and upload dates are pending.
CFG['hook'] = 'linalg_plus.hook'
CFG['ux'] = __import__('ux_courses').UX['linalg']
CFG['css_v'] = {'courses.css': '20261217a', 'mobile-fix.css': '20261217a'}  # linalg added to the Calc I course-id lists

PCA = 'https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-of-data-science-fall-2015/5f0f7205d1cf274e80d77345a7edbf2a_MIT18_S096F15_TenLec.pdf#page=14'
CHEM = 'https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations'
IO = _EIO[1]
WEB[PCA] = ('Bandeira, A. S.', '2015', 'Ten lectures and forty-two open problems in the mathematics of data science',
            '[Lecture notes]. MIT OpenCourseWare · Section 1.1: Dimension reduction and PCA', 'ccncsa')
WEB[CHEM] = ('Flowers, P., Theopold, K., Langley, R., & Robinson, W. R.', '2019',
             'Writing and balancing chemical equations', '. Chemistry 2e, OpenStax. Access for free at openstax.org.', 'ccncsa')
