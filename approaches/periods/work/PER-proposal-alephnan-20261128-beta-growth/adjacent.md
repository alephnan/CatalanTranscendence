# Consecutive reduced denominators recover the beta values on every index

Let \(q_n=\operatorname{den}(R(n,0))\) be in lowest terms. Keep \(B_n=\binom{2n}{n}\), \(L_n=\operatorname{lcm}(1,\ldots,4n+1)\), and \(S_n=B_nL_n^2/q_n\). All are positive integers. Set
\[
  H_n=\gcd(S_n,S_{n+1}),\qquad
  A_{s,n}=B_n^{\,2^s-1}H_n^2 \quad (s=1,2,\ldots).
\]
The positive integer \(H_n\) retains exactly the factors shared by the surplus in the two published denominator clearings.

**Theorem.** At every fixed positive integer \(s\), with \({\cal T}_s(A)=\prod_{p\mid A}p^{\,p^{s-1}v_p(A)}\), the full sequence satisfies
\[
         \boxed{\qquad
          \lim_{n\to\infty}\frac{s\log{\cal T}_s(A_{s,n})}{4^s n^s}
                         =L(s,\chi_{-4})=\beta(s).
                     \qquad}                                          \tag{1}
\]
In particular, for \(M_n=B_n^3H_n^2\),
\[
              G=\lim_{n\to\infty}\frac1{8n^2}
                         \sum_{p\mid M_n}p\,v_p(M_n)\log p .            \tag{2}
\]
This ordinary single-index limit uses two consecutive reduced rational denominators. It applies even at indices at which either endpoint has exceptional cancellation. At \(s=1\) the identity also gives \(\lim_n (B_nH_n^2)^{1/n}=e^\pi\).

## The common surplus has an explicit limiting prime distribution

For \(0<x\le4\) write \(y=1/x\),
\[
 d(x)={\bf1}_{1/2\le\{y\}<1},\qquad b(x)={\bf1}_{1/2\le\{y\}<3/4}.
\]
The following weak limits of measures on the compact interval \([0,5]\) hold over all positive integers \(n\):
\[
 \frac1n\sum_{p\mid B_n} v_p(B_n)\log p\,\delta_{p/n}
                       \ \Longrightarrow\  d(x){\bf1}_{(0,4]}dx ,
 \quad
 \frac1n\sum_{p\mid H_n} v_p(H_n)\log p\,\delta_{p/n}
                       \ \Longrightarrow\  b(x){\bf1}_{(0,4]}dx .       \tag{3}
\]
Here \(\delta_z\) is unit mass at \(z\); both densities vanish for \(x>2\). Thus (3) can be tested against any continuous real function, including every fixed \(x^{s-1}\).

Fix \(\epsilon>0\) and take odd primes \(\epsilon n<p\le4n\) for large \(n\). The exponent in \(B_n\) is \(d(p/n)\) by Legendre's formula and \(p^2>4n+5\). The exponent in \(D_n=B_nL_n^2\) is \(2+d(p/n)\). Put \(c={\bf1}_{\{2n/p\}\ge1/2}\). Discard primes dividing the nonzero integer
\[
        E_n=2(n+1)(2n+1)(40n^2+56n+19)
                            \prod_{j=1}^{5}(4n+j).
\]
They have total logarithmic mass at most \(\log E_n=O(\log(n+2))\). At each remaining \(p\), \(D_n\) and \(D_{n+1}\) have equal valuations, because \(B_{n+1}/B_n=2(2n+1)/(n+1)\) and the only additional lcm arguments are \(4n+2,\ldots,4n+5\).

Write \(F_n=F(n,0)\) for the signed WZ horizontal increment. The vertical edge is exactly
\[
 R(n+1,0)-R(n,0)=F_n\,\frac{40n^2+56n+19}{2(4n+3)^2}.                \tag{4}
\]
The multiplier is a \(p\)-unit. In the numerator of \(F_n\) the valuation is \(2\lfloor n/p\rfloor+\lfloor2n/p\rfloor\). In its unsquared denominator the number of odd multiples of \(p\) from \(1\) to \(4n+1\) is \(\lfloor 2n/p+1/2+1/(2p)\rfloor=\lfloor2n/p\rfloor+c\) when \(p\nmid4n+1\). All these multiples have valuation one for sufficiently large \(n\). Hence \(v_p(F_n)=-d(p/n)-2c\). [Primary endpoint formulas, #100](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/endpoints.md)

* If \(c=1\), the difference in (4) has valuation \(-2-d(p/n)\). Both endpoints are cleared by an integer of valuation \(2+d(p/n)\) at this prime. At least one endpoint has exactly that denominator exponent by the ultrametric triangle inequality. Its surplus is a unit, so \(v_p(H_n)=0\).
* If \(c=0\), the no-carry prime-square congruence gives \(v_p(R(n,0))=-2\). To check its uniform scope, the coarse row is bounded by \(1/\epsilon\), the coarse column is zero, and the rational residue in parentheses in (2) of that proof is positive throughout the window. Only a finite set of numerator or denominator prime divisors occurs for fixed \(\epsilon\); all are eventually smaller than \(\epsilon n\). Its size condition on \(p\) also holds eventually. Now (4) has valuation at least \(-1\), so \(v_p(R(n+1,0))=-2\) as well. Both surpluses have valuation \(d(p/n)\). [Congruence, positive residue and cutoff, #100](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/prime-cells.md)

Thus \(v_p(H_n)=d(p/n)(1-c)=b(p/n)\) on every retained prime. At removed proportional primes the exponent in either \(H_n\) or \(B_n\) is at most three, so their total mass after division by \(n\) tends to zero. The sole possible additional prime \(4n+1\) has the same negligible bound. For \(p\le\sqrt{4n+1}\), the valuation in \(D_n\) is at most \(3\log(4n+1)/\log p\). The total log contribution there is \(O(\sqrt n\log n)\). For the remaining \(p\le\epsilon n\), the exponent is at most three, so their normalized total is \(O(\epsilon)+o(1)\) by the prime number theorem. This includes the prime 2.

On each of the finitely many continuity intervals in \([\epsilon,4]\), the prime number theorem gives the integral against any continuous test function by ordinary partial summation, or by uniform step-function approximation. Letting \(\epsilon\) decrease to zero proves (3). This argument for the adjacent gcd only needs the edge, the common clearing and the no-carry congruence from PR #100. The [single-surplus result](proof.md) uses the additional theorem on the frequency of individual cancellations.

## The conductor-four values

For real \(s>1\), integrating \(x^{s-1}\) against the two densities gives
\[
 I_B(s)=\frac{(2^s-2)\zeta(s)}s,\qquad
 I_H(s)=\frac{\zeta(s,1/2)-\zeta(s,3/4)}s.
\]
The substitution \(y=1/x\) makes each interval integral a difference of inverse \(s\)-th powers at its two endpoints divided by \(s\). Splitting the convergent series into residue classes modulo four yields
\[
             (2^s-1)I_B(s)+2I_H(s)=\frac{4^s}{s}\beta(s).
\]
The detailed cancellation is in the [single-surplus computation](proof.md#2-evaluation-and-cancellation-of-the-zeta-term). Both integrals are continuous as \(s\downarrow1\), by dominated convergence on the bounded \(x\)-interval. The alternating beta series is also continuous there, since its tails for real \(s\ge1\) are bounded by the first omitted term at \(s=1\). The limiting value is \(\beta(1)=\pi/4\) by the arctangent series. The identity therefore holds also at \(s=1\). Now apply the weak limits (3) and the additivity of \(\log{\cal T}_s\) to each integer \(s\ge1\). At \(s=2\), \(I_B=\pi^2/6,\ I_H=4G-\pi^2/4\), and \(3I_B+2I_H=8G\).

The interval integrals also describe an explicit proxy made by multiplying the primes in those intervals. The arithmetic conclusion in (3) identifies them with the factors of the actual adjacent primitive surpluses. Formula (2) in particular gives an integer-growth realization of \(e^G\). An independent algebraicity proof for that growth base would prove transcendence of \(G\) by Hermite–Lindemann. Its algebraicity is open. [Waldschmidt, Theorem 2.1](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/IntroductionDiophantineMethods.pdf)

## Error at a specified index

For \(C_n=\prod_{p\le4n,\,b(p/n)=1}p\), there is the unconditional exponent comparison
\[
    \sum_p |v_p(H_n)-v_p(C_n)|\log p=O(n^{2/3}).                       \tag{5}
\]
To see uniformity here, start the proportional-prime proof at \(p>n^{2/3}\). The contribution below that cutoff, on both sides, is \(O(n^{2/3})\) by the preceding small-prime calculation and \(\sqrt n\log n=O(n^{2/3})\). The possible integers in the no-carry reduction are now indexed by \(a=\lfloor n/p\rfloor\le n^{1/3}\) and a digit \(d\in\{0,1\}\). The size condition \(p>2+8(a+2)\) holds eventually. The coarse column is zero, and the possible nonzero residue is \(R(a,0)+dF(a,0)/2\), up to sign. Its logarithmic height is \(O(a+1)\). For \(d=1\) it is the average of the two bounded endpoints \(R(a,0),R(a,1)\), each cleared by a binomial coefficient times the square of an lcm of length \(O(a+1)\). For \(d=0\) use the first endpoint alone. The value zero at \(a=d=0\) cannot occur in a no-carry cell with \(p\le4n\); positivity of all other possibilities is given in the prime-square congruence. All prime divisors of the numerators and denominators of these possible rational residues together have total logarithmic mass \(O(\sum_{a\le n^{1/3}}(a+1))=O(n^{2/3})\). On these large primes all actual exponents are at most three. Adding the divisors of \(E_n\) proves (5). The same comparison for \(B_n\) and \(\prod_{p\le 4n,d(p/n)=1}p\) has error \(O(\sqrt n\log n)\), directly by Legendre's formula.

Consequently, for every fixed integer \(s\ge1\), the absolute difference between the normalized expression on the left in (1) and \(\beta(s)\) is
\[
                        O_s(\exp(-c\sqrt{\log n}))                     \tag{6}
\]
for some absolute \(c>0\). The transfer of (5) to weights \(p^{s-1}\) costs at most \((4n+1)^{s-1}\), producing a normalized \(O_s(n^{-1/3})\) term. For the explicit prime cells use \(\theta(y)=y+O(y\exp(-c_0\sqrt{\log y}))\), a consequence of the published bound after absorbing its logarithmic factor. Partial summation yields \(\sum_{p\le y}p^{s-1}\log p=y^s/s+O_s(y^s\exp(-c_1\sqrt{\log y}))\). In obtaining it one may bound the integral below \(\sqrt y\) trivially and the upper part using the uniform exponential error. [Johnston–Yang, *Some explicit estimates for the error term in the prime number theorem*, Corollary 1.2 and Table 1, first row](https://arxiv.org/pdf/2204.01980#page=2)

For either density, sum the interval endpoint differences at \(n/(j+a)\), \(n/(j+b)\) with \(j\le\sqrt n\), where \(a,b\in\{1/2,3/4,1\}\) are its endpoints. These arguments are \(\gg\sqrt n\). After normalization the sum of their error bounds is \(O_s((1+\log n)\exp(-c_2\sqrt{\log n}))\), since \(\sum_{j\le\sqrt n}(j+a)^{-s}=O_s(1+\log n)\). The remaining disjoint intervals lie among primes \(O(\sqrt n)\), and both their model integral and their weighted prime mass are \(O_s(n^{s/2})\) before normalization. Endpoint prime coincidences can only divide \(4n\); any convention change costs \(O_s(n^{s-1}\log n)\). Decreasing \(c\) absorbs the logarithm and the two power savings, proving (6). This error term pertains to the integer-growth identity and leaves the arithmetic nature of its limit open.
