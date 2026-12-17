/-
Proposition B of `proof.md`: the hypothesis of the reduction is equivalent to the transcendence of
Catalan's constant over `ℚ(π)`.

The direction from the velocity equations to transcendence is Theorem A (`CatalanVelocity.Main`).
The converse needs a derivation of `ℂ` with prescribed value at one transcendental element.  That
extension step is taken from openai/math at commit `d8a83e95f2784780115951f4e26343f0de305676`:
`FieldDerivation.derivation_of_independent` in
`OAI/NumberTheory/Transcendence/Shared/FieldDerivation.lean`, a file whose imports are Mathlib
modules only.  It is the only declaration of the OpenAI library used here.  It is unrelated to the
velocity theorem: it is the classical fact that derivations of fields of characteristic zero extend
(Lang, *Algebra*, VIII §5).
-/
import OAI.NumberTheory.Transcendence.Shared.FieldDerivation
import CatalanVelocity.Main

namespace CatalanVelocity

open Complex
open scoped ComplexConjugate Real

/-- If `G` is transcendental over `ℚ(π)`, some `ℚ`-derivation of `ℂ` satisfies the weight-two
velocity equations at `±i`. -/
theorem weightTwoVelocity_of_transcendental_over_adjoin_pi
    (h : Transcendental (IntermediateField.adjoin ℚ ({(π : ℂ)} : Set ℂ)) (catalan : ℂ)) :
    WeightTwoVelocity := by
  -- A derivation over `ℚ(π)` with `D G = 8 G`.
  have hind : AlgebraicIndependent (IntermediateField.adjoin ℚ ({(π : ℂ)} : Set ℂ))
      (fun _ : Unit => (catalan : ℂ)) :=
    algebraicIndependent_unique_type_iff.mpr h
  obtain ⟨D₀, hD₀⟩ := OAI.NumberTheory.Transcendence.FieldDerivation.derivation_of_independent
    hind (fun _ => 8 * (catalan : ℂ))
  have hπ₀ : D₀ (π : ℂ) = 0 := by
    have hmem : (π : ℂ) ∈ IntermediateField.adjoin ℚ ({(π : ℂ)} : Set ℂ) :=
      IntermediateField.subset_adjoin _ _ (Set.mem_singleton _)
    exact D₀.map_algebraMap ⟨(π : ℂ), hmem⟩
  -- Forget the linearity over `ℚ(π)`.
  let D : Derivation ℚ ℂ ℂ := D₀.restrictScalars ℚ
  have hG : D (catalan : ℂ) = 8 * (catalan : ℂ) := hD₀ ()
  have hπ : D (π : ℂ) = 0 := hπ₀
  have hπ2 : D ((π : ℂ) ^ 2) = 0 := by
    rw [sq, D.leibniz, hπ, smul_zero, add_zero]
  have hIG : D (I * (catalan : ℂ)) = 8 * I * (catalan : ℂ) := by
    rw [D.leibniz, derivation_I, hG, smul_zero, add_zero, smul_eq_mul]
    ring
  have hre : D (-((π : ℂ) ^ 2) / 48) = 0 := by
    have h48 : -((π : ℂ) ^ 2) / 48 = ((-1 / 48 : ℚ) : ℂ) * (π : ℂ) ^ 2 := by
      push_cast
      ring
    rw [h48, D.leibniz, hπ2, derivation_ratCast, smul_zero, smul_zero, add_zero]
  -- `Li₂(±i) = -π²/48 ± i G`, so `D (Li₂(±i)) = ±8 i G = 4 (Li₂(±i) - Li₂(∓i))`.
  refine ⟨D, ⟨?_, ?_⟩⟩
  · rw [conj_li2_I, li2_I, li2_neg_I, map_add, hre, hIG]
    ring
  · rw [conj_li2_neg_I, li2_I, li2_neg_I, map_sub, hre, hIG]
    ring

/-- **Proposition B.** The weight-two velocity hypothesis at `±i` holds if and only if Catalan's
constant is transcendental over `ℚ(π)`. -/
theorem weightTwoVelocity_iff_transcendental_over_adjoin_pi :
    WeightTwoVelocity ↔
      Transcendental (IntermediateField.adjoin ℚ ({(π : ℂ)} : Set ℂ)) (catalan : ℂ) := by
  constructor
  · rintro ⟨D, hD⟩
    refine transcendental_of_le_constants D (IntermediateField.adjoin_le_iff.mpr ?_)
      hD.map_catalan_ne_zero
    intro x hx
    rw [Set.mem_singleton_iff] at hx
    rw [hx]
    exact hD.map_pi
  · exact weightTwoVelocity_of_transcendental_over_adjoin_pi

/-- Proposition B with every definition unfolded: no name from this development or from the
OpenAI library occurs in the statement. -/
theorem velocity_iff_transcendental_catalan_series_over_adjoin_pi :
    (∃ D : Derivation ℚ ℂ ℂ,
      D (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, I ^ k / (k : ℂ) ^ 2) - conj (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)) ∧
      D (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
              - conj (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2))) ↔
      Transcendental (IntermediateField.adjoin ℚ ({((π : ℝ) : ℂ)} : Set ℂ))
        ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ) := by
  constructor
  · rintro ⟨D, h1, h2⟩
    exact weightTwoVelocity_iff_transcendental_over_adjoin_pi.mp ⟨D, ⟨h1, h2⟩⟩
  · intro h
    obtain ⟨D, hD⟩ := weightTwoVelocity_iff_transcendental_over_adjoin_pi.mpr h
    exact ⟨D, hD.at_I, hD.at_neg_I⟩

end CatalanVelocity
