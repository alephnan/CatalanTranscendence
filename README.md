# Catalan's constant and transcendence

Rafael's research question is whether the real number $G=\beta(2)=\sum_{n\ge0}(-1)^n/(2n+1)^2$ is transcendental over $\mathbb Q$. A proof must show $P(G)\ne0$ for **every** nonzero $P\in\mathbb Z[X]$. A disproof must prove algebraicity, for example with one exact identity $P(G)=0$. A result about irrationality excludes degree one. Ruling out quadratic irrationality excludes exact degree two. Even together, these leave every higher algebraic degree to investigate.

**First session, 2026-11-22.** An exact rational enclosure certifies $0.9159655941772190150455<G<0.9159655941772190150547$. It separates $G$ from the zeros of all 3,617 primitive quadratics of coefficient height at most 10, counting signs once. A separate proof shows why one positive determinant construction cannot deliver the bound needed to exclude degree two. The project has reached neither final outcome. [Enclosure and finite certificate](approaches/enclosures/README.md) � [Determinant obstruction](approaches/determinants/README.md) � [Session log](log/2026-11-22.md)

## Where to work

| Start here | Purpose |
| --- | --- |
| [Approach registry](approaches/INDEX.md) | Pick a track, find its assigned write scope and trace dependencies. |
| [Determinants and resultants](approaches/determinants/README.md) | Test primitive integer polynomials against the lower bound forced by a hypothetical algebraic conjugate. |
| [Analytic identities and periods](approaches/periods/README.md) | Study an explicit period $I$ with $\mathbb Q(I)=\mathbb Q(G)$, allowing either algebraicity or transcendence to transfer. |
| [Certified enclosures](approaches/enclosures/README.md) | Produce rational bounds, sign certificates and finite exclusions for the other tracks. |
| [Bibliography and statement audit](BIBLIOGRAPHY.md) | Check the exact targets of published theorems, formal proof claims and conditional arguments. |
| [Research instructions](AGENTS.md) and [next task](NEXT.md) | Start a bounded session with one owner, result ID and deliverable. |
| [Approach template](templates/approach.md) and [claim review](templates/claim-review.md) | Register an independent line of research or assess a result before another track uses it. |

## Reproduce the first session

Open PowerShell on MSI. The experiment uses Python 3.10 or later and only the standard library. The `-B` flag keeps bytecode caches out of the project.

~~~powershell
Set-Location -LiteralPath 'C:\Users\rafag\AgentsCode\CatalanTransendence'
python -B -m unittest -v shared.tests.test_catalan approaches.enclosures.tests.test_scan approaches.determinants.tests.test_lift
python -B -m approaches.enclosures.scan --terms 64 --height 10
~~~

The baseline is 16 passing tests, 3,617 certified nonzero evaluations and zero unresolved at the specified height. The experiment prints both exact rational endpoints for $G$, the width, and a witness with an interval for its norm-weighted value. [Reference output](approaches/enclosures/output/ENC-0002.txt)

## Start Codex with Astra 6.2 and MAX

The project defaults are in [.codex/config.toml](.codex/config.toml).

~~~toml
model = "gpt-6.2-astra"
model_reasoning_effort = "max"
~~~

Open the project in Codex and mark this exact folder trusted when the client offers the trust prompt. Codex loads project configuration only for trusted projects. The local Git root lets a session started in a track find this same project. On startup Codex reads `AGENTS.md` as research instructions. Model and reasoning selection come from the configuration or the launch flags. [Project configuration and trust](https://developers.openai.com/codex/config-file/config-advanced) � [Instruction discovery](https://developers.openai.com/codex/guides/agents-md/)

On MSI, the installed Windows app includes the CLI outside PowerShell's PATH. Resolve it from the package so the path continues to work across versioned installation directories.

~~~powershell
Set-Location -LiteralPath 'C:\Users\rafag\AgentsCode\CatalanTransendence'
$researchPackage = Get-AppxPackage -Name 'OpenAI.Codex'
$researchCli = Join-Path $researchPackage.InstallLocation 'app\resources\codex.exe'
& $researchCli --model gpt-6.2-astra --config "model_reasoning_effort='max'"
~~~

The inner single quotes make `max` a TOML string and survive PowerShell argument parsing. The executable on MSI reported `codex-cli 0.171.0-alpha.13`. With these flags its offline `debug models --bundled` command listed `max` for `gpt-6.2-astra`. No explicit trust entry for this folder was present in the user's TOML at setup. Confirm the folder in the client's trust prompt when offered. In the interactive session use `/model` to verify the effective pair, then enter `Read NEXT.md and carry out DET-0003`. If either setting is unavailable, stop there and preserve its error. The local catalog check did not start another authenticated research session. [Codex models and CLI selector](https://developers.openai.com/codex/models/) � [Reasoning-effort key](https://developers.openai.com/codex/config-reference)

For ordinary defaults, precedence runs from CLI flags and `--config`, through trusted project files (nearest to the working directory first), selected profile, user config, cloud-managed defaults, system config, and finally built-in defaults. Enforced organizational requirements can constrain those choices. This project's two-key file is a local default for future sessions. [Official configuration precedence](https://developers.openai.com/codex/config-file/config-basic)
