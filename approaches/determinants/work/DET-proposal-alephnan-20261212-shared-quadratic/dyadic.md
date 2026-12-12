# The evaluation at two and the other dyadic cost

Use $I,J,n,a,\eta$ and $\Delta_n$ from the [main note](proof.md).
All valuations are at two and $\nu(2)=1$. Write
$V(E)=\prod_{i<j,\ i,j\in E}(j-i)$ for distinct integer labels,
$K_m=\{0,\ldots,m-1\}$ and $V_m=V(K_m)$.

## 1. Every minor at the dyadic period

For any equally sized subsets $I',J'$ of the two node lists,
$m=|I'|=|J'|$, the determinant evaluated at $\eta$ is nonzero.
Its valuation is exactly
$$
 m+\sum_{k=0}^{m-1}(2k-s_2(k)) + 2m(m-1)
             +\nu V(I')+\nu V(J')+2\nu V_m .                         \tag{6}
$$
Indeed, truncate (5) to a common finite range in $k$.
The Cauchy–Binet expansion is a sum over $m$-element sets $K$
in this range. Its summands are
$$
 2^m\prod_{k\in K}c_k^{-1}
 \det\left(\frac{1}{2i+2k+1}\right)_{i\in I',\,k\in K}
 \det\left(\frac{1}{2j+2k+1}\right)_{j\in J',\,k\in K}.
$$
All Cauchy denominators are odd, including at negative nodes.
The first Cauchy determinant has valuation
$m(m-1)+\nu V(I')+\nu V(K)$, and similarly for the second.
For any distinct integer labels $E$ of cardinality $m$,
$V(E)/V_m$ is an integer. Evaluate the binomial polynomials
$\binom{x}{j}$, $0\le j<m$, at those labels and take the
determinant. Their leading coefficients give the ratio and
negative integral inputs also give integers.

The function $2k-s_2(k)$ increases strictly, since its consecutive
difference is $1+\nu(k+1)$. Thus the unique term of least valuation
is indexed by $K_m$, proving (6) for every sufficiently long
truncation. The formula persists in the limit by convergence
of all entries and the fixed nonzero reduction of that term
after scaling. The empty determinant has value one.

We have $\nu V_m=\binom m2-\sum_{k<m}s_2(k)$ by factorial
valuations. For the complete lists $I,J$,
$\nu V(I),\nu V(J)=\binom n2+O(n\log(n+2))$.
For example, count equal residues modulo $2^\ell$. A union
of at most two intervals has $n/2^\ell+O(1)$ elements per
residue, so the number of pairs is $n^2/2^{\ell+1}+O(n)$
until $2^\ell$ exceeds the diameter, and zero thereafter.
We conclude that
$$
 \nu(\Delta_n(\eta))=5n^2+O(n\log(n+2)),\qquad
 \nu\det H_{I',J'}(\eta)\ge5m^2-O(n\log(n+2)).                     \tag{7}
$$

## 2. The full polynomial

Use the minimum valuation of the coefficients for polynomials,
with the zero polynomial assigned $+\infty$. In (3) one obtains
$$
 [X]T_{-k}=-4k c_k\quad(k\ge1),\qquad
 [X]T_i=0,\quad [X]T'_i=4/c_i\quad(i\ge0)
$$
by induction. Put $L=[X]H(X)$. In $H(\eta)+(X-\eta)L$,
every nonzero entry of $L$ has one of two forms.

* At a common nonnegative node $i=j$ it has valuation
  at least $2i-O(\log(n+2))$.
* Off the diagonal it involves one or two negative labels $-k$.
  Its valuation is at least $-2\sum k-O(\log(n+2))$, summing
  the positive magnitudes of those labels. Here we used
  $\nu(j-i)=O(\log(n+2))$.

Expand the determinant by complementary minors, leaving a minor
of order $m$ at $\eta$. In each permutation term of the remaining
minor of $L$ let $r$ be the number of diagonal entries.
The diagonal valuations sum to at least $r^2-O(n\log(n+2))$.
All off-diagonal terms together use distinct negative nodes,
as the two lists of these nodes are disjoint. They number at most
$2a$, and cost at most
$2\sum_{k=1}^{2a} k+O(n\log(n+2))=n^2/4+O(n\log(n+2))$.
Also $m+r\ge n-2a=n/2$. Since $\nu(\eta)=-1$ by the first
term of its series, returning from $X-\eta$ to $X$ costs at most
$n$ further powers of two. By (7) every contribution has
valuation at least
$$
   5m^2+r^2-n^2/4-O(n\log(n+2))
   \ \ge\ -n^2/24-O(n\log(n+2)),
$$
where $5m^2+r^2\ge(5/6)(m+r)^2$.
This proves the needed upper bound on $\nu(d_n)$ by primitivity.
