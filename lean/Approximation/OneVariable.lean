import Approximation.Exponent
import Approximation.Laws
import Approximation.Membership
import FixedLoop.Core
import OAI.NumberTheory.Transcendence.CurvePeriods.Approx.Results

/-!
# Approximation of Catalan’s constant and its rational shifts

The period field contains the real series and all its rational shifts by π².
For the exponent, apply simultaneous approximation in dimension one.
For polynomial values, use the real list of powers directly.
The degree and positive error exponent are fixed. The bounds give no
effective height threshold.

The simultaneous approximation proof adapts the wrapper in OpenAI's
CurvePeriods/ApproximationAndSubspace.lean
at 0a7d702ba75db81ba09de7600adeefcd637588c1, under Apache-2.0
(OPENAI-LICENSE.txt). Here the period, transcendence and coefficient
height are explicit, and we use only the imported approximation laws.
-/

namespace CatalanTranscendence

open Filter Polynomial OAI.NumberTheory.Transcendence CurvePeriods
open FixedLoop.Approximation (exponent_eq_add_one periodLists)

open scoped CatalanSeries

theorem catalan_mem_periodReal : G ∈ PeriodReal := mem_periodReal.mpr catalan_mem_periodField

theorem pi_mem_periodReal : Real.pi ∈ PeriodReal := mem_periodReal.mpr Curves.pi_mem_periodField

/-- Simultaneous approximation of the positive powers of a transcendental real period. -/
private theorem powers_simultaneous {x : ℝ} (hx : x ∈ PeriodReal) (ht : Transcendental ℚ x)
    (d : ℕ) (hd : 1 ≤ d) :
    Approx.Simultaneous (fun i : Fin d => x ^ (i.val + 1)) (1 / (d : ℝ)) := by
  -- Adjoining 1 to the list gives all powers from zero through d.
  refine periodLists.simultaneous _ (fun _ => pow_mem hx _) d hd ?_
  rw [Approx.rationalRank_independent, Fintype.card_option, Fintype.card_fin]
  refine (linearIndependent_equiv' (finSuccEquiv d) ?_).mp (Approx.powers_independent ht d)
  funext i
  cases i using Fin.cases <;> simp [Approx.powers]

/-- The exponent is two for every rational translate by π². -/
theorem catalan_shift_irrationality_exponent (c : ℚ) :
    (⨆ w : ℝ, ⨆ (_ : ∃ᶠ n : ℕ in atTop, ∃ m : ℤ,
      G - c * Real.pi ^ 2 ≠ m / n ∧
      |G - c * Real.pi ^ 2 - m / n| < n ^ (-w)), (w : EReal)) = 2 := by
  let x := G - c * Real.pi ^ 2
  have hc : (c : ℝ) ∈ PeriodReal := by simp
  have hx : x ∈ PeriodReal := PeriodReal.sub_mem catalan_mem_periodReal (PeriodReal.mul_mem hc
    (PeriodReal.pow_mem pi_mem_periodReal 2))
  have h : Approx.Simultaneous (fun _ : Fin 1 => x) 1 := by
    simpa [x] using powers_simultaneous hx (catalan_sub_rat_mul_pi_sq_transcendental c) 1 le_rfl
  -- For one coordinate the sup norm is absolute value.
  have least (q : ℤ) : IsLeast (Set.range fun m : ℤ => |q * x - m|)
      (Approx.simError (fun _ : Fin 1 => x) q) := by
    have onto : Function.Surjective (fun m : ℤ => fun _ : Fin 1 => m) :=
      fun p => ⟨p 0, (eq_const_of_subsingleton p 0).symm⟩
    have hq := h.least q
    rw [← onto.range_comp] at hq
    simpa only [Function.comp_def, pi_norm_const, Real.norm_eq_abs] using hq
  have ordinary := h.minResult.ordinary zero_lt_one
  rw [Arith.ordinaryExponent] at ordinary
  rw [exponent_eq_add_one (catalan_sub_rat_mul_pi_sq_irrational c) least, ordinary]
  exact one_add_one_eq_two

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
    simpa using (catalan_sub_rat_mul_pi_sq_irrational c).ne_rational a b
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
  have nonzero (P : ℤ[X]) : aeval G P ≠ 0 ↔ P ≠ 0 :=
    ⟨fun h hP => h (by rw [hP, map_zero]), catalan_aeval_ne_zero P⟩
  have rank : (Approx.rationalRank (Approx.powers G d) : ℝ) - 1 = d := by
    rw [Approx.rationalRank_independent (Approx.powers_independent catalan_transcendental d),
      Fintype.card_fin, ← Nat.cast_one (R := ℝ), ← Nat.cast_sub (hd.trans (Nat.le_succ d)),
      Nat.succ_sub_one]
  simpa only [rank, nonzero, Polynomial.supNorm_eq_iSup, and_imp, and_assoc] using
    (periodLists.powers_result catalan_mem_periodReal d).asymptotic ε hε

/-- Simultaneous approximation of the first d powers, after multiplying by q. -/
theorem catalan_simultaneous_approximation (d : ℕ) (hd : 1 ≤ d) (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ H : ℝ in atTop,
      (∀ q : ℤ, 1 ≤ q → (q : ℝ) ≤ H → ∀ p : Fin d → ℤ,
        H ^ (-(1 / (d : ℝ)) - ε) ≤ ‖fun i : Fin d => (q : ℝ) * G ^ (i.val + 1) - p i‖) ∧
      ∃ (q : ℤ) (p : Fin d → ℤ), 1 ≤ q ∧ (q : ℝ) ≤ H ∧
        ‖fun i : Fin d => (q : ℝ) * G ^ (i.val + 1) - p i‖ ≤ H ^ (-(1 / (d : ℝ)) + ε) := by
  have h := powers_simultaneous catalan_mem_periodReal catalan_transcendental d hd
  filter_upwards [h.minResult.asymptotic ε hε] with H bounds
  obtain ⟨lo, q, hq, hqH, hhi⟩ := bounds
  refine ⟨fun r hr hrH p => ?_, ?_⟩
  · exact (lo r hr hrH).trans ((h.least r).2 (Set.mem_range_self p))
  · obtain ⟨p, hp⟩ := (h.least q).1
    exact ⟨q, p, hq, hqH, hp.le.trans hhi⟩

end CatalanTranscendence
