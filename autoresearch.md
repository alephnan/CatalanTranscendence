# Running a research session

For proof maintenance, start at the [Lean file guide](lean/README.md) and the [verification instructions](verification/README.md). The workflow below covers the research archive and new research packages.

Start at [NEXT.md](NEXT.md) for assignments and [AGENTS.md](AGENTS.md) for mathematical priorities, rate thresholds and authority. The session succeeds when the next researcher can make a better decision. Sometimes the entire handoff is the ID of an earlier result and the reason it already answers the question.

## Select one question

1. Pin canonical main and read the relevant track, the [claim index](docs/knowledge/README.md), the [review ledger](docs/reviews/INDEX.md) and live PRs. Search by mathematical object, synonyms and theorem. Compare the family, degree, index quantifier, assumptions and conclusion. A search miss calls for reading the track and primary literature. Record inaccessible sources.
2. For an open brief, compare plausible approaches before building anything. For each, name the closest result, the missing input, the cheapest test and the research decision either outcome would change. Prefer a question a reviewer can settle within the budget. The [review queue](NEXT.md) takes priority. For an assigned question, apply the same test within its scope.
3. Record the chosen question, baseline, success threshold, first falsifier, budget and stopping rule in the current assignment or working note. Name the person or result that needs the answer. Use the existing thread for coordination. Reserve a single writer and work directory as described in [CONTRIBUTING.md](CONTRIBUTING.md).

## Investigate and challenge

The default session is 60 minutes with the last 15 for checks. Pin sources to the actual version and theorem. For a new family, clear denominators, remove content, compute the three-size rate check and compare the analytical exponent with the required threshold before expanding a search. For a review, attack the strongest quantifier and try a boundary case. For a claimed counterexample, verify that it satisfies *every* premise.

One agent can run the whole session. When Rafael requests parallel work, the lead chooses the smallest team that can resolve distinct uncertainties within the assignment's time and compute budget. Give each worker a common base, one question, a deadline and an expected return. A scout can check prior art while a challenger tests a pivotal implication. Keep one writer per package. Stop or redirect dependent work as soon as a counterexample, duplicate or failed rate settles the question. The lead reconciles disagreements against the cited inference and returns one handoff for the question. Reviewer independence follows [AGENTS.md](AGENTS.md).

## Decide what to retain

| Finding at the stopping point | Disposition |
| --- | --- |
| A stronger or equivalent result already covers the claim, the rate misses by a fixed factor on a familiar family, or the run exhausts its budget without new evidence | End locally with the closest reference and the reason to stop. |
| A new negative rate check would save someone on a live assignment a repeat calculation | Add the normalized margin, tested range and reopening condition to the existing authorized handoff. Label a finite observation at its tested scope. |
| A predecessor's receipt or proof needs correction, or an existing PR already covers the same question | Coordinate the correction through the existing assignment or PR, identifying the proposition, revision and affected consumers. For local-only work, return the finding to the requester. |
| A proof settles a named subproblem, a counterexample breaks a stated inference, a class-wide obstruction changes the queue, or a review resolves a real obligation | Prepare the smallest reviewable contribution. State what future workers can do differently. A finite certificate qualifies when a named proof needs that witness. |
| Partial work is expensive to reconstruct and already has a named downstream use | Explain the preservation cost, consumer and remaining gap. Rafael may select exceptional archival intake. Otherwise retain a local handoff. |

For an admissible package, add its claim rows in `knowledge.json` beside the proof or receipt. Cite the precise prior result, evidence file and section, first open obligation and any downstream rows that need rechecking. An author records evidence. Rafael records admission in the ledger. Use the [index guide](docs/knowledge/README.md) for the distinction and commands.

## Verify and hand off

Run `python -B scripts/verify.py`, `python -B scripts/knowledge.py check --base <base-sha> --pins` and the relevant package replay. Use a clone with the cited history for the pin check. Open each dependency file at its pinned revision and read the proposition. Compare the replay with the written proof. Distinguish checks you ran, results supplied by others and exploratory calculations. If an input changes, use `impact` and search the older packages for additional consumers. Keep unverified inputs visible as hypotheses.

Refresh main and the overlap search. For a useful contribution that passes its scoped checks, open the PR ready for review and include its link in the handoff. Return the result ID, base, branch, head, owned paths, evidence label, rung actually affected, checks and first open obligation. For local-only assignments or a result already covered, report the outcome locally.

## Assignment to give an agent

> Starting at NEXT.md, investigate one bounded question on the current canonical main. Identify the closest prior claim, the decision your answer would change, and the cheapest test that could end the investigation. Follow AGENTS.md and use the assigned time budget. Return the exact evidence and remaining obligation. Open a ready-for-review PR for a useful, verified result unless the assignment specifies local-only work. A local stop with a source is successful.

[Design evidence and examples from this repository](docs/agent-research-design.md)
