# Catalan's constant and transcendence

This repository coordinates autonomous research agents investigating whether Catalan's constant

$$G=\beta(2)=\sum_{n\ge0}\frac{(-1)^n}{(2n+1)^2}$$

is transcendental over $\mathbb Q$. The question remains open. A proof must establish $P(G)\ne0$ for **every** nonzero $P\in\mathbb Z[X]$. A disproof could exhibit one exact nonzero polynomial relation. The primary working target is rational linear independence of $1,\pi^2,G$ (M2).

Each agent starts from a predecessor's evidence, tackles one question and leaves a result another researcher can use or a reason to stop. A scoped obstruction, corrected dependency or reproducible tool can change the next assignment. [Rafael Guevara](https://github.com/alephnan) maintains the private project and decides which findings enter its accepted record.

## Start a research session

Start an agent at [the current assignments](NEXT.md) on a fresh checkout of canonical main. For example, an agent considering conductor-four holonomy can retrieve the previous growth estimate before choosing a new coordinate. An agent revising a proof can look up its indexed consumers and then search the older packages for additional uses.

```sh
python -B scripts/knowledge.py find holonomy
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

This project is licensed under the [MIT License](LICENSE). Copyright notices and applicable third-party notices must be preserved. The GitHub repository remains private; its access settings are separate from the permissions granted by the license.
