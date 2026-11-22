# Review and admission ledger

Record reviews against full commit SHAs. A merged commit may differ from the submitted head after a squash; preserve both. Use [the review template](../../templates/pr-review.md). Repository state and scientific verification are independent.

| Result / submission | Reviewed source | Admission and evidence | Remaining obligation |
| --- | --- | --- | --- |
| ENC-0001/0002, DET-0001/0002, PER-0001 | Original snapshot at `9478d0c40d45ecc2168cc81b63ea6ddce3b2b275` and [2026-11-22 log](../../log/2026-11-22.md). | Inherited initial record. Mathematical labels remain as stated in the track notes. Baseline computation reproduced during setup; no new independent mathematical/formal audit. | Independent review at a pinned repository revision before a community claim promotion. |
| [INFRA-0001](INFRA-0001.md) | Community setup at `2de19a4fc449fb2f53c7ee91b8fbcff5f9edbe58`; original research at `9478d0c40d45ecc2168cc81b63ea6ddce3b2b275`. | User-authorized infrastructure bootstrap; local and hosted CI passed, self-checked, no new mathematics. Final README cleanup and MIT licensing follow the maintainer's explicit instructions. [Remote activation status](../repository-settings.md). | Local Git connection needs metadata write access; DET-0003 remains the first suggested mathematical task. |

For each PR, add the result/PR, reviewed head, review path, mathematical scope, admission decision, decision actor and merged SHA when known. Do not invent a review or merge ID. Archive-only packages remain explicitly unvalidated. Reopen affected consumers when a dependency is corrected.

## Advisory reviews of issues 1 and 2

On 2026-11-22 UTC, a separate OpenAI Codex session reviewed the two submissions at Rafael Guevara’s request. Both authoring sessions used Codex as well. The review session’s exact model and effort were not exposed. Rafael retains the admission, stable-ID and merge decisions.

| Task and review | Submitted head | Evidence and recommendation | Admission |
| --- | --- | --- | --- |
| [Issue #1, bounded coefficient length](https://github.com/alephnan/CatalanTranscendence/issues/1#issuecomment-7076150755) · `ENC-proposal-alephnan-20261122-length` | [PR #4](https://github.com/alephnan/CatalanTranscendence/pull/4), `480dc12b25a2bc2d81d23406a8fb1b21a33f657e`. Squash commit `8ccf1a953243cdf67297e4e575fcfc02934c3d4d` preserves all six package files and the reviewed inputs. | **Finite certificate** with an all-degree tail proof. The full replay matched all nine minima. Recommend accepting the exclusion through length nine and the normalized degree cap of 441 for a length-ten relation. | Package merged. Mathematical admission and stable-ID assignment await the maintainer. Length ten through degree 441 is open. |
| [Issue #2, shifted positive determinant](https://github.com/alephnan/CatalanTranscendence/issues/2#issuecomment-7076147092) · `DET-proposal-alephnan-20261122-jshift` | [PR #3](https://github.com/alephnan/CatalanTranscendence/pull/3), `b4b52d51a727c2ca35476e78c81f726a30cbc1fd`. Squash commit `7d7efc9b1e7bb08e15e57c9d99a893047508739b` has the identical tree. | **Obstructed** for this family. The proof gives positivity at every index and a score greater than 1/576 for every $k\ge5$. The exact certificate reproduced. Recommend accepting this scoped obstruction. | Package merged. Mathematical admission and stable-ID assignment await the maintainer. |

Both PRs used submission base `bcebadda190d1ec2725135a2ba4f2bc377e0f0bd`. The length certificate uses ENC-0001’s enclosure at offset zero. The determinant uses ENC-0001’s moment formula and DET-0001’s quadratic criterion at `4e055b2307af540269a929af59a4357740319a2b`. Its same-index finite comparison uses DET-0002 at that revision. The inherited baseline passed at both submitted heads on Windows with Python 3.12.2, including all 16 tests and the saved 3,617-case ENC-0002 certificate. The issue comments give the proof checks, full package replay commands and limits.

Both packages are present on main at `8ccf1a953243cdf67297e4e575fcfc02934c3d4d`. Run the supplemental checks from this review checkout with the following commands. The length checker uses a fresh 192-moment enclosure to test all 24 candidate intervals and both sides of every cutoff. It enumerates whole coefficients through length seven and compares the submitted search with dense enumeration on coarse intervals. The determinant checker interpolates the defining matrix through $k=160$ and checks 2,454 eligible prime/index pairs. [Length checker](checks/pr4_length.py) · [Determinant checker](checks/pr3_determinant.py)

~~~sh
python -B docs/reviews/checks/pr4_length.py approaches/enclosures/work/ENC-proposal-alephnan-20261122-length/certificate.json
python -B docs/reviews/checks/pr3_determinant.py approaches/determinants/work/DET-proposal-alephnan-20261122-jshift/certificate.json
~~~
