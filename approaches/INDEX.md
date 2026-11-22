# Master approach registry

Every approach serves the same decision about $G$ over $\mathbb Q$. Transcendence requires excluding every nonzero integer polynomial. A disproof requires proving algebraicity. This registry has one writer, the integrating project session acting for Rafael. It owns the ID allocation, final status and cross-track dependency review.

| Approach | Direction and current result | Next write scope |
| --- | --- | --- |
| [Determinants and resultants](determinants/README.md) � DET | Seek a sequence that excludes a fixed algebraic degree, then cover every degree. DET-0001 gives the criterion. DET-0002 proves an obstruction for one quadratic family. | `determinants/work/DET-0003/` is reserved for the next task. |
| [Analytic identities and periods](periods/README.md) � PER | Determine the arithmetic nature of an explicit integral generating the same field as $G$. An exact algebraic relation or a transcendence theorem transfers back. PER-0001 gives the reduction. | `periods/work/PER-0002/` is available for an independent derivation of the period identity. |
| [Certified computation](enclosures/README.md) � ENC | Certify nonzero polynomial values, disqualify candidate relations, and evaluate witnesses for proposed proofs. ENC-0001 proves the enclosure. ENC-0002 exhausts one finite box. | `enclosures/work/ENC-0003/` is available for the next named family or certificate. |

The write scopes in this table are relative to `approaches/`. They are created on assignment. No background jobs own these reservations.

| Result | Status and dependency reviewed at setup |
| --- | --- |
| ENC-0001 | Proved here from finite geometric remainders. Provides exact strict bounds for $G$ and its shifted tails. |
| ENC-0002 | Finite certificate. The enumerator uses ENC-0001 and interval Horner arithmetic. [Exact output](enclosures/output/ENC-0002.txt) |
| DET-0001 | Proved here by the integer resultant, conditional only in its application to a hypothetical degree $t$. |
| DET-0002 | Proved here for the stated family using the positive integral in ENC-0001 and Bertrand's postulate. Its all-index bound obstructs the DET-0001 quadratic test. |
| PER-0001 | Published integral identity checked against its primary source. The two-way field reduction follows algebraically. |

To register an approach, reserve a unique prefix and directory, copy the [approach template](../templates/approach.md) to its README and specify a question with an acceptance criterion. The steward assigns each concurrent writer an unused ID and directory. A worker returns a claim review from that directory. The steward links the review and any promoted proof, records dependencies and appends a dated log entry. Cross-track files are read-only for workers by default.
