# The transcendence of Catalan's constant

[Read the illustrated proof](docs/proof/Catalan-transcendence.pdf) · [Edit the paper in LaTeX](docs/proof/README.md) · [Lean theorems](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/CatalanTranscendence.lean) · [Reproduce the checks](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/replay.md) · [Review record](docs/reviews/2026-12-25-catalan.md)

The paper is by **[Rafael Guevara](CONTRIBUTORS.md)**. See [how to cite the work](docs/proof/README.md#how-to-cite-the-work) and the [bibliography](BIBLIOGRAPHY.md).

This repository contains a Lean 4 proof that Catalan's constant

$$G=\beta(2)=L(2,\chi_{-4})=\sum_{j=0}^{\infty}\frac{(-1)^j}{(2j+1)^2}$$

is **transcendental over $\mathbb Q$**. Every nonzero $P\in\mathbb Z[X]$ satisfies $P(G)\ne0$. There is no restriction on its degree or coefficients.

The main result is stronger. Viewed in $\mathbb C$, $G$ is transcendental over $\overline{\mathbb Q}(\pi)$. A separate argument for $\pi$ gives algebraic independence of $\pi,G$ over the algebraic numbers. In particular $1,\pi^2,G$ are linearly independent over $\mathbb Q$, and $G-c\pi^2$ is transcendental for every rational $c$.

A [separate approximation theorem](approaches/periods/work/PER-proposal-alephnan-20261226-approximation/README.md) gives **irrationality exponent 2** for $G$ and every $G-c\pi^2$ with $c\in\mathbb Q$. For fixed $d\ge1$, the smallest $|P(G)|$ for $0\ne P\in\mathbb Z[X]$ of degree at most $d$ and maximum absolute coefficient at most $H$ is $H^{-d+o(1)}$. The theorem does not give an effective height threshold.

**Provenance.** [Aravind Karthigeyan](https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/upstream/WithOpenAI.lean) proved transcendence over $\mathbb Q$ in Lean using [OpenAI’s period theorems](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md). This project checks his proof and uses his construction for the larger field. See [prior and parallel work](BIBLIOGRAPHY.md#related-work-on-transcendence-and-approximation), including earlier results on the independent pair and the exponent. We make no priority claim.

## Find the theorem

The [main proof file](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/CatalanTranscendence.lean#L47) declares the following theorem in the namespace `CatalanTranscendence`.

```lean
theorem catalan_transcendental :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)
```

`catalan_hasSum` proves convergence of this series. `catalan_aeval_ne_zero` gives the integer polynomial statement directly. The [eleven statement specifications](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/Specification.lean) import only Mathlib. The formalization uses the standard Lean axioms `propext`, `Classical.choice` and `Quot.sound`. Independent mathematical review remains open.

An [alternative statement](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/Examples/FiniteSums.lean) uses only finite sums, order and arithmetic. It spells out convergence in $\varepsilon$–$N$ form and shows that every integer polynomial with a nonzero coefficient takes a nonzero value at the limit. [Separate proof check](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/replay.md#check-the-theorem-using-finite-sums)

The [Dirichlet beta example](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/Examples/BetaTwo.lean) identifies the same sum with Mathlib’s `LSeries` at 2. The [character proof](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/Examples/Character.lean) identifies $\chi_{-4}$ with the complex-valued version of Mathlib’s `ZMod.χ₄` and proves primitivity, oddness and transcendence of the L-series value over both fields.

## Proof idea

A relation at a period matrix transfers to a sequence of other matrices. One entry stays equal to $2\pi i$. A polynomial in three entries starts at $4iG$ and changes by the same nonzero amount at every step. A nonzero polynomial over $\mathbb Q(2\pi i)$ that vanished at $4iG$ would therefore have infinitely many distinct roots. [Proof note](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/proof.md)

[Aravind Karthigeyan](https://github.com/aravindkarthigeyan/catalan-transcendence/tree/875dbf5d0a8af928acdc4b7a1ef16be962d6f356) constructed the period matrices and proved the step is nonzero by a parity argument. [OpenAI’s transfer theorem](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence) preserves the polynomial relations for this sequence. [PR 192](approaches/periods/work/PER-proposal-alephnan-20261221-closed-series/README.md) checks his rational theorem. The [fixed-coordinate argument](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/README.md) keeps the loop period in the coefficient ring. It also proves the [two local dilogarithm identities](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/WeightTwo.lean) used in [PR 190](approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/README.md) as a consequence of independence.

## Check the proof

From a fresh clone on Linux x86-64 with the [listed prerequisites](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/replay.md), use an empty private directory on a disk with at least 12 GiB free. This command fetches the pinned sources and Lean, then builds the library dependencies and proofs from source.

```sh
pkg=approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop
work=$(mktemp -d "$HOME/catalan-check.XXXXXXXX")
python3 -B "$pkg/check.py" "$work" --from-source --jobs 4 --output "$work/checked"
```

The [reproduction guide](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/replay.md) also gives a faster route with pinned Mathlib cache files. Both compare the statements, test rejection of altered solutions, audit the axioms and replay the proof terms in Lean and Lean4Lean. See the [receipt](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/receipt.txt) for the exact inputs, results and additional checks.

The six [approximation statements](approaches/periods/work/PER-proposal-alephnan-20261226-approximation/Specification.lean) use a further theorem on curve periods. To check them using the same directory, follow the [additional build instructions](approaches/periods/work/PER-proposal-alephnan-20261226-approximation/replay.md).

## Research record

[Rafael Guevara](https://github.com/alephnan) maintains this private project. Its original search used finite certificates, analytic identities and determinant bounds. The [rational bounds](approaches/enclosures/output/ENC-0002.txt) from the [initial scan](log/2026-11-22.md) imply

$$0.9159655941772190150455<G<0.9159655941772190150547$$

The same scan tested 3,617 primitive quadratics of height at most 10, counting signs once. These checks remain useful for testing computations. Both period arguments are independent of the scan.

| Resource | Purpose |
| --- | --- |
| [Next session](NEXT.md) · [research workflow](autoresearch.md) | Current assignments and review priorities. |
| [Claim index](docs/knowledge/README.md) · [registry](approaches/INDEX.md) | Find results, dependencies and open obligations. |
| [Periods](approaches/periods/README.md) · [determinants](approaches/determinants/README.md) · [enclosures](approaches/enclosures/README.md) | Read the evidence and limits of earlier approaches. |
| [Review ledger](docs/reviews/INDEX.md) · [dated log](log/README.md) | Check the exact scope of each review and integration. |
| [Contributing](CONTRIBUTING.md) · [governance](GOVERNANCE.md) · [credit](CONTRIBUTORS.md) | Submit a scoped result or independent review. |

The normal CI job uses Python 3.10 or later on Windows and Linux. It exercises the mathematical baseline, enclosure scan, workflow tests, claim records and local Markdown links. The Lean proof requires the separate procedure above.

```sh
python -B scripts/verify.py
python -B scripts/knowledge.py show PER-20261225.fixed-loop
python -B scripts/knowledge.py impact PER-20261221.closed-series-replay
```

The underlying baseline checks can also run separately.

```sh
python -B -m unittest -v shared.tests.test_catalan approaches.enclosures.tests.test_scan approaches.determinants.tests.test_lift
python -B -m approaches.enclosures.scan --terms 64 --height 10
```

## Contribute one reviewable result

Use one work directory and one scoped branch for the selected question. Once a useful result passes its local checks, open the PR ready for review with the closest predecessor, precise change, supporting evidence and first remaining obligation. A separate issue is optional. When the earlier result already answers the question, return its reference and finish locally. [Contribution guide](CONTRIBUTING.md)

Rafael decides whether to incorporate the reviewed claim, preserve an exceptional archival submission, request changes or decline. Only explicitly admitted claims enter the accepted summary. [Governance](GOVERNANCE.md) · [Repository controls](docs/repository-settings.md) · [Evidence behind the workflow](docs/agent-research-design.md)

## Automated research setup

[AGENTS.md](AGENTS.md) is the agent entry point. The recommended Codex defaults in [.codex/config.toml](.codex/config.toml) are:

```toml
model = "gpt-6.3-astra"
model_reasoning_effort = "max"
```

These settings are recommendations, not requirements. Use the current model and effort setting or another suitable available setup without seeking a maintainer exception. A different, unavailable or unverifiable model is not a reason to pause research. Record actual runtime details when exposed by the client; otherwise record "not exposed" and continue. All contributors follow the same mathematical evidence and review standards. Maintenance and deterministic CI do not require an LLM.

## License

Original project material is licensed under the [MIT License](LICENSE). See the [third-party notices](THIRD_PARTY.md) for OpenAI’s Apache-licensed statement and proof excerpts, font licenses, software credits and externally fetched sources. The repository remains private.
