# The second prime-index pencil

Here $p=163,N=109,n=6322,d=5777,g=545$, unless the control $(101,151)$ is specified. Reduce $B(Y)=p^2 A_N^0+Y L_N$ over $k=\mathbb F_{163}$, as $A+YE$ in the original row/column conventions of [Litsey v7, (2.1)–(2.4)](https://hexagonmath.org/pdf/2610.00187v7#page=9). Matrix indices below are **zero-based**, minors are taken in the displayed natural order, and the row polynomials ascend in $Y$.

## 1. Matching minors, not a rank survey

**Lower bound.** At $Y=0$, keep columns $0,\ldots,6288$ and all rows *except* $6274,\ldots,6306$. This $6289$-square minor has determinant **123 modulo 163**. Exact elimination on the whole matrix selected the indices; refactoring the actual submatrix and accounting for the row sign gives the residue. Thus the rank over $k(Y)$ is **at least** 6289. A specialization by itself gives no upper bound.

**Upper bound.** The two $K=39$ cells have unfiltered dimensions $31,3$ and separated dimensions $30,2$. The [coupling proof](coupling.md) constructs the additional row from two signed maximal-minor profiles and one row-index division by $(z-1)^2$. For each $38\times39$ coarse pencil, [coupled.py](coupled.py) interpolates every signed minor at 39 distinct arguments (degree bound 38), directly multiplies the resulting vector polynomial by the affine coarse pencil, and checks a held-out cofactor evaluation at 2. Both profiles have degree 35; their sums at 2, in the order $(49,6),(50,7)$, are 38 and 137. Taking their cross-products as in (5) gives a row of exact degree 70 with a nonzero coordinate **58 at original row 56** when $Y=2$. The separated rows vanish at every center. [Construction and coefficient digests](coupled.json).

For an original row polynomial $v=\sum_{i=0}^h v_i Y^i$, the dense check computes $v_0A$, $v_iA+v_{i-1}E$ $(1\le i\le h)$, and $v_h E$. For the 32 separated rows and the one coupled row, this gives respectively **7,485,248** and **455,184** scalar zero checks. Applying $Y=2$ to all 33 actual row polynomials gives a minor on columns **0 through 32 of determinant 10 modulo 163**: the row order is the 30 cell-49 monomials by ascending exponent, the two cell-50 monomials by ascending exponent, then the coupled row. A second implementation in #28 builds bases of the two specialized coarse kernels and checks every column by packed integer arithmetic. See the [matrix, polynomial and pivot records](pencil.json) and [checker](pencil.py). It follows that the generic rank is **exactly 6289**, hence generic corank **33**. The two-row-cell formula does not rely on guessing that a finite-field rank is generic.

**First pair revisited.** The same explicit row formula at $(101,151)$ gives degree 70, with nonzero center 73 at original row 52 and profile sums 131 and 89 modulo 151. Original-column coefficient checks and a separate 29-vector independence check are included. This *constructively explains* #28's extra direction rather than assuming its numerically discovered coordinates. The retrieved and reconstructed vectors may have different representations modulo the separated kernel.

## 2. Is degree 70 necessary?

Use the same pivot rows/columns to block $A,E$ with leading $6289$-square $A_{11}$. For the transposed pencil, put
\[
 H=A_{11}^{-t}E_{11}^t,\quad X=A_{11}^{-t}A_{21}^t,\quad
 V=A_{11}^{-t}(E_{21}^t-E_{11}^t X).
\]
The checker tests the two defining linear systems for $X,V$. Replace the pivot coordinates in a kernel vector by $u-Xt$, where $t$ is the 33-vector of free coordinates. After reversing the parameter to $\lambda A^t+E^t$ and multiplying the pivot rows by $A_{11}^{-t}$, the first block equation is $(\lambda I+H)u+Vt=0$. Dropping the lower equations can only **increase** the filtered solution dimension.

Let $R_i=\operatorname{rank}[V,(-H)V,\ldots,(-H)^iV]$, $R_{-1}=0$. For a kernel polynomial of degree at most $h$, the coefficient $u_h=0$, $u_{i-1}=-Hu_i-Vt_i$ for $i\ge1$, and the constant equation is $\sum_{i=0}^h(-H)^i Vt_i=0$. Thus all kernel vectors of this degree bound are determined by a subspace of dimension at most $33(h+1)-R_h$. Reversal **at the chosen degree bound** preserves the filtered dimension for the original pencil. [Exact increment computation](pencil.json):

| Level $i$ | $R_i-R_{i-1}$ |
|---|---:|
| $0$–$34$ | 33 |
| $35$–$69$ | 1 |
| $70$ onward | 0 |

The rank stabilizes at 1190, since adding level 70 does not enlarge the span of the preceding levels, which is then $H$-invariant. For every $h$, the upper bound equals
\[
 32\max(0,h-35+1)+\max(0,h-70+1).
\]
It is achieved by polynomial multiples of the 32 degree-35 rows and the one degree-70 row: their independent values over $k(Y)$ make all the admissible monomial multiples independent over $k$. Hence they span each filtered kernel, form a minimal polynomial basis, and **no independent 33rd row can have degree 69 or less**.

As a separate construction, the final independent level-69 column in the compressed calculation gives a dependence on adjoining the corresponding level-70 column. The [138 nonzero tail entries](pencil.json) specify that dependence. Solving the triangular recurrence, undoing the pivot subtraction and reversing coefficients gives *another* degree-70 row. It passes all 455,184 original scalar coefficient checks. Its values on the 39 center rows, coefficient by coefficient, equal **81 times** those of the structural row, nonzero at $Y=2$. Neither construction uses the other's polynomial to discover its relation. These are author cross-checks, not independent mathematical review.

## 3. Exact content at 163, not just a corank bound

Let $F(Y)=p^{-33}\det B(Y)\in\mathbb Z_{(p)}[Y]$; its integrality follows from the generic rank and the Gauss valuation, as in [the family proof](coupling.md). For the constant coefficient [local_layer.py](local_layer.py) reconstructs $p^2 A^0_N$ modulo $p^2=26569$ from the literal rational moment recurrences, projects into the original Chebyshev rows and compares **all $6322^2$ entries modulo $p$** with the separate digit formula. Unit-pivot elimination over $\mathbb Z/p^2$ leaves a $33$-square residual divisible entrywise by $p$. Dividing its **entries**, not its determinant, by $p$ recovers a matrix modulo $p$. Its determinant is 116; the signed product of the unit pivots is 40, so $F(0)\equiv76$.

For the coefficient of $Y^d$, use the signed leading-stack identity of [#17, §1](../DET-proposal-alephnan-20261123-conjugate-minors/proof.md). Replace the $d$ slope rows by their Toeplitz representation and multiply only the $g$ lower moment rows by $p^2$ (the leading coefficient of $B$ scales by $p^{2g}$). The corresponding signed unit-pivot product is 5 and the divided residual determinant 155. Restoring the source row multiplier $8\bmod p$ gives $[Y^d]F\equiv8\cdot5\cdot155\equiv6$. Both residual matrices are full rank, and [local.json](local.json) contains every one of their entries. Four scalar Smith examples and all three literal 58-square toy generators also pass the predecessor's rational controls. The small replay separately computes both residual determinants using scalar integer elimination.

For $d=5777$, $v_p(d!)=35$; the source denominator has $v_p(D_{109})=2n$. Thus
\[
  v_{163}(a_{109,j})\ge68+2j \quad(0\le j\le5777),\qquad
  \text{equality at }j=0,5777.
\]
The exponent of 163 in the ordinary coefficient gcd of $Q_{109}$ is **exactly 68**. In particular, $F$ has unit constant and leading coefficients; in any extension, a positive or negative root valuation would make the constant or top term uniquely smallest. Every root of $Q_{109}$ therefore has valuation **$-2$** with $v_{163}(163)=1$. This is a finite statement about the witness, not about $G$ being a root, about the full gcd, or about the 163-adic value of $G$.

**Exact arithmetic bounds.** Bounds for the inherited rank blocks at $p$ are $(96+1)162^2=2,545,668<2^{24}$; long mod-$p$ products use binary64 and sum at most $6322\cdot162^2$. At $p^2$ the worst full dot-product bound is $6323\cdot26568^2=4,463,144,079,552<2^{53}$. Dense operations use ordinary CPU floating formats only as exact integer accumulators with modular reduction between stages, never an SVD or tolerance-based rank. The moment generator separately enforces the int32, packed-convolution and uint16 bounds. The small trial at prime 283 uses packed integers, not the binary32/one-byte digit path.
