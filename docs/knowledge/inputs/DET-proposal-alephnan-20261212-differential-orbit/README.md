# Differential orbits · Archived inputs for #152

**Rung none.** The [submitted package](https://github.com/alephnan/CatalanTranscendence/tree/22c3d8c37a54bdc0ba46837869da7f03f77eb38f/approaches/determinants/work/DET-proposal-alephnan-20261212-differential-orbit) at `22c3d8c37a54bdc0ba46837869da7f03f77eb38f` records the authors and mathematical scope. These files preserve the evidence used by the [dependency records](https://github.com/alephnan/CatalanTranscendence/blob/22c3d8c37a54bdc0ba46837869da7f03f77eb38f/approaches/determinants/work/DET-proposal-alephnan-20261212-differential-orbit/knowledge.json) of [#152](https://github.com/alephnan/CatalanTranscendence/pull/152). This archive adds no claim or review decision.

The following files match their cited editions byte for byte. The remaining files provide the proof context, local links and replay materials.

| File | Original revision | Git blob |
| --- | --- | --- |
| [replay.py](replay.py) | `ccb6d1135c29b7563854e1996a3b70d87b90a659` | `332f022f5473cf81b09366f146c6cb3f0e785e8f` |
| [surface.py](surface.py) | `ccb6d1135c29b7563854e1996a3b70d87b90a659` | `78e5f9d7eb826744d2eae344f95ada1a4255dc2f` |
| [proof.md](proof.md) | `89d51dd3a9981489aeabaec146bc27a35616926a` | `0525a6d13cd1107d35b0cd6f4728e913df04ee1a` |
| [rank.md](rank.md) | `89d51dd3a9981489aeabaec146bc27a35616926a` | `1704ad61ec32a505da751ef8dce0184ff1ed9395` |

The link to the earlier Chebyshev calculation in [prime.md](prime.md) points to the same file at its cited revision. The source text otherwise matches the submitted proof.

Run in this directory with Bash and Python 3.10 or later. The checks use only the standard library.

```sh
set -eo pipefail
python3 -B replay.py | diff -u output.txt -
python3 -B operator_check.py | diff -u operator_output.txt -
python3 -B matrix_check.py | diff -u matrix_output.txt -
python3 -B surface.py
```
