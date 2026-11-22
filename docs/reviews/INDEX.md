# Review and admission ledger

Record reviews against full commit SHAs. A merged commit may differ from the submitted head after a squash; preserve both. Use [the review template](../../templates/pr-review.md). Repository state and scientific verification are independent.

| Result / submission | Reviewed source | Admission and evidence | Remaining obligation |
| --- | --- | --- | --- |
| ENC-0001/0002, DET-0001/0002, PER-0001 | Original snapshot at `9478d0c40d45ecc2168cc81b63ea6ddce3b2b275` and [2026-11-22 log](../../log/2026-11-22.md). | Inherited initial record. Mathematical labels remain as stated in the track notes. Baseline computation reproduced during setup; no new independent mathematical/formal audit. | Independent review at a pinned repository revision before a community claim promotion. |
| [INFRA-0001](INFRA-0001.md) | Community setup at `2de19a4fc449fb2f53c7ee91b8fbcff5f9edbe58`; original research at `9478d0c40d45ecc2168cc81b63ea6ddce3b2b275`. | User-authorized infrastructure bootstrap; local and hosted CI passed, self-checked, no new mathematics. Final README cleanup and MIT licensing follow the maintainer's explicit instructions. [Remote activation status](../repository-settings.md). | Local Git connection needs metadata write access; DET-0003 remains the first suggested mathematical task. |

For each PR, add the result/PR, reviewed head, review path, mathematical scope, admission decision, decision actor and merged SHA when known. Do not invent a review or merge ID. Archive-only packages remain explicitly unvalidated. Reopen affected consumers when a dependency is corrected.
