# Project governance

**Maintainer: Rafael Guevara, [@alephnan](https://github.com/alephnan).** The project welcomes human and AI-assisted community research to review and improve the [Lean proof](lean/README.md) of transcendence of Catalan’s constant and extend its consequences. The repository has been public since 2026-12-26. Rafael controls its visibility and official publication.

## Roles

| Role | Responsibility and authority |
| --- | --- |
| Maintainer | Sets priorities; controls access, licensing and publication; assigns stewards; accepts claims and makes final merge decisions. |
| Delegated steward | Reserves IDs, coordinates scopes, checks dependencies and prepares integration within an explicit assignment. Delegation does not automatically authorize merges or access changes. |
| Contributor | Owns a bounded package, preserves source and credit, supplies reproducible evidence and responds to review. |
| Reviewer | Checks a stated revision, attacks gaps and records coverage and limitations. Discloses independence and AI assistance. |
| Automated agent | Performs assigned work under a responsible human. Records review qualification and evidence. Rafael retains authority over admission and merging. |

One person may hold several roles but must disclose self-review. Working alone does not grant maintainer authority.

## Scientific status and repository status

Evidence labels are **proved here**, **source statement checked**, **conditional**, **finite certificate**, **obstructed** and **open**. State the exact proposition, degree, family and hypotheses covered.

Separately, the review ledger records proposed, under review, archived without full validation, validated to a stated scope, superseded or withdrawn work. A merge, GitHub approval or green CI check is not a theorem. Unvalidated arguments in an archived package remain labeled when cited.

The [claim index](docs/knowledge/README.md) records what a package says and where to inspect it. Rafael records the scope admitted and the reviewed revision in the [ledger](docs/reviews/INDEX.md) before accepted summaries change. An alleged transcendence proof must address every nonzero integer polynomial. An algebraicity claim needs an exact nonzero polynomial relation.

## Decisions and disagreements

Attach claims, corrections and reviews to a result/PR with exact revisions. Prefer a missing implication or counterexample over confidence claims. Disputed claims stay conditional/open until objections are resolved. The maintainer records the decision and rationale; votes or test counts do not resolve mathematical objections.

Corrections preserve history. Link replaced claims, identify consumers and reopen their verification where necessary. Never erase unsuccessful approaches to make the project appear more advanced.

## Merge policy

Changes enter main through PRs. For each submission Rafael checks the closest prior claim, the change in knowledge or capability, its intended consumer and the proof or verification receipt. He may incorporate a reviewed claim, request a correction, redirect a duplicate, or decline a submission. Archival preservation requires a named downstream use and a reason that retaining the unfinished work is worth its cost. Record the reviewed SHA and admission mode. An agent may execute a specific merge only under explicit delegation for that revision.

Configure passing checks, stale-review dismissal, resolved conversations and code-owner review on main where supported. [CODEOWNERS](.github/CODEOWNERS) designates Rafael. Written policy and actual provider enforcement are separate; [repository settings](docs/repository-settings.md) records activation and any limitations.

Rafael may document an exception for his own PR or infrastructure recovery when another qualified reviewer is unavailable. Record the reason, exact commit, checks and lack of independent approval. Agents cannot invoke this exception themselves.

## Attribution and publication

Maintain [CONTRIBUTORS.md](CONTRIBUTORS.md) for incorporated, archival and superseded work. Maintaining the project does not imply authorship of every proof. Preserve third-party notices and AI disclosures. The repository's original material is under the [MIT License](LICENSE), selected by Rafael. Official releases and GitHub visibility remain maintainer decisions; these governance rules do not restrict the reuse rights granted by MIT.
