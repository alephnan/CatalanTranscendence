# Project governance

**Maintainer: Rafael Guevara, [@alephnan](https://github.com/alephnan).** The project welcomes human and AI-assisted community research toward deciding whether Catalan's constant is transcendental or algebraic over $\mathbb Q$. It remains private unless Rafael explicitly changes that decision.

## Roles

| Role | Responsibility and authority |
| --- | --- |
| Maintainer | Sets priorities; controls access, licensing and publication; assigns stewards; accepts claims and makes final merge decisions. |
| Delegated steward | Reserves IDs, coordinates scopes, checks dependencies and prepares integration within an explicit assignment. Delegation does not automatically authorize merges or access changes. |
| Contributor | Owns a bounded package, preserves source and credit, supplies reproducible evidence and responds to review. |
| Reviewer | Checks a stated revision, attacks gaps and records coverage and limitations. Discloses independence and AI assistance. |
| Automated agent | Performs assigned work under a responsible human. Its reviews are advisory unless a maintainer explicitly delegates a specific action. |

One person may hold several roles but must disclose self-review. Working alone does not grant maintainer authority.

## Scientific status and repository status

Evidence labels are **proved here**, **source statement checked**, **conditional**, **finite certificate**, **obstructed** and **open**. State the exact proposition, degree, family and hypotheses covered.

Separately, the review ledger records proposed, under review, archived without full validation, validated to a stated scope, superseded or withdrawn work. A merge, GitHub approval or green CI check is not a theorem. Unvalidated arguments in an archived package remain labeled when cited.

Accepted summaries change only after the maintainer reviews the relevant argument and dependencies. An alleged transcendence proof must address every nonzero integer polynomial. An algebraicity claim needs an exact nonzero polynomial relation. Numerical proximity establishes neither.

## Decisions and disagreements

Attach claims, corrections and reviews to a result/PR with exact revisions. Prefer a missing implication or counterexample over confidence claims. Disputed claims stay conditional/open until objections are resolved. The maintainer records the decision and rationale; votes or test counts do not resolve mathematical objections.

Corrections preserve history. Link replaced claims, identify consumers and reopen their verification where necessary. Never erase unsuccessful approaches to make the project appear more advanced.

## Merge policy

After initial bootstrap, changes enter main through PRs. Record the reviewed SHA and admission mode. Automated submissions require a maintainer decision; auto-merge is disabled by policy. A scoped authorization may let an agent execute a specific merge after its conditions are checked, but does not cover future revisions or other PRs.

Configure passing checks, stale-review dismissal, resolved conversations and code-owner review on main where supported. [CODEOWNERS](.github/CODEOWNERS) designates Rafael. Written policy and actual provider enforcement are separate; [repository settings](docs/repository-settings.md) records activation and any limitations.

Rafael may document an exception for his own PR or infrastructure recovery when another qualified reviewer is unavailable. Record the reason, exact commit, checks and lack of independent approval. Agents cannot invoke this exception themselves.

## Attribution and publication

Maintain [CONTRIBUTORS.md](CONTRIBUTORS.md) for incorporated, archival and superseded work. Maintaining the project does not imply authorship of every proof. Preserve third-party notices and AI disclosures. The repository's original material is under the [MIT License](LICENSE), selected by Rafael. Official releases and GitHub visibility remain maintainer decisions; these governance rules do not restrict the reuse rights granted by MIT.
