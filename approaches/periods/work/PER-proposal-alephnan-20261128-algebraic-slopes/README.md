# An inverse-power lower bound at every algebraic triangle slope

**Result ID** PER-proposal-alephnan-20261128-algebraic-slopes, periods track. Rafael Guevara directed the research. OpenAI Codex derived the proof, implemented the exact certificate and performed the author checks. The individual model variant and effort were not exposed. This package owns only its result directory on a separate feature branch from canonical main commit **9563b902a69e74bb37496c33d32a129ca894df1f**. The assignment had a shared 240-minute foreground ceiling. It follows #89 and #90 under existing issue #11. The independently submitted quadratic norm work and the higher-order Hermite work concern different statements. [Tracking issue #11](https://github.com/alephnan/CatalanTranscendence/issues/11)

**Proved here, using the fixed-order expansion in merged #90.** Let $x\in(0,1/4)$ be algebraic and irrational, and let $H_m(x)$ be the real shift where the beta-weighted triangle expectation equals its limiting density $F(x)$. Put $t=[\mathbb Q(\sqrt{x}):\mathbb Q]$ and $E=\max(2t-2,4)$. Then $\operatorname{dist}(H_m(x),\mathbb Z)\gg_x m^{-E}$ for every sufficiently large $m$. The rational case has the sharper exponent $1$ from #90. Integer shifts consequently leave an expectation error $\gg_x m^{-E-1}$. All slopes admitting exponential cancellation infinitely often are transcendental. [Precise theorem and proof](proof.md)

The auxiliary rational equation forces an indefinitely accurate sequence onto an integral plane curve. Three conjugate directions at infinity contradict Siegel's theorem. In degree two a Pell-type conic remains possible in principle. The first four inverse beta corrections would then obey a specific identity. Its numerator has degree 51 and has no rational factor of degree at most four, excluding that case. The degree-only exponent in the theorem is explicit. The lower constant and starting index are ineffective. [Conic identity and exact modular certificate](proof.md#2-the-quadratic-case-forces-a-conic-identity)

**Conditional application.** If $G=L(2,\chi_{-4})$ had a smaller real conjugate $\alpha$, write $F(x_\alpha)=G-\alpha$. At an algebraic $x_\alpha$, the normalized order-one resultant has $\log|\operatorname{Res}|=d\log A+O(\log m)$ along $h/m\to x_\alpha$, where $d$ is the hypothetical degree of $G$ and $A$ is the actual primitive leading coefficient. Its lower exponential rate per $m$ is at least $2d x_\alpha$. This retires exceptional **algebraic** slopes from the order-one cancellation search, across all target degrees. Determining the arithmetic nature of the slope attached to an actual hypothetical conjugate remains open. [Resultant normalization and conclusion](proof.md#4-consequences-for-the-catalan-resultant)

## Dependencies

| Input | Scope and status |
| --- | --- |
| PER-proposal-alephnan-20261128-triangle-rounding (#90) | For fixed $0<x<1/4$, §§1–2 give the inverse expansion to every fixed order, $\partial_h\lambda=F'(x)/m+O_x(m^{-3/2})$ for bounded $h-mx$, and $d_1<0$. At rational $x$, §3 gives $\operatorname{dist}(H_m(x),\mathbb Z)\gg_x m^{-1}$ for all sufficiently large $m$. [Merged proof, §§1–3](https://github.com/alephnan/CatalanTranscendence/blob/c1af4f717fab5c5af6b34261754d8841bf323830/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/rounding.md?plain=1#L9-L79) |
| PER-proposal-alephnan-20261127-triangle-spectrum (#89) | Equations (2) and (6) give the density and the root limit. Equations (9)–(10) give the primitive denominator bound used in §4 of this proof. The submitted head `b441884d4bcfa520e344fdad63728950203e37c5` and its squash `0da55f72098ffec6f93d8f69b7dfdf96d522ea6e` contain the same package. [Density and root limit](https://github.com/alephnan/CatalanTranscendence/blob/0da55f72098ffec6f93d8f69b7dfdf96d522ea6e/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/spectrum.md) · [Primitive denominator bound](https://github.com/alephnan/CatalanTranscendence/blob/0da55f72098ffec6f93d8f69b7dfdf96d522ea6e/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/primitive.md) |
| PER-proposal-alephnan-20261122-triangle-hankel (#12) | Equation (4) gives the affine moment recurrence used by #89. The original source at `c61c6abeb07d53eb105d6cd2a5dd77b571adabff` is retained on `main`. [Affine moment recurrence](https://github.com/alephnan/CatalanTranscendence/blob/c61c6abeb07d53eb105d6cd2a5dd77b571adabff/approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel/proof.md) |
| Siegel's theorem in the affine setting | Bilu, Fuchs, Luca and Pintér, §4 Theorem S, and Vojta, Theorem 19.1. The at-most-two condition concerns geometric places on the smooth completion over an algebraic closure. Source statements checked. [Affine statement](https://real.mtak.hu/10012/1/dectcf50305.pdf) · [Smooth statement](https://math.berkeley.edu/~vojta/cime/cime.pdf) |

This package first used #90 at `b37bf00c268ed0632f40b730d34f0919257468bf`. From that revision to #90’s final head `131af6aedef296d8cdae23be742b4daa10c40c5e`, the only edit in §§1–3 clarified the evidence for the sign check in §2. The complete `rounding.md` at that head is byte-identical to the file merged on `main` at `c1af4f717fab5c5af6b34261754d8841bf323830`. [Original analytic source](https://github.com/alephnan/CatalanTranscendence/blob/b37bf00c268ed0632f40b730d34f0919257468bf/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/rounding.md) · [Final #90 revision](https://github.com/alephnan/CatalanTranscendence/blob/131af6aedef296d8cdae23be742b4daa10c40c5e/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/rounding.md)

## Reproduction

From the repository root run

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261128-algebraic-slopes/replay.py
~~~

Both commands use the Python standard library. The replay checks the rational-function identity at 397 distinct rationals against a proved cleared degree bound of 396. It uses the rising-factorial raw moments, while the symbolic derivation uses centered moments. It checks all four finite-field polynomial gcds and twelve explicit conic controls. The [certificate](certificate.json) contains the complete positive-leading primitive polynomial in the slope's square root, its height and its coefficient length. It is an auxiliary identity in the slope variable. [Proof of the degree bound](proof.md#3-rational-certification-of-the-obstruction)

An optional second calculation reconstructs the rational-function numerator symbolically over $\mathbb Q(r)$ using the existing SymPy 1.13.3 installation:

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261128-algebraic-slopes/conic_check.py
~~~

[Commands and actual output](verification.txt)

## Handoff and credit

The initial overlap check found open #89 and #90. #90 had excluded rational slopes analytically and bounded quadratic resultants arithmetically. Our bounded question was whether nonrational algebraic slopes can realize the exponentially accurate order-one cancellations permitted for some unrestricted real slopes. The stopping condition was a proof for the remaining algebraic degrees or a precise residual curve. This contribution is a proposed scoped mathematical result, with no literature priority claim. Credit Rafael Guevara for the research direction, the #12/#89/#90 contributors for the moments, density and expansion, and OpenAI Codex for the auxiliary-curve argument, conic certificate and self-check. Independent mathematical review and admission remain with the maintainer.

Proposed registry entry for this ID: polynomial lower bound on order-one integer rounding at all algebraic triangle slopes. Preserve the construction and its transcendental-slope question. A further research question is whether an exceptional slope attached to an algebraic conjugate of $G$ can occupy the thin set of transcendental slopes with exponential cancellation. The submitted proof neither identifies the hypothetical slope as algebraic nor rules out $G$ of any fixed degree.
