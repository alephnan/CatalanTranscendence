# Almost every primitive denominator attains the full prime-cell rate

Fix a real $t\ge0$ and put $k_n=\lfloor tn\rfloor$. Write $R_n=R(n,k_n)=a_n/q_n$ in lowest terms with $q_n>0$, for all $n\ge1$. All logarithms are natural. For $0<x<u=2t+4$ let
$$
 d(x)=\lfloor2/x\rfloor-2\lfloor1/x\rfloor,\qquad
 c_t(x)={\bf1}_{\,\{t/x+1/2\}+\{2/x\}\ge1},
$$
where braces denote fractional parts. Define
$$
 \Lambda(t)=2u+\int_0^u d(x)c_t(x)\,dx,\qquad
 h(t)=2\int_0^u(1-c_t(x))\,dx .
$$
The value assigned to any jump in the integrals is immaterial. The second function equals the individual no-carry lower bound $4t+8-2[(t+2)\log(t+2)-t\log t]-4\log2$ in PR #100, including $t=0$ by continuity. [PR #100, pinned prime-cell height formula (4)](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/prime-cells.md)

**Theorem.** One has $\limsup_{n\to\infty}(\log q_n)/n=\Lambda(t)$. For every $\gamma>0$ and $X\ge2$,
$$
 \#\{1\le n\le X:\ |\log(q_n)/n-\Lambda(t)|\ge\gamma\}
                                      \ll_{t,\gamma}\log(2X).          \tag{1}
$$
In particular $\log(q_n)/n$ converges to $\Lambda(t)$ in natural density. For the lower-threshold set $\log q_n\le an$ with $2a<\Lambda(t)+h(t)$ one has a stronger spacing statement. If that set is infinite and its elements are listed increasingly as $n_j$, then
$$
                      \liminf_j n_{j+1}/n_j>1 .                        \tag{2}
$$
Neither assertion rules out an infinite sparse subsequence.

## 1. The upper bound and the contributing primes

For a base row $N$ write $k=\lfloor tN\rfloor$, $U=2k+4N$ and $F_*=F(N,k)$. Fix $0<\epsilon<1$. For odd primes $\epsilon N<p\le U$ put
$$
 r=2N\bmod p,\quad y=(k+(p-1)/2)\bmod p,\quad
 \delta=\lfloor2N/p\rfloor-2\lfloor N/p\rfloor,\quad c={\bf1}_{y+r\ge p}.
$$
These primes are large enough relative to all bounded coarse indices in the residue formulas from PR #100 once $N$ is sufficiently large depending on $t,\epsilon$. For $c=0$ they satisfy $v_p(q_N)=2$, since the finitely many positive rational coarse residues are units outside a fixed finite set of primes. For $c=1$, the carry formula gives $v_p(q_N)\le w_p=2+\delta$ and $v_p(F_*)=-w_p$. For $c=0$ set $w_p=2$. In this cell also $v_p(F_*)=-\delta$ unless $y+r=p-1$. This follows directly by counting multiples of $p$ in the horizontal denominator interval $[y+1,y+2N+1]$ used in PR #100. The boundary $y+r=p-1$ requires $p\mid(2k+4N+1)$, so these primes have total log mass $O_t(\log(N+2))$. In the arguments below omit these boundary primes. [PR #100, (1), (2), (6) and the horizontal denominator count](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/prime-cells.md)

Let $S_N=\sum_p w_p\log p$ on the retained primes, and $C_N=\sum_{p:c=1}w_p\log p$ there. The prime number theorem, applied to finitely many continuity intervals on $[\epsilon,u]$, gives
$$
 S_N/N \longrightarrow \int_\epsilon^u(2+d(x)c_t(x))\,dx,\qquad
 C_N/N \longrightarrow \int_\epsilon^u(2+d(x))c_t(x)\,dx.            \tag{3}
$$
Indeed the fractions at the prime are evaluated at $x=p/N$ with $k/N\to t$ and $\{k/p+1/2\}=(y+1/2)/p$. This gives the same carry condition, including the integer boundary. Away from arbitrarily small neighborhoods of finitely many jumps on that compact interval the classifications stabilize uniformly. When $t=0$ the first fractional part is constantly $1/2$. Every nonconstant fractional-part sum between jumps has slope $t+2>0$ in $1/x$, so its carry boundary has no interval of equality. The PNT controls the omitted neighborhoods and permits replacing the endpoint $U/N$ by $u$.

The common clearing factor in PR #100 is $\binom{2N}{N}\operatorname{lcm}(1,\ldots,U+1)^2$. At $p\le\sqrt{U+1}$ the exponent contributed by this factor is at most $3\log_p(U+1)$, by Legendre's formula and the lcm. Their total contribution is $O_t(\sqrt N\log(N+2))$. Other $p\le\epsilon N$ have exponent at most three, so their combined log mass is $O(\epsilon N)$ by the PNT. There is at most one prime between $U$ and $U+1$. The large omitted boundary primes also have exponent at most three. Thus $\limsup\log q_N/N\le\Lambda(t)$ by (3) and $\epsilon\downarrow0$. This addresses the primitive denominator upper bound, including primes outside the proportional cells. [PR #100, clearing bound after height formula (4)](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/height.md) · [Prime number theorem](https://dlmf.nist.gov/27.12)

## 2. Measuring how many rows can lose the same prime

Take any $K\ge2$ distinct rows $n_i\in[N,(1+\rho)N]$, $0<\rho\le1$. By the [displacement estimate](displacements.md), $R_{n_i}=R_N+F_*J_i$. Every nonzero $J_i$ and $J_i-J_j$ has rational log height at most $O_t(\omega_t(\rho)N+\log(N+2))$, with an implied constant independent of $K$ and the selected rows. Take $J_i=0$ at a sampled base row. At each retained prime, call row $i$ deficient there if $v_p(q_{n_i})<w_p$.

At a no-carry prime we have $v_p(R_N)=-2$ and $v_p(F_*)\ge-1$. If the $i$-th row is deficient, cancellation requires $p$ in the denominator of $J_i$. The base row is never deficient there. Hence the sum over all such lost contributions is at most $2\sum_{i:J_i\ne0}\log H(J_i)$. At a carry prime with $s$ deficient rows, every pair among them has $v_p(R_{n_i}-R_{n_j})>-w_p$. Since $v_p(F_*)=-w_p$, that prime divides the numerator of $J_i-J_j$. The difference is nonzero, so the sum of the logarithms of its distinct numerator prime factors is at most its log height. Now $s\le1+\binom{s}{2}$, and each lost exponent is at most $w_p\le3$. Allowing one loss per carry prime gives the block inequality
$$
 \sum_{i=1}^K\log q_{n_i}
       \ \ge\ K S_N-C_N-O_t\!\left(K^2(\omega_t(\rho)N+\log(N+2))\right). \tag{4}
$$
Surplus prime powers in any denominator only improve this lower bound. The prime classification is always taken at the base row $N$; changes of cell at another sampled row do not require an assumption about its valuation.

As $\epsilon\downarrow0$, the first integral in (3) tends to $\Lambda$, and the second tends to $\Lambda-h$. For any $\gamma>0$, assume without loss that $\gamma<\Lambda$. Choose $K$ so large that $(\Lambda-h)/K<\gamma/8$. First take $\epsilon$ small so that $S_N/N$ is ultimately at least $\Lambda-\gamma/8$ and $C_N/N$ at most $\Lambda-h+\gamma/8$. Next take $\rho>0$ sufficiently small for the error term in (4) divided by $KN$ to be less than $\gamma/8$ at large $N$ and for $(\Lambda-\gamma)(1+\rho)<\Lambda-3\gamma/4$. These choices are constants depending on $t,\gamma$. If all $K$ selected rows had $\log q_{n_i}\le(\Lambda-\gamma)n_i$, their average divided by $N$ would violate (4). Thus every sufficiently late such multiplicative window contains fewer than $K$ deficient rows at that fixed normalized height. Covering $[1,X]$ by $O_\rho(\log(2X))$ windows proves (1), together with the pointwise upper bound already proved. There are arbitrarily large indices outside these exceptional sets, giving equality for the limsup.

For (2), a sequence of two threshold rows with $N=n_i\to\infty$ and $n_j/N\to1$, $n_j>n_i$, would have average log height per $N$ at most $a+o(1)$. Apply (4) with $K=2$ and $\rho=(n_j-N)/N\to0$. Then pass $N\to\infty$ first, followed by $\epsilon\downarrow0$. The lower bound for the two-row sum divided by $N$ is $2\Lambda-(\Lambda-h)=\Lambda+h$. This contradicts $2a<\Lambda+h$ and proves (2).

## 3. The two transcendence cutoffs

Set $t=5/7$ and $Q_n=q(n,\lfloor5n/7\rfloor)q(5n,\lfloor25n/7\rfloor)$. For every $\gamma>0$, with at most $O_\gamma(\log(2X))$ exceptions at $n\le X$,
$$
              \left|\frac{\log Q_n}{n}-6\Lambda(5/7)\right|<\gamma.   \tag{5}
$$
Apply (1) to $n$ and $5n$, bounding the latter exception count by that up to $5X$. Here $11.524<\Lambda(5/7)<11.525$ by the finite rational integral enclosure. Thus the usual log-product rate is between $69.144$ and $69.150$. [Integral certificate](certificate.json)

For either $C=3{,}051{,}642$ or $C=4{,}844{,}179$, if $Q_n\le C^n$ then $\log q(5n,\lfloor25n/7\rfloor)/(5n)\le\log(C)/5$. Both $C<2^{23}$, so this upper bound is below $23/5<38/7\le(\Lambda(5/7)+h(5/7))/2$, using $\log2<1$ and $\Lambda(t)\ge2(2t+4)$. Formula (2) implies that successive hits of either fixed-ray cutoff, if infinitely many exist, are separated by a multiplicative factor bounded away from one. This excludes every positive-density family and every family of hit indices whose successive ratios tend to one. An infinite multiplicatively sparse sequence still suffices for the conditional real-transcendence criterion of PR #104. The higher-bidegree implication for the larger cutoff is submitted separately in PR #106 at d35481331f8c9ca6ed4c3c940c7ee73746af0a85. This height proof uses only the numerical cutoff itself. [PR #104, original integer criterion](https://github.com/alephnan/CatalanTranscendence/pull/104) · [PR #106, higher-bidegree criterion](https://github.com/alephnan/CatalanTranscendence/pull/106)

## All slopes and all grid points

The estimate has a two-dimensional form. For each $T<\infty$ and $\gamma>0$,
$$
 \#\left\{(n,k):1\le n\le X,\ 0\le k\le Tn,\
       \left|\frac{\log q(n,k)}n-\Lambda(k/n)\right|\ge\gamma\right\}
                                      \ll_{T,\gamma}\log(2X).          \tag{6}
$$
The same count is $O_\gamma(\log(2X))$ over the **entire grid**, for the scale-invariant condition
$$
               |\log q(n,k)-n\Lambda(k/n)|\ge\gamma(n+k),\qquad
                             n\ge1,\quad n+k\le X.                    \tag{7}
$$

For (6), use a lower-left corner $(N,k_*)$ with $0\le k_*/N\le 2T+1$. All proportional-prime estimates in §1 are uniform for these base points. To justify this, take any sequence of corners with $N\to\infty$ and extract $k_*/N\to t$ in that compact interval. The argument for (3) applies verbatim on this subsequence. Away from the finitely many discontinuities on a fixed compact interval in $x$, the integrands for slopes $k_*/N$ also tend pointwise to those for $t$. At $t=0$ the term $\{t/x+1/2\}$ stays away from any discontinuity for $x\ge\epsilon$. Bounded convergence, the variable upper endpoint, and then $\epsilon\downarrow0$ give continuity of $\Lambda(t)$ and $h(t)$, and compactness gives uniformity. The finitely many coarse indices in the prime-square proof range over a fixed finite set for the given $T,\epsilon$. Thus the earlier pointwise upper bound also excludes all upper deviations at sufficiently large rows, uniformly on the cone.

Take any fixed number $K$ of distinct grid points inside a rectangle of side $\rho N$ at this corner. The [two-variable displacement bound (2)](displacements.md) uses the same $R_*$ and $F_*$ for each of them, even when sample rows repeat. All differences $J_i-J_j$ are nonzero by distinctness of WZ endpoints. This proves the same loss inequality (4) with uniform constants. The carry mass at the corner is uniformly bounded by $3(4T+6)N+o_T(N)$. Choose $K$ larger than a constant times this coefficient divided by $\gamma$, then choose $\epsilon$ sufficiently small. Choose $\rho$ small enough that the error divided by $KN$ is below $\gamma/8$ at large $N$. Also the sampled ratios $k_i/n_i$ differ from the corner ratio by at most $O_T(\rho)$, and $1\le n_i/N\le1+\rho$. Uniform continuity and boundedness of $\Lambda$ allow these changes to cost less than $\gamma/4$ in the average divided by $N$. As in §2 this prevents $K$ lower deviations in the rectangle. For each dyadic shell $Y\le n<2Y$ tile $0\le k\le2TY$ by rectangles in the $n,k$ plane of side $\lfloor\rho Y\rfloor$, with integer lower-left corners and at most $O_{T,\rho}(1)$ rectangles per shell. Their sides do not exceed $\rho N$. The finitely many small shells can be absorbed in the constant. This proves (6).

For (7), $d(x)=0$ whenever $x>2$, so $\Lambda(t)=4t+8+O(1)$ uniformly for $t\ge0$. At $k/n\to\infty$ the exact height formula of PR #100 gives $\log q(n,k)/k\to4$, including bounded $n$. Hence the discrepancy in (7) divided by $n+k$ tends to zero in that regime. For fixed $\gamma>0$ the violating slopes are therefore bounded, by contradiction along a sequence of unbounded slopes. Apply (6) on that cone; (7) is a stronger threshold there than $\gamma n$. [PR #100, exact shift-dominated rate (5)](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/height.md)

## A zero-dimensional exceptional set of slopes

There exists $E\subset[0,\infty)$ of Hausdorff dimension zero such that **for all $t\notin E$, along every positive integer $n$**,
$$
                  \frac{\log q(n,\lfloor tn\rfloor)}n
                             \longrightarrow\Lambda(t).               \tag{8}
$$
For fixed positive rational $\gamma$, integral $T\ge1$, and any $s>0$, the exceptional grid points in (6) satisfy $\sum n^{-s}<\infty$: on $2^j\le n<2^{j+1}$ their number is $O_{T,\gamma}(j+1)$ by (6). One grid point affects only slopes in $[k/n,(k+1)/n)$, an interval of length $1/n$. The set of slopes belonging to infinitely many such intervals has zero $s$-dimensional Hausdorff measure, since the arbitrarily late tails of this covering have total $s$-content tending to zero. Taking countable unions over $T,\gamma$ and using continuity of $\Lambda$ proves (8), since $\lfloor tn\rfloor/n\to t$. This is a statement about all indices on each slope outside $E$. It gives no membership decision for the prescribed rational slope $5/7$.

This removes the corresponding families of real-transcendence tests from every such slope. Let $e_n=|G-R(n,\lfloor tn\rfloor)|$, $T_n=q_n^2e_n$, and $B=8\log2$. By the real WZ error formula at finite slopes,
$$
 \frac{\log T_n}{n}\longrightarrow 2\Lambda(t)-A(t)>B,
 \quad A(t)=2[(t+2)\log(t+2)-t\log t-\log2].
$$
Indeed concavity bounds $A(t)$ by its tangent at $t=1$, namely $4\log3-2\log2+2t\log3$, while $2\Lambda(t)\ge8t+16$. The resulting lower margin above $B$ is strictly positive uniformly for $t\ge0$ (use $\log3<2$ and $\log2<1$). Thus the scalar Roth product grows exponentially at every sufficiently late row. [PR #100, real error and exact dyadic precision](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/endpoints.md)

For completeness consider two distinct rows $n_1<n_2$ on this same floor-ray, including $n_2=\lfloor\lambda n_1\rfloor$ for fixed $\lambda>1$. At 2, $V=v_2(R_1-R_2)\log2=Bn_1+O(\log(n_1+2))$. In bidegree $(u,v)$, with fixed positive integers $u,v$, use the usual tensor of real error powers, and use a rational basis at 2 adapted to powers of $y-x$ with monomial quotients. If $D=(u+1)(v+1)$, the real product is $T_{n_1}^{uD/2}T_{n_2}^{vD/2}$. The sum $m$ of orders in $y-x$ is $\sum_{j\ge1}(u-j+1)_+(v-j+1)_+$, since that many coordinates remain after division by $(y-x)^j$. A basis attaining these orders is obtained by taking monomial quotients with one representative of every total degree allowed in each successive quotient, which restrict to the distinct powers of $x$ at $y=x$. The residual monomial values have fixed dyadic valuations since each $v_2(R_i)=-1$. Up to a fixed constant the normalized log of the complete product, after multiplication by $2/D$, is therefore
$$
                    u\log T_{n_1}+v\log T_{n_2}-(2m/D)V .
$$
For example, if $u\ge v$, $2m/D=v(3u-v+1)/(3(u+1))<v$, and by symmetry $2m/D<\min(u,v)$ always. The displayed log grows at least linearly as $n_1\to\infty$, by (8) and the strict margin above $B$. Thus no subsequence on a slope outside $E$ can supply a power saving for these diagonal-contact products, at any fixed bidegree. This includes the bilinear test of PR #104. It concerns the specified forms; local relations outside their diagonal-contact construction are separate questions. [PR #104, bilinear product (1)](https://github.com/alephnan/CatalanTranscendence/pull/104)

## Arithmetic of the growth constant on rational slopes

For every rational $t\ge0$, both $\Lambda(t)$ and $\exp(\Lambda(t))$ are transcendental. This classifies the two constants governing typical primitive denominator growth. It does not establish transcendence of the real period $G$.

Write $t=a/b$ in lowest terms and $z=1/x$. The cubic-prime indicator $g(z)=(\lfloor2z\rfloor-2\lfloor z\rfloor){\bf1}_{\{tz+1/2\}+\{2z\}\ge1}$ is $b$-periodic and vanishes for $0<z<1/2$. Immediately to the left of $1$ it equals one: $\{2z\}\to1$ and $\{tz+1/2\}$ there has positive left limit (equal to one if $t+1/2$ is an integer). The finitely many breakpoints in one period are rational. The support, apart from endpoints, is therefore a nonempty union of disjoint intervals $(A_i/m,B_i/m)$ with integer $0<A_i<B_i\le mb=M$. Define integers $c_r$ for $r\bmod M$ by adding one for each left endpoint $A_i$ and subtracting one for each right endpoint $B_i$ of that residue. Then $\sum_r c_r=0$. Integrating $z^{-2}$ on the translated intervals gives
$$
                       J=\Lambda(t)-4t-8=m\sum_{n=1}^\infty c_{n\bmod M}/n>0.
$$
The series converges by bounded partial sums, and truncation at complete periods agrees with the interval sums.

Let $\zeta=\exp(2\pi i/M)$ and $\widehat c_j=M^{-1}\sum_r c_r\zeta^{-jr}$. The discrete Fourier inversion formula and $\widehat c_0=0$ yield
$$
                 J=-m\sum_{j=1}^{M-1}\widehat c_j\operatorname{Log}(1-\zeta^j).
$$
This follows first with an Abel factor $\rho^n$ for $0<\rho<1$, then by taking $\rho\uparrow1$ in the convergent series. The radial determinations give the principal logarithms, since $1-\rho\zeta^j$ has positive real part for $j\ne0$. All coefficients and all arguments of the logarithms are algebraic. Baker's inhomogeneous theorem states that a nonzero algebraic linear combination of logarithms of nonzero algebraic numbers cannot be algebraic. Since $J>0$, $J$ and $\Lambda(t)=4t+8+J$ are transcendental. If $\alpha=e^{\Lambda(t)}$ were algebraic, $\log\alpha-J=4t+8$ would be a nonzero algebraic value of another such form, an impossibility. [Baker (1967), *Linear forms in the logarithms of algebraic numbers (III)*, theorem stated on p. 220](https://www.cambridge.org/core/journals/mathematika/article/abs/linear-forms-in-the-logarithms-of-algebraic-numbers-iii/C3A7D8C6F454E237D6A3FBAD8DBD006D)

At $t=0$ the positive interval within each unit period is $(3/4,1)$. Hence $J=\int_0^1(x^{-1/4}-1)/(1-x)\,dx$. Substituting $x=u^4$ reduces the integrand to $2/(1+u)+(2u-2)/(1+u^2)$, giving $\Lambda(0)=8+3\log2-\pi/2$.
