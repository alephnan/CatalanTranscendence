# Dyadic facts used in the test

For clarity we give the local calculation from first principles.
It follows the Cauchy minor method of
[#163, (6)–(7)](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/dyadic.md)
and the complementary minor bounds in
[#165, (24)–(25)](https://github.com/alephnan/CatalanTranscendence/blob/d0dd6f497d508739e12088699e8448bc1471e63d/approaches/determinants/work/DET-proposal-alephnan-20261212-real-edge/application.md).
Use $\nu=\nu_2$ and $|z|_2=2^{-\nu(z)}$. Define
$$
 \eta=\frac12\sum_{\ell\ge0}\frac{1}{c_\ell(2\ell+1)^2}
       \quad\text{in }\mathbb Q_2,\qquad
 c_\ell=\binom{2\ell}\ell/4^\ell .
$$
The valuations $w_\ell=\nu(1/c_\ell)=2\ell-s_2(\ell)$,
where $s_2$ counts binary ones, follow from factorial
valuations. They increase strictly. In particular
$\nu(\eta)=-1$.

On the dyadic integer disk use
$$
 T(z)=\sum_{\ell\ge0}\frac1{c_\ell}
             \left(\frac1{2\ell+1}-\frac1{2\ell+1+2z}\right).
$$
It converges there as a power series with its derivatives
by geometric expansion. The $\ell$th term in
$(2z+1)T(z+1)-(2z+2)T(z)$ equals
$$
 (2z+2)\left(\frac1{c_\ell(2\ell+1+2z)}
    -\frac1{c_{\ell+1}(2\ell+3+2z)}\right).
$$
Telescoping gives [(2)](proof.md), and its cleared form
differentiated at $-1$ gives $T(-1)=1-T'(0)/2$.
Since $T'(0)=4\eta$, $T(0)=0$, the matrix (3) satisfies
$$
    H_{ij}(\eta)=2\sum_{\ell\ge0}
        \frac{1}{c_\ell(2i+2\ell+1)(2j+2\ell+1)} .
$$

Write $V(S)$ for the ordinary Vandermonde on a finite
increasing integer set, and $V_m=V(\{0,\ldots,m-1\})$.
For any minor with lists $I',J'$ of size $m$ we claim
$$
 \nu(\det H_{I',J'}(\eta))=
  m+\sum_{\ell<m} w_\ell+2m(m-1)+\nu(V(I')V(J')V_m^2).              \tag{18}
$$
Apply Cauchy–Binet to the truncated sum. Each term uses a
set $S$ of $m$ indices, has factor $2^m/\prod_{\ell\in S}c_\ell$
and two Cauchy determinants with odd denominators. The
numerators contribute the Vandermondes $V(I')V(J')V(S)^2$
and $2^{2m(m-1)}$ from doubling every difference. Since
$V(S)/V_m$ is the integer determinant of the evaluated
binomial polynomials of degrees below $m$, the initial
segment minimizes the Vandermonde cost. It alone minimizes
the $w_\ell$ cost. A unique minimum persists at every
sufficiently long truncation and therefore in the limit.
This proves (18), in particular $\Delta_n(\eta)\ne0$.

Let $a_k=[Y^k]\Delta_n(\eta+Y)$. Then
$$
 \begin{aligned}
 \nu(a_0)&=5n^2+O(n\log(n+2)),\\
 \nu(a_k)&\ge 5n^2-11nk+6k^2-O(n\log(n+2)),\\
 \nu(a_k)&\ge \nu(a_0)-11nk-O(k\log(n+2)).
 \end{aligned}                                                       \tag{19}
$$
Indeed $\nu(V_m)=\sum_{j<m}(j-s_2(j))=m^2/2+O(m\log(m+2))$.
All integer sets give at least this valuation. On the full
lists each residue class modulo $2^j$ has size $n/2^j+O(1)$,
so counting pairs shows the same asymptotic, summing through
$2^j\le 2n$. Thus (18) is at least $5m^2-O(n\log(n+2))$
and gives the first equality of (19). Removing $k$ rows
and $k$ columns costs at most $10nk+O(k\log(n+2))$ in (18).
The $w_\ell$ sum costs at most $2nk$, the quadratic term at
most $4nk$, and the four Vandermondes at most
$nk+O(k\log(n+2))$ each by the residue counts per removed label.

Expand $a_k$ into products of such $(n-k)$-minors and
$k$-minors of $[X]H$. The formulas in §3 of the main proof give
$[X]T_i=0$, $[X]T'_i=4/c_i$ at $i\ge0$ and
$[X]T_{-j}=-4j c_j$ at $j\ge1$. In a nonzero permutation
with $h$ off-diagonal entries each such entry uses a
negative label. Select the largest negative magnitude in
each. The selections are distinct since no negative label
is on both lists. Their valuation cost is at most
$nh-h^2+O(k\log(n+2))$ by summing twice the largest $h$
integers through $n/2$, including the logarithmic divisions
in the error. The $k-h$ distinct nonnegative diagonals
contribute at least $(k-h)^2-O(k\log(n+2))$. Since
$$
  -nh+h^2+(k-h)^2\ge -nk+k^2
$$
by $(n-2h)(k-h)\ge0$, combining the two estimates of
the complementary minor proves (19).
