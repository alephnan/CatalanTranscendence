# An additional integer forced by weight two

Use the [moment rows](local.md), let $m$ be even and let $\mathcal J_m=\{b:m/3\le b\le m/2\}$. Suppose integers $|z_b|\le T_m=2^{\lfloor m/8\rfloor}$ satisfy
$$
             \sum_b z_b P_b\equiv L^2\pmod{2L^2}.                   \tag{4}
$$
Set $u_*=\sum z_b U_b$, $p_*=\sum z_b P_b/L^2$, and $R_s=\sum z_b t_b A_s$. Then $p_*$ and $u_*$ are odd since every $P_b,U_b,L$ is odd. We have $R_2=p_*/2$. All local divisibility claims below concern the actual sum at both weights with these same coefficients.

**Theorem 1.** Every solution of (4) at sufficiently large even total satisfies
$$
 \log|u_*|\ \ge\ (2\log2-2/3-o(1))m.                               \tag{5}
$$
In particular the proposed real-only condition $|2u_*|\le e^{3m/5}$ is impossible at all sufficiently large totals. If the support also satisfies $|b/m-1/2|\le\epsilon_m$ with $\epsilon_m\to0$, then
$$
 d=-1+\pi/4+\tfrac12\log2,\qquad
 \log|u_*|\ \ge\ (2\log2-d-o(1))m.                                 \tag{6}
$$
In this case an explicitly described set of primes dividing $u_*$ has total logarithm at least $(1-d-o(1))m$. The bounds in (6) hold with an additional loss tending to zero as $\epsilon\downarrow0$ for fixed support widths $|b/m-1/2|\le\epsilon$. For a simpler explicit bound at any fixed $0<\epsilon<1/6$ one can replace $d$ in the first bound by $1/2+\epsilon$. We impose the coefficient budget only to control the real linear error. The parity and prime divisibilities hold for arbitrary integer coefficients satisfying (4).

## The real and dyadic size of the first weight

The two real errors on the whole band satisfy $|\beta(s)-A_s/B|\le\exp(-3h(b/m)m/2+o(m))$ for $s=1,2$. Here $\beta(1)=\pi/4$, $\beta(2)=G$, $2.21<h(b/m)<2.246$ and $\log U_b/m\le h(b/m)+\log2-1/3+o(1)$. The first-weight contour is the same as the published uniform upper bound with its derivative of the Mellin transform replaced by the transform itself. Both contours have the same exponential upper bound in this band. Every ratio here lies in the conjugate-saddle regime $2-\sqrt3<b/m$, including $b/m=1/2$. Summing over at most $m$ coefficients yields
$$
 |R_1-\tfrac{\pi}{4}u_*|+|R_2-G u_*|\le e^{-(0.65+o(1))m}.        \tag{7}
$$
In particular $R_1\ne0$ eventually, as $u_*$ is an odd integer. [Multiindex real bounds (1), (3)–(5), and uniform argument for (15)](https://github.com/alephnan/CatalanTranscendence/tree/c07c35fd2435512d21271c926a62ec5d5ebe7a9f/approaches/periods/work/PER-proposal-alephnan-20261125-multiindex-rates)

We also have $v_2(R_1)\ge2m-O(\log(m+2))$ uniformly. For completeness apply the weight-one argument of the simultaneous forms to unequal indices. Put $Jf(x)=\sum_{h\ge0}(-1)^h2^{-h-1}\Delta^h f(x)$ and $T(x)=\prod_{j=0}^m(1+2x+2j)^{-1}$. The Mellin partial fractions and translation identity for $J$ give
$$
 -A_1/B=J\big[C_0\binom xa\binom xb T(x)\big]\big|_{x=0},\qquad
 C_0=2^m m!/B .
$$
The sign follows from the identity $\beta_2(1)=0$ in PR 62. The valuation of $C_0/(a!b!)$ is $m+v_2(m!)$. After extracting this factor the product of the two falling factorials is an integral polynomial of degree $m$. On integral polynomials of degree $k$, $J$ loses at most $1+\lfloor\log_2(k+1)\rfloor$ bits since every coefficient of $\Delta^h$ on integral polynomials is divisible by $h!$. Indeed the latter follows by applying the Stirling identity to each expanded monomial. The coefficient of $x^j$ in $T$ has valuation at least $j$, so the total loss is $O(\log(m+2))$. We obtain
$$
 v_2(A_1/B)\ge m+v_2(m!)-O(\log(m+2))=2m-O(\log(m+2)).
$$
As every $U_b$ is odd, this applies to the sum. The convergence and identity for $J$ are precisely the weight-one case of (7)–(8) of that derivation with the two separate falling factorials. [PR 62, (5)–(8)](https://github.com/alephnan/CatalanTranscendence/blob/b8f95118090fa3b7cd072e4b0402d2b24a2580f2/approaches/periods/work/PER-proposal-alephnan-20261125-simultaneous-forms/dyadic.md)

## What the second weight forces at odd primes

For every $p>2m/3$ dividing $L$ there is just one odd multiple of $p$ among $1,3,\ldots,2m-1$, namely $p$. The total coefficient $E_j=\sum_b z_b t_b(-1)^j\sum_{k>j}w_b(k)$ at moment $2j+1$ is integral at all odd primes by content removal. Writing $R_s=\sum_j E_j/(2j+1)^s$, the integrality of $R_2=p_*/2$ forces $v_p(E_{(p-1)/2})\ge2$. Hence $R_1$ is integral at $p$. Its odd denominator always divides $L$. Removing this complete prime interval leaves odd denominator at most $\exp((2/3+o(1))m)$ by the prime number theorem. Higher prime powers beyond their first powers contribute $o(m)$ to $\log L$. The nonzero $R_1$ is therefore at least $\exp((2\log 2-2/3-o(1))m)$ in absolute value. Equation (7) gives (5). [Prime number theorem for Chebyshev functions](https://dlmf.nist.gov/27.12)

For $|b/m-1/2|\le\epsilon<1/6$ and $(1/2+\epsilon)m<p<2m/3$, every part is below $p$ and above $p/2$. Also $m=p+u$ with $u>h$. The equalities at the endpoints, if present, affect $O(\log m)$ logarithmic mass. In case 2 of the [digit lemma](local.md) the high direction is
$$
 Z_1(1;0,0)=(2,\,1+2/3,\,1+8/9)=(2,\,5/3,\,17/9).
$$
For $p>17$ its last coordinate is a unit. For the combined row $p^2R_2$ vanishes modulo $p$. All low coefficients, including the unit factors from each row normalization, therefore sum to zero modulo $p$. Both $u_*$ and $pR_1$ vanish modulo $p$. This clears the entire extra interval from the first-weight denominator and proves the fixed-width estimate. In particular every band with $\epsilon$ sufficiently small forces a height exponent at least $2\log2-1/2-\epsilon$. This exceeds the diagonal Roth allowance $h(1/2)/2-\log2+c(1/2)-(\log2)/8=0.78\ldots$ from the individual first-order real estimates. The two-pole calculation was also obtained independently in the concurrent multiindex investigation.

For the all-quotient refinement, first fix an integer $K\ge2$ and consider $m/K<p<m$. Write $M=\lfloor m/p\rfloor$, $x=u/p$. Discard intervals of arbitrarily small fixed widths around $x=0,1/2,1$ for each of these finitely many $M$. As $b/m\to1/2$ uniformly on the active support, the quotients of both parts by $p$ are $\lfloor M/2\rfloor$ off those intervals, and both low digit ratios tend uniformly to the same value there:
$$
 \frac{i}{p},\frac{j}{p}=\begin{cases}
 x/2+o(1),&M\text{ even},\\
 (1+x)/2+o(1),&M\text{ odd}.
 \end{cases}
$$
Here the two errors are separate; their sum is zero. For odd $M$ both low digits exceed $h$. If $x>1/2$, case 2 gives only $Z_1(M;\lfloor M/2\rfloor,\lfloor M/2\rfloor)$. If $x<1/2$, case 3 after removal of the common prime gives only the corresponding $Z_1(M-1;\lfloor M/2\rfloor,\lfloor M/2\rfloor)$. For even $M>0$ and $x<1/2$, case 1 gives only $Z_0(M;M/2,M/2)$. In each of these regimes one high direction works for every active row. Its last coordinate is a positive fixed rational, hence is a $p$-unit eventually for these finitely many $M$. The same argument as at the two poles proves $p\mid u_*$ and integrality of $R_1$ at every prime in these regimes.

The remaining intervals below $m$ have $M=2j\ge2$ and $x>1/2$. Their total logarithmic prime mass divided by $m$ tends to
$$
 \sum_{j\ge1}\left(\frac1{2j+1/2}-\frac1{2j+1}\right)
 =2\int_0^1\frac{dt}{(1+t)(1+t^2)}-1
 =-1+\frac\pi4+\frac{\log2}{2}=d .
$$
For precision, apply the prime number theorem first at fixed $K$ and fixed deleted widths, shrink the widths, and then let $K\to\infty$. Primes below $m/K$ have logarithmic mass $O(m/K)$ and all higher prime powers account for $o(m)$. The same argument with a fixed sufficiently narrow support interval works at fixed deleted widths, then letting its width shrink. Thus the odd denominator of $R_1$ has logarithm at most $(d+o(1))m$, and the proved prime divisor of $u_*$ has logarithm at least $(1-d-o(1))m$. Combining with the dyadic valuation and (7) proves (6). Further cancellations at the unclassified primes are allowed.
