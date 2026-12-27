import FixedLoop.Series
import Mathlib.NumberTheory.ZetaValues

/-!
# The dilogarithm at i and −i

Even terms contribute −π²/48 and odd terms contribute ±iG. We use the
series starting at zero, where Lean's convention for division gives a zero term.
-/

namespace WeightTwo

open Complex Real
open scoped ComplexConjugate

-- Expand the series in theorem types for direct comparison with the specification.
scoped notation "Li₂(" z ")" => (∑' k : ℕ, (z : ℂ) ^ k / (k : ℂ) ^ 2)

/-- The alternating sum is twice the even part of ζ(2) minus the whole sum. -/
private theorem alternating :
    HasSum (fun k : ℕ => (-1 : ℝ) ^ k / (k : ℝ) ^ 2) (-(π ^ 2) / 12) := by
  have even : HasSum (fun k : ℕ => 1 / ((2 * k : ℕ) : ℝ) ^ 2) (π ^ 2 / 24) := by
    convert! hasSum_zeta_two.div_const 4 using 1
    · funext k; push_cast; ring
    · ring
  have odd := CatalanTranscendence.summable_odd_inv_sq.hasSum
  have total := (HasSum.even_add_odd (f := fun k : ℕ => 1 / (k : ℝ) ^ 2) even odd).unique
    hasSum_zeta_two
  have h := HasSum.even_add_odd (f := fun k : ℕ => (-1 : ℝ) ^ k / (k : ℝ) ^ 2)
    (even.congr_fun (fun k => by rw [Even.neg_one_pow (even_two_mul k)]))
    (odd.neg.congr_fun (fun k => by rw [Odd.neg_one_pow (odd_two_mul_add_one k), neg_div]))
  convert! h using 1
  linarith

open scoped CatalanSeries

theorem li2_I : Li₂(I) = -((π : ℂ) ^ 2) / 48 + I * (G : ℂ) := by
  have even := (Complex.hasSum_ofReal.mpr alternating).div_const 4
  have odd := (Complex.hasSum_ofReal.mpr CatalanTranscendence.catalan_hasSum).mul_left I
  have h := HasSum.even_add_odd (f := fun k : ℕ => I ^ k / (k : ℂ) ^ 2)
    (even.congr_fun (fun k => by rw [pow_mul, I_sq]; push_cast; ring))
    (odd.congr_fun (fun k => by rw [pow_succ, pow_mul, I_sq]; push_cast; ring))
  rw [h.tsum_eq]
  push_cast
  ring

theorem li2_neg_I : Li₂(-I) = -((π : ℂ) ^ 2) / 48 - I * (G : ℂ) := by
  simpa [Complex.conj_tsum, map_ofNat, sub_eq_add_neg] using congrArg conj li2_I

end WeightTwo
