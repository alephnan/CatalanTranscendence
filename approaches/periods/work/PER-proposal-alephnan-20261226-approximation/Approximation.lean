import Membership
import OAI.NumberTheory.Transcendence.CurvePeriods.PolynomialApproximation
import OAI.NumberTheory.Transcendence.CurvePeriods.Approx.Results
import OAI.NumberTheory.Transcendence.CurvePeriods.Approx.Combine

/-!
# Quantitative consequences of the period proof

The same iterated integral puts the real series in the curve period field.
Apply the sharp approximation laws there. The final theorem uses the two
coordinates together. All the bounds are for fixed degree and arbitrary
positive error exponent. No effective height threshold is asserted.

The proofs for one polynomial variable and simultaneous approximation
adapt the wrappers in OpenAI's CurvePeriods/ApproximationAndSubspace.lean
at 0a7d702ba75db81ba09de7600adeefcd637588c1, under Apache-2.0
(OPENAI-LICENSE.txt). Here the period, transcendence and coefficient
height are explicit, and we use only the imported approximation laws.
-/

namespace CatalanTranscendence

open Filter Polynomial OAI.NumberTheory.Transcendence CurvePeriods

local notation "G" => (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ)

private theorem in_field : G ∈ PeriodReal := mem_periodReal.mpr catalan_mem_periodField

private theorem approximation_law : Approx.Headline G :=
  real_curve_period_approximation.headline G in_field catalan_transcendental

/-- The supremum is over strict approximations at arbitrarily large denominators. -/
theorem catalan_irrationality_exponent :
    (⨆ w : ℝ, ⨆ (_ : ∃ᶠ n : ℕ in atTop, ∃ m : ℤ,
      G ≠ m / n ∧ |G - m / n| < n ^ (-w)), (w : EReal)) = 2 :=
  approximation_law.irrExponent

/-- The same exponent for each rational translate by π². -/
theorem catalan_shift_irrationality_exponent (c : ℚ) :
    (⨆ w : ℝ, ⨆ (_ : ∃ᶠ n : ℕ in atTop, ∃ m : ℤ,
      G - c * Real.pi ^ 2 ≠ m / n ∧ |G - c * Real.pi ^ 2 - m / n| < n ^ (-w)), (w : EReal)) = 2 := by
  apply real_curve_period_approximation.irrational _ _ (catalan_sub_rat_mul_pi_sq_irrational c)
  have hc : (c : ℝ) ∈ PeriodReal := by simp
  exact PeriodReal.sub_mem in_field (PeriodReal.mul_mem hc
    (PeriodReal.pow_mem Approx.PiPeriod.assembled 2))

/-- An explicit statement of the lower bound, without any supremum. Set c = 0 for G. -/
theorem catalan_shift_rational_lower_bound (c : ℚ) (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ b : ℕ in atTop, ∀ a : ℤ, (b : ℝ) ^ (-(2 + ε)) < |G - c * Real.pi ^ 2 - a / b| := by
  have lower : ∀ᶠ b : ℕ in atTop, ∀ a : ℤ,
      (b : ℝ) ^ (-(2 + ε / 2)) ≤ |G - c * Real.pi ^ 2 - a / b| := by
    by_contra h
    have hgt : (2 : EReal) < ((2 + ε / 2 : ℝ) : EReal) :=
      EReal.coe_lt_coe (show (2 : ℝ) < 2 + ε / 2 from lt_add_of_pos_right _ (half_pos hε))
    apply hgt.not_ge
    rw [← catalan_shift_irrationality_exponent c]
    refine le_iSup₂_of_le (2 + ε / 2) ?_ le_rfl
    refine (not_eventually.mp h).mono ?_
    intro b hb
    obtain ⟨a, ha⟩ := not_forall.mp hb
    refine ⟨a, ?_, lt_of_not_ge ha⟩
    exact fun e => catalan_sub_rat_mul_pi_sq_irrational c ⟨(a : ℚ) / b, by simpa using e.symm⟩
  filter_upwards [lower, eventually_gt_atTop (1 : ℕ)] with b h hb
  intro a
  exact lt_of_lt_of_le (Real.rpow_lt_rpow_of_exponent_lt (Nat.one_lt_cast.mpr hb)
    (neg_lt_neg (add_lt_add_of_le_of_lt le_rfl (half_lt_self hε)))) (h a)

/-- The minimum polynomial value at G is H^(-d + o(1)) for each d ≥ 1. -/
theorem catalan_polynomial_approximation (d : ℕ) (hd : 1 ≤ d) (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ H : ℝ in atTop,
      (∀ P : ℤ[X], P ≠ 0 → P.natDegree ≤ d → (⨆ j, ‖P.coeff j‖) ≤ H →
        H ^ (-(d : ℝ) - ε) ≤ |aeval G P|) ∧
      ∃ P : ℤ[X], P ≠ 0 ∧ P.natDegree ≤ d ∧ (⨆ j, ‖P.coeff j‖) ≤ H ∧
        |aeval G P| ≤ H ^ (-(d : ℝ) + ε) := by
  have he (P : ℤ[X]) : ‖aeval (G : ℂ) P‖ = |aeval G P| := by
    have h : aeval (G : ℂ) P = (aeval G P : ℝ) :=
      aeval_algHom_apply (IsScalarTower.toAlgHom ℤ ℝ ℂ) G P
    rw [h, Complex.norm_real, Real.norm_eq_abs]
  filter_upwards [(approximation_law.poly d hd).minResult.asymptotic ε hε] with H bounds
  obtain ⟨lo, P, ⟨hP, hdeg⟩, hheight, hhi⟩ := bounds
  refine ⟨fun Q hQ hQd hQH => ?_, P, hP, hdeg, ?_, ?_⟩
  · rw [← he]
    exact lo Q ⟨hQ, hQd⟩ (by rwa [Polynomial.supNorm_eq_iSup])
  · rwa [← Polynomial.supNorm_eq_iSup]
  · rwa [← he]

/-- Simultaneous approximation of the first d powers, after multiplying by q. -/
theorem catalan_simultaneous_approximation (d : ℕ) (hd : 1 ≤ d) (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ H : ℝ in atTop,
      (∀ q : ℤ, 1 ≤ q → (q : ℝ) ≤ H → ∀ p : Fin d → ℤ,
        H ^ (-(1 / (d : ℝ)) - ε) ≤ ‖fun i : Fin d => (q : ℝ) * G ^ (i.val + 1) - p i‖) ∧
      ∃ (q : ℤ) (p : Fin d → ℤ), 1 ≤ q ∧ (q : ℝ) ≤ H ∧
        ‖fun i : Fin d => (q : ℝ) * G ^ (i.val + 1) - p i‖ ≤ H ^ (-(1 / (d : ℝ)) + ε) := by
  have h := approximation_law.simultaneous d hd
  filter_upwards [h.minResult.asymptotic ε hε] with H bounds
  obtain ⟨lo, q, hq, hqH, hhi⟩ := bounds
  refine ⟨fun r hr hrH p => ?_, ?_⟩
  · exact (lo r hr hrH).trans ((h.least r).2 (Set.mem_range_self p))
  · obtain ⟨p, hp⟩ := (h.least q).1
    exact ⟨q, p, hq, hqH, hp.le.trans hhi⟩

/-- In two variables the exponent is the number of monomials minus one. -/
theorem pi_catalan_polynomial_approximation (d : ℕ) (ε : ℝ) (hε : 0 < ε) :
    let w := (Nat.choose (2 + d) d : ℝ) - 1
    ∀ᶠ H : ℝ in atTop,
      (∀ P : MvPolynomial (Fin 2) ℤ, P ≠ 0 → P.totalDegree ≤ d →
        (⨆ j, ‖AddMonoidAlgebra.coeff P j‖) ≤ H →
        H ^ (-w - ε) ≤ |MvPolynomial.aeval ![Real.pi, G] P|) ∧
      ∃ P : MvPolynomial (Fin 2) ℤ, P ≠ 0 ∧ P.totalDegree ≤ d ∧
        (⨆ j, ‖AddMonoidAlgebra.coeff P j‖) ≤ H ∧
        |MvPolynomial.aeval ![Real.pi, G] P| ≤ H ^ (-w + ε) := by
  have law : Approx.PeriodMV :=
    Approx.PeriodMV.assemblyStep Approx.MVCore.assemblyStep Approx.PeriodLists.assembled
  have both : ∀ i, ![Real.pi, G] i ∈ PeriodReal := by
    intro i
    fin_cases i
    · exact Approx.PiPeriod.assembled
    · exact in_field
  have h := law.independent _ pi_catalan_algebraicIndependent both d
  rw [Fintype.card_fin] at h
  dsimp only
  filter_upwards [h.asymptotic ε hε] with H bounds
  obtain ⟨lo, P, ⟨hne, hdeg⟩, hheight, hhi⟩ := bounds
  exact ⟨fun Q hQ hQd hQH => lo Q ⟨hQ, hQd⟩ hQH, P, hne, hdeg, hheight, hhi⟩

end CatalanTranscendence
