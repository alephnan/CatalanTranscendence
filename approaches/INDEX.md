# Research archive and approach registry

The current [Lean proof](../lean/README.md), [mathematical guide](../docs/fixed-loop.md) and [checks](../verification/README.md) live outside this tree. Dated packages here preserve the questions, evidence and review status of earlier work. Their original identifiers remain searchable in the [claim index](../docs/knowledge/README.md).

Every approach serves the same decision about $G$ over $\mathbb Q$. Transcendence requires excluding every nonzero integer polynomial. A disproof requires proving algebraicity. Rafael Guevara (@alephnan) maintains this registry, or explicitly delegates a steward to integrate changes through PRs. The steward coordinates ID allocation and cross-track dependency review; Rafael owns final acceptance. See [governance](../GOVERNANCE.md) and [contribution procedure](../CONTRIBUTING.md).

Start new work at the [priority reviews and current assignments](../NEXT.md). Retrieve a claim, its dependencies and the next obligation through the [knowledge index](../docs/knowledge/README.md). The table below identifies track ownership and historical assignments.

| Approach | Direction and current result | Scope history |
| --- | --- | --- |
| [Determinants and resultants](determinants/README.md) · DET | Seek a sequence that excludes a fixed algebraic degree, then cover every degree. DET-0001 gives the criterion. DET-0002 proves an obstruction for one quadratic family. | [DET-0003](determinants/work/DET-0003/README.md) is archived. The [research paths](../docs/research-paths/README.md) describe subsequent work. |
| [Analytic identities and periods](periods/README.md) · PER | [PER-20261225.fixed-loop](periods/work/PER-proposal-alephnan-20261225-fixed-loop/README.md) proves transcendence of $G$ over $\overline{\mathbb Q}(\pi)$ in Lean. The independent pair gives M2. [Review scope](../docs/reviews/2026-12-25-catalan.md). PER-0001 is the earlier integral reduction. | `periods/work/PER-0002/` was proposed for a separate derivation of the period identity. |
| [Certified computation](enclosures/README.md) · ENC | Certify nonzero polynomial values, disqualify candidate relations, and evaluate witnesses for proposed proofs. ENC-0001 proves the enclosure. ENC-0002 exhausts one finite box. | `enclosures/work/ENC-0003/` was proposed for a further certificate. A new finite exclusion requires a named proof that consumes the witness. |

The write scopes above are relative to `approaches/` and are created on assignment. The former DET-0003 reservation now contains its archived submission. Record the owner and scope in the shared assignment or existing issue before concurrent work. A separate task issue is optional. The initial research results below retain their recorded evidence; migration into GitHub is not a new independent proof review.

| Result | Status and dependency reviewed at setup |
| --- | --- |
| ENC-0001 | Proved here from finite geometric remainders. Provides exact strict bounds for $G$ and its shifted tails. |
| ENC-0002 | Finite certificate. The enumerator uses ENC-0001 and interval Horner arithmetic. [Exact output](enclosures/output/ENC-0002.txt) |
| DET-0001 | Proved here by the integer resultant, conditional only in its application to a hypothetical degree $t$. |
| DET-0002 | Proved here for the stated family using the positive integral in ENC-0001 and Bertrand's postulate. Its all-index bound obstructs the DET-0001 quadratic test. |
| PER-0001 | Published integral identity checked against its primary source. The two-way field reduction follows algebraically. |

To register an approach, reserve a unique prefix and directory, copy the [approach template](../templates/approach.md) to its README and specify a question with an acceptance criterion. A worker submits a scoped PR and claim review. The steward checks dependencies, links the exact reviewed commit and any promoted proof, and updates the [review ledger](../docs/reviews/INDEX.md), [credits](../CONTRIBUTORS.md) and dated log. Cross-track files are read-only for workers unless explicitly assigned. Archived or pending work is not promoted to accepted mathematics by a merge alone.

## Project infrastructure

| ID | Scope and status | Research implication |
| --- | --- | --- |
| [INFRA-0001](../docs/reviews/INFRA-0001.md) | Community governance, scoped PR workflow, portable entry points, recommended model defaults and baseline CI; remote activation recorded separately. | Makes independent contributions reproducible and traceable without enforcing a particular research model. No new degree exclusion, transcendence result or algebraicity result. |

## November archival intake

The [review record](../docs/reviews/2026-11-26-branch-backlog.md) indexes the bounded research packages and their provenance. The [ledger](../docs/reviews/INDEX.md) records archival decisions separately from mathematical acceptance.
