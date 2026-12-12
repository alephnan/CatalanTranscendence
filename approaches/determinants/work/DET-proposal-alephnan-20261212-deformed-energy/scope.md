# Scope and prior estimates

Rafael Guevara (@alephnan) assigned research towards transcendence of Catalan's constant. I reserved DET-proposal-alephnan-20261212-deformed-energy in the determinants track for a bounded M1 test of a varying holomorphic frame. Only this directory is in scope. OpenAI Codex (GPT-6, effort not exposed) is the author. Canonical base `30fd5dd14e6480ebecec90d26c0cf47bc4a973d9`. This round began on December 12, 2026 UTC with a 60-minute budget including 15 minutes for checks and handoff. Python 3.10+ and standard library.

The five priority reviews still need independent readers. The readings in #113–115 and my author self-checks are advisory. At selection the open proposals #177–180 concern modular powers and short pairs. None treats the uniform bound for the unequal-order moment determinants of #143. The closest analytic work is the constant frame perturbation of #144 and the four-component estimate at the undeformed point in #147. The first test is whether the spread on a separating curve and the split energy, with the clearing for the same split design, yield a threshold below 270. A negative margin with no new structural conclusion ends the attempt locally.


## Sources and boundaries

The prior local work below is by Rafael Guevara and contributors in this repository under the [MIT license](../../../../LICENSE). The proofs and code are reused inside that same project. Each link fixes canonical revision `30fd5dd14e6480ebecec90d26c0cf47bc4a973d9`. These predecessors are **unreviewed for the present use**. No preceding package is assumed as a mathematical hypothesis.

* [DET-20261212.split-measure-conditional][split] in #143 treats a different split. Its §§1–2 and underlying notes supply the family. The uniform bound of two deleted rows goes back to [DET-20261211.pencil-corank, nonvanishing proof](https://github.com/alephnan/CatalanTranscendence/blob/c2e73f106b83c8d69d59efed4c7d51b232339f20/approaches/determinants/work/DET-proposal-alephnan-20261211-pencil-corank/proof.md), unreviewed here. We include `rank.md`, `digits.md`, `corank.md` and `checks.py` with the full split arguments and adapt `arithmetic.md` and `arithmetic.py` to the new design. We do not use the conditional analytic estimate, the common arc or its endpoint calculations.
* [DET-20261212.jet-energy][energy] in #144 supplies the determinant inequality and its revised volume argument (E1)–(E15). We include that argument. Section 6 treats matrices of holomorphic functions. This is needed for the power series multiplying the slope.
* [DET-20261212.mixed-borders][mixed] in #147, §§1–5, supplies the four flat components, elimination and basis factors. We adapt `analytic.md`, `surface.md`, `surface.py` and `matrix_check.py`. We change the chart at zero, use separate endpoint orders, and need only fixed-size evaluation borders. We supply a new rational field, quadratic corrections in the energy calculation, and the path estimate.

The arithmetic notes cite the methods of OpenAI (foundations and odd primes at `adc7f1241b42e322a6451854ab7e4b4c146bf78a`) and Sean Litsey (v7, §3 and G239, §3 including the indicated Lean files). All specific local and asymptotic estimates used are argued in this directory. We use standard elementary results and the [prime number theorem](https://dlmf.nist.gov/25.16).

**Source statement checked, comparison only.** See [Litsey v7, Theorem 1.1, §§2 and 8](https://hexagonmath.org/pdf/2610.00187v7), the [G239 v1 abstract](https://hexagonmath.org/2612.01200v1) and [G239 source at e0600b0eb920c02237c14515057b77f2638423e8][lit], Theorem 1.1, Remark 1.2 and rate formulas. The controls substitute the reported rates. They do not verify those proofs or independently optimize their designs. No independent record or novelty claim is made.

## Checks and decision

The full proof uses the rational inequalities of `replay.py`. The exploratory relaxation used to find the trial is unnecessary for verification. The [controls](controls.md) are author tests on finite examples. Same-family OpenAI agents also checked the two costs by distinct decompositions, including direct integration of the corrected cells. These readings are advisory. No kernel build, Lean audit, independent proof review or admission is claimed.

The threshold test passed. Request incorporation of the new M1 estimate and its local inputs after review. No revision of the evidence in #138 or #143 is requested. First check the volume argument including uniformity at ties and inside the perturbed collar, then the signs of the frame changes, compatibility of the trial and deletion counts. The bounded irrationality exponent does not exclude any fixed degree above one.

[split]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-joint/proof.md
[energy]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/energy.md
[mixed]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/analytic.md
[lit]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
