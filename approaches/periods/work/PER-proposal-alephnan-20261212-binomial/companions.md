# Which piecewise linear corrections can occur?

We prove the classification and optimal rates in [Theorem 2](proof.md).
Use the arcs and moment convention of [the integral proof](moments.md).

## Recovery of the knots

Suppose $f$ is continuous, real and piecewise linear with finitely many
knots on $[0,\pi]$, and zero off $I$. Assume that all $[f]_n$, $n>0$,
are rational and that at each fixed prime $p$
$$
             \max_{1\le n\le N}\max(0,-v_p([f]_n))=o(N).
$$
Use $v_p(0)=+\infty$. We impose no field condition on the original
slopes or knots. Since $f$ is zero near zero,
$f=\sum_a c_a B_a$ over the actual slope changes, $0<a<1$,
$c_a\ne0$. Hence
$$
            R_n=n^2[f]_n=\sum_a c_a\big((-1)^n-\cos(na\pi)\big).
$$
This is a sum $\sum_{i=1}^d b_i z_i^n$ with distinct nonzero bases
on the unit circle and nonzero coefficients. The knot $a$ contributes
$e^{\pm i a\pi}$ with equal coefficient $-c_a/2$. The possible
extra base is $-1$. If the sum is empty then $f=0$.

The monic polynomial $\prod_i(X-z_i)$ has rational coefficients.
Indeed its recurrence on $R_1,\ldots,R_{2d}$ has an invertible
system matrix, the Vandermonde matrix in the $z_i$ times
$\operatorname{diag}(b_i z_i)$ times the transposed Vandermonde.
Its roots are algebraic, and solving for the $b_i$ puts them in
the same splitting field. Every automorphism of that field permutes
the pairs $(b_i,z_i)$ by uniqueness.

For each place above a fixed $p$, normalize the valuation by $v(p)=1$.
Recover the $b_i z_i^n$ from $R_n,\ldots,R_{n+d-1}$ by the same
fixed inverse Vandermonde. Their valuations are bounded below by
$-o(n)$, so $v(z_i)\ge0$. This holds at every finite place. In
particular all elementary symmetric coefficients of the $z_i$
are rational integers. The same holds for their $m$th powers,
for every $m\ge1$, with coefficient sizes bounded by the binomial
coefficients since $|z_i|=1$. There are only finitely many such
polynomials. Each $z_i$ has only finitely many powers and is a
root of unity.

All primitive roots of a given order are conjugate. To recall why,
if $\eta$ has order $l$ and $p\nmid l$, let $F$ be its monic
minimal polynomial and $V$ that of $\eta^p$. Both divide $X^l-1$
in $\mathbb Z[X]$, and $F$ divides $V(X^p)$. If $F\ne V$ their
reductions are coprime since $X^l-1$ is squarefree modulo $p$,
contradicting $V(X^p)\equiv V(X)^p$. Iterate over prime factors
of any positive exponent coprime to $l$.

An order $l>2$ therefore requires the knot $2\pi/l$ to belong
to $I$. In particular $l\le8$. Orders three and seven are excluded
by $2\pi/3$ and $4\pi/7$, respectively. The only possible knots
as multiples of $\pi$ are
$$
       1/4,\quad 1/3,\quad 2/5,\quad 1/2,\quad 3/4,\quad 4/5.
$$
In a pair of equal coefficients at $z,z^{-1}$ the coefficient
belongs to $\mathbb Q(z+z^{-1})$ by Galois invariance and complex
conjugation. Thus the jumps at $1/3,1/2$ are rational. Those at
$1/4,3/4$ are conjugates in $\mathbb Q(\sqrt2)$ and those at
$2/5,4/5$ are conjugates in $\mathbb Q(\sqrt5)$. Here an absent
pair means two zero jumps. The sum of the first four jumps is zero
since the function vanishes on the middle gap. Linear independence
of $1,\sqrt2,\sqrt5$ forces all the jumps to be rational, so the
two conjugate pairs have equal entries within each pair.

The gap also gives $\sum_{a\le1/2}a c_a=0$. These two independent
conditions fix the jumps at $1/3,1/2$ given those at $1/4,2/5$.
Consequently $f=rH+sK$ with $r,s\in\mathbb Q$, since $H,K$ in
(3) have the two respective unit choices. The converse follows
from the explicit cosine formulas.

## Optimization at fixed mass

Let $[f]_0=b\pi^2$. Equivalently $r/24+s/60=b$. In (6) the first
three possible charges are determined by this table.
$$
\begin{array}{c|rrr}
   j&m_j &[H]_j &[K]_j\\ \hline
   1&-1/2&-1/4&-1/5\\
   2&1/4&3/16&1/5\\
   3&-11/18&-5/18&-11/90
\end{array}
$$
In particular at most one sign $\sigma$ can have
$v_{\sigma,1}=0$. For either specified sign the unique solution
with that cancellation is
$$
              f=-2\sigma H+(12b+\sigma)J .
$$
Here $v_{\sigma,2}=-3(b+\sigma/8)$. At $b=-\sigma/8$ the next
entry is $v_{\sigma,3}=7\sigma/36\ne0$. Thus the possibilities
for the unordered pair $\{k_+,k_-\}$ are $(1,1),(1,2),(1,3)$,
the last confined to $b=\pm1/8$. All three cases occur.
The term $qS$ has no effect on this list.

By (7) the first case has prefix log-rate $2$, the second $7/4$
and the third $5/3$. Both signs are available at every fixed
$b$ for a positive weight by (5). Thus the minimum over all
these positive weights is $5/3$ at the two exceptional slopes
and $7/4$ elsewhere. The knot recovery argument also shows that
allowing real piecewise linear corrections under the stated
arithmetic hypotheses adds nothing beyond these two rational
parameters. This argument concerns the two specified arcs and
the fixed logarithmic part only.
