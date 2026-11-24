# The same algebraic root approaches both periods

For every $n\ge1$ and shift $l\ge0$, choose the zero $\beta_{n,l}$ of $Q_{n,l}$ closest to $G$. It exists, is unique, is totally real, and has degree at most $n$ by [the sign-regular root theorem](real-roots.md). For every shift sequence,
$$
 \limsup_{n\to\infty}\frac1n\log|G-\beta_{n,l_n}|
 \le -\gamma,\qquad
 \gamma=8\log2-\frac92\log3>0.60142.                                 \tag{1}
$$
At the same time **every** embedding $\sigma:\mathbb Q(\beta_{n,l})\hookrightarrow\overline{\mathbb Q}_2$ satisfies
$$
 v_2(\sigma(\beta_{n,l})-\eta)\ge2(n-1+l)-s(n-1+l)-1.
$$
Indeed the conjugates are also roots of $Q_{n,l}$, so this follows from [the dyadic annulus](proof.md). Together these bounds give an explicit family of totally real algebraic approximants simultaneously at the specified real embedding and all dyadic embeddings. The degrees may grow.

## A monic real determinant upper bound

Write $N=n-1$ and restore the columns of the real mixed moment block to increasing order. Its entries are the integrals of $x^{N+l+i}y^{l+j}$ against the fixed positive measure $\mu$ of total mass $4G$ in [the primitive height proof](height.md). For a row polynomial $p_i$ monic of degree $i$ and a column polynomial $q_j$ monic of degree $j$, the two triangular basis changes preserve the determinant. Each entry after transformation has absolute value at most
$$ 4G\,\|x^N p_i(x)\|_{\infty,[0,1]}\,\|q_j(y)\|_{\infty,[0,1]}. $$
Here $0\le x^ly^l\le1$ uniformly in $l$. For $j\ge1$ use the monic Chebyshev polynomial $q_j(y)=2^{1-2j}T_j(2y-1)$ and set $q_0=1$.

Choose $p_i$ to minimize $\|x^N p_i\|_2$ for Lebesgue measure on $[0,1]$. Its squared norm is explicitly
$$ \int_0^1 x^{2N}p_i(x)^2\,dx
   =\frac1{(2N+2i+1)\binom{2N+2i}{i}^2}. $$
For a direct proof, the Rodrigues polynomial
$$
 \frac{x^{-2N}}{i!}\frac{d^i}{dx^i}\big[x^{2N+i}(x-1)^i\big]
$$
has degree $i$ and leading coefficient $\binom{2N+2i}{i}$. Integration by parts $i$ times proves that it is orthogonal to $1,x,\ldots,x^{i-1}$ for the weight $x^{2N}$. Divide by its leading coefficient to get $p_i$. Pair it with $x^i$ and evaluate the resulting beta integral $\int_0^1x^{2N+i}(1-x)^i dx$ to get the squared norm above.

For a polynomial $q$ of degree at most $m$, $\|q\|_\infty\le(m+1)\|q\|_2$ on $[0,1]$. Expand in the orthonormal shifted Legendre polynomials and apply Cauchy–Schwarz: the squared evaluation norm is bounded by $\sum_{k=0}^m(2k+1)=(m+1)^2$ since $|P_k(u)|\le1$ on $[-1,1]$. Applying this to $x^Np_i$ gives the uniform product bound
$$
 |Q_{n,l}(G)|\le\frac{n!(4G)^n}{|\det(4C)|}
   \prod_{i=0}^N\frac{N+i+1}{\sqrt{2N+2i+1}\binom{2N+2i}{i}}
   \prod_{j=1}^N 2^{1-2j}.                                            \tag{2}
$$
The denominator $|\det(4C)|=4^n2^{-N(2n-1)}$ accounts for the monic normalization, and column reversal changes only the sign.

Uniform Stirling estimates, or the factorial formula with $O(\log(n+1))$ remainder in each factor, give
$$
 \lim_{n\to\infty}\frac1{n^2}\sum_{i=0}^N\log\binom{2N+2i}{i}
 =\int_0^1\big((2+2u)\log(2+2u)-u\log u-(2+u)\log(2+u)\big)du
 =\frac92\log(4/3).
$$
The other factors in (2) contribute $\log 2$ on this scale. Thus $\limsup n^{-2}\log|Q_{n,l_n}(G)|\le-\gamma$, uniformly over shifts. Since the polynomial is monic, the smallest distance of its roots from $G$ is at most $|Q_{n,l}(G)|^{1/n}$. This proves (1). The lower bound for the **primitive** quadratic coefficient score and the upper bound here for the **monic** real value are compatible. [Primitive score at every shift](https://github.com/alephnan/CatalanTranscendence/blob/6270860219c5c5685d1f038c2f8951c5aeed5e78/approaches/determinants/work/DET-proposal-alephnan-20261124-design-optimization/real.md)

## Primitive irreducible polynomials with small joint values

Put $K=11/3+2\log2$ and $\theta_0=(8\log2+\gamma-14/3)/K>0.29$. For every $0\le\theta<\theta_0$, there is a $c>0$ such that, at every sufficiently large zero-shift index $n$, a primitive positive-leading irreducible factor $F_n\in\mathbb Z[X]$ of $P_{n,0}$ satisfies
$$
 \frac{1}{\deg F_n}
 \log\!\left(|F_n(G)|\,|F_n(\eta)|_2\,\mathcal M(F_n)^\theta\right)\le -cn.
$$
Here $\mathcal M(F)=|\operatorname{lc}(F)|\prod_{F(z)=0}\max(1,|z|)$ is the multiplicative Mahler measure. Infinitely many distinct totally real irreducible polynomials occur. This assertion allows unbounded degrees and measures the product of the two special values.

Indeed $\mathcal M$ is multiplicative and $\mathcal M(P)\le\|P\|_1$, by averaging $\log|P|$ over the unit circle. Equations (1)–(2), [the height bounds](height.md) and [the exact dyadic valuation](proof.md) imply
$$
 \limsup\frac1{n^2}
 \log\big(|P_{n,0}(G)|\,|P_{n,0}(\eta)|_2\,\mathcal M(P_{n,0})^\theta\big)
 \le14/3-\gamma-8\log2+\theta K<0.
$$
Primitivity lets us factor $P_{n,0}$ as an exact product of positive-leading primitive irreducibles. Each special value is nonzero. The logarithms add over these factors and the degrees sum to $n$, so some factor satisfies the claim. Any fixed factor with nonzero special values has a fixed logarithm divided by its degree, proving infinitely many different factors occur. The factor selected by this argument need not contain the closest real root from (1).
