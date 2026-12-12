# A boundary estimate for algebraic towers

This estimate supplies the numerator in [the rank comparison](proof.md#closing-the-rank-inequality). It uses ordinary Taylor determinants and the product formula. The key point is that a basis for a degree-$D$ coefficient field can be ordered locally by vanishing through **$DN$** positions when the polynomial multipliers have degree below $N$. Shrinking every template to the smallest common disk would lose this benefit.

## Statement

Use the number field $K$, normalized weights $w_\lambda$, templates $\phi_\lambda$ and sums $I,L$ in [the main note](proof.md#rate-check-and-theorem). Let
$$
 K(x)\subset F_0\subset F_1\subset K((x)),\qquad
 [F_0:K(x)]=D,\qquad [F_1:F_0]=k.
$$
Assume $F_0$ is meromorphic after each template substitution. Take a basis $b_1,\ldots,b_D$ of $F_0/K(x)$ and $a_1,\ldots,a_k$ of $F_1/F_0$, all Taylor germs. They are allowed poles away from the center. At each place let $a_i\circ\phi_\lambda$ be meromorphic at least on the **open** disk of radius $\exp(-\alpha_{\lambda,i})$ in the usual local absolute value. Here $0\le\alpha_{\lambda,1}\le\cdots\le\alpha_{\lambda,k}$, all zero except at finitely many finite places. Then
$$
 \frac I D\ \ge\ kL-\frac2k\sum_\lambda w_\lambda
                         \sum_{i=1}^k(i-1)\alpha_{\lambda,i}.          \tag{D}
$$
The case $k=1$, $a_1=1$, gives the zero-type estimate in [#105](../PER-proposal-alephnan-20261128-adelic-descent/criterion.md). This proof includes it.

## One global determinant

Put $m=kD$, $M=DN$. Use the $mN$ columns $x^j b_l a_i$ with $0\le j<N$. Select their Taylor coefficient rows in increasing degree whenever the rank increases. Let $n_s$ be the selected indices, starting at $s=0$, and $\Delta_N\in K^\times$ the resulting determinant.

We have $s\le n_s\le s+O(1)$. Indeed every nonzero combination has order at most $mN+O(1)$. Its norm from $F_1/K(x)$ is the determinant of its multiplication matrix with fixed denominators and numerator degrees at most $N+O(1)$ per entry. Thus the order of the norm at zero is at most $mN+O(1)$. All the other conjugates have orders bounded below uniformly, by the minimum of the orders of the finitely many conjugate basis elements in a Puiseux field. This proves the claimed bound because there are $mN$ distinct selected indices. In particular
$$
                    \sum_s n_s=m^2N^2/2+O(N).
$$
Composing columns with $\phi=\phi_\lambda$ multiplies the determinant by $\phi'(0)^{\sum n_s}$, as unselected rows are combinations of earlier selected ones. Multiplying all columns by a single analytic series with constant term one leaves it unchanged. Work in the usual local absolute values for the next two bounds.

## A finite place

Fix $0<\rho<1$, write $A=\|\phi\|_\rho$ for its Gauss norm, and abbreviate $\alpha_i=\alpha_{\lambda,i}$. Clear the poles of the $b_l\circ\phi$ on the closed disk of radius $\rho$ and those of each $a_i\circ\phi$ on the closed disk of radius $\rho e^{-\alpha_i}$. Use polynomial factors with constant term one, common to the $b_l$ and common to the $a_i$ respectively. The [one-variable division argument](local.md#finite-disks) allows this, enlarging the radii a little within the open disks if needed. Denote the cleared germs by $B_l,A_i$.

For $\rho$ in the value group, take $|u|=A$. The $M$ columns $(\phi/u)^j B_l$ have bounded norm on the radius-$\rho$ disk independently of $N$. A change of basis over the valuation ring with unit determinant gives columns $P_h$, $0\le h<M$, of orders at least $h$, with the same norm bound. At each step choose an entry of largest absolute value in the next coefficient row among the remaining columns, then clear that row in the others. If it vanishes use any remaining column. No division by a nonunit is needed in the change-of-basis matrix. Apply this same change for each $i$. Thus
$$
          |[\xi^n] P_h A_i|\ \le\ C_\rho \rho^{-n} e^{\alpha_i(n-h)}
                 \quad(n\ge h),
$$
and earlier entries are zero. This follows by convolution of the two coefficient bounds.

In the determinant expansion, assigning the largest $n_s$ to the largest $\alpha_i$ maximizes the total exponent. The sum of the $n_s$ in block $i$ minus the sum of $0,\ldots,M-1$ is $(i-1)M^2+O(N)$. Restoring the powers of $u$ gives
$$
 \log|\Delta_N|+\sum_s n_s\log(\rho|\phi'(0)|)
 \le \tfrac12m N^2\log A
       +D^2N^2\sum_i(i-1)\alpha_i+O_\rho(N).                         \tag{D1}
$$
At almost all places all column series have integral coefficients and $\phi$ is the identity, so use $|\Delta_N|\le1$ directly. For integrality away from finitely many primes, the [implicit recursion](arithmetic.md#implicit-equations) applies to any algebraic Taylor germ.

## An infinite place

Fix $0<\rho<1$ and clear all poles on the closed radius-$\rho$ disk by a common polynomial with constant term one. Let $\mu$ be the image of normalized circle measure under $\phi(\rho\,\cdot)$, and put $J=\iint\log|z-w|\,d\mu(z)d\mu(w)$.

For $N$ distinct points $p_j$ on that image, replace the powers of $x$ in each of the $m$ blocks by $Q_j(x)=\prod_{h\ne j}(x-p_h)$. Their change-of-basis determinant has absolute value $V=\prod_{h<j}|p_h-p_j|$, by evaluating at the points. A unitary change of the $mN$ columns makes the selected coefficient matrix triangular with successive columns vanishing to orders $n_s$. This is orthogonalization of the nested kernels of the first coefficient rows. On the radius-$\rho$ circle each resulting column is bounded by $C_\rho\sqrt{mN}\max_j|Q_j(\phi)|$. Applying Jensen's inequality for the leading coefficient to each column and summing gives
$$
 \log|\Delta_N|+\sum_s n_s\log(\rho|\phi'(0)|)
 \le m N\int\max_j\log|Q_j|\,d\mu-m\log V+O_\rho(N\log N).
$$

Take expectation for independent $p_j$ with law $\mu$. The mean of $\log V$ is $N(N-1)J/2$. For the other integral write the maximum as the sum of all $N$ logarithms minus the smallest one. The expected integral of the sum is $NJ$. The smallest term contributes $O_\rho(\sqrt N)$ by bounding its absolute value by the Euclidean norm of the $N$ logarithms, then using Cauchy–Schwarz. Therefore the right side in expectation is
$$
                          mN^2 J/2+o_\rho(N^2).                       \tag{D2}
$$

For the integrability used here, $\mu(B(w,u))\le C u^\epsilon$ for $0<u<1$, uniformly in $w$ and $\rho$ near one. Cover a compact annulus by finitely many coordinate neighborhoods where $\phi$ is a constant plus a power of a local coordinate. A disk of radius $u$ pulls back under a power of degree $e$ into at most $e$ disks of radius $u^{1/e}$ by factoring the difference. Use smaller charts with Lipschitz inverses, and the arc length bound for a disk on the source circle. The same argument works for each fixed positive $\rho$. Thus $\log|z-w|$ is square-integrable, the points are almost surely distinct, and $J$ tends to the stated boundary integral as $\rho\uparrow1$ by truncation.

## Product formula

Sum (D1) and (D2) with the weights $w_\lambda$ over the finitely many relevant places. The omitted logarithms of $|\Delta_N|$ are nonpositive. Divide by $mN^2/2$, let $N\to\infty$, then let the radii tend to one. At a finite place the limiting Gauss norm equals the supremum on the unit circle by reduction over the infinite residue field. The result is (D) after division by $D$.
