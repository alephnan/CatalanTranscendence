# All roots are real and alternate around the real Catalan constant

For every $n\ge1$, $l\ge0$, the monic $Q_{n,l}$ of [the dyadic theorem](proof.md) has $n$ simple real roots. Write them as $\beta_1,\ldots,\beta_n$ in order of decreasing distance to $G=L(2,\chi_{-4})$. Then
$$
 |G-\beta_1|>\cdots>|G-\beta_n|>0,\qquad
 \operatorname{sgn}(G-\beta_j)=(-1)^{j-1}.                             \tag{1}
$$
Thus every rational irreducible factor is totally real. The dyadic statement (10) in the companion proof applies to every dyadic conjugate of every one of these real algebraic numbers.

## A strictly sign-regular real matrix

Set $t=n-1+l$, $p_0(x)=1$, $p_j(x)=\sqrt2\,T_j(2x-1)$ for $j\ge1$, and let $U$ change the monomials to these polynomials. As in [the height estimate](height.md), $UCU^{\mathsf T}=I$ and
$$
 Q(G+u)=\det(uI+H),\quad H=U(A+4GC)U^{\mathsf T}/4.
$$
We prove every $j$-minor of $H$, with its rows and columns in increasing order, has sign $\epsilon_j=(-1)^{j(j-1)/2}$. This includes nonprincipal minors.

Expand $1/(1-xy)=\sum_{r\ge0}(xy)^r$ in the positive bimoment integral. Up to a constant positive scalar in $H$ this factors it as an infinite matrix product $VW$, where
$$
 V_{i,r}=\int_0^1\frac{x^{t+r}p_i(x)}{\sqrt{1-x}}dx,\qquad
 W_{r,k}=\int_0^1 y^{t+r-1/2}p_k(1/y)\,dy .
$$
Finite truncations converge entrywise. Indeed $p_i$ is bounded on $[0,1]$ and $y^t p_k(1/y)$ is a polynomial bounded there since $t\ge k$. The absolute majorant is a constant times the original finite mass $\int dx\,dy/[\sqrt{1-x}\sqrt y(1-xy)]$.

**Left factor.** Every finite submatrix of $V$ with increasing indices is strictly totally positive. Put $x=\cos^2\theta$ for $0\le\theta\le\pi/2$ and $s=t+r+1/2$. Apart from positive row constants, the entries become $J_i(s)=\int_0^{\pi/2}\cos^{2s}(\theta)\cos(2i\theta)\,d\theta$. For $i\ge1$ the difference $J_{i-1}-J_i$ is the integral of $2\cos^{2s}\theta\sin\theta\sin((2i-1)\theta)$. Integration by parts shows it equals $(2i-1)(J_{i-1}+J_i)/(2s+1)$. Thus, removing the positive column factor $J_0(s)$, the left matrix has entries
$$ K_i(s)=\prod_{a=0}^{i-1}\frac{s-a}{s+a+1}. $$
Every factor is positive in the range used here. For $j$ consecutive rows $i_0,\ldots,i_0+j-1$, divide each column by $K_{i_0}(s)$ and multiply it by $\prod_{a=i_0}^{i_0+j-2}(s+a+1)$. The resulting row $h$ is an evaluation of the polynomial
$$
 g_h(s)=\prod_{a=i_0}^{i_0+h-1}(s-a)
          \prod_{a=i_0+h}^{i_0+j-2}(s+a+1),\quad 0\le h<j .
$$
It has degree $j-1$, so its evaluation determinant is a constant times the Vandermonde in the column points. At the points $s_k=i_0+k$, $0\le k<j$, the matrix is upper triangular with positive diagonal. Hence the constant is positive. Every consecutive-row minor on increasing columns is strictly positive at the actual points. Apply the consecutive-minor criterion to any finite initial row block and ordered selection of columns, proving total positivity, including for arbitrary row selections. [Fekete's criterion, Theorem 2.2](https://www.mi.uni-koeln.de/~xfang/TPNotes.pdf)

**Right factor.** For $0<y<1$, write $u(y)=\operatorname{arcosh}(2/y-1)>0$. Apart from positive column factors, $p_k(1/y)=\cosh(k u(y))$. The evaluation kernel $\cosh(ku)$ is strictly totally positive on increasing distinct $k\ge0$ and $u>0$. Expanding in powers $k^{2d}u^{2d}/(2d)!$ and using finite Cauchy–Binet proves this. Generalized Vandermonde determinants on ordered positive inputs and increasing integer powers are positive, and remain nonnegative if the first input is zero. Indeed the determinant on positive inputs never vanishes by Descartes' rule of signs applied to a nontrivial linear combination of the powers. Its sign is positive by taking all inputs close to 1 in increasing order, where the leading Taylor determinant is a positive Vandermonde in the powers times a positive Vandermonde in the offsets. The first $j$ powers $d=0,\ldots,j-1$ always give a strictly positive determinant, including $k=0$. The limits of the finite sums retain that term. For increasing points $y$, the arguments $u(y)$ decrease, introducing the sign $\epsilon_j$. By the integral determinant identity (expand and permute the integration variables), a $j$-minor of $W$ on increasing rows $r$ and columns $k$ is the integral on $0<y_1<\cdots<y_j<1$ of the product of the two evaluation determinants for $y^r$ and $p_k(1/y)$ against $\prod y_h^{t-1/2}dy_h$. Their signs are respectively $+$ and $\epsilon_j$ everywhere in that open region. The integrals converge since $t\ge k$. Every such minor consequently has strict sign $\epsilon_j$.

Cauchy–Binet for $VW$ now shows every $j$-minor of $H$ has strict sign $\epsilon_j$. At each finite cutoff at least $j$ the terms have this same sign and include the nonzero term $r=0,\ldots,j-1$. Entrywise convergence preserves the strict inequality.

## Real eigenvalues and the coefficient norm

The $j$th compound of $H$ is the matrix of its $j$-minors. Multiplication by $\epsilon_j$ makes it strictly entrywise positive. The Perron–Frobenius theorem therefore gives a simple eigenvalue of strictly greatest absolute value for this compound, of sign $\epsilon_j$ before multiplication. Its eigenvalues are products of $j$ different eigenvalues of $H$ counted with algebraic multiplicity, by triangularization over $\mathbb C$. Order the latter $\lambda_1,\ldots,\lambda_n$ by decreasing absolute value. A tie at positions $j,j+1$ would give two products of maximal modulus for the $j$th compound, contradicting the strict and simple Perron root (even if the products coincide). The determinant is nonzero, so each leading product $\prod_{a=1}^j\lambda_a$ is real and nonzero with sign $\epsilon_j$. Dividing consecutive products gives $\operatorname{sgn}\lambda_j=(-1)^{j-1}$. As $\beta_j=G-\lambda_j$, this proves (1).

Put $Q(G+u)=\sum_{j=0}^n e_j u^{n-j}$, where $e_0=1$. Each $e_j$ is the sum of principal $j$-minors and has strict sign $\epsilon_j$. For any $y>0$ this gives the degree-independent bounds
$$
 |Q(G+iy)|\ \le\ \sum_{j=0}^n |e_j|y^{n-j}\ \le\ \sqrt2\,|Q(G+iy)|. \tag{2}
$$
In fact after multiplication by $i^{-n}$, all the even-indexed terms of $Q(G+iy)$ are positive reals and the odd-indexed terms have negative imaginary part. The classical coefficient length of $Q$ is therefore at most $(1+G)^n\sqrt2|Q(G+i)|$ by translating and expanding. Conversely $|Q(G+i)|\le\|Q\|_1\max(1,|G+i|)^n$. Thus a single complex evaluation determines the $n^2$-scale growth of the coefficient length.

## A necessary root approximation for a quadratic signed resultant

Suppose the quadratic hypothesis gives $G$ a fixed conjugate $\alpha\ne G$. This conjugate is real. If along a sequence $n\to\infty$, with any shifts $l_n$, the primitive polynomial $P=h_nQ_{n,l_n}$ satisfies $\log|P(G)P(\alpha)|\le o(n^2)$, then a root $\beta_n$ on the same side of $G$ as $\alpha$ satisfies
$$
 \limsup_{n\to\infty}n^{-1}\log|\alpha-\beta_n|\le-0.14              \tag{3}
$$
along that sequence. Such decay of the signed product is necessary to use it to contradict the fixed quadratic resultant lower bound $e^{-O(n)}$. Nonvanishing at $G$ ensures nonvanishing at its hypothetical conjugate.

Indeed for every real $z\ne\alpha$, $(1+|z|)/|\alpha-z|\le1+(1+|\alpha|)/|\alpha-z|$. For roots on the side of $G$ opposite to $\alpha$ the latter expression is bounded by the fixed $C=1+(1+|\alpha|)/|\alpha-G|$. By (1) there are at most $\lceil n/2\rceil$ roots on the same side. Let $\Delta_n$ be their minimum distance from $\alpha$ for $n\ge2$. Since $\|P\|_1\le h_n\prod(1+|\beta_j|)$, we have
$$
 \frac{\|P\|_1}{|P(\alpha)|}
 \le C^n\left(1+\frac{1+|\alpha|}{\Delta_n}\right)^{\lceil n/2\rceil}.
$$
The companion all-shift lower bound gives $\log(|P(G)|\,\|P\|_1)\ge(0.07-o(1))n^2$. Dividing by the hypothesized signed product and taking logarithms proves (3). These approximating roots would be totally real, with all their dyadic conjugates obeying the bounds in (10) of the dyadic theorem. Establishing or excluding (3) for a hypothetical trace $G+\alpha\in\mathbb Q$ remains open. [All-shift primitive score theorem](https://github.com/alephnan/CatalanTranscendence/blob/6270860219c5c5685d1f038c2f8951c5aeed5e78/approaches/determinants/work/DET-proposal-alephnan-20261124-design-optimization/real.md)

## Exact signed growth for large shifts

For **every** integer sequence $l=l_n$ with $l/n\to\infty$,
$$
 \frac{\log h_n}{nl},\quad\frac{\log\|P_{n,l}\|_1}{nl},\quad
 \frac{\log|P_{n,l}(G)|}{nl}\ \longrightarrow\ 4.                     \tag{4}
$$
If in addition $l/n^2\to\infty$, then for every fixed $\alpha\in\mathbb C$ different from $G$,
$$
 \max_{j\le n}|G-\beta_j|\longrightarrow0,\quad
 \log|P_{n,l}(\alpha)|=\log h_n+n\log|\alpha-G|+o(n),\quad
 \frac{\log|P_{n,l}(G)P_{n,l}(\alpha)|}{nl}\longrightarrow8.          \tag{5}
$$
This rules out the actual signed quadratic resultant estimate throughout the superquadratic shift regime, for every possible fixed conjugate $\alpha$.

**Primitive coefficients.** Fix $0<\epsilon<1$. For all sufficiently large $n$, each prime $\epsilon l<p\le2l-2$ satisfies $p>2n$ and $l/p<1/\epsilon$. Every column is active in the companion prime calculation since even the smallest column index $b+l=l$ has $2l-1\ge p$. Its local theorem is uniform for bounded $l/p$, apart from finitely many primes depending on that bound. Explicitly the positive rational sums $S_J$ in its (5) take only finitely many values when $l/p<1/\epsilon$ and $n/p\to0$, so all have unit reduction at these sufficiently large primes. The local exponent is exactly $v_p(h_n)=2n$ throughout the indicated band. The prime number theorem gives $\liminf\log h_n/(nl)\ge4-2\epsilon$. The same note's uniform upper bound is $\|P\|_1\le n!(12D)^n$ with $D=2\cdot4^{2n}\operatorname{lcm}(1,\ldots,2l+4n+1)^2$. By the prime number theorem and $n=o(l)$ it gives $\limsup\log\|P\|_1/(nl)\le4$. Since $h_n\le\|P\|_1$, taking $\epsilon\downarrow0$ proves the first two limits. [Companion local proof, equations (5)–(6) and uniform coefficient upper bound](https://github.com/alephnan/CatalanTranscendence/blob/6270860219c5c5685d1f038c2f8951c5aeed5e78/approaches/determinants/work/DET-proposal-alephnan-20261124-design-optimization/arithmetic.md)

**Value at $G$.** In the positive double Vandermonde integral for $R_{n,l}=|Q_{n,l}(G)|$, the shift multiplies the zero-shift integrand by $\prod (x_i y_i)^l\le1$. Hence $R_{n,l}\le R_{n,0}\le\|Q_{n,0}\|_1=\exp(O(n^2))$ by [the zero-shift bound](height.md). For the other direction, fix $0<\delta<1/2$ and restrict all $2n$ variables to $[1-\delta,1-\delta/2]$, where the shift factor is at least $(1-\delta)^{2nl}$. The restricted zero-shift integral, including normalization, is at least $\exp(-O_\delta(n^2))$. Indeed apply Jensen to its logarithm under independent uniform variables on this fixed interval. Each pairwise logarithmic distance has a finite expectation depending only on the interval. The term $(n-1)\sum\log x_i$ is bounded below by $n(n-1)\log(1-\delta)$, the reciprocal Cauchy factors are at least one, and the volume, endpoint weights, factorials and $|\det(4C)|$ cost at most $O_\delta(n^2)$ in logarithm. It follows that $\liminf\log R_{n,l}/(nl)\ge2\log(1-\delta)$. Taking $\delta\downarrow0$ proves $\log R_{n,l}=o(nl)$, and $P(G)=h_nQ(G)$ gives the final limit in (4). [Companion positive integral, equation (1)](https://github.com/alephnan/CatalanTranscendence/blob/6270860219c5c5685d1f038c2f8951c5aeed5e78/approaches/determinants/work/DET-proposal-alephnan-20261124-design-optimization/real.md)

**Uniform collapse of the roots.** With $t=n-1+l\ge4n$, the elementary Chebyshev maximum in [the height estimate](height.md) gives
$$
 y^t|p_k(1/y)|\le \sqrt2\,y^{t/2}\exp\big((t/2)f(2k/t)\big)
                \le \sqrt2\,y^{t/2}\exp(4n^2/t).
$$
Here $f(u)=(1-u)\log(1-u)+(1+u)\log(1+u)$ satisfies $f(u)\le2u^2$ on $[0,1/2]$ by its second derivative. Also $|p_i(x)|\le\sqrt2$. Expanding the Cauchy kernel as in the proof of (1) bounds every entry of $H$ in absolute value by
$$
 \frac{e^{4n^2/t}}4 \sum_{r\ge0}
  \frac{1}{t/2+r+1/2}\int_0^1\frac{x^{t+r}}{\sqrt{1-x}}dx
 \ \le\ \frac{4e^{4n^2/t}}{\sqrt t}.
$$
For the last inequality, $x^a\le e^{-a(1-x)}$ gives an integral bound $\sqrt{\pi/a}$ for $a>0$, and $\sum_{r\ge0}(t+r)^{-3/2}\le t^{-3/2}+2t^{-1/2}$. Every eigenvalue has absolute value at most the largest absolute row sum. Consequently the maximum root distance from $G$ is bounded by $4ne^{4n^2/t}/\sqrt t$, which tends to zero if $l/n^2\to\infty$. The factors $|\alpha-\beta_j|$ then equal $|\alpha-G|(1+o(1))$ uniformly in $j$. Taking the logarithm of their product and applying (4) gives (5). For intermediate shifts $l/n\to\infty$ with $l/n^2$ bounded, the coefficient and value limits (4) still hold, while this argument leaves the other signed factor unresolved.
