# Auxiliary-only short forms in a delayed-logarithm variant

A variant of the contact method delays the first Taylor pole of a logarithm while retaining its ordinary first derivative at the numerical endpoint. The following construction exhibits short forms in that variant which do not involve the Catalan function at all. It identifies a selection problem in an application of short-vector counting to this system. The parameters here differ from the three-variable system in [the contact theorem](contact.md).

Fix $\lambda=19/12$, let $s$ grow only after taking the large-$n$ limits below, and put
$$
 B=\lceil8H_s\rceil,\qquad m=2^{B+2},\qquad
 K_B(u)=\log(1+u^B(1-u)/m),\qquad M=\lfloor\lambda n\rfloor .
$$
Consider forms of $y$-degree at most $n$, of degree at most one in $X=f$, and degree at most $s$ in the auxiliary variable $Z$ representing $K_B$. Matching a scalar value jet means order $\ge M$ at $u=0$.

**Proposition.** For all sufficiently large fixed $s$ and all sufficiently large $n$ there are nonzero matched forms $Q(y,Z)$ independent of $X$ with $Q(0,Z)\ne0$ and $H(Q)\le\exp(2n/s)$. On the numerical endpoint branch they also satisfy, **unconditionally**,
$$
 Q(y,K_B(1+y))=O(y^{\lfloor\eta_s n\rfloor+1}),\qquad
 \eta_s=1/(8(\log m+H_s+\log16))\asymp1/\log s .
$$
In particular there are genuine nonzero endpoint polynomials even when exact positive linear contact in $n$ has been established at the other center. The statement makes no claim about a form required to involve $X$ essentially.

For the origin proof use the $(n+1)(s+1)$ integer coefficients of $Q$ only. The logarithm is bounded on $|u|\le2$ since $|u^B(1-u)/m|\le3/4$. At row index $w$ its powers of degree at most $s$ have common denominator dividing
$$
 m^{\lfloor w/B\rfloor}\prod_{j=1}^s
    \operatorname{lcm}(1,\ldots,\lfloor w/(Bj)\rfloor).
$$
Indeed in a product of logarithm terms the sum of their positive exponents is at most $w/B$, and each logarithm exponent occurs to power one in the denominator. Integral translation preserves this clearing. Its logarithm is at most $((\log m+H_s)/B)w+o_s(w)$. The real coefficients before translation have size $O_s(2^{-w})$ by Cauchy. After translation the archimedean row cost sums to $(C(\lambda)+o(1))n^2$, where
$$
 C(\lambda)=\tfrac13+(\lambda-\tfrac12)\log3-\tfrac12\lambda^2\log2.
$$
For this bound expand $(u-1)^i$ and maximize $\binom{n}{l}2^{l-w}$ for $l\le\min(w,n)$; summing the log upper bound gives the displayed expression. [PR #50, Proposition 2, row envelope](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/confluent.md)

The same box count as in the contact theorem works at every height exponent greater than
$$
 c_s^{\rm aux}=
 \frac{C(\lambda)+\frac{\lambda^2}{2B}(\log m+H_s)}
      {s+1-\lambda}.
$$
Here $\lim_{s\to\infty} s c_s^{\rm aux}=1/3+(\lambda-1/2)\log3+\lambda^2/16<1.69$. Thus $2/s$ suffices. Removing a common power of $y$ preserves matching at $u=0$ and the coefficient height, giving $Q(0,Z)\ne0$. Its evaluation on $K_B$ is a nonzero analytic germ because a logarithm of a nonconstant rational function has infinite additive monodromy. In comparison, directly using the published square-denominator cost for $f^1$ in the $2(s+1)$-column-per-$y$ full system already charges a numerator $2\lambda^2+C(\lambda)$ **before** charging auxiliary denominators. Its normalized leading height coefficient is $(2\lambda^2+C(\lambda))/2>2.8$. This last comparison is between sufficient estimates, not a lower bound on the full lattice.

To prove contact for these $X$-free forms, let $a(u)=2/(4-u)$. On $|u|\le2$ both $|a(u)|\le1$ and $|(u-1)a(u)|\le1$; the second is the disk automorphism bound after scaling $u$ by 2. The analytic function $a(u)^n Q(u-1,K_B(u))$ has supremum $O_s((n+1)H(Q))$ and a zero of order $\ge M$ at the origin. On $|y|\le1/16$, division by $a^n$ and Schwarz's bound therefore give an improvement exponent at least
$$
 \lambda\log(32/17)-\log(49/32)>1/2.
$$
At order $w$ in $y$ the endpoint denominator divides $m^w\prod_{j=1}^s\operatorname{lcm}(1,\ldots,\lfloor w/j\rfloor)$, since $u^B(1-u)=-y(1+y)^B$ is integral with zero constant term. Cauchy's coefficient bound after clearing denominators has log at most
$$
 (2/s-1/2)n+(\log m+H_s+\log16)w+o_s(n).
$$
It is negative uniformly for $w\le\eta_s n$ at large $s,n$. The cleared coefficients are rational integers, so all vanish. This obstruction applies to an inference based only on the two matching orders in the displayed variant. It does not show that forms genuinely coupling the Catalan and auxiliary variables have the same endpoint behavior.

## The denominator of the first surviving logarithmic coefficient

Consider the complete power range $1,Z,\ldots,Z^s$ at the numerical endpoint. Suppose $k(y)=\log(1+a(y))$, where $a$ is a fixed rational function over $\mathbb Q$, regular at zero with $a(0)=0$ and $a'(0)\ne0$. This includes $K_B(1+y)$ above. Outside a finite set of primes depending on $a$, the series of $a$ is integral and its linear coefficient is a unit. Fix $s$ and let $1\le m\le n$. Let $D_m$ be the least positive integer clearing **all** rational coefficients $[y^m]Q(y,k(y))$ for integer forms of bidegree at most $(n,s)$ satisfying $Q(y,k(y))=O(y^m)$. This is a universal denominator; coefficient heights of those forms are unrestricted.

For every good prime $p>\sqrt m$ with $p>s$,
$$
 v_p(D_m)=\min(s,\lfloor m/p\rfloor).
$$
For the upper bound, a logarithm coefficient through order $m<p^2$ has at most one $p$ in its denominator, and requires at least $p$ units of Taylor order to attain it. A product of $s$ such coefficients at total order $\le m$ therefore has denominator exponent at most the asserted value. For $b=\min(s,\lfloor m/p\rfloor)\ge1$ let $S_{p-1}$ be the Taylor polynomial of $k$ of degree $p-1$. It has $p$-integral coefficients, while $p[y^p]k\equiv(-1)^{p+1}a'(0)^p\not\equiv0\pmod p$ from the $p$-th logarithm term. Now
$$
 Q_p=y^{m-bp}(Z-S_{p-1}(y))^b
$$
has $y$-degree at most $m-b\le n$. Its evaluation vanishes to order exactly $m$, with leading coefficient $([y^p]k)^b$. Clearing the coefficients of $Q_p$ by a positive integer prime to $p$ gives an allowed integer form attaining exponent $b$. If $b=0$ the asserted valuation follows already from the upper bound.

Consequently $\log D_m\ge (H_s+o_s(1))m$ as $m\to\infty$, since the contribution of these primes is $\sum_{j=1}^s\sum_{\sqrt m<p\le m/j}\log p=(H_s+o_s(1))m$. The finitely many bad primes do not affect this estimate. Thus the odd-prime harmonic cost survives even after exact cancellation of every preceding coefficient, when complete logarithm powers are allowed and one uses a denominator uniform over that lattice. The witnesses may depend on $p$ and have unrestricted archimedean height. This calculation does not impose that cost on any specific short form or on a sparse selection omitting necessary lower powers.

The same leading-row conclusion holds for a layer-specific support under the following explicit condition. Take finitely many rational Taylor germs $k_{a,j}$ of logarithms of rational functions equal to 1 before taking the logarithm at the endpoint. Allow the constant layer and, at each $1\le a\le s$, terms $y^i k_{a,j}(y)^a$, $0\le i\le n$. The different layers can use different logarithms. At the prime under study assume every included logarithm has integral argument series, and at least one in each layer has a unit linear coefficient in its argument. In particular this holds at all sufficiently large primes if each layer contains such a germ with a nonzero rational first derivative. More generally the proof works for the periodic rational primitives used in Frobenius-class designs whenever all logarithm substitutes have denominator exponent at most one through $m<p^2$, no pole below order $p$, and at least one in every layer has a pole of exact exponent one at order $p$. For instance a primitive of a rational Taylor series integral at $p$ has denominators dividing its Taylor indices.

Write $e_r=\min(s,\lfloor r/p\rfloor)$ for $0\le r\le m$. Every row of the full matrix of Taylor coefficients through degree $m$ is integral after multiplication by $p^{e_r}$. Select one column for each $r$. For $a=e_r>0$ choose an active member $k_{a,j}$ of that layer, and use $y^{r-ap}k_{a,j}^a$. For $a=0$ use $y^r$. Each $y$-degree is nonnegative and at most $m\le n$; the selected columns are distinct. If instead the selected **column** indexed by $r$ is multiplied by $p^{e_r}$, every entry becomes integral because each individual factor has denominator exponent at most one through $m$. Moreover $p k_{a,j}$ has first unit coefficient at order $p$, so the scaled column has first unit at row $r$. The column-scaled square minor is triangular modulo $p$ with unit diagonal. Its determinant is therefore a unit. Scaling the **rows** of the original minor by the same powers $p^{e_0},\ldots,p^{e_m}$ produces the same determinant; this row-scaled matrix is likewise integral and invertible over $\mathbb Z_{(p)}$. Solve this last system exactly for the unit vector of the final row. On unscaling, the resulting rational input, regular at $p$, has all earlier *exact* Taylor coefficients zero and last coefficient $p^{-e_m}$. Clearing its denominators by an integer prime to $p$ gives an actual integer input attaining the exponent. This proves the full local lower bound for each prime satisfying the activity assumptions. If these hold at every sufficiently large prime, the same sum yields $(H_s+o_s(1))m$. No claim on the height of that input enters this argument.

## A subsequence obstruction for the quadratic first-row test

In the case $d=2$, the first-row comparison (D1) from [the capacity analysis](delayed-capacity.md) uses two rational coefficients. At the first nonzero row of the component series, after clearing rational denominators, the value under test is $A+B G$ for integers $A,B$ not both zero. A hypothetical quadratic norm supplies $|A+B G|\gg_G 1/\max(1,|A|,|B|)$ at all heights. **The same exponent, uniformly in every possible row and form, is already available on an unbounded sequence of indices using irrationality alone.**

More precisely, fix the degrees and all auxiliary parameters before $n\to\infty$. Suppose that every possible first surviving row below the desired contact order, in every allowed form at index $n$, would give integers not both zero satisfying
$$
 \max(1,|A|,|B|)\le e^{(\kappa+o(1))n},\qquad
 |A+B G|\le e^{(\kappa-\gamma+o(1))n},
 \qquad \kappa>0,\quad \gamma>2\kappa .                        \tag{3}
$$
Here both errors are uniform in the candidates, and the displayed height and smallness estimates use the actual analytic branch and rational clearings, without an algebraicity assumption. For example, in (D2) with $d=2$, $C_1>0$ and a common archimedean cost $B_0$, one may take $\kappa=h+B_0+C_1\tau$ and $\gamma=\lambda g$ **when** the full strict inequality holds. The relaxed version which drops $B_0$ alone need not imply (3).

For any real irrational $\xi$ there are reduced rationals $p/q$ with $q\to\infty$ and $|\xi-p/q|<1/q^2$, by continued fractions. For these $q$, every nonzero integer pair with $\max(|A|,|B|)\le q/2$ has
$$
 |A+B\xi|\ge1/(2q).
$$
Indeed $Aq+Bp$ is a nonzero integer: if it vanished, coprimality would imply $q\mid B$ and hence $B=A=0$. Subtracting the approximation error loses at most $|B|/q^2$. This argument applies to the actual real $G$ because the September 2026 irrationality theorem concerns precisely the alternating odd-square series. The referenced formal scope was checked; this contribution did not rerun its kernel or comparator. [OpenAI, *Catalan’s constant is irrational*, 24 September 2026](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf) · [Pinned comparator scope](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/005.md)

Choose $0<\epsilon<\gamma-2\kappa$ and $n=\lfloor\log(q/2)/(\kappa+\epsilon)\rfloor$. The first bound in (3) places every candidate below $q/2$ for large $q$, and the second is strictly less than $1/(2q)$. This contradiction excludes all the candidate rows simultaneously on an unbounded sequence of actual $n$, without assuming $G$ quadratic. The argument also works if the height/smallness estimates are available only on a set with bounded gaps: choose an available index within a bounded distance below the displayed integer. It gives no guarantee on a prespecified sparse sequence.

Thus, when nonzero forms exist at every sufficiently large index, an endpoint contradiction which uses the quadratic hypothesis **only** through this strict-margin test and subsequently uses only the resulting coefficientwise contact cannot work at all those indices: the same inference would contradict the existing forms on the unconditional subsequence. This observation does not transfer a statement that uses the specific minimal polynomial, its conjugates or a genuinely all-index conclusion beyond row vanishing at the selected indices. Nor does it apply unchanged to three or more powers of the Catalan value. The cubic-system return theorem uses the algebraic graphs associated with an actual putative minimal polynomial and is outside the two-coefficient transfer above.
