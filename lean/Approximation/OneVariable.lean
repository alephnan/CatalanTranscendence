import Approximation.Laws
import Approximation.Membership
import FixedLoop.Core
import OAI.NumberTheory.Transcendence.CurvePeriods.Approx.Results

/-!
# Approximation of Catalan’s constant and its rational shifts

The same iterated integral puts the real series in the curve period field.
Apply the real list estimate before the separate argument for π.
The degree and positive error exponent are fixed. The bounds give no
effective height threshold.

The proofs for one polynomial variable and simultaneous approximation
adapt the wrappers in OpenAI's CurvePeriods/ApproximationAndSubspace.lean
at 0a7d702ba75db81ba09de7600adeefcd637588c1, under Apache-2.0
(OPENAI-LICENSE.txt). Here the period, transcendence and coefficient
height are explicit, and we use only the imported approximation laws.
-/

namespace CatalanTranscendence

open Filter Polynomial OAI.NumberTheory.Transcendence CurvePeriods
open FixedLoop.Approximation (periodLists)

open scoped CatalanSeries

theorem catalan_mem_periodReal : G ∈ PeriodReal := mem_periodReal.mpr catalan_mem_periodField

theorem pi_mem_periodReal : Real.pi ∈ PeriodReal := mem_periodReal.mpr Curves.pi_mem_periodField

/-- The exponent is two for every rational translate by π². -/
theorem catalan_shift_irrationality_exponent (c : ℚ) :
    (⨆ w : ℝ, ⨆ (_ : ∃ᶠ n : ℕ in atTop, ∃ m : ℤ,
      G - c * Real.pi ^ 2 ≠ m / n ∧ |G - c * Real.pi ^ 2 - m / n| < n ^ (-w)), (w : EReal)) = 2 := by
  refine periodLists.irrExp ?_ (catalan_sub_rat_mul_pi_sq_irrational c)
  have hc : (c : ℝ) ∈ PeriodReal := by simp
  exact PeriodReal.sub_mem catalan_mem_periodReal (PeriodReal.mul_mem hc
    (PeriodReal.pow_mem pi_mem_periodReal 2))

/-- The supremum is over strict approximations at arbitrarily large denominators. -/
theorem catalan_irrationality_exponent :
    (⨆ w : ℝ, ⨆ (_ : ∃ᶠ n : ℕ in atTop, ∃ m : ℤ,
      G ≠ m / n ∧ |G - m / n| < n ^ (-w)), (w : EReal)) = 2 := by
  simpa using catalan_shift_irrationality_exponent 0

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
  have h := periodLists.poly catalan_mem_periodReal catalan_transcendental hd
  filter_upwards [h.minResult.asymptotic ε hε] with H bounds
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
  let θ (i : Fin d) := G ^ (i.val + 1)
  -- Adjoining 1 to the list gives all powers from zero through d.
  have rank : Approx.rationalRank (fun i : Option (Fin d) => i.elim 1 θ) = d + 1 := by
    rw [Approx.rationalRank_independent, Fintype.card_option, Fintype.card_fin]
    refine (linearIndependent_equiv' (finSuccEquiv d) ?_).mp
      (Approx.powers_independent catalan_transcendental d)
    funext i
    cases i using Fin.cases <;> simp [Approx.powers, θ]
  have h := periodLists.simultaneous θ (fun _ => pow_mem catalan_mem_periodReal _) d hd rank
  filter_upwards [h.minResult.asymptotic ε hε] with H bounds
  obtain ⟨lo, q, hq, hqH, hhi⟩ := bounds
  refine ⟨fun r hr hrH p => ?_, ?_⟩
  · exact (lo r hr hrH).trans ((h.least r).2 (Set.mem_range_self p))
  · obtain ⟨p, hp⟩ := (h.least q).1
    exact ⟨q, p, hq, hqH, hp.le.trans hhi⟩

end CatalanTranscendence
