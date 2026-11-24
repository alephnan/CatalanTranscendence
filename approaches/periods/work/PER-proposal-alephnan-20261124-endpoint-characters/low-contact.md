# Lower contact and rational evaluation obstructions

Put $f(u)=\sum_{r\ge0}(-u/(2-u))^r/(2r+1)^2$ near zero, $y=u-1$, $G=f(1)$, $x=3-\sqrt8$ and $M=\lfloor\lambda n\rfloor$. The same integral coefficient family gives a moving-degree criterion at smaller Taylor ratios, for every integer $n$. At the three parameter choices below, an explicit subspace of the actual matching kernel rules out dual obstructions supported on the indicated rational arguments. A growing number of arguments or derivative orders is allowed when their total arithmetic size is $o(n)$.

| $p$ | $\lambda$ | Positive real endpoint exponent $L_\lambda$, approximately | Range for the direct rational evaluation test |
|---:|---:|---:|---|
| 41 | $7/8$ | $0.1561$ | All rational arguments |
| 5 | $4/5$ | $0.0239$ | The open centered interval $-1<y<1$ |
| 5 | $19/24$ | $0.0092$ | All rational arguments |

## A criterion at every index

Write $m=2\cdot3^{j-1}$ and $S_j=1+X^{m/2}+X^m$. For $p=41,5$, and also $p=2$, this polynomial is irreducible over $\mathbb F_p$. Indeed each $p$ is $-1$ modulo 3 and $v_3(p^2-1)=1$, so its order modulo $3^j$ is $m$, by successive cubing. Let $P$ have bidegree at most $(n,m)$ and centered integral coefficients. Require
$$
 P(u-1,f(u))=O(u^M),\qquad P(0,X)\equiv S_j(X)\pmod p.
$$
At $0<\lambda\le1$, $(1+y)^M S_j$ proves unrestricted attainability in this box at every $n$. No extra degree in $X$ or congruence on $n$ is required. The [uniform disk estimate](cyclotomic.md) gives
$$
 |P(0,G)|\le (n+1)(m+1)H(P)(4/3)^m4^n x^M,\qquad
 L_\lambda=\lambda\log(1/x)-\log4.
$$
If $L_\lambda>0$, then a sequence of these lifts with $m\to\infty$, $m=o(n)$ and $\log H(P)=o(n)$ proves transcendence. The endpoint retains degree $m$ modulo $p$, so its primitive part is irreducible of degree $m$ in characteristic zero. Its resultant with any fixed minimal polynomial of $G$ of smaller degree is a nonzero integer. The conjugate bound in the [moving-degree criterion](cyclotomic.md) gives its logarithm at most $-L_\lambda n+o(n)$. This includes degree one. The same conclusion holds in degree $m+1$ in $X$ upon imposing the single equation $[X^{m+1}]P(0,X)=0$.

## Exact threshold for the conformal evaluation estimate

For a reduced rational $y=a/b\ne0$ in $(-1,1)$ with $b>0$, $p\mid a$, set $c=a+b$ and $u=c/b$. Use $u=8v/(1+v)^2$ with $0<v<1$ and $A=x(1+v)^2/(1-xv)^2$. The [rational-center estimate](inverse.md) has degree-one margin $\mathcal L_\lambda(u)-\log b$, where $\mathcal L_\lambda(u)=\lambda\log(1/v)+\log A(v)$. Exactly,
$$
 \exp(\mathcal L_\lambda(u)-\log b)
 =\frac{8x\,v^{1-\lambda}}{c(1-xv)^2}.                                  \tag{1}
$$
For fixed $c$ this is strictly increasing in $v$ when $0<\lambda\le1$. If $c\ge2$ it is strictly below $8x/[c(1-x)^2]=2/c\le1$. If $c=1$ then $b\equiv1\pmod p$ and $b\ge p+1$. Its maximum occurs at $b=p+1$ because $v(1/b)$ decreases with $b$. Consequently the precise threshold within this estimate for the absence of any positive additional degree-one margin is
$$
 \lambda\le\frac{\log((p+1)/A(v_*))}{\log(1/v_*)},
 \qquad v_*=v(1/(p+1)).
$$
Already $p=2$, $\lambda=7/8$ satisfy this strictly, so do all primes $p\ge2$ at this ratio and all smaller ratios. The [replay](replay_low_contact.py) uses $x<7/40$ and $v(1/3)<1/20$ in (1) after raising to the eighth power. This threshold concerns the displayed conformal estimate. The following test works directly in the centered coefficient norm.

## Free Taylor columns have a positive height cost

For $M\le n$ put
$$
 Q_{n,M}(y)=(1+y)^M(1-y)^{n-M}.
$$
It has contact $M$ independently of $f$ and $Q_{n,M}(0)=1$. On $|y|=1$ its maximum modulus is
$$
 2^n (M/n)^{M/2}(1-M/n)^{(n-M)/2}=e^{n h(M/n)},
 \qquad h(z)=\log2+\tfrac12[z\log z+(1-z)\log(1-z)].                       \tag{2}
$$
This follows by maximizing in $\cos^2(\arg(y)/2)$. Thus the actual integral lifts $Q_{n,M} S_j$ have $H\le e^{n h(M/n)}$ for every $n,j$, improving the simple $2^M$ bound at the tabulated ratios. Orthogonality on the unit circle gives the same upper bound for the coefficient $\ell^2$ norm of $Q_{n,M}$.

There is an exact lower bound on this strategy. Among all real polynomials $B$ of degree at most $n$ divisible by $(1+y)^M$ with $B(0)=1$, the least squared coefficient $\ell^2$ norm is
$$
 \frac{(n-M)!(n+M)!}{(n!)^2}.                                               \tag{3}
$$
To prove it, use the basis $y^j(1+y)^M$, $0\le j\le d=n-M$. Its Gram matrix has entries $\binom{2M}{M+i-j}$. For the leading $k$-by-$k$ matrix its determinant is
$$
 D_k=\prod_{i=0}^{k-1}\frac{i!(2M+i)!}{(M+i)!^2},\qquad D_0=1.
$$
Indeed scale row $i$ by $(M+i)!(M+k-1-i)!/(2M)!$. The resulting entry is $(M+i)_{\underline j}(M+k-1-i)_{\underline{k-1-j}}$, a polynomial in $i$ of degree at most $k-1$, using falling factorials. Translating the $k$ consecutive evaluation points from $0,\ldots,k-1$ to $-M,\ldots,k-1-M$ preserves the Vandermonde determinant. The new matrix is lower triangular, with diagonal $i!(2M+k-1-i)!/(2M)!$ when indexed by $i=0,\ldots,k-1$. Undoing the row factors proves the formula, including zeros from out-of-range binomial indices. The constraint $B(0)=1$ fixes the first basis coefficient at 1. Minimizing over the rest gives the Schur complement $D_{d+1}/D_d$, which proves (3).

In particular every integral lift made solely from $u^M,\ldots,u^n$ times polynomials in $X$ has
$$
 \liminf \frac{\log H(P)}n\ge
 \tfrac12[(1-\lambda)\log(1-\lambda)+(1+\lambda)\log(1+\lambda)].
$$
Apply (3) to the $X^0$ coefficient, whose constant term in $y$ is nonzero modulo $p$, then divide its norm by $\sqrt{n+1}$. Stirling's formula gives the limit. More generally a subexponential-height lift cannot have a common factor $(1+y)^{\delta n}$ in all its coefficient polynomials for any fixed $\delta>0$. A lift at the proposed height must use the dependence on $f$ in its Taylor contact.

There is a further restriction on a genuinely mixed lift. Let $R_n(y)=U_n(y)/V_n(y)$ with integral $U_n,V_n$, $V_n(-1)V_n(0)\ne0$, and
$$
 m\max(\deg U_n,\deg V_n)=o(n),\qquad
 m\log\max(2,\|U_n\|_1,\|V_n\|_1)=o(n).
$$
Here the polynomial length is the sum of absolute coefficients. The polynomial $V_n^m P(y,R_n(y))$ has degree at most $n+o(n)$ and height at most $(n+1)(m+1)H(P)\max(1,\|U_n\|_1,\|V_n\|_1)^m$. Its constant term is a nonzero integer because $P(0,X)$ has irreducible primitive part of degree $m>1$ and $R_n(0)$ is rational. Formula (3) therefore forces
$$
 \operatorname{ord}_{u=0}P(u-1,R_n(u-1))=o(n)
 \quad\text{whenever }\log H(P)=o(n).
$$
In particular a successful diagonal has $\operatorname{ord}_{y=-1}P(y,1)=o(n)$. This excludes even sums of products in which every summand has at least $\delta n$ factors of positive arc contact, for fixed $\delta>0$, since each such factor vanishes at $(y,X)=(-1,1)$. In a product factorization of $P$, the sum of the factors' orders after $X=1$ specialization is $o(n)$, while their total contact with $f$ is at least $M$. Some positive-contact factor must consequently have unbounded ratio of its contact order to its order after $X=1$ specialization.

## Ruling out duals formed from rational evaluations and derivatives

Let $A_f$ denote the rational matching matrix in the true centered coefficients $y^iX^a$. Every vector $(J_{i,a})$ in this section is integral, with $J_{i,a}\equiv0\pmod p$ for $i>0$ and $(J_{0,a})_a\cdot S_j\ne0\pmod p$, where the last product uses the coefficient vector of $S_j$. Then $J/p$ represents the nontrivial type of endpoint character used in the [dual criterion](trace.md). A possible obstruction there needs exponentially small Euclidean distance to $\operatorname{im} A_f^{\mathsf T}$.

Consider real arrays whose column $a$ as a function of $i$ is a linear combination of
$$
 i^h (a_r/b_r)^i,\qquad 0\le h<t_r,
$$
for distinct nonzero reduced rationals $a_r/b_r$, $b_r>0$. Coefficients are arbitrary and may differ between $X$ columns. This space includes arbitrary fixed-order evaluations in $y$, their $y$ derivatives at these arguments, and evaluations of any $X$ derivatives there. The support and multiplicities may vary with $n$. Assume
$$
 K_n=\sum_r t_r\log(|a_r|+b_r)=o(n).
$$
For a support in the open interval put $B_p=2p+1$. For arbitrary nonzero rational support on the whole line put $B_p=2p-1$. When $1/2<\lambda<1$ and
$$
 \kappa=(1-\lambda)\log B_p-h(\lambda)>0,                                 \tag{4}
$$
every character representative $J$ within coefficientwise $e^{-\varepsilon n}$ of this space for fixed $\varepsilon>0$ satisfies
$$
 \operatorname{dist}(J,\operatorname{im} A_f^{\mathsf T})
 \ge e^{(\kappa-o(1))n}.                                                    \tag{5}
$$
The conclusion holds for any column count. The constants in (4) have strict positive margins for the three parameter and support choices in the table. A fixed finite rational support with bounded derivatives is an immediate special case.

For the proof let $T$ shift the row index forward by one and put $D(T)=\prod_r(b_rT-a_r)^{t_r}$. Its degree is $o(n)$ since $|a_r|+b_r\ge2$, and its coefficient length (sum of absolute coefficients) is at most $e^{K_n}$. It annihilates the given model columns wherever the shifts fit. Each entry of $D(T)J$ is therefore an integer of size at most $e^{K_n-\varepsilon n}<1$, hence is zero. A scalar sequence satisfying this exact recurrence on $0,\ldots,n$ has a unique expansion into the displayed sequences, with the indicated degree bounds. Indeed they are independent solutions and their initial $\deg D$ values determine the rest by the recurrence. Independence follows by applying the factors for the other distinct roots and successive differences at the remaining root. Equivalently this is the usual confluent Vandermonde basis.

Choose an $X$ column with $J_{0,a}$ a unit modulo $p$. Its exact expansion has an active annihilator given by the factors for the modes that occur, each with exponent one more than its actual polynomial degree in $i$. In the recurrence at $i=0$ all terms except its constant coefficient times $J_{0,a}$ vanish modulo $p$. Thus at least one active numerator $a_r$ is divisible by $p$. The other support points can have any residue. Multiply the active annihilator's factors except for a single copy of this selected factor, and call the resulting polynomial $C(T)$. Its degree $d=o(n)$ and coefficient length is at most $e^{K_n}$. Applying it to this column gives an exact nonzero geometric sequence $k(a_r/b_r)^i$ up to $i=N=n-d$. All entries are integers, so $b_r^N\mid k$.

The coefficient vector of $X^a C(y)Q_{N,M}(y)$ lies in $\ker A_f$ and has norm at most $e^{K_n+N h(M/N)}$, by (2) and the convolution bound. Its pairing with $J$ is exactly $k Q_{N,M}(a_r/b_r)$. In absolute value this is at least $U^M V^{N-M}$ for $U=|b_r+a_r|$ and $V=|b_r-a_r|$. Both are positive integers for the selected mode since $p\mid a_r$ and the fraction is reduced. On the whole line $U+V=2\max(b_r,|a_r|)\ge2p$. In the open interval $U+V=2b_r\ge2(p+1)$. At a fixed sum the power product has its minimum at an endpoint, by concavity of the logarithm. As $M\ge N/2$ eventually, the pairing is at least $B_p^{N-M}$. Dividing by the test vector's norm proves (5), since $N/n\to1$ and $M/N\to\lambda$. The proof uses only vectors that are genuinely Taylor matched.

The test omits the centered endpoint $y=0$, whose derivatives are arrays supported on initial rows. If such rows of order $o(n)$ are included, an active nonzero rational mode with numerator divisible by $p$ still gives (5) after incorporating the endpoint shift factors into $C$. The character itself could be carried by the endpoint rows. General dual representatives may also lie far from the rational recurrence spaces above. Existence of a subexponential-height mixed Taylor lift remains open.
