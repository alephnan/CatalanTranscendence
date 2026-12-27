# The transcendence of Catalan’s constant

[Lean proof](lean/FixedLoop/Core.lean) · [Review by file](lean/README.md) · [Proof guide](docs/fixed-loop.md) · [Illustrated paper](docs/proof/Catalan-transcendence.pdf) · [Reproduce the checks](verification/README.md)

Catalan’s constant

$$G=\beta(2)=L(2,\chi_{-4})=\sum_{j=0}^{\infty}\frac{(-1)^j}{(2j+1)^2}$$

is **transcendental over $\overline{\mathbb Q}(\pi)$**. In particular, every nonzero integer polynomial has nonzero value at $G$. The proof is formalized in Lean 4. Independent mathematical review remains open.

## Start with the theorem

[Core.lean](lean/FixedLoop/Core.lean) proves `CatalanTranscendence.catalan_transcendental_over_qbar_pi` and deduces the rational case. With the [series notation](lean/FixedLoop/Series.lean) expanded, the latter reads

```lean
theorem catalan_transcendental :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)
```

The [independent statements](verification/Specification.lean) spell out every term using only Mathlib. The [finite-sum version](lean/Examples/FiniteSums.lean) gives an elementary formulation with $\varepsilon$–$N$ convergence and arbitrary integer coefficient lists.

| Result | Where to read |
| --- | --- |
| Convergence, the fixed-coordinate argument and the change of field | [Series](lean/FixedLoop/Series.lean) · [Transfer](lean/FixedLoop/Transfer.lean) · [Coefficients](lean/FixedLoop/Coefficients.lean) |
| Transcendence of $G$ and of $G-c\pi^2$ for every $c\in\mathbb Q$ | [Period calculation](lean/FixedLoop/Periods.lean) · [Main theorem](lean/FixedLoop/Core.lean) |
| Algebraic independence of $\pi,G$ over the algebraic numbers | [Transcendence of π](lean/Lindemann.lean) · [Joint theorem](lean/CatalanTranscendence.lean) |
| Dilogarithm values at $i$ and $-i$ and a derivation satisfying both weight-two identities | [Series evaluations](lean/WeightTwo/Dilogarithm.lean) · [Derivation](lean/WeightTwo/Derivation.lean) · [WeightTwo](lean/WeightTwo.lean) |
| Irrationality exponent $2$ for each shift, and sharp polynomial and simultaneous approximation bounds | [One variable](lean/Approximation/OneVariable.lean) · [Two variables](lean/Approximation.lean) · [Quantifiers and limits](docs/approximation.md) |
| Dirichlet beta and the primitive character modulo four | [BetaTwo](lean/Examples/BetaTwo.lean) · [Character](lean/Examples/Character.lean) · [Dirichlet](lean/Examples/Dirichlet.lean) |

## Build one file or the whole proof

Use [Elan](https://github.com/leanprover/elan) with the checked-in `lean-toolchain`. A [proof-only checkout](verification/README.md#optional-proof-only-checkout) is sufficient. From the repository root, the elementary layers can be checked with Mathlib alone.

```sh
lake build FixedLoop.Transfer
lake build Lindemann
```

The first target checks the fixed-coordinate lemma. The second checks [the proof of π’s transcendence](docs/lindemann.md) independently of the argument about $G$.

For the full argument, fetch the two pinned proof libraries. The default target includes the joint theorem. The applications are separate targets.

```sh
python3 -B verification/upstream/prepare.py --lake
lake build
lake build WeightTwo Approximation Examples
```

You can [trace the dependencies of one theorem](verification/README.md#trace-a-single-theorem) down to individual external declarations. The [verification guide](verification/README.md) also covers accelerated builds, isolated statement checks and the two kernel replays. The [file guide](lean/README.md) lists each module’s role and the first place to look when changing it.

## What the proof uses

A polynomial relation at a period matrix transfers to an orbit of matrices. One entry stays equal to $2\pi i$. A polynomial in three entries starts at $4iG$ and moves by a fixed nonzero step. A polynomial relation over $\mathbb Q[2\pi i]$ would therefore give infinitely many distinct roots of one nonzero polynomial. [Follow the argument](docs/fixed-loop.md).

[Aravind Karthigeyan](https://github.com/aravindkarthigeyan/catalan-transcendence/tree/875dbf5d0a8af928acdc4b7a1ef16be962d6f356) proved the rational case in Lean and supplied the period matrices and the parity calculation. This development proves the stronger coefficient-field result directly from his construction.

The proof uses [OpenAI’s period machinery](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence). [Readiness](lean/FixedLoop/Readiness.lean) and [Rigidity](lean/FixedLoop/Rigidity.lean) show which inputs enter the central proof. [Dyadic.lean](lean/FixedLoop/Dyadic.lean) states the narrower transfer property that would suffice for these matrices. The [dependency comparison](verification/receipt.md) shows which parts still use OpenAI results and how to count them. The approximation results additionally use the [curve-period subspace argument](lean/Approximation/Laws.lean).

The paper is by **[Rafael Guevara](CONTRIBUTORS.md)**. See [citation and LaTeX source](docs/proof/README.md), [prior and parallel work](BIBLIOGRAPHY.md#related-work-on-transcendence-and-approximation) and [third-party licenses](THIRD_PARTY.md). No priority claim is made.

## Review and improve

Start with [open review tasks](NEXT.md) and the [contribution guide](CONTRIBUTING.md). The [research archive](approaches/INDEX.md), [claim index](docs/knowledge/README.md) and [dated review record](docs/reviews/2026-12-25-catalan.md) preserve previous investigations and their evidence. Original project material is available under the [MIT license](LICENSE).
