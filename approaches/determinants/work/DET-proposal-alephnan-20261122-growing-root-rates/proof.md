# Growing Hankel matrices: sharp root rates and the primitive-height threshold

All logarithms are natural. For nonnegative integers $j$, set
$$
G=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2},\qquad
U_j(X)=(-1)^j\left(X-\sum_{k<j}\frac{(-1)^k}{(2k+1)^2}\right).
$$
Fix an integer $r\ge1$, distinct rational radii $1=a_1>\cdots>a_r>0$, and positive rational weights $w_i$. Let
$$
M_n(X)=\left[ U_{i+j}(X)\sum_{\ell=1}^r w_\ell a_\ell^{i+j}\right]_{i,j=0}^{n-1},
\qquad D_n(X)=\det M_n(X).
$$
Write $P_n$ for the primitive integer representative with positive leading coefficient $A_n$. The primitive normalization is performed on the whole determinant, not entrywise. For $a>0$ put $\rho(a)=1+2a+2\sqrt{a(1+a)}$. Write $B=\prod_{\ell=1}^r\rho(a_\ell)>1$. We write $f_n\asymp g_n$ for two-sided bounds $c\,g_n\le f_n\le C\,g_n$ with strictly positive constants independent of $n$; they may depend on the fixed radii and weights.

## Theorem

For every integer $n\ge r$, $D_n$ is a rational polynomial of degree exactly $r$, and $D_n(G)>0$. Its $r$ roots are real, below $G$, and, when ordered by increasing distance $\delta_{1,n}\le\cdots\le\delta_{r,n}$ from $G$, satisfy
$$
\delta_{\ell,n}\asymp \rho(a_\ell)^{-2n} \qquad(1\le\ell\le r).
$$
In particular they are distinct for all sufficiently large $n$. If $c_n=[X^r]D_n$, then $c_n>0$ and $\log c_n=-n^2\log4+O(n)$; also $\log D_n(G)=-n^2\log4+O(n)$. For every fixed integer $t\ge1$,
$$
|P_n(G)|\,\|P_n\|_1^{\,t-1}\asymp A_n^t B^{-2n}.
\tag{1}
$$
Consequently, along any sequence of indices tending to infinity, the score on the left tends to zero **if and only if** $A_n/B^{2n/t}\to0$ along that sequence. This is an exact criterion for the score, not a height estimate on $A_n$. The raw determinant values alone do not settle it.

### 1. Moment measure and finite-rank pencil

By [ENC-0001](../../../enclosures/README.md) with $y=x^2$,
$$U_j(G)=\int_0^1 y^j\,d\mu(y),\qquad d\mu(y)=\frac{-\log y}{4\sqrt{y}(1+y)}\,dy.$$
Let $\nu=\sum_\ell w_\ell (y\mapsto a_\ell y)_*\mu$. It is finite, supported on $[0,1]$, with density positive on $(0,1)$ because $a_1=1$. Thus $H=M_n(G)$ is the positive-definite Gram matrix of $1,y,\ldots,y^{n-1}$. Set $b_\ell=-a_\ell$, $v_n(b)=(1,b,\ldots,b^{n-1})^\top$, and let $V$ have columns $\sqrt{w_\ell}\,v_n(b_\ell)$. The affine dependence of $U_j$ gives the exact identity
$$M_n(X)=H+(X-G)VV^\top.$$
By the determinant lemma,
$$D_n(X)=D_n(G)\det(I_r+(X-G)K),\qquad K=V^\top H^{-1}V.$$
For $n\ge r$, the first $r$ rows of $V$ have full rank by the Vandermonde determinant, so $K$ is positive definite. Writing its eigenvalues as $\lambda_{1,n}\ge\cdots\ge\lambda_{r,n}>0$ gives $\delta_{\ell,n}=1/\lambda_{\ell,n}$ and $c_n=D_n(G)\det K>0$. This proves the degree, sign and nonvanishing before any asymptotic estimate.

### 2. Exterior evaluation with a uniform multiplicative bound

For a point $b<0$ and a finite measure $\sigma$ on $[0,1]$, let
$$
E_m(\sigma,b)=\sup_{0\ne p\in\mathbb R[y],\,\deg p<m}
\frac{|p(b)|^2}{\int |p|^2d\sigma}.
$$
The evaluation functional has this squared norm. In monomial coordinates for $\nu$ it equals $v_m(b)^\top M_m(G)^{-1}v_m(b)$ by Cauchy–Schwarz in the Gram inner product.

For $\eta(dy)=dy/\sqrt{y(1-y)}$, we have
$$d\nu(y)\ \ge\ \frac{w_1}{8}\,(1-y)^2\,d\eta(y)\qquad (0<y<1).$$
Indeed $-\log y\ge1-y$, $1+y\le2$, and $(1-y)^{3/2}\le1-y$. Let $R=\rho(-b)>1$, so $|2b-1|=(R+R^{-1})/2$. Then
$$E_m(\nu,b)\asymp R^{2m}\qquad(m\ge1).\tag{2}$$
For the lower bound, use $p(y)=T_{m-1}(2y-1)$. The first-kind Chebyshev polynomial has absolute value at most one on $[0,1]$ after shifting, and has absolute value $(R^{m-1}+R^{-(m-1)})/2$ at $b$. For the upper bound, set $q(y)=(1-y)p(y)$, which has degree at most $m$, and use
$$\frac{|p(b)|^2}{\int |p|^2d\nu}\le \frac{8}{w_1(1-b)^2}\frac{|q(b)|^2}{\int |q|^2d\eta}.$$
The functions $T_j(2y-1)$ are orthogonal for $\eta$ with squared norms $\pi$ for $j=0$ and $\pi/2$ for $j\ge1$: this follows immediately from $2y-1=\cos\theta$. In an orthonormal basis the supremum on the right is the sum of the squared basis evaluations, bounded by $(2/\pi)\sum_{j=0}^m R^{2j}\le (2/\pi)R^{2m}/(1-R^{-2})$. The identities used here follow from $T_j(\cos\theta)=\cos(j\theta)$ and its polynomial extension (see [NIST DLMF 18.5.1](https://dlmf.nist.gov/18.5.E1)).

Equation (2) remains true for $d\sigma=q_0(y)^2d\nu(y)$ whenever $q_0$ is a fixed product of factors $y-b_i$, because $q_0^2$ is bounded above and away from zero throughout $[0,1]$. Constants may change; the exterior rate does not.

### 3. Extract every eigenvalue, not just their product

For a subset $I=\{i_1,\ldots,i_j\}$ of the exterior nodes, the principal minor $\det K_{I,I}$ is the Gram determinant of the weighted evaluation functionals at those nodes on the degree-$<n$ polynomial space. A Gram–Schmidt factor is the squared norm of the current evaluation restricted to the common kernel of the preceding evaluations: the kernel is the orthogonal complement of their representing vectors. At step $s$ that kernel consists exactly of
$$
p(y)=q_s(y)h(y),\quad q_s(y)=\prod_{u<s}(y-b_{i_u}),\quad \deg h<n-s+1.
$$
Consequently the factor is $w_{i_s}q_s(b_{i_s})^2 E_{n-s+1}(q_s^2\nu,b_{i_s})$. Every prefactor is strictly positive, and $n-s+1\ge1$. Equation (2) gives
$$\det K_{I,I}\asymp \prod_{i\in I}\rho(a_i)^{2n}.$$
Now the $j$th elementary symmetric function of the eigenvalues equals the sum of these order-$j$ principal minors. The sum is positive term by term and has at most $\binom rj$ terms. Since $\rho$ is strictly increasing, the term from the $j$ largest radii gives a lower bound of the same order as the upper bound from all terms. On the eigenvalue side that same symmetric function lies between $\prod_{\ell\le j}\lambda_{\ell,n}$ and $\binom rj\prod_{\ell\le j}\lambda_{\ell,n}$. Thus $\prod_{\ell\le j}\lambda_{\ell,n}\asymp\prod_{\ell\le j}\rho(a_\ell)^{2n}$. Dividing the two-sided bounds at consecutive $j$ proves the individual rates and eventual simplicity. Merely estimating $K$ entrywise would not justify this division: near-parallel evaluation vectors could in principle make a principal minor exponentially smaller.

### 4. Raw determinant scale and primitive resultant scale

Let $h_j$ be the least squared $L^2(\nu)$ norm of a monic degree-$j$ polynomial. The minimizer is obtained by subtracting its projection onto lower degrees. Gram–Schmidt applied to monomials therefore gives $D_n(G)=\prod_{j=0}^{n-1}h_j$. We have $h_j\asymp16^{-j}$:
- For $j\ge1$, shifted $T_j(2y-1)$ has leading coefficient $2^{2j-1}$ (by the recurrence $T_{j+1}=2xT_j-T_{j-1}$). Its monic normalization has sup norm $2^{1-2j}$, so its squared $\nu$ norm is at most $4\nu([0,1])16^{-j}$.
- For a monic $p$ of degree $j$, $(y-1)p$ is monic of degree $j+1$. The measure lower bound in Step 2 shows $\int p^2d\nu\ge(w_1/8)\int [(y-1)p]^2d\eta$. The latter $\eta$-norm is minimized by the monic shifted $T_{j+1}$, by orthogonality. Its square is $2\pi\,16^{-(j+1)}$. This lower bound also holds for $j=0$, for which the upper bound follows from finiteness.
Hence $\log D_n(G)=-n(n-1)\log4+O(n)$, giving the stated $-n^2\log4+O(n)$ rate. Also $\log c_n=\log D_n(G)+\log\det K=-n^2\log4+O(n)$.

The monic version $P_n/A_n$ tends coefficientwise to $(X-G)^r$ by the root estimates. Its coefficient length tends to $(1+G)^r$; for bounds it is always at least one and is uniformly bounded above. At $G$,
$$P_n(G)/A_n=\prod_{\ell=1}^r\delta_{\ell,n}\asymp B^{-2n}.$$
These facts imply (1). If $G$ were algebraic of exact degree $t$, with primitive minimal polynomial $Q$ of positive leading coefficient $a$ and conjugates $G=G_1,G_2,\ldots,G_t$, then
$$
\frac{\left|\operatorname{Res}(Q,P_n)\right|}{A_n^t\prod_{\ell}\delta_{\ell,n}}
\ \longrightarrow\ a^r\prod_{j=2}^t |G_j-G|^r>0.
$$
This uses the resultant product formula, separability over $\mathbb Q$, and coefficientwise convergence at each fixed conjugate, including complex ones. The resultant is a nonzero integer at every $n\ge r$: if $P_n$ vanished at some conjugate then $Q$ would divide $P_n$ and it would also vanish at $G$, contrary to positivity. Thus the scale in (1) describes the actual hypothetical conjugate cost up to constants, not just the upper bound from [DET-0001](../../README.md). A decay of this scale along a subsequence would exclude exact degree $t$. A bounded scale not tending to zero might still merit a direct resultant comparison; no converse about excluding degree $t$ via other arguments is asserted.

## Quadratic specialization and the remaining arithmetic

For $(a_1,a_2)=(1,1/4)$ and $w_1=w_2=1$, the matrix entries are $(1+4^{-i-j})U_{i+j}(X)$. Its gaps are of orders $(3+2\sqrt2)^{-2n}$ and $((3+\sqrt5)/2)^{-2n}$. For exact degree two the score tends to zero along an index sequence if and only if
$$
A_n=o\left(\left[(3+2\sqrt2)\frac{3+\sqrt5}{2}\right]^n\right).
$$
The linear growth boundary for $\log A_n$ is approximately $2.725170824\,n$. There is a lower bound on $A_n$ independent of the algebraic status of $G$: for all sufficiently large $n$, the discriminant of $P_n$ is a positive integer, so $A_n^2(\delta_{2,n}-\delta_{1,n})^2\ge1$. This forces $A_n\gg((3+\sqrt5)/2)^{2n}$, with log rate at least $1.924847300\,n$. That is below the upper boundary required for decay and does not rule out a successful subsequence.

The rational multiplier taking $D_n$ to $P_n$ is exactly $q_n/g_n$, where $q_n$ is the least common denominator of the coefficients of $D_n$ and $g_n$ is the positive gcd of the coefficients of $q_nD_n$. This multiplier equals $A_n/c_n$. Because $A_n\ge1$, any sequence achieving decay must have $\log(q_n/g_n)=n^2\log4+O(n)$, with the more precise score condition on $A_n$ above. A lower bound on $q_n$ alone is not an obstruction: the ratio still depends on $g_n$. The least-common-denominator convention implies $\gcd(q_n,g_n)=1$, so content at other primes can offset growth in the real size of $q_n/g_n$ without canceling the same prime factors. Equivalently, if $d_0,\ldots,d_r$ are the raw rational coefficients and $v_p(0)=+\infty$, then
$$v_p(A_n)=v_p(d_r)-\min_{0\le j\le r}v_p(d_j).$$
In particular an identical raw pole order in the leading and minimal-valuation coefficients contributes **nothing** to $v_p(A_n)$. A future prime-block approach must measure this difference or otherwise control primitive content; large raw denominator bounds alone are insufficient.

The exact finite certificate finds a score above $2.33\cdot10^{2220}$ at $n=24$ for the quadratic specialization, despite the smaller gap being below $3.39\cdot10^{-36}$. For the 11 sampled sizes, 42 prime/index pairs in $(2n,4n-5]$ give raw poles, but only 3 of those primes divide the corresponding primitive leading coefficient. Neither the finite output nor the analytic theorem proves that $A_n$ exceeds the boundary on all large indices or rules out a sparse successful subsequence. The arithmetic nature of $G$ remains open here.

## A large-prime degree-drop test for the quadratic family

For this section only, use the two radii $1,1/4$ with unit weights. Let $p$ be an odd prime with $2n<p\le4n-5$. Write
$$h=(p+1)/2,\qquad s=h-n+1,\qquad m=n-s.$$
Here $2\le s\le n-1$, so $m\ge1$. The smaller polynomial $D_s$ is coefficientwise $p$-integral. We have the identity in $\mathbb F_p[X]$
$$
p^{2m}D_n(X)\ \equiv\ (-1)^{m(m-1)/2}(5/4)^m D_s(X).\tag{3}
$$
The left side is reduced only after noting that its coefficients are $p$-integral. In particular, if $D_s$ is nonzero modulo $p$, the raw common denominator has valuation $2m$, yet
$$p\mid A_n\quad\Longleftrightarrow\quad\deg(D_s\bmod p)<2.$$
If $D_s\bmod p$ is identically zero, (3) gives no divisibility decision for $A_n$.

To prove (3), the only odd multiple of $p$ among denominator bases through index $2n-3$ in the recurrence for $U_{2n-2}$ is $p$ itself: all bases are at most $4n-5<2p$. It first appears in $U_h$, and $p^2 U_j(X)$ reduces to $(-1)^{j-h}$ for $h\le j\le2n-2$. For $j<h$, $U_j$ is $p$-integral. Multiply the last $m$ rows of $M_n$ by $p^2$ before reducing. No pole occurs in the first $s$ rows, since $i+j\le s+n-2=h-1$ there. The bottom-left block is zero, and the top-left block is $M_s$. In the bottom-right block the anti-diagonal corresponds to $i+j=s+n-1=h$ and all entries with $i+j<h$ vanish. Each anti-diagonal entry is $1+4^{-h}=5/4$ modulo $p$, by $4^h=2^{p+1}\equiv4$. This is a unit because $p\ge7$. Reversing the bottom-right columns now gives a triangular matrix, proving (3). If its right side is not identically zero, the minimum raw valuation is exactly $-2m$. The coefficient at degree two has this same valuation precisely when $[X^2]D_s$ is nonzero modulo $p$, proving the test for $A_n$.

As an unconditional subcase, if $p=2n+1$ is prime and $n\ge3$, then $s=2$ and $[X^2]D_2=9/16$ is a unit at $p$. The value $9/16$ follows by taking the determinant of the coefficient of $X$ in $M_2$, namely $2(17/16)-(5/4)^2$. Thus the raw denominator contains $p^{2(n-2)}$, but $p$ **never** divides $A_n$ on this subcase. In the full prime window the degree-drop test is a way to separate genuine leading-height factors from mere poles. It does not control the total height or the size of $A_n$ outside this prime window.
