# Reproduce the approximation proof

First complete the [fixed-coordinate proof](../PER-proposal-alephnan-20261225-fixed-loop/replay.md), saving its checked objects with `--output`. Keep that work directory. Both stages use the same pins, Linux prerequisites and trust assumptions. All commands here run from the repository root. Use absolute paths for the work and output directories.

## Check from source

If the fixed-coordinate proof is still to be built, start here.

```sh
pkg=approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop
work=$(mktemp -d)
python3 -B "$pkg/check.py" "$work" --from-source --jobs 4 --output "$work/checked"
```

After a source build or a resumed source build, run

```sh
app=approaches/periods/work/PER-proposal-alephnan-20261226-approximation
python3 -B "$app/prove.py" "$work" "$work/checked" "$work/additional" \
    --from-source --jobs 2 --output "$work/bounds"
```

If the first proof used the pinned library cache, omit `--from-source` from `prove.py`. The 447 additional modules are always built from their Lean sources on the first run. Using `--recheck-built` verifies their saved bytes before reuse. Each `--output` path must be new. Use two workers on a 16 GiB machine. Compiling the logarithmic de Rham complex can require about 7 GiB in one process. The build can spend several minutes on a single module.

## What the script does

1. [prove.py](prove.py) validates the base input and object manifests. In source mode it repeats the input scan and the library receipt check from `--resume-source`. For the first proof it requires the seven-object solution digest from its [receipt](../PER-proposal-alephnan-20261225-fixed-loop/receipt.txt). Only the four `FixedLoop` objects and `CatalanTranscendence.olean` enter the new solution.
2. [extra.py](extra.py) reads one more public Git blob, `lean/OAI/NumberTheory/Approximation/Weak.lean`, from the same pinned OpenAI commit. The sparse checkout may need network access for this one file. The code checks its Git object and SHA-256. Lean parses the imports of the additional libraries. The program walks the dependency graph of `CurvePeriods.PolynomialApproximation` back to the verified inputs, checks each new source against its Git blob and verifies a digest over sorted module names and contents.
3. [compile_extra.py](compile_extra.py) compiles 123 more Mathlib modules and 324 OpenAI modules in an offline sandbox. The supplementary object directory has absolute symlinks to `/pkgs` and `/built`. These point to read-only inputs **inside** the sandbox. Inspect it with `find` without following links. The digest records the targets of symlinks as well as the bytes of regular files. The script omits individual links to compiler logs, generated C files and cache metadata so both layouts have the same manifest.
4. The checker uses the earlier [ProofAudit.lean](../PER-proposal-alephnan-20261225-fixed-loop/ProofAudit.lean) and this package’s [Audit.lean](Audit.lean). [Specification.lean](Specification.lean) compiles against only the original library files. Each solution source compiles separately, with earlier objects read-only and without the specification. The [negative controls](controls.py) change 2 to 3, weaken eventuality to frequency, increase the number of variables in the exponent, and hide a new axiom behind an opaque body. All four must be rejected.
5. The checker compares the six types and the declarations behind the statement symbols in separate environments. It audits the solution’s dependencies, including opaque values. It requires membership, the two arithmetic inputs on $G$ and $(\pi,G)$, and the curve-period approximation and subspace theorems. The separate membership trace excludes `FixedLoop.over_pi_of_comparison`, `CatalanTranscendence.catalan_transcendental` and `CurvePeriods.real_curve_period_approximation`. Lean and Lean4Lean each reconstruct the proof terms in an empty environment. The script compares the replayed declarations to those imported, then compares the sorted lists of names and kinds.

The independent [example at denominator 119](NearFraction.lean) uses only Mathlib. As a separate step the script prints the axioms, then runs `leanchecker -v NearFraction` against its imports. This illustration is outside the six principal declarations.

## Additional Rust check

Use the [tools and controls](../PER-proposal-alephnan-20261225-fixed-loop/rust/README.md) built for the first proof. Set `rust` to the absolute directory made by `rust/build.sh`. If the first proof used the cache, omit `--from-source`.

```sh
python3 -B "$app/rustcheck.py" "$work" "$work/additional" "$work/bounds" \
    "$rust" "$work/nanoda-bounds" --from-source --jobs 2
```

[rustcheck.py](rustcheck.py) supplies the two read-only base mounts to the [same export verifier](../PER-proposal-alephnan-20261225-fixed-loop/rust/replay.py). It checks the proofs with nanoda, verifies the complete list against the joint coverage manifest plus six statement wrappers and compares the type of each theorem to the domain of its specification in the export. The output is under `$work/nanoda-bounds/run`. The export requires additional disk space. Use only the objects from the preceding check. The Rust procedure trusts the exporter and its inputs.

## Direct comparison of the six declarations

First follow the [Comparator instructions](../PER-proposal-alephnan-20261225-fixed-loop/comparator/README.md) for the fixed-coordinate proof. Retain the absolute paths `inputs` and `extra` from that procedure. Here `extra` is the Comparator work directory. The additional Lean objects are in `$work/additional`. Return to the repository root with the same definitions of `pkg`, `app` and `work` as above.

```sh
block=approaches/periods/work/PER-proposal-alephnan-20261221-closed-series/netblock.py
python3 -B "$app/compare.py" "$inputs" "$work/additional" "$work/bounds" "$extra/bounds"
bash "$pkg/comparator/run.sh" "$inputs" "$extra/tools/bin" "$extra/bounds" "$block" "$work/additional"
```

[compare.py](compare.py) checks the specification and overlay digests. It prepares six temporary challenge statements from the premises in [Specification.lean](Specification.lean). Only the challenge side has placeholders. The solution imports `Approximation`, and Comparator checks the theorem names directly. The last argument to the runner mounts the additional imports read-only. Require status zero and `Your solution is okay!`. Check the Landrun diagnostics as described in the earlier instructions.

The [Comparator transcript](comparator.txt) records all six checks. Its six `sorry` warnings concern the temporary statement file. The host had no Landlock support. The outer Bubblewrap sandbox and seccomp network filter remained active.

See the [receipt](receipt.txt) and [record of the Rust export](nanoda.json) for the actual runs. Repository CI checks the project baseline and claim index separately.
