# The full interval of indices attains the diagonal aggregate exponents

Put \(I=[1/3,1/2]\), \(h_d=h(1/2)\), and \(c_d=c(1/2)=\pi/4-(\log2)/2\), using (1) and (13) in the [real](real.md) and [arithmetic](heights.md) proofs. On all of \(I\),
\[
 \min c=c_d,\qquad \max(h-c)=h_d-c_d,\qquad
 \min(h/2+c)=h_d/2+c_d .
\]
All three extremizers are uniquely diagonal. In particular using every profile in the full interval gives the same exponential upper bounds for the two aggregate sizes as restricting to a shrinking band about the diagonal.

## The content near and away from the diagonal

Write \(q=1/2-\delta,\ p=1/2+\delta\). First assume \(0<\delta\le1/100\) and let \(J=\lfloor1/(8\delta)-1\rfloor\ge11\). In the integral (13), all the diagonal intervals \([2j+1,2j+3/2]\) for \(0\le j\le J\) continue to contribute. On them \(\delta x<1/4\), so both \(\lfloor px\rfloor\) and \(\lfloor qx\rfloor\) equal \(j\) up to irrelevant endpoints. For \(1\le j\le J\) there is also the additional interval \([2j,2j/(1-2\delta))\). It has \(\{x\}<1/2\), \(\lfloor px\rfloor=j,\ \lfloor qx\rfloor=j-1\), and its contribution is exactly \(\delta/j\). The omitted diagonal tail is bounded by
\[
 \sum_{j>J}\frac{1/2}{(2j+1)^2}\le\frac1{8J}
       \le\frac{\delta}{1-16\delta}.
\]
Consequently \(c(q)\ge c_d+\delta\), using \(\sum_{j\le J}1/j\ge\sum_{j\le6}1/j=49/20\). At the maximizer \(x\) of \(H\) in the real proof, the envelope derivative is \(h'(q)=\log(1+x/q)-\log(1+x/p)\). It is nonnegative and at most \(\log(p/q)\). Thus \(0\le h_d-h(q)\le\delta\log(51/49)<\delta/20\) here. These inequalities prove the three claims in this neighborhood.

For the rest of the interval, the following four exact finite lower sums suffice. In a cell \(l\le q\le u\), retain just \(1\le x\le20\) with \(\{x\}<1/2\) and
\[
                \lfloor x\rfloor-\lfloor(1-l)x\rfloor-\lfloor ux\rfloor=1.
\]
Every retained point contributes to (13) for every \(q\) in the cell. Split the interval at the integers, half-integers, and \(k/(1-l), k/u\) in it. On each consecutive retained segment \((v,w)\) add \(1/v-1/w\). The replay checks these sums over rationals by their exact endpoints.

| Cell \([l,u]\) | Certified strict lower bound for \(c(q)\) |
| --- | ---: |
| \([1/3,2/5]\) | 0.47063 |
| \([2/5,9/20]\) | 0.46231 |
| \([9/20,19/40]\) | 0.46867 |
| \([19/40,49/100]\) | 0.44979 |

On the first three cells \(h_d-h(q)\le h_d-h(1/3)<0.035\). On the fourth it is at most \(\log(21/19)/40<0.003\), by the envelope derivative. Using \(c_d<0.439\) and \(h(q)\le h_d\), each listed strict bound proves all three strict comparisons with the diagonal.

## Consequences for the arithmetic question

Set
\[
  \tau_*=(\pi-h_d)/4,\qquad \kappa_0=h_d/2-\log2+c_d .
\]
Here \(\tau_*/\log2=0.323258\ldots\) bits per unit of total degree and \(\kappa_0=0.868342\ldots\) in natural logarithms. For every fixed \(0\le\tau<\tau_*\), (15) over **all** \(b\in\mathcal J_m\), with \(|z_b|\le e^{\tau m}\) at unbounded even totals, implies that at least one of \(G,\eta\) is transcendental. For any fixed \(\kappa<\kappa_0-\tau\), solutions also satisfying \(|q_*|\le e^{\kappa m}\) at unbounded even totals imply the transcendence of real \(G\). For the original \(T_m=2^{\lfloor m/8\rfloor}\), every \(\kappa<0.781699\ldots\) is available, including \(0.78\).

Indeed upper bounds uniform on the compact interval now give, with \(U_b\) and \(q_*,p_*\) as in (14)–(15),
\[
\begin{aligned}
 \sum_b U_b&\le\exp[(h_d+\log2-c_d+o(1))m],\\
 \sum_b U_b |G-r_{2,b}|&\le\exp[(-\kappa_0+o(1))m].
\end{aligned}
\]
The first bound has the exact exponential rate already from the diagonal term. In the second the diagonal realizes the bound on its density-one set of sharp errors. The dyadic linear error still contributes \(-3\log2+o(1)\) per unit of degree, uniformly in the integer coefficients. Therefore the sum of the logarithmic exponents in the two-place product is \(2(\tau-\tau_*)\). In the real-only product it is bounded by \(\kappa+\tau-\kappa_0\). These are strict improvements in the stated ranges, and the subspace or Roth argument in the arithmetic proof applies unchanged.

The companion affine-gap investigation gives the full-band lower exponent \(2\log2-2/3=0.719627\ldots\) for \(|q_*|\), obstructing the coarser real cap 0.6 in (16). For this bound write \(R_1=\sum z_bU_br_{1,b}\). The single-pole argument in [the exact denominator proof](rank-three.md) clears every prime \(2m/3<\ell<2m\), giving odd denominator at most \(e^{(2/3+o(1))m}\). Also \(v_2(R_1)\ge2m-O(\log m)\). To see the latter, the weight-one Euler functional from PR #62 sends \(C\binom xa\binom xbT(x)\) to \(-r_{1,b}\), in the notation of (11) in [the dyadic proof](dyadic.md). Extracting \(C/(a!b!)\) gives valuation \(m+v_2(m!)\) by (11), times an integral polynomial of degree \(m\) times \(T\). On integral polynomials of degree \(k\), the \(j\)-th difference is divisible by \(j!\), so dividing by \(2^{j+1}\) in the Euler series loses at most \(1+\lfloor\log_2(k+1)\rfloor\) bits by Legendre's formula. The coefficient of \(x^l\) in \(T\) has valuation at least \(l\), giving the asserted bound after summation. At the original box size \(R_1-(\pi/4)\sum z_bU_b\to0\) uniformly by the ordinary-weight error, and \(\sum z_bU_b\) is odd, so \(R_1\ne0\). Its guaranteed power of two in the numerator and odd denominator bound imply the stated lower exponent. The full-band conditional cap above is strictly larger. An actual unbounded sequence satisfying the refined simultaneous conditions remains open.
