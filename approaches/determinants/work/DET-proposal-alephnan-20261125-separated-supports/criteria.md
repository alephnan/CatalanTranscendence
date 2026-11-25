# A fixed-rank test for all algebraic degrees

This criterion applies to either family, and more generally to any
sequence with the one-sided root property below. Fix $r\ge1$ and
$\alpha\in\mathbb R$. Suppose $P_\ell\in\mathbb Z[X]$ is primitive of
degree $r$ with positive leading coefficient $q_\ell$, and all roots
have the form $\alpha-\delta_{i,\ell}$ with
$\delta_{1,\ell}\ge\cdots\ge\delta_{r,\ell}>0$ and
$\delta_{1,\ell}\to0$. Then $H(P_\ell)=\max_j|[X^j]P_\ell|\asymp_{\alpha,r}q_\ell$.
In what follows all products take place at a common index $\ell$.

**Theorem 5 (proved here using Schmidt's subspace theorem).** If some
$\epsilon>0$ gives, for infinitely many indices,
\[
 q^{r+1}\prod_{i=1}^r\delta_i^{\,r+1-i}
 \le H(P)^{-\epsilon},
 \tag{15}
\]
then $\alpha$ is transcendental. The theorem uses a fixed polynomial
degree and covers all possible degrees of $\alpha$.

**Proof.** Write $e_k=e_k(\delta_1,\ldots,\delta_r)$ for the elementary
symmetric functions, $e_0=1$. Positivity gives
\[
 \prod_{i=1}^k\delta_i\le e_k\le \binom rk\prod_{i=1}^k\delta_i,\qquad
 0<e_{k+1}/e_k\le r\delta_1\longrightarrow0.
\]
The expansion $P/q=\sum_{k=0}^r e_k(X-\alpha)^{r-k}$ implies
$P^{(j)}(\alpha)/j!=q e_{r-j}$. Hence the product of these $r+1$
linear forms in the integer coefficient vector is within fixed positive
multipliers of the left side of (15). The primitive heights tend to
infinity: bounded height supplies finitely many polynomials, each with
fixed strictly positive root distances. Thus the multiplier in the
product bound can be absorbed by replacing $\epsilon$ with
$\epsilon/2$.

If $\alpha$ were algebraic, the forms would have real algebraic
coefficients. They are linearly independent since translation is an
invertible change of polynomial basis. Schmidt's subspace theorem would
put those integer vectors in finitely many proper rational subspaces.
In fact the sequence eventually avoids each fixed proper **real**
subspace. For a nonzero real linear functional vanishing on that
subspace, let $k$ be the first index on which it is nonzero on the
basis $(X-\alpha)^{r},\ldots,1$. Dividing its value on $P/q$ by $e_k$
gives a limit equal to that nonzero basis value, by
$e_{j}/e_k\to0$ for $j>k$. This rules out the finite union. $\square$

The exact archimedean theorem used here is W. M. Schmidt's subspace
theorem on the product of $r+1$ independent algebraic linear forms on
$\mathbb Z^{r+1}$, with the sup norm and finitely many proper rational
exceptional subspaces. Schlickewei states this version in his ICM
lecture, equation (0.2), with the equivalent Euclidean norm. Fixed-dimensional norm equivalence only reduces the power saving. It imposes
no bound on the algebraic degree of the coefficients.
[Schlickewei, *The Subspace Theorem and Applications*, p. 197](https://ems.press/content/book-chapter-files/27149)

For [Theorem 3](irreducible.md), with $n_1\to\infty$, (8) makes
\[
 \liminf\frac{\log q}{b\sum_{i=1}^r(r+1-i)n_i}<\frac1{r+1}
 \tag{16}
\]
sufficient for transcendence of $G$. The strict gap gives exponential
decay on an unbounded subsequence; (9) turns this into a fixed power of
the height. For equal rates $n_i=n$, the discriminant bound in (7) for
$r\ge2$ already gives $\log q\ge brn/2-O_r(1)$, exactly the threshold
in (16). In general the difference between the threshold quantity
$b\sum_i(r+1-i)n_i/(r+1)$ and the lower bound quantity
$b\sum_i(r-i)n_i/(r-1)$ is
\[
 \frac b{(r-1)(r+1)}\sum_{i=1}^r(2i-r-1)n_i.
\]
This is positive for any nonconstant nondecreasing profile. The more
precise [primitive prime-window estimate](prime-window.md) rules out
(16) throughout this Chebyshev family: the threshold never exceeds
$bN$, whereas $\log q\ge(16/3-o(1))N$ and $16/3>b$.
For the full disjoint-support pencil of [Theorems 1 and 2](rates.md)
the same one-sided subspace criterion (15) applies directly, with its
own primitive $q$ and actual $\delta_i$. Its arithmetic comparison
remains open.

## Optimal product for fixed forms at the real place

On the same sequence, any $r+1$ fixed linearly independent real linear
forms on coefficient space have absolute-value product at least
$c\,q^{r+1}\prod_{k=0}^r e_k$ for all sufficiently large indices, with
$c>0$ depending on the forms, $\alpha$ and $r$. For a form $L$ let
$j(L)$ be its first nonzero index on the basis
$v_j=(X-\alpha)^{r-j}$. Then
$|L(P)|/(q e_{j(L)})\to |L(v_{j(L)})|>0$. Order these indices as
$j_1\le\cdots\le j_{r+1}$. At most $r+1-k$ of the independent forms
can vanish on the $k$-dimensional span of $v_0,\ldots,v_{k-1}$.
Consequently $j_s\le s-1$ for every $s$. Eventually the $e_k$ are
decreasing, so multiplying the individual estimates proves the lower
bound. The divided-derivative forms in Theorem 5 attain the comparison
quantity exactly. This comparison fixes both the forms and the single
real place.

## Independent check using a principal minor

For the irreducible pencil write $F(X)=\det(XI-C)$ with
$C=GI-E$ rational symmetric, and let $F_0=\det(XI-C_0)$ delete the last
row and column. Let $q_0$ be the primitive leading coefficient for $F_0$.
The eigenvalues of $C_0$ and entries of $C_0$ are bounded uniformly in
the profile, by [Theorem 3's quadratic-form estimates](irreducible.md)
also applied to the positive definite principal submatrix of $B$.
Write $x_r=C_{rr}$ and $u_i=B_{ir}/a_i$ for $i<r$. Then
\[
 F(X)=(X-x_r)F_0(X)-a_r^{-2}\,u^\top\operatorname{adj}(XI-C_0)u .
\]
At every zero $\xi$ of $F_0$ this gives $|F(\xi)|\le C_B/a_r^2$.
For $r\ge2$, irreducibility of $F$ makes the resultant of $qF$ and
$q_0F_0$ a nonzero integer. The root product formula therefore yields
$q\ge c_B a_r^2 q_0^{-r/(r-1)}$.
In rank two its absolute value is exactly
$q q_0^2 B_{12}^2/(a_1^2 a_2^2)$.
The finite replay computes the nonzero integer resultants directly
from their Sylvester matrices, including this independent equality in rank two.
