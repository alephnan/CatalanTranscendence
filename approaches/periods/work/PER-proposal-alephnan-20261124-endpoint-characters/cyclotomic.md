# Height-one cyclotomic lifts with growing degree

Write $f(u)=F(u/(2-u))$, $y=u-1$, $t=3^{j-1}$ and $S_j=1+X^t+X^{2t}$. The [all-degree criterion](all-degrees.md) asks for small integral forms of bidegree at most $(n,2t+1)$ with raw endpoint $S_j$ modulo five and value contact at least $M=\lfloor19n/12\rfloor$. At every fixed $n\ge1$, all sufficiently large $j$ admit such forms of **height exactly one** and **endpoint exactly $S_j$ over the integers**. An explicit sufficient bound is
$$
 t>50(4^r-1)-36r,\qquad r=\lceil M/2\rceil.
$$
This also proves the extra endpoint equation $[X^{2t+1}]P(0,X)=0$. The criterion requires unbounded $n=(5^k-1)/2$ at each of unboundedly many fixed $j$. The region above instead lets the degree grow with the index.

## Construction

Set $D_0=0$ and, for $1\le i\le r$, put $d_i=D_{i-1}+19$ and $D_i=D_{i-1}+3d_i+18$. Thus $D_i=25(4^i-1)$. Define
$$
 B_i^+(X)=X^{d_i}+X^{2d_i}-X^{3d_i+18},\qquad
 B_i^-(X)=X^{-d_i}+X^{-2d_i}-X^{-(3d_i-18)},
 \qquad Q_\pm=\prod_{i=1}^r(1+yB_i^\pm(X)).
$$
Each signed Laurent polynomial has $B_i^\pm(1)=1$ and $(B_i^\pm)'(1)=-18$. Since $f(0)=1$ and $f'(0)=-1/18$, we have $B_i^\pm(f(u))=1+u+O(u^2)$. Each factor therefore has contact at least two.

For the forward product, the four possible increments of the $X$ exponent at step $i$ are $0,d_i,2d_i,3d_i+18$. For the backward product, their absolute values are $0,d_i,2d_i,3d_i-18$. The gaps in both lists exceed the full preceding width, which is at most $D_{i-1}$. Induction gives a unique choice of increments for each exponent in either product. All nonzero coefficients in the original $y^aX^b$ basis are consequently $\pm1$. The forward and backward widths are $D_r$ and $E_r=D_r-36r$.

Now put
$$
 P(y,X)= Q_+(y,X)+X^t Q_+(y,X)+X^{2t}Q_-(y,X).
$$
The three supports lie respectively in $[0,D_r]$, $[t,t+D_r]$, and $[2t-E_r,2t]$. They are disjoint and nonnegative for $t>D_r+E_r$. The form has true height one, degree $r\le n$ in $y$, degree $2t$ in $X$, and contact at least $2r\ge M$. Setting $y=0$ gives $S_j$. Height one is minimal, since this integer endpoint is nonzero. More generally using $r=n$ gives contact at least $2n$ under the same width formula with $n$ in place of $r$.

| $n$ | Required contact | $r$ | Every $j$ from this value suffices by the displayed construction |
|---:|---:|---:|---:|
| 2 | 3 | 2 | 7 |
| 12 | 19 | 10 | 18 |
| 62 | 98 | 49 | 67 |
| 312 | 494 | 247 | 317 |

The separate [first-index construction](all-degrees.md) already gives the stronger cutoff $j=4$ at $n=2$. For the present products, $P(y,1)=3(1+y)^r$. Its middle coefficient is the sum of at most $2t+1$ numbers in $\{-1,0,1\}$. Thus $2t+1\ge3\binom{r}{\lfloor r/2\rfloor}$ is necessary within this construction. In particular this family needs exponential degree growth in $r$ even if different disjoint supports improve the sufficient bound.

## A uniform bound at fixed profiles

Let $H=H(P)$ be the centered height and $s$ the allowed $X$ degree. Every Taylor-matched form of contact $M$ satisfies the finite bound
$$
 |W(G)|\le (n+1)(s+1)H(4/3)^s4^n(3-\sqrt8)^M. \tag{1}
$$
The degree dependence is explicit. At $n=62$, for both $j=4$ and $j=5$, **every** form meeting the actual rate $H\le e^{h_s n}$ has $|W(G)|<1/2000$. A raw lift of $S_j$ with coefficients all of the same sign has $|W(G)|>1$, since the constant term is a nonzero integer, the leading residue is nonzero and $G>0$. Thus every short lift at either of these two pairs must have both signs in its endpoint, including the $j=4$ certificate below.

To prove (1), use $x=3-\sqrt8$, $u(v)=8v/(1+v)^2$ and $a(v)=x(1+v)^2/(1-xv)^2$ as in the [direct matching estimate](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/matched.md). Then $u(x)=1$, $a(x)=1/4$, and $|a(v)^n(u(v)-1)^i|\le1$ on the disk for $0\le i\le n$. We first bound $|f(u(v))|<4/3$ throughout this disk.

Write $z=u/(2-u)=4v/(1-v)^2$ and $q^2=-z$. On the principal slit plane,
$$
 F(-q^2)=D(q)/q,\qquad D(q)=\sum_{k\ge0}\frac{q^{2k+1}}{(2k+1)^2}\quad(|q|<1).
$$
The derivative is $qD'(q)=\tfrac12\log((1+q)/(1-q))$ by power series and continuation. In the first quadrant,
$$
 D(q)+D(1/q)=2D(1)+\frac{\pi i}{2}\log q.
$$
Indeed the logarithmic derivative of the left side is the difference of the two inverse hyperbolic tangents, equal to $\pi i/2$ there; their difference is constant by differentiation and its value follows at $q=i$ by continuity. The constant of integration follows as $q$ tends to 1, where the derivative has an integrable logarithmic singularity. Oddness of $D$ and conjugation give the other boundary values. The identity also gives $D(q)/q=O((1+\log|q|)/|q|)$ uniformly at infinity. On the circle $|v|=1$ away from $v=1$ we have $q^2=1/\sin^2(\arg(v)/2)$. The boundary moduli are therefore determined by real $q=r\ge1$, approached from either side:
$$
 \Re F(-r^2\pm i0)=\frac{2D(1)-D(1/r)}{r},\qquad
 |\Im F(-r^2\pm i0)|=\frac{\pi\log r}{2r}.
$$
The real part is positive. The function extends continuously along the two boundary arcs, including the finite limits at $r=1$ and infinity.

Here are reproducible rational bounds for the maximum. Summing the first 20 terms of $2D(1)$ and bounding the remaining decreasing series by its integral gives $2D(1)<247/100$. At $r\ge2$ the real part is at most $247/(100r)-1/r^2\le197/200$, and the imaginary part is below $3/5$ since $\log r/r\le1/e$ and $\pi<22/7$, $e>8/3$. Their squared sum is below $16/9$. On each interval $[a,b]=[1+i/100,1+(i+1)/100]$, $0\le i<100$, bound the two parts respectively by
$$
 R=\frac{247}{100a}-\sum_{k=0}^{15}\frac{1}{(2k+1)^2b^{2k+2}},
 \qquad I=\frac{11}{7a}\frac{(b-1)(1+1/b)}2.
$$
For $I$, integrate the chord upper bound for the convex function $1/u$ on $[1,b]$. All 100 rational comparisons $R^2+I^2<16/9$ are checked in the [replay](replay_cyclotomic.py). The maximum principle gives the claimed bound in the disk.

The analytic function $a(v)^nP(u(v)-1,f(u(v)))$ is consequently bounded by $(n+1)(s+1)H(4/3)^s$ and has a zero of order at least $M$ at zero. Apply the maximum principle after division by $v^M$ on $|v|=\rho$, then let $\rho\uparrow1$ and evaluate at $x$. This proves (1).

Every height-one integral lift of the residue $S_j$ has endpoint exactly $S_j$, hence $W(G)>1$. More generally, any lift with $|W(G)|\ge1$ requires
$$
 H>\frac{(64/11)^M}{(n+1)(s+1)(4/3)^s4^n}, \tag{2}
$$
since $x<11/64$. The right side exceeds $1.59\cdot10^{27}$ for $(n,j)=(62,4)$ and $1.74\cdot10^{13}$ for $(62,5)$. In the same order the [rate formula](all-degrees.md) gives $e^{62h_s}<7\cdot10^{23}$ and $e^{62h_s}<6\cdot10^9$, proving the stated $1/2000$ bound. For fixed $s$ and $M=\lfloor19n/12\rfloor$, the right side of (2) grows exponentially. In particular, for each fixed profile only finitely many $k$ can admit *any* height-one lift. The criterion allows the larger budget $e^{h_s n}$.

## A single sequence of growing degrees suffices conditionally

Suppose there is a sequence of pairs $(n,s)$ with $n=(5^k-1)/2\to\infty$, $s=2\cdot3^{j-1}+1\to\infty$, and $s=o(n)$. At each pair suppose there is a matched integral form of height $\log H=o(n)$ reducing at its endpoint to $S_j$. These two limits on degree and height suffice for the transcendence conclusion. In particular the height budget $H\le e^{h_s n}$ satisfies the height condition since $h_s\to0$.

Indeed suppose $G$ has a primitive integer minimal polynomial $A$ of degree $d\ge2$, leading coefficient $a$, and conjugates $G=\alpha_1,\ldots,\alpha_d$. For $s-1>d$, the modular degree-loss argument in the [all-degree criterion](all-degrees.md) excludes $A\mid W$. Its integer resultant with $W$ is nonzero. Let $\mathcal M(A)=|a|\prod_i\max(1,|\alpha_i|)$ be the Mahler measure. Since $|W(\alpha_i)|\le(s+1)H\max(1,|\alpha_i|)^s$ and $\deg W\le s$,
$$
 1\le |\operatorname{Res}(A,W)|
 \le (s+1)^{d-1}H^{d-1}\mathcal M(A)^s |W(G)|.
$$
Insert (1). For the fixed $A$, the logarithm of the upper bound is at most
$$
 n\log4+M\log(3-\sqrt8)+s\log((4/3)\mathcal M(A))
 +d\log H+d\log(s+1)+\log(n+1)
 =-Ln+o(n)
$$
with $L=(19/12)\log(3+\sqrt8)-\log4>0$. This contradicts the integer lower bound. Under the exact top endpoint equation the same argument covers $d=1$; in the uncut lattice the [original criterion](all-degrees.md) uses the established real irrationality result for this case.

The earlier fixed-profile hypothesis supplies such a sequence by choosing successively larger $s$ and then sufficiently large $n$ at each chosen profile. This formulation permits each profile to be visited only once. The height-one family above grows faster in $s$ than this condition allows. Indeed (2) rules out every height-one realization with $s=o(n)$: such a height forces $W=S_j$, while its necessary lower bound is $e^{Ln+o(n)}$ using (1) with the exact conformal radius.

## True-height certificates at fixed profiles

The trinomial residues at the following finite pairs all satisfy the height rate $h_s$ of the criterion itself. Each representative also satisfies the extra exact top endpoint equation. Heights refer to the full centered polynomial $P$.

| $n$ | $j$ | $s$ | Exact contact | $H(P)$ | Rational interval for the raw $W(G)$ |
|---:|---:|---:|---:|---:|---:|
| 12 | 3 | 19 | 19 | 353,025 | $(7,8)\cdot10^{-5}$ |
| 12 | 4 | 55 | 19 | 10,850 | $(2,3)\cdot10^{-6}$ |
| 12 | 5 | 163 | 19 | 70 | $(-7,-6)\cdot10^{-6}$ |
| 62 | 4 | 55 | 98 | 92,186,052,082,664,850,690,761 | $(6,7)\cdot10^{-34}$ |

At $n=12$ and $j=3,4$, each form is $I(X)A(y,X)+J(X)B(y,X)$ for two integral contact-19 forms. Reducing their endpoints modulo five and applying the Euclidean algorithm supplies the multipliers. The [two pairs and multipliers](cyclotomic-12.json) are given as ascending coefficient arrays. At $n=62$, the form is a sum of 13 integer multiples, polynomial in $X$, of products of the small input factors times $(1+y)^e$. Each input has bidegree at most $(7,6)$ and contact at least 11 or 12. [Coefficient certificate](cyclotomic-62.json)

At $n=12$, $j=5$, the [expanded integer matrix](cyclotomic-12-163.json) has 13 rows with 163 entries in each row. The search combined shifted products of short matched forms, solved the endpoint equations modulo five, and reduced individual coefficient rows by multiples of $(X-1)^{19}$. Such row changes preserve contact because $f(u)-1$ has order one; changes to the endpoint row were also multiples of five. Direct substitution of the finished matrix verifies the result independently of the search. The actual rate gives $75<e^{12h_{163}}<76$.

The [standard-library replay](replay_cyclotomic.py) checks each input, reconstructs the complete polynomial, substitutes the rational branch through its first nonzero coefficient, and verifies the endpoint, content, true height and a rational lower bound for $e^{h_s n}$. The four raw endpoints are primitive of degree $s-1$ with leading coefficients $4,926$, $776$, $-9$ and $-489,984$ in table order. Their reductions equal the prescribed irreducible polynomial. The finite certificates establish the indicated indices. The unbounded fixed-profile height hypothesis remains open.
