from .common import make
U = make(10,'6.4',refresh=['la-eigen','la-dot'],
 roadmap=['Record matrix dimensions; (AᵀA) acts on input coordinates.', 'Compute its nonnegative eigenvalues and their square roots, ordering singular values from largest to smallest.', 'Interpret leading directions relative to the data and their units; center observations for ordinary covariance PCA.', 'For approximation or sensitivity, check how small singular values affect discarded variance, error, or amplification.'],
 algebra=['A = UΣVᵀ', 'AᵀAvᵢ = σᵢ²vᵢ', 'uᵢ = Avᵢ/σᵢ when σᵢ > 0', 'PCA explained share = λᵢ/(sum of covariance eigenvalues), when total variance is positive'],
 example=('A sample two-variable centered dataset has covariance diag(9, 1). Which first PCA direction should be reported? What fraction of variance does it explain?',
          ['The covariance eigenvalues are 9 and 1.', 'The larger eigenvalue belongs to the first coordinate direction.', 'Its share is 9/(9 + 1) = 0.90.'], 'First coordinate direction, up to sign; 90% of the sample covariance variance.'),
 attempt=('For A = diag(4, −2), find its singular values and 2-norm condition number.',
          ['AᵀA = diag(16, 4).', 'Its eigenvalues are 16 and 4.'],
          'Take nonnegative square roots of those eigenvalues and compare their sizes.',
          ['σ₁ = √16 = 4 and σ₂ = √4 = 2.', 'A is invertible, so its condition number is σ₁/σ₂ = 2.'], 'Singular values 4 and 2; condition number 2.'),
 hints=['Check the signs of the eigenvalues of this real symmetric matrix.','For a nonzero diagonal matrix with no zero diagonal entries, first take absolute values of its diagonal entries.','Use the larger covariance eigenvalue divided by their sum.','Write QᵀQ = I and take square roots of its eigenvalues.'],
 practice=[('A dataset’s nonzero covariance eigenvalues are 6, 3, and 1. How much variance do the first two components explain?','Add their eigenvalues and divide by the total.','90%.'),
           ('If singular values are 5, 2, and 0, what is the matrix rank?','Count the positive singular values.','Rank 2.')],
 misconception=('The largest principal component proves what physical process caused the variation.','PCA identifies high-variance directions. Attribution needs separate evidence.'),
 quiz='''
For A = diag(−6, 2), what are its singular values, largest first? | 6, 2 | −6, 2 | 36, 4 | 2, 6 | Singular values of a real diagonal matrix are its absolute diagonal entries, sorted.
What is the defining relation between right singular vectors and AᵀA? | They are eigenvectors of AᵀA | They are all in N(A) | They are the rows of AᵀA | They must equal the columns of A | AᵀAvᵢ = σᵢ²vᵢ.
What is true of every singular value of a real matrix? | It is nonnegative | It is strictly positive | It is nonzero exactly when A is square | It must be an integer | Singular values are nonnegative square roots of eigenvalues of AᵀA.
For A of size 5 × 3, what is the size of AᵀA? | 3 × 3 | 5 × 5 | 3 × 5 | 5 × 3 | Aᵀ maps five coordinates to three; AᵀA acts on three input coordinates.
If A’s singular values are 7, 5, 0, and 0, what is its rank? | 2 | 0 | 3 | 4 | The rank equals the number of positive singular values.
For singular values 12, 3, and 2 of an invertible square matrix, what is its 2-norm condition number? | 6 | 4 | 9 | 24 | Use largest divided by smallest: 12/2 = 6.
What does a very small nonzero singular value mean for solving systems? | Some perturbations can be amplified strongly by the inverse | The inverse dampens all perturbations | It guarantees a numerically easy system | It guarantees a larger determinant | Solving in that singular direction divides by a small number.
A symmetric matrix has eigenvalues 8 and 1. Is it positive definite? | Yes, both are positive | No, they are unequal | No, one eigenvalue must be zero | No, both must equal 1 | A real symmetric matrix is positive definite exactly when every eigenvalue is strictly positive.
A symmetric matrix has eigenvalues 4 and 0. What can you conclude? | It is positive semidefinite but not positive definite | It is positive definite | It is indefinite | It is negative definite | No eigenvalue is negative, but the zero eigenvalue prevents strict positivity.
If a centered dataset has covariance eigenvalues 8 and 2, what share of its variance belongs to the leading component? | 80% | 20% | 50% | 100% | Divide the leading eigenvalue by total variance: 8/(8 + 2).
What constant is typically subtracted from each variable in ordinary covariance PCA before computing its directions? | That variable’s sample mean | The global maximum | Its sample variance | The mean of the eigenvalues | Centering measures covariance around each variable’s own mean.
Why might scaling the variables change the result of PCA? | Variance depends on the units of the input variables | The sign of an eigenvector is fixed by its units | Scaling preserves the covariance in every case | PCA applies only to unitless inputs | A change of scale changes relative variances and therefore can rotate the fitted directions.
For an orthogonal 3 × 3 matrix, what are its singular values? | 1, 1, 1 | 3, 2, 1 | 1, 0, 0 | 3, 0, 0 | AᵀA = I has three eigenvalues equal to 1.
For σᵢ > 0, how can uᵢ be recovered from a right singular vector vᵢ? | uᵢ = Avᵢ/σᵢ | uᵢ = Aᵀvᵢ × σᵢ | uᵢ = vᵢ/σᵢ² | uᵢ = σᵢvᵢ for every matrix | Rearrange Avᵢ = σᵢuᵢ, dividing only when σᵢ is nonzero.
If a rank-two approximation retains the two largest singular values, which information is deliberately discarded? | Components associated with all smaller singular values | The mean of every vector automatically | The two leading singular directions | Every nonzero singular direction | Truncated SVD keeps the leading singular terms and drops the rest.
Which statement about the first PCA loading vector is correct? | Its sign can be reversed without changing the modeled axis | It is always the vector of all ones | It always points east in an Earth dataset | The largest component proves a cause | A one-dimensional axis is the same when its direction is negated.
''',
 deck='''
Left singular vector | An output-space direction uᵢ, equal to Avᵢ/σᵢ when σᵢ is positive.
Right singular vector | An input-space direction vᵢ that is an eigenvector of AᵀA.
Singular-value rank test | Count the positive singular values to find the rank of the matrix.
Frobenius energy | The sum of squared entries of A, also the sum of squared singular values.
Truncated-SVD Frobenius error | Square root of the sum of the squared singular values that were omitted.
Positive semidefinite matrix | In this unit, a real symmetric matrix with xᵀAx ≥ 0 for every x.
Indefinite quadratic form | A quadratic form taking both positive and negative values on nonzero vectors.
Covariance matrix | A symmetric matrix of variances on its diagonal and pairwise covariances off the diagonal.
Centering data | Subtract each variable’s mean from every observation of that variable.
Explained-variance ratio | Component covariance eigenvalue divided by total variance when total variance is nonzero.
Principal score | Coordinate of a centered observation after projection onto a principal direction.
Principal loading direction | The unit covariance eigenvector defining an axis in the variable coordinate space.
Singular-direction sensitivity | Reversing a small nonzero singular stretch amplifies errors in that direction.
Pseudoinverse rule | Invert each positive singular value, leave zero singular values at zero, then apply the reversed orthogonal factors.
''')

from .course import MIT_LESSONS, PCA
for i in (9, 10, 11, 15):
    U['quiz_add'][i]['sec'] = PCA
for i in (0, 1, 2, 3, 4, 5, 6, 13, 14):
    U['quiz_add'][i]['sec'] = MIT_LESSONS[10][2]
for i in (7, 8):
    U['quiz_add'][i]['sec'] = 'https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/resources/lecture-25-symmetric-matrices-and-positive-definiteness/'
U['quiz_sec'] = {1: MIT_LESSONS[10][2], 2: MIT_LESSONS[10][2], 3: MIT_LESSONS[10][2], 4: PCA}
U['deeper'] += [('MIT OpenCourseWare: Principal component analysis lecture notes', PCA,
                 {'en':'Connect the singular vectors of a centered data matrix with the principal directions of its covariance matrix.'})]
