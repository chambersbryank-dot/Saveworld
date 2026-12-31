from .common import make
U = make(6,'6.5',refresh=['la-dot','la-matrix'],
 roadmap=['Identify the line or column space you need to project onto.', 'For a line, divide a dot product by the squared length of its direction. For multiple columns, use a suitable basis or a least-squares solve.', 'Find the residual b − p and check that its dot product with each direction is zero.', 'Interpret the fit and the residual in their original units; a small residual does not establish a cause.'],
 algebra=['p = a(a·b)/(a·a) (a ≠ 0)', 'Aᵀ(b − Ax̂) = 0', 'p = QQᵀb when Q has orthonormal columns', 'Rx̂ = Qᵀb for thin A = QR of full column rank'],
 example=('A sample sensor records 2, 5, and 8 readings at t = 0, 1, 2, respectively. Project the readings onto the model “one constant for all times.”',
          ['The model direction is a = (1, 1, 1).', 'The constant coefficient is (2 + 5 + 8)/3 = 5.', 'The residual (−3, 0, 3) sums to zero, hence is perpendicular to a.'], 'Fit (5, 5, 5); residual (−3, 0, 3).'),
 attempt=('Project b = (5, 1) onto the line through a = (2, 1), and verify the residual.',
          ['Compute a·a = 5.', 'Compute a·b = 11.'], 'Multiply a by 11/5, then subtract the projection from b.',
          ['The projection is (22/5, 11/5).', 'The residual is (3/5, −6/5). Its dot product with a is 6/5 − 6/5 = 0.'], 'p = (22/5, 11/5); residual (3/5, −6/5).'),
 hints=['Only the first component is along the horizontal axis.','For a no-intercept model, use one column containing the t values.','Check whether its two columns are unit vectors and mutually perpendicular.','If the data already lie inside the model space, the projection returns the same vector.'],
 practice=[('Find the projection of (2, −1, 3) onto the plane z = 0.','Use the first and second coordinate directions.','(2, −1, 0).'),
           ('Fit one constant to readings 4, 7, 10, 15.','Project onto the vector of four ones.','The mean is 9, so the fit is (9, 9, 9, 9).')],
 misconception=('A nonzero residual means least squares failed.','Exact fit is not guaranteed. A correct least-squares residual is orthogonal to the model space.'),
 quiz='''
Find the projection of (4, 2) onto the line through (1, 0). | (4, 0) | (0, 2) | (4, 2) | (2, 0) | Only the horizontal component lies in the line.
Find the projection of (4, 0) onto the line through (1, 1). | (2, 2) | (4, 4) | (1, 1) | (0, 0) | The scalar factor is 4/2 = 2.
For p = (2, 2) and b = (4, 0), what is the residual b − p? | (2, −2) | (−2, 2) | (4, 2) | (0, −2) | Subtract the fitted components from the observed components.
What is the dot product of residual (1, −1) with fitted direction (1, 1)? | 0 | 1 | −1 | 2 | The two signed products cancel, showing orthogonality.
What does least squares minimize? | The sum of squared residual components | The sum of fitted entries | The determinant of A | The number of columns of A | This is the square of the Euclidean residual length.
What is the least-squares fit of a constant to 6, 8, and 10? | 8 | 6 | 10 | 24 | A constant minimizes the squared deviations at the arithmetic mean.
A line fit uses y = c + mt. What are the two design matrix columns? | Ones and the time values | The time values and y values | Ones and the y values | The slope and residual values | The two columns multiply the unknown intercept and slope.
A line fit through the origin uses y = mt. What is its first and only design column? | The t values | All ones | The y values | All zeros | Each predicted value is the corresponding t multiplied by the sole coefficient m.
Which is true of an orthonormal set? | Distinct vectors are orthogonal and every vector has norm 1 | Every pair has dot product 1 | The vectors need not be linearly independent | Every member is the zero vector | The defining conditions are zero cross-products and unit self-products.
Why subtract the first projection when orthogonalizing two independent directions? | To remove the portion parallel to the first | To double the first direction | To make both directions parallel | To eliminate the need to normalize | The remaining component is perpendicular to the first vector.
If standard basis vectors e₁ and e₂ span a plane in ℝ³, what does projecting (1, 4, 7) onto that plane give? | (1, 4, 0) | (0, 0, 7) | (1, 0, 7) | (0, 4, 7) | Only the first two coordinate directions are in the plane.
What does an orthogonal projection matrix P satisfy? | P² = P | P² = −P | P = 0 for every subspace | P² = I for every subspace | Projecting a vector already in the subspace leaves that vector fixed.
What happens to a vector in the orthogonal complement of the fitting space when projected onto that space? | It maps to zero | It is unchanged | It is doubled | It is carried to a unit vector | There is no component along any fitted direction.
When A has dependent columns, which statement about least squares is correct? | Coefficients can be nonunique even though the fitted vector is unique | No closest fitted vector exists | Every vector b is fit exactly | AᵀA is always invertible | Orthogonal projection onto the column space is unique, but different x can produce the same projection.
If A = QR has full column rank, what is the triangular equation for a least-squares coefficient vector? | Rx̂ = Qᵀb | Qx̂ = Rᵀb | Rb = Qᵀx̂ | Rx̂ = b for all rectangular A | Multiplying the residual orthogonality equation by the orthonormal basis yields the result.
If residuals are measured in mm, what are the units of their squared sum? | mm² | mm | 1/mm | Unitless | The sum contains squared measurements, so the units square too.
''',
 deck='''
Residual vector | Observed vector minus fitted vector, e = b − p.
Residual orthogonality check | For an orthogonal fit in C(A), check that Aᵀe = 0.
Design matrix | Matrix whose rows encode observations and whose columns are predictor values multiplying the unknown coefficients.
Fitting an intercept | Include a column of ones when the fitted model has an unknown constant term.
No-intercept fit | Omit the column of ones when the model must pass through the origin.
Sum of squared residuals | The sum of squares of observed minus fitted values, equal to ‖e‖².
Projection idempotence | Once a vector is projected, projecting the result again does not change it: P² = P.
Projection fixed vectors | The vectors that a projection leaves unchanged are precisely those already in its target subspace.
Orthogonal decomposition | Write a vector as its projection plus a perpendicular residual.
Orthogonal matrix | A square matrix Q satisfying QᵀQ = I and consequently Q⁻¹ = Qᵀ.
Independent model columns | Ensure a unique coefficient vector in least squares, not that residuals vanish.
Rank-deficient fit | A closest fitted vector still exists, but model coefficients may not be unique.
Thin QR | For a full-column-rank tall matrix, retain only the orthonormal columns needed and a square R.
Mean as a projection | Project onto the all-ones direction to fit one constant to an observation vector.
''')
