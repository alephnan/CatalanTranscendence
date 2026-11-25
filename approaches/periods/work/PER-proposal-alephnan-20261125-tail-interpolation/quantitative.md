# The square-root height bound for varying rational arguments

Let $H$ be a fixed nonconstant rational-coefficient Siegel $G$-function at zero. Suppose $t>0$ is algebraic of degree at most $D$ and $H(t)=T(b)$ for some positive integer $b$, with $T$ the actual alternating Catalan tail. As $t\to0$ through such matches,

$$
\log\mathcal H(t)\ \gg_{H,D}\
\frac{(\log(1/t))^2}{\log\log(1/t)} .
\tag{1}
$$

Here $\mathcal H$ is absolute multiplicative Weil height, and $D$ is fixed. Positive integral $b$ may be chosen independently each time. For reduced $t=a/q$ this gives

$$
\log(q/a)\ \le\ C_H\sqrt{\log q\,\log\log q}
\tag{2}
$$

at all sufficiently small matches. Thus the overlap with the varying-numerator specialization theorem of Bombieri and the Chudnovskys can only occur at **bounded multiples** of its square-root scale. The constants in (1)–(2) are unspecified. No comparison with the published specialization constant for each power of $H$ is asserted.

### 1. Multiplicity for the centered tail

Write $W(z)=T(z+1)$, $\sigma z=z+4$, and
$\sigma W-W=a(z)=-(z+1)^{-2}+(z+3)^{-2}$. In formal identities $W$ denotes its full expansion. Each derivative $W^{(j)}$ has a rational shift difference $a^{(j)}$ with at most two poles of order $s=2+j$. The distinct orders give independent discrete-residue vectors. Thus $1,W,\ldots,W^{(h)}$ are linearly independent over $\mathbb C(z)$ for every $h$, by [the periodic-tail theorem](profiles.md).

Here is a direct resultant bound for the uncomposed tail. If $P(z,Y)$ has degrees at most $(l,k)$ with $k\ge1$ and is irreducible of degree $k$ in $Y$, take $B=(z+1)^2(z+3)^2$ and $Q=B^k P(z+4,Y+a)$. These polynomials are coprime in $\mathbb C(z)[Y]$. Otherwise make $P$ monic there; invariance under shift and translation of $Y$ then makes $ka$ a rational difference by its coefficient of $Y^{k-1}$. The two distinct discrete residues of $a$ exclude this. In the standard Sylvester-matrix identity $\operatorname{Res}_Y(P,Q)=UP+VQ$, the cofactors give
$\deg_z U\le (2k-1)l+4k^2$ and $\deg_z V\le (2k-1)l+4k(k-1)$, since $\deg_z Q\le l+4k$. If $P(z,W)=O(z^{-N})$ then $Q(z,W)=O(z^{4k-N})$. Its nonzero polynomial resultant cannot tend to zero, so $N\le (2k-1)l+4k^2$. Changing to $x=1/z$ and summing the bounds of irreducible factors gives
$\operatorname{ord}_{x=0} F(x,W(1/x))\le 2kl+4k^2$ for every nonzero $F$ of bidegree at most $(l,k)$ with $k\ge1$: pure $x$-factors contribute at most their degree, and the sum of all $x$-degrees and $Y$-degrees is at most $l$ and $k$, respectively. This bound alone does not handle composition with transcendental $H$.

For composition we need a bound on linear differential operators applied to $W$. Suppose $g=\sum_{j=0}^h p_j(z)W^{(j)}(z)$, where the $p_j$ are polynomials of degrees at most $l$ and at least one is nonzero. Choose a basis $P_1,\ldots,P_v$ of their complex linear span. Regroup to give
$g=\sum_{k=1}^v P_k(z)U_k(z)$ with $U_k$ constant linear combinations of the derivatives. The $v\times v$ matrix $(P_k(z+4i))_{0\le i<v,1\le k\le v}$ has nonzero determinant. Choose a polynomial basis with distinct degrees and replace rows by finite differences. In the highest total degree its determinant contains the Vandermonde in those distinct degrees, times nonzero constants. The same holds after translating $z$.

Append the row $i=v$ and let $c_i(z)$ be its signed maximal minors, so $c_0c_v\ne0$, $\deg c_i\le vl$ and $\sum_{i=0}^v c_i(z)P_k(z+4i)=0$ for all $k$. Then
$R(z)=\sum_i c_i(z)g(z+4i)$ is rational: all the unshifted $U_k$ terms cancel. Its denominator divides
$\prod_{i=0}^{v-1}((z+4i+1)(z+4i+3))^{2+h}$ by the rational shift identities. Also $R\ne0$. If $R=0$, use the invertible first $v$ rows to express the first $v$ shifts of $g$ as the same Laurent-series linear combination of the $v$ corresponding polynomial columns. The recurrence with $c_v\ne0$ extends that combination to row $v$. Invertibility for rows $1,\ldots,v$ shows each Laurent coefficient of the combination, viewed as a function of $z$, is invariant under $z\mapsto z+4$, hence a complex constant. Then $g$ would be a polynomial, contrary to the independence of $1,W,\ldots,W^{(h)}$. A nonzero rational function with denominator degree at most $2v(2+h)$ cannot vanish to higher order than this at infinity. We have proved

$$
\operatorname{ord}_{z=\infty} g\ \le\ v l+2v(2+h),\qquad v\le h+1.
\tag{3}
$$

### 2. Contact with an algebraic branch of fixed sheet degree

We can assume $b\to\infty$, $H(0)=0$, and $H(t)=a_r t^r+\cdots$ with $a_r>0$. A bounded cutoff cannot occur along an infinite sequence of distinct matches tending to zero, and the leading sign follows from $W>0$. Put $u=1/(b-1)$, and use the positive real branch $t=\tau(u)$ of $H(\tau(u))=W(1/u)$ for small positive $u$. The inverse exists locally after ramification since $H(t)\sim a_rt^r$. Put $w=u^{1/r}$. Its full expansion starts with $c w^2$, $c=(1/(2a_r))^{1/r}$, as in [the height proof](heights.md).

**Contact bound.** Fix $d\ge1$. There is a constant $M_{H,d}$ such that for all $L\ge1$ and all nonzero polynomials $F\in\mathbb C[t,u]$ with degrees at most $(d,L)$,

$$
\operatorname{ord}_{w=0}F(\widehat\tau(w^r),w^r)\ \le\ M_{H,d}(L+1).
\tag{4}
$$

We give explicit degree accounting behind the linear dependence on $L$. Take any nonconstant algebraic branch $t=\phi(1/z)\to0$ of $F(t,1/z)=0$. After clearing denominators, its irreducible polynomial has degree at most $d$ in $t$ and at most $L$ in $z$: use a primitive factor in $\mathbb C[u,t]$ and replace $u$ by $1/z$. Write $\phi$ for that algebraic function of $z$ in this paragraph. If $H$ has linear differential order $h_0$, the $nh_0$ functions $\phi^i H^{(j)}(\phi)$ for $0\le i<n=[\mathbb C(z,\phi):\mathbb C(z)]\le d$, $0\le j<h_0$ obey a rational differential system whose entries have a common polynomial denominator and numerator degrees $O_{H,d}(L+1)$. Indeed the multiplication matrix of $\phi$ in its power basis has the leading polynomial coefficient of its equation as common denominator. Both numerator and denominator degrees are at most $L$. A polynomial of fixed degree in this matrix, with polynomial $z$-coefficients of degrees $O(L+1)$, has the same linear complexity after clearing the corresponding fixed power of that denominator. Multiplication by $\phi'=-P_z(\phi)/P_t(\phi)$ has the same property: the matrix is of bounded size, its denominator inverse is computed by an adjugate, and $P_t(\phi)\ne0$. The fixed leading coefficient of the differential operator for $H$ is invertible at the nonconstant algebraic function $\phi$ in its function field. The same adjugate argument handles its inverse. Differentiating the displayed functions now gives the claimed system with a common denominator. The change from columns in the power basis to rows of functions only transposes the multiplication matrices.

Successive derivatives of $f(z)=H(\phi(z))$ are rows on this system. For the first $nh_0+1$ rows, all entries have $z$-degrees $O_{H,d}(L+1)$ after clearing a bounded power of the common system denominator. Taking nonzero maximal minors up to the first row dependency supplies a nonzero scalar operator for $f$ of order $h\le dh_0$ and coefficient degrees $l=O_{H,d}(L+1)$. This construction uses the formal system of rows and does not require linear independence of its actual solution entries. If $W-f$ vanishes to Puiseux order $J$ at infinity, the same operator applied to $W$ has order at least $J-l$ (differentiation in $z$ cannot decrease the order of a Puiseux germ at infinity). Equation (3) gives $J=O_{H,d}(L+1)$.

Finally factor $F(t,u)$ into its leading coefficient in $t$ and its at most $d$ Puiseux roots in $u$, with multiplicity. These are the ordinary local branches of algebraic functions, given by Newton–Puiseux. A pole or a finite nonzero limiting root contributes no positive contact with $\widehat\tau$; an identically zero root contributes the fixed order $2$ in $w$. At any other root tending to zero, $H(\widehat\tau)-H(\phi)$ is divisible by $\widehat\tau-\phi$ with a formal power-series quotient of nonnegative order. The previous paragraph bounds its order in $u$ by $O_{H,d}(L+1)$. Conversion to the $w$-order multiplies by $r$. The leading coefficient contributes at most $rL$. This proves (4), including nonvanishing of the substituted series.

### 3. Arithmetic coefficients and uniform truncation

Here $H$ has rational coefficients, and their common positive denominator through degree $j$ grows at most exponentially in $j$ by the definition of a $G$-function. Put $U(t)=H(t)/(a_rt^r)$, so $U(0)=1$ and a common denominator through degree $j$ is at most $C^{j+1}$. Let $V$ be the convergent compositional inverse of $tU(t)^{1/r}$. Normalize the actual tail as $S(u)=2W(1/u)/u^2$. Its formal expansion has **integer** coefficients
$[u^{2j}]\widehat S=(2j+1)E_{2j}$ and zero odd coefficients. Then

$$
\tau(w^r)=V(c w^2 S(w^r)^{1/r}),\qquad K=\mathbb Q(c),\quad e=[K:\mathbb Q].
\tag{5}
$$

The root of the unit has constant term $1$. Constants $C$ below may increase and depend on $H$ and the fixed $d$.

For all monomials $t^i u^j$ with $0\le i\le d$, $j\ge0$, the formal coefficients through order $N$ in $w$ after (5) have a **common** integer denominator $\Delta_N\le (C N)^{C N}$ in $\mathcal O_K$. To verify this for $i\ge1$, use Lagrange inversion
$[x^k]V(x)^i=(i/k)[s^{k-i}]U(s)^{-k/r}$, $k\ge i$. At orders $\le N$ the substitution in (5) only uses $k\le N$ and the factors $c^k$ and $\widehat S(w^r)^{k/r}$. In either binomial expansion, the denominators from its binomial coefficients divide $r^N N!$. One more factor $N!$ handles $1/k$, and a fixed integer to power $N$ clears all $c^k$. Coefficients of $\widehat S$ are integral. Products of nonconstant $U$-coefficients have total index at most $N$. For indices in $[2^j,2^{j+1})$, at most $\lfloor N/2^j\rfloor$ such factors can occur, and a common coefficient denominator through degree $2^{j+1}$ is at most $C^{2^{j+1}+1}$. Multiplying these block denominators to those multiplicities for $0\le j\le\lfloor\log_2 N\rfloor$ gives $\exp(O_H(N\log(N+1)))$ for a common denominator. The case $i=0$ is integral. All these common multiples are independent of the coefficients of $F$.

We also need uniform archimedean bounds for formal coefficients and for the **actual** remainder, since $L$ will vary. From the centered Laplace integral the real remainder of $S(u)$ after terms below degree $N$ is at most $C^{N+1}N!u^N$ for all sufficiently small positive $u$. In detail, each $N$-term Taylor remainder of the Borel kernel $v\operatorname{sech}(v)/2$ on the entire positive axis is bounded by $C^{N+1}v^N$. On $[0,\rho]$ use a Taylor disk of radius $2\rho$; on $[\rho,\infty)$ use the bounded kernel and the exponential bound on its Taylor coefficients. Integration gives the factorial, and removing the two leading powers in $S$ changes only $C$. The same bound controls the formal coefficient magnitudes.

Let $S_N(w)$ be the truncation of $\widehat S(w^r)$ below degree $N$. On the complex disk of radius $\rho_N=(CN)^{-C}$ it differs from $1$ by less than $1/2$, by summing the coefficient bounds. There the convergent function $t_N(w)=V(cw^2 S_N(w)^{1/r})$ is bounded by $1$, also with any conjugate of $c$ in place of $c$. Its first $N$ Taylor coefficients equal those in (5). On $0<w<\rho_N/2$, the factorial estimate gives $|\tau(w^r)-t_N(w)|\le (C N)^{C N}w^N$ by bounded derivatives of the two analytic compositions near their centers. For any integer $F$ as in (4), write $\alpha_j=[w^j]F(\widehat\tau(w^r),w^r)$ and $B=\max(2,\|F\|_1)$. Cauchy's estimate for $F(t_N(w),w^r)$, and the bound $d B$ for its derivative with respect to its first argument on the unit bidisk, give

$$
|\sigma(\alpha_j)|\le B(CN)^{CN}\quad(j<N,\ \sigma:K\hookrightarrow\mathbb C),
\qquad
\left|F(\tau(w^r),w^r)-\sum_{j<N}\alpha_j w^j\right|
\le B(CN)^{CN}w^N .
\tag{6}
$$

The remainder inequality uses the real branch. For $j<N$ a nonzero $\alpha_j$, its norm and the common denominator give
$|\alpha_j|\ge \exp(-C(N\log(N+1)+\log B))$ in the real embedding.

### 4. Auxiliary polynomial and specialization

Choose fixed $d$ sufficiently large in terms of $D,r,e$, for instance $d+1>16e(D r+1)$. For each $L\ge1$ put $P=(d+1)(L+1)$ and $N=\lfloor P/(2e)\rfloor$. There is a nonzero integer $F$ with bidegree at most $(d,L)$, vanishing through order $N-1$ after formal substitution, and $\log B=O_{H,d}(L\log(L+1))$. In fact each condition on a coefficient gives at most $e$ rational equations. Multiply by $\Delta_N$ and take coordinates in a fixed integral basis of $K$. The entries of the resulting matrix are bounded by $(CN)^{CN}$ by (6) for the individual monomials and the fixed inverse embedding matrix. There are at most $P/2$ rows. For a matrix with these dimensions and entries bounded by $M$, applying it to the integer cube $[0,(4PM)^3]^P$ gives more points than possible image vectors (each output coordinate has absolute value at most $PM(4PM)^3$). Two points with equal images give the asserted coefficient bound.

Let $v$ be the first surviving order. We have $N\le v\le M_{H,d}(L+1)$ by (4). Put $\lambda=\log(1/w)$, so $\log(1/u)=r\lambda$ and $\log(1/t)=2\lambda+O_H(1)$. There is a constant $C_0=C_0(H,d)$ such that whenever $\lambda\ge C_0(L+1)\log(L+2)$, the remainder in (6) with $N$ replaced by $v+1$ is strictly smaller than $|\alpha_v|w^v/2$. Thus $F(t,u)\ne0$ at actual matches. Using (6) at the original vanishing order $N$ gives $\log|F(t,u)|\le -N\lambda/2$ on increasing $C_0$ if needed.

At a matched algebraic $t$ of degree at most $D$ and $u=1/(b-1)$, the number $F(t,u)$ has degree at most $D$. The usual product formula as in [the height proof](heights.md) gives

$$
\tfrac12 N\lambda\le D\big(\log B + d\log\mathcal H(t)+ Lr\lambda\big).
$$

By the choice of $d$, $N/2-DLr$ is bounded below by a positive multiple of $L$. The $\log B=O_{H,d}(L\log L)$ term is smaller than this multiple of $L\lambda$ for large $\lambda$. Taking $L=\lfloor\lambda/(2C_0\log(\lambda+2))\rfloor$ proves (1). For rational inputs $\log\mathcal H(t)=\log q$. Since $\log(1/t)\le\log q$ for a reduced positive fraction, (1) implies (2).

The proof requires the fixed differential equation and exponential common denominators of $H$. The more general convergent-germ and periodic-tail results use neither requirement and retain their respective scopes. To turn (2) into a complete obstruction in the published specialization range would require an adequate comparison of constants, or a strictly smaller asymptotic scale. Neither follows from this estimate.
