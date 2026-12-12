# Controls for the split disk estimate

The proof uses the rational estimates in [replay.py](replay.py). The only floating-point steps there are the final three illustrations involving the log factorial, which do not enter the bound. Three additional comparisons test the signs, indexing and scope of the formulas. They cannot check a uniform asymptotic estimate or prove a nonvanishing claim for every input.

## 1. Physical and deformed matrices

In [matrix_check.py](matrix_check.py) the characteristic is $1000003$ and the initial symbols for $G,\pi^2/4$ are $41,19$. They are formal values in the field. The changes $\epsilon=0,3,-41$ include the physical point and $X=0$. Take $e=0,1,2$ and $(n,b,q,g,h,\kappa)$ among
$$
 (12,2,0,2,2,1),\quad(23,5,2,2,3,2),\quad
 (58,9,3,5,3,1),\quad(16,1,1,3,2,0).
$$
We compare elimination in [§§4–6](analytic.md) with the moment recurrences.

* Form the raw arrays at $G+\epsilon$ by the diagonal and edge recurrences in [§1](digits.md). Difference rows and columns at the prescribed orders. Combine the two components for a first-range row by moving the coefficients of $t^{i+1}(1-t)^{2\kappa}/\sqrt{1-t^2}$ below $L$ into the second block. In (M8) retain the factor $(1-\xi_l)^{h_P}$ in each extra column. Call this matrix $Z$.
* Independently fill four blocks of Taylor columns of size $H'+e$. Scale both $U,u$ by $\pi$ and both $V,v$ by $\pi^2$ in (M2), using these units also for their jets. Use $-v$ in the scaled units at $t=0$. In the fourth component at $z=0$ add $4\epsilon/\sqrt{1-z^2}$ times the first polynomial to the scaled expansion. Write $\tau$ for the determinant of the resulting linear system including the borders. This choice of units removes the powers of $\pi$ in the elimination.

With $\alpha_l=l+1$, $\xi_l=l+6$, $1\le l\le e$, let $F,\beta_l$ be as in [§6](analytic.md#6-arbitrary-allowed-deletions), $F_\infty=\operatorname{lc}F$ and $\Delta=\prod_{l<m}(\beta_m-\beta_l)$. Check
$$
 \tau^2=(\det Z)^2\left(
 \Delta^2 F(1)^{2h+3q} F_\infty^{\,2H-4H'+q-e+1}
              \prod_{l=1}^e F(\xi_l)(1-\xi_l)^q\right)^2 .
$$
Squaring removes the row and column ordering sign. Indeed the product of the diagonal basis evaluations in the fourth component is $\pm F_\infty^{-(b+q)+e-1}\Delta^2$. Include the other basis factors $(F_\infty^{H'}/\Delta)^4$ and divide them out of the determinant. At $z=0$ the triangular multiplier contributes $F_\infty^{2H-b}$, at $t=1$ it contributes $F(1)^{2h+3q}$, and at the ordinary points one obtains the displayed product. This is the calculation of [#151, (M8)][prior] with the changed units and split orders. All 36 tests have both sides nonzero. See [matrix.txt](matrix.txt).

## 2. Local reductions

[checks.py](checks.py) evaluates small arrays directly and compares their reductions with the formulas in [digits.md](digits.md). It checks 120252 first-digit cases and 6968 central cases. In the 89 filtered tests, 68 use a positive split. There is also a test at $x=1$ modulo 11 with both the predicted lower bound and actual corank equal to one. See [digits.txt](digits.txt).

## 3. Full design at the first dilation

[residual.py](residual.py) tests the residue equations of [corank.md](corank.md) at $N=128$ for eight primes. It uses the first-digit formula, retaining the whole solution space of each residue before imposing the conditions at $1,-1$. It row-reduces the remaining system directly, without any generic rank assumption. Thus this comparison tests the combinatorial estimate **given** the reduction. It does not assemble the original $7424$ by $7424$ array. At $p=211,229,241,257,263,307,337,359$ the nullities are respectively $14,0,0,6,40,4,78,64$. Each agrees with its lower bound. See [residual.txt](residual.txt).

[prior]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/analytic.md

## 4. Primitive determinants

[The replay](primitive.py) builds the matrix of §2 of the [proof](proof.md)
over $\mathbb Q[X]$. It applies the finite differences to the moments and
the prescribed contact correction to the second component. For the full
determinant it clears denominators by row, interpolates through the degree
bound, checks the value at $X=-1$, and divides by the coefficient gcd
with positive leading sign. Run `python3 -B primitive.py --details` for
ascending integer coefficients, degree, height, coefficient $\ell^1$ norm,
signed primitive multiplier and the enclosing dyadic interval. The two
integer endpoints share the power-of-two denominator in each record.
The [three summaries](primitive.txt) give the shape, degree, logarithms
in the order used in the rate table, and SHA-256 of the compact JSON
containing the exact data.

This calculation reuses the monomial rational arrays, Bareiss elimination,
integer interpolation and enclosure arithmetic from the double-pencil
package at canonical revision `30fd5dd14e6480ebecec90d26c0cf47bc4a973d9`.
OpenAI Codex (GPT-6, effort not exposed) supplied the three finite controls
as a same-family advisory check of the normalization. [Rational arrays](https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/arithmetic_checks.py) · [Interpolation and enclosure](https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/finite.py)
