# How small can a nonzero polynomial at Catalan’s constant be?

The result **proved here** in Lean (M1) is that Catalan’s constant and every rational shift by $\pi^2$ have irrationality exponent two. [Proof](https://github.com/alephnan/CatalanTranscendence/blob/11620cbffa2105de0788cdd8411ab4aceebd79ae/approaches/periods/work/PER-proposal-alephnan-20261226-approximation/proof.md) · [Lean](https://github.com/alephnan/CatalanTranscendence/blob/11620cbffa2105de0788cdd8411ab4aceebd79ae/approaches/periods/work/PER-proposal-alephnan-20261226-approximation/Approximation.lean) · [Reproduce](https://github.com/alephnan/CatalanTranscendence/blob/11620cbffa2105de0788cdd8411ab4aceebd79ae/approaches/periods/work/PER-proposal-alephnan-20261226-approximation/replay.md) · [Recorded checks](receipt.txt) · [Claims](knowledge.json)

> **Archive.** This account and its counts describe [PR 198](../../../../docs/reviews/2026-12-25-catalan.md#scope-of-the-decisions). See the [current Lean sources](../../../../lean/README.md), [verification record](../../../../verification/receipt.md) and [replay instructions](../../../../verification/approximation/README.md).

**PER-20261226.irrationality-exponent.** For $G=\sum_{j\ge0}(-1)^j/(2j+1)^2$,

$$\mu(G)=2,\qquad \mu(G-c\pi^2)=2\quad\text{for every rational }c.$$

In particular, fix $c\in\mathbb Q$ and $\varepsilon>0$. For all sufficiently large positive integers $b$ and every integer $a$,

$$\left|G-c\pi^2-\frac ab\right|>b^{-2-\varepsilon}.$$

The exponent is sharp. The theorem gives no effective threshold. [PR 190, §9](../PER-proposal-alephnan-20261216-polylog-velocity/source-audit.md#9-related-pointer-not-analysed) identified membership in the curve period field as a missing step. [Membership.lean](https://github.com/alephnan/CatalanTranscendence/blob/11620cbffa2105de0788cdd8411ab4aceebd79ae/approaches/periods/work/PER-proposal-alephnan-20261226-approximation/Membership.lean) proves it using the two logarithms and the length-two integral, with the sign of the pole at 1 accounted for explicitly.

**PER-20261226.polynomial-minima, M5, proved here.** For each fixed $d\ge1$, the least absolute value at $G$ of a nonzero integer polynomial of degree at most $d$ and maximum coefficient height at most $H$ is $H^{-d+o(1)}$. For $(\pi,G)$ in two variables, using total degree, the exponent $d$ becomes $\binom{d+2}{2}-1$. The theorem includes the constant case in two variables. We also obtain the sharp exponent $1/d$ for simultaneous approximation of the first $d$ powers of $G$, with errors measured after multiplying by the denominator.

[Specification.lean](https://github.com/alephnan/CatalanTranscendence/blob/11620cbffa2105de0788cdd8411ab4aceebd79ae/approaches/periods/work/PER-proposal-alephnan-20261226-approximation/Specification.lean) states all six conclusions in Mathlib language. The original replay used 447 additional modules, including the proof of the curve-period subspace theorem. Lean and Lean4Lean accepted the proofs in empty environments and agreed on all 140,671 names and declaration kinds. [Comparator](comparator.txt) accepted the six proofs by name. The three allowed axioms are `propext`, `Classical.choice` and `Quot.sound`. No priority claim. Independent mathematical review remains open.

## Scope and credits

This application uses Aravind Karthigeyan’s path and integral identity at `875dbf5d0a8af928acdc4b7a1ef16be962d6f356`, the [OpenAI approximation theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/PolynomialApproximation.lean) at `0a7d702ba75db81ba09de7600adeefcd637588c1` and the [fixed-coordinate proof](../PER-proposal-alephnan-20261225-fixed-loop/README.md). The one-variable polynomial and simultaneous bounds adapt parts of the [OpenAI challenge wrappers](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean) under [Apache 2.0](https://github.com/alephnan/CatalanTranscendence/blob/11620cbffa2105de0788cdd8411ab4aceebd79ae/approaches/periods/work/PER-proposal-alephnan-20261226-approximation/OPENAI-LICENSE.txt). The changes specialize to $G$, make the coefficient height explicit and use the internal real period field. The other original project material is under the [repository license](../../../../LICENSE).

Rafael Guevara assigned the formalization and integration. Codex (GPT-6, effort not exposed) and same-family agents implemented and checked the application. This author review is advisory. Check the field, quantifier order and height normalization independently.

Branch `research/PER-proposal-alephnan-20261226-approximation`, base `c3e3f0c123f2e5ba6c215ac8fb819fdca48aa0b3`. Scope this directory.
