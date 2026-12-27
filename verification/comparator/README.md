# Check the statements with Lean’s Comparator

Use a completed [main verification](../README.md) with its private directory `work` and saved objects in `$work/checked`. Both the source and pinned-cache layouts work directly. The build needs x86-64 Linux, the main prerequisites, Git supporting `clone --revision`, `which`, `ldd` and network access for the pinned tools.

## Compare the eleven current statements

Run from the repository root.

```sh
cmp=$(mktemp -d "$HOME/catalan-comparator.XXXXXXXX")
block=verification/upstream/netblock.py
bash verification/comparator/build.sh "$work" "$cmp/tools"
python3 -B verification/comparator/stage.py "$work" "$work/checked/solution" "$cmp/current"
python3 -B verification/comparator/controls.py "$work" "$cmp/tools/bin" "$cmp/current" "$block"
bash verification/comparator/run.sh "$work" "$cmp/tools/bin" "$cmp/current" "$block"
```

[stage.py](stage.py) checks the hash of [Specification.lean](../Specification.lean). It converts each trivial wrapper $T\to\mathrm{True}$ into a temporary challenge of type $T$, preserving imports and scopes. The solution imports `CatalanTranscendence` and `WeightTwo` and uses the eleven theorem names directly. The challenge has eleven intentional placeholders. They are absent from the checked proofs. [Controls](controls.py) require acceptance of a correct proof and rejection of a changed type and an extra axiom.

Require exit code zero and `Your solution is okay!`. The [approximation procedure](../approximation/README.md#direct-comparison-of-the-six-declarations) checks six additional names with the same tools.

## Optional comparison to the historical challenge

This compatibility check is the only Comparator command that reads the research archive.

```sh
old=approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/lean/Challenge
python3 -B verification/comparator/stage.py "$work" "$work/checked/solution" \
  "$cmp/historical" --historical "$old"
bash verification/comparator/run.sh "$work" "$cmp/tools/bin" "$cmp/historical" "$block"
```

The script checks both PR 190 files against their original hashes and supplies four aliases for the current theorems. The fourth preserves the original unused hypothesis `Irrational (Real.pi ^ 2)`. This tests compatibility of the new proof with those statements. The original reduction has its own [separate check](../README.md#check-the-dirichlet-beta-and-other-examples).

## Tools and limits

[build.sh](build.sh) pins Comparator, lean4export, Landrun and Go. It builds the Comparator v4.34.0 sources and their exporter with the pinned Lean 4.34.1 compiler. [run.sh](run.sh) mounts the selected compiled objects read-only inside Bubblewrap and applies the network filter. Landrun may report reduced isolation on hosts without Landlock support. Check its diagnostics alongside the result.

Comparator compares exported expressions and their dependencies, checks the axiom allowlist and replays the solution with Lean’s kernel. This check shares the compiler and exporter with other parts of the verification. It cannot certify the intended mathematical interpretation.
