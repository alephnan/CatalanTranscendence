/-
Cross-check: OpenAI's own Catalan field `DirichletBounds.catalan`.

`DirichletBounds` is the OpenAI proposition bundling quantitative transcendence bounds for
Dirichlet `L`-values, `ζ(3)` and Catalan's constant (file
`OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/ExamplesSpec.lean` of openai/math at commit
`d8a83e95f2784780115951f4e26343f0de305676`).  Its field `catalan` already contains the
non-vanishing of every nonzero integer polynomial at `G`.  This file imports the statement only.
-/
import OAI.NumberTheory.Transcendence.MixedTate.Dirichlet.ExamplesSpec
import CatalanVelocity.Dilogarithm
import Mathlib.RingTheory.Localization.Integral

namespace CatalanVelocity

open Complex
open OAI.NumberTheory.Transcendence.MixedTate

/-- OpenAI's complex series for Catalan's constant is the real constant `catalan`. -/
theorem oai_catalan_series_eq :
    (∑' m : ℕ, (-1 : ℂ) ^ m / (2 * m + 1) ^ 2) = (catalan : ℂ) := by
  unfold catalan
  rw [Complex.ofReal_tsum]
  refine tsum_congr (fun m => ?_)
  push_cast
  ring

/-- OpenAI's `DirichletBounds` implies that Catalan's constant is transcendental. -/
theorem transcendental_catalan_of_dirichletBounds (h : DirichletBounds) :
    Transcendental ℚ catalan := by
  obtain ⟨C, -, hC⟩ := h.catalan
  have hint : Transcendental ℤ (catalan : ℂ) := by
    rintro ⟨f, hf0, hf⟩
    have := (hC f hf0).1
    rw [oai_catalan_series_eq] at this
    exact this hf
  have hrat : Transcendental ℚ (algebraMap ℝ ℂ catalan) := fun halg =>
    hint ((IsFractionRing.isAlgebraic_iff ℤ ℚ ℂ).mpr halg)
  exact (transcendental_algebraMap_iff (algebraMap ℝ ℂ).injective).mp hrat

end CatalanVelocity
