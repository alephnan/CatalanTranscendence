# Replay log: what was compiled, and what was not

Sections 1–5 record the author’s checks on 16 and 17 December 2026 (UTC). Section 6 gives the remaining procedure. Lean normally checks declarations in its kernel during compilation. Section 3 explains why a build and an axiom report alone do not certify that check. The compiled modules of this package were then replayed with `leanchecker`, the checker shipped with the toolchain, also from scratch (Section 3). It uses the same kernel implementation as the compiler. No Comparator and no second kernel implementation was run. All checks are author self-checks.

**Bottom line.** The reduction (Theorem A), its converse (Proposition B) and the bridge from a verbatim copy of OpenAI's statement (Lemma C) are kernel-checked, with axioms `propext`, `Classical.choice`, `Quot.sound`, and their whole dependency closure replays from scratch in `leanchecker`. OpenAI's proof of the velocity theorem was **not** replayed: 3,517 of the 3,665 modules of its import cone compiled, and seven modules did not fit in the memory of this session (Sections 4 and 5). So the closed statements about $G$ (Theorem D, `Closed.lean`) were **not compiled** against OpenAI's modules. The two files that could not be compiled pass a dry run against stubs (Section 3), which is not a replay.

## 1. Environment

| Item | Value |
| --- | --- |
| Machine | Cloud session, 4 cores, 16,473,156 kB RAM, no swap, Linux 6.18.44 x86_64 |
| Memory limit of the session's commands | 14,338,232,320 bytes (memory cgroup), read when the module of Section 4 was tried; 14,338,224,128 bytes after the restart of 17 December |
| Lean | 4.34.1, commit `5045d0056413266e57c625dcd7c365b10e377c52` |
| Lake | 5.0.0-src+5045d00 |
| Mathlib | `d13f23b723b8a846827a245b89c10fc7d3f11612`, compiled from source in the session (the compiled-file cache was not reachable) |
| openai/math | `d8a83e95f2784780115951f4e26343f0de305676`, unmodified, linked as `lean/OAI` |
| Lake options | `autoImplicit = false`, as in OpenAI's own package configuration |

The Lake project is [lean/](lean/lakefile.toml). Its toolchain and Mathlib revision are those of the OpenAI repository. The original runs used `lean/replay.sh` at `ce5355748ab4b6ae5d43f7f5b0a51bb11edf9f69`. The current [script](lean/replay.sh) also checks the checkout and link, propagates failed audit commands and checks the expected axiom sets at the `closed` stage. These guard changes are outside the author’s recorded Lean run. Use a clean build directory, an unmodified checkout and an isolated environment for Lean elaboration.

## 2. Status by object

| Object | Statement | Proof declaration | Kernel build ("replayed": also with `leanchecker --fresh`) | Axiom audit | Comparator |
| --- | --- | --- | --- | --- | --- |
| Theorem A, Mathlib only | `lean/Challenge/Reduction.lean`, five statements | `derivation_catalan_series_and_pi_of_velocity`, `transcendental_catalan_series_of_velocity`, `transcendental_catalan_series_over_qbar_pi_of_velocity`, `irrational_catalan_series_sub_of_velocity`, `linearIndependent_one_pi_sq_catalan_series_of_velocity` in `lean/CatalanVelocity/Main.lean` | **done**, replayed | **done** | not run |
| Proposition B, over one OpenAI lemma | `lean/Challenge/Converse.lean` | `velocity_iff_transcendental_catalan_series_over_adjoin_pi` in `lean/CatalanVelocityOAI/Converse.lean`, using OpenAI's `FieldDerivation.derivation_of_independent` | **done**, replayed | **done** | not run |
| Lemma C for the copy of OpenAI's statement | `PolylogVelocityStatement` in `lean/CatalanVelocityOAI/Statement.lean` | `transcendental_catalan_of_statement`, `transcendental_catalan_over_qbar_pi_of_statement`, `irrational_catalan_sub_of_statement`, `linearIndependent_one_pi_sq_catalan_of_statement`, same file | **done**, replayed | **done** | none written |
| Copy equals OpenAI's `PolylogVelocity` | OpenAI `MixedTate/Dirichlet/Velocity.lean` | `statement_of_polylogVelocity` in `lean/CatalanVelocityOAI/Velocity.lean` | **not done** (memory). Dry run against a stub passed | not done | none written |
| Cross-check with `DirichletBounds.catalan` | OpenAI `MixedTate/Dirichlet/ExamplesSpec.lean` | `transcendental_catalan_of_dirichletBounds` in `lean/CatalanVelocityOAI/Bounds.lean` | **done**, replayed | **done** | none written |
| Cross-check with `DirichletOverOne` and OpenAI's Catalan index | OpenAI `MixedTate/OverOne.lean`, `MixedTate/Dirichlet/Over.lean`, `MixedTate/Dirichlet/Index.lean` | `transcendental_catalan_over_F1_of_dirichletOverOne`, `transcendental_catalan_of_dirichletOverOne` in `lean/CatalanVelocityOAI/Dirichlet.lean` | **done**, replayed | **done** | none written |
| Closed statements: the conclusions of Theorem D, with OpenAI's declaration in place of the hypothesis | `lean/Challenge/Closed.lean`, four statements | `catalan_transcendental`, `catalan_transcendental_over_qbar_pi`, `catalan_sub_rat_mul_pi_sq_irrational`, `one_pi_sq_catalan_linearIndependent` in `lean/CatalanVelocityOAI/Closed.lean` | **not done** (memory). Dry run against stubs passed | dry run only | not run |
| OpenAI `PolylogVelocityTheorem.assembled` | OpenAI `Velocity.lean` | OpenAI `Proofs/CommonPeriodFields.lean` | **not done**; partial, Section 5 | not done | no OpenAI challenge covers it |

## 3. Builds and audits that passed

Commands run in `lean/`. The job counts include the Mathlib modules each target needs.

| Command | Result |
| --- | --- |
| `lake build CatalanVelocity` | `Build completed successfully (3627 jobs).` |
| `lake env lean Audit.lean` | exit 0. 23 statements printed and 17 axiom reports, each `[propext, Classical.choice, Quot.sound]`. Output: [lean/logs/Audit.out](lean/logs/Audit.out) |
| `lake build CatalanVelocityOAI` (targets `Statement`, `Bounds`, `Dirichlet`, `Converse`) | `Build completed successfully (4470 jobs).` This compiles 127 OpenAI modules, 33,293 lines. |
| `lake env lean AuditOAI.lean` | exit 0. Prints `PolylogVelocityStatement` and OpenAI's `DirichletOver` and `DirichletOverOne` with fully qualified names, 20 statements and 16 axiom reports, each `[propext, Classical.choice, Quot.sound]`. Output: [lean/logs/AuditOAI.out](lean/logs/AuditOAI.out) |
| `lake build Challenge` | `Build completed successfully (2375 jobs).` Ten `declaration uses sorry` warnings, as intended: a Comparator challenge file states its theorems with `sorry`. |
| `sh replay.sh reduction challenge` and `OPENAI_MATH=… sh replay.sh bridge` on a copy of `lean/` | `PASS` for each stage. The script rebuilds and compares the audit output with the saved logs. |
| `OPENAI_MATH=… sh replay.sh dryrun` on the same copy | `PASS`. Output: [lean/logs/dryrun.out](lean/logs/dryrun.out). Scope below. |
| `sh replay.sh recheck recheck-control` and `OPENAI_MATH=… sh replay.sh recheck-bridge` on the same copy | `PASS` for each stage. `leanchecker` exits 0 on each of the seven compiled modules of this package. |
| `lake env leanchecker --fresh -v CatalanVelocity.Main` (stage `recheck-fresh`) | exit 0 after 584 s, peak resident size 4,815,572 kB. |
| `lake env leanchecker --fresh -v CatalanVelocityOAI` (stage `recheck-bridge-fresh`) | exit 0 after 876 s, peak resident size 5,524,300 kB. |

What the axiom reports cover. `#print axioms` follows every dependency, so the report for `transcendental_catalan_of_statement` covers OpenAI's `hasSum_pathLi` and the definitions of `pathLi`, `F1`, `mzvField`, `CDer` and `GalC`, the report for Proposition B covers OpenAI's `FieldDerivation.derivation_of_independent`, and the report for `transcendental_catalan_of_dirichletOverOne` covers OpenAI's `DLIndex.catalan_val_eq`. The three OpenAI theorems are also reported on their own. No `sorryAx` and no further axiom appears.

Texts compared by `replay.py` (no Lean involved): the fields of `PolylogVelocityStatement` equal those of OpenAI's `PolylogVelocity` character for character, and each Comparator challenge statement equals the statement in its solution module. Checked by `oai_audit.py`: in the 434 modules of the cone of OpenAI's `Velocity.lean`, each of `GalC`, `CDer`, `constField`, `F1`, `mzvField`, `qbar`, `pathLi` has exactly one declaration of that name, in the module from which `Statement.lean` takes it, and OpenAI's file has no `variable`, `local` or `notation` command before the structure. These are textual checks. The kernel check that the copy and the original agree is the one-line proof in `Velocity.lean`, which was compiled in the dry run only.

**Replay with `leanchecker`.** The checker reads the compiled file of a module and sends its declarations through the kernel again. Without `--fresh` it does so on top of the module's imports. With `--fresh` it replays every declaration the module depends on into an empty environment, in dependency order. It skips definitions marked `unsafe` or `partial` (`src/lean/Lean/Replay.lean` of the toolchain). The first run above covers the closure of Theorem A: 479,140 declarations, 314,081 of them theorems and 3,745 unsafe or partial, from this package, Mathlib and Lean's own library. The second covers the closure of the four compiled bridges: 538,033 declarations, 359,577 of them theorems and 3,758 unsafe or partial, in 6,009 modules, of which 127 are OpenAI's and 8 belong to this package. The counts were taken in a scratch file from the imported environment. So OpenAI's `hasSum_pathLi`, `DLIndex.catalan_val_eq` and `FieldDerivation.derivation_of_independent`, and the definitions that the copy of the statement mentions, passed the kernel a second time.

Why this is recorded. The stage `recheck-control` writes a module that adds a theorem of `False` with a proof term of the wrong type and the kernel check switched off. The module compiles, and `#print axioms` reports that the theorem depends on no axiom. `leanchecker` rejects it: `(kernel) declaration type mismatch`. So an axiom report alone does not exclude a declaration that never met the kernel, and the replay does. What the replay is not: it is the kernel of the same toolchain and not a second implementation, it does not compare statements with a challenge file as Comparator does, and it says nothing about OpenAI's proof of the velocity theorem, whose modules are not in these closures.

**Dry run against stubs.** The stage `dryrun` compiles `CatalanVelocityOAI/Velocity.lean` and `CatalanVelocityOAI/Closed.lean`, unmodified and with the options of the Lake project, against two stand-in modules that it writes to a temporary directory.

- The stand-in for `OAI.NumberTheory.Transcendence.MixedTate.Dirichlet.Velocity` consists of lines 18 to 23 of OpenAI's file (section header, namespace, `open` commands) and lines 81 to 92 (`PolylogVelocity` and `PolylogVelocityTheorem`), read from the checkout. It imports five modules of OpenAI's own cone: `Curves.Integrals.LiStep`, `MixedTate.OneField`, `MixedTate.MZVField`, `Shared.CDer` and `Groups.Affine.Defs`. Two namespaces that OpenAI's `open` line names, and that these modules do not create, are declared empty.
- The stand-in for `OAI.NumberTheory.Transcendence.Proofs.CommonPeriodFields` declares `PolylogVelocityTheorem.assembled` as an **axiom**.

All four files compiled. `Closed.lean` reported, for each of its four theorems, the axioms `propext`, `Classical.choice`, `Quot.sound` and `OAI.NumberTheory.Transcendence.MixedTate.PolylogVelocityTheorem.assembled`. A deliberately wrong bridge, with `h.one` in place of `h.formula`, made the stage fail, as it should.

What this shows: the two files are well formed, OpenAI's statement text elaborated in its own namespace over 121 of the 434 modules of its cone has the field types of the copy, and the closed theorems use nothing beyond the three standard axioms and OpenAI's closed declaration. What it does not show: that OpenAI's real file elaborates in the same way over its full cone, or anything about OpenAI's proof. In a real build the fourth entry of the axiom list must be absent.

## 4. The module that did not fit

`OAI.NumberTheory.Transcendence.Geo.Deligne.AlgHodge` (309 lines) lies in the import cone of OpenAI's `Velocity.lean`. Its compilation was stopped by the kernel at the session's memory limit in both runs that the logs attribute to it:

- inside a Lake build: `✖ Building OAI.NumberTheory.Transcendence.Geo.Deligne.AlgHodge (117s)`, `error: Lean exited with code 137`;
- alone, with Lake's command line and `-DElab.async=false`: killed after 124 s at a peak resident size of 13,824,116 kB.

Kernel log lines are in [lean/logs/alghodge-memory.txt](lean/logs/alghodge-memory.txt). How much memory the module needs was not determined. No workaround was applied: the limit belongs to the session, and the source was not modified. This is a limit of the machine. It is **not** evidence of a defect in the OpenAI file, and it is not evidence that the file compiles.

Consequences, from the import graph: 10 of the 434 modules of the statement cone depend on this module (itself, `Geo.Deligne.Hodge`, `Curves.Cobar.ArchSpec`, `MumfordTate.Realization.Arch`, `MumfordTate.Realization.HConjugate`, `MumfordTate.G.ArchTheorem`, `MixedTate.OneGeometric`, `MixedTate.ArchVelocity`, `MixedTate.MZVPaths`, `MixedTate.Dirichlet.Velocity`), and 128 of the 3,665 modules of the proof cone do, among them `Proofs.CommonPeriodFields`. So neither OpenAI's `Velocity.lean`, nor this package's `Velocity.lean`, nor `Closed.lean` could be compiled here. The modules that import it were never attempted. One of them is `Deep.Absolute.PPOmegaAction` (105 lines), for which two outside builds report peaks of 147.7 GiB and 177 GB ([source-audit.md](source-audit.md) §7, not verified here).

## 5. Partial replay of OpenAI's modules

The other 424 modules of the statement cone compiled without error. The 3,537 modules of the proof cone that do not import `AlgHodge` were then built in two passes: first with three parallel jobs (`LEAN_NUM_THREADS=3 lake build <3,537 module names>`), then once more with one job, which retries what the first pass left. The build also compiles the further Mathlib modules those need. A watchdog of this session stopped the largest compiler process of the build whenever the memory in use came within 1.1 GB of the session's limit, so that the limit would not end the whole build. The machine was restarted once during the first pass, and the build was resumed. It ended at 04:41 UTC on 17 December.

| Modules of the cone of `Proofs.CommonPeriodFields` | Count | Lines |
| --- | --- | --- |
| In the cone | 3,665 | 909,244 |
| Compiled | 3,517 | 888,414 |
| Not compiled: `Geo.Deligne.AlgHodge` and the modules that import it | 128 | |
| Not compiled: six modules stopped at the memory limit when compiled alone | 6 | |
| Not compiled: modules that import one of those six and not `AlgHodge` | 14 | |

The six are `Deep.Absolute.WeaveEt`, `Deep.Frob.Evaluation`, `Deep.Relative.ChartModel`, `Geo.Deligne.MixedLog`, `Geo.Katz.Fiber` and `MumfordTate.M.MarkMarkerSpread`. In the one-job pass each was stopped at a resident size between 13.0 and 13.3 GB. How much memory they need was not determined, and as in Section 4 this says nothing about whether they compile. Every failure in the logs of both passes is a compiler process ended with code 137, which is the watchdog's stop signal or the kernel's. No module failed with an error message of Lean. The stage log, the watchdog log and the tally are in [lean/logs/partial-replay.txt](lean/logs/partial-replay.txt). The counts are numbers of `.olean` files, from `oai_audit.py --built DIR --tally-only`.

A partial replay establishes nothing about `PolylogVelocityTheorem.assembled`. It is recorded so that a later full replay knows what to expect: at least seven modules did not fit in the 14.3 GB of this session, each with one compiler process, and by outside reports one module that was not attempted needs more than ten times that.

## 6. To finish on a larger machine

Run `sh replay.sh reduction challenge` first if preparing the Comparator challenge modules. The `velocity` stage imports the real structure and still assumes its proposition. The `closed` stage imports the upstream proof, builds the existing real-series wrapper and checks axiom reports. The fresh replay and Comparator commands remain separate. A successful dry run cannot substitute for any of these steps.

```sh
cd approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/lean
OPENAI_MATH=/path/to/openai/math sh replay.sh velocity closed
lake env lean CatalanVelocityOAI/Closed.lean        # prints the axioms of the four closed theorems
lake env leanchecker --fresh -v CatalanVelocityOAI.Closed   # replays the whole closure, OpenAI's proof included
lake env comparator Challenge/Closed.json            # needs comparator, landrun, lean4export
```

The commands are for OpenAI's sources as released. By outside reports that build needs a machine with more than 128 GiB of memory, and two third-party projects report builds of the same OpenAI file on less after reorganizing ten upstream modules ([source-audit.md](source-audit.md) §7). Neither report was verified here, and the modified modules were not fetched.

`CatalanVelocityOAI/Closed.lean` ends with `#print axioms` for its four theorems. The `closed` stage also asks for the report on `PolylogVelocityTheorem.assembled` itself. The expected set for each is `propext`, `Classical.choice`, `Quot.sound`. An additional axiom fails this check. A missing tool, timeout, memory limit or failed compilation leaves the check incomplete. Neither outcome disproves the mathematical proposition. Investigate any rejection of a specific proof term separately.

The target `CatalanVelocity.catalan_transcendental` states transcendence over $\mathbb Q$ of the actual real series. Check that statement against the challenge, replay the stored proofs from scratch and inspect the five axiom reports. The input definitions and the checker still require scrutiny. A successful replay is evidence about this formal statement at this revision. The project records mathematical admission separately.
