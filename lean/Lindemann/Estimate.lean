import Mathlib.NumberTheory.Transcendental.Lindemann.AnalyticalPart
import Mathlib.Topology.Algebra.Order.Floor
import Mathlib.RingTheory.Algebraic.Basic

/-!
# The integer estimate in Lindemann's proof of transcendence of π

The nonzero exponents in the expansion of ∏ (1 + exp α) are roots of
a common integer polynomial. A simultaneous exponential approximation
at those roots will give a nonzero integer of absolute value less than one.
-/

namespace Lindemann

open Polynomial Complex Filter
open scoped Nat

variable {ι : Type} {s : Finset ι} {x : ι → ℂ}

/-- Take the product of the individual annihilating polynomials. -/
private theorem common_polynomial
    (hx : ∀ i ∈ s, IsAlgebraic ℤ (x i) ∧ x i ≠ 0) :
    ∃ f : ℤ[X], f.eval 0 ≠ 0 ∧ ∀ i ∈ s, x i ∈ f.aroots ℂ := by
  classical
  choose! q hq hroot using fun i hi => (hx i hi).1.exists_nonzero_coeff_and_aeval_eq_zero
    (mem_nonZeroDivisors_of_ne_zero (hx i hi).2)
  let f := ∏ i ∈ s, q i
  have hf : f.eval 0 ≠ 0 := by
    change evalRingHom 0 (∏ i ∈ s, q i) ≠ 0
    rw [map_prod]
    exact Finset.prod_ne_zero_iff.mpr fun i hi => by
      simpa only [coeff_zero_eq_eval_zero, coe_evalRingHom] using hq i hi
  refine ⟨f, hf, fun i hi => mem_aroots.mpr ⟨fun h => hf (h ▸ eval_zero), ?_⟩⟩
  unfold f
  rw [map_prod]
  exact Finset.prod_eq_zero hi (hroot i hi)

/-- Reduction modulo p leaves the nonzero term bᵈ n m. -/
private theorem large_prime {p : ℕ} (hp : p.Prime) {b n : ℤ} {m : ℕ}
    (hb : b ≠ 0) (hm : 0 < m) (hp₁ : b.natAbs < p) (hp₂ : m < p)
    (hn : ¬ (p : ℤ) ∣ n) (d : ℕ) (k : ℤ) :
    b ^ d * (n * m) + p * k ≠ 0 := by
  intro he
  have hdiv : (p : ℤ) ∣ b ^ d * (n * m) := ⟨-k, by rw [mul_neg, ← eq_neg_iff_add_eq_zero.mpr he]⟩
  have prime := Nat.prime_iff_prime_int.mp hp
  rcases prime.dvd_mul.mp hdiv with h | h
  · exact hp₁.not_ge (Nat.le_of_dvd (Int.natAbs_pos.mpr hb) (Int.natCast_dvd.mp
      (prime.dvd_of_dvd_pow h)))
  rcases prime.dvd_mul.mp h with h | h
  · exact hn h
  · exact hp₂.not_ge (Nat.le_of_dvd hm (by exact_mod_cast h))

/-- A positive integer cannot cancel a sum of exponentials whose nonzero
algebraic arguments have integral polynomial sums after clearing denominators. -/
theorem exp_sum_ne_neg_nat (hx : ∀ i ∈ s, IsAlgebraic ℤ (x i) ∧ x i ≠ 0)
    (den : ∃ b : ℤ, b ≠ 0 ∧ ∀ g : ℤ[X], ∃ k : ℤ,
      (b : ℂ) ^ g.natDegree * (∑ i ∈ s, aeval (x i) g) = k)
    {m : ℕ} (hm : 0 < m) :
    ∑ i ∈ s, exp (x i) ≠ -(m : ℂ) := by
  obtain ⟨b, hb, clear⟩ := den
  obtain ⟨f, hf, roots⟩ := common_polynomial hx
  obtain ⟨c, approx⟩ := LindemannWeierstrass.exp_polynomial_approx f hf
  let C := ‖(b : ℂ)‖ ^ f.natDegree * c
  obtain ⟨N, hN⟩ := eventually_atTop.mp
    ((FloorSemiring.tendsto_mul_pow_div_factorial_sub_atTop (s.card : ℝ) C 1).eventually_lt_const
      zero_lt_one)
  obtain ⟨p, high, hp⟩ := Nat.exists_infinite_primes (N + (f.eval 0).natAbs + b.natAbs + m + 1)
  obtain ⟨n, hn, g, hg, ha⟩ := approx p (by omega) hp
  obtain ⟨k, hk⟩ := clear g
  have hb1 : 1 ≤ ‖(b : ℂ)‖ := by rw [norm_intCast]; exact_mod_cast Int.one_le_abs hb
  -- The factorial eventually dominates the exponential cost of clearing denominators.
  have small :
      ‖(b : ℂ) ^ g.natDegree * (∑ i ∈ s, (n • exp (x i) - p • aeval (x i) g))‖ < 1 := by
    rw [Finset.mul_sum]
    apply lt_of_le_of_lt (norm_sum_le _ _)
    calc
      _ ≤ ∑ _ ∈ s, C ^ p / (p - 1)! := by
        refine Finset.sum_le_sum fun i hi => ?_
        rw [norm_mul, norm_pow]
        have h := ha (roots i hi)
        apply (mul_le_mul (pow_le_pow_right₀ hb1 (show g.natDegree ≤ p * f.natDegree by omega))
          h (norm_nonneg _) (by positivity)).trans_eq
        rw [← mul_div_assoc, mul_comm p, pow_mul, ← mul_pow]
      _ < 1 := by
        rw [Finset.sum_const, nsmul_eq_mul, ← mul_div_assoc]
        exact hN p (by omega)
  -- A vanishing sum would identify the small error with a nonzero integer.
  intro h
  have ne := large_prime hp hb hm (by omega) (by omega) hn g.natDegree k
  have big : 1 ≤ ‖((b ^ g.natDegree * (n * m) + p * k : ℤ) : ℂ)‖ := by
    rw [norm_intCast]
    exact_mod_cast Int.one_le_abs ne
  rw [Finset.sum_sub_distrib, ← Finset.smul_sum, ← Finset.smul_sum, h,
    zsmul_eq_mul, nsmul_eq_mul, mul_sub, mul_left_comm _ (p : ℂ), hk] at small
  rw [← norm_neg] at small
  push_cast at big
  exact big.not_gt (by convert! small using 2; ring)

end Lindemann
