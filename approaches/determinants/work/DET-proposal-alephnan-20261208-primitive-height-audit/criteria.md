# Height thresholds and the prime mass they require

## Conditional analytic input

Let \(G=L(2,\chi_{-4})\) for the primitive odd character of conductor four, and \(P_n\) be the positive-leading primitive specialization in the [band theorem](band.md), with \(H_n=\|P_n\|_1\). Make the following two assumptions explicitly.

1. The selected contact solution gives \(P_n(G)\ne0\) at each index used. #38 states rational kernel uniqueness and this nonvanishing in §2. [#38, submitted head af6d32c31100d385f2724ba8c069b1099d35a5d0](https://github.com/alephnan/CatalanTranscendence/blob/af6d32c31100d385f2724ba8c069b1099d35a5d0/approaches/periods/work/PER-proposal-alephnan-20261124-hermite-normality/kernels.md)
2. The exact normalized rate for this same family is \(\log(|P_n(G)|/H_n)=-2\Lambda n+o(n)\), with \(\Lambda=-\tfrac94\log(\sqrt[3]2-1)=3.031599033741114\ldots\). This is equation (25) in #95. Both source packages have archival status. Their internal analysis was not independently validated here. [#95, submitted head 8f99afcdfd32b2a2a2ed98eee70ab4a94c006bc8](https://github.com/alephnan/CatalanTranscendence/blob/8f99afcdfd32b2a2a2ed98eee70ab4a94c006bc8/approaches/periods/work/PER-proposal-alephnan-20261128-hermite-arithmetic/dual.md)

**Exact degree two.** The score satisfies
\[
 \frac1n\log(H_n|P_n(G)|)=2\left(\frac{\log H_n}n-\Lambda\right)+o(1).
\]
A strict \(\liminf \log H_n/n<\Lambda\) gives a subsequence with score tending to zero. DET-0001 excludes exact degree two because the actual degrees are bounded by two and the evaluations are nonzero. Any subsequence with scores tending to zero must satisfy \(\limsup\log H_n/n\le\Lambda\). Equality can depend on the subexponential factor. [DET-0001 review](det-review.md)

**All degrees.** For a real algebraic \(\xi\) of degree \(d\), Schmidt's theorem gives \(w_k(\xi)=\min(k,d-1)\). Here \(w_k\) is defined using infinitely many distinct integer polynomials of degree at most \(k\) with nonzero value and coefficient-maximum height. For any \(\epsilon>0\), all sufficiently large such polynomials satisfy \(|P(\xi)|>H_\infty(P)^{-\min(k,d-1)-\epsilon}\). Since \(H_\infty(P)\le H(P)\le3H_\infty(P)\) at degree at most two, one may use the \(\ell^1\) norm in the lower bound. This theorem includes reducible polynomials and repeated factors. [Bugeaud–Evertse, definition and equation (1.1), p. 334](https://journals.sns.it/index.php/annaliscienze/article/download/174/167/393#page=2)

Along indices on which both assumptions hold, \(H_n\to\infty\). A bounded subsequence would repeat an integer triple with a fixed *positive* normalized absolute value. Thus every unbounded subsequence has infinitely many distinct witnesses. Constant specializations have normalized absolute value one and occur only finitely often under these assumptions. For \(\xi=G\) algebraic, the rate would imply
\[
 (1+\min(2,d-1)+\epsilon)\frac{\log H_n}{n}\ge2\Lambda+o(1).
\]
Take the lower limit then \(\epsilon\downarrow0\). The resulting lower bound is \(2\Lambda/\min(d,3)\). Hence a strict \(\liminf\log H_n/n<2\Lambda/3=2.021066022494076\ldots\) would prove transcendence for arbitrary degree-at-most-two specializations. This also covers rational \(\xi\) directly. It requires no irreducibility of the \(P_n\).

On a subsequence consisting of linear or reducible quadratic polynomials, the stronger all-degree cutoff is \(\Lambda\). For primitive \(P=LM\) with integer linears, Gauss's lemma permits primitive factors up to sign. Both values at \(\xi\) are nonzero, even if the factors repeat. Schmidt's \(k=1\) estimate, after absorbing finitely many small factors into a positive constant, gives a lower bound \(c\|L\|_1^{-\min(1,d-1)-\epsilon}\) for each linear value. Since \(\|L\|_1\le\sqrt2|L(i)|\), one has \(\|L\|_1\|M\|_1\le2|P(i)|\le2H(P)\). Multiplication gives the subsequence floor \(2\Lambda/\min(d,2)\) under algebraicity. A linear specialization uses the single-factor estimate. For negative-discriminant integer quadratics the elementary identity \(4cP(G)=(2cG+b)^2+|\operatorname{disc}P|\) gives \(H(P)|P(G)|\ge1/4\) at every index.

## Necessary prime mass

Write \(\Omega_n=\{3\le p\le2n+1:p\text{ prime}\}\), \(L=L_n\), \(\tau_p=v_p(d_n)\). Define the effective loss
\[
 E'_{k,n}=\sum_{p\in\Omega_n\setminus L}\min(k,\tau_p)\log p
          +\sum_{p\in L}\min(k,(\tau_p-2)_+)\log p,\qquad k=2,4.         \tag{5}
\]
This counts only the cancellations that can erase guaranteed primitive powers. It differs from the earlier capped gcd mass by explicit nonnegative lower-band terms. The definition of the actual gcd also accounts for any prime factors at 2 or above \(2n+1\).

For each fixed proportional lower cutoff, the coefficient filtration outside the chosen band follows directly by residue classes. Taking the lower limit in the index before sending that cutoff to zero gives the following arithmetic bounds on the indicated types of indices. [Complementary filtration and limiting argument](filtration.md)
\[
 \log H_n\ge8n-E'_{4,n}-o(n)\quad(c_n\ne0),\qquad
 \log H_n\ge4n-E'_{2,n}-o(n)\quad(b_n\ne0).                              \tag{6}
\]
The input #102 proves a stronger moving window. The proof here establishes the fixed-proportion bounds that (6) needs. [#102, submitted head ac867b67a4b908d31844d56b048a3b2171fc8230, Theorem 1](https://github.com/alephnan/CatalanTranscendence/blob/ac867b67a4b908d31844d56b048a3b2171fc8230/approaches/periods/work/PER-proposal-alephnan-20261128-hermite-height/prime-filtration.md) · [Prime number theorem](https://dlmf.nist.gov/25.16.E3)

If \(\log H_n/n\le T-\eta\) at unbounded indices, \(\eta>0\) fixed, the corresponding necessary bounds are the following constants **plus** \(\eta-o(1)\).

| Target \(T\) | Exact quadratics, \(E'_4/n\) | Linear drops, \(E'_2/n\) |
| --- | ---: | ---: |
| \(\Lambda\) | \(8-\Lambda=4.968400966258\ldots\) | \(4-\Lambda=0.968400966258\ldots\) |
| \(2\Lambda/3\) | \(8-2\Lambda/3=5.978933977505\ldots\) | \(4-2\Lambda/3=1.978933977505\ldots\) |

For the score tending to zero alone at the resultant boundary one sets \(\eta=0\) in this necessary limiting test. The inequalities in (6) are one-sided. Even enough gcd mass gives no upper estimate on the actual primitive norm.

For \(S\subseteq\Omega_n\), put \(M_j(S)=\sum_{p\in S,\ \tau_p\ge j}\log p\). The **exact** layer identity is \(E'_k=\sum_{j=1}^k M_j(\Omega_n\setminus L)+\sum_{j=3}^{k+2} M_j(L)\). Outside \(L\), \(\min(4,\tau)\le2+2\mathbf1_{\tau\ge3}\). Inside \(L\), \(\min(4,(\tau-2)_+)\le2\mathbf1_{\tau\ge3}+2\mathbf1_{\tau\ge5}\). Since the outside mass is \(5n/3+o(n)\), any qualifying exact-quadratic subsequence must satisfy
\[
 \frac{M_3(\Omega_n)+M_5(L)}{n}
 \ge\frac73-\frac T2+\frac\eta2-o(1).                                      \tag{7}
\]
The two thresholds here are \(0.817533816462\ldots\) and \(1.322800322086\ldots\) before the margin. Cube primes in \(L\) carrying a fifth power count twice as specified by (7). A separate necessary inequality is \([M_3(\Omega_n\setminus L)+M_5(L)]/n\ge2-T/2+\eta/2-o(1)\), obtained by allowing two layers freely everywhere. For linear drops the corresponding ordinary-prime condition is \([M_1(\Omega_n\setminus L)+M_3(L)]/n\ge2-T/2+\eta/2-o(1)\). These are joint mass constraints. No positive amount of fifth-power mass in \(L\) follows without information about the complement.

**Quantitative missing estimate.** An eventual upper bound \(M_3(\Omega_n)+M_5(L)\le(7/3-\Lambda/2-\delta)n\) on *all* exact-quadratic indices for some fixed \(\delta>0\) would rule out a vanishing quadratic resultant score on those indices under the stated inputs. Replacing \(\Lambda\) by \(2\Lambda/3\) gives the analogous obstruction to that strict universal height test. Linear drops require their own two-layer bound. The rank theorem bounds the dimension of each residual space. It allows a single surviving direction to make the actual gcd lose powers. The prime-index ray and the finite lifts do not bound this weighted exception set. The full height liminf remains open.
