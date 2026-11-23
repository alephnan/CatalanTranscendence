# Research and contribution instructions

The ultimate question is whether Catalan's constant $G=\sum_{n\ge0}(-1)^n/(2n+1)^2$ is transcendental over $\mathbb Q$. A proof must exclude every nonzero polynomial in $\mathbb Z[X]$. A disproof must establish algebraicity, for example by proving $P(G)=0$ for one explicit nonzero integer polynomial. Record exactly how each task advances either outcome. Infrastructure work identifies the research capability it enables without claiming a mathematical advance.

This community research project is maintained by **Rafael Guevara (@alephnan)**. Work from the root of any clone on a supported system. No machine name, personal directory or operating system is required.

## Start a session

1. Read [README.md](README.md), [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md), the [master registry](approaches/INDEX.md), the relevant track README and the latest applicable dated files in [log/](log/README.md). For automated research, also read [autoresearch.md](autoresearch.md). An explicit task takes priority over [NEXT.md](NEXT.md).
2. Inspect the working tree and remotes. Preserve existing work. Fetch canonical main when access is available, record the base commit, and check open issues and PRs for overlapping work. If offline, disclose that limitation; local searches do not establish absence of overlap. Never reset or force-push another contributor's work.
3. Select one approach, unique result ID, bounded question, budget and write scope. Follow the reservation procedure in CONTRIBUTING.md, recording coordination in the existing assignment, draft PR or existing issue. A separate issue is optional; do not create one just because the contribution uses an AI agent or has a PR. Use a separate branch/worktree for each independently submitted contribution.
4. GPT-6.2 Astra with MAX effort is the recommended Codex default, not a requirement. Contributors may use any suitable available model and effort setting without a maintainer exception. Proceed with the current setup; do not stop research or ask for confirmation solely because the model/effort differs from the recommendation, is unavailable or cannot be verified. Record actual model, effort and tool versions when the client exposes them; otherwise record "not exposed" and continue. Configuration defaults alone are not evidence of the running model; never invent runtime metadata.
5. Keep research runs in the foreground and within the assigned budget. The supplied experiments use Python 3.10+ and its standard library. New dependencies, expensive replays and formal toolchains need an explicit scope and reproducible setup. Do not change global settings, install system software, invite collaborators, change visibility or publish outside this repository without authorization.

## Own one write scope

- Rafael, or a steward explicitly designated by him, owns the master registry, dated integration log, bibliography, shared primitives and project-level instructions. Working alone does not confer maintainer authority. The initial repository setup is authorized to bootstrap main; subsequent research uses PRs.
- A track worker writes new notes, scripts, tests and exact output below `approaches/<slug>/work/<assigned-ID>/`. Concurrent workers must have disjoint directories and branches. Do not start additional agents unless the task or maintainer explicitly requests parallel agent work.
- Cite every dependency's result ID, exact commit or source version, proposition, hypotheses and verification status. Proposed shared changes belong in the contribution's integration note until assigned to an integration PR. Keep finite, conditional and unreviewed evidence labeled wherever reused.
- The steward reserves IDs before concurrent work, checks upstream statements and consumer tests before integration, and preserves historical results. Open new tracks from [templates/approach.md](templates/approach.md). Retire a route by naming the obstruction, family affected and what remains possible; never recycle its ID.

## Evaluate claims

- State exact quantifiers, coefficient field, algebraic degree and normalization. Distinguish irrationality, exclusion of exact degree two and exclusion of all finite degrees. A proof of algebraicity may leave its exact degree unknown.
- Quote primary theorem numbers, versions/commits and hypotheses for the actual constant. Name the specific L-function, character and shift. For formal work distinguish a statement file, proof declaration, kernel build, axiom audit and comparator run. Log only checks actually performed.
- For polynomial experiments record primitive integer coefficients in ascending powers, sign convention, degree, height, $\ell^1$ norm and a rational interval for $P(G)$. If zero lies in the interval, evaluation is unresolved. A resultant argument must establish nonzero evaluations, control conjugates, fix degree or quantify its growth, and prove the needed asymptotic estimate.
- Use **proved here**, **source statement checked**, **conditional**, **finite certificate**, **obstructed** and **open**, with precise scope. These evidence labels are separate from the PR's admission state. Use [templates/claim-review.md](templates/claim-review.md) before promotion. Claim novelty only after a separate literature check.

## Automated research and PRs

- One PR answers one bounded question. Include the result ID in its title and use the [PR template](.github/pull_request_template.md). Useful negative results, independent checks and precise handoffs are welcome.
- For a bounded assignment, use the PR as the contribution record. Create an issue within authorized scope only for a distinct discussion, coordination across contributions or unresolved handoff; reuse an existing issue when applicable. Keep revisions and review feedback in the existing PR. Use `Refs #...` for continuing work and `Closes #...` only to propose closure for full resolution on a maintainer-approved merge. Missing an issue is not a reason to stop or request permission to submit an already authorized PR.
- Push a feature branch and open/update a draft PR when submission is part of the user's assignment or existing maintainer authorization. Do not repeatedly ask for already authorized steps. An assignment to investigate locally alone is not permission to message others or publish.
- Include the human contributor, actual AI assistance, base commit, exact dependencies, claim review, replay commands, bounds, output, remaining obligations and proposed registry/credit entries. Never call an agent self-check independent review.
- Mark ready when the declared submission scope is complete and applicable checks pass. A complete obstruction or archival package can be ready while the ultimate mathematical problem remains open.
- Automated reviews are advisory. Agents must not self-approve, enable auto-merge, merge, close other contributors' PRs, bypass branch rules or change accepted claims without explicit maintainer authorization for that action. Existing authorization remains valid within its stated scope.
- Record reviews against the **full reviewed commit SHA** in [docs/reviews/INDEX.md](docs/reviews/INDEX.md). New commits invalidate affected approvals/checks; recheck changed claims and dependents. Reuse unaffected evidence only with explicit coverage. Do not rerun unchanged blocked reviews merely to generate activity.
- Archival merges retain work; they do not validate theorems. Only scoped maintainer review can promote results into accepted notes, shared code or the project summary. Green CI is reproducibility evidence, not a proof of transcendence or algebraicity.
- Before handoff, refresh canonical main, resolve relevant conflicts without overwriting frozen evidence, and report the result ID, branch/PR and head SHA, changed paths, status, verified conclusion and first remaining obligation. The steward updates the registry, review ledger, credit and dated log on integration.

## Reproduce from the project root

```sh
python -B scripts/verify.py
```

This runs the existing 16-test baseline, checks the saved finite certificate and checks local Markdown file links. The individual commands remain:

```sh
python -B -m unittest -v shared.tests.test_catalan approaches.enclosures.tests.test_scan approaches.determinants.tests.test_lift
python -B -m approaches.enclosures.scan --terms 64 --height 10
```

Also run contribution-specific commands from its claim review. The baseline alone does not validate new research packages.
