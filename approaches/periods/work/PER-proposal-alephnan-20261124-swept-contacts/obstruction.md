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
