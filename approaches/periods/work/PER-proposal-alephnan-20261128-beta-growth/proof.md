# Recovering the conductor-four beta values from primitive denominator cancellations

Let \(q_n\) be the positive reduced denominator of the vertical WZ endpoint \(R(n,0)\) for the real Catalan constant. It is computed with rational arithmetic. For \(n\ge1\) define
\[
 B_n=\binom{2n}{n},\qquad L_n=\operatorname{lcm}(1,\ldots,4n+1),
 \qquad S_n=\frac{B_nL_n^2}{q_n}.
\]
The integer \(S_n\) measures the surplus in the explicit common denominator, including the prime 2. Its integrality follows from the partial-fraction identity (4) for \(R(n,k)\) with \(k=0\). [PR #100, clearing and primitive normalization](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/height.md)

For a fixed integer \(s\ge2\) and a positive integer \(A\), put
\[
 {\cal T}_s(A)=\prod_{p\mid A}p^{\,p^{s-1}v_p(A)},\qquad
 W_s(A)=\log{\cal T}_s(A)=\sum_p p^{s-1}v_p(A)\log p,\qquad
 M_{s,n}=B_n^{\,2^s-1}S_n^2 .                                        \tag{1}
\]
All of the numbers inside the logarithms are positive integers. Write \(\beta(s)=L(s,\chi_{-4})=\sum_{j\ge0}(-1)^j/(2j+1)^s\).

**Theorem.** For every fixed integer \(s\ge2\),
\[
 \liminf_{n\to\infty}\frac{W_s(M_{s,n})}{n^s}=\frac{4^s}{s}\beta(s). \tag{2}
\]
For every \(\delta>0\), at most \(O_{s,\delta}(\log(2X))\) positive integers \(n\le X\) make the expression on the left inside the limit differ from the right side by at least \(\delta\). Moreover the dyadic-block products have an ordinary limit. For \(D_{s,N}=\sum_{N<n\le2N}n^s\),
\[
 \lim_{N\to\infty}
 \frac{s}{4^sD_{s,N}}\log\!\left(\prod_{N<n\le2N}{\cal T}_s(M_{s,n})\right)
       =\beta(s).                                                       \tag{3}
\]
In particular the left side at \(s=2\) recovers \(G\) using binomial coefficients, least common multiples and the *actual* reduced denominators of rational approximants. The complete sequence of these blocks converges unconditionally. The [adjacent-gcd theorem](adjacent.md) also gives an ordinary limit one row at a time.

## 1. The surplus prime exponents at the vertical ray

With \(x=p/n\), set \(y=1/x\). Apart from endpoints of jumps, define
\[
 d(x)={\bf1}_{\{y\}\ge1/2},\qquad
 b(x)={\bf1}_{1/2\le\{y\}<3/4}\quad(0<x\le4).
\]
Fix \(\epsilon>0\). On \(\epsilon n<p\le4n\), the exponent in \(B_n\) is exactly \(d(p/n)\) for large \(n\), by Legendre's formula since \(p^2>4n+1\). The exponent in \(L_n\) is one. The WZ height theorem uses an upper cell exponent \(w=2+d c\) for \(q_n\), where \(c={\bf1}_{\{1/2\}+\{2y\}\ge1}\) on the vertical ray. Therefore the surplus exponent allowed after all those prime powers survive is \(2+d-w=d(1-c)=b(x)\). The no-carry congruence gives the upper cell bound including primitivity, and the carry case gives an upper bound even when actual cancellation occurs. Finitely many endpoint primes may be omitted at total log cost \(O_\epsilon(\log(n+2))\), or one may work inside the continuity intervals throughout and shrink their omitted neighborhoods. The possible prime \(4n+1\) costs \(O(\log n)\) before weighting.

For clarity, let \(w_p\) be the prime-cell exponent with the exact integer carry convention for the row. On the retained primes \(v_p(q_n)\le w_p\), so
\[
      v_p(S_n) = (2+d-w_p)+[w_p-v_p(q_n)],\qquad w_p-v_p(q_n)\ge0 .
                                                                         \tag{4}
\]
Away from the jump endpoints the first summand is \(b(p/n)\). At \(k=0\), odd \(p\) gives the same carry rule as \(\{2n/p\}\ge1/2\), since \(y\) in the discrete carry formula is \((p-1)/2\) and the fractional part of \(2n/p\) is a multiple of \(1/p\). Conditions on a boundary can also be removed at \(O_\epsilon(\log n)\) cost by divisibility of bounded integer multiples of \(n\) or \(4n+1\). [Cell bounds, prime number theorem and scalar logarithmic exception theorem](https://github.com/alephnan/CatalanTranscendence/blob/5d033f395d29b8af61931069b24f7f431194e273/approaches/enclosures/work/ENC-proposal-alephnan-20261128-carry-cancellation/proof.md)

We give the argument that the scalar exception bound controls the prime-weighted sum. The total unweighted contribution to \(\log(B_nL_n^2)\) from primes \(p\le\epsilon n\) is \(O(\epsilon n)+o(n)\). Indeed for \(p\le\sqrt{4n+1}\) the exponent is \(O(\log(4n+1)/\log p)\), and for the larger primes it is at most three. The prime number theorem bounds the latter sum of logs. Multiplying by \(p^{s-1}\) shows that the same small-prime contribution to \(W_s(S_n)/n^s\) tends to zero uniformly as \(\epsilon\downarrow0\). The unweighted upper cell sum on the whole proportional window is at most \((\Lambda(0)+o(1))n\), where \(\Lambda(0)\) is the unweighted full height rate. Thus when \(\log q_n\ge(\Lambda(0)-\eta)n\),
\[
 0\le\sum_{\rm retained}(w_p-v_p(q_n))\log p
              \le \eta n+O(\epsilon n)+o_\epsilon(n).
\]
This follows on subtracting the *whole* \(\log q_n\) and restoring its omitted prime contributions. All summands are nonnegative on the retained window, so their weighted sum divided by \(n^s\) is at most \(4^{s-1}(\eta+O(\epsilon)+o_\epsilon(1))\). The scalar height theorem puts only \(O_\eta(\log(2X))\) indices \(n\le X\) below this lower threshold.

The prime number theorem on each continuity interval gives, for each fixed \(\epsilon>0\),
\[
 \frac1n\sum_{\epsilon n<p\le4n}(p/n)^{s-1}b(p/n)\log p
             \longrightarrow \int_\epsilon^4 x^{s-1}b(x)\,dx.
\]
The cutoff may now decrease to zero. Equations (4) and the nonnegative omitted part prove the one-sided bound at *every* large row up to \(o(1)\). For each fixed accuracy, first choose \(\epsilon\) small and then \(\eta\) small. Outside \(O_{s,\delta}(\log(2X))\) rows the two sides of the bound coincide within that accuracy. We obtain
\[
 \liminf n^{-s}W_s(S_n)=\int_0^4 x^{s-1}b(x)\,dx .
\]
The same exception bound holds for absolute deviation, with equality of the lower limit following from the existence of arbitrarily large typical indices. For \(B_n\), the exact valuation on proportional primes and the small-prime bound give actual convergence over *all* indices to \(\int_0^4 x^{s-1}d(x)\,dx\). In both statements the integrands vanish for \(x>2\). [Prime number theorem, NIST DLMF (25.16.3)](https://dlmf.nist.gov/25.16.E3)

## 2. Evaluation and cancellation of the zeta term

For \(a>0\) let \(\zeta(s,a)=\sum_{j\ge0}(j+a)^{-s}\). Substituting \(y=1/x\) and integrating on each fractional-part interval gives
\[
 \int_0^4 x^{s-1}d(x)\,dx
      =\frac{\zeta(s,1/2)-\zeta(s)}s
      =\frac{(2^s-2)\zeta(s)}s,\qquad
 \int_0^4 x^{s-1}b(x)\,dx
      =\frac{\zeta(s,1/2)-\zeta(s,3/4)}s .
\]
All intervals with \(j=0,1,\ldots\) are included since \(y\) begins at \(1/4\). Absolute convergence holds for \(s\ge2\). Splitting the ordinary \(p\)-series into odd integers and then the two odd classes modulo four gives
\[
 \zeta(s,1/2)=(2^s-1)\zeta(s),\qquad
 \zeta(s,3/4)=\frac{4^s}{2}\{(1-2^{-s})\zeta(s)-\beta(s)\}.
\]
The linear combination \((2^s-1)W_s(B_n)+2W_s(S_n)\) from (1) cancels the coefficient of \(\zeta(s)\) exactly. Its typical normalized value is \(4^s\beta(s)/s\), proving (2) and the logarithmic exception bound. At \(s=2\) the two individual integrals are \(\pi^2/6\) and \(4G-\pi^2/4\), respectively.

For the block limit, \(p\le4n+1\) for every prime in \(M_{s,n}\), and \(\log(B_nL_n^2)=O(n)\). Thus \(n^{-s}W_s(M_{s,n})=O_s(1)\) uniformly. For a fixed tolerance the at most \(O_{s,\delta}(\log N)\) exceptional indices in \((N,2N]\) contribute \(O_{s,\delta}(N^s\log N)=o(D_{s,N})\), since \(D_{s,N}\asymp_s N^{s+1}\). The other rows contribute the desired limit up to the tolerance. Letting the tolerance tend to zero proves (3).

## 3. What the integer limit implies

For \(s=2\), (3) says that
\[
 \left(\prod_{N<n\le2N}{\cal T}_2(B_n^3 S_n^2)\right)^{1/(8D_{2,N})}
                     \longrightarrow e^G .
\]
An independent proof that this particular growth base is algebraic would therefore prove \(G\) transcendental by the Hermite–Lindemann theorem, since \(G>0\). The construction supplies an exact arithmetic realization of the growth base; its arithmetic nature remains open. A mere convergence rate, integrality of the terms before taking roots, or evidence at finite indices does not decide that question. [Hermite–Lindemann theorem](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/IntroductionDiophantineMethods.pdf)
