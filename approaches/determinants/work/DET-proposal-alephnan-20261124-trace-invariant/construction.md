# A positive pencil for a rational quadratic trace

Fix $r\in\mathbb Q$, $Y=G^2-rG$, $c=r-2G$ and $e=1$ if $c<0$, $e=0$ if $c>0$. The established irrationality of $G$ implies $c\ne0$. Define the measure on $0<x<1$ by $d\mu=(-\log x)\,dx/(1+x^2)$ of mass $G$. If $h\in\mathbb Q[y]$, $h(-1)=1$, set
$$
 s_j=\int_0^1\frac{1-h(x^2)^j}{1+x^2}(-\log x)\,dx,\quad E_j=G-s_j,\quad v_j=s_j^2-rs_j .
$$
The quotient in the integrand is a polynomial in $x^2$ with rational coefficients. The integral of $x^{2k}(-\log x)$ is $(2k+1)^{-2}$, so $s_j\in\mathbb Q$, including $s_0=0$. We have
$$
 v_j-Y=cE_j+E_j^2,\qquad E_j=\int h(x^2)^j\,d\mu .
$$
For any nonconstant $h$ taking values in $[-b,0]$ on $[0,1]$, let $\sigma$ be the image of $\mu$ under $h(x^2)$, and $\sigma_\times$ the image of $\sigma\otimes\sigma$ under multiplication. The sequence $v_{m+e}-Y$ consists of moments of the **positive** measure
$$
 d\nu(t)=c\,t^e\,d\sigma(t)+t^e\,d\sigma_\times(t).
 \tag{1}
$$
The first term is supported on the nonpositive axis, the second on the nonnegative axis. If $c<0$, the one-step index shift corrects the first sign and preserves the second. If $c>0$, both terms already have positive sign. The squared integral of every nonzero real polynomial is strictly positive because the support contains an interval.

A comparison pencil uses $h(y)=-y$ and the subsequence $v_{2m+e}-Y$, called **folded** below. Squaring the coordinate in (1) maps its support onto $[0,1]$. Its $s_j$ are the ordinary alternating prefixes $\sum_{a<j}(-1)^a/(2a+1)^2$. The **compressed** pencil uses $h(y)=(y^2-y)/2$ and consecutive $v_{m+e}-Y$. Its support is $I=[-1/8,1/64]$. In either case denote the rational sequence by $w_m=v_{2m+e}$ or $v_{m+e}$ respectively.

For $n\ge1$ and $0\le i,j<n$ put
$$
 D_n(Z)=\det(w_{i+j}-Z),\qquad H=(w_{i+j}-Y),\qquad \mathbf1=(1,\dots,1)^{\mathsf T}.
$$
The matrix $H$ is positive definite, hence invertible. The matrix determinant lemma gives
$$
 D_n(Z)=\det H\,\left(1-(Z-Y)\mathbf1^{\mathsf T}H^{-1}\mathbf1\right).
$$
Thus $D_n$ has rational coefficients and degree exactly one. Its root $y_n=B_n/A_n$ is rational in lowest terms with $A_n>0$. Cauchy–Schwarz in the $H$ inner product gives
$$
 y_n-Y=\lambda_n=\frac{1}{\mathbf1^{\mathsf T}H^{-1}\mathbf1}
 =\min_{\deg P<n,\ P(1)=1}\int P(t)^2\,d\nu(t)>0 .
 \tag{2}
$$
For the folded case, use the image measure after squaring. The primitive positive-leading polynomial is $P_n(Z)=A_n Z-B_n$ and $|P_n(Y)|=A_n\lambda_n$. If $Y$ were rational with denominator $q$, then this nonzero number would be at least $1/q$. Consequently any subsequence with $A_n\lambda_n\to0$ excludes this rational trace for a quadratic $G$. Quantification over all $r$ would exclude exact degree two. The construction by itself does not establish this estimate.

## Why the compressed family has an exterior evaluation

For any integer $d\ge2$ among degree-at-most-$d$ real polynomials satisfying $h(-1)=1$ and $h([0,1])\subset[-b,0]$, the smallest possible $b$ equals
$$
 b_d=\frac{2}{T_d(3)-1},\qquad h_d(y)=\frac{T_d(1-2y)-1}{T_d(3)-1}.
$$
Here $T_d(\cos\theta)=\cos(d\theta)$. After mapping $[0,1]$ to $[-1,1]$, the polynomial $1+2h/b$ is bounded by 1 there and takes value $1+2/b$ at the exterior point 3. Its magnitude there is bounded by $T_d(3)$. Indeed if it were larger, scale it to equal $T_d$ at 3 with strictly smaller norm than 1. The difference has a zero between each consecutive pair of Chebyshev extrema and an extra zero at 3, impossible in degree $d$. The displayed $h_d$ attains equality and takes every value in $[-b_d,0]$. In particular $h_2=(y^2-y)/2$.

For a filter whose image is the whole $[-b,0]$ with $b<1$, the support is exactly $I=[-b,b^2]$. Map this interval to $[-1,1]$ by an increasing affine change. The image of 1 is $z_b=2/b-1$, with exterior factor $\rho(b)=z_b+\sqrt{z_b^2-1}$. At optimum
$$
 \log\rho(b_d)=\operatorname{arcosh}(T_d(3)-2)<d\,\operatorname{arcosh}(3),\qquad
 \lim_{d\to\infty}d^{-1}\log\rho(b_d)=\operatorname{arcosh}(3).
$$
For $d=2$ we get $\rho=15+4\sqrt{14}$. In fact a gap cannot improve this optimum within the full class of **contractive** nonpositive filters. Write $h([0,1])=[-b,-a]$, $0\le a<b<1$. The affine map $t\mapsto(t+a)/(1+a)$ fixes the evaluation point 1. It takes the two support intervals to
$$
 E=[-\ell,0]\ \cup\ [a,\ell^2+a(1+\ell)^2],\qquad \ell=(b-a)/(1+a).
$$
Indeed the untransformed second interval is $[a^2,b^2]$. Applying the proved one-interval filter inequality to $(h+a)/(1+a)$ gives $\ell\ge b_d$. The set $E$ is contained in $[-\ell,1]$ and has length $L\ge\ell+\ell^2$.

For any polynomial $P$ of degree at most $m$,
$$
 |P(1)|\le \|P\|_E\, T_m\!\left(\frac{2(1+\ell)}{L}-1\right)
 \le \|P\|_E\,T_m(2/b_d-1).
$$
To prove the first inequality for $m>0$, take the ordered $m+1$ Chebyshev extremal nodes $x_j$ of $[-\ell,-\ell+L]$ and transport them by cumulative length to nodes $z_j\in E$. A gap only shifts nodes to the right and increases pairwise distances: $z_i\ge x_i$ and $z_j-z_i\ge x_j-x_i$ for $j>i$. At a plateau of the length function choose the left endpoint of the gap. Each absolute Lagrange coefficient at 1 for the $z_j$ is bounded by its counterpart for the $x_j$, since $0\le1-z_i\le1-x_i$. The latter absolute coefficients sum to the displayed Chebyshev value by interpolation of its alternating extremal signs. The $m=0$ case is immediate. The second inequality uses $L\ge\ell(1+\ell)$ and monotonicity of $T_m$ on $[1,\infty)$. Thus the exterior norm factor is maximized by $h_d$ even when competing filters give two disconnected intervals. This argument imposes $\|h\|_{[0,1]}<1$. It makes no claim for signed measures or noncontractive filters.

## Sharp real scales

First consider the interval-filling case, where $|I|=b+b^2$. Every interval in $I$ of sufficiently small length $\delta$ has $\nu$-mass at least $C_{r,h}\delta^5$. To see this, in the $y=x^2$ variable the original density is $(-\log y)/(4\sqrt y(1+y))\ge(1-y)/8$. Traversing between two specified levels in the image of the polynomial $h$ produces a source subinterval of length at least their separation divided by $\sup |h'|$ that stays between the levels (use the last lower-level hit before a first upper-level hit, or reverse the path). Thus an interval of length $\delta$ on the first axis has $\sigma$-mass $\gg\delta^2$. For an interval about $w$ in $[0,b^2]$, constrain both magnitudes to a subinterval of length $C_b\delta$ next to $\sqrt w$ inside $[0,b]$ such that their product stays inside the interval. For example take $w$ to be its midpoint and use $|ab-a'b'|\le b(|a-a'|+|b-b'|)$. This gives product mass $\gg\delta^4$. Using a middle subinterval on one side of zero absorbs the possible weight $|t|$ in (1) at cost $\gg\delta$. All constants are fixed as $n$ varies. For two disjoint intervals the identical local mass proof applies on each component; use Markov's inequality separately on whichever component contains the larger norm. The exterior norm comparison for gapped filters therefore also bounds their exponential root rate.

By Markov's inequality a polynomial of degree $j$ on $I$ retains half its supremum over some subinterval of length $\gg_I(j+1)^{-2}$. Its squared integral is therefore bounded below by a constant times $(j+1)^{-10}$ times the squared supremum and above by the mass times that supremum squared. The minimum supremum norm subject to $P(1)=1$ is $1/T_{n-1}(z_b)$ by the alternation argument above. Consequently
$$
 \lim_{n\to\infty}\lambda_n^{1/n}=\rho(b)^{-2}.
$$
For the compressed pencil this is $(15+4\sqrt{14})^{-2}$. In particular $\limsup A_n^{1/n}<\rho^2$ on a subsequence would give the desired contradiction there. The boundary case needs subexponential factors. Similarly the minimum monic norm in degree $j\ge1$ is $2(|I|/4)^j$ in supremum norm. The Gram determinant is the product of the squared monic orthogonal norms through degree $n-1$ by Gram–Schmidt. Hence $\lim n^{-2}\log D_n(Y)=\log(|I|/4)$, equal to $\log(9/256)$ for $d=2$. [Markov inequality on the real interval, (1)](https://wayback.cecm.sfu.ca/~pborwein/PAPERS/P27.pdf)

For the folded family the one-tail contribution has density $|c| a_e(t)$ with $a_e(t)=t^{e/2-3/4}(-\log t)/(16(1+\sqrt t))$. The product contribution is the multiplicative convolution of $a_e$ with itself. The first density is bounded below by $|c|(1-t)/32$ and its ratio to $1-t$ tends to $|c|/32$ at 1. The convolution is $O((1-t)^3)$ there: both factors are $O(1-u)$ at $u=1$, with convolution integral $\int_t^1 a_e(u)a_e(t/u)\,du/u$. Near zero the same integral is $O(t^{e/2-3/4}(1+|\log t|^3))$, by inserting the explicit density. Hence $w(t)/(1-t)\ll_r t^{-7/8}$ for the combined density. Its raw determinant has limit $-\log4$ by the same supremum argument (the lower bound by $(1-t)$ already suffices).

For weight $1-t$ on $[0,1]$ the endpoint minimum (2) is $2/(n^2(n+1)^2)$. The shifted Jacobi polynomials $P_j^{(1,0)}(2t-1)$ have norm squared $1/(2(j+1))$ and endpoint $j+1$, so the reciprocal minimum is $\sum_{j<n}2(j+1)^3$. For the matching upper bound with $w$, take the Jacobi minimizer in dimension $n-\ell$ multiplied by $t^\ell$, $\ell=\lfloor\sqrt n\rfloor$. Near 1 the density ratio is at most $|c|/32+\eta$ for any fixed $\eta>0$ after restricting the neighborhood; on its complement $t^{2\ell}w(t)/(1-t)$ tends uniformly to zero. The lower bound follows from $w\ge |c|(1-t)/32$. Therefore
$$
 \lim_{n\to\infty} n^4\lambda_n=\frac{|r-2G|}{16}.
$$
In this pencil $A_n=o(n^4)$ on a subsequence is precisely the small-primitive-value condition. The [arithmetic proof](arithmetic.md) rules this out on a density-one set. [Jacobi normalization, DLMF Table 18.3.1](https://dlmf.nist.gov/18.3) · [Jacobi endpoint from DLMF 18.5.7](https://dlmf.nist.gov/18.5.E7)

## Unfolded ordinary prefixes

For $h(y)=-y$, keeping consecutive indices $w_m=v_{m+e}$ in (1) gives support $[-1,1]$ and the coefficient point is its right endpoint. Here $\lambda_n\asymp_r n^{-8}$ and $n^{-2}\log D_n(Y)\to-\log2$. The determinant assertion follows by the interval proof above with $b=1$. To see the sharper gap, write $a(t)=(-\log t)/(4\sqrt t(1+t))$ for the density of the unsigned one-tail coordinate $x^2$. The positive half of (1) has density $t^e\int_t^1 a(u)a(t/u)\,du/u$. On $[1/2,1]$ this is comparable to $(1-t)^3$ because $a(u)\asymp1-u$ there. On the rest of the positive interval the convolution is $O(t^{-1/2}(1+|\log t|^3))$. The negative half carries the reflected single density multiplied by $|c||t|^e$. Hence multiplying the entire weight by $t^2$ bounds it above by $C_r(1-t)^3$ on $[-1,1]$.

For the lower bound restrict the minimum integral to $[1/2,1]$, with weight at least a constant times $(1-t)^3$. For the upper bound use $t$ times the endpoint Jacobi minimizer of dimension $n-1$ on $[-1,1]$ with weight $(1-t)^3$. On either fixed interval the endpoint minimum of that cubic Jacobi weight has order $n^{-8}$: the endpoint values grow like $j^3$ and the squared norms like $j^{-1}$, so the squared evaluation kernel grows like $\sum_{j<n}(j+1)^7$. This yields the stated comparability using the same Jacobi formulas. The [unfolded prime window](arithmetic.md) shows why this polynomial improvement still leaves typical primitive forms large.
