/-
Comparator challenge statement for the Mathlib-only reduction (configuration `Reduction.json`,
solution module `CatalanVelocity.Main`).  The statements mention Mathlib definitions only.
Not run in the session that produced this package; see `replay.md`.
-/
import Mathlib.RingTheory.Derivation.Basic
import Mathlib.RingTheory.Algebraic.Basic
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Topology.Algebra.InfiniteSum.Basic

namespace CatalanVelocity

open Complex
open scoped ComplexConjugate Real

theorem transcendental_catalan_series_of_velocity
    (h : ∃ D : Derivation ℚ ℂ ℂ,
      D (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, I ^ k / (k : ℂ) ^ 2) - conj (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)) ∧
      D (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
              - conj (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2))) :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) := by
  sorry

theorem irrational_catalan_series_sub_of_velocity
    (h : ∃ D : Derivation ℚ ℂ ℂ,
      D (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, I ^ k / (k : ℂ) ^ 2) - conj (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)) ∧
      D (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
              - conj (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)))
    (c : ℚ) :
    Irrational ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) - c * π ^ 2) := by
  sorry

end CatalanVelocity
