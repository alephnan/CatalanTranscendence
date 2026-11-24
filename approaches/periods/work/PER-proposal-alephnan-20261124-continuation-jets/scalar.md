# An upper limit on analytic gain for Taylor order below the degree

For $0\le M\le n$, consider a scalar polynomial $q(y)=\sum_{l=0}^n a_l y^l$ with $q(0)=1$ and $(1+y)^M\mid q$. Such a polynomial belongs to every simultaneous matching system in this package as $P(y,X)=q(y)$. Its higher $X$-derivatives vanish identically. The following optimization bounds the decay obtainable by a homogeneous argument using only the degree, coefficient size and Taylor zero.

**Proposition.** The minimum coefficient Euclidean norm among these polynomials over $\mathbb C$ is
$$
 \min\|(a_0,\ldots,a_n)\|_2
   ={\sqrt{(n-M)!(n+M)!}\over n!},                                      \tag{9}
$$
and there is a rational minimizer. For fixed $0<\lambda\le1$, $M=\lfloor\lambda n\rfloor$, the logarithm of the minimum is $nI(\lambda)+O(\log(n+2))$ with
$$
 I(\lambda)=\tfrac12\big[(1-\lambda)\log(1-\lambda)
                     +(1+\lambda)\log(1+\lambda)\big]\le \lambda^2\log2 .
$$
The same exponential rate is optimal for a scalar polynomial with the maximum coefficient norm, since the two norms differ by at most $\sqrt{n+1}$.

**Proof.** Put $c_l=(-1)^l a_l$. Vanishing to order $M$ is equivalent to $\sum_{l=0}^n c_l h(l)=0$ for every polynomial $h$ of degree $<M$, by taking $h(l)=\binom lj$. In the Euclidean space with coordinates indexed by $0,\ldots,n$, let $V$ be the span of these row vectors and $e_0$ the first coordinate vector. If $\Pi$ denotes orthogonal projection onto $V^\perp$, the minimum norm with $\langle c,e_0\rangle=1$ and $c\in V^\perp$ is $1/\|\Pi e_0\|$. Projection of this rational point onto this rational subspace has rational coordinates. The minimum is reached by $\Pi e_0/\|\Pi e_0\|^2$.

For $j=0,\ldots,M-1$ define
$$
 F_j(x)=\binom xj\binom{x-n-1}j,\qquad g_j(x)=\Delta^j F_j(x),
 \qquad (\Delta h)(x)=h(x+1)-h(x).
$$
Use the polynomial convention for generalized binomials. The degree of $g_j$ is $j$, its leading coefficient is $(2j)!/(j!)^3$, and $g_j(0)=(-1)^j\binom nj$. The polynomial $F_j$ vanishes on $0,\ldots,j-1$ and $n+1,\ldots,n+j$. Expanding $\Delta^j$ and shifting the index thus gives
$$
 \sum_{x=0}^n h(x)g_j(x)=(-1)^j\sum_{x=j}^n F_j(x)\nabla^j h(x),
 \qquad (\nabla h)(x)=h(x)-h(x-1).
$$
This proves orthogonality to all lower-degree rows. In the case $h=g_j$ the difference on the right is $\binom{2j}{j}$. The identity
$\sum_{x=j}^n\binom xj\binom{n+j-x}j=\binom{n+j+1}{2j+1}$ follows by choosing the middle member of a $(2j+1)$-element subset. Therefore
$$
 \|g_j\|_2^2=\binom{2j}j\binom{n+j+1}{2j+1},\qquad
 {|g_j(0)|^2\over\|g_j\|_2^2}
 ={(2j+1)(n!)^2\over(n-j)!(n+j+1)!}=Q_j-Q_{j+1},
 \quad Q_j={(n!)^2\over(n-j)!(n+j)!}.
$$
Summing this orthogonal expansion shows $\|\Pi e_0\|^2=1-\sum_{j<M}(Q_j-Q_{j+1})=Q_M$, proving (9), including $M=0,n$. Stirling's estimate yields $I$. Integration of $I'(\lambda)=\tfrac12\log((1+\lambda)/(1-\lambda))$ gives
$$
 I(\lambda)=\sum_{v\ge1}{\lambda^{2v}\over2v(2v-1)}
 \le\lambda^2 I(1)=\lambda^2\log2 .
$$
The endpoint $\lambda=1$ follows by continuity.

**What this bounds.** Suppose a homogeneous analytic estimate valid for rational coefficient polynomials satisfying the matching equations gives $|P(0,G)|\le \|P\|_\infty\exp(-Ln+o(n))$ uniformly in those polynomials, with the coefficient in the $o(n)$ independent of the polynomial. Applying it to the rational minimizers shows $L\le I(\lambda)$. Clearing denominators gives the same conclusion for homogeneous estimates valid at all integral heights, because both sides scale equally. This includes the usual maximum-principle estimates based solely on the Taylor zero and uniform coefficient bound. It does not impose an upper bound on cancellation in a specially selected sequence of integral forms of restricted height.

At the quadratic terminal multiplicity $k=\lfloor s/2\rfloor$ the arithmetic term alone in the [confluent sufficient height test](confluent.md) requires $2h>\lambda^2$ whenever $0<\lambda\le1$ and $s\ge2$. An analytic domain giving the best homogeneous estimate permitted by (9) would still leave a gap there. The question of a squarefree nonconstant endpoint at infinitely many indices is open.
