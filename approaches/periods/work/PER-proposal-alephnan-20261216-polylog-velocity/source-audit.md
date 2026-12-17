# Source audit: the velocity theorem in openai/math

This note records what was read in the public repository [openai/math](https://github.com/openai/math) and how to recompute it. It is a **reading audit**. Reading establishes what the source says. It does not establish that the source compiles or that its proofs are correct. Kernel evidence is kept apart in [replay.md](replay.md).

Run the textual audit on a clean, full checkout with Git history at the pinned commit. The script checks the local source counts, quotations and hashes in the saved report. It does not check the external reports in Section 7.

```sh
python -B -I approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/oai_audit.py /path/to/openai/math --check
```

The saved output is [oai-audit.txt](oai-audit.txt). The script uses the standard library and Git, and runs no Lean. Its dependency and keyword scans operate on source text. They cannot certify the elaborated proof or exclude every way to introduce an axiom. With `--built DIR` it also counts the modules that have a compiled file under a Lake build directory, which is how the tallies in [replay.md](replay.md) were made.

## 1. Pin

| Item | Value |
| --- | --- |
| Repository | `openai/math`, public, Apache-2.0 |
| Commit | `d8a83e95f2784780115951f4e26343f0de305676`, committed 2026-12-14T23:46:08-08:00 (15 December, 07:46 UTC) |
| History | 19 commits. The first is dated 2026-10-06. |
| Toolchain | `leanprover/lean4:v4.34.1`, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612` |
| Tree audited | `lean/OAI/NumberTheory/Transcendence`: 11,725 Lean files, 2,418,707 lines |

All 27 files cited by this package were added in the single commit `2c4c41bc28c6b9ea621a8ca587988cfff55c269c` (12 December 2026, "Add December 12 mathematics manuscripts and Lean formalizations") and have not changed since. The 14 December update adds `Arith/Place/FixedEmbedding.lean` and modifies `IteratedPeriods/FrameComparison.lean` in that tree. Neither file appears in the audited velocity import cone. SHA-256 digests and Git blob IDs are in [oai-audit.txt](oai-audit.txt).

## 2. What the source states

The statements quoted in [proof.md](proof.md) §4, and the one lemma used in its §6, are checked verbatim by the script against these locations (paths relative to the tree):

| Declaration | Location |
| --- | --- |
| `structure PolylogVelocity` | `MixedTate/Dirichlet/Velocity.lean:82` |
| `def PolylogVelocityTheorem` | `MixedTate/Dirichlet/Velocity.lean:91` |
| `theorem PolylogVelocityTheorem.assemblyStep` | `MixedTate/Dirichlet/Velocity.lean:94` |
| `theorem hasSum_pathLi` | `MixedTate/Dirichlet/Li.lean:127` |
| `def pathLi` | `Curves/Integrals/LiStep.lean:33` |
| field `DirichletBounds.catalan` | `MixedTate/Dirichlet/ExamplesSpec.lean:26` |
| `theorem PolylogVelocityTheorem.assembled` | `Proofs/CommonPeriodFields.lean:403` |
| `theorem FieldDerivation.derivation_of_independent` | `Shared/FieldDerivation.lean:154` |

The last row is outside the velocity chain. It is the one OpenAI theorem behind the Lean check of Proposition B: for a field extension `E` of `K` in characteristic zero, a family `x` in `E` that is algebraically independent over `K`, and any values `v` in `E`, there is a `K`-derivation `D` of `E` with `D (x i) = v i`. Its file imports six Mathlib modules and no OpenAI module, and its header says that it adapts two passages of another file of the same repository.

**Identifiers of the statement.** The structure mentions `GalC`, `CDer`, `constField`, `F1`, `mzvField`, `qbar` and `pathLi`. In the 434 modules of the import cone of `Velocity.lean`, each of these names is declared exactly once as a bare name: `Groups.GalC` in `Groups/Affine/Defs.lean`, `CDer` and `CDer.constField` in `Shared/CDer.lean`, `MixedTate.F1` in `MixedTate/OneField.lean`, `MixedTate.mzvField` in `MixedTate/MZVField.lean`, `qbar` in `Basic.lean` and `Curves.pathLi` in `Curves/Integrals/LiStep.lean`. The only other hit is the lemma `Curves.OrdinaryPairs.pathLi`, a qualified name in a namespace the file does not open. `Velocity.lean` sits in the namespace `OAI.NumberTheory.Transcendence.MixedTate`, opens `Matrix Curves Groups MumfordTate Hoffman` and the scoped notation `ComplexConjugate`, and has no `variable`, `local` or `notation` command before the structure. This is the textual basis for the copy `PolylogVelocityStatement` of this package, whose constants the Lean compiler reports as the same seven. A textual scan is not a kernel check: see [replay.md](replay.md) §3.

The file header of `Velocity.lean` describes the construction: "For any integer k≥2, construct a family of derivations annihilating one-motive periods and all giving the same velocity on multiple zeta values, yet acting explicitly on all depth-one polylog values at roots of unity."

**OpenAI's own use of the theorem.** `MixedTate/Dirichlet/Proof.lean` proves `DirichletOverOne.assemblyStep (h : PolylogVelocityTheorem) : DirichletOverOne`. It combines the derivations `V σ` over all automorphisms `σ` with Dirichlet characters, obtains for each index a derivation `D` with `D (L(n,χ)) = 4 n L(n,χ)` that kills the other values, and concludes algebraic independence by a triangularity lemma. `MixedTate/Dirichlet/Examples.lean` then derives `DirichletBounds`, whose field `catalan` is a transcendence measure for $G$. The certificate of this package does not follow that route. It uses the identity automorphism and the two points $\pm i$ only, with no characters and no $L$-series. At $n=2$ OpenAI's factor $4n$ agrees with the value $D(G)=8G$ of Theorem A.

**OpenAI's own Catalan index.** The library names the constant. `MixedTate/Dirichlet/Index.lean` has a section headed "Catalan's constant", and the script checks these declarations verbatim as well:

| Declaration | Location |
| --- | --- |
| `def DLIndex.val`, the value `LSeries (fun m => i.χ m) i.n` | `MixedTate/Dirichlet/Index.lean:41` |
| `def DLIndex.four`, the nontrivial character modulo 4 | `MixedTate/Dirichlet/Index.lean:97` |
| `def DLIndex.catalan`, with the docstring "Index for Catalan's constant." | `MixedTate/Dirichlet/Index.lean:127` |
| `theorem DLIndex.catalan_hasSum` | `MixedTate/Dirichlet/Index.lean:132` |
| `theorem DLIndex.catalan_val_eq` | `MixedTate/Dirichlet/Index.lean:152` |
| `structure DirichletOver` | `MixedTate/Dirichlet/Over.lean:13` |
| `def DirichletOverOne` | `MixedTate/OverOne.lean:15` |
| `theorem DirichletOverOne.assemblyStep` | `MixedTate/Dirichlet/Proof.lean:231` |
| `theorem DirichletOverOne.assembled` | `Proofs/CommonPeriodFields.lean:413` |

`DLIndex.catalan` is the index with $n=2$, modulus $4$ and the character `four`. The theorem

```lean
theorem catalan_val_eq :
    catalan.1.val = ((∑' m : ℕ, (-1 : ℝ)^m / (2*m+1)^2 : ℝ) : ℂ)
```

identifies its value with the real series. `DirichletOver F` has the field `all : AlgebraicIndependent F DLIndex.val`, and `DirichletOverOne` is `DirichletOver F1`. So the closed declaration `DirichletOverOne.assembled`, which stands ten lines below the closed velocity theorem and takes it as its only input, contains the algebraic independence over `F1` of the values at all indices. The transcendence of $G$ is one projection and one rewriting away from it. The library does not take that step. The word "catalan" occurs on 12 lines of the tree, in three files, and [oai-audit.txt](oai-audit.txt) prints them all. None of them applies `Transcendental` or `Irrational` to the value. Its transcendence is stated only inside the field `DirichletBounds.catalan`, as the non-vanishing of every nonzero integer polynomial at the series. This package checks the step in Lean, with `DirichletOverOne` as a hypothesis: `transcendental_catalan_of_dirichletOverOne` in `lean/CatalanVelocityOAI/Dirichlet.lean` ([replay.md](replay.md) §3). It is a cross-check of the constant and of the statement. It is not part of the reduction.

## 3. Shape of the closed declaration

`PolylogVelocityTheorem.assembled` applies `assemblyStep` to six other `.assembled` declarations. Each proves a named proposition in the same way. Following these references through the tree:

| Target | `.assembled` declarations in its closure | Without inputs |
| --- | --- | --- |
| `PolylogVelocityTheorem` | 290 (target included), in 9 files | 79 |
| of these, below `MumfordTate.ArchTheorem` | 265 | 74 |
| `DirichletOverOne` | 291 | 79 |
| `DirichletBounds` | 343 | 90 |

So the velocity theorem rests on 289 further named propositions, and 265 of the 290 lie below one node, `MumfordTate.ArchTheorem`. Its statement (`MumfordTate/G/ArchTheorem.lean`) reads

```lean
class ArchTheorem : Prop where
  comparison {K : IntermediateField ℚ ℂ} (hk : K ≤ qbar)
    {n : Type} [DecidableEq n] [Fintype n]
    {X : RSys K HT n} (hx : ArchGeometric K X) :
    X.ArchComparison
```

where `ArchComparison` (`MumfordTate/G/ArchDefs.lean`) includes the field `generic : X.Generic`. The definitions in `Groups/RSys/Defs.lean` and `Groups/Affine/Defs.lean` read:

```lean
def jump (σ : GalC) : GL n ℂ :=
  X.P⁻¹ * twist σ X.P

def «group» : Subgroup (GL n ℂ) :=
  zSubgroupClosureOver ℚ (Set.range X.gen)

def torsor : Set (GL n ℂ) :=
  {q | X.P⁻¹ * q ∈ X.group}

def Generic : Prop :=
  zClosureOver K {X.P} = X.torsor

def DefinedOver (s : Set X) : Prop :=
  ∀ σ : GalC, Fixes σ K → MapsTo (twist σ) s s

def zClosureOver (s : Set X) : Set X :=
  zClosure (⋃ σ : GalC, ⋃ (_ : Fixes σ K), twist σ '' s)
```

Here `X.gen` lists the operators of the system and its jumps at the automorphisms fixing `K`. So the group is the smallest algebraic subgroup, stable under all automorphisms of $\mathbb C$, that contains the operators and the jumps, and `Generic` says that the conjugates of the period matrix over `K` are Zariski dense in the coset `X.P · X.group`. For the systems of `ArchTheorem` the operators are the Hodge torus of the Deligne splitting. Read at face value, `ArchTheorem` is a statement of period-conjecture type for all "Archimedean geometric" systems. [proof.md](proof.md) §5 works out what `Generic` says for the dilogarithm matrix at $i$. The definitions behind `ArchGeometric` (cells, frames, the Deligne splitting) and behind `zClosure` and `zSubgroupClosureOver` were not audited, so whether the Lean statement means what its names suggest is **not established here**. This matters for anyone who wants to interpret `PolylogVelocity`. It does not matter for the final statement of this package, which mentions Mathlib definitions only.

Import cones, from `import` lines:

| Module | Local modules | Lines |
| --- | --- | --- |
| `MixedTate.Dirichlet.Velocity` (statement) | 434 | 128,042 |
| `MixedTate.Dirichlet.Li` (`hasSum_pathLi`) | 86 | 24,786 |
| `MixedTate.Dirichlet.ExamplesSpec` | 2 | 187 |
| `Proofs.CommonPeriodFields` (closed velocity theorem) | 3,665 | 909,244 |
| `Proofs.JointPeriods` (closed `DirichletBounds`) | 4,806 | 1,161,903 |
| `Shared.FieldDerivation` (lemma for Proposition B) | 1 | 254 |
| `MixedTate.OverOne` (statement of `DirichletOverOne`) | 51 | 11,001 |

Besides these, the cones import Mathlib and Lean core only, and one local module outside the tree (`OAI.NumberTheory.Approximation.Weak`). The other third-party packages of OpenAI's manifest are not needed.

## 4. Keyword scans

Whole-word scans of all 11,725 files, raw text and again with comments and strings removed: `sorry`, `sorryAx`, `native_decide`, `implemented_by`, `unsafe`, `extern`, `ofReduceBool`, `reduceBool`, `trustCompiler`, `skipKernelTC`, `addDecl`, `run_cmd`, `run_elab`, `run_meta`, `csimp`, `unsafeCast`, `lcProof`, `bv_decide`: **0 hits each**. `axiom`: 13 raw hits in 9 files, all in comments, and 0 axiom declarations. `opaque`: 12 declarations in code, not inspected.

A clean scan is weak evidence. It cannot see an error in a definition, a statement that is vacuous, or elaborator code that the tree defines for itself (custom `elab` and `macro` declarations exist and were not audited). Only a kernel replay with an axiom report addresses the proofs, and only a human reading addresses the definitions.

## 5. Documentation coverage

- `lean/docs/382.md`, the release note of the family "Arithmetic tensor geometry, periods and transcendence", has no occurrence of "Catalan", "Dirichlet" or "velocity". Its scope paragraph ends: "The Comparator statements do not cover the papers’ general tensor bounds, adelic comparison of Hodge filtrations, monodromy theorem for period relations, or the Mumford–Tate conjecture for abelian varieties."
- `lean/formalization.yaml` has no entry for the Dirichlet chain. Its five "Dirichlet" hits belong to other families.
- `CONTENTS.md`, the catalogue of 380 result families, describes family 382 as proving Schanuel's conjecture over $\mathbb C$ and its $p$-adic analogue, the algebraic independence of $\pi,\zeta(3),\zeta(5),\dots$, Zagier's dimension formula, the Mumford–Tate conjecture for abelian varieties and 1-motives, and the conjectures of Leopoldt and Gross–Kuz'min. It does not mention Catalan's constant or Dirichlet $L$-values there. Its seven "Catalan" hits are the irrationality result of September (family 005) and the Catalan equation (family 385). Its "velocity" hits belong to probability and fluid mechanics.
- Of the 457 Comparator challenge configurations, none names `PolylogVelocity`, `DirichletBounds`, `DirichletOver`, `DLIndex` or `IntegerBound`. The only challenge about Catalan's constant is `Catalan.json`, the irrationality statement of September 2026.
- None of the twelve manuscripts dated 11 December 2026 contains the word "Catalan". The Lean docstrings cite "paper 2, thm:dirichlet" and "cor:algebraic". The scan did not find either label in the twelve `build/main.tex` files dated 11 December.
- The repository README says the artifacts were "produced by an unnamed internal OpenAI model", that the collection "includes results at different stages of verification", that "Some of the unformalized results could have issues", and that the manuscripts "are best understood as a form of raw research data".

**Reading.** The transcendence of $G$ is present in the release only as Lean source. There the Dirichlet index names the constant, and the closed theorem on Dirichlet $L$-values contains its transcendence without stating it (Section 2). It has no manuscript, no release note, no catalogue entry and no Comparator challenge. It was found for this package by searching the tree. Others had found the Dirichlet chain before this package did: Section 7. Of the 17 challenge configurations that point into the tree, five have `Proofs.CommonPeriodFields` in the import cone of their solution module (`Schanuel.json`, `SchanuelDiscrepancies.json`, `PadicSchanuel.json`, `FourExponentials.json` and `ComplexFourExponentials.json`, with the four solution modules `Schanuel`, `Schanuel.Discrepancy`, `PadicSchanuel.Theorem` and `Exponential.FourExponentials`), so that file has to compile for those challenges.

**Who uses the theorem.** The script traces the references in the other direction. Exactly five `.assembled` declarations have the velocity theorem in their closure: `DirichletOverOne`, `DirichletBounds`, `EDS.OverDirichlet`, `HurwitzValues` and `WithDirichlet`. All six are plain theorems without attributes. They are declared in `Proofs/CommonPeriodFields.lean` and `Proofs/JointPeriods.lean`, where every command is an import, `public section` or an indexed theorem. No other file under `lean/` names any of the six, and no file of the tree uses the bare word `assembled` in code. So a Comparator run on those five challenges compiles the file that closes the velocity theorem, but its statement comparison and axiom report cover the listed theorems only, and in the source text none of them refers to the velocity theorem or to anything built on it. This is a scan of source text and not a dependency report from the kernel.

## 6. Manuscripts

Two manuscripts of the family were read for this package by reader agents of the same session: *Algebraic independence of odd zeta values* in full and *Monodromy and algebraic relations among periods* in part. Findings, all **source statements** and none verified:

- The odd-zeta manuscript proves its theorems from one arithmetic input, the "period orbit bound" (Theorem 7.3 of the monodromy manuscript): for a compatibly presented system at a number-field point, polynomial relations over $\overline{\mathbb Q}$ among the periods are preserved by the identity component of the Zariski closure of the dyadic Galois image.
- Neither manuscript contains derivations of $\mathbb C$, velocities, complex conjugation of periods, polylogarithms at roots of unity, Dirichlet $L$-values or Catalan's constant. The Lean route to the velocity theorem (weight operators in the Betti frame, entrywise conjugation, genericity of period points) is not the manuscripts' route.

## 7. Reception and parallel work

Searched on 17 December 2026 by reader agents of this session: web searches, the public pages of the repositories below, and two arXiv papers, of which arXiv:2612.21001 was also read directly for this package. Everything in this section is a **source statement** taken from those readings, except where it cites the audit of this note. None of this code was fetched, compiled or reviewed for this package, and none of the papers was checked. Dates are those the sources show.

**Sources that state the transcendence of $G$, or more, without hypotheses of their own.**

| Source | Date (2026) | What it states about $G$ | Basis, as the source states it |
| --- | --- | --- | --- |
| `aravindkarthigeyan/catalan-transcendence` | four commits, 12 December | Lean theorem `CatalanProof.transcendental_catalan : Transcendental ℚ OAI.InternalCatalan.catalan`. The README says: "The final declaration has no parameters." | 705 OpenAI source files at `0a7d702ba75db81ba09de7600adeefcd637588c1` and seven general OpenAI results (`LoopD.DQual`, `Drive.Closure`, `CurveTopo`, `Curves.Perfect`, `FreeLine`, `ProGalois`, `CoverReady`). Not the Dirichlet chain |
| D. Goel, *Catalan's Constant and Its Cousins Are Transcendental*, v1.03, in the repository `david44hello/paper_catalans-constant-and-its-cousins-are-transcendental` | first version 12 December, this version 13 December | Theorem 1.1: $\pi$, the logarithms of the primes and all non-critical primitive Dirichlet $L$-values are algebraically independent over $\overline{\mathbb Q}$. Item (1) names $G$ | A companion preprint of the same author on the period conjecture for mixed Tate motives (Hexagon 2612.01575). The paper lists that preprint's inputs as unrefereed preprints, among them OpenAI's period orbit bound. No Lean code in this version |
| `0xOsprey/catalan-transcendence` (archived 13 December) and its successor `0xOsprey/catalan-gieseking-independence` | 13 and 14 December | Lean theorems: $\pi$, $\log 2$ and $G$ are algebraically independent over $\overline{\mathbb Q}$ | Other declarations of the same OpenAI commit (`LoopD.DQual.assembled` and others). A Galois-orbit route, not the Dirichlet chain |
| `Guilhermefds/gieseking-transcendence` (G. Ferreira da Silva) | five commits, 13 and 14 December | Lean corollaries, among them `Gieseking.Catalan_transcendental`. The README says: "Catalan's constant is OpenAI's case, not ours. Their library already names it (DLIndex.catalan, in MixedTate/Dirichlet/Index.lean)." | `DirichletOverOne.assembled`, over OpenAI's modules as released |
| Li Xiang, *Joint algebraic independence of Gamma values, prime logarithms, odd zeta and even beta values*, arXiv:2612.21001v1, with the repository `lixiang90/FourRows-Lean` at `1ceb706016af0a764a3441417a2f0d84ed5b5110` | 13 December (arXiv), 14 December (paper) | Theorem 1.1: a family made of $\pi$, the prime logarithms, $\zeta(3),\zeta(5),\dots$, $\beta(2)=G,\beta(4),\dots$ and explicit Gamma values is algebraically independent over $\overline{\mathbb Q}$ | Its Input 4.4 is "the `DirichletOver.all` projection of `DirichletOverOne.assembled`" of openai/math at `0a7d702ba75db81ba09de7600adeefcd637588c1`. The main theorem is formalized in Lean over that library |
| `Chemkoishi/even-beta-periods` (Han Yuxiang and Mao Zhimou) | 12 to 14 December | $\pi$, the odd zeta values and all even beta values are algebraically independent over $\overline{\mathbb Q}$, in Lean. The README says: "This includes Catalan's constant" | The README says that the general Dirichlet results "and the Catalan specialization come from OpenAI/math at the pinned revision" |
| `siqiliu-tsinghua/Li2Transcendental` | two commits, 16 December | Lean theorems: $\pi$ and $G$ are algebraically independent over $\overline{\mathbb Q}$, by two routes, and `catalan_transcendental` | `DirichletOverOne` of the same OpenAI commit, and a second route through paths from $-i$ to $i$. The README says these results "both predate this project" and credits Goel's Theorem 1.1 |

**Conditional versions.** `whyqqe/catalan-periods` (H. Wang, "Preprint v1", one commit, 13 December) proves `Transcendental ℚ catalan` and the algebraic independence of $G$ and $\pi$ in a Mathlib-only Lean file, each from two explicit hypotheses: a realization and the period orbit bound (Theorem 7.3 of OpenAI's monodromy manuscript). Its README says it "does not claim priority or independent review of the external results". The paper in `twinheterodox/dirichlet-series`, which Li Xiang cites as Hexagon 2612.01661v1, treats the even beta values and the odd zeta values by paths from $-1$ to $i$ under stated period and comparison hypotheses. Its README says: "No proof-assistant verification is claimed". `michielkosters/lean` (14 and 15 December, pinned at the commit of this package) derives Diophantine bounds for $G$ from OpenAI's results taken as explicit hypotheses, and notes that "transcendence of G and joint algebraic independence over F_1 ∋ π are already proved internally in openai/math".

**Builds and kernel checks these sources report.**

- *OpenAI's modules as released.* G. Ferreira da Silva reports a build of the 3,274 OpenAI modules that his corollaries need, on a machine with 256 GiB of memory: "Build completed successfully (8597 jobs)". He reports that `PPOmegaAction.lean` "reached 147.7 GiB of resident memory" and writes: "You need a Linux machine with more than 128 GiB of memory". C. Perassi (`carlok/openai-schanuel-build-check`, 13 December) reports a build of the 5,984 files that OpenAI's Schanuel module imports: "Deep/Absolute/PPOmegaAction alone took 6,116 s, with a peak of 177 GB. It is a 105-line file", and "You need about 200 GB of RAM for one module, and 30–50 GB for several others". He ran no independent kernel check. By the audit of this note, `Deep.Absolute.PPOmegaAction` has 105 lines, lies in the cone of `Proofs.CommonPeriodFields` and imports `Geo.Deligne.AlgHodge`. So it is one of the 128 modules that were never attempted here ([replay.md](replay.md) §4).
- *Modified modules.* Li Xiang's paper says that its build uses 4,054 upstream modules, 4,044 of them byte for byte: "Three unused declarations are omitted in two modules and proofs or comparisons in eight further modules are reorganized to reduce memory use." It adds that its reports "are distinct from a separate kernel replay or a verification of every argument in the cited manuscripts". The README of Li2Transcendental says that it applied the same source transformations to ten OpenAI files, that all 206 of its own modules were compiled from source, and that 467 axiom reports list only the three standard axioms. Its Lake configuration gives the compiler of the OpenAI library a memory cap of 14,500 MB. The Chemkoishi README says: "To fit local memory, 19 upstream files were processed in a separate build tree, including omission of five unused lemmas", and reports 405 declarations replayed in the kernel.
- *Others.* The README of the first 0xOsprey repository says that the build "requires ~16–32 GB RAM", and its successor reports 9,796 Lake jobs with exit code 0 and the three standard axioms. The README of `aravindkarthigeyan/catalan-transcendence` says: "Lean’s leanchecker also replayed the final module against its imports."
- *Comparator.* G. Ferreira da Silva started a Comparator run on his three theorems, one of them the Catalan corollary. It "had not finished after about 19 hours, when the machine was stopped". No page read reports a completed Comparator run on a statement about $G$.
- *A. Sutherland (MIT), as reported to the author.* P. Feng (arXiv:2612.21913v1, 14 December) describes reports by Sutherland dated 12 December on commit `0a7d702ba75d` of openai/math: "All nine Schanuel challenges passed their individual tests [81]. The full replay with lean4lean had finished successfully. The one with leanchecker was still running." The Guilhermefds README says of the same reports: "His build of 5,993 modules contains every OpenAI module used here, and he reports that a replay of all their declarations with lean4lean, a second implementation of Lean's kernel, passed." It adds that his checks concern OpenAI's Schanuel challenges and not the Dirichlet theorem. Sutherland's own pages could not be opened from this session, and the search snippets about them do not agree on whether the replays of the whole closure completed. The audit of Section 5 agrees with these reports in one respect: `Schanuel.json` is one of the five challenges whose solution cone, 5,984 local modules, contains `Proofs.CommonPeriodFields`. A replay of every declaration of that closure, if it ran as reported, covers `PolylogVelocityTheorem.assembled` and `DirichletOverOne.assembled`. This package did not confirm that and does not rely on it.

**Review update on Sutherland’s run.** [Sutherland’s report](https://math.mit.edu/~drew/schanuel/) identifies the earlier OpenAI revision `0a7d702ba75db81ba09de7600adeefcd637588c1`. Its [5,993-module list](https://math.mit.edu/~drew/schanuel/logs/modules.txt#L4828) includes `OAI.NumberTheory.Transcendence.Proofs.CommonPeriodFields`, and the [fresh lean4lean log](https://math.mit.edu/~drew/schanuel/logs/fresh-lean4lean.log#L170) records exit status zero for that combined target. Sutherland reports that the whole-closure `leanchecker --fresh` run exhausted memory. The named challenges include the algebraic independence of $e$ and $\pi$. They give no separate statement comparison or axiom report for the velocity declaration or this package’s `CatalanVelocity.catalan_transcendental`.

The 27 pinned files, including `MixedTate/Dirichlet/Velocity.lean` and `Proofs/CommonPeriodFields.lean`, have identical Git blob IDs at the two revisions. So do `lean/lean-toolchain` and `lean/lake-manifest.json`. A separate check traversed the `OAI` imports of `Proofs.CommonPeriodFields` at this pin. All 3,665 source paths in that traversal had matching blob IDs at the older revision, including all 434 in the `Velocity` import cone. To repeat the comparison, intersect the local paths from `oai_audit.import_cone` with the output of `git diff --no-renames --name-only 0a7d702ba75d d8a83e95f278 -- lean/OAI`. This compares sources only. The earlier run did not target the later pin or this package’s bridge files. The requirement to check those files at `d8a83e95f2784780115951f4e26343f0de305676` remains open.

No page read reports a build of the whole OpenAI library.

**Reception.** On 17 December 2026 the issue list of openai/math showed no open and no closed issue, and pull requests there are restricted to collaborators. In `history.md` at the pinned commit the entry for this family carries no correction. The only withdrawals the file records are of October 2026 and concern another family. The searches found no statement by a named mathematician that confirms or refutes the mathematics of the family or of a Catalan corollary, no report of an error in the Lean statements of the family, and no refereed paper. Two of the authors above say as much. The Guilhermefds README says of OpenAI's Dirichlet theorem: "no human-readable proof of it has been published, and, to our knowledge, no mathematician outside OpenAI has checked it." Perassi writes: "As of this writing we know of no published review by mathematicians." Feng's paper says that the repository "gives no record of peer review for these editions" and that "Lean checks cover specific formal statements". Press articles about the release, and the comments of mathematicians quoted in them, are known here from search snippets only: their hosts could not be reached from this session. **Expert reception is not known to this package.**

**What this means here.**

- This package is not the first to read the transcendence of $G$ out of the December release. The earliest sources above are dated 12 December, the day of the release commit, and this package is dated 16 December. No novelty is claimed for Theorem D of [proof.md](proof.md), and none for the reduction, which is elementary.
- The sources above do not confirm the hypothesis of Theorem D independently. Each rests on the same unreviewed OpenAI release, through its Lean library or through the period orbit bound. An outside build or kernel replay of the library is evidence of a different kind: it checks OpenAI's proof again, and it is not a second proof. The reports of such runs are recorded above as reports.
- They differ from this package in route. None of the pages read mentions a derivation with $D(G)=8G$, the velocity theorem, or an equivalence like Proposition B. Four of them name OpenAI's theorem on Dirichlet $L$-values as their input: Ferreira da Silva, Li Xiang, Li2Transcendental and, by its README, Chemkoishi. `DirichletOverOne.assembled` and `PolylogVelocityTheorem.assembled` are declared in the same file, and OpenAI derives the first from the second (Section 2). So a build of one of those sources, if it is as reported, compiles the closed velocity theorem too: as released in the first case, with modified modules in the others.
- For the first open obligation of this package, the reports say what a replay of the sources as released needs: a machine with more than 128 GiB of memory, because of the one module `Deep.Absolute.PPOmegaAction`. With ten upstream modules reorganized, the one configuration read caps the compiler at 14,500 MB, which is still more than this session's limit. Neither the reports nor the modifications were checked here.

## 8. Not done

- The author did not verify the sources of Section 7. The review update checked the linked Sutherland report, module list and log, and compared Git blob IDs. It did not rerun that build. Press coverage and expert commentary on the December release were not read: only search snippets were seen.
- No reading of the 289 supporting propositions beyond the statements quoted above.
- No audit of the tree's custom elaborators or of Mathlib.
- No Comparator run. See [replay.md](replay.md) for the builds that were run.

## 9. Related pointer, not analysed

The same release note states, and lists as a Comparator challenge (`ComparatorChallenges/CurvePeriodApproximation.lean`, theorem `irrationality_exponent`), that every irrational real number in the field generated over $\overline{\mathbb Q}$ by iterated integrals on smooth affine curves with algebraic endpoints has irrationality exponent two. If $G$ belongs to that field, this documented statement together with M0 would give $\mu(G)=2$, which is rung M1. Membership of $G$ was not checked here. It is a separate bounded question for a later session.

A second pointer for M1, also a source statement that was not checked: on 17 December 2026 the README of `slitsey/catalan-irrationality-measure` listed $\mu(G)\le 238.9791$ for its paper 7, below the bound 270 that the project ladder records as the best audited one.
