# Contributors and credit

**Rafael Guevara** ([@alephnan](https://github.com/alephnan)) initiated and maintains CatalanTranscendence. He set the research questions, directed the verification and integration work, and is the author of [*The transcendence of Catalan’s constant*](docs/proof/Catalan-transcendence.pdf). When citing the paper, include the version and date on its title page. [Citation metadata](CITATION.cff) · [Bibliography](BIBLIOGRAPHY.md) · [Software, sources and licenses](THIRD_PARTY.md)

## Whose results the proof uses

**Aravind Karthigeyan** gave a [complete Lean proof of transcendence over the rationals](https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/upstream/WithOpenAI.lean) using OpenAI’s period theorems. His work supplies the paths, comparison matrices, series identity, sign argument and nonzero step. The local [period argument](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/FixedLoop/Periods.lean) follows his [comparison proof](https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/Catalan/Comparison.lean#L132) in choosing the automorphism and applying transfer to its powers.

**OpenAI** is the institutional author of the [mathematical release](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/README.md). Its [family 382](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) supplies the curve constructions, polynomial transfer theorem and approximation results. The local derivation corollary uses OpenAI’s [field extension lemma](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Shared/FieldDerivation.lean). [Family 005](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/005.md) supplies the series definition. The transcendence proof does not assume the earlier irrationality theorem.

Several authors had already reported transcendence, algebraic independence or sharp approximation results for this constant. See [related work and the distinction between the proofs](BIBLIOGRAPHY.md#related-work-on-transcendence-and-approximation). This project makes no priority claim.

## Work in this repository

| Record | Contribution |
| --- | --- |
| [PR 190](approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/README.md) | A conditional reduction using derivations, the two dilogarithm evaluations at $i,-i$ and an [audit of OpenAI’s Dirichlet results](approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/source-audit.md). |
| [PR 192](approaches/periods/work/PER-proposal-alephnan-20261221-closed-series/README.md) | Pinned preparation and a replay of Karthigeyan’s theorem against the real series. |
| [PR 197](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/README.md) | A proof retaining $2\pi i$ in the coefficient ring. It yields transcendence over $\overline{\mathbb Q}(\pi)$. A separate action gives the independent pair, then the local derivation identities. |
| [PR 198](approaches/periods/work/PER-proposal-alephnan-20261226-approximation/README.md) | Membership in the curve period field from Karthigeyan’s integral, followed by sharp approximation results from OpenAI’s subspace theorem. Two proofs [adapt OpenAI’s wrappers](approaches/periods/work/PER-proposal-alephnan-20261226-approximation/Approximation.lean#L14). |
| [PR 199](https://github.com/alephnan/CatalanTranscendence/pull/199) and [PR 200](https://github.com/alephnan/CatalanTranscendence/pull/200) | [Illustrated proof and editable XeLaTeX edition](docs/proof/README.md), with the [record of the checked revisions and review limits](docs/reviews/2026-12-25-catalan.md). |
| [PR 201](https://github.com/alephnan/CatalanTranscendence/pull/201) | [Finite sums formulation](approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/Examples/FiniteSums.lean) of the rational result, with convergence in $\varepsilon$–$N$ form and a separate check of the integer coefficients. |

## Earlier research

Rafael directed the [initial enclosures, determinants and period investigations](log/2026-11-22.md) and authorized the [November 26 archival intake](docs/reviews/2026-11-26-branch-backlog.md). He commissioned the [twelve manuscripts reviewed on December 12](docs/reviews/2026-12-12-open-prs.md). Original, corrected and superseded contributions retain their individual source credits and review status in the [review ledger](docs/reviews/INDEX.md) and [package records](docs/knowledge/README.md).

## AI assistance and review

- **OpenAI tools.** Rafael used ChatGPT and Codex for research, calculations, formalization, repository management, replays and writing. This includes the initial ENC-0001/0002, DET-0001/0002 and PER-0001 packages. Codex assisted with the November archival recovery and checks and with the December 12 manuscripts, reviews and three corrections. The current proof, checks and paper used Codex (GPT-6, effort not exposed) and specialist agents from the same model family.
- **Anthropic tools.** Claude Fable 5.2 was used for the [cross-family review of five earlier proofs](approaches/periods/work/PER-proposal-alephnan-20261211-independent-review/review.md) in PR 123 and [PR 124’s conditional calculation](approaches/determinants/work/DET-proposal-alephnan-20261211-moving-pole-slopes/README.md) for $G\pm\pi^2/16$ using Sean Litsey’s method. Rafael’s [Claude Code session](approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/README.md) produced the earlier PR 190 reduction.

The tools supplied assistance. No staff review or endorsement by either provider is implied. The reviews of the present formalization are advisory. Independent mathematical review remains open.

For future integrations, record each contributor’s requested name or handle, role, result ID, PR, reviewed revision, predecessor credit, admission status and assistance used. Preserve earlier credits after corrections.
