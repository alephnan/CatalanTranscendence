import FixedLoop.Periods
import FixedLoop.Readiness
import FixedLoop.Rigidity
import FixedLoop.Series
import Mathlib.NumberTheory.Real.Irrational
import upstream.CatalanCurve

/-!
# Transcendence of Catalan's constant

Karthigeyan's logarithm and path blocks realize the comparison data over ℚ(i).
OpenAI's curve results supply their readiness and the arithmetic input in
`FixedLoop.Rigidity` transfers polynomial relations. Keeping the loop fixed
gives the larger coefficient field before any result about π's arithmetic.
-/

namespace CatalanTranscendence

open scoped CatalanSeries FixedLoop.Readiness

/-- The moving coordinate is transcendental even with π and every algebraic
number available as coefficients. -/
theorem catalan_transcendental_over_qbar_pi :
    Transcendental
      (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {(Real.pi : ℂ)}))
      (G : ℂ) := by
  obtain ⟨L⟩ := CatalanProof.logVertex_exists
  obtain ⟨P⟩ := CatalanProof.pathComparison_exists
  rw [catalan_eq_real_denominators]
  exact FixedLoop.over_pi_of_comparison FixedLoop.qualitativeTransfer
    (CatalanProof.assemble L P.toWordVertex)

/-- Catalan's constant is transcendental over the rationals. -/
theorem catalan_transcendental : Transcendental ℚ G :=
  (transcendental_algebraMap_iff (algebraMap ℝ ℂ).injective).mp
    (catalan_transcendental_over_qbar_pi.of_tower_top ℚ)

/-- No restriction on the degree, content or height of P. -/
theorem catalan_aeval_ne_zero (P : Polynomial ℤ) (hp : P ≠ 0) :
    Polynomial.aeval G P ≠ 0 :=
  fun he => catalan_transcendental.restrictScalars (R := ℤ) Int.cast_injective ⟨P, hp, he⟩

theorem catalan_sub_rat_mul_pi_sq_transcendental (c : ℚ) :
    Transcendental ℚ (G - c * Real.pi ^ 2) :=
  FixedLoop.shift catalan_transcendental_over_qbar_pi c

theorem catalan_sub_rat_mul_pi_sq_irrational (c : ℚ) :
    Irrational (G - c * Real.pi ^ 2) :=
  (catalan_sub_rat_mul_pi_sq_transcendental c).irrational

end CatalanTranscendence
