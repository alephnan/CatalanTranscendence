# All combinations of the shifts

Use (1)–(4) and the additional commutations of
[the theorem](proof.md). The conclusions also hold when
omitting those commutations, by the same lower bound and
the inclusion of admissible pairs. Put
$$
  \mathbf q(v,u)=(u^t O v)_{O\in\mathcal B_e}.
$$

**Theorem (proved here).** At each prime in one of the three
bands of §3 of the main proof, let $j$ equal $4,2,0$, respectively.
For fixed $\epsilon>0$ and all sufficiently large $n$, outside
the possible single-prime exception of that section, the reductions
of $p^{-j}\mathbf q(v,u)$ span $\mathbb F_p^{(e+1)^2}$. Over the
rationals the arrays likewise span the full space. A single pair
can have every coordinate nonzero.

More quantitatively take any sequence of nonzero integer
matrices $R$ in the rational span of $\mathcal B_e$. Let
$H\ge1$ be the largest absolute entry, with $\log H=O(n)$.
Write $\gamma_n(R)$ for the positive odd gcd of the values of
$u^t Rv$ over all admissible pairs. Then
$$
   (10/3)n-o(n)\le\log\gamma_n(R)
       \le (10/3)n+\log H+o(n).                                    \tag{17}
$$
In particular the rate is still $10/3$ whenever $\log H=o(n)$.
The height term is sharp for odd scalar multiples of the identity.
For $e=O(\sqrt n)$ the subexponential case includes every
individual shift in (2). All these statements concern unrestricted
input heights, including for the version over $\mathbb Z[1/2]$.

## 1. Span in the three bands

A nonzero linear combination modulo $p$ of the array coordinates
corresponds to
$$
                  R=\sum_{s=0}^e P_s(D)U^s,\qquad \deg P_s\le e ,
$$
with some nonzero polynomial. We show this combination survives
on the admissible pairs after scaling by $p^{-j}$. Use the
families and the dimension argument in
[the coupled construction](coupled.md). It suffices that
replacing the $m$ pairing columns by the new ones loses $o(n)$
in the joint rank, since $m\gg_\epsilon n$ and all prescribed
codimensions are $o(n)$. The trace constraints remain unchanged.

In the first two bands $R$ maps columns on $J$ to columns on
$J'$. Choose the largest $s$ with $P_s\ne0$. With column $l\in J$
use row $l-s$. This gives a triangular submatrix with diagonal
$P_s(l-s)$. At most $e$ entries vanish because $m<p$.
Consequently the pairing rank on $J'$ is at least $m-e$,
up to the one sum condition in the second band. The separate
trace minor uses only rows outside $J'$, as before.

In the last band use §5 of that construction. With
$E(Z)=\prod_{l=0}^{e-1}(Z-l)(Z-n-l)$, the column
$z(E F)$ for $\deg F<m$ transforms under $R$ into $z$ of
the polynomial
$$
        \sum_{s=0}^e C_s(Z) F(Z+s),\qquad
        C_s(Z)=P_s(Z)E(Z+s)
          \prod_{l=1}^s\frac{(Z+l-b-1)^2}{(Z+l)(Z+l-n)}.
$$
The coefficients $C_s$ are polynomials of degree at most $3e$.
For the largest $s$ with $P_s\ne0$, also $C_s\ne0$.
Treat the values of $F$ at $0,\ldots,m-1$ as free variables
by interpolation. Testing the displayed sum at
$0,\ldots,m-s-1$ gives a triangular system in those variables
with last offset $s$. At least $m-s-3e$ pivots survive.
All outputs have degree below $m'=m+3e$, so (9) gives the
same rank in the pairing block independently of the trace
columns. This proves the asserted span.

Local witnesses lift to global ones by scaling both sides
by integers prime to $p$. Thus one such prime, available by
the prime number theorem, gives full rational span as well.
In the first band the column and row parameters after imposing
all equations still run over a product of linear spaces
with local integrality. The rational spaces here are independent
of the tested combination. No array coordinate vanishes
identically on their product by the span argument. Their
product as polynomials is nonzero, so there is one rational
choice making all coordinates nonzero. Clearing denominators
in (3) retains that property.

## 2. The height term

The common coordinate divisor of [§4](proof.md) gives the
lower bound. For the upper bound first divide $R$ by the
positive gcd of its entries. Restoring it costs at most
its log, which adds to the log height of the primitive matrix
to give $\log H$. Thus assume primitive entries. At each
prime $p$ in §1, the rational polynomials $P_s$ for this
matrix are integral at $p$ for large $n$. Indeed one can
interpolate each offset on rows $0,\ldots,e$ since $p>e$
and $2e<n$. They cannot all vanish modulo $p$ by primitivity.
The upper bounds of the three bands therefore apply unchanged.

For all other primes adapt the
[exceptional-prime determinant](exceptional.md). Take
$m=\lceil\sqrt{n(c_v+c_u+e+1)}\rceil$, so $m=o(n)$ and
$c_v+c_u+e=o(m)$. Keep $J,J',I'$ of that proof.
The same triangular argument over $\mathbb Q$ gives a nonzero
minor of $R$ on $m''\ge m-e$ columns $J_0\subset J$ and
$m''$ rows $J_1\subset J'$. In the square matrix $C$ use
the rows $I'\cup J_1$ and the old first $m'$ columns,
followed by $R e_j$ for $j\in J_0$. Since these last columns
vanish on $I'$, the determinant is nonzero. In place of (15),
$$
                \log|\det(D'C)|\le O_r(m^2)+m''\log H.
$$
Use $x$ on $J_0$ and $y$ on $I'\cup J_1$. The latter still
annihilates the first $m'$ columns. All $Ox$ for $O\in\mathcal B_e$
are supported on $J'$, so every trace equation holds. The
row and column argument in (16) applies with $m''$ in place
of $m$ and $u^t Rv$ in place of $u^t v$. With $g_p(R)$ its
minimum valuation this gives
$$
 \sum_{p>2}(g_p(R)-2a_p)_+\log p
 \le \frac{O_r(m^2)+m''\log H}{m''-c_v-c_u}
 \le \log H+o(n).
$$
Combining this with §1 and letting $\epsilon$ decrease to
zero as in the main proof proves (17).
