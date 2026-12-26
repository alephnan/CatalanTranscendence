# Optional Rust check of the eleven statements

After [check.py](../check.py) verifies the solution and the isolated Mathlib specification, nanoda can check the exported proof terms with a separate Rust implementation.

## Reproduce

Run from the proof package directory. Set `work` to the absolute path of the private directory for the main check. The examples use the `--output "$work/checked"` saved there. Choose the block for the same dependencies you used in that check.

If you built the libraries from source, run

```bash
extra=$(mktemp -d)
bash rust/build.sh "$work" "$extra/rust"
python3 -B rust/controls.py "$work" "$extra/rust" --from-source
python3 -B rust/replay.py "$work" "$work/checked" "$extra/rust" "$extra/run" --from-source --jobs 2
```

If you used the pinned library cache, run

```bash
extra=$(mktemp -d)
bash rust/build.sh "$work" "$extra/rust"
python3 -B rust/controls.py "$work" "$extra/rust"
python3 -B rust/replay.py "$work" "$work/checked" "$extra/rust" "$extra/run" --jobs 2
```

Use Linux x86-64 with the main build prerequisites and xz. Choose a disk-backed temporary directory with room for a local Rust installation and the NDJSON export. The optional scripts run directly on the host. Only [build.sh](build.sh) needs the network. It downloads the public dependencies into a new directory. It compiles [lean4export 076e8e5](https://github.com/leanprover/lean4export/tree/076e8e57707e813375e8f9da8bf989799ace9680) unchanged against the pinned Lean 4.34.1 shared libraries using GCC. Its upstream tag is 4.34.0. It builds [nanoda 7aa17cf](https://github.com/ammkrn/nanoda_lib/tree/7aa17cf6d5aca6a298db935f5a317076db2d1e25) unchanged with [Rust 1.101.0](https://static.rust-lang.org/dist/2026-12-24/channel-rust-stable.toml) and the upstream Cargo.lock. No system installation or compiler patch is needed.

## Scope

[replay.py](replay.py) loads the saved solution and statement objects together for export. The solution module [WeightTwo](../WeightTwo.lean) imports [CatalanTranscendence](../CatalanTranscendence.lean) and adds `CatalanTranscendence.weight_two_at_i`. The exporter selects only the eleven theorem pairs and their dependencies. Each theorem type must have the same expression ID as the domain of its `Expected` counterpart, whose codomain must be `True`. The exporter shares equivalent expressions after stripping metadata and normalizing let flags. The isolated comparison in [ProofAudit.lean](../ProofAudit.lean) separately checks the meanings of constants and axiom signatures.

Nanoda checks every exported declaration with exactly `propext`, `Classical.choice` and `Quot.sound` admitted. Its printer hides proof terms. The run directory retains those terms in `proof.ndjson`, the configuration, logs and a hash receipt. Counts include complete inductive blocks and the eleven specification wrappers. The [receipt](receipt.json) lists the exact export and input hashes. The Rust check relies on honest export, the toolchain and the host. The exporter skips unsafe and partial declarations. Keep the main Lean audit.

The export must cover the complete list in `$work/checked/declarations.jsonl`. The two Lean replays produce that file independently. There are 130,664 names in the dependency set. Reconstructing the complete inductive families gives 1,509 further recursors. Both kernels therefore produce 132,173 names. Adding the eleven `Expected` wrappers gives 132,184 entries in the export. The script compares the actual names and declaration kinds, using structured Lean names to distinguish numeric and string components. This checks the selection of declarations. Checking their mathematical content still requires the replays and the exporter.

[controls.py](controls.py) tests three matched pairs and rejects a changed declaration kind with the same count, a wrong statement, an extra axiom, a missing target and a corrupted proof body.
