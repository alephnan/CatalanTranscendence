# Running a research session

Start at [NEXT.md](NEXT.md) for assignments and [AGENTS.md](AGENTS.md) for mathematical priorities, rate thresholds and authority. The session succeeds when the next researcher can make a better decision. Sometimes the entire handoff is the ID of an earlier result and the reason it already answers the question.

## Select one question

1. Pin canonical main and read the relevant track, the [claim index](docs/knowledge/README.md), the [review ledger](docs/reviews/INDEX.md) and live PRs. Search by mathematical object, synonyms and theorem. Compare the family, degree, index quantifier, assumptions and conclusion. A search miss calls for reading the track and primary literature. Record inaccessible sources.
2. For an open brief, compare plausible approaches before building anything. For each, name the closest result, the missing input, the cheapest test and the research decision either outcome would change. Prefer a question a reviewer can settle within the budget. The [review queue](NEXT.md) takes priority. For an assigned question, apply the same test within its scope.
3. Record the chosen question, baseline, success threshold, first falsifier, budget and stopping rule in the current assignment or working note. Name the person or result that needs the answer. Use the existing thread for coordination. Reserve a single writer and work directory as described in [CONTRIBUTING.md](CONTRIBUTING.md).

## Investigate and challenge

The default session is 60 minutes with the last 15 for checks. Pin sources to the actual version and theorem. For a new family, clear denominators, remove content, compute the three-size rate check and compare the analytical exponent with the required threshold before expanding a search. For a review, attack the strongest quantifier and try a boundary case. For a claimed counterexample, verify that it satisfies *every* premise.

When Rafael requests parallel work, the lead gives workers distinct questions, a common base, a time limit and one expected return each. A scout can check prior art, a constructor can work on the selected proof, and a challenger can try to falsify the pivotal implication from the statement and cited inputs. Read-only work can share a checkout. Writers use separate scopes. The lead reconciles disagreements by tracing the disputed inference and records unresolved objections. Workers return findings to the lead. One bounded contribution gets at most one submission. Reviewer independence follows [AGENTS.md](AGENTS.md).

## Decide what to retain

| Finding at the stopping point | Disposition |
| --- | --- |
| A stronger or equivalent result already covers the claim, the rate misses by a fixed factor on a familiar family, or the run exhausts its budget without new evidence | End locally with the closest reference and the reason to stop. |
| A new negative rate check would save someone on a live assignment a repeat calculation | Add the normalized margin, tested range and reopening condition to the existing authorized handoff. Label a finite observation at its tested scope. |
| A predecessor's receipt or proof needs correction, or another draft already owns the same question | Send the correction through the existing authorized submission, identifying the proposition, revision and affected consumers. With local-only authority, return the finding to the requester. |
| A proof settles a named subproblem, a counterexample breaks a stated inference, a class-wide obstruction changes the queue, or a review resolves a real obligation | Prepare the smallest reviewable contribution. State what future workers can do differently. A finite certificate qualifies when a named proof needs that witness. |
| Partial work is expensive to reconstruct and already has a named downstream use | Explain the preservation cost, consumer and remaining gap. Rafael may select exceptional archival intake. Otherwise retain a local handoff. |

For an admissible package, add its claim rows in `knowledge.json` beside the proof or receipt. Cite the precise prior result, evidence file and section, first open obligation and any downstream rows that need rechecking. An author records evidence. Rafael records admission in the ledger. Use the [index guide](docs/knowledge/README.md) for the distinction and commands.

## Verify and hand off

Run `python -B scripts/verify.py`, `python -B scripts/knowledge.py check --base <base-sha>` and the relevant package replay. For a dependency, open the cited file at its pinned revision and read the exact proposition. With the history available, `check --pins` checks those file references locally. Compare outputs with the written proof. Distinguish checks you ran, results supplied by others, and exploratory calculations. If an input changes, use `impact` and inspect the exact claims that rely on it. Keep unverified inputs visible as hypotheses.

Refresh main and the overlap search. Return the result ID, base, branch, submitted head if one exists, owned paths, evidence label, rung actually affected, checks and first open obligation. An authorized submission starts as a draft. If the result adds nothing durable, report the local stop directly.

## Assignment to give an agent

> Starting at NEXT.md, investigate one bounded question on the current canonical main. Identify the closest prior claim, the decision your answer would change, and the cheapest test that could end the investigation. Follow AGENTS.md and return the exact evidence and remaining obligation. A local stop with a source is successful. Use the time budget and submission authority in this assignment.

[Design evidence and examples from this repository](docs/agent-research-design.md)
