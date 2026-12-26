import CatalanTranscendence
import CatalanVelocity.Dilogarithm
import OAI.NumberTheory.Transcendence.Shared.FieldDerivation

/-!
# The local weight-two hypothesis from PR 190

This corollary comes only after the proof of joint algebraic independence.
It concerns ±i at weight two. It does not assume or prove the general
polylogarithm velocity theorem.
-/

namespace CatalanTranscendence

open Complex CatalanVelocity OAI.NumberTheory.Transcendence.FieldDerivation
open scoped ComplexConjugate

/-- Prescribe Dπ = 0 and DG = 8G on the independent pair. The identities
for Li₂(±i) then give both velocity equations for the same derivation. -/
theorem weight_two_at_i :
    ∃ D : Derivation ℚ ℂ ℂ,
      D (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, I ^ k / (k : ℂ) ^ 2) - conj (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)) ∧
      D (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
              - conj (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)) := by
  have hx : AlgebraicIndependent ℚ ![(Real.pi : ℂ), (CatalanVelocity.catalan : ℂ)] :=
    FixedLoop.independent_complex pi_transcendental catalan_transcendental_over_qbar_pi
  obtain ⟨D, hD⟩ := derivation_of_independent hx ![0, 8 * (catalan : ℂ)]
  have hp : D (Real.pi : ℂ) = 0 := hD 0
  have hg : D (catalan : ℂ) = 8 * (catalan : ℂ) := hD 1
  have hi : D I = 0 := by
    apply deriv_zero_of_isAlgebraic D
    apply IsAlgebraic.of_pow (n := 2) (by decide)
    rw [I_sq]
    exact isAlgebraic_one.neg
  have hu : D (-((Real.pi : ℂ) ^ 2) / 48) = 0 := by
    have he : -((Real.pi : ℂ) ^ 2) / 48 =
        algebraMap ℚ ℂ (-1 / 48) * ((Real.pi : ℂ) * Real.pi) := by
      simp only [map_div₀, map_neg, map_one, map_ofNat]
      ring
    rw [he, D.leibniz, D.map_algebraMap, D.leibniz, hp]
    simp
  have hv : D (I * (catalan : ℂ)) = I * (8 * (catalan : ℂ)) := by
    rw [D.leibniz, hg, hi, smul_zero, add_zero, smul_eq_mul]
  refine ⟨D, ?_⟩
  change D (li2 I) = 4 * (li2 I - conj (li2 I)) ∧
    D (li2 (-I)) = 4 * (li2 (-I) - conj (li2 (-I)))
  rw [conj_li2_I, conj_li2_neg_I, li2_I, li2_neg_I, map_add, map_sub, hu, hv]
  constructor <;> ring

end CatalanTranscendence
