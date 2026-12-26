# Check the eleven Lean theorems

## Prerequisites

Use Linux x86-64, Python 3.10 or later, Git with `clone --revision`, curl, GNU tar, zstd, GCC, bubblewrap, libseccomp.so.2 and `/usr/bin/python3`. Use a host where bubblewrap may create a PID namespace. The test environment has four CPUs and 16 GiB of RAM. Allow 12 GiB of free disk for the main check. Choose a disk-backed temporary directory. No global Lean installation is needed.

## Rebuild the library dependencies from Git

For a check without precompiled Mathlib, start in the repository root with a private, disk-backed directory. The only precompiled Lean modules used initially are those from the pinned Lean distribution. On an empty directory the command downloads that distribution and the pinned Git sources. On an already prepared directory it uses the existing sources and does not mount the package cache. Keep the build directory private and run one checker at a time.

```sh
pkg=approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop
work=$(mktemp -d)
python3 -B "$pkg/check.py" "$work" --from-source --jobs 4 --output "$work/checked"
```

[The input check](sourcebuild.py) asks Lean to parse the Git sources' import headers and verifies the selected files against their Git blobs. The 518 direct Mathlib imports require 4,650 modules from eight packages. Five JavaScript files appear as string literals in ProofWidgets. The input check verifies their Git blobs and records their SHA-256 hashes with the other inputs in `$work/source-build/index`.

[The library compiler](compile_libraries.py) builds the dependencies in import order inside the disconnected sandbox. It supplies the package names and Lean options used by the pinned packages. For Mathlib it sets `CI=true`, which enables the [check of tactic suggestions](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/Tactic/Says.lean#L92). This check affects generated names in private proof objects.

The combined digest over the 23,250 Lean object parts must match the published cache. No cache download or extraction is needed. The upstream build then runs the [unchanged compiler](../PER-proposal-alephnan-20261221-closed-series/compile.py) with the newly built library objects mounted read-only. The checker enforces the same 732-module receipt and runs the usual controls and both proof replays.

To continue after an interruption, use the same work directory and an unused output path.

```sh
python3 -B "$pkg/check.py" "$work" --resume-source --jobs 4 --output "$work/checked-again"
```

Resume recomputes the input index and checks the combined digest of each saved module’s five output parts and the receipts for its imports in `source-build/libraries/completed.jsonl`. It rebuilds unfinished modules and requires the final library digest to match the release. An interrupted upstream build restarts at the 732-module stage. A complete upstream build must match its pinned digest. The local solution and checker are always rebuilt. If validation fails, use a new work directory for a clean run.

A source build requires about 4 GiB of object storage beyond the original sources and runtime. Allow at least 5 GiB free on a prepared tree or 12 GiB for a new work directory. Reduce `--jobs` on smaller machines. On the test host, starting with the Git and Lean downloads, the strict source build and proof replays took about 5 hours 16 minutes while other checks were running. A full recheck using `--resume-source` took about 30 minutes.

## Build with the pinned library cache

Run from the repository root. Keep `work` private and start with an empty directory. Only preparation needs network access.

```sh
base=approaches/periods/work/PER-proposal-alephnan-20261221-closed-series
pkg=approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop
work=$(mktemp -d)
python3 -B "$base/prepare.py" "$work"
python3 -B "$pkg/check.py" "$work" --jobs 4 --output "$work/checked"
```

[Preparation](../PER-proposal-alephnan-20261221-closed-series/prepare.py) fetches the [pinned inputs](../PER-proposal-alephnan-20261221-closed-series/pins.json). [The check](check.py) rebuilds 705 OpenAI modules and 27 Karthigeyan modules from source against the pinned Lean runtime and cached Mathlib dependencies. The build graph includes the previous rational proof for byte comparison. Our solution imports the curve construction and the general theorems, leaving the upstream conclusion unused.

The last command writes the checked Lean objects to a **new** directory. Omit `--output` to discard the local theorem and specification objects after checking. The upstream build remains available in `$work/build`. If memory is limited, decrease `--jobs` for source compilation. This flag does not affect the memory needed for replay.

## Check an existing cache-based build

If the 732 modules already exist from this package or [PR 192](../PER-proposal-alephnan-20261221-closed-series/README.md), run

```sh
python3 -B "$base/prepare.py" "$work" --existing
python3 -B "$pkg/check.py" "$work" --recheck-built --output "$work/checked-again"
```

The checker verifies every non-log output against the [previous receipt](../PER-proposal-alephnan-20261221-closed-series/receipt.txt). It expects 3,548 files including split object parts, with the paths and bytes hashed in sorted order. It rejects modified or missing objects. Both modes compile the specification, local solution and checker anew. Both run the same controls and replays.

## Read the results

To check the 25 local Lean, Python and shell files against the hashes in section 6 of the [receipt](receipt.txt), run this from the repository root with `pkg` as above.

```sh
(cd "$pkg" && grep -E '^[0-9a-f]{64}  ' receipt.txt | sha256sum --check --strict)
```

This detects changes relative to the recorded inputs. Verify the revision of the receipt itself against the reviewed commit.

1. **Statements.** [Specification.lean](Specification.lean) imports only Mathlib. Each target is the domain $T$ of a trivial theorem $T\to\mathrm{True}$. This keeps auxiliary instance proofs in the type. Each compiler invocation for the solution sees only its own source, the upstream dependencies and previously built objects mounted read-only. Only the expected regular object may leave each output tree. The solution cannot import the specification during compilation. [Audit.lean](Audit.lean) sets the theorem list and checks the key dependencies. [ProofAudit.lean](ProofAudit.lean) loads the specification in a separate environment and compares the full kernel expression $T$ with the actual theorem type, up to binder names and binder annotations. An extra premise changes the type. The checker compares the complete transitive declarations used by the statements and by the three allowed axioms.
2. **Proofs.** [CatalanTranscendence.lean](CatalanTranscendence.lean) closes ten theorems. [WeightTwo.lean](WeightTwo.lean) imports that result and the original [dilogarithm file](../PER-proposal-alephnan-20261216-polylog-velocity/lean/CatalanVelocity/Dilogarithm.lean) from PR 190. Its SHA-256 is checked before compilation. The eleventh theorem derives the two local velocity identities.
3. **Controls.** [controls.py](controls.py) builds three deliberately invalid solutions in a temporary directory. It requires the running checker to reject a denominator $2j+3$, an extra hypothesis about $\pi^2$, and an axiom behind an opaque proof. None of those objects enter the real solution.
4. **Axioms.** Starting at the actual proof values, the audit follows opaque bodies and mutual inductive families. It rejects partial and unsafe declarations and every axiom outside `propext`, `Classical.choice` and `Quot.sound`. It requires all three standard axioms to occur in the union. The check also traces the rational transcendence theorem separately.
5. **Replay.** The native Lean kernel and [Lean4Lean](https://github.com/digama0/lean4lean/tree/0985461090fdbfc0d69aaf3454bbf9fc25679431) reconstruct the proof declarations in separate empty environments. The checker verifies the eleven types again and compares each reconstructed declaration with the imported one. Any extra declaration must be a matching recursor for a replayed inductive family. The two implementations share design and code ancestry.
6. **Coverage.** The kernels regenerate complete inductive families. The checker compares their sorted lists of declaration names and kinds, preserving each numeric and string component of a Lean name. With `--output` it saves the agreed list in `declarations.jsonl` beside the solution and statement directories. Lean4Lean counts the addition of a mutual block as one operation. Its number of additions differs from the number of names.
7. **Optional Rust check.** [The nanoda procedure](rust/README.md) exports the proofs together with the eleven specification wrappers and checks the exported terms with a Rust kernel. It matches every name and kind to the agreed list plus those wrappers. It also compares each pair of statements in the exported expression table. It relies on the exporter.
8. **Comparator.** The [direct check](comparator/README.md) exports all eleven original declarations through a one-line solution with `import WeightTwo`. Its [transcript](comparator/current.txt) includes the expected placeholders in the temporary statement file. The historical check compares the four statements from PR 190 using aliases for our theorems. That comparison keeps the original fourth statement’s hypothesis about the irrationality of $\pi^2$. Our fourth conclusion in that comparison is stronger and needs no such premise. See the [record](comparator/receipt.txt) for the isolation available on the test machine.

The [receipt](receipt.txt) records the runs made on this revision. A passing run establishes the formal statements relative to the checked definitions, the three axioms and the trusted computing base. This includes the compiler, source and object readers, runtime, checkers, build tools and host. A reviewer still needs to read the statements and check the interpretation of the constants. Repository CI runs the separate baseline and index checks.

## Use the result from another Lean file

Here is a small downstream test for Bash. Use the absolute path `work` from the successful run and the directory `checked` saved by `--output`. This loads the theorem directly. The specification and historical challenges stay off the search path. The second example rules out every rational value of a rational shift.

```bash
work=${work:?Set work to the absolute preparation path}
checked=${checked:-"$work/checked"}
build="$work/build"
packages="$work/cachebuilt/.lake/packages"
if [ -d "$work/source-build/build" ]; then
  build="$work/source-build/build"
  packages="$work/source-build/libraries/packages"
fi
export LEAN_SYSROOT="$work/lean-4.34.1-linux"
export LEAN_PATH="$checked/solution:$build"
for lib in "$packages"/*/.lake/build/lib/lean; do LEAN_PATH="$LEAN_PATH:$lib"; done
"$LEAN_SYSROOT/bin/lean" -j2 -s65536 --stdin <<'LEAN'
import CatalanTranscendence
open CatalanTranscendence
#print axioms CatalanTranscendence.catalan_transcendental

example : Irrational (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) :=
  catalan_transcendental.irrational

example (c r : ℚ) :
    (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) - c * Real.pi ^ 2 ≠ r :=
  (catalan_sub_rat_mul_pi_sq_irrational c).ne_rat r
LEAN
```

For the final derivation result import `WeightTwo`. For other theorems, `import CatalanTranscendence` suffices.

## Check the theorem using finite sums

The theorem [`catalan_finite_sums`](Examples/FiniteSums.lean) states the conclusion using finite sums, order and real arithmetic. It gives one real number $x$ with two properties.

1. Given $\varepsilon>0$, all sufficiently long partial sums of $(-1)^j/(2j+1)^2$ are within $\varepsilon$ of $x$. The sum of length $n$ runs over $0\le j<n$.
2. For every $d\in\mathbb N$ and integers $a_0,\ldots,a_d$ with at least one nonzero entry, $\sum_{i=0}^d a_i x^i\ne 0$. The bound $d$ may exceed the degree. For $d=0$ the condition reads $a_0\ne0$.

The proof takes the limit from `catalan_hasSum`. For the second part, choose a nonzero coefficient and read it back from the sum of the corresponding monomials. This makes the polynomial nonzero, so `catalan_aeval_ne_zero` applies. The [expected statement](Examples/finite-check/Specification.lean) needs only three direct Mathlib imports. It avoids the library definitions of infinite sums, polynomials and transcendence.

After the [source build](#rebuild-the-library-dependencies-from-git) with `--output "$work/checked"`, run this optional check from the repository root with the same `pkg` and `work`.

```sh
python3 -B "$pkg/Examples/finite-check/verify.py" "$work" "$work/checked"
```

The [script](Examples/finite-check/verify.py) rechecks the source index, runtime, library objects, upstream build and seven saved solution files. It compiles the statement and proof separately. Two controls change one endpoint at a time. The first requires a nonzero coefficient strictly below $d$, which loses the constant case. The second omits the term at $d$ from the evaluation. The checker must reject each altered statement by name.

The [audit](Examples/finite-check/Audit.lean) requires both cited theorems, the rational transcendence theorem and the fixed-coordinate lemma in the proof dependencies. The two kernels replay the proof from empty environments and compare coverage. The [receipt](Examples/finite-check/receipt.txt) records this separate run. The eleven original statements and their checks stay unchanged.

## Check the Dirichlet beta example

[BetaTwo.lean](Examples/BetaTwo.lean) defines $\chi_{-4}$ by its values modulo 4 and proves $L(2,\chi_{-4})=G$ using Mathlib’s `LSeriesHasSum` and `LSeries`. It then deduces transcendence of the complex $L$-value over both fields. This is an optional application of the checked theorems. The following command compiles the example and replays its declarations with Lean's `leanchecker` against the existing imports. The eleven-statement checks do not require it.

Run from the repository root with `pkg`, `work` and `checked` as above.

```bash
set -eu
work=${work:?Set work to the absolute preparation path}
checked=${checked:-"$work/checked"}
build="$work/build"
packages="$work/cachebuilt/.lake/packages"
if [ -d "$work/source-build/build" ]; then
  build="$work/source-build/build"
  packages="$work/source-build/libraries/packages"
fi
export LEAN_SYSROOT="$work/lean-4.34.1-linux"
export LEAN_PATH="$checked/solution:$build"
for lib in "$packages"/*/.lake/build/lib/lean; do LEAN_PATH="$LEAN_PATH:$lib"; done
example_dir=$(mktemp -d)
mkdir -p "$example_dir/Examples"
"$LEAN_SYSROOT/bin/lean" -j1 -s65536 -DwarningAsError=true -R "$pkg" \
  -o "$example_dir/Examples/BetaTwo.olean" "$pkg/Examples/BetaTwo.lean"
LEAN_PATH="$example_dir:$LEAN_PATH" "$LEAN_SYSROOT/bin/leanchecker" -v Examples.BetaTwo
```

## The canonical character and PR 190

After `check.py` succeeds with `--output "$work/checked"`, use the same private work directory. For a source build run

```sh
python3 -B "$pkg/Examples/check_examples.py" "$work" "$work/checked" --from-source
```

For the library cache, omit `--from-source`. To run only the two examples about the character, add `--character-only`. This command works offline. It verifies the digest of the seven solution objects, uses a temporary directory and mounts the earlier objects read-only. It assumes the completed main run’s other inputs are unchanged.

[Character.lean](Examples/Character.lean) identifies the earlier coefficients with the complex character obtained from `ZMod.χ₄`. It proves that the character is odd, quadratic, primitive and nonprincipal. It checks convergence to the alternating sum and transcendence of the L-series value. This needs four more Mathlib imports. Their source paths and contents are pinned by digest.

[Check190.lean](Examples/Check190.lean) packages the two identities at ±i as `CatalanVelocity.WeightTwoVelocity` and applies all five expanded statements of the original Theorem A. The proof of π’s transcendence supplies the irrationality of π² used in the last statement. The derivation itself uses the algebraic independence of π and G. This example checks compatibility between the two developments.

PR 190’s `CatalanVelocity.Main` imports `Mathlib.Tactic`. Building both examples requires 150 additional library modules in total. The script checks a digest covering those sources, ten embedded resources and the original three Lean files from PR 190. It reuses the checked `Dilogarithm.olean` and compiles the original `Derivation.lean` and `Main.lean` with warnings treated as errors. The examples print their axiom lists, then `leanchecker` replays the new files against their compiled imports. They are outside the eleven statements replayed from empty environments.
