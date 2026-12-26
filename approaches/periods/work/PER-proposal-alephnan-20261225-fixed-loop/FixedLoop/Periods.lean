import Catalan.Comparison
import FixedLoop.Transfer
import FixedLoop.Coefficients

/-!
# The cyclotomic kernel fixes the loop

Use Karthigeyan's period rows and odd Kummer displacement. Retain the
unchanged loop coordinate in the polynomial argument, so coefficients
may depend on τ. This file works before the comparison data are supplied.
-/

namespace FixedLoop

open CatalanProof CatalanProof.Slot Matrix OAI.NumberTheory.Transcendence

/-- Right multiplication fixes the loop column at every power. -/
private theorem fixed_loop (P : Matrix Slot Slot ℂ) (A : Matrix Slot Slot ℤ_[2])
    (bl : LogBlock (A - 1)) (e : ℤ_[2] →+* ℂ) (n : ℕ) :
    (P * e.mapMatrix (A ^ n)) loop loop = P loop loop := by
  induction n with
  | zero => simp
  | succ n ih =>
    let D := A - 1
    let E := e.mapMatrix D
    have hz (Q : Matrix Slot Slot ℂ) : (Q * E) loop loop = 0 := by
      simp [Matrix.mul_apply, E, D, RingHom.mapMatrix_apply, bl.fixedLoop]
    specialize hz (P * e.mapMatrix (A ^ n))
    unfold E D at hz
    rw [map_sub, map_one, mul_sub, mul_one, Matrix.sub_apply, sub_eq_zero] at hz
    rw [pow_succ, map_mul, ← mul_assoc, hz, ih]

private theorem corrected_orbit {P : Matrix Slot Slot ℂ} (rows : PeriodRows P)
    (A : Matrix Slot Slot ℤ_[2]) (bl : LogBlock (A - 1))
    (odd : ¬ (2 : ℤ_[2]) ∣ (A - 1) loop base) (e : ℤ_[2] →+* ℂ)
    (tr : ∀ n : ℕ, Relations P (P * e.mapMatrix (A ^ n))) :
    Transcendental piField (G : ℂ) := by
  let x : Slot × Slot → ℂ := fun i => P i.1 i.2
  let y : ℕ → Slot × Slot → ℂ := fun n i => (P * e.mapMatrix (A ^ n)) i.1 i.2
  let T : MvPolynomial (Slot × Slot) ℚ := MvPolynomial.X (loop, loop)
  let F := correctionPoly (loop, loop) (loop, base) (word, path)
  have ht : MvPolynomial.aeval x T = tau := by
    simpa [T, x] using rows.loop_value
  have hf : MvPolynomial.aeval x F = 4 * Complex.I * (G : ℂ) := by
    simp [F, correctionPoly, x, rows.loop_value, rows.log_value, rows.word_value,
      path_correction]
  obtain ⟨step, hstep, hmove⟩ := rows.moves e bl odd tr
  have hm (n : ℕ) : MvPolynomial.aeval (y n) F =
      2 * pathValue - tau * logPoint + (n : ℂ) * step := by
    simpa [F, correctionPoly, y] using hmove n
  have h := transcendental_of_fixed_coordinate T F x y
    (fun f h n => tr n f h)
    (fun n => by simpa [T, x, y] using fixed_loop P A bl e n)
    (by
      intro a b hab
      simp only [hm] at hab
      have he : (a : ℂ) = b := mul_right_cancel₀ hstep (add_left_cancel hab)
      exact_mod_cast he)
  rw [ht, hf] at h
  exact unscale h

/-- Apply qualitative transfer to the powers of the sign-changing
automorphism, without invoking the velocity hypothesis or a conclusion
about the arithmetic nature of π. -/
theorem over_pi_of_comparison {K : IntermediateField ℚ ℂ} [NumberField K]
    (d : LoopD.DQual) (F : ComparisonData K) :
    Transcendental piField (G : ℂ) := by
  obtain ⟨s, hs, hflip⟩ := exists_cyclotomic_sign
  have hk := (galRes_mem_GK K).mpr (F.overRoots s hs)
  let g : GK K := ⟨galRes s, hk⟩
  obtain ⟨bl, km⟩ := F.gm s hs hk
  obtain ⟨e⟩ := dyadic_embedding
  refine corrected_orbit F.rows (atTwo F.V g) bl
    (not_even_of_flip km (hflip halfLogRoot halfLogRoot_sq)) e ?_
  intro n f hf
  have ht := d.rat F.V F.ready F.continuous f hf dyadicPrime e (g ^ n)
  rw [map_pow, map_pow, Units.val_mul, Units.val_pow_eq_pow_val] at ht
  rw [map_pow]
  exact ht

end FixedLoop
