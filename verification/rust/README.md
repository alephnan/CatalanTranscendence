# Check the eleven exported statements with nanoda

After the [main verification](../README.md), set `work` to its private directory and keep the saved `$work/checked` objects. Use Linux x86-64 with the main prerequisites, xz and Git supporting `clone --revision`. The optional scripts run on the host, in a private directory with space for the local Rust toolchain and NDJSON export. Only [build.sh](build.sh) needs the network.

## Reproduce

Run from the repository root.

```sh
rust="$work/rust"
bash verification/rust/build.sh "$work" "$rust"
python3 -B verification/rust/controls.py "$work" "$rust"
python3 -B verification/rust/replay.py "$work" "$work/checked" "$rust" \
  "$work/nanoda" --jobs 2
```

## Scope

[Results.lean](../Results.lean) imports the joint theorem and the weight-two branch. [replay.py](replay.py) loads the saved solution and specification together for export. The exporter selects the eleven theorem pairs and their dependencies. The expression ID of each theorem type must equal the domain of the corresponding `Expected` theorem, whose codomain is `True`. The exporter normalizes metadata and let flags. The [isolated check](../ProofAudit.lean) separately compares the declarations behind the statement symbols.

The export must cover the complete `declarations.jsonl` from both Lean replays, including generated recursors, plus the eleven statement wrappers. Nanoda checks the exported terms with exactly `propext`, `Classical.choice` and `Quot.sound` allowed. This procedure relies on the exporter. Keep the run directory for the proof terms, configuration, logs and receipt.

[Controls](controls.py) check three valid pairs and require rejection of a changed declaration kind, a wrong statement, an extra axiom, a missing target and a corrupt proof body. The [approximation procedure](../approximation/README.md#additional-rust-check) uses the same tools.
