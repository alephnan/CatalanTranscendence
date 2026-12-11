# What the certified primes contribute to the height

Use the primitive, positive-leading specialization and contact hypotheses in the [offset lemma](proof.md). Write \(H_n=|a|+|b|+|c|\), \(d_n=\gcd(A(1),B(1),C(1))>0\), \(\tau_p=v_p(d_n)\). All logarithms are natural.

## Fifth and sixth powers

Let \(S_n\) consist of odd primes \(p\le2n+1\) such that \(\lfloor n/p\rfloor\le32\) or \(n\bmod p>(p-1)/2\). Let \(L_n=\{p>5 \text{ prime}:n<p,\ 3p\le4n+1\}\), a subset of \(S_n\). For \(j\ge1\), let \(M_j=\sum_{p\in S_n,\ \tau_p\ge j}\log p\). In particular a prime of valuation five enters \(M_5\) alone, and a prime of valuation at least six enters each sum once.

**Conditional comparison with the archival inputs.** Apply the two-digit relation of #116 on its covered, fixed-quotient bands and Theorem 1 of #115 on precisely \(L_n\). For \(c\ne0\), #116 gives the first row of the table for \(v_p(c)\). On \(L_n\), #115 also gives \([4-(\tau-2)_+]_+\). Taking the pointwise maximum gives the second row. The common term \(g=2-\mathbf1_{\tau\ge5}-\mathbf1_{\tau\ge6}\) isolates the two different layers.

| Lower bound or weight | 0 | 1 | 2 | 3 | 4 | 5 | \(\ge6\) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| #116 | 4 | 3 | 2 | 2 | 2 | 1 | 0 |
| Maximum on \(L_n\) | 4 | 4 | 4 | 3 | 2 | 1 | 0 |
| Bonus over \(g\), outside \(L_n\) | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| Bonus over \(g\), inside \(L_n\) | 2 | 2 | 2 | 1 | 0 | 0 | 0 |

Define \(B\) as the sum over \(S_n\) of the applicable bonus times \(\log p\). Adding the two local bounds would count guaranteed powers twice. Their maximum yields
\[
 \log |c|+M_5+M_6\ \ge\ (2W-o(1))n+B,\qquad
 W=\frac{65}{33}+\sum_{m=33}^\infty
 \left(\frac1{m+1/2}-\frac1{m+1}\right)=1.984733713812\ldots .
\]
At fixed upper quotient \(K\ge32\), all sufficiently large \(n\) satisfy #116's local hypotheses on that truncation. Its logarithmic mass is \((W_K+o_K(1))n\), with the series cut at \(K\). Extending the two nonnegative left-hand masses is harmless. The missing right-hand bonus is at most \(2\sum_{p\le n/(K+1)}\log p\). Take \(n\to\infty\) first and then \(K\to\infty\). In particular the \(o(n)\) here supplies no error estimate on the shorter scale \(H\) of our separate mean theorem. Each prime certified there has \(\tau_p=0\) and contributes \(2\log p\) to \(B\) and \(4\log p\) to \(\log|c|\).

Under the archived nonvanishing and normalized real-rate hypotheses, the all-degree target is \(T=2\Lambda/3=2.021066022494\ldots\), where \(\Lambda=-\frac94\log(\sqrt[3]2-1)\). On any unbounded sequence of quadratic endpoints with \(\log H_n/n\le T-\eta\), \(\eta>0\) fixed, the necessary inequality is
\[
 (M_5+M_6-B)/n\ge 2W-T+\eta-o(1)=1.948401405130\ldots+\eta-o(1).
\]
The exact-degree-two diagnostic replaces \(T\) by \(\Lambda=3.031599033741\ldots\), giving \(0.937868393883\ldots+\eta-o(1)\). In particular the fifth-power requirement alone, obtained by \(M_6\le M_5\), loses the distinction at valuation five. These conditions are necessary for a small height. An upper bound on the actual primitive norm is still required for a positive degree conclusion. [#95, normalized rate and cutoffs, equations (25)–(32)](../../../periods/work/PER-proposal-alephnan-20261128-hermite-arithmetic/dual.md) · [#115, threshold audit](../DET-proposal-alephnan-20261208-primitive-height-audit/criteria.md)

**Actual masses in the short interval.** Write \(M_{j,\mathrm{win}}\) and \(B_{\mathrm{win}}\) for their restrictions to \(n<p\le n+H\) in the mean theorem. All these primes are in \(L_n\) for large \(X\). If \(R_n\) denotes the weight omitted by the determinant test, then separately \(0\le M_{6,\mathrm{win}}\le M_{5,\mathrm{win}}\le R_n\), and \(B_{\mathrm{win}}\ge2U_n\). In particular each high layer sums to at most \((8+o(1))H^3\) across the block. At \(H=\lfloor X^{1/3}\rfloor\), off a density-zero set, the two high layers are each \(o(H)\) and \(B_{\mathrm{win}}=(2+o(1))H\), by the available prime weight and the bound on omissions. At \(H=\lfloor\sqrt X/8\rfloor\) the positive-proportion conclusion uses \(R_n\le H/4\), so on those same irreducible indices
\[
 M_{5,\mathrm{win}}+M_{6,\mathrm{win}}-B_{\mathrm{win}}\le(-1+o(1))H.
\]
These local mass conclusions use the offset lemma directly. Their scale is smaller than the order-\(n\) requirement above.

**Linear drops.** If \(c=0,\ b\ne0\), #116 instead gives \(v_p(b)\ge2-\mathbf1_{\tau\ge3}-\mathbf1_{\tau\ge4}\) on the controlled bands. The lower-band law for \(b\) agrees with this bound. Its two layers are \(M_3,M_4\). The [mean theorem](proof.md) bounds the number of indices admitting a linear drop or a reducible quadratic. Either class can still contain an infinite exceptional subsequence. Under #95's analytic hypotheses the sharper all-degree cutoff for such a subsequence is \(\Lambda\). For a zero endpoint the normalization is undefined.

## Finite evidence

For three previously certified quadratics, put \(S^\times=\prod_{p\in S_n}p\). The following products use the **actual** gcd specified in each record.

| \(n\) | \(\exp M_5\) | \(\exp M_6\) | \((S^\times)^2/\exp B\) | \(B/n\) | \(\log H_n/n\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 21 | 1 | 1 | 4225 | 3.070718 | 227.200583 |
| 44 | 1 | 1 | 85 | 3.465418 | 479.982276 |
| 70 | 1 | 1 | 15035 | 3.461184 | 767.331747 |

The exact coefficients, positive leading signs, heights and value enclosures are in the [small records](../DET-proposal-alephnan-20261208-primitive-height-audit/certificate.json), [index 44 record](../DET-proposal-alephnan-20261211-proportional-prime-bands/witnesses.json) and [index 70 record](../DET-proposal-alephnan-20261208-primitive-height-audit/n70.json). Our [replay](replay.py) reads the supplied records, checks the finite lower-band valuations, and compares the offset matrices with the predecessor's unshifted projection. It independently checks the offset prediction by running #116's dense original-contact solver at five pairs. At \((n,p)=(67,73),(97,101)\), a prime divides \(D_{p-n}\), yet its actual gcd valuation is only one. An artificial layer control distinguishes the two masses when both are nonzero. Across the [three interval blocks](output.txt), the first determinant certifies a unit at 94,663 of 94,668 pairs. The regular-prime second digit resolves all five omissions, including \(n=50025,p=50051,k=26\), with actual valuation one. Thus every pair in these finite windows has bonus weight two, and each of the two high-layer products is exactly one. None of these finite checks bounds the later \(D_k\) or the frequency of an actual gcd digit. The uniform determinant-size estimate and the prime theorem provide that quantifier.

## Scope and provenance

#115's lower-band law is indexed as **proved here** at its archival squash 90e0210427f5454bebd07085dac1b4af0a9188f6, submitted head 245927dc041f04e42e477b67e595e21000844cc6. The package records same-family advisory checks. The independent receipt archived in #123 concerns DET-0001 and four other priority proofs. It supplies no review verdict on this lower-band law. #116's covered-band relation and prime-mass constant are archival at 192f2e1f0906e312a425256d53d4870006a540b6, with advisory checks. The new offset and incidence results derive the local relations they require. [#115, Theorem 1 and equation (2)](../DET-proposal-alephnan-20261208-primitive-height-audit/band.md) · [#116, local relation and order of limits](../DET-proposal-alephnan-20261211-proportional-prime-bands/proof.md)

The threshold interpretation assumes #38 §2 nonvanishing (canonical 59862086250feb1f399e84e334775eec7586938b) and #95 (25) (canonical 570775b34fc49c1c09b3d5012ceef2772014ecfd). Both are archival. #102 treats \(n=p-1\), #115 treats \(n=p-2\), and #109 tests cubes near \(2n\). #116's comparison explains the unresolved proportional-interval average. The assigned directory was absent and the live PR search returned no open overlap on the base. [#102, Theorem 3](../../../periods/work/PER-proposal-alephnan-20261128-hermite-height/specialization.md) · [#109, Theorem 1](../../../periods/work/PER-proposal-alephnan-20261128-specialization-gcd/band.md) · [#116, comparison (c)](../DET-proposal-alephnan-20261211-proportional-prime-bands/comparison.md)
