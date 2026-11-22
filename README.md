# Catalan's constant and transcendence

A community research project maintained by **[Rafael Guevara (@alephnan)](https://github.com/alephnan)**, investigating whether

$$G=\beta(2)=\sum_{n\ge0}\frac{(-1)^n}{(2n+1)^2}$$

is transcendental over $\mathbb Q$. A proof must establish $P(G)\ne0$ for **every** nonzero $P\in\mathbb Z[X]$. A disproof must establish algebraicity, for example through one exact identity $P(G)=0$. Irrationality excludes degree one; a quadratic exclusion would still leave every higher algebraic degree to investigate.

**Neither final outcome has been established by this project.** We welcome independent approaches, exact computation, proof review, formalization, corrections and useful obstructions. The repository is private; participation is limited to collaborators the maintainer admits. A community workflow does not imply public access.

## Current research record

The initial session on 2026-11-22 supplied an exact rational enclosure

$$0.9159655941772190150455<G<0.9159655941772190150547.$$

It certified nonzero evaluations for all **3,617 primitive quadratics of coefficient height at most 10**, counting signs once. A separate argument obstructs one positive determinant family for the quadratic criterion. These are scoped results, not a transcendence proof. Original source checks and limits remain in the [dated log](log/2026-11-22.md) and [bibliography](BIBLIOGRAPHY.md); the repository migration adds no mathematical claim or independent formal build.

| Start here | Purpose |
| --- | --- |
| [Approach registry](approaches/INDEX.md) | Tracks, result IDs, dependencies and available tasks. |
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

GitHub access is required to clone this private repository. The verifier runs the 16 existing tests, compares the exact scan output with [ENC-0002.txt](approaches/enclosures/output/ENC-0002.txt), and checks local Markdown file links. Expected scan summary: `tested=3617 certified_nonzero=3617 unresolved=0`. It does not check external websites, prove prose arguments or replay Lean.

The underlying commands remain available:

```sh
python -B -m unittest -v shared.tests.test_catalan approaches.enclosures.tests.test_scan approaches.determinants.tests.test_lift
python -B -m approaches.enclosures.scan --terms 64 --height 10
```

## Contribute one reviewable result

Read [CONTRIBUTING.md](CONTRIBUTING.md), check existing issues/PRs, and choose one bounded question. Work on a feature branch in a unique result directory. Submit exact evidence, a claim review and the next unresolved obligation. Rafael owns final review and merging; automated reviewers assist that decision.

Research admission and mathematical status are separate. An archival merge may preserve a promising or failed construction while leaving its proof unvalidated. Only explicitly reviewed claims enter the accepted summary. See [GOVERNANCE.md](GOVERNANCE.md) and [repository controls](docs/repository-settings.md).

## Automated research setup

[AGENTS.md](AGENTS.md) is the agent entry point. The project Codex defaults in [.codex/config.toml](.codex/config.toml) remain:

```toml
model = "gpt-6.2-astra"
model_reasoning_effort = "max"
```

Use a trusted clone and verify the effective model and reasoning setting in the client before a project-assigned mathematical research run. Defaults alone do not establish the running configuration. Humans and explicitly authorized alternative tools can contribute under the same evidence rules. Maintenance and deterministic CI do not require an LLM. No global configuration change or machine-specific launcher is required.

## Project design and reuse

The collaboration design is inspired by [CrocSwap/integer-mult-bounds](https://github.com/CrocSwap/integer-mult-bounds): scoped research packages, preserved predecessor credit, reproducible checks and reviews tied to source revisions. This implementation is independent and scaled to this project's three tracks. [Design source record](docs/design-sources.md).

No repository-wide reuse license has been selected. This setup does not grant a public license or publish private material; source-specific notices and attribution remain applicable. The maintainer will make licensing or visibility decisions explicitly.
