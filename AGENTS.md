# Research instructions

The ultimate question is whether Catalan's constant $G=\sum_{n\ge0}(-1)^n/(2n+1)^2$ is transcendental over $\mathbb Q$. A proof must exclude every nonzero polynomial in $\mathbb Z[X]$. A disproof must establish algebraicity, for example by proving $P(G)=0$ for one explicit nonzero integer polynomial. Record exactly how each task advances either outcome.

## Start a session

1. Work on MSI from `C:\Users\rafag\AgentsCode\CatalanTransendence`. Read the [project overview](README.md), [master approach registry](approaches/INDEX.md), the relevant track README and the [latest setup log](log/2026-11-22.md). Read any newer dated log applicable to the work.
2. Select one approach, result ID, bounded question and write scope. Use the [next-task prompt](NEXT.md) if no track was specified. This project's requested local Codex settings are GPT-6.2 Astra with MAX effort. The CLI or trusted project configuration selects them. Check the client's effective selection at startup. If the pair is unavailable, report that condition and stop the research run.
3. Work locally in the assigned directory. Keep research runs in the foreground and within the stated budget. Use the Python standard library for the supplied experiments. Preserve pre-existing notes, failed constructions and exact output. Follow the user's project-only scope for settings, installation, publication and sharing.

## Own one write scope

- One integrating session is the steward of the registry, dated master log, bibliography, shared primitives and project-level files. A solo session can act as steward. The steward reserves unique track-prefixed IDs and assigns the writer and path before concurrent work starts.
- A track worker reads all needed files and writes its new work below `approaches/<slug>/work/<assigned-ID>/`. Keep proof notes, scripts, tests and output for that result together. Two concurrent workers get disjoint directories, including when they work in one approach. Promotion into a track's permanent notes or code is a steward operation.
- A worker proposes an index entry or shared change in its own result note. It cites the upstream result ID, exact version or path, proposition, hypotheses and verification status. The steward checks the upstream statement, assumptions and consumer tests before recording the dependency or changing shared code. Keep finite or conditional evidence labeled wherever it is reused.
- Open a new approach from the [approach template](templates/approach.md). Retire a route by recording the obstruction, the family affected and what remains possible. Preserve the ID and historical result.

## Evaluate claims

- State the exact quantifiers, coefficient field, algebraic degree and normalization. Distinguish $G\notin\mathbb Q$, exclusion of degree two, and exclusion of all finite degrees. A proof of algebraicity may leave its exact degree unknown.
- Quote primary theorem numbers, version or commit and hypotheses for the actual constant. Name the specific $L$-function, character and shift. For formal work, distinguish a statement file, a proof declaration, a kernel build, the axiom audit and a comparator run. Log only the checks actually performed.
- For polynomial experiments record primitive integer coefficients in ascending powers, sign convention, degree, height, $\ell^1$ norm and a rational interval for $P(G)$. If zero lies in the interval, mark the evaluation unresolved. For a resultant argument exhibit nonzero evaluations, control conjugates, fix degree or quantify its growth, and prove an asymptotic estimate.
- Use the labels **proved here**, **source statement checked**, **conditional**, **finite certificate**, **obstructed** and **open** with their scope. Include the exact command, run bounds and output for computations. Use the [claim and proof review](templates/claim-review.md) before promoting a result. Claim novelty only after a separate literature check.

## Reproduce the baseline from the project root

~~~powershell
python -B -m unittest -v shared.tests.test_catalan approaches.enclosures.tests.test_scan approaches.determinants.tests.test_lift
python -B -m approaches.enclosures.scan --terms 64 --height 10
~~~

On handoff, give the result ID, changed files, status, verified conclusion and first remaining mathematical obligation. The steward adds that summary to the single master registry and the dated log.
