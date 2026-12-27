# Check the proof

For individual review use Lake. To compare the closed theorems against isolated Mathlib statements, use the Linux replay below. All commands start at the repository root. See the [verification record](receipt.md) for measured dependency counts and checks on the current proof.

| Scope | Read the statements | Read the checker |
| --- | --- | --- |
| Eleven statements covering $G$, $\pi$, shifts, independence and the two dilogarithm identities | [Specification.lean](Specification.lean) | [Audit.lean](Audit.lean) · [check.py](check.py) |
| One elementary statement using finite sums | [finite/Specification.lean](finite/Specification.lean) | [finite/Audit.lean](finite/Audit.lean) · [finite/verify.py](finite/verify.py) |
| Six approximation statements | [approximation/Specification.lean](approximation/Specification.lean) | [approximation/Audit.lean](approximation/Audit.lean) · [instructions](approximation/README.md) |

## Optional proof-only checkout

For a new checkout devoted to the proof, Git can leave the research packages and logs out of your working tree.

```sh
git clone --sparse --filter=blob:none https://github.com/alephnan/CatalanTranscendence.git
cd CatalanTranscendence
git sparse-checkout set lean verification docs/proof templates
```

This keeps the Lean project, verification tools, proof guides and illustrated paper. Use a full checkout for the claim index, repository-wide tests and optional PR 190 compatibility checks. In a sparse clone, `git sparse-checkout disable` restores those files.

## Development with Lake

Use Python 3.10+, a recent Git with sparse checkout, and [Elan](https://github.com/leanprover/elan) to select [Lean 4.34.1](../lean-toolchain). [Lake](../lakefile.toml) locks Mathlib in [lake-manifest.json](../lake-manifest.json). The optional command `lake exe cache get` downloads prebuilt library files when the Mathlib cache is accessible.

These targets need only Lean and Mathlib. You can check them before downloading either external proof repository.

```sh
lake build FixedLoop.Transfer FixedLoop.Series FixedLoop.Coefficients
lake build Lindemann WeightTwo.Derivation WeightTwo.Dilogarithm
lake build Approximation.Exponent Examples.Character Examples.NearFraction
```

For a module-level kernel replay, run `lake env leanchecker -v FixedLoop.Transfer` after building that module. This checks its local declarations against the imported libraries. The full replay below also checks the declarations used from those libraries.

To check the remaining [modules](../lean/README.md), run

```sh
python3 -B verification/upstream/prepare.py --lake
lake build FixedLoop.Core
lake build
lake build WeightTwo Approximation Examples
```

[prepare.py](upstream/prepare.py) fetches Karthigeyan’s construction and a sparse checkout of OpenAI’s library into `.lake/upstream/`. It checks their pinned revisions, the main import graph and the source bytes. Rerunning the command verifies the existing checkouts. Lake uses these as source directories and follows the actual imports. Neither external project’s Lake configuration runs.

After building the default and optional targets, replay every local proof module against its imports with

```sh
LEAN_NUM_THREADS=1 lake env leanchecker -v FixedLoop Lindemann CatalanTranscendence WeightTwo Approximation Examples
```

To use the result, save the following in a Lean file and run `lake env lean path/to/file.lean` after `lake build`.

```lean
import CatalanTranscendence

#check CatalanTranscendence.catalan_transcendental
#check CatalanTranscendence.catalan_transcendental_over_qbar_pi
#print axioms CatalanTranscendence.pi_catalan_algebraicIndependent
```

## Trace a single theorem

[inspect.lean](inspect.lean) follows the expressions of a theorem, including its proof, opaque bodies and inductive families. It uses the [same dependency traversal](ProofDependencies.lean) as the isolated replay. Try a Mathlib-only proof first.

```sh
lake build ProofDependencies FixedLoop.Transfer
lake env lean --run verification/inspect.lean --from FixedLoop FixedLoop.Transfer \
  FixedLoop.transcendental_of_fixed_coordinate
```

The output includes the private coefficient-lifting lemma. With the pinned sources prepared, you can check the boundary between the orbit argument and its construction.

```sh
lake build ProofDependencies FixedLoop.Periods
lake env lean --run verification/inspect.lean --from OAI FixedLoop.Periods \
  FixedLoop.over_pi_of_orbit
lake env lean --run verification/inspect.lean --references OAI FixedLoop.Dyadic \
  FixedLoop.HasDyadicOrbit.of_comparison
```

The first trace prints just its column headings. The criterion uses no OpenAI declarations. The second trace shows how the construction applies `LoopD.DQual.rat` to transport rational relations.

To open an external lemma, use its module name. Replace the dots by slashes and append `.lean`. Look under `.lake/upstream/ak/` for `Catalan` and `upstream` modules, or `.lake/upstream/oai-old/lean/` for `OAI`. For example, compare [the pinned transfer theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/LoopD/Qual.lean#L24-L42) with [its use at the prime 2](../lean/FixedLoop/Dyadic.lean).

```sh
git -C .lake/upstream/oai-old grep -n -F 'theorem DQual.rat ' -- \
  lean/OAI/NumberTheory/Transcendence/MixedTate/LoopD/Qual.lean
```

To trace the closed theorem, run

```sh
lake build ProofDependencies FixedLoop.Core
lake env lean --run verification/inspect.lean FixedLoop.Core \
  CatalanTranscendence.catalan_transcendental > .lake/core.tsv
lake env lean --run verification/inspect.lean --from OAI FixedLoop.Core \
  CatalanTranscendence.catalan_transcendental > .lake/openai.tsv
lake env lean --run verification/inspect.lean --references OAI FixedLoop.Core \
  CatalanTranscendence.catalan_transcendental > .lake/calls.tsv
```

The last column of `--from` gives the declaration kind used in the replay. For example, `thm` includes private lemmas and generated proofs. The `--references` report lists each direct reference from a declaration outside the selected modules to one inside them. Its columns give the source module, source declaration, target module, target declaration and target kind.

The first command counts all OpenAI theorem declarations used transitively. The second lists distinct OpenAI theorems referenced directly from this repository. It omits calls from Karthigeyan’s modules.

```sh
awk -F '\t' '$3 == "thm" {n++} END {print n+0}' .lake/openai.tsv
awk -F '\t' '$5 == "thm" && $1 !~ /^(Catalan|upstream)\./ {print $4}' .lake/calls.tsv | sort -u
```

The `--references` option also shows where the proof of transcendence of π uses Mathlib’s exponential estimate. This example needs only Mathlib.

```sh
lake build ProofDependencies Lindemann
lake env lean --run verification/inspect.lean --references Mathlib.NumberTheory.Transcendental.Lindemann \
  Lindemann CatalanTranscendence.pi_transcendental
```

The first argument after the options names a compiled module. Supply one or more fully qualified declaration names after it. The default output counts reached declarations per imported module. With `--from`, supply a module prefix such as `OAI.NumberTheory.Transcendence.Curves` to list individual names, including private declarations. The command stops on unexpected axioms. It inspects existing objects and does not independently verify their proofs.

## Rebuild and replay from source

Use x86-64 Linux with Python 3.10+, `/usr/bin/python3`, Git with sparse checkout, curl, GNU tar, zstd, GCC, Bubblewrap and `libseccomp.so.2`. The host must allow Bubblewrap to create a PID namespace. Allow at least 12 GiB free on a disk-backed filesystem. Four workers suit a 16 GiB host. Reduce `--jobs` on smaller machines. This build downloads the pinned Lean distribution and needs no local Lean installation.

```sh
work=$(mktemp -d "$HOME/catalan-check.XXXXXXXX")
python3 -B verification/check.py "$work" --from-source --jobs 4 --output "$work/checked"
```

Keep `work` private. Each `--output` must name a new directory. To resume or repeat a completed build, keep the work directory and use

```sh
python3 -B verification/check.py "$work" --resume --jobs 4 --output "$work/checked-again"
```

[The source check](sourcebuild.py) reads Lean import headers, checks Git blobs including embedded ProofWidgets resources, and verifies the [pinned inputs](upstream/pins.json). [The library compiler](upstream/compile_libraries.py) records each module and its five object parts. The [shared build code](upstream/build_modules.py) follows the imports and rejects Lean warnings about placeholder proofs. Resume checks the source index, compiler scripts and saved receipts. The 23,250 original object parts must match the reference release. A separate digest covers the 15 object parts for the three additional Mathlib modules listed in `EXTENSIONS`.

The strict check builds 4,653 library modules, including the 4,650 from the original reference set. The extra reference roots are explicit in `pins.json`. The [upstream compiler](upstream/compile.py) builds only the proof graph reached from the current Lean sources, **528 OpenAI and 26 Karthigeyan modules**. The original rational replay built 705 and 27 respectively. A partial upstream build restarts at that stage. A completed build is reused only after verification. Local proofs and the checker are rebuilt each time.

## Alternative with a pinned library cache

Use a separate private directory for this mode. It requires access to `cache.mathlib.org`. The downloaded archives and unpacked library tree have pinned digests. Allow room for a private copy of the 23,250 original object parts. The compiler reads the cache from a read-only mount, checks the copy against the release and builds the three remaining modules from source. Both modes produce the same `source-build/` layout, so every downstream command works with either one.

```sh
work=$(mktemp -d "$HOME/catalan-cache.XXXXXXXX")
python3 -B verification/upstream/prepare.py "$work"
python3 -B verification/check.py "$work" --jobs 4 --output "$work/checked"
```

For an offline recheck of that completed run, use

```sh
python3 -B verification/upstream/prepare.py "$work" --existing
python3 -B verification/check.py "$work" --recheck-built --output "$work/checked-again"
```

## Read the results

A successful main run ends with `PASS: eleven closed statements, both replays.` [Results.lean](Results.lean) brings the two independent branches together only for verification.

1. The [specification](Specification.lean) encodes each expected type $T$ as the sole premise of a trivial theorem $T\to\mathrm{True}$. Only Mathlib is available to the statement compiler. Each proof file compiles in a fresh directory with earlier objects mounted read-only. It cannot import the specification. The [offline boundary](upstream/proof_inputs.py) drops credentials and [blocks network calls](upstream/netblock.py).
2. [Negative controls](controls.py) require rejection of a shifted denominator, an extra hypothesis about $\pi^2$ and an axiom hidden by an opaque proof.
3. [ProofAudit.lean](ProofAudit.lean) compares the full expressions and the declarations behind their symbols. It follows proof values, opaque bodies and inductive families. It rejects unsafe and partial declarations and permits exactly `propext`, `Classical.choice` and `Quot.sound`.
4. [Audit.lean](Audit.lean) checks the proof direction. In particular, the central proof cannot use a previous Catalan conclusion, the proof of transcendence of $\pi$ or the weight-two application. The proof of π’s transcendence and the standalone algebra, derivation and series lemmas cannot use either external proof library. The single-orbit criterion may use Karthigeyan’s matrix lemmas but no OpenAI declarations. Constructing that orbit still uses OpenAI’s results. The final weight-two theorem also uses the core result, so its full dependency tree includes the external geometry. The audit checks that none of the ten other statements uses any OpenAI declaration beyond those already reached from the rational theorem.
5. The Lean kernel and [Lean4Lean](https://github.com/digama0/lean4lean/tree/0985461090fdbfc0d69aaf3454bbf9fc25679431) independently rebuild the reached declarations in empty environments. The verifier checks their values and types, including recursors generated for mutual families, and compares sorted names and kinds.

The output directory contains `statement/`, `solution/`, the agreed `declarations.jsonl` and two tab-separated reports. `core.tsv` traces just the rational transcendence theorem. `modules.tsv` covers all eleven targets. Each row gives a source module and the number of its declarations reached, including private declarations. A zero marks an import outside that proof closure. To find OpenAI modules that contribute declarations to the central theorem, run

```sh
awk -F '\t' '$1 ~ /^OAI\./ && $2 > 0' "$work/checked/core.tsv" | sort -k2,2nr
```

These counts distinguish import cost from use in the formal argument. A module with no reached declarations may still be needed by a tactic, by elaboration or by another upstream source file. The isolated `core.tsv` is computed in `Results`, so it includes additional zero rows for modules loaded by the other branches. Its positive counts agree with the trace from `FixedLoop.Core` alone.

## Check the theorem using finite sums

After the main verification, run

```sh
python3 -B verification/finite/verify.py "$work" "$work/checked"
```

This checks [FiniteSums.lean](../lean/Examples/FiniteSums.lean) against its [elementary statement](finite/Specification.lean). Two controls change the upper coefficient index and omit the top term, respectively. Both replays must succeed on the unmodified statement.

## Check the Dirichlet beta and other examples

```sh
python3 -B verification/examples.py "$work" "$work/checked"
```

The script compiles the four additional library modules for [the character](../lean/Examples/Character.lean) and runs `leanchecker` on all five example modules. [ExampleAudit.lean](ExampleAudit.lean) checks the axioms of every theorem in those modules, including private lemmas. You can also run `lake env lean verification/ExampleAudit.lean` after `lake build Examples`. Add `--legacy` to also compile the [historical velocity reduction](legacy/Check190.lean) and its additional imports. Only that compatibility test needs the original PR 190 sources under `approaches/`.

## Changing a proof or its imports

1. Edit the relevant file in [lean/](../lean/README.md) and build that module. Compare the [individual dependency reports](#trace-a-single-theorem). Keep the independent specifications fixed for a refactor.
2. When main proof imports change, run `python3 -B verification/upstream/prepare.py --lake`. [The script](upstream/prepare.py) checks the fetched Git blobs and reports the observed module counts and hashes if the graph differs. For changes confined to approximation, [prove.py](approximation/prove.py) reports the additional inputs. Inspect the changed imports before revising the `proof` section of [pins.json](upstream/pins.json). Preserve the `historical` section for the earlier rational proof. The strict source and cache checks also fix the reference library set.
3. Rebuild changed upstream inputs in a fresh work directory. The main check prints the upstream and solution object manifests. [check.py](check.py) uses `UPSTREAM` for the verified external graph and `SOLUTION` to identify the saved objects accepted by downstream checks. The approximation check has its own [input](approximation/extra.py) and [object](approximation/prove.py) manifests. Investigate any change to the digests before updating them.
4. The checks in [Audit.lean](Audit.lean) and [approximation/Audit.lean](approximation/Audit.lean) require certain lemmas in the proof terms. When replacing one, document the new argument and update the corresponding required name in `checkUses`. Keep the statement and exclusion checks intact.
5. Repeat the affected replays and controls. Record which propositions, proof dependencies, axiom sets and output hashes you checked. An import count alone cannot establish that the theorem still holds.

## Independent checks and limits

[Approximation](approximation/README.md) has a separate statement comparison and replay. [Comparator](comparator/README.md) compares the theorem names and types. [Nanoda](rust/README.md) checks exported proof terms with a Rust kernel. These optional procedures have their own controls.

A replay relies on the stated definitions, the three standard axioms, the source and object readers, the compiler, the checkers and the host. Lean and Lean4Lean share design and implementation history. Mathematical interpretation and independent review remain separate tasks. The repository’s `python3 -B scripts/verify.py` checks source layout, the research baseline, the claim index and local links. It does not run Lean.
