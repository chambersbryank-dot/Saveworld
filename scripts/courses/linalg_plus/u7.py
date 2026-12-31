from .common import make
U = make(7,'4.1',refresh=['la-row','la-matrix'],
 roadmap=['Check that the matrix is square and choose a determinant method.', 'Prefer a row or column with zeros for cofactor expansion; keep its signs.', 'When eliminating, track row swaps and scalings separately from row replacements.', 'Interpret the sign as orientation and the magnitude as a geometric scale for a matrix map.'],
 algebra=['det [[a, b], [c, d]] = ad − bc', 'det(AB) = det A det B', 'det(cA) = cⁿ det A for n × n A', 'xᵢ = det(A with column i replaced by b)/det A if det A ≠ 0'],
 example=('A local map transform has columns (2, 1) and (1, 3). Find the area of its image of the unit square and tell whether orientation reverses.',
          ['The matrix is [[2, 1], [1, 3]], so det A = 6 − 1 = 5.', 'The absolute determinant gives the area scale; the sign is positive.'], 'Area 5 square units; orientation is preserved.'),
 attempt=('Solve 2x + y = 7 and x − y = 2 with Cramer’s rule.',
          ['The coefficient determinant is 2(−1) − 1(1) = −3.', 'Replace the first column with (7, 2) to find the numerator for x.'],
          'Find the second numerator by replacing the second column, then divide both by −3.',
          ['For x the numerator is 7(−1) − 1(2) = −9.', 'For y it is 2(2) − 7(1) = −3.', 'The values 3 and 1 satisfy both original equations.'], 'x = 3, y = 1.'),
 hints=['Subtract the product along the second diagonal from the first.','Expand along the first row; its middle term is zero.','Scaling the whole 3 × 3 matrix scales three rows.','Multiplying A by A⁻¹ gives I, whose determinant is 1.'],
 practice=[('Find the determinant of the triangular matrix [[4, 2, 3], [0, −2, 1], [0, 0, 3]].','Only the diagonal contributes in a triangular determinant.','−24.'),
           ('Two columns of a square matrix are equal. What does that imply?','Swapping those columns leaves the matrix unchanged but reverses the determinant sign.','The determinant is zero.')],
 misconception=('A negative determinant means a negative geometric area.','The area uses the magnitude. A negative determinant identifies a reversal of orientation.'),
 quiz='''
For [[2, 5], [1, 3]], what is the determinant? | 1 | 11 | −1 | 6 | The diagonal products are 6 and 5, so the difference is 1.
For [[3, 1], [0, −2]], what is the determinant? | −6 | 6 | 1 | −5 | A triangular determinant is the product of its diagonal entries.
Swapping two rows of a matrix with determinant 7 gives what determinant? | −7 | 7 | 0 | 1/7 | One row swap reverses the sign.
If det A = 3 and one row is multiplied by 4, what is the new determinant? | 12 | 3 | 7 | 48 | Scaling one row multiplies the determinant by that scalar.
What does adding three times one row to another do to a determinant? | Leaves it unchanged | Multiplies it by 3 | Flips the sign | Sets it to zero | Row replacement preserves the determinant.
For a 2 × 2 matrix with determinant −2, what is det(3A)? | −18 | −6 | 18 | −9 | Scaling both rows multiplies the determinant by 3².
For det A = 5 and det B = −2, what is det(AB)? | −10 | 3 | 10 | −3 | The determinant of a product of square matrices is the product of determinants.
What is det(Aᵀ) if det A = −3? | −3 | 3 | 0 | 1/3 | Transposition leaves the determinant unchanged.
If det A = −1/2, what is det(A⁻¹)? | −2 | 2 | −1/2 | 1/2 | Multiply det A by det(A⁻¹) to get 1.
Which cofactor sign sits at row 2, column 3? | Negative | Positive | Zero | It is determined by the matrix entries | The sign factor is (−1) raised to 2 + 3, an odd power.
Why expand along a row with many zeros? | Each zero multiplier removes a term | Cofactor signs vanish | Minors become inverses | Row order stops mattering | Entries of the expansion row multiply their respective cofactors.
A plane map has determinant −4. What does it do to the area of a 3-square-unit region? | Gives area 12 square units and reverses orientation | Gives area −12 square units | Gives area 3/4 square unit | Preserves both area and orientation | Multiply area by 4 and use the negative sign only for orientation.
What does det A = 0 imply for a square matrix? | At least one input dimension is lost under its linear map | It has a matrix inverse | All of its entries are zero | Its transpose changes the determinant sign | A square singular matrix has rank below its dimension.
In Cramer’s rule for x₂, which column is replaced by b? | The second coefficient column | The first coefficient column | The second row | The last column regardless of the variable | The numerator replaces the column associated with the target coefficient.
What is the volume of the parallelepiped spanned by (1, 0, 0), (0, 4, 0), (0, 0, −2)? | 8 cubic units | −8 cubic units | 7 cubic units | 2 cubic units | Volume is the magnitude of the determinant 1 × 4 × (−2).
If det A is nonzero, how many solutions does Ax = b have for each b? | Exactly one | Zero | Either zero or infinitely many | Exactly two | A is invertible and x = A⁻¹b.
''',
 deck='''
Determinant domain | The determinant in this course is defined for square matrices.
Minor | Determinant of the submatrix remaining after one row and one column are deleted.
Cofactor | A minor multiplied by (−1) to the power row index plus column index.
Cofactor expansion | Sum the products of entries of a chosen row or column and their corresponding cofactors.
Orientation reversal | A nonsingular linear map reverses orientation when its determinant is negative.
Orientation preservation | A nonsingular linear map preserves orientation when its determinant is positive.
Volume scale | The absolute determinant scales n-dimensional volume under a square matrix map.
Zero-volume image | A singular matrix maps full-dimensional regions into lower dimension.
Triangular determinant | Product of the diagonal entries of a triangular square matrix.
Row scaling effect | Multiplying one row by a scalar multiplies the determinant by that factor.
Row replacement effect | Adding a multiple of a different row leaves the determinant unchanged.
Determinant under transposition | A matrix and its transpose have the same determinant.
Determinant of inverse | det(A⁻¹) is the reciprocal of det A when A is invertible.
Whole-matrix scaling | For an n × n matrix, det(cA) = cⁿ det A.
''')
