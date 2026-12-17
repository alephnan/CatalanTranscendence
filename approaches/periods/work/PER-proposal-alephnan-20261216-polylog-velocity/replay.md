# Replay log: what was compiled, and what was not

This file lists the formal checks made for `PER-20261216` on 16 and 17 December 2026 (UTC), and only those. A Lake build compiles each module, and compiling a module sends each of its declarations through the Lean kernel. No independent checker (`lean4checker`, Comparator, an external kernel) was run. All checks are author self-checks.

**Bottom line.** The reduction (Theorem A) and the bridge from a verbatim copy of OpenAI's statement (Lemma C) are kernel-checked, with axioms `propext`, `Classical.choice`, `Quot.sound`. OpenAI's proof of the velocity theorem was **not** replayed: one of its modules does not fit in the memory of this session, so the unconditional statement about $G$ (Theorem D, `Closed.lean`) was **not compiled**.

## 1. Environment

| Item | Value |
| --- | --- |
| Machine | Cloud session, 4 cores, 16,473,156 kB RAM, no swap, Linux 6.18.44 x86_64 |
| Memory limit of the session's commands | 14,338,232,320 bytes (memory cgroup), read when the module of Section 4 was tried |
| Lean | 4.34.1, commit `5045d0056413266e57c625dcd7c365b10e377c52` |
| Lake | 5.0.0-src+5045d00 |
| Mathlib | `d13f23b723b8a846827a245b89c10fc7d3f11612`, compiled from source in the session (the compiled-file cache was not reachable) |
| openai/math | `d8a83e95f2784780115951f4e26343f0de305676`, unmodified, linked as `lean/OAI` |
| Lake options | `autoImplicit = false`, as in OpenAI's own package configuration |

The Lake project is [lean/](lean/lakefile.toml). Its toolchain and Mathlib revision are those of the OpenAI repository. [lean/replay.sh](lean/replay.sh) holds the commands.

## 2. Status by object

| Object | Statement | Proof declaration | Kernel build | Axiom audit | Comparator |
| --- | --- | --- | --- | --- | --- |
| Theorem A, Mathlib only | `lean/Challenge/Reduction.lean` | `transcendental_catalan_series_of_velocity`, `irrational_catalan_series_sub_of_velocity` in `lean/CatalanVelocity/Main.lean` | **done** | **done** | not run |
| Lemma C for the copy of OpenAI's statement | `PolylogVelocityStatement` in `lean/CatalanVelocityOAI/Statement.lean` | `transcendental_catalan_of_statement`, `irrational_catalan_sub_of_statement`, same file | **done** | **done** | none written |
| Copy equals OpenAI's `PolylogVelocity` | OpenAI `MixedTate/Dirichlet/Velocity.lean` | `statement_of_polylogVelocity` in `lean/CatalanVelocityOAI/Velocity.lean` | **not done** (memory) | not done | none written |
| Cross-check with `DirichletBounds.catalan` | OpenAI `MixedTate/Dirichlet/ExamplesSpec.lean` | `transcendental_catalan_of_dirichletBounds` in `lean/CatalanVelocityOAI/Bounds.lean` | **done** | **done** | none written |
| Theorem D, unconditional | `lean/Challenge/Closed.lean` | `catalan_transcendental`, `catalan_sub_rat_mul_pi_sq_irrational` in `lean/CatalanVelocityOAI/Closed.lean` | **not done** (memory) | not done | not run |
| OpenAI `PolylogVelocityTheorem.assembled` | OpenAI `Velocity.lean` | OpenAI `Proofs/CommonPeriodFields.lean` | **not done**; partial, Section 5 | not done | no OpenAI challenge covers it |

## 3. Builds and audits that passed

Commands run in `lean/`. The job counts include the Mathlib modules each target needs.

| Command | Result |
| --- | --- |
| `lake build CatalanVelocity` | `Build completed successfully (3627 jobs).` |
| `lake env lean Audit.lean` | exit 0. 19 statements printed and 14 axiom reports, each `[propext, Classical.choice, Quot.sound]`. Output: [lean/logs/Audit.out](lean/logs/Audit.out) |
| `lake build CatalanVelocityOAI` (targets `Statement`, `Bounds`) | `Build completed successfully (4465 jobs).` This compiles 124 OpenAI modules, 33,243 lines. |
| `lake env lean AuditOAI.lean` | exit 0. Prints `PolylogVelocityStatement` with fully qualified names, 10 statements and 7 axiom reports, each `[propext, Classical.choice, Quot.sound]`. Output: [lean/logs/AuditOAI.out](lean/logs/AuditOAI.out) |
| `lake build Challenge` | `Build completed successfully (2110 jobs).` Four `declaration uses sorry` warnings, as intended: a Comparator challenge file states its theorems with `sorry`. |
| `sh replay.sh reduction challenge` and `OPENAI_MATH=… sh replay.sh bridge` on a copy of `lean/` | `PASS` for each stage. The script rebuilds and compares the audit output with the saved logs. |

What the axiom reports cover. `#print axioms` follows every dependency, so the report for `transcendental_catalan_of_statement` covers OpenAI's `hasSum_pathLi` and the definitions of `pathLi`, `F1`, `mzvField`, `CDer` and `GalC`. `hasSum_pathLi` is also reported on its own. No `sorryAx` and no further axiom appears.

Texts compared by `replay.py` (no Lean involved): the fields of `PolylogVelocityStatement` equal those of OpenAI's `PolylogVelocity` character for character, and each Comparator challenge statement equals the statement in its solution module. Checked by `oai_audit.py`: in the 434 modules of the cone of OpenAI's `Velocity.lean`, each of `GalC`, `CDer`, `constField`, `F1`, `mzvField`, `qbar`, `pathLi` has exactly one declaration of that name, in the module from which `Statement.lean` takes it, and OpenAI's file has no `variable`, `local` or `notation` command before the structure. These are textual checks. The kernel check that the copy and the original agree is the one-line proof in `Velocity.lean`, which was not compiled.

## 4. The module that did not fit

`OAI.NumberTheory.Transcendence.Geo.Deligne.AlgHodge` (309 lines) lies in the import cone of OpenAI's `Velocity.lean`. Its compilation was stopped by the kernel at the session's memory limit in both runs that the logs attribute to it:

- inside a Lake build: `✖ Building OAI.NumberTheory.Transcendence.Geo.Deligne.AlgHodge (117s)`, `error: Lean exited with code 137`;
- alone, with Lake's command line and `-DElab.async=false`: killed after 124 s at a peak resident size of 13,824,116 kB.

Kernel log lines are in [lean/logs/alghodge-memory.txt](lean/logs/alghodge-memory.txt). How much memory the module needs was not determined. No workaround was applied: the limit belongs to the session, and the source was not modified. This is a limit of the machine. It is **not** evidence of a defect in the OpenAI file, and it is not evidence that the file compiles.

Consequences, from the import graph: 10 of the 434 modules of the statement cone depend on this module (itself, `Geo.Deligne.Hodge`, `Curves.Cobar.ArchSpec`, `MumfordTate.Realization.Arch`, `MumfordTate.Realization.HConjugate`, `MumfordTate.G.ArchTheorem`, `MixedTate.OneGeometric`, `MixedTate.ArchVelocity`, `MixedTate.MZVPaths`, `MixedTate.Dirichlet.Velocity`), and 128 of the 3,665 modules of the proof cone do, among them `Proofs.CommonPeriodFields`. So neither OpenAI's `Velocity.lean`, nor this package's `Velocity.lean`, nor `Closed.lean` could be compiled here.

## 5. Partial replay of OpenAI's modules

The other 424 modules of the statement cone compiled without error. A build of the 3,537 modules of the proof cone that do not depend on `AlgHodge` was started with three parallel jobs (`LEAN_NUM_THREADS=3 lake build <3,537 module names>`). It also compiles the further Mathlib modules those need. The machine was restarted during the build, and the build was resumed afterwards. At 03:13 UTC on 17 December it was still running: 1,218 of the 3,665 modules of the proof cone (335,612 of 909,244 lines) had compiled, with no failure logged. The count is the number of `.olean` files, from `oai_audit.py --built DIR --tally-only`.

A partial replay establishes nothing about `PolylogVelocityTheorem.assembled`. It is recorded so that a later full replay knows what to expect.

## 6. To finish on a larger machine

```sh
cd approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/lean
OPENAI_MATH=/path/to/openai/math sh replay.sh velocity closed
lake env lean CatalanVelocityOAI/Closed.lean        # prints the axioms of the two closed theorems
lake env comparator Challenge/Closed.json            # needs comparator, landrun, lean4export
```

`CatalanVelocityOAI/Closed.lean` ends with `#print axioms` for both theorems. The expected report is `[propext, Classical.choice, Quot.sound]`. Any other axiom, or a failure of the build, refutes the hypothesis of Theorem D as stated. A clean build with that report would mean that the Lean kernel accepts a proof of `Transcendental ℚ G`, a statement in Mathlib vocabulary only. The doubts left would be those of any Lean development: code that adds declarations without the kernel, which `lean4checker` or Comparator rule out by re-checking the exported proof, and the correctness of the kernel and of Mathlib's definitions.
