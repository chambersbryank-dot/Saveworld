from .common import make
U = make(5,'2.7',refresh=['la-vector','la-row'],
 roadmap=['Write the dimensions of the matrix and state the ambient space of each vector.', 'Row-reduce to identify pivot and free columns.', 'Use original pivot columns for a column-space basis; use the reduced equations to find null-space directions.', 'Check the dimensions with rank–nullity and substitute null vectors into the original system.'],
 algebra=['C(A) ⊆ ℝᵐ, N(A) ⊆ ℝⁿ for A of size m × n', 'dim C(A) = dim C(Aᵀ) = rank A', 'dim N(A) = n − rank A', 'dim N(Aᵀ) = m − rank A'],
 example=('For A = [[1, 3, 4], [2, 6, 8]], find a basis for each of its column and null spaces.',
          ['The second row is twice the first; the first column is the only pivot column.', 'Use its original entries (1, 2) for C(A).', 'From x + 3y + 4z = 0, set (y, z) to (1, 0) and (0, 1), giving (−3, 1, 0) and (−4, 0, 1).'], 'Column basis {(1, 2)}; null basis {(−3, 1, 0), (−4, 0, 1)}.'),
 attempt=('For A = [[1, 1, 3], [1, 0, 1]], find its rank and one null vector.',
          ['Replace row 1 by row 1 minus row 2, giving [0, 1, 2].', 'Place [1, 0, 1] first to read the pivots.'],
          'Set z = 1. Read x and y from the two equations.',
          ['Pivot columns are 1 and 2, so rank is 2.', 'The null-space equations give x = −z and y = −2z.', 'For z = 1 the vector is (−1, −2, 1), and each original row dots to 0.'], 'Rank 2; one null vector is (−1, −2, 1).'),
 hints=['A subspace must contain the point (0, 0).','The sum of rank and nullity is 4.','Choose one elementary matrix for each independently variable entry.','Compare the number of vectors to the dimension of their space.'],
 practice=[('A 7 × 4 matrix has rank 3. Find both nullities.','Identify the dimensions of the domains of A and Aᵀ.','Nullity of A is 1; nullity of Aᵀ is 4.'),
           ('Does {(1, 0, 0), (0, 1, 0)} span all of ℝ³?','Look at the third component of every combination.','No. Its span is the plane z = 0.')],
 misconception=('Any spanning list is a basis.','A basis also has no redundant vector: its vectors must be linearly independent.'),
 quiz='''
Which set is a subspace of ℝ²? | {(x, 0) : x real} | {(x, 1) : x real} | {(x, y) : x² + y² = 1} | {(x, y) : x > 0} | The x-axis contains zero and is closed under addition and scalar multiplication.
Which condition is sufficient to show a set is not a vector subspace? | It does not contain zero | It contains exactly the zero vector | It has more than one vector | It contains a vector with a negative coordinate | Every vector subspace has the additive identity.
A 3 × 5 matrix has rank 2. What is the dimension of its row space? | 2 | 3 | 5 | 1 | Both row space and column space have dimension equal to rank.
A 3 × 5 matrix has rank 2. What is the dimension of the left null space? | 1 | 2 | 3 | 5 | Aᵀ has domain ℝ³ and rank 2.
Where does the null space of a 2 × 7 matrix live? | ℝ⁷ | ℝ² | ℝ⁹ | ℝ⁵ | Null vectors are input vectors and have one component per column.
A 2 × 4 matrix has full row rank. What is its nullity? | 2 | 0 | 4 | 6 | Its rank is 2, so nullity is 4 − 2.
Which list is a basis of ℝ²? | (1, 0), (1, 1) | (1, 0), (2, 0) | (1, 1) alone | (1, 0), (0, 1), (1, 1) | The vectors (1, 0) and (1, 1) are linearly independent, so they span ℝ².
Which vectors are independent? | (1, 1, 0) and (1, 0, 1) | (1, 2, 3) and (−2, −4, −6) | (0, 0, 0) and (0, 1, 0) | (1, 0, 0) and (1, 0, 0) | Neither (1, 1, 0) nor (1, 0, 1) is a scalar multiple of the other.
What is the rank of a matrix with every row a multiple of one nonzero row? | 1 | 0 | Its column count | Its row count | The row space is a line spanned by that row.
How do you obtain a column-space basis after row reduction? | Select the pivot columns from the original matrix | Take all columns of the reduced form | Take the zero rows of the reduced form | Select the nonpivot columns of the original matrix | Row operations locate the independent columns but may move the original column space.
Two solutions x and y satisfy Ax = Ay = b. Where must x − y lie? | In N(A) | In C(A) | In C(Aᵀ) only | Outside N(A) | A(x − y) = b − b = 0.
What is the null space of the row matrix [1, 0, 1]? | All (−t, s, t) for real s, t | Only (1, 0, 1) | The entire ℝ³ | All (t, s, t) for real s, t | The defining equation is x + z = 0; y is free.
If C(A) = ℝᵐ, what can you say about Ax = b? | It is solvable for every b in ℝᵐ | The solution is always unique | It is inconsistent for nonzero b | The nullity is necessarily one | C(A) contains exactly the right-hand sides that can occur.
How many degrees of freedom does a line through the origin have? | One | Zero | Two | Three | A single scalar parameter determines a point on the line.
What is dim N(A) when A has 4 columns and 4 pivots? | 0 | 1 | 4 | 8 | Rank and nullity add to 4, leaving no free directions.
What is the orthogonal complement of C(A) in the output space? | N(Aᵀ) | N(A) | C(Aᵀ) | C(A) | Being orthogonal to all columns of A means Aᵀy = 0.
''',
 deck='''
Row space | The span of the rows of A, viewed as a subspace of the input coordinate space.
Left null space | The vectors y satisfying Aᵀy = 0, perpendicular to all columns of A.
Ambient space | The larger vector space in which the vectors under discussion lie.
Basis coordinates | The scalars multiplying basis vectors to form a given vector; they are unique for a basis.
Particular solution | One vector xₚ satisfying Axₚ = b when the system is consistent.
Consistent solution set | A particular solution plus every vector in the null space.
Column-basis retrieval | Locate pivot indexes after reduction and collect those columns from the original matrix.
Null-space basis recipe | Assign each free variable 1 while setting the other free variables to 0, then solve for pivot variables.
Full column rank | Every column is a pivot column, so the null space contains only zero.
Full row rank | The pivot count equals the row count, so every vector in the output space is attainable.
Orthogonal complement of the row space | The null space of A in its input coordinate space.
Redundant vector | A member that can be removed from a spanning list without changing its span.
Dimension of an affine solution set | The number of independent free directions; translating a subspace does not change this number.
Rank equality | A and Aᵀ have equal rank, although their associated spaces can live in different dimensions.
''')
