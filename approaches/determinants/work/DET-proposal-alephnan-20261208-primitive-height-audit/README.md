# Primitive height of shifted Catalan Hermite–Padé endpoints

**Proved here, family-level result.** For the shifted polynomials at \(G=L(2,\chi_{-4})\), the first two powers of a prime in \(n<p\le(4n+1)/3\), \(p>5\), can divide the actual specialization gcd while leaving all four guaranteed powers in the primitive quadratic coefficient. No project rung changes.

**Rate check.** Write \(H_n=\|P_n\|_1\) for the positive-leading primitive endpoint. Assuming the #38 nonvanishing and #95 normalized real rate, a strict height liminf below \(3.031599033741\ldots\) excludes exact degree two. Below \(2.021066022494\ldots\) it excludes every algebraic degree. The first cutoff also suffices for transcendence on a subsequence of linear or reducible endpoints. Equality remains unresolved. [Criterion audit](criteria.md)

**Review first.** DET-0001 passes advisory review at `c649041dd2d6aa77df1a6449609fa6e38ba6243d`. The receipt treats growing degree, the leading coefficient, other conjugates, nonvanishing and reducible auxiliaries. [Review receipt](det-review.md)

**Arithmetic.** Throughout \(n<p\le3n/2\) we derive the projected contact equations. On its lower part, a reducible quadratic requires \((1/3-o(1))n\) of logarithmic gcd mass there, and a degree drop requires \((2/3-o(1))n\). On the ray \(n=p-2\), every prime \(p\ge53\) is absent from \(d_n\). A Wronskian gives projected nullity at most \(\lfloor\sqrt N\rfloor\) for \(N\) columns, with two stated finite prime exceptions. [Local proof](band.md) · [Rank theorem and ray](rank.md)

**Finite certificate.** Ten complete integer solves include \(d_{70}=2^{69}\cdot5\cdot31\cdot97\). Its primitive norm has 77,492 bits. At \(n=56,p=71\) the projected matrix loses row rank while the actual gcd is a unit at 71. [Computations and replay](checks.md)

**Open.** The resultant threshold requires total cube-prime mass plus lower-band fifth-power mass at least \((0.817533816462\ldots-o(1))n\) along qualifying quadratic indices. The corresponding Schmidt threshold is \(1.322800322086\ldots\) per index. The required exceptional mass and height liminf remain open. [Global arithmetic bound](filtration.md)

Rafael Guevara directed the assignment. The coordinator was the sole writer, with ten same-family Codex readers in batches. The open #109 is a provisional comparison. Proposed registry scope is the local content theorem and advisory DET-0001 receipt. Admission is pending. [Versions, credit and checks](checks.md)
