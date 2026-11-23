# Contributing research

The project aims to prove or disprove transcendence of Catalan's constant over $\mathbb Q$. A contribution can address one degree, establish a lemma, produce a finite certificate, audit a dependency, falsify a construction or identify a precise missing step. State that contribution without inflating it to the final goal.

Rafael Guevara ([@alephnan](https://github.com/alephnan)) is the maintainer. See [GOVERNANCE.md](GOVERNANCE.md) for decision authority. GitHub access is limited to authorized collaborators. The project uses the [MIT License](LICENSE); repository access settings are separate from the rights granted by that license.

## Choose and reserve work

1. Read [AGENTS.md](AGENTS.md), the [registry](approaches/INDEX.md), relevant track notes, recent [logs](log/README.md) and [reviews](docs/reviews/INDEX.md). Explicit assignments take priority over [NEXT.md](NEXT.md).
2. Check open issues and PRs for semantic overlap: compare the family, degree, hypotheses and conclusion, not just titles. A negative search does not establish novelty. Disclose unavailable remote checks.
3. Record the question, proposed owner, track, write scope, dependencies, budget and stopping condition in the existing assignment or draft PR; reuse an existing issue when it already tracks that question. A separate issue is optional. Do not create one solely to accompany a PR. Existing assignments already authorize their reserved scope. The maintainer or delegated steward allocates stable IDs such as `DET-0003` and records the active owner in the shared assignment, draft PR or existing issue before concurrent work.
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
- Proposed registry and credit entries. Do not silently promote your own result or alter another package's evidence.

Corrections must preserve prior evidence. Add a versioned correction or new result, identify what it supersedes, and retain the earlier source and credit. A source statement, test success, kernel build and independent review are different evidence.

## Submit and update a PR

When the assignment includes submission, push the scoped branch and open a **draft PR** using the template. Include the result ID and a concrete conclusion in the title. Avoid claims of novelty or complete transcendence unless established by the submission.

One PR should have one scientific or maintenance purpose. Separate shared-code refactors from unreviewed research unless required by a clearly explained dependency. Link any existing related issue, predecessor PRs and overlapping work. An absent issue does not block submission or review. Keep follow-ups within the same scope in the existing PR instead of opening duplicates.

Run `python -B scripts/verify.py` and package-specific checks. List unavailable or deliberately unrun checks and their implications. Mark ready when the declared scope is complete, evidence is available and applicable checks pass. An archival submission may be complete while a mathematical obligation remains open; state that requested admission mode.

For review revisions, identify the changed claim and affected dependencies, update tests/output and report the new head commit. Fetch canonical main before submission and at the start of a new research round. Resolve conflicts without erasing another contribution or rewriting frozen evidence. Prefer follow-up commits; never force-push another contributor's branch.

## Review and merge

The maintainer records review of the full submitted **head SHA** in [docs/reviews/INDEX.md](docs/reviews/INDEX.md), using [templates/pr-review.md](templates/pr-review.md).

| Admission decision | Meaning |
| --- | --- |
| Validated incorporation | Named claims and dependencies checked to the stated scope; accepted notes/shared code may be updated. |
| Archival intake | Isolated work retained with unresolved obligations; no promotion into accepted mathematics or shared primitives. |
| Changes requested / deferred | A concrete correctness gap, missing evidence, overlap or budget limit remains. |
| Superseded / withdrawn | Source, reason and credit remain discoverable; replacement work is linked. |

CI does not decide these states. Agent reviews are advisory and disclose whether the reviewer shares the authoring session/model context. No agent may impersonate human approval. Rafael merges or explicitly delegates a scoped merge decision. New reviewable commits require rechecking affected claims and refreshing approval; an older review does not automatically apply to a new head.

For a maintainer-authored PR, GitHub cannot provide self-approval. Seek another qualified collaborator's review when available. Until then, a documented maintainer exception may permit integration after checks; label it self-reviewed and list remaining verification. This is not independent mathematical endorsement or standing permission for an agent to bypass rules.

The steward updates the registry, review ledger, credits and dated log on integration. Closing duplicate or superseded work must identify its retained artifact and preserve credit. Do not close changed or partly incorporated submissions as complete.

## Credit, conduct and access

Credit actual contributors, predecessors, independent checkers and reviewers. Disclose substantial AI assistance with model/version and effort only when known. AI tools do not replace a responsible human contributor. Useful failed routes and superseded work retain attribution in [CONTRIBUTORS.md](CONTRIBUTORS.md).

Critique arguments and evidence respectfully. Submit original contributions under the [MIT License](LICENSE). Include applicable notices and compatible permission for third-party material. The maintainer controls repository invitations, visibility and official releases. Agents must stay within their assignment's publication authority; these workflow rules do not add restrictions to MIT-licensed reuse.
