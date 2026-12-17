/-
Cross-check: OpenAI's own theorem on Dirichlet `L`-values, read at Catalan's constant.

`DirichletOverOne` is the OpenAI proposition that the values `DLIndex.val` of Dirichlet `L`-series
are algebraically independent over OpenAI's field `F1` (files
`OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Over.lean` and
`OAI/NumberTheory/Transcendence/MixedTate/OverOne.lean` of openai/math at commit
`d8a83e95f2784780115951f4e26343f0de305676`).  The same library defines the index
`DLIndex.catalan` and proves `DLIndex.catalan_val_eq`, which identifies the value at that index
with the real series.  This file imports the statements only and takes `DirichletOverOne` as a
hypothesis.  It is not used by the reduction of this package.
-/
import OAI.NumberTheory.Transcendence.MixedTate.OverOne
import CatalanVelocity.Dilogarithm
import Mathlib.RingTheory.Localization.Integral

namespace CatalanVelocity

open Complex
open OAI.NumberTheory.Transcendence.MixedTate

/-- The value at OpenAI's index for Catalan's constant is the real constant `catalan`. -/
theorem oai_catalan_index_val_eq : DLIndex.catalan.1.val = (catalan : ℂ) := by
  rw [DLIndex.catalan_val_eq]
  unfold catalan
  congr 1
  refine tsum_congr (fun m => ?_)
  push_cast
  ring

/-- OpenAI's `DirichletOverOne` implies that Catalan's constant is transcendental over `F1`. -/
theorem transcendental_catalan_over_F1_of_dirichletOverOne (h : DirichletOverOne) :
    Transcendental F1 (catalan : ℂ) := by
  have key := (DirichletOver.all h).transcendental DLIndex.catalan.1
  rwa [oai_catalan_index_val_eq] at key

/-- OpenAI's `DirichletOverOne` implies that Catalan's constant is transcendental. -/
theorem transcendental_catalan_of_dirichletOverOne (h : DirichletOverOne) :
    Transcendental ℚ catalan := by
  have hint : Transcendental ℤ (catalan : ℂ) :=
    (transcendental_catalan_over_F1_of_dirichletOverOne h).restrictScalars Int.cast_injective
  have hrat : Transcendental ℚ (algebraMap ℝ ℂ catalan) := fun halg =>
    hint ((IsFractionRing.isAlgebraic_iff ℤ ℚ ℂ).mpr halg)
  exact (transcendental_algebraMap_iff (algebraMap ℝ ℂ).injective).mp hrat

end CatalanVelocity
