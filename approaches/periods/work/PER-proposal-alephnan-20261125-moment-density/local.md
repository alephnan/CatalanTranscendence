# A three-dimensional modular state for the odd moment denominators

We use the weight-two quotients, normalization and residual gcd \(J_n\) from [PR 69, equations (6)–(7) and its last section](https://github.com/alephnan/CatalanTranscendence/blob/1c3007e9ce5975022e3c4ac2dcfd5a04c68c6bed/approaches/periods/work/PER-proposal-alephnan-20261125-primitive-height/content.md). Write
\[
 s_n(k)=\binom{2n}{k}\binom{n+k-\tfrac12}{n}^{2},\quad
 L_n=\operatorname{lcm}(1,3,\ldots,4n-1),\quad
 C_n=\operatorname{oddpart}\gcd_{0\le k\le2n}(16^n s_n(k)).
\]
Also let \(W=16^n\sum_k s_n(k)\) and \(N=16^n\sum_{0\le j<k\le2n}(-1)^js_n(k)(L_n/(2j+1))^2\). Then \(r_n=N/(L_n^2W)\) is the common real and dyadic Catalan approximant. In lowest terms it has positive denominator \(h_n\). Put \(U=\operatorname{oddpart}(W)/C_n,\ P=2^{1-v_2(W)}N/C_n,\ F_n=\gcd(U,P)\), and \(J_n=\gcd(L_n^2,P/F_n)\). In particular \(p\mid J_n\) implies \(p\mid N/C_n\).

Fix an odd prime \(p\) with \(p^2>6n+12\). Use \(n=ap+b,\ 0\le b<p,\ h=(p-1)/2,\ s=h+1\), and set
\[
 H_q=\sum_{0\le t<q}\frac{(-1)^t}{(2t+1)^2},\qquad
 H(k)=H_{q+\boldsymbol1_{r\ge s}}\quad (k=qp+r,\ 0\le r<p).
\]
Here \(H_0=0\), and every other \(H_q\) lies in \((0,1]\). We will use these expressions for \(k\le2n+2\), with \(p\) large enough that the displayed denominators are units. In the window bounds \(p>N^{2/3}\) and \(a\le 2N^{1/3}\) for indices between \(N\) and \(2N\). By the predecessor's prime-band calculation, \(\kappa=v_p(C_n)\) equals one when \(p/2<b<3p/4\), and zero elsewhere. Define the integral state, reduced modulo \(p\), by
\[
 Z_p(n)=p^{-\kappa}\sum_{k=0}^{2n}s_n(k)H(k)(1,k,k^2)^{\mathsf T}.
\]
Every term is \(p\)-integral. If \(p\mid J_n\) then \(p\mid L_n\) and the first coordinate of \(Z_p(n)\) vanishes. Indeed \(v_p(L_n)=1\). After dividing the original double sum for \(N\) by \(p^\kappa\), terms with \(p\nmid2j+1\) still have a factor \(p^2\). The surviving terms have \(j=h+tp\); removing the common unit \(16^n(-1)^h(L_n/p)^2\) gives precisely that coordinate. This is a necessary condition and does not require testing \(F_n\).

## Contiguous transfer

For the step \(n\mapsto n+1\) introduce \(v(k)=\binom{2n+2}{k}\binom{n+k-1/2}{n}^2\), extended by zero outside \(0\le k\le2n+2\). With polynomials in \(k\) over \(\mathbb Q(n)\) define
\[
 {\cal D}g=(2n+2-k)(2n+2k+1)^2 g(k+1)-k(2k-1)^2g(k).
\]
Multiplication by \(v(k)\) makes this the forward difference of \(k(2k-1)^2g(k)v(k)\). The leading coefficient of \({\cal D}k^j\) at degree \(j+3\) is \(-8\). Eliminate all powers \(k^j\), \(j\ge3\), by subtracting these differences. Denote the resulting coordinates on \(1,k,k^2\) by \(\operatorname{red}\). Define two three-by-three matrices by their rows \(i=0,1,2\):
\[
 A_i=\frac{\operatorname{red}(k^i(2n+2-k)(2n+1-k))}{(2n+2)(2n+1)},\quad
 B_i=\frac{\operatorname{red}(k^i(2n+2k+1)^2)}{4(n+1)^2}.
\]
The corresponding *unreduced* factors times \(v(k)\) give \(k^i s_n(k)\) and \(k^i s_{n+1}(k)\) identically, including the endpoints. The weighted sum of a forward difference against \(H(k)\) has possible boundary terms only at \(k=tp+s\), where \(2k-1\) is divisible by \(p\). The left boundary at \(0\) vanishes and the right boundary at \(2n+3\) is zero by support. Every \(v(k)\) is \(p\)-integral by the integrality of generalized binomials on \(\mathbb Z_p\). Thus each difference sum vanishes modulo \(p^2\) when the displayed denominators are units. This remains a congruence modulo \(p\) even after division by \(p^\kappa\).

Write \(T(n)=BA^{-1}\). Direct degree-four reduction yields
\[
 \det A=\frac{(4n+1)^2(4n+3)^2}{256(n+1)^2(2n+1)^2},
 \qquad \det B=\frac{(2n+1)^2}{16(n+1)^2}.
\]
These identities can be checked from the specified three rows by at most two eliminations per row. The [replay](replay.py) verifies them with exact rational arithmetic at 55 points. For an explicit degree check, the starting polynomial in each numerator has degree at most two in the parameter, and each of at most two eliminations increases that degree by at most three. After taking three-by-three determinants and clearing scalar denominators, these identities have degree below 40. The same bound applies to the interpolated entries of the transfer after multiplying by the denominator in the replay. Whenever \(n+1,2n+1,4n+1,4n+3\) are all units modulo \(p\), \(T(n)\) is invertible there, \(\kappa\) is unchanged by the step, and
\[
 Z_p(n+1)=T(n)Z_p(n)\pmod p.                                       \tag{1}
\]
To see the last claim without needing each \(v(k)/p^\kappa\) to be integral, use the two **undivided** state equations modulo \(p^2\), eliminate their common intermediate vector with \(A^{-1}\), then divide the resulting congruence by \(p^\kappa\). The invertible steps join all the indices within each of the four closed residue intervals
\[
 [0,\lfloor p/4\rfloor],\quad
 [\lfloor p/4\rfloor+1,h],\quad
 [h+1,\lfloor3p/4\rfloor],\quad
 [\lfloor3p/4\rfloor+1,p-1].
\]
Each right endpoint produces exactly one of the four excluded congruences.

## Nonzero seeds on the four intervals

For fixed \(a\), all the following computations hold modulo \(p\) once \(p\) is sufficiently large. More quantitatively there is an absolute constant \(D>0\) for which \(p>\exp(D(a+1))\) suffices, in addition to the lower-size hypotheses already stated. The computations are on the actual state. The \(\mathbb Z_p\) version of the two-digit binomial formula used here follows by reducing \((1+X)^u=\prod_{j\ge0}(1+X^{p^j})^{u_j}\) modulo \(p\) for the digits \(u_j\) of \(u\in\mathbb Z_p\). Each fixed coefficient follows by approximation by nonnegative integer exponents. For \(-1/2\) all digits are \(h\).

* **At \(b=0\).** Only \(r=0\) survives in \(\binom{2n}{k}\). The first coordinate is
  \(\sum_{q=0}^{2a}\binom{2a}{q}\binom{a+q-1/2}{a}^2H_q\), a strictly positive rational for \(a\ge1\). When \(a=0\), this entire first interval has \(p\nmid L_n\), so it cannot contribute.

* **At \(b=h\).** The two surviving ranges are \(r=0\) and \(r=s+t,\ 0\le t<h\). The binomial \(\binom{2n}{k}\) reduces to \(\binom{2a}q(-1)^r\). In the first range the high digit from the squared half-binomial gives \(\binom{a+q-1/2}{a}^2\) and the squared low digit is one. In the second range the high factor is \(\binom{a+q+1/2}{a}^2\), and the squared low factor is \(\binom{h+t}t^2=\binom ht^2\bmod p\). The weights \(H(k)\) equal \(H_q,H_{q+1}\), respectively. Write \(S_h=\sum_{t=0}^h(-1)^t\binom ht^2\). It is zero for odd \(h\) and equals \((-1)^{h/2}\binom h{h/2}\) for even \(h\), by taking the coefficient of \(X^h\) in \((1-X^2)^h\) with the appropriate sign. For odd \(h\) the upper range has zeroth moment \((-1)^s(S_h-(-1)^h)=1\). Thus the full zeroth moment is the sum of nonnegative fixed rational weights, including the strictly positive \(q=0\) upper term. For even \(h\) the upper first moment is \((-1)^s(1+3h/2)S_h\ne0\bmod p\). Indeed the missing endpoint \(r=p\) contributes zero, and symmetry gives \(\sum t(-1)^t\binom ht^2=(h/2)S_h\). The factor \(1+3h/2\equiv1/4\pmod p\). The lower first moment vanishes, and the upper first moment is multiplied by the positive fixed rational \(\sum_q\binom{2a}q\binom{a+q+1/2}{a}^2H_{q+1}\).

* **At \(b=s\).** Here \(\kappa=1\). The low digit of \(n+k-1/2\) is \(r\); for \(r<s\) the squared half-binomial vanishes modulo \(p^2\). Otherwise \(r=s+t,\ 0\le t\le h-1\), \(0\le q\le2a\), and the low square is \(\binom{r}{s}^2=\binom{h-1}{t}^2\bmod p\). The upper square is \(\binom{a+q+1/2}{a}^2\). Since \(2n=(2a+1)p+1\), dividing the ordinary binomial by \(p\) gives the residue
  \((2a+1)\binom{2a}{q}(-1)^{r-2}/[r(r-1)]\). This follows by removing the first two factors of its upper factorial and then using the digit formula on \(\binom{2n-2}{k-2}\). Evaluate the moment \(k-1\), a linear combination of the first two state entries. The \(r-1\) cancels. Up to a nonzero sign and the factor \(-1/h\), the residual low sum is
  \[
     \sum_{t=0}^{h-1}(-1)^t\binom{h-1}{t}\binom ht .
  \]
  Indeed \(r\equiv-(h-t)\) and \(\binom{h-1}t/(h-t)=\binom ht/h\). This sum is \([X^h]\,(1-X)^{h-1}(1+X)^h=[X^h]\,(1-X^2)^{h-1}(1+X)\), nonzero modulo \(p\) for either parity. Its high multiplier is \((2a+1)\sum_q\binom{2a}{q}\binom{a+q+1/2}{a}^2H_{q+1}>0\).

* **At \(b=p-1\).** Only \(r=s\) satisfies the low-digit condition of the half-binomial. The first coordinate is \((-1)^s(s+1)\) times
  \(\sum_{q=0}^{2a+1}\binom{2a+1}{q}\binom{a+q+1/2}{a}^2 H_{q+1}>0\).
  The low coefficient \(\binom{p-2}s=(-1)^s(s+1)\bmod p\) is nonzero for \(p>3\).

For all four seeds the high multipliers are nonzero fixed rationals of numerator and denominator at most \(\exp(O(a+1))\). To check this uniformly, every squared half-binomial in a multiplier has denominator dividing \(16^a\) and size at most \(2^{6a+6}\), by odd-prime integrality, Legendre's dyadic factorial formula and comparison with ordinary binomials. A common denominator of the \(H_q\)'s divides \(\operatorname{lcm}(1,\ldots,4a+5)^2=\exp(O(a+1))\). The remaining binomials, factors and term count are bounded by the same exponential form. More generally, the digit bounds hold and all these denominators are units whenever \(p>6a+12\). In that range a seed can vanish only at a prime factor of one of these positive numerators. The large-quotient count in [the window proof](windows.md) uses this implication directly. A positive numerator smaller than \(p\) is nonzero modulo \(p\). Invertible transport from these seeds proves \(Z_p(n)\ne0\) on every relevant block. Individual zeroth entries of this nonzero vector can vanish.
