# Bounded automated research

Use this guide for open-ended research contributions. Explicit tasks take precedence. The goal is to prove or disprove transcendence of Catalan's constant over $\mathbb Q$; a useful session may deliver only a lemma, audit, finite certificate, obstruction or handoff.

1. Read [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md), the [registry](approaches/INDEX.md), relevant track notes and recent [reviews](docs/reviews/INDEX.md). Check canonical main and open issues/PRs for changed priorities and overlap. Record access limitations.
2. Select one assigned question or a task from [NEXT.md](NEXT.md). Reserve an ID/scope using CONTRIBUTING.md. Record the owner, scope, success criterion, first falsifiable test, dependencies and stopping rule in the existing assignment or draft PR, or reuse an existing issue. A separate issue is optional; do not create one solely to accompany the contribution.
3. Unless assigned otherwise, budget **60 minutes**, reserving the final quarter for verification and handoff. Keep work in the foreground. Do not launch recurring/background research, paid compute, extra agents or a formal-toolchain installation merely because this guide exists.
4. Use the current model/effort or another suitable available setup. GPT-6.2 Astra with MAX effort is recommended only; model availability or unverifiable runtime selection must not block the session or trigger a confirmation request. Record the actual environment, base commit and model/effort when exposed (otherwise "not exposed"). Preserve failed constructions and exact output in the package.
5. Stop at the budget or a proved obstruction to the chosen family. Changing mechanisms needs a new bounded question and overlap check. Finite failure is not an all-index obstruction.
6. Produce a [claim review](templates/claim-review.md), run baseline and relevant package checks, and identify the first remaining obligation. A precise local handoff is valid; do not manufacture a PR-sized conclusion.
7. If submission is authorized, push the scoped branch and open/update one draft PR. Link related issues when they exist. Create an issue only within authorized scope for a distinct discussion, coordination across contributions or unresolved handoff. Keep revisions and review feedback in the PR. Mark ready when its declared scope is complete. Do not merge or self-approve. When assigned review work, consult the review ledger and do not repeat unchanged blocked reviews.

For separately authorized repeated sessions, fetch canonical main at each new round and before major pivots/submission. Preserve ongoing work, pin the refreshed base for new tasks and read changed instructions/dependencies. Fetching does not update the working tree or validate pending work.

## Optional assignment prompt

This prompt grants submission authority only when a user actually gives it to an agent. Reading the example grants nothing.

> Contribute one bounded result to this private CatalanTranscendence repository. Read current AGENTS.md, CONTRIBUTING.md, the registry and autoresearch.md first. Follow my explicit task, if any; otherwise choose a non-overlapping question from NEXT.md. Use a suitable available model and effort setting; GPT-6.2 Astra/MAX is a recommendation, not a prerequisite. Work within a 60-minute budget, with the final quarter for checks. Preserve evidence and predecessor credit in your assigned directory. You may push your scoped feature branch, open/update a draft PR and post task-related status in that PR or its existing issue. Report the exact result, review state and next obligation. Do not merge, close others' submissions, invite collaborators, change visibility or publish outside this repository.
