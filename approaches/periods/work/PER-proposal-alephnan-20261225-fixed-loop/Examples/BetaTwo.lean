import CatalanTranscendence
import Mathlib.NumberTheory.LSeries.Basic

/-! Catalan's constant as the value at 2 of the Dirichlet beta series. -/

namespace BetaTwo

open CatalanTranscendence

noncomputable def G : ℝ := ∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2

/-- The nonprincipal character modulo 4, extended by zero on even integers. -/
def chi4 (n : ℕ) : ℂ :=
  if n % 4 = 1 then 1 else if n % 4 = 3 then -1 else 0

private lemma chi4_odd (j : ℕ) : chi4 (2 * j + 1) = (-1 : ℂ) ^ j := by
  rw [neg_one_pow_eq_pow_mod_two]
  by_cases h : j % 2 = 0
  · simp [chi4, h, show (2 * j + 1) % 4 = 1 by omega]
  · simp [chi4, show j % 2 = 1 by omega, show (2 * j + 1) % 4 = 3 by omega]

/-- Split the convergent series into its zero even part and its alternating odd part. -/
theorem hasSum_two : LSeriesHasSum chi4 2 (G : ℂ) := by
  have he : HasSum (fun j : ℕ => LSeries.term chi4 2 (2 * j)) 0 := by
    refine hasSum_zero.congr_fun ?_
    intro j
    rw [LSeries.term_of_ne_zero' (by norm_num : (2 : ℂ) ≠ 0)]
    simp [chi4, show 2 * j % 4 ≠ 1 by omega, show 2 * j % 4 ≠ 3 by omega]
  have ho : HasSum (fun j : ℕ => LSeries.term chi4 2 (2 * j + 1)) (G : ℂ) := by
    refine (Complex.hasSum_ofReal.mpr catalan_hasSum).congr_fun ?_
    intro j
    rw [LSeries.term_of_ne_zero (by omega), chi4_odd, Complex.cpow_two]
    push_cast
    rfl
  simpa only [LSeriesHasSum, zero_add] using HasSum.even_add_odd (f := LSeries.term chi4 2) he ho

theorem L_two_eq : LSeries chi4 2 = (G : ℂ) :=
  hasSum_two.LSeries_eq

theorem L_two_transcendental_over_qbar_pi :
    Transcendental
      (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {(Real.pi : ℂ)}))
      (LSeries chi4 2) := by
  rw [L_two_eq]
  exact catalan_transcendental_over_qbar_pi

theorem L_two_transcendental : Transcendental ℚ (LSeries chi4 2) :=
  L_two_transcendental_over_qbar_pi.of_tower_top ℚ

end BetaTwo

#print axioms BetaTwo.hasSum_two
#print axioms BetaTwo.L_two_eq
#print axioms BetaTwo.L_two_transcendental_over_qbar_pi
#print axioms BetaTwo.L_two_transcendental
