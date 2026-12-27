import CatalanTranscendence
import WeightTwo
import CatalanVelocity.Main

/-!
# Applying the original reduction from PR 190

The proof of `weight_two_at_i` uses the fixed-coordinate theorem.
Here we check compatibility with the five statements of Theorem A in PR 190.
-/

namespace Check190

open CatalanVelocity
open CatalanTranscendence (weight_two_at_i)

theorem velocity : WeightTwoVelocity := by
  obtain ⟨D, h₁, h₂⟩ := weight_two_at_i
  exact ⟨D, ⟨h₁, h₂⟩⟩

theorem derivative_data :
    ∃ D : Derivation ℚ ℂ ℂ, IsWeightTwoVelocityAtI D ∧
      D (catalan : ℂ) = 8 * (catalan : ℂ) ∧ D (Real.pi : ℂ) = 0 ∧
      algebraicClosure ℚ ℂ ≤ constants D ∧ Transcendental (constants D) (catalan : ℂ) := by
  obtain ⟨D, h⟩ := velocity
  obtain ⟨hG, hπ⟩ := derivation_catalan_series_and_pi_of_velocity D h.at_I h.at_neg_I
  exact ⟨D, h, hG, hπ, algebraicClosure_le_constants D,
    h.transcendental_catalan_over_constants⟩

theorem real_series :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) :=
  transcendental_catalan_series_of_velocity weight_two_at_i

theorem over_qbar_pi :
    Transcendental
      (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {(Real.pi : ℂ)}))
      (catalan : ℂ) :=
  transcendental_catalan_series_over_qbar_pi_of_velocity weight_two_at_i

theorem shifts (c : ℚ) : Irrational (catalan - c * Real.pi ^ 2) :=
  irrational_catalan_series_sub_of_velocity weight_two_at_i c

theorem independence : LinearIndependent ℚ ![(1 : ℝ), Real.pi ^ 2, catalan] :=
  linearIndependent_one_pi_sq_catalan_series_of_velocity weight_two_at_i
    (CatalanTranscendence.pi_transcendental.pow (n := 2) (by decide)).irrational

end Check190

#print axioms Check190.velocity
#print axioms Check190.derivative_data
#print axioms Check190.real_series
#print axioms Check190.over_qbar_pi
#print axioms Check190.shifts
#print axioms Check190.independence
