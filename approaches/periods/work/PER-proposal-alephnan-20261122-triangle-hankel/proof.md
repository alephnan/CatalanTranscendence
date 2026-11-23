# Prime denominators in a Hankel determinant of Catalan triangle periods

Put $\Delta=\{x,y\ge0:x+y\le1\}$, $S=2xy$, $R=x^2+y^2$ and $t=S^2$.
Let $\mu$ be the image in the $t$ coordinate of $dx\,dy/(1-R)$ on $\Delta$.
Its support is $[0,1/4]$. Let $\nu$ be the arcsine probability measure
$dt/(\pi\sqrt{t(1-t)})$ on $[0,1]$. All logarithms are natural.

## Statement

Define the rational linear forms $L_m(X)=a_m+b_mX$ in §1, with
$L_m(G)=\int t^m\,d\mu$ and $b_m=\int t^m\,d\nu$. For integers $n\ge1$,
$h,k\ge0$, form
$$
D_{n,h,k}(X)=\det\left[\sum_{\ell=0}^k(-1)^\ell
 \binom{k}{\ell}L_{i+j+h+\ell}(X)\right]_{0\le i,j<n}.
$$
The coefficients are rational. Write $M=D_{n,h,k}/[X^n]D_{n,h,k}$ for its
monic form and $P=A M$ for its primitive integer form with positive leading
coefficient $A=A_{n,h,k}$. Write $d=h+k$. The weight in both moment
matrices is $t^h(1-t)^k$.

**Theorem.**

1. $P$ has exact degree $n$ and $P(G)>0$ for every $n,h,k$. At every prime
   $p>\max(7,4(n+d))$ its primitive leading coefficient satisfies
   $$
   v_p(A)=\max\{0,\ 2n-1+d-\lceil p/4\rceil\}. \tag{1}
   $$
2. Take any sequences $h=h_n,k=k_n$ with $d=O(n)$, allowing either exponent
   to vary at every index. The prime band in (1) alone gives
   $\liminf n^{-2}\log A\ge2$. For every **fixed** positive integer $s$,
   $$
   \liminf_{n\to\infty}\frac{\log(P(G)\|P\|_1^{s-1})}{n^2}
   \ \ge\ 2s-\big(1+\limsup_{n\to\infty}h/n\big)\log4. \tag{2}
   $$
3. In this range, if $k=o(n)$ the following sharper identity holds, whether
   or not $h/n$ tends to a limit.
   $$
   \frac{\log(P(G)\|P\|_1^{s-1})}{n^2}
   =s\,\frac{\log A}{n^2}-(1+h/n)\log4+o(1). \tag{3}
   $$

Here $s$ is the algebraic degree one wants to exclude. For example,
$h=k=0$ gives $\log M(G)/n^2\to-\log4$, while
$\liminf \log P(G)/n^2\ge2-\log4>0$. For $s=2$, (2) obstructs a
vanishing coefficient-norm score whenever $\limsup h/n<4/\log4-1$ and
$k=O(n)$. The strict inequality matters at the boundary. No hypothesis on
the arithmetic degree of $G$ is used.

## 1. A rational recurrence with a detectable first pole

In polar coordinates the radial integral gives
$$
\mu([0,1/4])=\frac12\int_0^{\pi/2}
 \log\left(\frac{1+\sin2\theta}{\sin2\theta}\right)d\theta.
$$
Use $1+\sin2\theta=(\cos\theta+\sin\theta)^2$ and
$\cos\theta+\sin\theta=\sqrt2\cos(\theta-\pi/4)$. Symmetry transforms the
last expression into $2\int_0^{\pi/4}\log\cos u\,du-
\int_0^{\pi/2}\log\cos u\,du=\int_0^{\pi/4}\log\cot u\,du$.
Putting $v=\tan u$ gives $\int_0^1(-\log v)/(1+v^2)\,dv=G$ by the
finite geometric remainder. This also verifies integrability at the two
vertices where $1-R$ vanishes. [ENC-0001](../../../enclosures/README.md)

Start with $a_0=0$, $b_0=1$. For $m\ge1$ put
$$
 L_m(X)=\frac{2m-1}{2m}L_{m-1}(X)-q_m,\qquad
 q_m=\frac{2^{2m-2}((2m-2)!)^2(6m-1)}{(4m-3)!\,4m(4m-1)}. \tag{4}
$$
In particular $b_m=4^{-m}\binom{2m}{m}$, the $m$th moment of $\nu$ by
the beta integral. The first two forms are $L_1=X/2-5/12$ and
$L_2=3X/8-569/1680$. They reproduce the two published simple-pole examples
after the indicated powers of $2$ in $S$ are removed. [Eskandari, Murty
and Nemoto, arXiv:2510.20648v3, Theorem 1.1.1 and its examples](https://arxiv.org/abs/2510.20648v3)

For the recurrence write $D=x^2-y^2$ and let $\mathcal L=-y\partial_x+x\partial_y$.
Then $\mathcal L(S)=2D$, $\mathcal L(D)=-2S$ and
$$
 \mathcal L(DS^{2m-1})=2(2m-1)R^2S^{2m-2}-4mS^{2m}.
$$
The vector field generating $\mathcal L$ is divergence-free and tangent
to circles. Integrate after division by $1-R$. The flux vanishes on
the axes. On $x+y=1$, $D=2x-1$, $1-R=S$ and the normal flux factor with
arc length is $(2x-1)\,dx$. Excising radius-$\epsilon$ neighborhoods of
the two vertices adds $O(\epsilon)$ to the flux since $1-R\ge S$ and
$m\ge1$. Put $j=2m-2$ and $K_j=2^j(j!)^2/(2j+1)!$. The boundary
integral is
$$
 \int_0^1(2x-1)^2(2x(1-x))^j\,dx=\frac{K_j}{2j+3}.
$$
Also $R^2/(1-R)=1/(1-R)-(1+R)$ and direct integration of monomials on
the simplex gives
$$
 \int_\Delta(1+R)S^j\,dx\,dy
 =K_j\left(\frac1{2(j+1)}+\frac1{2(2j+3)}\right).
$$
Combining these terms gives (4), proving $L_m(G)=\int t^m\,d\mu$ for
all $m$. The published theorem applies since $S^{2m}$ is unchanged by
$(x,y)\mapsto(-y,x)$ and its pole order is one.

## 2. Exact determinants for the coefficient of $X$

Write $H_r(\lambda)=\det[\int t^{i+j}\,d\lambda]_{0\le i,j<r}$ for a
measure $\lambda$ and $H_0=1$. Set
$B_r(h,k)=H_r(t^h(1-t)^k\nu)$, $u=h+1/2$, $v=k+1/2$ and $w=u+v$.
Write $(z)_j=\prod_{\ell=0}^{j-1}(z+\ell)$ with empty product one.
The beta integral gives the weighted moments $b_*(u)_j/(w)_j$,
where $b_*=(1/2)_h(1/2)_k/(h+k)!$. An elementary evaluation gives
$$
 B_r(h,k)=b_*^r\prod_{j=0}^{r-1}
 \frac{j!(u)_j(v)_j}{(w)_{r+j-1}}\quad (r\ge1),\qquad
 \frac{B_r(h,k+1)}{B_r(h,k)}
 =\frac{(k+1/2)_r}{(r+d)_r}. \tag{5}
$$

Indeed, take $b_*(u)_i/(w)_{i+r-1}$ out of row $i$. What remains in
column $j$ is the degree-at-most-$r-1$ polynomial
$f_j(i)=(u+i)_j(w+i+j)_{r-1-j}$. The evaluation determinant equals a
Vandermonde times the determinant of the coefficient matrix. Replacing
the evaluation points $i$ by $-u-i$ changes its sign by
$(-1)^{r(r-1)/2}$. The new matrix is lower triangular with diagonal
$(-1)^i i!(v)_{r-1-i}$. Combining the factors proves the product.
Dividing consecutive products proves the ratio, also at $h=k=0$.

Both measures are positive on every open interval inside their support.
Thus both weighted Gram matrices are positive definite. In particular
$[X^n]D_{n,h,k}=B_n(h,k)>0$ and $D_{n,h,k}(G)>0$.
For any $p>\max(7,4(n+d))$ every $B_r(h,k)$ for $0\le r\le n$ is a
$p$-adic unit by (5). The odd factors in the half-integer products are
less than $2(n+d)+1$ and the integer products have no larger factors.
We use $v_p(p)=1$ and $v_p(0)=+\infty$.

## 3. Which primes survive primitive normalization

Fix a prime from (1) and put $m_p=\lceil p/4\rceil$. For
$m\le 2n-2+d$ the factors $2m$, $2m-1$ in the recurrence at $m\ge1$
are $p$-units. In (4), $4m-1<2p$ and $2m-2<p$. The denominator of
$q_m$ therefore has valuation at most one. If $4m-1=p$ then
$(4m-3)!$ is still a unit. Before $m=m_p$ all coefficients are integral
at $p$. If $m_p$ is reached, $q_{m_p}$ has a simple pole. For
$p\equiv1\bmod4$ it comes from $(4m_p-3)!=p!$, and $6m_p-1=(3p+7)/2$.
For $p\equiv3\bmod4$ it comes from $4m_p-1=p$, and $6m_p-1=(3p+1)/2$.
This proves $v_p(a_{m_p})=-1$ and $v_p(a_m)\ge-1$ throughout the
required range. Every $b_m$ is integral at every odd prime.

In the weighted rational moments the **first** pole occurs at index
$j_*=m_p-d$, if this index is reached. Its coefficient from the final
shift $a_{m_p}$ is $(-1)^k$. All earlier shifts there are integral.
Let $s_p=\max(0,2n-1-j_*)$. If $s_p=0$, the whole pencil is integral
at $p$ and its leading coefficient is a unit.

Otherwise $j_*>n$ by the prime bound. Multiply the last $s_p$ rows
of the pencil by $p$ and reduce modulo $p$. The bottom left block of
width $r=n-s_p$ vanishes. The bottom right block is constant in $X$.
Its entries vanish below index sum $j_*$, and its anti-diagonal at
index sum $j_*$ is the same nonzero residue in each position. Reversing
its columns gives a triangular matrix with nonzero diagonal over $\mathbb F_p$. The
top left block has leading determinant coefficient $B_r(h,k)$, a unit.
Consequently $p^{s_p}D_{n,h,k}$ is $p$-integral and its reduction is a
nonzero polynomial of degree exactly $r$. The smallest coefficient
valuation of $D_{n,h,k}$ is exactly $-s_p$.

Dividing by the unit $B_n(h,k)$ preserves this minimum. For a **monic**
rational polynomial the least common denominator of its coefficients
is precisely the leading coefficient of its primitive integer multiple.
Any common factor of the cleared coefficients could be removed from
that denominator. This proves (1).

For $d=O(n)$, sum the logarithms of the positive prime powers in (1).
Writing $\vartheta(x)=\sum_{p\le x}\log p$ gives, for $n\ge3$,
$$
 \sum_{p>4(n+d)} v_p(A)\log p
 =\sum_{j=n+d+1}^{2n-2+d}\big[\vartheta(4j)-\vartheta(4(n+d))\big]
 =2n^2+o(n^2). \tag{6}
$$
Indeed $\vartheta(x)=x+o(x)$ uniformly at these arguments since they lie
between $4n$ and a fixed multiple of $n$. The main sum is
$4\sum_{j=1}^{n-2}j=2(n-2)(n-1)$. Other primes can increase $\log A$.
[Tao, prime number theorem, Theorem 6 and the deduction for prime weights](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/)

## 4. Size at $G$ before clearing denominators

Let $\tilde\mu$ be the distribution of $z=4t$ under $\mu$, with total
mass $G$. Set $s=x+y$, $v=x/(x+y)$ in the triangle. Then
$dx\,dy=s\,ds\,dv$ and $z=s^4 g(v)$ where
$g(v)=16v^2(1-v)^2=(1-(2v-1)^2)^2$. Since $(1-R)^{-1}\ge1$, the
density of $\tilde\mu$ is bounded below on $0<z<1$ by
$$
 \frac{z^{-1/2}}4\int_{g(v)>z} g(v)^{-1/2}\,dv
 \ \ge\ \frac{z^{-1/2}}4\sqrt{1-\sqrt z}
 \ \ge\ \frac{\pi}{4\sqrt2}(1-z)\frac{d\nu}{dz}.
$$
The length of the integration interval gives the middle expression.
We may use the rational lower constant $1/2<\pi/(4\sqrt2)$.

For any polynomial $f$ nonnegative on $[0,1]$ of degree at most $D$,
$$
 \max_{[0,1]} f\ \le\ (2D+1)\int f\,d\nu. \tag{7}
$$
In fact $f((1+\cos\theta)/2)$ is a cosine polynomial of degree at most
$D$, with constant coefficient $\int f\,d\nu$. Every nonconstant cosine
coefficient has absolute value at most twice that integral, by averaging
against a cosine and using positivity. This proves (7) also for $D=0$.

Write $E=n(n-1+h)$. Changing variables in the two Gram determinants
and scaling rows and columns gives the exact positive number
$$
 M(G)=4^{-E}\frac{H_n(z^h(1-z/4)^k\tilde\mu)}{B_n(h,k)}. \tag{8}
$$
A quadratic-form inequality between positive definite Gram matrices
implies the same ordering of determinants. Conjugating both forms by the
inverse square root of the smaller matrix makes every eigenvalue of the
larger matrix at least one. The density bound and $(1-z/4)^k\ge(1-z)^k$ give
a lower bound in (8). For the upper bound drop $(1-z/4)^k$ and apply
(7) to $z^h f(z)^2$ for every real polynomial of degree $\deg f<n$.
This gives the explicit two-sided comparison
$$
 \frac{4^{-E}}{2^n}\frac{B_n(h,k+1)}{B_n(h,k)}
 \ \le\ M(G)\ \le\
 4^{-E}\big[G(2(h+2n-2)+1)\big]^n\frac{B_n(h,0)}{B_n(h,k)}. \tag{9}
$$

If $d\le Cn$, (5) gives
$[2e(C+2)]^{-n}\le B_n(h,k+1)/B_n(h,k)\le1$.
Indeed the product of the numerators is at least $n!/2^n$, the
denominators are at most $((C+2)n)^n$, and $n!\ge(n/e)^n$.
The lower bound in (9) therefore gives
$\log M(G)\ge-E\log4-O_C(n)$. Iterating (5) over $k$ steps bounds the
right-hand ratio in (9) by $\exp(O_C(nk))$. For $k=o(n)$ this gives
$\log M(G)=-E\log4+o(n^2)$, including linear growth of $h$.

## 5. The coefficient norm and the resultant

At $X=G$ let $U$ and $V$ be the weighted Gram matrices for $\mu$ and
$\nu$ respectively. The pencil at $X$ is $U+(X-G)V$.
All its roots are $G-\lambda_j$ for the positive eigenvalues of
$V^{-1/2}UV^{-1/2}$. Apply (7) on the **original** interval to
$t^h(1-t)^k f(t)^2$, with $\deg f<n$. It follows that
$0<\lambda_j\le G(2(d+2n-2)+1)$. Hence, when $d=O(n)$,
$$
 A\le\|P\|_1\le A\prod_{j=1}^n(1+|G-\lambda_j|)
       \le A\exp(O_C(n\log(n+1))).
$$
Together with (6) and (9) this proves (2) and (3).

If $G$ had degree $s$ with primitive minimal polynomial $T$, the
integer resultant would be nonzero because $P(G)>0$. DET-0001 gives
$P(G)\|P\|_1^{s-1}\ge C_T^{-n}$ for a fixed $C_T\ge1$. A score
bounded by $\exp(-\epsilon n^2)$ infinitely often would contradict this
even though the witness degree grows. Equation (2) rules out this use
of the coefficient norm in its stated range. It gives no lower bound on
the value of the polynomial at a particular *other* conjugate. The
arithmetic degree of $G$ is open. [DET-0001](../../../determinants/README.md)

## 6. The first undecided integer slope has a finite-field test

Take $h=2n,k=0$. Formula (3) makes $\liminf n^{-2}\log A<3\log2$
sufficient to exclude exact degree two. The primes above $12n$ already
contribute $2n^2+o(n^2)$ to $\log A$. For the adjacent interval
$8n<p\le12n$, form the matrix over $\mathbb F_p$
$$
 T_{n,p}=[\,\overline{p a_{2n+i+j}}\,]_{0\le i,j<n}.
$$
Then
$$
 0\le v_p(A)\le n,\qquad v_p(A)=n\ \Longleftrightarrow\
 \det T_{n,p}\ne0. \tag{10}
$$
Indeed the largest moment index is $4n-2$. The argument of §3 gives
$v_p(a_m)\ge-1$ since $2m<p$ and $4m-1<2p$ throughout. The factors
in (5) for $r\le n$ are $p$-units already at $p>8n$ for this weight.
Multiplying every row by $p$ produces an integral pencil whose entire
reduction is the constant matrix $T_{n,p}$. Its determinant is nonzero
modulo $p$ exactly when a coefficient of the original pencil had valuation
$-n$. Monic division by $B_n(2n,0)$ preserves that valuation. Moreover, if
$p=12n-1$ is prime, $m_p=3n$ gives first weighted pole index $j_*=n$ when
reached. Scaling only the last $n-1$ rows as in §3 gives $v_p(A)=n-1$.
For $n=1$ the sole moment is integral at this endpoint, as required.

Define $\mathcal P_n=\{8n<p\le12n:p\text{ prime},\ \det T_{n,p}\ne0\}$.
Equations (6) and (10) give
$$
 \frac{\log A}{n^2}\ge 2+\frac1n\sum_{p\in\mathcal P_n}\log p+o(1).
$$
Thus a lower limit for the **share of prime logarithms**
$$
 \liminf_{n\to\infty}
 \frac{\sum_{p\in\mathcal P_n}\log p}{\vartheta(12n)-\vartheta(8n)}
 >\frac{3\log2-2}{4}=0.01986\ldots \tag{11}
$$
would obstruct the quadratic norm test at $h=2n$ as well. The denominator
is $4n+o(n)$ by the prime number theorem. The share must hold in the
lower limit over matrix sizes. A large proportion in a finite sample
leaves (11) open. For example, $n=15,p=151$ gives a singular matrix away
from the exceptional endpoint. [Finite data](certificate.json)
