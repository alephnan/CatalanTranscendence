import Examples.BetaTwo
import Mathlib.NumberTheory.DirichletCharacter.Basic
import Mathlib.NumberTheory.LegendreSymbol.ZModChar

/-! The primitive odd quadratic character of conductor four and its value at two. -/

namespace BetaTwo

/-- Mathlib's integer character χ₄, viewed in ℂ. -/
noncomputable def χ : DirichletCharacter ℂ 4 :=
  ZMod.χ₄.ringHomComp (Int.castRingHom ℂ)

theorem coefficients : (fun n : ℕ => χ n) = chi4 := by
  funext n
  change (Int.castRingHom ℂ) (ZMod.χ₄ n) = chi4 n
  rw [ZMod.χ₄_nat_eq_if_mod_four, chi4]
  split_ifs <;> first | omega | simp

theorem quadratic : χ.IsQuadratic :=
  ZMod.isQuadratic_χ₄.comp (Int.castRingHom ℂ)

theorem odd : χ.Odd := by
  change (Int.castRingHom ℂ) (ZMod.χ₄ (-1)) = -1
  rw [show ZMod.χ₄ (-1) = -1 by decide, map_neg, map_one]

theorem nonprincipal : χ ≠ 1 := by
  intro h
  apply odd.not_even
  rw [h]
  exact MulChar.one_apply isUnit_one.neg

/-- Every proper divisor of four divides two, where −1 and 1 coincide. -/
theorem primitive : χ.IsPrimitive := by
  by_contra hn
  have hd := χ.conductor_dvd_level
  have h₂ : χ.conductor ∣ 2 :=
    (show ∀ d ≤ 4, d ∣ 4 → d ≠ 4 → d ∣ 2 by decide)
      _ (Nat.le_of_dvd (by decide) hd) hd hn
  obtain ⟨h, ψ, e⟩ := χ.factorsThrough_conductor.mono χ h₂ (by decide : 2 ∣ 4)
  apply odd.not_even
  rw [e]
  change DirichletCharacter.changeLevel h ψ (-1) = 1
  simpa [show (-1 : ZMod 2) = 1 by decide] using
    DirichletCharacter.changeLevel_eq_cast_of_dvd' ψ h (a := -1) ⟨-1, 0, by norm_num⟩

theorem character_hasSum_two : LSeriesHasSum (χ ·) 2 (G : ℂ) := by
  rw [coefficients]
  exact hasSum_two

theorem character_L_two : LSeries (χ ·) 2 = (G : ℂ) :=
  character_hasSum_two.LSeries_eq

theorem character_transcendental_over_qbar_pi :
    Transcendental
      (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {(Real.pi : ℂ)}))
      (LSeries (χ ·) 2) := by
  rw [coefficients]
  exact L_two_transcendental_over_qbar_pi

theorem character_transcendental : Transcendental ℚ (LSeries (χ ·) 2) :=
  character_transcendental_over_qbar_pi.of_tower_top ℚ

end BetaTwo

#print axioms BetaTwo.coefficients
#print axioms BetaTwo.quadratic
#print axioms BetaTwo.odd
#print axioms BetaTwo.nonprincipal
#print axioms BetaTwo.primitive
#print axioms BetaTwo.character_hasSum_two
#print axioms BetaTwo.character_L_two
#print axioms BetaTwo.character_transcendental_over_qbar_pi
#print axioms BetaTwo.character_transcendental
