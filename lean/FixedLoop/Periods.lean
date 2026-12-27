import FixedLoop.Dyadic
import FixedLoop.Transfer
import FixedLoop.Coefficients

/-!
# A moving period and a fixed loop

Use Karthigeyan's period rows and odd Kummer displacement. Retain the
unchanged loop coordinate in the polynomial argument, so coefficients
may depend on τ. The argument only needs the rows and one dyadic orbit.
-/

namespace FixedLoop

open CatalanProof CatalanProof.Slot Matrix OAI.NumberTheory.Transcendence

/-- At each power, the loop–loop entry stays fixed under right multiplication. -/
private theorem fixed_loop (P : Matrix Slot Slot ℂ) (A : Matrix Slot Slot ℤ_[2])
    (bl : LogBlock (A - 1)) (e : ℤ_[2] →+* ℂ) (n : ℕ) :
    (P * e.mapMatrix (A ^ n)) loop loop = P loop loop := by
  have h : (P * e.mapMatrix (A ^ n - 1 : Matrix Slot Slot ℤ_[2])) loop loop = 0 := by
    rw [← geom_sum_mul A n, map_mul, ← mul_assoc]
    simp [Matrix.mul_apply, RingHom.mapMatrix_apply, bl.fixedLoop]
  rwa [map_sub, map_one, mul_sub, mul_one, Matrix.sub_apply, sub_eq_zero] at h

/-- A single orbit suffices. The proof uses only the period rows, the
logarithm block and the preservation of rational relations at those points. -/
theorem over_pi_of_orbit {P : Matrix Slot Slot ℂ} (rows : PeriodRows P)
    (orbit : HasDyadicOrbit P) : Transcendental piField (G : ℂ) := by
  obtain ⟨A, e, bl, odd, tr⟩ := orbit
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

/-- The comparison construction supplies both the rows and the dyadic orbit. -/
theorem over_pi_of_comparison {K : IntermediateField ℚ ℂ} [NumberField K]
    (d : LoopD.DQual) (F : ComparisonData K) : Transcendental piField (G : ℂ) :=
  over_pi_of_orbit F.rows (.of_comparison d F)

end FixedLoop
