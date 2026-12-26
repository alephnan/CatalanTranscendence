import Mathlib.Analysis.PSeries
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-! A single approximation to Catalan's constant, using exact integer arithmetic. -/

namespace CatalanTranscendence

open Finset

private def den (j : ℕ) : ℕ := (2 * j + 1) ^ 2
private noncomputable def term (j : ℕ) : ℝ := 1 / (den j : ℝ)
private noncomputable def partialSum (k : ℕ) : ℝ := ∑ j ∈ range (2 * k), (-1 : ℝ) ^ j * term j
private def scale : ℕ := 100000000000

/-- Sum the floors of the scaled terms, separately for each parity. -/
private def floors (r : ℕ) : ℕ → ℕ :=
  Nat.rec (motive := fun _ => ℕ) 0 fun j z => z + scale / den (2 * j + r)

private theorem floors_succ (r k : ℕ) :
    floors r (k + 1) = floors r k + scale / den (2 * k + r) := rfl

private theorem rounding (j : ℕ) :
    (↑(scale / den j) : ℝ) ≤ scale * term j ∧
    (scale : ℝ) * term j ≤ ↑(scale / den j) + 1 := by
  have hd : 0 < den j := by unfold den; positivity
  have hd' : 0 < (den j : ℝ) := by exact_mod_cast hd
  rw [term, mul_one_div, le_div_iff₀ hd', div_le_iff₀ hd']
  constructor
  · exact_mod_cast Nat.div_mul_le_self scale (den j)
  · exact_mod_cast ((Nat.div_lt_iff_lt_mul hd).mp (Nat.lt_succ_self (scale / den j))).le

/-- Each pair loses at most one unit in either direction after scaling. -/
private theorem bounds (k : ℕ) :
    (floors 0 k : ℝ) - floors 1 k - k ≤ scale * partialSum k ∧
    (scale : ℝ) * partialSum k ≤ (floors 0 k : ℝ) - floors 1 k + k := by
  induction k with
  | zero => simp [partialSum, floors]
  | succ k ih =>
    have hp : partialSum (k+1) = partialSum k + term (2*k) - term (2*k+1) := by
      rw [partialSum, partialSum, show 2*(k+1) = 2*k+1+1 by omega,
        sum_range_succ, sum_range_succ, pow_succ (-1 : ℝ) (2*k),
        show (-1 : ℝ) ^ (2*k) = 1 by simp, one_mul, one_mul, neg_one_mul, sub_eq_add_neg]
    rw [hp, floors_succ, floors_succ, Nat.add_zero]
    simp only [Nat.cast_add, Nat.cast_succ]
    obtain ⟨l, u⟩ := rounding (2*k)
    obtain ⟨l', u'⟩ := rounding (2*k+1)
    constructor <;> linarith only [ih.1, ih.2, l, u, l', u']

private theorem bracket (k : ℕ) :
    partialSum k ≤ (∑' j : ℕ, (-1 : ℝ) ^ j * term j) ∧
    (∑' j : ℕ, (-1 : ℝ) ^ j * term j) ≤ partialSum k + term (2*k) := by
  have hs : Summable term := by
    have h : Summable (fun j : ℕ => 1 / (j : ℝ) ^ 2) :=
      Real.summable_one_div_nat_pow.mpr (by norm_num)
    unfold term den
    simpa only [Function.comp_def, Nat.cast_pow] using h.comp_injective
      (show Function.Injective (fun j : ℕ => 2 * j + 1) by intro i j h; dsimp at h; omega)
  have hm : Antitone term := by
    intro i j hij
    unfold term den
    apply one_div_le_one_div_of_le (by positivity)
    gcongr
  have ht := hs.tendsto_alternating_series_tsum
  refine ⟨hm.alternating_series_le_tendsto ht k, ?_⟩
  have hu := hm.tendsto_le_alternating_series ht k
  rw [sum_range_succ, show (-1 : ℝ) ^ (2*k) = 1 by simp, one_mul] at hu
  exact hu

set_option maxRecDepth 4096 in
private theorem even_value : floors 0 512 = 107471093967 := by decide +kernel

set_option maxRecDepth 4096 in
private theorem odd_value : floors 1 512 = 15874546470 := by decide +kernel

theorem catalan_109_119 :
    let G := (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)
    1 / 119 ^ 3 < 109 / 119 - G ∧ 109 / 119 - G < 2 / 119 ^ 3 := by
  have h := bounds 512
  rw [even_value, odd_value] at h
  norm_num [scale] at h
  obtain ⟨hl, hu⟩ := bracket 512
  rw [show term (2*512) = (1 : ℝ) / 4198401 by norm_num [term, den]] at hu
  simp only [term, den, Nat.cast_pow, mul_one_div] at hl hu
  dsimp only
  constructor <;> linarith only [h.1, h.2, hl, hu]

theorem catalan_109_119_scaled :
    let G := (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)
    1 < 119 ^ 3 * (109 / 119 - G) ∧ 119 ^ 3 * (109 / 119 - G) < 2 := by
  obtain ⟨hl, hu⟩ := catalan_109_119
  dsimp only
  constructor <;> linarith only [hl, hu]

#print axioms catalan_109_119
#print axioms catalan_109_119_scaled

end CatalanTranscendence
