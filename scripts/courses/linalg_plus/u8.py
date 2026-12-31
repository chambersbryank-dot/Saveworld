from .common import make
U = make(8,'5.1',refresh=['la-eigen','la-matrix'],
 roadmap=['Decide whether the problem gives a candidate direction or asks for all eigenvalues.', 'Check Av = λv directly for a given nonzero direction, or solve det(A − λI) = 0.', 'For each eigenvalue, solve (A − λI)v = 0 and describe the space of eigenvectors.', 'Verify an eigenvector by substitution; check sums and products of eigenvalues against trace and determinant.'],
 algebra=['Av = λv, v ≠ 0', 'det(A − λI) = 0', '(A − λI)v = 0', 'Aᵏv = λᵏv for k = 1, 2, …'],
 example=('Find the eigenvalues and directions of the sample matrix [[4, 1], [0, 2]].',
          ['The matrix is triangular, so its eigenvalues are 4 and 2.', 'For λ = 4, the equations require y = 0, so (1, 0) is an eigenvector.', 'For λ = 2, the first equation is 2x + y = 0; take (1, −2).'], 'Eigenpairs (4, (1, 0)) and (2, (1, −2)); each vector can be scaled by any nonzero number.'),
 attempt=('For A = [[2, 1], [1, 2]], verify that v = (1, −1) is an eigenvector and find its eigenvalue.',
          ['Compute the first entry of Av: 2 × 1 + 1 × (−1) = 1.', 'The vector is nonzero, so it can qualify as an eigenvector.'],
          'Compute the second entry and compare both entries with v.',
          ['The second entry is 1 × 1 + 2 × (−1) = −1.', 'Hence Av = (1, −1) = 1v.'], 'v is an eigenvector with λ = 1.'),
 hints=['For a diagonal matrix, each diagonal entry is one eigenvalue.','Over ℂ, count each eigenvalue with its algebraic multiplicity: their sum is the trace and their product is the determinant.','Factor the characteristic polynomial over the complex numbers.','Apply A again: A(4v) = 4Av.'],
 practice=[('Is (1, 1) an eigenvector of [[1, 2], [0, 1]]?','Compare the ratios in the two nonzero coordinates.','No. It maps to (3, 1), not a scalar multiple of (1, 1).'),
           ('Find the eigenvalues of [[0, 2], [2, 0]].','Compute det(A − λI) = λ² − 4.','2 and −2.')],
 misconception=('An eigenvector with eigenvalue zero must be zero.','A nonzero eigenvector can map to zero. It then lies in the null space.'),
 quiz='''
If Av = 3v and v is nonzero, what is the eigenvalue? | 3 | 0 | v | 9 | The coefficient multiplying v is λ.
For A = diag(−3, 6), what are the eigenvalues? | −3 and 6 | 3 and −6 | 0 and 3 | −18 and 3 | A diagonal matrix’s eigenvalues are its diagonal entries.
Which vector can never be an eigenvector, even though Av = λv holds for it? | The zero vector | A vector with one zero component | A vector of length 2 | A vector with negative entries | The equation is trivial for zero, so eigenvectors are required to be nonzero.
If Av = 0 and v is nonzero, what is λ? | 0 | 1 | −1 | Undefined | Zero is an eigenvalue of a singular matrix.
If Av = −2v, what happens to the directed vector? | It reverses and doubles in length | It gets half as long without reversing | It is unchanged | It goes to zero | Multiplication by a negative number reverses direction; its absolute value is 2.
What equation finds eigenvalues of A? | det(A − λI) = 0 | det(A − λI) = 1 | Ax = 0 for all x | Aᵀ = A | This makes A − λI singular so it has a nonzero null vector.
The trace of a 2 × 2 matrix is 7. One eigenvalue is 2. What is the other? | 5 | 3.5 | 9 | 14 | Eigenvalues add to the trace, counting multiplicity.
The determinant of a 2 × 2 matrix is 12. One eigenvalue is 3. What is the other? | 4 | 9 | 15 | 36 | Eigenvalues multiply to the determinant, counting multiplicity.
If Av = −2v, what is A³v? | −8v | 8v | −6v | 6v | Three applications multiply by (−2)³.
For A = [[3, 2], [0, 5]], which is an eigenvector for λ = 3? | (1, 0) | (0, 1) | (1, 1) | (0, 0) | A(1, 0) = (3, 0) = 3(1, 0).
For A = [[3, 2], [0, 5]], which is an eigenvector for λ = 5? | (1, 1) | (1, 0) | (1, 2) | (1, −1) | A(1, 1) = (5, 5), exactly five times (1, 1).
What polynomial equals det(A − λI) for A = [[2, 1], [1, 2]]? | λ² − 4λ + 3 | λ² − 4λ + 4 | λ² + 4λ + 3 | λ² − 3 | The determinant is (2 − λ)² − 1.
Where do eigenvectors for a given λ come from? | The nonzero vectors in N(A − λI) | The columns of A − λI | Only the first row of A | The null space of I | Rearranging the defining equation gives a homogeneous system.
If v is an eigenvector, is 7v also an eigenvector for that eigenvalue? | Yes | No, eigenvectors must have length 1 | No, a positive scalar changes λ | Only if λ = 7 | Linearity gives A(7v) = 7Av = λ(7v).
Which property is a prerequisite for the usual eigenvalue problem Av = λv? | A must be square | A must be diagonal | A must be invertible | A must be symmetric | The input and output need to lie in the same coordinate space to compare them.
A reflection across the horizontal axis maps (x, y) to (x, −y). What is the eigenvalue for the vertical direction? | −1 | 0 | 1 | 2 | An upward basis vector maps to its negative.
''',
 deck='''
Eigenspace | N(A − λI); includes zero and all eigenvectors for that eigenvalue.
Algebraic multiplicity | The multiplicity of an eigenvalue as a root of the characteristic polynomial.
Geometric multiplicity | The dimension of the corresponding eigenspace.
Zero eigenvalue test | A square matrix has eigenvalue zero exactly when it is singular.
Eigenvector verification | Compute Av and confirm that the entire result is one scalar multiple of a nonzero v.
Eigenvalue sign and direction | A negative real eigenvalue reverses the directed eigenvector; a positive one preserves its direction.
Eigenvalue magnitude on a line | The absolute eigenvalue is the factor by which lengths scale along its eigenline.
Triangular eigenvalue rule | The eigenvalues of a triangular matrix are its diagonal entries, counting multiplicities.
Real rotation eigenpairs | A generic plane rotation has no nonzero real eigenvectors; 0° and 180° are exceptions.
Complex-conjugate pair | For a real matrix, if a non-real λ is a root of its characteristic polynomial, its conjugate is too.
Identity shift of eigenvalues | A + cI keeps each eigenvector of A and replaces its λ by λ + c.
Scalar multiple of an eigenvector | Every nonzero scalar multiple of v remains in the same eigenline with the same eigenvalue.
Nondegenerate principal growth mode | Power iteration can reveal a unique eigenline of largest absolute eigenvalue when the starting vector has a component in it and the other modes are smaller.
Eigenbasis consistency check | In an eigenbasis, columns of the basis matrix must be independent eigenvectors.
''')
