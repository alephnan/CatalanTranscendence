# Contributing to the proof

The main goal is to review, simplify and strengthen the [Lean proof](lean/README.md) of transcendence and its applications. [NEXT.md](NEXT.md) lists concrete review questions. Keep the mathematical statement, verification method and scope of each change explicit.

Rafael Guevara ([@alephnan](https://github.com/alephnan)) is the maintainer. See [GOVERNANCE.md](GOVERNANCE.md) for decision authority. GitHub access is limited to authorized collaborators. The project uses the [MIT License](LICENSE); repository access settings are separate from the rights granted by that license.

## Review or simplify a Lean file

- Locate the theorem in the [file guide](lean/README.md). Edit its source under `lean/`. Keep application imports out of the central proof. Add a new result as a separate theorem so reviewers can still check the earlier claim.
- Run `lake build` with the affected module name. For a dependency change, explain which mathematical lemma was removed, what remains external and how to reproduce the [module reports](verification/README.md#read-the-results).
- Keep the isolated propositions under `verification/` independent of the proof. Run the relevant [replay](verification/README.md) before claiming that the statement and axiom checks pass. Identify any checks that remain outstanding.
- Keep earlier receipts attached to their tested revision. Record review scope, assumptions, credits and the exact revision in the PR. The assignment and review rules below apply to research packages.

## Choose and reserve work

1. Read [AGENTS.md](AGENTS.md), the [registry](approaches/INDEX.md), relevant track notes, recent [logs](log/README.md) and [reviews](docs/reviews/INDEX.md). Explicit assignments take priority over [NEXT.md](NEXT.md).
2. Search the [claim index](docs/knowledge/README.md), track notes, primary literature and open PRs. Compare the object, degree, quantifiers, hypotheses and conclusion with the closest predecessor. State which decision your result would change and what would end the session locally. Disclose unavailable checks.
3. Record the question, proposed owner, track, write scope, dependencies, budget and stopping condition in the assignment. Reuse an existing issue when it already tracks that question. A separate issue is optional. Existing assignments already authorize their reserved scope. The maintainer or delegated steward allocates stable IDs such as `DET-0003` and records the active owner in the shared assignment or existing issue before concurrent work.
4. Without an assigned stable ID, local exploration may use `DET-proposal-<handle>-<YYYYMMDD>-<short-token>` or the equivalent track prefix. Do not consume an existing reservation. Submit the provisional package for assignment without changing the master registry; the steward retains its original reference when assigning a permanent ID.
5. Write new research in `approaches/<slug>/work/<ID>/`. Branch names should be `research/<ID>-<topic>`, `review/<ID>-<topic>` or `maintenance/<topic>`. One directory and branch have one writer. Isolate concurrent work in separate worktrees; do not switch another session's branch.

For a new track, propose a unique prefix, directory and README based on [templates/approach.md](templates/approach.md). The maintainer integrates the registry entry. Shared primitives and project policies require an explicit integration scope.

## When to use an issue

For one bounded, clearly assigned contribution, the PR can hold the coordination record and evidence. Create an issue within the assignment's publication authority when it serves a distinct purpose: discussion before a proposal exists, coordination across several contributions, or an unresolved question for future contributors. State that purpose and check for an existing issue first. One research question may have several linked PRs; each PR does not need its own issue. Keep revisions and review feedback in the existing PR.

Use `Refs #...` for partial progress or a continuing question. Use `Closes #...` only when merging the PR would resolve the issue's full stated scope; the maintainer decides whether to merge and close it. Proposing closure in an authorized PR does not grant an agent permission to merge or close issues independently. A merge does not itself establish mathematical acceptance. Assess existing issues individually: retain genuine open questions; close completed or duplicate records only within the authorized scope, with a link to the retained evidence and any remaining work.

## Package a finding

Keep notes, source, test commands and exact output together. Use [templates/claim-review.md](templates/claim-review.md) for the result's `README.md`. Include:

- The complete claim, quantifiers, coefficient field, normalization and implication toward transcendence or algebraicity.
- Human contributor, assistance used, base commit, result ID and precise write scope.
- Dependencies by result ID and full commit/version, with theorem numbers, hypotheses and review status. Pending dependencies remain provisional.
- Commands, environment/tool versions, runtime limits, deterministic inputs and output. Distinguish supplied evidence from checks actually run.
- Polynomial coefficients in ascending powers, primitive normalization, degree, height, $\ell^1$ norm, rational intervals and unresolved cases where applicable.
- A proof or scoped obstruction, an adversarial/self-check, and the next open question with a feasible first step.
- A package-local `knowledge.json` for new or revised work, with one entry per separately reusable claim or obligation. Follow the [record guide](docs/knowledge/README.md). Authors can supply this in their own directory. The steward can index a valuable historical claim when a new consumer needs it. Infrastructure handoffs identify the capability and verification in their PR. A ledger-only review records the reviewed revision and scope there.

Corrections must preserve prior evidence. Add a versioned correction or new result, identify what it supersedes, and retain the earlier source and credit. A source statement, test success, kernel build and independent review are different evidence.

## Submit and update a PR

Before submission, refresh main and the overlap search. Run `python -B scripts/verify.py`, `python -B scripts/knowledge.py check --base <base-sha> --pins` and the package-specific checks. Make the evidence inspectable and identify any unrun check and its consequence. For exceptional archival intake, identify the consumer, preservation cost and first remaining gap.

An assignment to contribute includes submission of a useful, verified result. For an explicitly local-only assignment, return the findings locally. Otherwise, push the scoped branch and open the PR **ready for review** using the template. Set `draft` to `false` when using the GitHub API or connector. Review can begin while hosted CI runs. Include the result ID and a concrete conclusion in the title. Avoid claims of novelty or complete transcendence unless established by the submission.

One PR should have one scientific or maintenance purpose. Separate shared-code refactors from unreviewed research unless required by a clearly explained dependency. Link any existing related issue, predecessor PRs and overlapping work. An absent issue does not block submission or review. Keep follow-ups within the same scope in the existing PR instead of opening duplicates.

For review revisions, identify the changed claim and affected dependencies, update tests/output and report the new head commit. Fetch canonical main before submission and at the start of a new research round. Resolve conflicts without erasing another contribution or rewriting frozen evidence. Prefer follow-up commits; never force-push another contributor's branch.

## Review and merge

The maintainer records review of the full submitted **head SHA** in [docs/reviews/INDEX.md](docs/reviews/INDEX.md), using [templates/pr-review.md](templates/pr-review.md).

| Admission decision | Meaning |
| --- | --- |
| Validated incorporation | A qualified review checks the exact claim and dependencies. Rafael records the scope admitted and its revision. |
| Archival intake by exception | Rafael identifies a consumer and a reason to preserve work with unresolved obligations. Its mathematical admission remains pending. |
| Changes requested / deferred | Name the missing implication, evidence or review qualification and the next test that could resolve it. |
| Decline or redirect | Link the stronger existing result or explain why the proposed change has no research use. Return a local handoff or retain the explanation in the existing PR. |
| Superseded / withdrawn | Source, reason and credit remain discoverable; replacement work is linked. |

Record scientific review qualification separately from decision authority. A human reviewer independent of authorship, or a different-family AI with no authoring context, can provide an independent proof review. Same-family, shared-context or unknown-independence reviews are advisory. Every reviewer states the scope and revision checked. Rafael makes the admission decision and merges or explicitly delegates a specific merge. New reviewable commits require a check of affected claims and consumers.

For a maintainer-authored PR, GitHub cannot provide self-approval. Seek another qualified collaborator's review when available. Until then, a documented maintainer exception may permit integration after checks; label it self-reviewed and list remaining verification. This is not independent mathematical endorsement or standing permission for an agent to bypass rules.

On integration the steward records the claim ID and scope, decision, review qualification, exact reviewed head and any distinct merge SHA in the ledger. Record the consequence for the next researcher and the first remaining obligation. Confirm that the cited files and propositions survived a squash. Update the registry, credits and dated log where the decision changes them. When a premise changes, use the index to find downstream claims, recheck the cited scope and leave unresolved uses provisional. Credit and link earlier work.

For tooling and documentation, the merged PR provides a permanent maintenance receipt linking the checked head, CI jobs, decision and integration commit. Link that receipt from the ledger when the capability affects future assignments. The PR and Git history supply the final SHA after integration.

## Credit, conduct and access

Credit actual contributors, predecessors, independent checkers and reviewers. Disclose substantial AI assistance with model/version and effort only when known. AI tools do not replace a responsible human contributor. Useful failed routes and superseded work retain attribution in [CONTRIBUTORS.md](CONTRIBUTORS.md).

Critique arguments and evidence respectfully. Submit original contributions under the [MIT License](LICENSE). Include applicable notices and compatible permission for third-party material. The maintainer controls repository invitations, visibility and official releases. Agents must stay within their assignment's publication authority; these workflow rules do not add restrictions to MIT-licensed reuse.
