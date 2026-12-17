# Source audit: the velocity theorem in openai/math

This note records what was read in the public repository [openai/math](https://github.com/openai/math) and how to recompute it. It is a **reading audit**. Reading establishes what the source says. It does not establish that the source compiles or that its proofs are correct. Kernel evidence is kept apart in [replay.md](replay.md).

Recompute every count and hash below from a checkout at the pinned commit:

```sh
python -B -I approaches/periods/work/PER-proposal-alephnan-20261216-polylog-velocity/oai_audit.py /path/to/openai/math --check
```

The saved output is [oai-audit.txt](oai-audit.txt). The script uses the standard library and Git, and runs no Lean. With `--built DIR` it also counts the modules that have a compiled file under a Lake build directory, which is how the tallies in [replay.md](replay.md) were made.

## 1. Pin

| Item | Value |
| --- | --- |
| Repository | `openai/math`, public, Apache-2.0 |
| Commit | `d8a83e95f2784780115951f4e26343f0de305676`, committed 2026-12-14T23:46:08-08:00 |
| History | 19 commits. The first is dated 2026-10-06. |
| Toolchain | `leanprover/lean4:v4.34.1`, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612` |
| Tree audited | `lean/OAI/NumberTheory/Transcendence`: 11,725 Lean files, 2,418,707 lines |

All ten files cited by this package were added in the single commit `2c4c41bc28c6b9ea621a8ca587988cfff55c269c` (12 December 2026, "Add December 12 mathematics manuscripts and Lean formalizations") and have not changed since. That is the most recent OpenAI change bearing on transcendence. The later commit of 14 December changes two files of the tree, neither in the import cone of the velocity theorem. SHA-256 digests and Git blob IDs are in [oai-audit.txt](oai-audit.txt).

## 2. What the source states

The statements quoted in [proof.md](proof.md) §4 are checked verbatim by the script against these locations (paths relative to the tree):

| Declaration | Location |
| --- | --- |
| `structure PolylogVelocity` | `MixedTate/Dirichlet/Velocity.lean:82` |
| `def PolylogVelocityTheorem` | `MixedTate/Dirichlet/Velocity.lean:91` |
| `theorem PolylogVelocityTheorem.assemblyStep` | `MixedTate/Dirichlet/Velocity.lean:94` |
| `theorem hasSum_pathLi` | `MixedTate/Dirichlet/Li.lean:127` |
| `def pathLi` | `Curves/Integrals/LiStep.lean:33` |
| field `DirichletBounds.catalan` | `MixedTate/Dirichlet/ExamplesSpec.lean:26` |
| `theorem PolylogVelocityTheorem.assembled` | `Proofs/CommonPeriodFields.lean:403` |

**Identifiers of the statement.** The structure mentions `GalC`, `CDer`, `constField`, `F1`, `mzvField`, `qbar` and `pathLi`. In the 434 modules of the import cone of `Velocity.lean`, each of these names is declared exactly once as a bare name: `Groups.GalC` in `Groups/Affine/Defs.lean`, `CDer` and `CDer.constField` in `Shared/CDer.lean`, `MixedTate.F1` in `MixedTate/OneField.lean`, `MixedTate.mzvField` in `MixedTate/MZVField.lean`, `qbar` in `Basic.lean` and `Curves.pathLi` in `Curves/Integrals/LiStep.lean`. The only other hit is the lemma `Curves.OrdinaryPairs.pathLi`, a qualified name in a namespace the file does not open. `Velocity.lean` sits in the namespace `OAI.NumberTheory.Transcendence.MixedTate`, opens `Matrix Curves Groups MumfordTate Hoffman` and the scoped notation `ComplexConjugate`, and has no `variable`, `local` or `notation` command before the structure. This is the textual basis for the copy `PolylogVelocityStatement` of this package, whose constants the Lean compiler reports as the same seven. A textual scan is not a kernel check: see [replay.md](replay.md) §3.

The file header of `Velocity.lean` describes the construction: "For any integer k≥2, construct a family of derivations annihilating one-motive periods and all giving the same velocity on multiple zeta values, yet acting explicitly on all depth-one polylog values at roots of unity."

**OpenAI's own use of the theorem.** `MixedTate/Dirichlet/Proof.lean` proves `DirichletOverOne.assemblyStep (h : PolylogVelocityTheorem) : DirichletOverOne`. It combines the derivations `V σ` over all automorphisms `σ` with Dirichlet characters, obtains for each index a derivation `D` with `D (L(n,χ)) = 4 n L(n,χ)` that kills the other values, and concludes algebraic independence by a triangularity lemma. `MixedTate/Dirichlet/Examples.lean` then derives `DirichletBounds`, whose field `catalan` is a transcendence measure for $G$. The certificate of this package does not follow that route. It uses the identity automorphism and the two points $\pm i$ only, with no characters and no $L$-series. At $n=2$ OpenAI's factor $4n$ agrees with the value $D(G)=8G$ of Theorem A.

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

where `ArchComparison` includes the field `generic : X.Generic` and `Generic` is defined as `zClosureOver K {X.P} = X.torsor`: the period point of every "Archimedean geometric" system is Zariski dense over `K` in its torsor. Read at face value this is a statement of period-conjecture type for all such systems. The definitions behind `ArchGeometric`, `X.group` and `X.torsor` were not audited, so whether the Lean statement means what its names suggest is **not established here**. This matters for anyone who wants to interpret `PolylogVelocity`. It does not matter for the final statement of this package, which mentions Mathlib definitions only.

Import cones, from `import` lines:

| Module | Local modules | Lines |
| --- | --- | --- |
| `MixedTate.Dirichlet.Velocity` (statement) | 434 | 128,042 |
| `MixedTate.Dirichlet.Li` (`hasSum_pathLi`) | 86 | 24,786 |
| `MixedTate.Dirichlet.ExamplesSpec` | 2 | 187 |
| `Proofs.CommonPeriodFields` (closed velocity theorem) | 3,665 | 909,244 |
| `Proofs.JointPeriods` (closed `DirichletBounds`) | 4,806 | 1,161,903 |

Besides these, the cones import Mathlib and Lean core only, and one local module outside the tree (`OAI.NumberTheory.Approximation.Weak`). The other third-party packages of OpenAI's manifest are not needed.

## 4. Keyword scans

Whole-word scans of all 11,725 files, raw text and again with comments and strings removed: `sorry`, `sorryAx`, `native_decide`, `implemented_by`, `unsafe`, `extern`, `ofReduceBool`, `reduceBool`, `trustCompiler`, `skipKernelTC`, `addDecl`, `run_cmd`, `run_elab`, `run_meta`, `csimp`, `unsafeCast`, `lcProof`, `bv_decide`: **0 hits each**. `axiom`: 13 raw hits in 9 files, all in comments, and 0 axiom declarations. `opaque`: 12 declarations in code, not inspected.

A clean scan is weak evidence. It cannot see an error in a definition, a statement that is vacuous, or elaborator code that the tree defines for itself (custom `elab` and `macro` declarations exist and were not audited). Only a kernel replay with an axiom report addresses the proofs, and only a human reading addresses the definitions.

## 5. Documentation coverage

- `lean/docs/382.md`, the release note of the family "Arithmetic tensor geometry, periods and transcendence", has no occurrence of "Catalan", "Dirichlet" or "velocity". Its scope paragraph ends: "The Comparator statements do not cover the papers’ general tensor bounds, adelic comparison of Hodge filtrations, monodromy theorem for period relations, or the Mumford–Tate conjecture for abelian varieties."
- `lean/formalization.yaml` has no entry for the Dirichlet chain. Its five "Dirichlet" hits belong to other families.
- `CONTENTS.md`, the catalogue of 380 result families, describes family 382 as proving Schanuel's conjecture over $\mathbb C$ and its $p$-adic analogue, the algebraic independence of $\pi,\zeta(3),\zeta(5),\dots$, Zagier's dimension formula, the Mumford–Tate conjecture for abelian varieties and 1-motives, and the conjectures of Leopoldt and Gross–Kuz'min. It does not mention Catalan's constant or Dirichlet $L$-values there. Its seven "Catalan" hits are the irrationality result of September (family 005) and the Catalan equation (family 385). Its "velocity" hits belong to probability and fluid mechanics.
- Of the 457 Comparator challenge configurations, none names `PolylogVelocity`, `DirichletBounds`, `DirichletOver`, `DLIndex` or `IntegerBound`. The only challenge about Catalan's constant is `Catalan.json`, the irrationality statement of September 2026.
- None of the twelve manuscripts dated 11 December 2026 contains the word "Catalan". The Lean docstrings cite "paper 2, thm:dirichlet" and "cor:algebraic". No released LaTeX source contains these labels.
- The repository README says the artifacts were "produced by an unnamed internal OpenAI model", that the collection "includes results at different stages of verification", that "Some of the unformalized results could have issues", and that the manuscripts "are best understood as a form of raw research data".

**Reading.** The transcendence of $G$ is present in the release only as Lean source. It has no manuscript, no release note, no catalogue entry and no Comparator challenge. It was found for this package by searching the tree. Of the 17 challenge configurations that point into the tree, five (solution modules `Schanuel`, `Schanuel.Discrepancy`, `PadicSchanuel.Theorem` and `Exponential.FourExponentials`) import `Proofs.CommonPeriodFields`, so that file has to compile for those challenges. A reader agent's scan of `.assembled` references found no listed theorem that depends on the velocity theorem. That scan was not reproduced by the script.

## 6. Manuscripts

Two manuscripts of the family were read for this package by reader agents of the same session: *Algebraic independence of odd zeta values* in full and *Monodromy and algebraic relations among periods* in part. Findings, all **source statements** and none verified:

- The odd-zeta manuscript proves its theorems from one arithmetic input, the "period orbit bound" (Theorem 7.3 of the monodromy manuscript): for a compatibly presented system at a number-field point, polynomial relations over $\overline{\mathbb Q}$ among the periods are preserved by the identity component of the Zariski closure of the dyadic Galois image.
- Neither manuscript contains derivations of $\mathbb C$, velocities, complex conjugation of periods, polylogarithms at roots of unity, Dirichlet $L$-values or Catalan's constant. The Lean route to the velocity theorem (weight operators in the Betti frame, entrywise conjugation, genericity of period points) is not the manuscripts' route.

## 7. Not done

- No search for external reviews, errata or public discussion of the December release. A reader agent assigned to it did not run. **Reception is unknown to this package.**
- No reading of the 289 supporting propositions beyond the statements quoted above.
- No audit of the tree's custom elaborators or of Mathlib.
- No Comparator run. See [replay.md](replay.md) for the builds that were run.

## 8. Related pointer, not analysed

The same release note states, and lists as a Comparator challenge (`ComparatorChallenges/CurvePeriodApproximation.lean`, theorem `irrationality_exponent`), that every irrational real number in the field generated over $\overline{\mathbb Q}$ by iterated integrals on smooth affine curves with algebraic endpoints has irrationality exponent two. If $G$ belongs to that field, this documented statement together with M0 would give $\mu(G)=2$, which is rung M1. Membership of $G$ was not checked here. It is a separate bounded question for a later session.
