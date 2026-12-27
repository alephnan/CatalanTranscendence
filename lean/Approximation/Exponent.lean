import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.EReal.Operations
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Order.GaloisConnection.Basic

/-!
# Rational approximation from the error of a multiple

Let `error q` be the distance from `q * x` to the nearest integer. For `q > 0`,
the inequality `|q * x - m| < q ^ (-w)` is equivalent to
`|x - m / q| < q ^ (-(w + 1))`. The equality of suprema allows infinite exponents.
-/

namespace FixedLoop.Approximation

open Filter

/-- Passing from |q x − m| to |x − m/q| adds one to the supremum of exponents. -/
theorem exponent_eq_add_one {x : ℝ} (hx : Irrational x) {error : ℤ → ℝ}
    (least : ∀ q : ℤ, IsLeast (Set.range fun m : ℤ => |q * x - m|) (error q)) :
    (⨆ w : ℝ, ⨆ (_ : ∃ᶠ n : ℕ in atTop, ∃ m : ℤ,
        x ≠ m / n ∧ |x - m / n| < n ^ (-w)), (w : EReal)) =
      (⨆ w : ℝ, ⨆ (_ : {q : ℤ | 1 ≤ q ∧ error q < (q : ℝ) ^ (-w)}.Infinite), (w : EReal)) + 1 := by
  let S (w : ℝ) := {q : ℤ | 1 ≤ q ∧ error q < (q : ℝ) ^ (-w)}
  have scale (w : ℝ) :
      (∃ᶠ n : ℕ in atTop, ∃ m : ℤ, x ≠ m / n ∧ |x - m / n| < n ^ (-(w + 1))) ↔
        (S w).Infinite := by
    -- The integer denominators in S are positive. Indexing them by ℕ loses no solutions.
    have hs : S w ⊆ Set.range ((↑) : ℕ → ℤ) := fun q hq =>
      ⟨q.toNat, Int.toNat_of_nonneg (zero_le_one.trans hq.1)⟩
    rw [← Set.image_preimage_eq_of_subset hs,
      Set.infinite_image_iff (Nat.cast_injective (R := ℤ)).injOn]
    change _ ↔ {n : ℕ | (n : ℤ) ∈ S w}.Infinite
    rw [← Nat.frequently_atTop_iff_infinite]
    apply frequently_congr
    filter_upwards [Nat.eventually_pos] with n hn
    have hn' : 0 < (n : ℝ) := Nat.cast_pos.mpr hn
    have eq (m : ℤ) : |x - m / n| < n ^ (-(w + 1)) ↔
        |(n : ℝ) * x - m| < (n : ℝ) ^ (-w) := by
      rw [show x - m / n = ((n : ℝ) * x - m) / n by field_simp, abs_div, abs_of_pos hn',
        div_lt_iff₀ hn', ← Real.rpow_add_one hn'.ne', show -(w + 1) + 1 = -w by ring]
    have h1 : 1 ≤ (n : ℤ) := by omega
    have hmin := least n
    simp only [Int.cast_natCast] at hmin
    simp only [eq, S, Set.mem_ofPred_eq, h1, true_and, Int.cast_natCast]
    constructor
    · rintro ⟨m, -, hm⟩
      exact (hmin.2 (Set.mem_range_self m)).trans_lt hm
    · intro h
      obtain ⟨m, hm⟩ := hmin.1
      exact ⟨m, by simpa using hx.ne_rational m n, hm.trans_lt h⟩
  -- Translation by one preserves suprema in the extended reals.
  have gc : GaloisConnection (fun a : EReal => a + 1) (fun c => c - 1) :=
    fun _ _ => (EReal.le_sub_iff_add_le (Or.inl (EReal.coe_ne_bot 1))
      (Or.inl (EReal.coe_ne_top 1))).symm
  rw [← (Equiv.addRight (1 : ℝ)).iSup_comp, gc.l_iSup₂]
  simp only [Equiv.coe_addRight, scale, EReal.coe_add, EReal.coe_one, S]

end FixedLoop.Approximation
