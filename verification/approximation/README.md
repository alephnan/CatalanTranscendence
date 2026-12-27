# Verify the approximation results

[Six Mathlib statements](Specification.lean) · [One variable](../../lean/Approximation/OneVariable.lean) · [Two variables](../../lean/Approximation.lean) · [Mathematical guide](../../docs/approximation.md) · [Dependency checks](Audit.lean)

Run `lake build Approximation.Exponent` to check the [change of exponent](../../lean/Approximation/Exponent.lean) with Mathlib alone. For the entire branch run `lake build Approximation` after the [Lake preparation](../README.md#development-with-lake). The isolated procedure below starts from a completed [main verification](../README.md). Keep `work` and the saved `$work/checked` directory. Run all commands from the repository root.

## Check from source

```sh
app=verification/approximation
python3 -B "$app/prove.py" "$work" "$work/checked" "$work/additional" \
  --jobs 2 --output "$work/bounds"
```

Use two workers on a machine with 16 GiB RAM. Use `--recheck-built` and a fresh output path to reuse a completed, verified supplementary build.

[prove.py](prove.py) verifies the base manifest and copies only the core and joint-independence objects. [extra.py](extra.py) selects the additional imports and checks their Git blobs. It may need network access to read `OAI.NumberTheory.Approximation.Weak` at the same pinned commit. [compile_extra.py](compile_extra.py) builds 45 supplementary library modules and 166 OpenAI modules in the disconnected sandbox. The object directory contains absolute symlinks to the read-only `/pkgs` and `/built` mounts inside that sandbox.

The [path argument](../../lean/Approximation/Paths.lean) and [real subspace argument](../../lean/Approximation/Laws.lean) give the approximation laws used here. [Membership](../../lean/Approximation/Membership.lean) uses the signed path integral independently of the transcendence proof. The [audit](Audit.lean) checks this separation, checks that the five one-variable results avoid the proof of transcendence of π and requires the independence proof for the joint bound.

The [controls](../controls.py) change the exponent, the eventual quantifier and the dimension, and introduce an extra axiom. A passing run compares all six types with the Mathlib statements and replays their proof terms in both kernels. The output contains `membership.tsv` and `modules.tsv` alongside the objects and the common declaration list. The [example with denominator 119](../../lean/Examples/NearFraction.lean) gets a separate Mathlib-only compile and `leanchecker` check.

## Additional Rust check

Use the [Rust tools](../rust/README.md) from the main verification.

```sh
python3 -B "$app/rustcheck.py" "$work" "$work/additional" "$work/bounds" \
  "$rust" "$work/nanoda-bounds" --jobs 2
```

## Direct comparison of the six declarations

Use `cmp` and `block` from the [Comparator procedure](../comparator/README.md).

```sh
python3 -B "$app/compare.py" "$work" "$work/additional" "$work/bounds" "$cmp/bounds"
bash verification/comparator/run.sh "$work" "$cmp/tools/bin" "$cmp/bounds" \
  "$block" "$work/additional"
```

Check for the six actual theorem names and `Your solution is okay!`. The generated challenge has six intentional placeholders. They exist only in the disposable Comparator directory.
