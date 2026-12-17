/-
Comparator challenge statement for the Mathlib-only reduction (configuration `Reduction.json`,
solution module `CatalanVelocity.Main`): Theorem A of `proof.md` with every definition unfolded.
The statements mention Mathlib definitions only.
Not run in the session that produced this package; see `replay.md`.
-/
import Mathlib.RingTheory.Derivation.Basic
import Mathlib.RingTheory.Algebraic.Basic
import Mathlib.FieldTheory.AlgebraicClosure
import Mathlib.FieldTheory.IntermediateField.Adjoin.Defs
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Topology.Algebra.InfiniteSum.Basic

namespace CatalanVelocity

open Complex
open scoped ComplexConjugate Real

theorem derivation_catalan_series_and_pi_of_velocity (D : Derivation ℚ ℂ ℂ)
    (h1 : D (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)
        = 4 * ((∑' k : ℕ, I ^ k / (k : ℂ) ^ 2) - conj (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)))
    (h2 : D (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
        = 4 * ((∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
            - conj (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2))) :
    D ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ)
        = 8 * ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ) ∧
      D ((π : ℝ) : ℂ) = 0 := by
  sorry

theorem transcendental_catalan_series_of_velocity
    (h : ∃ D : Derivation ℚ ℂ ℂ,
      D (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, I ^ k / (k : ℂ) ^ 2) - conj (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)) ∧
      D (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
              - conj (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2))) :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) := by
  sorry

theorem transcendental_catalan_series_over_qbar_pi_of_velocity
    (h : ∃ D : Derivation ℚ ℂ ℂ,
      D (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, I ^ k / (k : ℂ) ^ 2) - conj (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)) ∧
      D (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
              - conj (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2))) :
    Transcendental
      (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {((π : ℝ) : ℂ)}))
      ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ) := by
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

theorem linearIndependent_one_pi_sq_catalan_series_of_velocity
    (h : ∃ D : Derivation ℚ ℂ ℂ,
      D (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, I ^ k / (k : ℂ) ^ 2) - conj (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)) ∧
      D (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
              - conj (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)))
    (hπ : Irrational (π ^ 2)) :
    LinearIndependent ℚ
      ![(1 : ℝ), π ^ 2, ∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2] := by
  sorry

end CatalanVelocity
