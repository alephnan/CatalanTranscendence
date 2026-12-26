import Mathlib.Analysis.PSeries

/-! # Convergence of the alternating odd-square series -/

-- The theorem types still contain the actual sum, including under casts to ℂ.
namespace CatalanSeries
scoped notation "G" => (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ)
end CatalanSeries

namespace CatalanTranscendence

open scoped CatalanSeries

/-- Convert the natural denominator to the one used in the integral identity. -/
theorem catalan_eq_real_denominators :
    G = ∑' j : ℕ, (-1 : ℝ) ^ j / (2 * (j : ℝ) + 1) ^ 2 := by
  simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_one]

/-- Absolute convergence follows by taking the odd terms of the p-series at 2. -/
theorem summable_odd_inv_sq :
    Summable (fun j : ℕ => 1 / ((2 * j + 1 : ℕ) : ℝ) ^ 2) :=
  (Real.summable_one_div_nat_pow.mpr one_lt_two).comp_injective
    (i := fun j : ℕ => 2 * j + 1) (by intro i j h; dsimp at h; omega)

/-- The real sum in the transcendence statements is the limit of its partial sums. -/
theorem catalan_hasSum :
    HasSum (fun j : ℕ => (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) G := by
  apply Summable.hasSum
  apply Summable.of_norm
  simpa [norm_div, norm_pow] using summable_odd_inv_sq

end CatalanTranscendence
