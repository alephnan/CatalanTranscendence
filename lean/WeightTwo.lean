import FixedLoop.Core
import WeightTwo.Derivation
import WeightTwo.Dilogarithm

/-!
# The two local weight-two identities

Use the coefficient-field theorem directly. A derivation constant on
ℚ̄(π) kills both i and the even part of the two series. Only the odd
part, ±iG, moves. This proof needs no arithmetic result about π.
-/

namespace CatalanTranscendence

open Complex WeightTwo
open scoped ComplexConjugate CatalanSeries

/-- A single rational derivation works at both points i and −i. -/
theorem weight_two_at_i :
    ∃ D : Derivation ℚ ℂ ℂ,
      D (Li₂(I)) = 4 * (Li₂(I) - conj (Li₂(I))) ∧
      D (Li₂(-I)) = 4 * (Li₂(-I) - conj (Li₂(-I))) := by
  obtain ⟨D, hG, hK⟩ := exists_derivation catalan_transcendental_over_qbar_pi (8 * (G : ℂ))
  have constant (z : ℂ) (hz : z ∈ FixedLoop.piField) : D z = 0 := hK ⟨z, hz⟩
  have hi : D I = 0 := constant I (IntermediateField.subset_adjoin ℚ _
    (Or.inl (mem_algebraicClosure_iff.mpr (isIntegral_I ℚ).isAlgebraic)))
  have hp : (Real.pi : ℂ) ∈ FixedLoop.piField :=
    IntermediateField.subset_adjoin ℚ _ (Or.inr rfl)
  have hu := constant (-((Real.pi : ℂ) ^ 2) / 48)
    (div_mem (neg_mem (pow_mem hp 2)) (by simp))
  refine ⟨D, ?_⟩
  rw [li2_I, li2_neg_I, map_add, map_sub, hu, D.leibniz, hi, hG]
  simp [smul_eq_mul, map_ofNat]
  constructor <;> ring

end CatalanTranscendence
