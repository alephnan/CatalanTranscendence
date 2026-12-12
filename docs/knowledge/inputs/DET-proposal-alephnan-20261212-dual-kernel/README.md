# Mixed borders · Archived inputs for #151

**Rung none.** The [submitted package](https://github.com/alephnan/CatalanTranscendence/tree/606639b64f3b70db3c00b1b1949be90b011ab690/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel) at `606639b64f3b70db3c00b1b1949be90b011ab690` records the authors and mathematical scope. These files preserve the evidence used by the [dependency records](https://github.com/alephnan/CatalanTranscendence/blob/606639b64f3b70db3c00b1b1949be90b011ab690/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/knowledge.json) of [#151](https://github.com/alephnan/CatalanTranscendence/pull/151). This archive adds no claim or review decision.

The following files match their cited editions byte for byte. The remaining files provide the proof context, local links and replay materials.

| File | Original revision | Git blob |
| --- | --- | --- |
| [proof.md](proof.md) | `2445262d01afcbf48886632561276d0bb278506f` | `9a861134f7d6a3afffb8764da0bc7ace295c9375` |

Run in this directory with Bash and Python 3.10 or later. The checks use only the standard library.

```sh
set -eo pipefail
python3 -B replay.py | diff -u output.txt -
python3 -B matrix_check.py | diff -u matrix_output.txt -
python3 -B surface.py
```
