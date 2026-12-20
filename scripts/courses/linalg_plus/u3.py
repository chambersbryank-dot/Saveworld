from .common import make
U = make(3,'3.4',refresh=['la-matrix','la-row'],
 roadmap=['Write the dimensions beside each factor.', 'Compute row–column products in the stated order.', 'To solve Ax = b, use elimination or reuse factors if A is fixed.', 'Check an inverse product against I or substitute a solution into the original system.'],
 algebra=['(AB)ᵢⱼ = Σₖ aᵢₖbₖⱼ', '(AB)ᵀ = BᵀAᵀ', 'A = LU, Lc = b, Ux = c', 'PA = LU when pivoting is represented by P'],
 example=('Factor A = [[3, 1], [6, 5]] without row swaps and solve Ax = (7, 17).',
          ['Eliminate with multiplier 2: U = [[3, 1], [0, 3]], L = [[1, 0], [2, 1]].', 'Solve Lc = (7, 17) by forward substitution: c = (7, 3).', 'Ux = (7, 3) gives x₂ = 1 and x₁ = 2.'], 'x = (2, 1); check Ax = (7, 17).'),
 attempt=('Let A = [[1, 2], [0, 1]] and B = [[2, 0], [1, 3]]. Compute AB and BA.',
          ['Both products are defined and have two rows and two columns.', 'The first entry of AB is 1 × 2 + 2 × 1 = 4.'],
          'Use dot products for the remaining entries, without swapping the order of the factors.',
          ['For AB, the first row is (4, 6) and the second is (1, 3).', 'For BA, the first row is (2, 4) and the second is (1, 5).'], 'AB = [[4, 6], [1, 3]], BA = [[2, 4], [1, 5]]; they differ.'),
 hints=['The inner dimensions must agree; the outer ones give the result size.','Compute ad − bc before using the 2 × 2 inverse rule.','Compute 1000³ first, then divide by 3.','Reverse the factors so multiplying by AB cancels one inverse at a time.'],
 practice=[('What is Aᵀ for A = [[1, 2, 3], [4, 5, 6]]?','Each row becomes a column.','Aᵀ = [[1, 4], [2, 5], [3, 6]].'),
           ('Can [[2, 4], [1, 2]] be inverted?','Check whether the first row is a multiple of the second.','No. The rows are dependent, so the determinant is 0.')],
 misconception=('If the first pivot is zero, the square matrix is singular.','A row swap can create a nonzero pivot. For example, [[0, 1], [1, 0]] is its own inverse.'),
 quiz='''
For A of size 4 × 3 and B of size 3 × 2, which statement is correct? | AB exists and is 4 × 2 | BA exists and is 2 × 4 | Both products exist | AB is 3 × 3 | The inner sizes 3 agree for AB; the inner sizes 2 and 4 do not agree for BA.
For A = [[1, 2], [0, 1]], what is A(4, −1)ᵀ? | (2, −1)ᵀ | (4, −1)ᵀ | (6, −1)ᵀ | (2, 1)ᵀ | The row products are 4 − 2 and −1.
Which displays the transpose of a 2 × 3 matrix? | A 3 × 2 matrix | A 2 × 3 matrix | A 2 × 2 matrix | A 3 × 3 matrix | Exchanging row and column indexes swaps the dimensions.
Which expression equals (ABC)ᵀ? | CᵀBᵀAᵀ | AᵀBᵀCᵀ | CBA | AᵀCᵀBᵀ | Transposing a product reverses its factor order.
Which equation is valid for any m × n matrix A? | IₘA = A | AIₘ = A regardless of m and n | IₘA = Iₙ | A + Iₘ = A | Left multiplication requires an identity with m rows and m columns.
If A is invertible and Ax = b, which expression equals x? | A⁻¹b | Ab | bA⁻¹ | Aᵀb | Multiply the original equation on the left by A⁻¹.
What is the inverse of diag(2, 5)? | diag(1/2, 1/5) | diag(5, 2) | diag(−2, −5) | diag(2, 5) | Each nonzero diagonal entry is replaced by its reciprocal.
Which step begins the Gauss–Jordan method for finding an inverse? | Form the augmented matrix [A beside I] | Add I to A | Transpose A only | Factor the determinant into primes | Apply the same row operations to A and to the identity block.
Which triangular system is solved first to use A = LU for Ax = b? | Lc = b | Lx = b | Uc = b | Ux = b | Set c = Ux; then Lc = b.
For [[2, 3], [8, 13]], what is the elimination multiplier below the first pivot? | 4 | −4 | 3 | 8 | Subtract 4 times row 1 from row 2 to eliminate 8.
With A = LU already computed, what saves work if you need to solve with a different right-hand side? | Reuse L and U and do triangular solves | Recompute all elimination multipliers from scratch | Reuse the old solution for the new right-hand side | Transpose b into a row | The factors depend on A, not on b.
What does a nonzero entry of a matrix inverse tell you by itself? | Not enough to assess the conditioning of the system | The inverse is orthogonal | The matrix has a zero row | Its transpose is its negative | Conditioning depends on how the whole matrix amplifies perturbations.
If n triples, how does a leading term n³/3 change? | It becomes 27 times as large | It becomes 3 times as large | It becomes 9 times as large | It is unchanged | Cubing the scale factor gives 3³ = 27.
Which matrix is singular? | [[1, 3], [2, 6]] | [[1, 0], [0, 1]] | [[2, 1], [0, 3]] | [[0, 1], [1, 0]] | In [[1, 3], [2, 6]], the second row is twice the first.
If P is the permutation matrix in PA = LU, what changes when you solve Ax = b using those factors? | The first triangular right-hand side is Pb | The last unknown becomes Pb | A is automatically diagonal | No row swaps may occur | Multiply both sides of Ax = b by P before the solves.
For I − 2I, what happens to a vector when multiplied by the result? | Its sign reverses | It is unchanged | It doubles | It becomes zero | I − 2I = −I, so every component is negated.
''',
 deck='''
Matrix dimensions | A pair m × n giving the number of rows first and the number of columns second.
Conformable product | A product AB in which A has as many columns as B has rows.
Matrix–vector multiplication | Ax is the linear combination of A’s columns with coefficients from x.
Inner product entry | Entry (i, j) of AB is the dot product of row i of A with column j of B.
Permutation matrix | The identity with its rows rearranged; left multiplication reorders rows.
Pivoted elimination | Use row swaps to obtain usable pivots; a permutation can be recorded in PA = LU.
Unit lower-triangular matrix | A lower-triangular square matrix with ones on the diagonal.
Forward substitution | Solve a lower-triangular system from top to bottom.
Associativity of multiplication | When conformable, (AB)C = A(BC).
Distributivity of multiplication | A(B + C) = AB + AC when the sums and products are defined.
Gauss–Jordan augmentation | Row-reduce [A beside I] to [I beside A⁻¹] if A is invertible.
Inverse of a product | (AB)⁻¹ = B⁻¹A⁻¹ for invertible square factors of the same size.
Symmetric matrix | A square matrix satisfying Aᵀ = A.
Diagonal matrix | A square matrix with every off-diagonal entry equal to zero.
''')
