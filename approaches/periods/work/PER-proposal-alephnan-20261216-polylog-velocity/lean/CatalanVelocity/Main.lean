/-
Catalan's constant from a weight-two polylogarithm velocity.

Part 3 (Mathlib only): the reduction.

Hypothesis (`IsWeightTwoVelocityAtI D`): a `ℚ`-derivation `D` of `ℂ` with

  `D (Li₂(ξ)) = 4 (Li₂(ξ) - conj Li₂(ξ))`   for `ξ = i` and `ξ = -i`.

Conclusions: `D G = 8 G`, `D π = 0`, hence `G` is transcendental over `ℚ`, over `ℚ(π)` and over
the whole field of constants of `D`; every `G - c π²` with `c` rational is irrational; and
`1, π², G` are `ℚ`-linearly independent once `π²` is known to be irrational.

Nothing in this file constructs such a derivation.  Its existence is the content of the
OpenAI `PolylogVelocityTheorem` at weight two; see the bridge library `CatalanVelocityOAI`.
-/
import CatalanVelocity.Derivation
import CatalanVelocity.Dilogarithm
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.FieldTheory.IntermediateField.Adjoin.Defs
import Mathlib.Tactic

namespace CatalanVelocity

open Complex
open scoped ComplexConjugate Real

/-- The weight-two velocity equations at the two primitive fourth roots of unity. -/
structure IsWeightTwoVelocityAtI (D : Derivation ℚ ℂ ℂ) : Prop where
  at_I : D (li2 I) = 4 * (li2 I - conj (li2 I))
  at_neg_I : D (li2 (-I)) = 4 * (li2 (-I) - conj (li2 (-I)))

/-- The hypothesis of the reduction: some `ℚ`-derivation of `ℂ` satisfies the weight-two velocity
equations at `±i`. -/
def WeightTwoVelocity : Prop :=
  ∃ D : Derivation ℚ ℂ ℂ, IsWeightTwoVelocityAtI D

/-! ### Elementary constants -/

theorem derivation_ratCast (D : Derivation ℚ ℂ ℂ) (q : ℚ) : D (q : ℂ) = 0 := by
  have h := D.map_algebraMap q
  rwa [eq_ratCast] at h

theorem derivation_two (D : Derivation ℚ ℂ ℂ) : D (2 : ℂ) = 0 := by
  have h := derivation_ratCast D 2
  rwa [Rat.cast_ofNat] at h

/-- `i² = -1` forces `D i = 0`. -/
theorem derivation_I (D : Derivation ℚ ℂ ℂ) : D I = 0 := by
  have h : D (I * I) = 0 := by rw [I_mul_I, map_neg, D.map_one_eq_zero, neg_zero]
  rw [D.leibniz, smul_eq_mul, ← two_mul, ← mul_assoc] at h
  exact (mul_eq_zero.mp h).resolve_left (mul_ne_zero two_ne_zero I_ne_zero)

theorem derivation_two_mul_I (D : Derivation ℚ ℂ ℂ) : D (2 * I) = 0 := by
  rw [D.leibniz, derivation_I, derivation_two, smul_zero, smul_zero, add_zero]

namespace IsWeightTwoVelocityAtI

variable {D : Derivation ℚ ℂ ℂ} (h : IsWeightTwoVelocityAtI D)

include h

/-! ### The derivation at `G` and at `π` -/

theorem map_li2_sub : D (li2 I - li2 (-I)) = 16 * I * (catalan : ℂ) := by
  rw [map_sub, h.at_I, h.at_neg_I, conj_li2_I, conj_li2_neg_I]
  linear_combination (8 : ℂ) * li2_I_sub_li2_neg_I

/-- **Key computation.** The velocity acts on Catalan's constant by `D G = 8 G`. -/
theorem map_catalan : D (catalan : ℂ) = 8 * (catalan : ℂ) := by
  have h1 := h.map_li2_sub
  rw [li2_I_sub_li2_neg_I, D.leibniz, derivation_two_mul_I, smul_zero, add_zero, smul_eq_mul] at h1
  apply mul_left_cancel₀ (mul_ne_zero two_ne_zero I_ne_zero : (2 : ℂ) * I ≠ 0)
  rw [h1]
  ring

theorem map_catalan_ne_zero : D (catalan : ℂ) ≠ 0 := by
  rw [h.map_catalan]
  exact mul_ne_zero (by norm_num) (ofReal_ne_zero.mpr catalan_pos.ne')

theorem map_li2_add : D (li2 I + li2 (-I)) = 0 := by
  rw [map_add, h.at_I, h.at_neg_I, conj_li2_I, conj_li2_neg_I]
  ring

/-- The velocity kills `π²`, because `Li₂(i) + Li₂(-i) = -π²/24`. -/
theorem map_pi_sq : D ((π : ℂ) ^ 2) = 0 := by
  have h1 := h.map_li2_add
  have h2 : (π : ℂ) ^ 2 = ((-24 : ℚ) : ℂ) * (li2 I + li2 (-I)) := by
    rw [li2_I_add_li2_neg_I]
    push_cast
    ring
  rw [h2, D.leibniz, h1, derivation_ratCast, smul_zero, smul_zero, add_zero]

/-- The velocity kills `π`. -/
theorem map_pi : D (π : ℂ) = 0 := by
  have h2 := h.map_pi_sq
  rw [sq, D.leibniz, smul_eq_mul, ← two_mul, ← mul_assoc] at h2
  exact (mul_eq_zero.mp h2).resolve_left
    (mul_ne_zero two_ne_zero (ofReal_ne_zero.mpr Real.pi_ne_zero))

/-! ### Transcendence -/

/-- `G`, viewed in `ℂ`, is transcendental over `ℚ`. -/
theorem transcendental_catalan_complex : Transcendental ℚ (catalan : ℂ) :=
  transcendental_of_derivation_ne_zero D h.map_catalan_ne_zero

/-- **Catalan's constant is transcendental**, given the weight-two velocity equations. -/
theorem transcendental_catalan : Transcendental ℚ catalan := by
  have hc : Transcendental ℚ (algebraMap ℝ ℂ catalan) := h.transcendental_catalan_complex
  exact (transcendental_algebraMap_iff (algebraMap ℝ ℂ).injective).mp hc

/-- `G` is transcendental over the whole field of constants of the velocity. -/
theorem transcendental_catalan_over_constants : Transcendental (constants D) (catalan : ℂ) :=
  transcendental_over_constants D h.map_catalan_ne_zero

theorem pi_mem_constants : (π : ℂ) ∈ constants D :=
  h.map_pi

omit h in
theorem I_mem_constants (D : Derivation ℚ ℂ ℂ) : I ∈ constants D :=
  derivation_I D

/-- `G` is transcendental over the field `ℚ̄` of algebraic numbers. -/
theorem transcendental_catalan_over_algebraicClosure :
    Transcendental (algebraicClosure ℚ ℂ) (catalan : ℂ) :=
  transcendental_of_le_constants D (algebraicClosure_le_constants D) h.map_catalan_ne_zero

/-- `G` is transcendental over `ℚ̄(π)`, the field generated by `π` over the algebraic numbers. -/
theorem transcendental_catalan_over_algebraicClosure_adjoin_pi :
    Transcendental
      (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {(π : ℂ)})) (catalan : ℂ) := by
  refine transcendental_of_le_constants D (IntermediateField.adjoin_le_iff.mpr ?_)
    h.map_catalan_ne_zero
  intro x hx
  rcases hx with hx | hx
  · exact algebraicClosure_le_constants D hx
  · rw [Set.mem_singleton_iff] at hx
    rw [hx]
    exact h.map_pi

/-- `G` is transcendental over `ℚ(π, i)`; in particular over `ℚ(π)`. -/
theorem transcendental_catalan_over_adjoin_pi_I :
    Transcendental (IntermediateField.adjoin ℚ ({(π : ℂ), I} : Set ℂ)) (catalan : ℂ) := by
  refine transcendental_of_le_constants D (IntermediateField.adjoin_le_iff.mpr ?_)
    h.map_catalan_ne_zero
  intro x hx
  rcases hx with rfl | hx
  · exact h.map_pi
  · rw [Set.mem_singleton_iff] at hx
    rw [hx]
    exact derivation_I D

/-! ### Linear statements (rung M2 of the project ladder) -/

/-- For every rational `c`, the number `G - c π²` is irrational. -/
theorem irrational_catalan_sub (c : ℚ) : Irrational (catalan - c * π ^ 2) := by
  rintro ⟨r, hr⟩
  have hG : (catalan : ℂ) = (r : ℂ) + (c : ℂ) * (π : ℂ) ^ 2 := by
    have hreal : catalan = (r : ℝ) + (c : ℝ) * π ^ 2 := by linarith
    rw [hreal]
    push_cast
    ring
  have hD : D (catalan : ℂ) = 0 := by
    rw [hG, map_add, derivation_ratCast, D.leibniz, h.map_pi_sq, derivation_ratCast, smul_zero,
      smul_zero, add_zero, add_zero]
  exact h.map_catalan_ne_zero hD

/-- `1, π², G` are linearly independent over `ℚ`, given the classical irrationality of `π²`
(Legendre 1794; not in Mathlib at the pinned revision, hence an explicit hypothesis). -/
theorem linearIndependent_one_pi_sq_catalan (hπ : Irrational (π ^ 2)) :
    LinearIndependent ℚ ![(1 : ℝ), π ^ 2, catalan] := by
  rw [Fintype.linearIndependent_iff]
  intro g hg
  have hsum : (g 0 : ℝ) + (g 1 : ℝ) * π ^ 2 + (g 2 : ℝ) * catalan = 0 := by
    simpa [Fin.sum_univ_three, Rat.smul_def] using hg
  have h2 : g 2 = 0 := by
    by_contra hne
    have hne' : (g 2 : ℝ) ≠ 0 := Rat.cast_ne_zero.mpr hne
    refine h.irrational_catalan_sub (-(g 1) / g 2) ⟨-(g 0) / g 2, ?_⟩
    have hG : catalan = (-(g 0 : ℝ) - (g 1 : ℝ) * π ^ 2) / (g 2 : ℝ) := by
      rw [eq_div_iff hne']
      linarith
    rw [hG]
    push_cast
    field_simp
    ring
  rw [h2, Rat.cast_zero, zero_mul, add_zero] at hsum
  have h1 : g 1 = 0 := by
    by_contra hne
    have hne' : (g 1 : ℝ) ≠ 0 := Rat.cast_ne_zero.mpr hne
    refine hπ ⟨-(g 0) / g 1, ?_⟩
    have hP : π ^ 2 = -(g 0 : ℝ) / (g 1 : ℝ) := by
      rw [eq_div_iff hne']
      linarith
    rw [hP]
    push_cast
    ring
  rw [h1, Rat.cast_zero, zero_mul, add_zero] at hsum
  have h0 : g 0 = 0 := by exact_mod_cast hsum
  intro i
  fin_cases i
  · exact h0
  · exact h1
  · exact h2

end IsWeightTwoVelocityAtI

/-! ### Statements with the derivation quantified away -/

/-- **Main reduction.** A weight-two polylogarithm velocity at `±i` makes Catalan's constant
transcendental over `ℚ`. -/
theorem transcendental_catalan_of_weightTwoVelocity (h : WeightTwoVelocity) :
    Transcendental ℚ catalan := by
  obtain ⟨D, hD⟩ := h
  exact hD.transcendental_catalan

/-- The same statement with every definition unfolded: no name from this development occurs. -/
theorem transcendental_catalan_series_of_velocity
    (h : ∃ D : Derivation ℚ ℂ ℂ,
      D (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, I ^ k / (k : ℂ) ^ 2) - conj (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)) ∧
      D (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
              - conj (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2))) :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) := by
  obtain ⟨D, h1, h2⟩ := h
  exact transcendental_catalan_of_weightTwoVelocity ⟨D, ⟨h1, h2⟩⟩

/-- A weight-two velocity at `±i` rules out every rational linear relation
`G = r + c π²`. -/
theorem irrational_catalan_sub_of_weightTwoVelocity (h : WeightTwoVelocity) (c : ℚ) :
    Irrational (catalan - c * π ^ 2) := by
  obtain ⟨D, hD⟩ := h
  exact hD.irrational_catalan_sub c

/-- A weight-two velocity at `±i` gives rung M2 (`1, π², G` linearly independent over `ℚ`),
given the classical irrationality of `π²`. -/
theorem linearIndependent_one_pi_sq_catalan_of_weightTwoVelocity (h : WeightTwoVelocity)
    (hπ : Irrational (π ^ 2)) : LinearIndependent ℚ ![(1 : ℝ), π ^ 2, catalan] := by
  obtain ⟨D, hD⟩ := h
  exact hD.linearIndependent_one_pi_sq_catalan hπ

/-- The slope statement with every definition unfolded: under the same hypothesis, `G - c π²` is
irrational for every rational `c`. -/
theorem irrational_catalan_series_sub_of_velocity
    (h : ∃ D : Derivation ℚ ℂ ℂ,
      D (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, I ^ k / (k : ℂ) ^ 2) - conj (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)) ∧
      D (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
              - conj (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)))
    (c : ℚ) :
    Irrational ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) - c * π ^ 2) := by
  obtain ⟨D, h1, h2⟩ := h
  exact irrational_catalan_sub_of_weightTwoVelocity ⟨D, ⟨h1, h2⟩⟩ c

/-- A weight-two velocity at `±i` makes Catalan's constant transcendental over `ℚ̄(π)`, the field
generated over `ℚ` by all algebraic numbers and `π`. -/
theorem transcendental_catalan_over_qbar_pi_of_weightTwoVelocity (h : WeightTwoVelocity) :
    Transcendental
      (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {(π : ℂ)})) (catalan : ℂ) := by
  obtain ⟨D, hD⟩ := h
  exact hD.transcendental_catalan_over_algebraicClosure_adjoin_pi

/-! ### The remaining conclusions with every definition unfolded -/

/-- The two derivative values with every definition unfolded: a `ℚ`-derivation of `ℂ` that
satisfies the two velocity equations has `D G = 8 G` and `D π = 0`. -/
theorem derivation_catalan_series_and_pi_of_velocity (D : Derivation ℚ ℂ ℂ)
    (h1 : D (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)
        = 4 * ((∑' k : ℕ, I ^ k / (k : ℂ) ^ 2) - conj (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)))
    (h2 : D (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
        = 4 * ((∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
            - conj (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2))) :
    D ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ)
        = 8 * ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ) ∧
      D ((π : ℝ) : ℂ) = 0 :=
  have h : IsWeightTwoVelocityAtI D := ⟨h1, h2⟩
  ⟨h.map_catalan, h.map_pi⟩

/-- Transcendence over `ℚ̄(π)` with every definition unfolded. -/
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
  obtain ⟨D, h1, h2⟩ := h
  exact transcendental_catalan_over_qbar_pi_of_weightTwoVelocity ⟨D, ⟨h1, h2⟩⟩

/-- Linear independence of `1, π², G` over `ℚ` with every definition unfolded, given the
irrationality of `π²`. -/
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
  obtain ⟨D, h1, h2⟩ := h
  exact linearIndependent_one_pi_sq_catalan_of_weightTwoVelocity ⟨D, ⟨h1, h2⟩⟩ hπ

end CatalanVelocity
