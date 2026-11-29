# Exceptional-slope cancellation for the order-one triangle Hankel determinant

**Result ID** `PER-proposal-alephnan-20261128-triangle-rounding`, periods track. Rafael Guevara directed the investigation. The supplied analytic note credits ChatGPT (GPT-6.2, effort unexposed). OpenAI Codex derived the quadratic arithmetic argument and ran the checks recorded here. Its exact runtime variant and effort were not exposed. This is an author-checked submission for mathematical review.

## Result for review

Write $m=h+k$ with $h,k$ nonnegative integers. The positive-leading primitive polynomial has the form $P_{m,h}(X)=AX-B$ with $\gcd(A,B)=1$. The denominator $A$ always belongs to the particular pair $(m,h)$ under consideration.

**Proved here, using the pinned arithmetic inputs.** For every fixed real quadratic irrational $\alpha$, every $x\in(0,1/4)$ and every sequence $m\to\infty$ with $h/m\to x$,
$$
                         A^2|\alpha-B/A|\longrightarrow\infty .
$$
The proof uses the fact that *every* prime in a fixed proportional interval divides $A$, together with an upper bound on $\log A$ from the moment recurrence. It reduces a bounded sequence to one signed level of an indefinite quadratic form, and eliminates both possible kinds of real-quadratic unit orbit. [Proof and exact hypotheses](quadratic.md)

**Conditional application to Catalan's constant.** Suppose $G=L(2,\chi_{-4})$ has a smaller quadratic conjugate $\alpha$ and let $F(x_\alpha)=G-\alpha$. If $h_m$ is a nearest integer to the continuous beta-expectation root $H_m(x_\alpha)$, and $A_m$ is the denominator for $h_m$, then
$$
             \frac{A_m^2}{m}\|H_m(x_\alpha)\|_{\mathbb Z}\longrightarrow\infty .
$$
This answers the bounded-resultant question for an irrational exceptional slope as well as for a rational one. More generally, if $G$ has any fixed degree $d\ge2$ with primitive minimal polynomial $T$, then $\min_{0\le h\le m}|\operatorname{Res}(T,P_{m,h})|\to\infty$ by the off-exception results of #89 and Roth's bound when $d\ge3$. This obstructs an order-one resultant construction of a degree exclusion. The arithmetic degree of $G$ remains open. [Application, equations (6)–(8)](quadratic.md#3-return-to-the-exact-rounding-target)

**Analytic inputs.** The supplied note proves an expansion in $1/m$ to each fixed order, the two strict signs $\delta_0,\delta_1<0$, the lower bound $c_x/m^2$ at each rational slope, and comparison of the minimum expectation error with $\|H_m(x)\|_{\mathbb Z}/m$. It also proves that the limsup set for a fixed exponential rate is a dense $G_\delta$ of Hausdorff dimension zero. Section 4 states the fixed-level obstruction and the open exponential-rate question. Section 5 distinguishes the supplied author's original counts from the replays in this package. [Supplied analytic proof](rounding.md)

## Assignment and dependencies

The sole write scope is `approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/`. The separate feature branch starts from canonical `main` at `9563b902a69e74bb37496c33d32a129ca894df1f`. The question was whether integer shifts can attain the cancellation needed for a bounded order-one resultant at a hypothetical smaller conjugate. The foreground budget was 60 minutes including verification. The stopping condition was a proof or explicit arithmetic obstruction for that scale. At the overlap check, #89 was the only open PR and #11 tracked the triangle moments. The searches and checks establish no literature priority claim. [Issue #11](https://github.com/alephnan/CatalanTranscendence/issues/11)

| Input | Exact scope and status |
| --- | --- |
| PER-proposal-alephnan-20261122-triangle-hankel, PR #12, `c61c6abeb07d53eb105d6cd2a5dd77b571adabff` | Equations (4)–(5) give the rational affine moments, their beta masses and the primitive order-one normalization. Merged predecessor. Its computation was replayed on the submission base and the polynomial implementation blob matched the submitted revision. [Pinned proof](https://github.com/alephnan/CatalanTranscendence/blob/c61c6abeb07d53eb105d6cd2a5dd77b571adabff/approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel/proof.md) |
| PER-proposal-alephnan-20261127-triangle-spectrum, PR #89, `b441884d4bcfa520e344fdad63728950203e37c5` | Spectrum (1), (2), (6) identify $B/A$ and $F$. Primitive (9) applies after content removal and (10) gives $\liminf \log(A)/m\ge2x$ for $0<x<1/4$. Section 3 handles nonexceptional slopes. The frozen certificate replayed at that head. The pinned work subsequently merged in [#89](https://github.com/alephnan/CatalanTranscendence/commit/0da55f72098ffec6f93d8f69b7dfdf96d522ea6e). [Spectral proof](https://github.com/alephnan/CatalanTranscendence/blob/b441884d4bcfa520e344fdad63728950203e37c5/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/spectrum.md) · [Arithmetic proof](https://github.com/alephnan/CatalanTranscendence/blob/b441884d4bcfa520e344fdad63728950203e37c5/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/primitive.md) |
| Algebraic number theory | Milne, *Algebraic Number Theory*, v3.08 (2020), Theorem 5.1 on the rank of units and Definition 8.30/Theorem 8.31 on natural prime density in fixed finite Galois extensions. Source statements checked. Roth (1955), p. 2, Theorem for a fixed irrational algebraic number, supplies the higher-degree rate. [Milne](https://www.jmilne.org/math/CourseNotes/ANT.pdf) · [Roth](https://doi.org/10.1112/S0025579300000644) |
| ENC-0001 and DET-0001, initial snapshot `9478d0c40d45ecc2168cc81b63ea6ddce3b2b275` | The standard-library replay uses the rational Catalan enclosure for finite checks. Formula (6) specializes the integer resultant and preserves the leading coefficient of $T$. [Enclosures](../../../enclosures/README.md) · [Resultants](../../../determinants/README.md) |

## Reproduce

Run the following commands from the repository root on Python 3.10 or later. The first three use the standard library. The optional fourth command uses SymPy 1.13.3 and mpmath 1.3.0.

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/rounding_recheck.py
python -B approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/arithmetic_replay.py
python -B approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/symbolic_recheck.py
~~~

The exact replay covers 855 centered beta moments and 450 comparisons of the first three orders against expansions of the raw rising-factorial moments. It recovers all 13 positivity coefficients. The symbolic check cancels three rational identities, including both inverse corrections. The 18 high-precision residuals are exploratory diagnostics.

The arithmetic certificate contains all 12 primitive polynomials checked, in ascending powers, with degree, height, coefficient $\ell^1$ norm and a dyadic enclosure of $P(G)$. It tests both signs of the prime residue for unequal weights, the factor $4a$ in the signed norm, unit exponents of both norm signs, and split-prime noncube witnesses for all three exponent classes in one nonunit example. The infinite argument rests on natural prime density and the divisor count in the proof. [Certificate](arithmetic_certificate.json) · [Replay output and predecessor commands](verification.txt)

## Remaining obligation and integration

**Open.** At a hypothetical quadratic exceptional slope, decide whether $\liminf m^{-1}\log|\operatorname{Res}(T,P_{m,h})|$ can equal zero along $h/m\to x_\alpha$. A first step is to quantify how the excluding primes depend on the varying binary-form level $s$. A positive lower exponential rate requires uniform estimates beyond the fixed-level proof here. For $n\ge2$ the numerator and denominator are no longer a single reduced rational root.

**Proposed registry entry.** Order-one exceptional-slope rounding for the triangle period. Fixed-order expansions, a rational-slope lower bound, and divergence of the quadratic resultant via its reduced denominator. Credit Rafael Guevara, the supplied analytic work, the present arithmetic contribution and the #12/#89 predecessors. Scoped validated incorporation is requested after independent mathematical review. Admission and merging belong to the maintainer.
