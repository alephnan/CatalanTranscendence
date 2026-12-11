# Catalan's constant and transcendence

A community research project maintained by **[Rafael Guevara (@alephnan)](https://github.com/alephnan)**, investigating whether

$$G=\beta(2)=\sum_{n\ge0}\frac{(-1)^n}{(2n+1)^2}$$

is transcendental over $\mathbb Q$. A proof must establish $P(G)\ne0$ for **every** nonzero $P\in\mathbb Z[X]$. A disproof must establish algebraicity, for example through one exact identity $P(G)=0$. Irrationality excludes degree one; a quadratic exclusion would still leave every higher algebraic degree to investigate.

**Neither final outcome has been established by this project.** We welcome independent approaches, exact computation, proof review, formalization, corrections and useful obstructions. The repository is private; participation is limited to collaborators the maintainer admits. A community workflow does not imply public access.

## Start a research session

Read [the current assignments](NEXT.md) to find a review or an open question. Before exploring a family, look up its strongest existing result and first open obligation. For example, these commands retrieve the enclosure and show which indexed claims depend on the triangle-rounding analysis.

```sh
python -B scripts/knowledge.py show ENC-0001.enclosure
python -B scripts/knowledge.py impact PR90.rounding
```

The [agent workflow](autoresearch.md) explains how to select a question, test it cheaply and decide whether the outcome merits a contribution. The [claim index](docs/knowledge/README.md) leads to source files and theorem locators. The [review ledger](docs/reviews/INDEX.md) records what Rafael has admitted.

## Research record

The initial session on 2026-11-22 supplied an exact rational enclosure

$$0.9159655941772190150455<G<0.9159655941772190150547.$$

It certified nonzero evaluations for all **3,617 primitive quadratics of coefficient height at most 10**, counting signs once. A separate argument obstructs one positive determinant family for the quadratic criterion. These are scoped results, not a transcendence proof. Original source checks and limits remain in the [dated log](log/2026-11-22.md) and [bibliography](BIBLIOGRAPHY.md); the repository migration adds no mathematical claim or independent formal build.

| Start here | Purpose |
| --- | --- |
| [Approach registry](approaches/INDEX.md) | Track histories, result IDs and links to prior work. |
| [Determinants and resultants](approaches/determinants/README.md) | Integer polynomials and algebraic conjugate bounds. |
| [Analytic identities and periods](approaches/periods/README.md) | An explicit period generating the same field as G. |
| [Certified enclosures](approaches/enclosures/README.md) | Rational bounds, sign certificates and finite exclusions. |
| [Next task](NEXT.md) / [automated research](autoresearch.md) | One bounded contribution and a clear stopping condition. |
| [Contributing](CONTRIBUTING.md) / [governance](GOVERNANCE.md) | Reservations, PR evidence, review and maintainer decisions. |
| [Review ledger](docs/reviews/INDEX.md) / [research log](log/README.md) | What was checked, at which revision, and what remains open. |
| [Contributor record](CONTRIBUTORS.md) | Credit for accepted, archival and superseded work. |

## Reproduce

Use Git and Python **3.10 or later**, on Windows, Linux or macOS. Current experiments require only the Python standard library. Run from the root of your clone (`python3` may be the command on your system):

```sh
git clone https://github.com/alephnan/CatalanTranscendence.git
cd CatalanTranscendence
python -B scripts/verify.py
```

GitHub access is required to clone this private repository. The verifier runs the 16 mathematical baseline tests and the workflow regression tests, compares the exact scan with [ENC-0002.txt](approaches/enclosures/output/ENC-0002.txt), and checks the claim index and local Markdown file links. The expected scan is `tested=3617 certified_nonzero=3617 unresolved=0`. Each submission also records the replay or evidence check for the claim under review.

The underlying commands remain available:

```sh
python -B -m unittest -v shared.tests.test_catalan approaches.enclosures.tests.test_scan approaches.determinants.tests.test_lift
python -B -m approaches.enclosures.scan --terms 64 --height 10
```

## Contribute one reviewable result

Use one work directory and one scoped branch for the selected question. A draft PR can coordinate a bounded contribution. A separate issue is optional. Include the closest predecessor, precise change, supporting evidence and first remaining obligation. When the earlier result already answers the question, return its reference and finish locally. [Contribution guide](CONTRIBUTING.md)

Rafael decides whether to incorporate the reviewed claim, preserve an exceptional archival submission, request changes or decline. Only explicitly admitted claims enter the accepted summary. [Governance](GOVERNANCE.md) · [Repository controls](docs/repository-settings.md) · [Evidence behind the workflow](docs/agent-research-design.md)

## Automated research setup

[AGENTS.md](AGENTS.md) is the agent entry point. The recommended Codex defaults in [.codex/config.toml](.codex/config.toml) are:

```toml
model = "gpt-6.2-astra"
model_reasoning_effort = "max"
```

These settings are recommendations, not requirements. Use the current model and effort setting or another suitable available setup without seeking a maintainer exception. A different, unavailable or unverifiable model is not a reason to pause research. Record actual runtime details when exposed by the client; otherwise record "not exposed" and continue. All contributors follow the same mathematical evidence and review standards. Maintenance and deterministic CI do not require an LLM.

## License

This project is licensed under the [MIT License](LICENSE). Copyright notices and applicable third-party notices must be preserved. The GitHub repository remains private; its access settings are separate from the permissions granted by the license.
