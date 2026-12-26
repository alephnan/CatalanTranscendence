# Check the statements with Lean's Comparator

The [recorded run](receipt.txt) passed all four statements in #190's
unchanged `Challenge/Closed.lean` and `Closed.json`. The generated solution
imports `CatalanTranscendence`. Its fourth alias retains the original argument
`hπ : Irrational (Real.pi ^ 2)` and uses the stronger unconditional theorem.
The [transcript](transcript.txt) shows four expected proof holes in the
historical challenge and an unused argument warning in the alias. The check
covers the new proof. It does not validate #190's original implementation.

The [direct check](current.txt) passed all eleven current theorem names
against the [Mathlib specifications](../Specification.lean). This version
has no aliases and no extra hypothesis on $\pi^2$.

## Compare the four historical statements

Run from the fixed-loop directory on x86-64 Linux. Set `work` to the pinned
preparation used by [check.py](../check.py) and assume the saved `--output`
is `$work/checked`. Allow 0.5 GiB of additional disk. Use an unprivileged
account with Bubblewrap, libseccomp, GCC, Python 3.10+, Git supporting
`clone --revision`, curl, tar, which and ldd. Only the build needs network access.

Start both layouts with these two commands. If the main check used the
library cache, skip the optional links below.

```sh
extra=$(mktemp -d)
inputs=$(realpath "$work")
```

For a completed `--from-source` or `--resume-source` run, add these links in a
fresh directory. They present the same layout to the scripts. Bubblewrap
resolves the three links on the host and mounts their targets read-only.

```sh
inputs="$extra/inputs"
mkdir -p "$inputs/cachebuilt/.lake"
ln -s "$(realpath -e "$work/lean-4.34.1-linux")" "$inputs/lean-4.34.1-linux"
ln -s "$(realpath -e "$work/source-build/build")" "$inputs/build"
ln -s "$(realpath -e "$work/source-build/libraries/packages")" "$inputs/cachebuilt/.lake/packages"
```

Run the same check for either layout.

```sh
old=../PER-proposal-alephnan-20261216-polylog-velocity/lean/Challenge
block=../PER-proposal-alephnan-20261221-closed-series/netblock.py
bash comparator/build.sh "$inputs" "$extra/tools"
python3 -B comparator/stage.py "$inputs" "$old" "$work/checked/solution" "$extra/stage"
python3 -B comparator/controls.py "$inputs" "$extra/tools/bin" "$extra/stage" "$block"
bash comparator/run.sh "$inputs" "$extra/tools/bin" "$extra/stage" "$block"
```

Require a zero exit and `Your solution is okay!` from the final command.
The controls require acceptance of a direct proof and rejection of both a
changed binder and an illegal axiom. Keep the printed hashes for the five
solution objects and the historical fixture.

## Compare the eleven current declarations

Reuse the inputs and tools above, with a new stage.

```sh
python3 -B comparator/stage.py "$inputs" "$old" "$work/checked/solution" "$extra/current" --current
bash comparator/run.sh "$inputs" "$extra/tools/bin" "$extra/current" "$block"
```

The [staging script](stage.py) checks the hash of the specification.
In a temporary project it turns each premise $T$ of a theorem
$T\to\mathrm{True}$ into a challenge of type $T$ in the solution
namespace. This keeps the Mathlib imports, scopes and propositions
unchanged. Expect eleven placeholder warnings on the challenge side.
The solution file consists of the single line `import WeightTwo`.
Comparator exports the eleven theorems by their actual names and checks
their types and proofs. Require exit code zero and
`Your solution is okay!`. The configuration keeps the historical
module names, permitted axioms and choice of kernel.

## Tools and limits

`build.sh` pins Git trees and commits for [Comparator](https://github.com/leanprover/comparator),
[lean4export](https://github.com/leanprover/lean4export) and
[Landrun](https://github.com/Zouuup/landrun), plus the checksum for Go 1.26.12.
No Comparator v4.34.1 tag exists. The unmodified v4.34.0 sources and their
exporter pin are compiled with the prepared Lean 4.34.1 and linked with a
relative library search path. GCC embeds the local header path, so the two
Lean executable hashes can vary with the directory.

Comparator compares the exported types and their dependencies, checks the
axiom allowlist and replays the solution with Lean's built-in kernel.
The original JSON disables external kernels. This is an additional statement
check with the same kernel as the Lean replay. Trust the pinned inputs, build,
compiled imports, exporter, kernel and host. Use a fresh stage for every run.
The wrapper restricts writes to a disposable Lake build, temporary files and
devices. It layers the predecessor's socket-blocking seccomp filter over
Comparator's best-effort Landrun policy. Inspect all Landrun diagnostics.

On the original host Landrun reported Landlock ABI 0 and disabled its own
sandbox. Bubblewrap and seccomp remained active. The comparison on such a
host is useful for audited local inputs only. To assess the full upstream
sandbox guarantee, repeat on a Landlock-enabled system and follow
[Comparator's security assumptions](https://github.com/leanprover/comparator/blob/d03acab154d269c06e60e4de7e4cc85deebff94b/README.md).
