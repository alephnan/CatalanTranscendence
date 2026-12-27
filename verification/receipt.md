# Checking the reorganized proof

[Replay results](#replay-results) · [Read the proof](../lean/README.md) · [Repeat the checks](README.md) · [Trace a theorem](README.md#trace-a-single-theorem)

This is a computational self-check. The review status of Rafael Guevara’s paper and the existing research records is unchanged. The comparison uses [the previous repository revision](https://github.com/alephnan/CatalanTranscendence/tree/11620cbffa2105de0788cdd8411ab4aceebd79ae) as the baseline. The [eleven main statements](Specification.lean), [finite-sum statement](finite/Specification.lean) and [six approximation statements](approximation/Specification.lean) are byte-for-byte identical to their predecessors.

## What changed in the dependence on OpenAI

Start with the same theorem on both revisions, `CatalanTranscendence.catalan_transcendental`. Count imports of its containing module, formerly `CatalanTranscendence` and now `FixedLoop.Core`. To measure actual use, follow the theorem’s type and proof, including opaque values, private lemmas and inductive families. Assign each reached name to the module that defines it. The module prefix `OAI` identifies the OpenAI library.

| Measure for transcendence over ℚ | Previous | Current |
| --- | ---: | ---: |
| OpenAI modules imported | 705 | 528 |
| OpenAI modules contributing at least one declaration | 506 | 481 |
| OpenAI declarations reached | 19,209 | 18,135 |
| Of those, declarations with kind `thm` | 14,036 | 13,161 |
| All declarations reached, including Lean and Mathlib | 127,302 | 126,189 |

An example shows why the first two rows differ. Karthigeyan’s [`Catalan.Orbit`](https://github.com/aravindkarthigeyan/catalan-transcendence/blob/875dbf5d0a8af928acdc4b7a1ef16be962d6f356/Catalan/Orbit.lean#L1-L16) imports `OAI.NumberTheory.Catalan.Estimates.Contract`. It appears in `core.tsv` with count zero. The [audit](Audit.lean) rejects any use of `CatalanProof.G_eq_oai` or `OAI.InternalCatalan.catalan` in the eleven proofs.

Every current OpenAI declaration name in this trace was in the earlier trace. The difference is 1,074 names, including 875 theorem declarations. Private auxiliary proofs count, so these numbers measure Lean dependencies. They do not count distinct mathematical ideas.

Most of the reduction comes from [bounding the Taylor coefficients for a single cover](../lean/FixedLoop/CoverTransfer.lean). Of the removed names, 519 came from `Curves.RCost`, 278 from `Arith.Gauge` and 171 from `Curves.Taylor`. The argument fixes the slope first. The initial Taylor coefficients of the kernel columns, after clearing poles, affect only the intercept, which may depend on the covers.

There is a cost to specializing the argument. The original proof invoked broad results. The local proofs now refer to more individual lemmas. The number of distinct OpenAI theorem declarations referenced directly from outside that library rose from 86 to 179. Counting only this repository’s calls, excluding Karthigeyan’s modules, the change was 12 to 105. The [reference report](README.md#trace-a-single-theorem) shows these calls separately from the transitive counts above.

The local proof and examples grew from 937 lines in 12 files to 1,788 lines in [27 files](../lean/README.md). Twelve of the 27 modules build with Mathlib alone. These line counts include comments and blank lines and exclude specifications, audits and the PR 190 compatibility check.

For comparison, the module containing the rational theorem imported 205,689 lines of OpenAI source before and 151,844 after. This counts the complete source file for each `OAI.` row in the corresponding module report, including files that contribute no declarations.

## Where to review the remaining inputs

The following rows trace individual declarations. Their dependencies overlap, so the counts do not add. A hypothesis can be part of a statement without its construction being used. For the inspector, prefix the first five names with `FixedLoop.` and the last with `CatalanTranscendence.`.

| Declaration | OpenAI modules contributing | OpenAI declarations | What is still needed |
| --- | ---: | ---: | --- |
| [`over_pi_of_orbit`](../lean/FixedLoop/Periods.lean) | 0 | 0 | Karthigeyan’s period rows and an orbit preserving relations |
| [`HasDyadicOrbit.of_comparison`](../lean/FixedLoop/Dyadic.lean) | 8 | 135 | The rational transfer rule, given qualitative transfer and comparison data |
| [`CoverTransfer.transfer`](../lean/FixedLoop/CoverTransfer.lean) | 42 | 1,176 | The window estimates given by `Cover.WindowKit` |
| [`Readiness.ready`](../lean/FixedLoop/Readiness.lean) | 267 | 8,045 | The geometric construction of qualitative cover readiness |
| [`qualitativeTransfer`](../lean/FixedLoop/Rigidity.lean) | 228 | 10,202 | The arithmetic argument, given closure of the comparison systems |
| [`pi_transcendental`](../lean/Lindemann.lean) | 0 | 0 | Mathlib’s exponential estimate |

For example, if you can prove `HasDyadicOrbit` for these matrices by a smaller argument, [`over_pi_of_orbit`](../lean/FixedLoop/Periods.lean) lets you reuse the rest of the deduction. The nine OpenAI modules loaded by `FixedLoop.Periods` come through Karthigeyan’s comparison file. The proof of the criterion uses no declaration from them.

The [π argument](../docs/lindemann.md) previously reached 19,431 OpenAI declarations. It now uses only Mathlib and the local proofs. Across all libraries the trace for π dropped from 127,708 to 54,503 declarations.

The eleven main results together used 19,451 OpenAI declarations. They now use exactly the 18,135 reached by the single rational theorem. The [audit](Audit.lean) checks this inclusion directly. In particular, the [weight-two identities](../lean/WeightTwo.lean) no longer require the joint independence theorem.

## Reproducing the main comparison

The proof and checker sources are at [256fb25](https://github.com/alephnan/CatalanTranscendence/tree/256fb25c32cebf6fe7b1199df506374ffbc907c2). See the [replay instructions](README.md#rebuild-and-replay-from-source), [pinned inputs](upstream/pins.json) and [source credits](../THIRD_PARTY.md). Both builds used Lean 4.34.1, the same Mathlib revision, Karthigeyan’s commit `875dbf5d0a8af928acdc4b7a1ef16be962d6f356` and OpenAI’s commit `0a7d702ba75db81ba09de7600adeefcd637588c1`.

Run the [single-theorem commands](README.md#trace-a-single-theorem) for the current proof. To compare with the previous proof, use a separate checkout of `11620cbffa2105de0788cdd8411ab4aceebd79ae` and run [its original source build](https://github.com/alephnan/CatalanTranscendence/blob/11620cbffa2105de0788cdd8411ab4aceebd79ae/approaches/periods/work/PER-proposal-alephnan-20261225-fixed-loop/replay.md#rebuild-the-library-dependencies-from-git) with `--from-source`. That version requires a Git supporting `clone --revision`. From the current checkout, set `old` and `saved` to the absolute paths of the previous build’s work directory and its `--output` directory. Use the current inspector on both.

```sh
mkdir -p .lake/review
(
  set -e
  ulimit -s 131072
  export LEAN_SYSROOT="$old/lean-4.34.1-linux"
  export PATH="$LEAN_SYSROOT/bin:$PATH"
  export LEAN_PATH="$PWD/.lake/review"
  lean -R verification -o .lake/review/ProofDependencies.olean verification/ProofDependencies.lean
  export LEAN_PATH="$LEAN_PATH:$saved/solution:$old/source-build/build"
  for lib in "$old"/source-build/libraries/packages/*/.lake/build/lib/lean; do
    LEAN_PATH="$LEAN_PATH:$lib"
  done
  trace_previous_proof() {
    lean -s65536 --run verification/inspect.lean "$@" CatalanTranscendence \
      CatalanTranscendence.catalan_transcendental
  }
  trace_previous_proof > .lake/previous-core.tsv
  trace_previous_proof --from OAI > .lake/previous.tsv
  trace_previous_proof --references OAI > .lake/previous-calls.tsv
)
for file in previous openai; do
  tail -n +2 ".lake/$file.tsv" | cut -f2 | LC_ALL=C sort -u > ".lake/$file.names"
done
LC_ALL=C comm -23 .lake/previous.names .lake/openai.names | wc -l
LC_ALL=C comm -13 .lake/previous.names .lake/openai.names | wc -l
```

The two counts should be 1,074 and 0. Compare declaration names, since the module reporting a generated lemma may change with import order. The unfiltered `previous-core.tsv` and `core.tsv` reports also show unused imports and declarations from other libraries. For theorem counts, select `thm` in column three of `previous.tsv` and `openai.tsv`.

For the direct calls, count distinct target names. The first command in the loop includes Karthigeyan’s modules. The second excludes them, retaining both `FixedLoop` and `CatalanTranscendence`.

```sh
for file in .lake/previous-calls.tsv .lake/calls.tsv; do
  awk -F '\t' '$5 == "thm" {print $4}' "$file" | LC_ALL=C sort -u | wc -l
  awk -F '\t' '$5 == "thm" && $1 !~ /^(Catalan|upstream)\./ {print $4}' "$file" | LC_ALL=C sort -u | wc -l
done
```

## The six approximation results

These counts follow the union of the proofs of the six [approximation statements](approximation/Specification.lean). They include the shared proof of transcendence. The supplementary build alone went from 123 Mathlib and 324 OpenAI modules to 45 and 166 respectively.

| Measure for all six statements | Previous | Current |
| --- | ---: | ---: |
| OpenAI modules imported | 1,029 | 694 |
| OpenAI modules contributing declarations | 675 | 635 |
| OpenAI declarations reached | 25,477 | 24,162 |
| Of those, declarations with kind `thm` | 18,837 | 17,755 |
| Distinct OpenAI theorems called directly, including calls by Karthigeyan’s code | 116 | 257 |
| Distinct OpenAI theorems called directly by this project | 44 | 188 |
| All declarations reached | 139,023 | 136,910 |

The new proof reaches 1,082 fewer OpenAI theorem declarations. Across all kinds of declarations it drops 1,319 OpenAI names and adds four. All four come from [`OrdinaryLoopField`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Curves/PeriodSpec.lean#L108) and its [construction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Curves/PeriodGeneration.lean#L217). [Paths.lean](../lean/Approximation/Paths.lean) uses its lower inclusion to handle one pointed cover at a time. [Laws.lean](../lean/Approximation/Laws.lean) still depends on OpenAI’s subspace argument.

[OneVariable.lean](../lean/Approximation/OneVariable.lean) applies the real list estimate directly to the powers of $G$. The shift exponent follows from simultaneous approximation in dimension one and a [Mathlib-only change of exponent](../lean/Approximation/Exponent.lean). [The list estimates](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/Approx/Results.lean#L3-L8) still import `Arith.Exponent.First`. Its row now has count zero in the six proofs.

To reproduce the current counts, run these commands after [preparing Lake](README.md#development-with-lake). Use the same column filters as for the rational theorem. The [isolated check](approximation/README.md) also writes the module counts to `$work/bounds/modules.tsv`.

```sh
lake build ProofDependencies Approximation
trace_approximation() {
  lake env lean --run verification/inspect.lean "$@" Approximation \
    CatalanTranscendence.catalan_irrationality_exponent \
    CatalanTranscendence.catalan_shift_irrationality_exponent \
    CatalanTranscendence.catalan_shift_rational_lower_bound \
    CatalanTranscendence.catalan_polynomial_approximation \
    CatalanTranscendence.catalan_simultaneous_approximation \
    CatalanTranscendence.pi_catalan_polynomial_approximation
}
trace_approximation > .lake/bounds-modules.tsv
trace_approximation --from OAI > .lake/bounds.tsv
trace_approximation --references OAI > .lake/bounds-calls.tsv
```

The following command prints the number of OpenAI imports, OpenAI modules with at least one use, OpenAI declarations and total declarations, in that order. For the approximation results the output should be `694 635 24162 136910`. Use `.lake/core.tsv` or `.lake/previous-core.tsv` in place of `.lake/bounds-modules.tsv` to check the rational theorem.

```sh
awk -F '\t' '
  $1 ~ /^OAI\./ {imports++; used += ($2 > 0); names += $2}
  {total += $2}
  END {print imports, used, names, total}
' .lake/bounds-modules.tsv
```

## Replay results

OpenAI Codex (GPT-6 family, including three specialist agents) performed these computational self-checks on x86-64 Linux. Independent mathematical review remains open.

### Exact statements and proof terms

Lean and [Lean4Lean](README.md#read-the-results) accepted all 18 closed statements using the proof and verification sources at [256fb25](https://github.com/alephnan/CatalanTranscendence/tree/256fb25c32cebf6fe7b1199df506374ffbc907c2). Both replays used exactly `propext`, `Classical.choice` and `Quot.sound`. The nine negative controls were rejected. They included a changed denominator, an extra hypothesis, an off-by-one coefficient range, a weakened approximation quantifier and an axiom hidden behind an opaque proof.

The last column identifies the sorted `declarations.jsonl` list of names and kinds agreed by both kernels. The total includes additional recursors generated during replay. The dependency counts above use the reached declarations before these additional recursors.

| Scope | Replayed | Additional recursors | Total | SHA-256 of names and kinds |
| --- | ---: | ---: | ---: | --- |
| Eleven main results | 128,643 | 1,486 | 130,129 | `e763f62e2179518f3d32c88b96363e47f9e1962f89a6935e3ea94f28b623d178` |
| Finite sums | 126,195 | 1,475 | 127,670 | `125fb3f0c037e2faee87c621b3bcf79547602080b223b09eea57b5ad41d57e08` |
| Six approximation results | 136,910 | 1,625 | 138,535 | `1d229999282f0b1aa721a15e9c46028852a3e5050645edbb85603e3f7db554f6` |

The following digests identify the independently compiled Mathlib statements and the solution objects. Each solution digest covers [relative paths and file contents](upstream/proof_inputs.py).

| Artifact | Files | SHA-256 |
| --- | ---: | --- |
| Main `Specification.olean` | 1 | `4f34aa25a91b30394559765d6be0e4760657d332ecec95021245fda4df3df4a3` |
| Main solution | 17 | `694f3f22609306d979b04324fff12f0668519a7c4970d783aac13fae52cbfa5a` |
| Approximation `Specification.olean` | 1 | `d9364e927def1e2fa40032109785b9c84517f34b3fdccd39fe423987f3409707` |
| Approximation solution | 19 | `68630386c450456ad512c07a3a3c67b0efbb35fa6d44f17ae345f2c2dc24ded6` |

The finite-sum and example checks ran in parallel with the main replay, using a byte-identical copy of its solution. The [approximation check](approximation/README.md) rebuilt the proofs against the completed main run. It used `--recheck-built` to verify and reuse the 211 supplementary modules compiled from source.

[Lake](README.md#development-with-lake) built the default and optional targets. `leanchecker` replayed all 27 local proof modules. The [example audit](ExampleAudit.lean) checked 42 theorems across five modules. The Mathlib-only targets also built without either external proof repository. For the rational theorem and the six approximation statements, the inspector produced byte-identical traces on Lake and isolated objects when given the same entry modules.

The [clean source build](README.md#rebuild-and-replay-from-source) compiled 4,653 library modules and 554 external proof modules from the pinned sources. A second run used `--resume` with 4,650 library modules built from source for the earlier proof. It verified those modules and built the other three. Both main runs produced byte-identical saved objects, module reports and declaration lists.

### Optional checks

[Nanoda](rust/README.md) accepted both exports. Each contained the total above plus one specification wrapper per statement. The controls rejected a wrong type, a changed declaration kind, an extra axiom, a missing target and a damaged proof.

| Scope | Exported declarations | SHA-256 of `proof.ndjson` |
| --- | ---: | --- |
| Main | 130,140 | `3928418e88a0d8edbcb38a29c30093c96905b6d8321e5eba6e31c654c3778879` |
| Approximation | 138,541 | `4bb5152243d1dea31660d53ac876d0e55a508d4b36f2ce79ae971c2b01ea93de` |

[Comparator](comparator/README.md) accepted all eleven current main statements, the six approximation statements and the four earlier PR 190 challenges. Its controls rejected a changed type and an extra axiom. The staged inputs matched the final checked objects. Comparator ran under Bubblewrap with the network filter active. Landlock was unavailable on this host.

For compatibility, `examples.py --legacy` also replayed the [original PR 190 reduction](legacy/Check190.lean). Both checkers accepted the [archived rational proof](../approaches/periods/work/PER-proposal-alephnan-20261221-closed-series/replay.py) using the original 732 upstream modules. For that last test the source-built reference manifest replaced the check of downloaded cache archives. Access to `cache.mathlib.org` returned HTTP 403, so downloading and unpacking the optional cache remains untested here.
