# Exact controllable dyadic precision and the least primitive real denominator

Continue with the single sequence in [Proposition 1](real.md) and [Theorem 2](dyadic.md). Even though the raw cutoff at \(n=2^t\) gives exactly \(t\) dyadic bits, one can prescribe **any** number of bits using only two consecutive ordinary cutoffs. The real error keeps its original exponential order.

**Theorem 3.** For every sufficiently large \(n=2^t\) and every integer \(k\ge1\), there are explicit nonnegative integers \(x<y\) such that
\[
 s_{n,k}=\frac{yC_n+x c_{n+1}}{yA_n+x a_{n+1}},\qquad
 v_2(s_{n,k}-1)=k,\qquad
 0<G-s_{n,k}\asymp 2^{-n}n^{-3/2}.                                   \tag{9}
\]
The real implied constants are independent of both \(n,k\). With \(s=p/q\) reduced and \(q>0\), both integers are odd and the height equals \(q\) for all these large indices. These explicit representatives obey
\[
 \log_2 q\le (5/\log 2-1)n + k+o(n),                                \tag{10}
\]
with an additive constant absorbed in the uniform \(o(n)\).

In fact \(v_2(A_n)=n-1\), \(v_2(a_{n+1})=n-2\), and \(v_2(A_{n+1})=n-2\) by (2) and (4). Define
\[
 \alpha=(C_n-A_n)/2^{n-2},\qquad \beta=(c_{n+1}-a_{n+1})/2^{n-2}.
\]
Now \(v_2(\alpha)=t+1\), and \(\beta\) is a unit. Indeed \(r_{n+1}\to r_1=14/15\) in the dyadics, so \(r_{n+1}-1\) is a unit for large \(t\). Thus \(\alpha+\beta=A_{n+1}(r_{n+1}-1)/2^{n-2}\) is also a unit. Set \(y=2^{k+2}+1\) and let \(x\) be the least nonnegative residue solving
\[
 y\alpha+x\beta\equiv 2^{k+1}\pmod {2^{k+2}}.
\]
All quantities for this congruence are rational with odd denominator. In particular \(4\mid x\) and \(x<y\). The combined denominator has valuation exactly \(n-1\), and its difference from the combined numerator has valuation exactly \(n+k-1\). This proves the dyadic equality. As \(0\le x/y<1\) and \(A_n,A_{n+1}>0\), the real quotient lies between \(r_n,r_{n+1}\). The signed real error estimate now follows from (1) at both ends.

The direct representatives in this construction satisfy the [uniform odd-prime lower bound](simultaneous-poles.md), which prevents a successful fixed-power test at every precision. The minimization below ranges over all rational parameters.

For (10), write \(L_v=\operatorname{lcm}\{d\le v:d\text{ odd}\}\). At each odd prime the denominators of the coefficients \(a_i,b_i\) divide \(L_{2i+1}\) and \(L_{2i+1}^2\), respectively, by the finite difference definitions. In each product \(a_i b_j\), \(i+j\le n+1\), any odd prime power contributing to both layers is at most \(\min(2i+1,2j+1)\le n+2\). Hence \(D_n=L_{2n+3}^2 L_{n+2}\) clears all odd denominators of the four rationals in (9). Indeed, for a prime \(p\), if the maximal available powers in the two input lcms have exponents \(e_i,e_j\), then \(e_i+2e_j\le 2\max(e_i,e_j)+\min(e_i,e_j)\). The two combined coordinates are integral after multiplying by \(D_n/2^{n-1}\), using their exact dyadic valuations. In the real metric they have size \(O(2^k)\) before that multiplication. Since \(\log L_v=v+o(v)\) by the prime number theorem, the claimed primitive upper bound follows. [Chebyshev form of the prime number theorem](https://dlmf.nist.gov/25.16#i)

## Optimizing over all rational interpolation parameters

For large \(n\) the two real cutoffs are distinct and below \(G\), with \(r_{n+1}>r_n\). Any rational between them is realized by a rational parameter \(0\le x/y\le1\): the rational linear fractional map in (9) maps the interval onto this interval bijectively. Its inverse is rational. In particular the following optimization returns actual integral interpolation coefficients after a common scaling.

Put
\[
 I=[l,h]=[(1-r_{n+1})/2^k,(1-r_n)/2^k].
\]
Then an interpolated rational with **exact** precision \(k\) has the form \(1-2^k a/q\) with \(a/q\in I\), \(a,q\) odd and coprime, \(q>0\). Let \(q_{n,k}\) denote the least such denominator. The first positive odd denominator with any positive odd numerator in \(I\) is already primitive, since a common odd factor could be removed. Taking an odd \(q>2/(h-l)\) suffices, giving the uniform bound
\[
 \log_2 q_{n,k}\le n+k+\tfrac32\log_2 n+O(1).                       \tag{11}
\]
This sharper exponent for the primitive height uses a possibly larger pair of interpolating coefficients than (10).

There is a constructive boundary where the actual two-place product has constant order. Set \(k=\lceil n+\tfrac32\log_2 n+C\rceil\) for a sufficiently large fixed \(C\). The interval
\[
 \left[\frac{2^k}{1-r_n},\frac{2^k}{1-r_{n+1}}\right]
\]
has length bounded below by a constant times \(2^{k-n}n^{-3/2}\) by (1) and the ratio of successive errors. Choosing \(C\) makes that length greater than 2. Choose an odd denominator inside it and put \(a=1\). Then \(q\asymp 2^k\), \(v_2(s-1)=k\), and \(q^2|s-G|\,|s-1|_2\asymp1\). Conversely every interpolant of exact precision \(k\) has \(q\gg 2^k\), since \(2^k\mid p-q\ne0\) and \(|s-1|\asymp1\) in the real metric. In particular \(k\ge (1-o(1))n\) cannot yield a fixed-power saving in the two-place product. For \(0<k/n<1\), a fixed saving in \(2\log_2 q_{n,k}/(n+k)\) below 1 along an unbounded sequence would prove that the **real** \(G\) is transcendental. The local number 1 is rational. The existence of such an unbounded improvement is open.

For the exact finite minimum, write \(l=L/D,\ h=U/V\) in lowest terms. The number of pairs with odd denominator \(2j+1\le Q\) is the difference of the two floor sums
\[
 \sum_{j=0}^{\lfloor (Q-1)/2\rfloor}
 \left(\left\lfloor\frac{(2j+1)U+V}{2V}\right\rfloor
      -\left\lfloor\frac{(2j+1)L+D-1}{2D}\right\rfloor\right).
\]
These count odd numerators at most the upper endpoint and strictly below the lower endpoint, respectively. Euclidean division computes each floor sum with integer arithmetic. Doubling, then binary search for the first positive count certifies the least denominator over the entire interval. The [finite implementation](interpolate.py) also verifies its rational parameter, the primitive polynomial and the exact dyadic valuation. These optimized examples are one-sided rational approximations; searching finite intervals alone gives no theorem about their limiting exponent.

## How restrictive is a fixed-power improvement?

Let $\theta=1/(1-G)$ and use the representation $s=p/q=1-2^ka/q$ with $a,q$ positive odd. Write $D=2^ka$. There is an exact real identity
\[
 q^2|s-G|\,2^{-k}
  =\frac{q}{\theta 2^k}\,|D\theta-q|.
\]
For these intervals $q\asymp D$, so the product is comparable to $a\,|D\theta-q|=D|D|_2\,|D\theta-q|$. This identifies a multiplicative approximation problem with an odd nearest-integer constraint when the right side is small. In particular the real sufficient test demands a **fixed power** of height; a product merely tending to zero can decay too slowly for that implication.

The strength of this restriction has an elementary metric check. For a variable real target $\xi$ in any fixed compact subinterval of $(0,1)$, the set of targets for which infinitely many primitive odd pairs with $0<p<q$ satisfy
\[
 q^2|\xi-p/q|\,2^{-v_2(q-p)}<q^{-\epsilon}
\]
has Lebesgue measure zero for every fixed $\epsilon>0$. For large $q$ we count the approximants with $0<p<q$, as in the construction, so $2^k\le q$. At a given $q$ there are at most $q/2^k+1$ admissible numerators with precision $k\le\log_2 q$. Each cuts out an interval of length $2^{k+1}q^{-2-\epsilon}$. Summing over $k$ and $q$ gives a convergent sum $O_\epsilon(\sum_q (1+\log q)q^{-1-\epsilon})$. The first Borel–Cantelli lemma yields the assertion. Thus achieving the sufficient condition would also distinguish $G$ from almost every real target in this specific approximation problem.
