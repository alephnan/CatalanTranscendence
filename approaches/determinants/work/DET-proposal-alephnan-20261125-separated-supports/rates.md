# Sizes of all the roots and the primitive resultant criterion

Keep the hypotheses and notation of [Theorem 1](roots.md). Put $R=K^{-1}$ and
write its eigenvalues in decreasing order
$\delta_1>\cdots>\delta_r>0$. These are the distances from the roots to $G$.
For $S\subseteq[r]$, let $D_S$ be the coefficient of $\prod_{s\in S}z_s$ in
$\det(M(G)+\sum_i z_i U_iV_i^\top)$. Then $D_\varnothing=D(G)$ and
$D_S=D(G)\det K[S,S]>0$, with an empty minor equal to one. Jacobi's
complementary-minor identity gives
\[
 \det R[J,J]=D_{[r]\setminus J}/D_{[r]} .
\]

## A single additional exterior point

In the ordered integral for $D_S$, write $m_j=n_j-\mathbf1_{j\in S}$ and
\[
 d\sigma_j(x)=\prod_{s\in S}(x-p_s)\,(x-p_j)^{\mathbf1_{j\in S}}\,d\nu_j(x),
 \qquad a_S=\prod_{\substack{i<j\\i,j\in S}}|p_j-p_i|.
\]
The Vandermondes from the already marked points contribute $a_S$.
The other factors reduce to $a_S$ times the ordinary moment determinant
for $\sigma_1,\ldots,\sigma_r$ with multiplicities $m_1,\ldots,m_r$.
This follows by listing the local and global distances to each mark in
the proof of Theorem 1. Each $d\sigma_j/d\nu_j$ is bounded above and below
by positive constants depending only on the fixed supports and $S$.

Fix $i\notin S$. Let $M_m$ denote this reduced moment matrix. Its
Vandermonde integral is strictly positive for arbitrary positive
multiplicities, including odd $m_j$. Define $\widetilde K_{ii}$ by applying
its inverse to the local vector $\widetilde U_i$ and evaluating the
resulting polynomial at $p_i$. Introducing a single mark in this reduced
ensemble and taking absolute values gives
\[
 \frac{D_S}{D_{S\cup\{i\}}}
   =\frac{a_S}{a_{S\cup\{i\}}}\frac1{|\widetilde K_{ii}|}.
 \tag{1}
\]
Indeed the new mark produces the additional weights $x-p_i$ in all
blocks and $x-p_i$ once more in block $i$. Its marked-point factor
$a_{S\cup\{i\}}/a_S$ comes from its distances to the old fixed marks.
This proves (1) even when the reduced single-mark integral is negative.

There is a polynomial $B$ of degree at most $\sum_jm_j-1$ orthogonal
on block $j\ne i$ to all degrees $<m_j$ for $\sigma_j$, and on block $i$
to $(x-p_i)$ times degrees $<m_i-1$ for $\sigma_i$. Linear dimension
gives a nonzero solution. On each $I_j$ it must change sign at least
$m_j-\mathbf1_{j=i}$ times: if it had fewer sign changes,
multiplication by the product of those linear factors gives a strictly
signed integral against the corresponding positive weight, contradicting
orthogonality. Thus it has exactly that many distinct roots in each open
interval, exhausting its degree. It cannot vanish at $p_i$. Normalize it by
$B(p_i)=1$, and factor $B=B_i T/T(p_i)$, where $T$ is monic with all its
roots in the other blocks, and $B_i$ has the $m_i-1$ roots in $I_i$ and
$B_i(p_i)=1$. The moment matrix times the coefficients of $B$ equals
$\widetilde U_i\int B\,d\sigma_i$, by dividing $x^k-p_i^k$ by $x-p_i$.
The last integral is nonzero by invertibility of $M_m$ and $B(p_i)=1$,
and evaluation after inversion gives $1/\widetilde K_{ii}=\int B\,d\sigma_i$.

On $I_i$ the sign of $T(x)/T(p_i)$ is constant. The extremal identity is
\[
 \frac1{|\widetilde K_{ii}|}
  =\min_{\deg H\le m_i-1,\ H(p_i)=1}
       \int H(x)^2 \left|\frac{T(x)}{T(p_i)}\right|\,d\sigma_i(x).
 \tag{2}
\]
Indeed $H-B_i$ is a multiple of $x-p_i$ of quotient degree $<m_i-1$.
Orthogonality makes the squared-norm cross term vanish. Taking $H=1$
in the same orthogonality identity gives
$\int B_i^2|T/T(p_i)|\,d\sigma_i=|\int B\,d\sigma_i|$.

Let $u_{ij}$ and $v_{ij}$ be respectively the minimum and maximum of
$|x-y|/|p_i-y|$ on $I_i\times I_j$ for $j\ne i$. They are strictly
positive and finite. The weight involving $T$ in (2) lies between
$\prod_{j\ne i}u_{ij}^{m_j}$ and $\prod_{j\ne i}v_{ij}^{m_j}$.
For the single original measure let
\[
 L_k=\min_{\deg H\le k,\ H(-1)=1}\int_0^1 H(t)^2\,d\nu(t),\qquad
 b=2\log(3+\sqrt8).
\]
The Chebyshev extremal property, with $t\mapsto 2t-1$, gives
$\|H\|_{[0,1]}\ge 1/|T_k(-3)|$. The normalized Chebyshev polynomial itself
gives $L_k\le G/T_k(3)^2$. Markov's inequality gives
$\|H'\|_{[0,1]}\le2k^2\|H\|_{[0,1]}$. On an interval of length
$1/(4(k+1)^2)$ abutting a point of maximum magnitude, $|H|$ is at least
half its maximum. The density of $\nu$ is at least $(1-t)/8$. Such an
interval has mass at least its squared length divided by sixteen.
Consequently $L_k\ge 2^{-10}(k+1)^{-4}/T_k(3)^2$. Using
$2T_k(3)=(3+\sqrt8)^k+(3+\sqrt8)^{-k}$ gives
$\log L_k=-bk+O(\log(k+2))$.

Combining (1), (2) and the affine map back to $[0,1]$ yields
\[
 -bn_i+\sum_{j\ne i}n_j\log u_{ij}-O(\log(N+2))
 \ \le\ \log\frac{D_S}{D_{S\cup\{i\}}}
 \ \le\ -bn_i+\sum_{j\ne i}n_j\log v_{ij}+O(\log(N+2)).
 \tag{3}
\]
The fixed constants are uniform over subsets and depend on the chosen
supports and $r$.

## Exponentially separated distances

**Theorem 2 (proved here).** For every fixed $r\ge1$ and $\varepsilon>0$
there are integers $L\ge2$ and $C>3$ such that, with
\[
 c_i=C^{i-1},\quad I_i=[c_i,3c_i],\quad p_i=-c_i,\quad
 n_i=\tau_i n,\quad \tau_i=L^{i-1},
\]
the primitive degree-$r$ polynomials of Theorem 1 satisfy, for each
$1\le k\le r$ and all sufficiently large positive even $n$,
\[
 (b-\varepsilon)\tau_kn
 \le -\log\delta_k\le (b+\varepsilon)\tau_kn.
 \tag{4}
\]
One may take $L$ arbitrarily large after imposing a lower bound depending
on $\varepsilon$. Thus every root approaches $G$, and the rates can
differ by arbitrarily large factors.

**Proof.** In (3), uniformly over $j>i$ one has
$(1-3/C)/(1+1/C)\le u_{ij}\le v_{ij}\le1$. For $j<i$ one has
$(1-3/C)/(1+3/C)\le u_{ij}\le v_{ij}\le3$.
Given $\eta>0$ choose $L$ with $\log(3)/(L-1)<\eta$.
Then choose $C$ so
$-\log((1-3/C)/(1+3/C))\sum_j\tau_j<\eta$.
For a single omitted $i$, (3) differs from $-bn_i$ by at most
$\eta n_i+O(\log(N+2))$, because $\sum_{j<i}\tau_j\le\tau_i/(L-1)$.
Telescoping over $i\in J$ proves the analogous estimate for
$\log\det R[J,J]$ with $\sum_{i\in J}n_i$ in place of $n_i$.

Take $0<\eta<b$. The $k$th elementary symmetric function $e_k$ of the
positive eigenvalues of $R$ is the sum of its principal minors of size
$k$. Since $\sum_{i=1}^k n_i$ is minimal among all such index sets, these
estimates give
$\log e_k=-b\sum_{i=1}^k n_i+O_k(\log(N+2))+E_k$,
where $|E_k|\le\eta\sum_{i=1}^k n_i$ (an additive $\log\binom rk$ is
absorbed). Also $\prod_{i=1}^k\delta_i\le e_k\le\binom rk
\prod_{i=1}^k\delta_i$. Subtract the two successive log-product estimates.
The error is at most $\eta(1+2/(L-1))n_k+O_r(\log(N+2))$.
Take $\eta$ sufficiently small and then $n$ sufficiently large to obtain
(4). $\square$

## Primitive arithmetic

Write $P=qD/\operatorname{lc}(D)$ with $q>0$ the least common denominator
of the monic polynomial. Then $P$ is primitive with positive leading
coefficient and
\[
 P(G)=q\prod_{i=1}^r\delta_i>0,\qquad
 q\le\|P\|_1\le q\prod_i(1+|G-\delta_i|)=O_r(q)
 \tag{5}
\]
for all sufficiently large $n$ in Theorem 2. For any fixed positive
integer $d$, the exact-degree-$d$ exclusion criterion DET-0001 for this
family is equivalent to the existence of a subsequence with
\[
 q^d\prod_{i=1}^r\delta_i\longrightarrow0 .
 \tag{6}
\]
The equivalence compares the score in that sufficient criterion to (6).
Algebraic degree $d$ would make (6) impossible by the nonzero
integer resultant and the uniformly bounded polynomial degree $r$.

For $r\ge2$, integrality and squarefreeness give
\[
 1\le |\operatorname{disc}(P)|=
 q^{2r-2}\prod_{i<j}|\delta_i-\delta_j|^2,\qquad
 \log q\ \ge\frac1{r-1}\sum_{i=1}^{r-1}(r-i)(-\log\delta_i).
 \tag{7}
\]
The last inequality uses $\delta_i-\delta_j<\delta_i$.
With (4), increasing $L$ makes the lower bound in (7) arbitrarily
small relative to $\sum_i(-\log\delta_i)$, because it omits the fastest
distance $\delta_r$. This demonstrates why (7) alone does not decide (6)
for this choice of block sizes. It provides no upper bound on $q$.

An unconditional general upper bound is $\log q=O_{r,C}(N^2)$ in this
integer geometry. In fact the entries of $M(j)$ at $j=0,\ldots,r$ become
integers on multiplication by the square of
$\operatorname{lcm}(1,\ldots,2(N+\max n_i)+1)$. This integer is $\exp(O(N))$
by the elementary Chebyshev bound for the lcm. The affine moment expansion
in the $U_k(j)$ bounds the absolute entries by $\exp(O_{r,C}(N))$.
The determinant expansion and interpolation at the fixed $r+1$ integers
now give an integer multiple of $D$ with all coefficients
$\exp(O_{r,C}(N^2))$. Removing its gcd gives the bound on $q$.
The product in (6) is only exponentially small in $N$, so a quadratic
height bound leaves (6) open. A Taylor-contact coefficient estimate from
a different construction would require a representation of these same
primitive polynomials at the asserted coefficient height and contact
orders. The endpoint determinant and bounds (1)–(7) make no such identification.
