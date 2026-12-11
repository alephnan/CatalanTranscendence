# Proof note · A third pair of rational lines from Litsey's moving-pole determinants: $G\mp\pi^2/16$

Result ID `DET-proposal-alephnan-20261211-moving-pole-slopes`. Throughout, **[L]** is S. Litsey, *Löwner determinants with moving poles and irrationality measures*, hexagon:2612.00901v1 (9 December 2026); theorem, section, line and table numbers refer to that version. $G=L(2,\chi_{-4})$ is Catalan's constant and $\mu$ is the irrationality exponent in the convention of [L] §1.1, in which a finite value implies irrationality.

## 1. Rate check

**Family.** A configuration of [L] §2.1 with three simple poles $a_1,\tfrac12,1$, where $a_1\in\{\tfrac14,\tfrac34\}$; rational weights $(u,x,y)$ with $u\ne0$ and $u+x+y=0$; speeds $(0,g_{1/2},g_1)$; ratio $\alpha$. Its polynomials $P_I(X)=\det\mathsf L_I(X)\in\mathbb Q[X]$ have matrix size $N-|I|$ with $N=(1+\alpha)r$ and $|I|\le1$, and degree at most $r$.

**Number and coefficient.** Use $\psi'(\tfrac14)=\pi^2+8G$, $\psi'(\tfrac34)=\pi^2-8G$, $\psi'(\tfrac12)=\pi^2/2$ and $\psi'(1)=\pi^2/6$. With $s=x/u$ the number (2.2) of the configuration is

$$\xi=u\,\psi'(a_1)+x\,\psi'(\tfrac12)+y\,\psi'(1)=\pm8u\Bigl(G\pm\bigl(\tfrac5{48}+\tfrac s{24}\bigr)\pi^2\Bigr),$$

with the upper signs for $a_1=\tfrac14$ and the lower signs for $a_1=\tfrac34$. In the normalization $G-c\pi^2$ each ratio $s$ gives the two slopes $c=\pm(\tfrac5{48}+\tfrac s{24})$. The lines of [L] Theorem 1.3(i) are $s=0$ (two poles, line 15, $c=\pm\tfrac5{48}$) and $s=-\tfrac13$ (line 14, $c=\pm\tfrac{13}{144}$). **The coefficient tested here is $s=-4$, weights $1:-4:3$, $c=\pm\tfrac1{16}$.**

**Criterion and threshold.** [L] Theorem 3.2, with nonvanishing from [L] Theorem 3.1: if for every $\varepsilon>0$ and all large $r$

- (a) an integer $1\le c_r\le e^{(\Lambda+\varepsilon)r^2}$ clears the denominators of every $P_I$ with $|I|\le d/2$, and
- (b) $|P_I(x)|\le e^{-(D-\varepsilon)r^2}$ for all real $x$ with $|x-\xi|\le e^{-\rho r}$,

and $D>\Lambda$, then $\mu(\xi)\le\rho/(D-\Lambda)$. The scale is $n=r^2$: after clearing denominators the integer polynomials are of size $e^{-(D-\Lambda)r^2}$ near $\xi$. The criterion is sufficient only: $\Lambda$ is an upper estimate for the denominators and $D$ a lower estimate for the decay, so a negative difference $D-\Lambda$ proves nothing about $\xi$. Irrationality of one number $G-c\pi^2$ follows from $D-\Lambda>0$ for its weights. M2 would follow from the same inequality with the content constant $\Lambda_{\rm gen}$ of generic weights, which then covers every rational slope at once (this is how [L] obtains Theorems 1.1 and 1.2 at denominators 5 and 3).

**The changed inequality, fixed before the search.** By [L] Remark 6.2 and §8.2 the decay rate $D$ and the radius $\rho$ depend only on $(\alpha,g_{1/2},g_1)$ and the multiplicities, not on the weights or on $a_1$. The content constant of [L] Theorem 4.6 depends on the weights only through exact coincidences among finitely many rational partial sums. A new slope therefore needs a ratio $s\notin\{0,-\tfrac13\}$ and a rational point with

$$\Lambda(s;\alpha,g_{1/2},g_1)<D(\alpha,g_{1/2},g_1).\tag{$*$}$$

**Exponents at leading order.** $\Lambda$ is the exact rational number (4.5) of [L]; $D$ and $\rho$ are the published constants of [L] Table 3 at the nine published three-pole parameter points. Column 5 is the new configuration, the last column is generic weights on the same poles $\tfrac14,\tfrac12,1$. The differences are rounded to six decimals for display; a rounded entry is not a bound (see Observation C for line 10).

| [L] line | $(\alpha,g_{1/2},g_1)$ | $D$ | $\rho$ | $\Lambda(1:-4:3)$ | $D-\Lambda$ | $\rho/(D-\Lambda)$ | $D-\Lambda_{\rm gen}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | $\frac{27}{160},\frac{13}{180},\frac{12}{91}$ | 4.33677 | 8.0778 | 4.377266 | −0.040496 | – | −0.225252 |
| 3 | $\frac7{87},\frac{15}{236},\frac{15}{118}$ | 3.71321 | 6.87735 | 3.687406 | +0.025804 | 266.520 | −0.143286 |
| 4 | $\frac7{87},\frac2{63},\frac{15}{118}$ | 3.6598 | 6.73196 | 3.665665 | −0.005865 | – | −0.151029 |
| 6 | $\frac7{64},\frac{13}{238},\frac{13}{96}$ | 3.894529 | 7.0904 | 3.894166 | +0.000363 | 19522.433 | −0.160956 |
| 7 | $\frac5{54},\frac6{119},\frac{36}{251}$ | 3.77852 | 6.983 | 3.773363 | +0.005157 | 1354.130 | −0.146210 |
| **10** | $\frac1{16},\frac5{98},\frac{16}{113}$ | 3.60144389 | 7.378336 | 3.566617 | **+0.034827** | **211.858** | −0.114393 |
| 12 | $\frac1{14},\frac1{25},\frac17$ | 3.6416726 | 7.32044 | 3.619167 | +0.022506 | 325.271 | −0.118844 |
| 13 | $\frac1{14},\frac5{116},\frac17$ | 3.646599 | 7.32863 | 3.621296 | +0.025303 | 289.637 | −0.118349 |
| 14 | $\frac{14}{213},\frac7{211},\frac4{27}$ | 3.5943943327 | 7.3762276 | 3.579643 | +0.014752 | 500.023 | −0.117916 |

**Three sizes.** The certified point needs $r$ divisible by $88592=\operatorname{lcm}(16,98,113)$, far beyond exact computation. Exact determinants were therefore computed at the admissible point $\alpha=\tfrac14$, speeds $(0,\tfrac18,\tfrac14)$, weights $1:-4:3$, $I=\varnothing$, for $r=16,24,32$. Here $q_rP$ is the primitive integer polynomial, logarithms are natural and divided by $r^2$, and $\xi=8G-\pi^2/2$.

| $r$ | matrix size | $\log q_r$ | $-\log\lvert P(\xi)\rvert$ | $\log\lvert q_rP(\xi)\rvert$ | primes tested | $v_p$ equals the bound | violations |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 16 | 20 | 4.5887 | 4.3952 | +0.1934 | 20 | 18 | 0 |
| 24 | 30 | 4.7524 | 4.5919 | +0.1606 | 29 | 27 | 0 |
| 32 | 40 | 4.8778 | 4.6913 | +0.1865 | 36 | 35 | 0 |

At this point the asymptotic constants are $\Lambda=5.2295$ (exact rational, rounded) and $D_0=4.9904$ (float), so the predicted limit of the last exponent column is at most $\Lambda-D_0=+0.239$: the point has negative margin, as the finite sizes also show. The table tests the two formulas, not the margin of the certificate. The denominator exponent stays below $\Lambda$ and the decay exponent increases towards $D_0$. For every prime $p$ with $p^2$ above the largest numerator the exact valuation $v_p(P)$ is at least the bound of [L] Theorem 4.1, with equality at 80 of the 85 prime tests. At the eight tests in which $\lambda=-4$ is the maximizer (§4), $v_p$ is larger than for the comparison weights $7:-11:4$ seven times and equal once.

**Decision.** Inequality $(*)$ holds at seven of the nine published points for $s=-4$; the best is line 10 with $D-\Lambda=0.0348$, about 1% of $D$. The margin is positive, so the package proceeds. For generic weights the difference is at most $-0.114392$ at every published point (exact, Observation C) and $-0.1135$ at the best point of a local float search (§6). At the tested points the published decay bounds and this sufficient denominator estimate therefore do not establish M2; other parameters and sharper estimates are not ruled out. **M2 is not reached and no rung changes.**

## 2. Statements

**Hypotheses.** All are statements of [L], which is an unreviewed preprint.

- **H1.** Theorems 3.1 (nonvanishing) and 3.2 (the criterion above).
- **H2.** Theorem 4.1(i),(ii) and Theorem 4.6: for simple poles, property (a) holds with $\Lambda$ given by (4.5), where $\kappa_\iota$ may be taken as the largest of the bounds 4.1(i) and 4.1(ii) over any finite set of $\lambda\in\mathbb Q\cup\{\infty\}$, capped at zero.
- **H3.** Theorem 6.1, Corollary 7.3 and Proposition 7.4: if a polynomial $M$ satisfies (K1) and (F1)–(F4) for $\Pi(z)=z\prod_a(z+g_a)^{d_a}\sqrt{z-1}\sqrt{z-b}$, $b=1+2\alpha$, then property (b) holds for every $\rho\ge2U(x_1)$ and every $D<D_0$.
- **H4.** The line-10 curve: for $\alpha=\tfrac1{16}$ and $\Pi(z)=z^2(z+\tfrac5{98})(z+\tfrac{16}{113})\sqrt{z-1}\sqrt{z-\tfrac98}$, the polynomial $M$ of [L] line 10 ($x_1=0.766364320171$) satisfies (F1)–(F4), with $D_0>3.60144389$ and $2U(x_1)<7.378336$ ([L] Table 3 and Appendix A).

**Theorem A (conditional on H1–H4).** $G-\pi^2/16$ and $G+\pi^2/16$ are irrational, and $\mu(G\mp\pi^2/16)\le211.858$.

**Proposition B (finite certificate).** Formula (4.5), evaluated as in H2 for the poles $\tfrac14,\tfrac12,1$ with weights $1,-4,3$, speeds $0,\tfrac5{98},\tfrac{16}{113}$ and $\alpha=\tfrac1{16}$, equals

$$\Lambda=\frac{91869360949980329572733}{25758123109952038041600}=3.566617045731\ldots<3.60144389,$$

and the same value results with $\tfrac34$ in place of $\tfrac14$. The same program reproduces all sixteen simple-pole constants of [L] Table 4 as exact rational numbers.

**Observation C (finite certificate).** With generic weights on $\tfrac14,\tfrac12,1$, the published decay constant $D$ and the value $\Lambda_{\rm gen}$ of (4.5) evaluated as in H2,

$$D-\Lambda_{\rm gen}\le-0.114392$$

at each of the nine published points. The largest value is the one at line 10, $-0.11439253991197\ldots$; the entry $-0.114393$ in the table of §1 is its six-decimal rounding and is not an upper bound. `replay.py` asserts the bound in exact rational arithmetic.

*Scope.* At these nine points the published decay bounds and this sufficient denominator estimate do not establish the linear independence of $1,\pi^2,G$. Observation C does not rule out other parameters, or sharper decay or denominator estimates, for the three-pole construction. Theorem A concerns the two shifted constants $G\mp\pi^2/16$ only. It is conditional on H1–H4 and is separate from any claim about the algebraic degree of $G$.

## 3. Proof of Theorem A

**The numbers.** The triples $(\tfrac14,1,1)$, $(\tfrac12,1,-4)$, $(1,1,3)$ form a configuration: the weights are nonzero and sum to zero, which is (2.1). By §1 its number is $\xi_+=8G-\pi^2/2=8(G-\pi^2/16)$. With $\tfrac34$ in place of $\tfrac14$ it is $\xi_-=-8(G+\pi^2/16)$. The exponent $\mu$ is invariant under nonzero rational factors.

**Decay.** The conditions (K1)–(K5), the function $U$ and the number $D_0$ of [L] §7 are defined from $\Pi$ and $M$ alone. They contain neither the weights nor the classes $a+\mathbb Z$ of the poles; [L] says so in Remark 6.2 and §8.2. Both configurations have $d=3$, speeds $0,\tfrac5{98},\tfrac{16}{113}$ and $\alpha=\tfrac1{16}$, hence the function $\Pi$ of H4. By H3 and H4, property (b) holds for both with $D=3.60144389$ and $\rho=7.378336$.

**Content.** Here $Q=4$, $h=2$, $x_*=\tfrac{16}{113}$ and $x_{\max}=\tfrac92$. By H2 property (a) holds with the value $\Lambda$ of Proposition B, which is $\tfrac{34}{113}-\tfrac12\sum_{\iota\in\{1,3\}}\int\kappa_\iota$ with $\int\kappa_1=-4.093905$ and $\int\kappa_3=-2.437559$.

**Conclusion.** $D-\Lambda=0.03482684\ldots>0$, so H1 gives $\mu(\xi_\pm)\le7.378336/(D-\Lambda)<211.858$. $\qquad\blacksquare$

## 4. Where the gain comes from

For a prime $p\equiv1\pmod4$ the first multiples of $p$ in the three progressions have $\theta=\tfrac14,\tfrac12,1$ ([L] §4.1). After the first two poles the partial sums of [L] (4.1) are

$$E=1\cdot4^2+(-4)\cdot2^2=0,\qquad V=1\cdot4+(-4)\cdot2=-4.$$

A common node lying between the pole of $\tfrac12$ and the pole of $1$ then has a zero diagonal entry in its block (4.2). When it is alone in its class the block is the $1\times1$ zero matrix, and its row and its column both lie in the kernels $K_\omega(\lambda)$, $K'_\omega(\lambda)$ exactly for $\lambda=V=-4$. With generic weights $E\ne0$ there and the class contributes nothing. The proof of [L] Theorem 4.1 treats this one-node case explicitly. At the line-10 parameters $\lambda=-4$ is the maximizer for $p/r\in(0.6333,1.2666)$, the gain in $\int\kappa_1$ is $0.298439$, and the class $p\equiv3\pmod4$ gains nothing, so $\Lambda_{\rm gen}-\Lambda=0.149219$.

The eight ratios found to differ from generic weights are those at which a partial sum over the first poles vanishes: for $p\equiv1$, $V=0$ at $s=-2,-3$ and $E=0$ at $s=-4,-5$; for $p\equiv3$, $V=0$ at $s=-\tfrac23,-\tfrac13$ and $E=0$ at $s=-\tfrac49,-\tfrac7{27}$. Litsey's $3:-1:-2$ is the case $V=0$ after three poles for $p\equiv3$.

## 5. Checks performed

`replay.py` (standard library; saved output in `output.txt`) asserts the following.

1. **Control.** The sixteen exact values of [L] Table 4, lines 1–16, are reproduced as equal rational numbers. Seven of these lines have special weights. Lines 6 and 10 use a rational stand-in for the parameter $t$.
2. **Proposition B** and the table of §1, in exact arithmetic against the published decimals of $D$ and $\rho$; equality of $\Lambda$ for $a_1=\tfrac14$ and $a_1=\tfrac34$; the identity $\xi_+=8G-\pi^2/2$ in floating point.
3. **Observation C**, with two unrelated rational stand-ins for generic weights giving equal $\Lambda$ at all nine points; the bound $D-\Lambda_{\rm gen}\le-\tfrac{114392}{10^6}$ at all nine points, the location of the largest value at line 10 and the strict inequality $-0.114393<D-\Lambda_{\rm gen}$ there, as exact rational comparisons; and the columns $s=-\tfrac13,-3,-2$.
4. **Small exact determinants** at $r=16,24,32$: the valuations and exponents of §1. At the primes where $\lambda=-4$ is the maximizer the comparison weights $7:-11:4$ are also printed.
5. **Curves.** A float re-implementation (`decay.py`) of [L] (7.5)–(7.6) reproduces the published $x_2$, $M(0)$, $M'(0)$, $\lambda$, $2U(x_1)$ and $D_0$ of lines 10, 14 and 15 to the printed digits, and finds one real zero of $M$ and a complex pair in (F1).

The checks do not replace H1–H4. Check 1 tests the implementation of (4.5), not Theorems 4.1 and 4.6. Check 4 tests the divisibility law at three small sizes only. Check 5 uses $dU/dx=\operatorname{Re}\theta$ with $|\operatorname{Re}\theta|=\operatorname{arcosh}|M/\Pi|$ outside the bands and a normalization of $\mathcal V$ derived by me from the oddness of $W$ under the involution; that derivation is not proved here and is validated only by the agreement with the three published curves. No interval arithmetic was used for H4, and the Lean development reported in [L] §9 was not built.

## 6. Exploration, not certified

`explore.py`, output in `explore-output.txt`. Content constants are exact; decay rates outside the published points are floats from `decay.py` with $x_1=x_2$.

- **Rational grid at the line-10 parameters.** Of 91 ratios $s=p/q$ with $q\le6$, $|p|\le12$, 85 have exactly the generic $\Lambda$. The other six are $-5,-4,-3,-2,-\tfrac23,-\tfrac13$, and only $-4$ $(+0.034827)$ and $-\tfrac13$ $(+0.025201)$ have positive margin.
- **Coincidence candidates.** Of 128 ratios of height at most 40 at which two partial sums $V$ coincide or a partial sum $E$ vanishes, eight differ from generic: the six above, $-\tfrac49$ and $-\tfrac7{27}$. Positive margins: the same two.
- **Local searches over $(\alpha,g_{1/2},g_1)$.** $s=-4$: margin $+0.0613$ at $(\tfrac{359}{6000},\tfrac{2181}{24500},\tfrac{17107}{169500})$, which would give $\mu\lesssim121$. Generic weights: $-0.1135$. $s=-3$ ($c=\mp\tfrac1{48}$): $-0.0208$. $s=-2$ ($c=\pm\tfrac1{48}$): $-0.0229$.
- **By-product.** For Litsey's own weights $3:-1:-2$ the table of `output.txt` §3 shows a larger margin at the line-12 parameters $(+0.030396)$ than at line 14 $(+0.029762)$. This is not asserted as a result here.

## 7. Limits and obligations

1. Theorem A inherits the status of [L]. Its landing page marks the preprint as primarily AI-generated and not human-checked. Nothing here reviews its proofs.
2. **First obligation.** Verify H2 and H4 for this configuration independently of this package: review [L] Theorems 4.1 and 4.6 and certify the line-10 curve with interval arithmetic, or instantiate the formal development reported in [L] §9 at weights $(1,-4,3)$.
3. The set of special ratios is not classified. A kernel can also grow when a larger block determinant vanishes, which the two scans of §6 do not enumerate. Whether the family yields further slopes is open.
4. This criterion would give M2 from $D>\Lambda_{\rm gen}$. At the nine published points the difference is about $-0.11$, or 3% of $D$, for the published $D$ and the estimate (4.5) evaluated as in H2. Both are sufficient estimates, so this records that the published data do not prove M2; it is not an obstruction. Other parameter points, other pole sets, the pivots of [L] Theorem 4.4, a sharper content law and a better decay bound are not ruled out. Special weights give individual slopes only.
5. Theorem A is about the irrationality of the two shifted constants $G-\pi^2/16$ and $G+\pi^2/16$, conditional on [L]. It is separate from any claim about the algebraic degree of $G$: it says nothing about M3, algebraicity or transcendence.
6. Novelty is not claimed. No literature search was made beyond [L] and the repository bibliography.
