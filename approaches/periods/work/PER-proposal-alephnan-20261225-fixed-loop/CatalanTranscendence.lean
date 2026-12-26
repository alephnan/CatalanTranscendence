import FixedLoop.Periods
import FixedLoop.Cyclotomic
import upstream.CatalanCurve
import OAI.NumberTheory.Transcendence.Proofs.CurvePeriodFoundations
import OAI.NumberTheory.Transcendence.Proofs.ZetaAndExponentials
import OAI.NumberTheory.Transcendence.Proofs.HoffmanBasis

/-!
# The real alternating odd-square series

Karthigeyan's two period blocks, constructed over the Gaussian rationals,
meet OpenAI's qualitative transfer theorem. The corrected coordinate
moves while the loop period stays fixed. The proof here uses neither a
velocity hypothesis nor the upstream final transcendence theorem.

The main theorem and all corollaries use only Mathlib notions in their
statements. In particular the infinite sum is the sum of a summable series.
-/

namespace CatalanTranscendence

open CatalanProof OAI.NumberTheory.Transcendence Curves

attribute [local instance] CurveTopo.assembled Curves.Perfect.assembled FreeLine.assembled
  ProGalois.assembled CoverReadyQual.assembled Drive.Closure.assembled

theorem catalan_hasSum :
    HasSum (fun j : ℕ => (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)
      (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) := by
  apply Summable.hasSum
  push_cast
  exact summable_G

/-- Keep the fixed loop in the coefficient ring. This already settles
transcendence over ℚ and needs no theorem about π's transcendence. -/
theorem catalan_transcendental_over_qbar_pi :
    Transcendental
      (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {(Real.pi : ℂ)}))
      ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ) := by
  obtain ⟨L⟩ := logVertex_exists
  obtain ⟨F⟩ := pathComparison_exists
  have h := FixedLoop.over_pi_of_comparison LoopD.DQual.assembled (assemble L F.toWordVertex)
  rw [G_eq_oai] at h
  exact h

/-- Catalan's constant is transcendental over the rationals. -/
theorem catalan_transcendental :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) := by
  apply (transcendental_algebraMap_iff (algebraMap ℝ ℂ).injective).mp
  exact catalan_transcendental_over_qbar_pi.of_tower_top ℚ

/-- No restriction on the degree, content or height of P. -/
theorem catalan_aeval_ne_zero (P : Polynomial ℤ) (hp : P ≠ 0) :
    Polynomial.aeval (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) P ≠ 0 := by
  intro he
  exact catalan_transcendental.restrictScalars (R := ℤ) Int.cast_injective ⟨P, hp, he⟩

theorem catalan_sub_rat_mul_pi_sq_transcendental (c : ℚ) :
    Transcendental ℚ
      ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) - c * Real.pi ^ 2) :=
  FixedLoop.shift catalan_transcendental_over_qbar_pi c

theorem catalan_sub_rat_mul_pi_sq_irrational (c : ℚ) :
    Irrational
      ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) - c * Real.pi ^ 2) :=
  (catalan_sub_rat_mul_pi_sq_transcendental c).irrational

/-- A different Galois element moves the loop itself. -/
theorem pi_transcendental : Transcendental ℚ Real.pi := by
  obtain ⟨L⟩ := logVertex_exists
  exact FixedLoop.pi_of_log LoopD.DQual.assembled L

theorem pi_catalan_algebraicIndependent :
    AlgebraicIndependent ℚ ![Real.pi, ∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2] :=
  FixedLoop.independent_real
    (FixedLoop.independent_complex pi_transcendental catalan_transcendental_over_qbar_pi)

theorem pi_catalan_algebraicIndependent_over_qbar :
    AlgebraicIndependent (algebraicClosure ℚ ℂ)
      ![(Real.pi : ℂ), ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ)] :=
  (FixedLoop.independent_complex pi_transcendental
    catalan_transcendental_over_qbar_pi).algebraicClosure

theorem one_pi_sq_catalan_linearIndependent :
    LinearIndependent ℚ
      ![(1 : ℝ), Real.pi ^ 2, ∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2] :=
  FixedLoop.independent_linear pi_catalan_algebraicIndependent

end CatalanTranscendence
