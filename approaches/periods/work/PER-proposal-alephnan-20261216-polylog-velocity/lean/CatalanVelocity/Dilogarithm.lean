/-
Catalan's constant from a weight-two polylogarithm velocity.

Part 2 (Mathlib only): the dilogarithm series at `±i`.

  `Li₂(i) - Li₂(-i) = 2 i G`,   `Li₂(i) + Li₂(-i) = -π²/24`,   `conj Li₂(ξ) = Li₂(conj ξ)`,

and the enclosure `8/9 ≤ G ≤ 209/225`, which shows in particular `G ≠ 0`.
-/
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.PSeries
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.NumberTheory.ZetaValues
import Mathlib.Topology.Algebra.InfiniteSum.NatInt

namespace CatalanVelocity

open Complex Filter Finset
open scoped ComplexConjugate Real Topology

/-- Catalan's constant `G = ∑_{j ≥ 0} (-1)^j / (2j+1)^2`, written exactly as in the statement of
OpenAI's `Catalan` Comparator challenge (irrationality, September 2026). -/
noncomputable def catalan : ℝ := ∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2

/-- The dilogarithm series `Li₂(ξ) = ∑_{k ≥ 1} ξ^k / k^2`.  The `k = 0` term is `1 / 0 = 0` in
Lean, so the sum over all of `ℕ` is the sum over `k ≥ 1`. -/
noncomputable def li2 (ξ : ℂ) : ℂ := ∑' k : ℕ, ξ ^ k / (k : ℂ) ^ 2

/-! ### Convergence -/

theorem summable_catalan_term :
    Summable (fun j : ℕ => (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) := by
  have hg : Summable (fun j : ℕ => 1 / ((j + 1 : ℕ) : ℝ) ^ 2) :=
    (summable_nat_add_iff 1).mpr (Real.summable_one_div_nat_pow.mpr one_lt_two)
  refine Summable.of_norm_bounded hg (fun j => ?_)
  have hnorm : ‖(-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2‖ = 1 / ((2 * j + 1 : ℕ) : ℝ) ^ 2 := by
    rw [norm_div, norm_pow, norm_neg, norm_one, one_pow, norm_pow, Real.norm_natCast]
  rw [hnorm]
  apply one_div_le_one_div_of_le (by positivity)
  apply pow_le_pow_left₀ (by positivity)
  exact_mod_cast (by omega : j + 1 ≤ 2 * j + 1)

theorem hasSum_catalan :
    HasSum (fun j : ℕ => (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) catalan :=
  summable_catalan_term.hasSum

theorem summable_li2_term {ξ : ℂ} (hξ : ‖ξ‖ ≤ 1) :
    Summable (fun k : ℕ => ξ ^ k / (k : ℂ) ^ 2) := by
  refine Summable.of_norm_bounded (Real.summable_one_div_nat_pow.mpr one_lt_two) (fun k => ?_)
  rw [norm_div, norm_pow, norm_pow, Complex.norm_natCast]
  gcongr
  exact pow_le_one₀ (norm_nonneg ξ) hξ

theorem hasSum_li2 {ξ : ℂ} (hξ : ‖ξ‖ ≤ 1) :
    HasSum (fun k : ℕ => ξ ^ k / (k : ℂ) ^ 2) (li2 ξ) :=
  (summable_li2_term hξ).hasSum

/-! ### Complex conjugation -/

theorem conj_li2 (ξ : ℂ) : conj (li2 ξ) = li2 (conj ξ) := by
  unfold li2
  rw [Complex.conj_tsum]
  refine tsum_congr (fun k => ?_)
  rw [map_div₀, map_pow, map_pow, Complex.conj_natCast]

theorem conj_li2_I : conj (li2 I) = li2 (-I) := by
  rw [conj_li2, conj_I]

theorem conj_li2_neg_I : conj (li2 (-I)) = li2 I := by
  rw [conj_li2, map_neg, conj_I, neg_neg]

/-! ### The odd part: `Li₂(i) - Li₂(-i) = 2 i G` -/

private theorem norm_I_le_one : ‖(I : ℂ)‖ ≤ 1 := by simp

private theorem norm_neg_I_le_one : ‖(-I : ℂ)‖ ≤ 1 := by simp

theorem li2_I_sub_li2_neg_I : li2 I - li2 (-I) = 2 * I * (catalan : ℂ) := by
  have hdiff := (hasSum_li2 norm_I_le_one).sub (hasSum_li2 norm_neg_I_le_one)
  have heven : HasSum (fun k : ℕ => I ^ (2 * k) / ((2 * k : ℕ) : ℂ) ^ 2
      - (-I) ^ (2 * k) / ((2 * k : ℕ) : ℂ) ^ 2) 0 := by
    have hfun : (fun k : ℕ => I ^ (2 * k) / ((2 * k : ℕ) : ℂ) ^ 2
        - (-I) ^ (2 * k) / ((2 * k : ℕ) : ℂ) ^ 2) = fun _ => 0 := by
      funext k
      rw [Even.neg_pow (even_two_mul k), sub_self]
    rw [hfun]
    exact hasSum_zero
  have hodd : HasSum (fun k : ℕ => I ^ (2 * k + 1) / ((2 * k + 1 : ℕ) : ℂ) ^ 2
      - (-I) ^ (2 * k + 1) / ((2 * k + 1 : ℕ) : ℂ) ^ 2) (2 * I * (catalan : ℂ)) := by
    have hfun : (fun k : ℕ => I ^ (2 * k + 1) / ((2 * k + 1 : ℕ) : ℂ) ^ 2
        - (-I) ^ (2 * k + 1) / ((2 * k + 1 : ℕ) : ℂ) ^ 2)
        = fun k : ℕ => 2 * I * (((-1 : ℝ) ^ k / ((2 * k + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ) := by
      funext k
      have h1 : I ^ (2 * k + 1) = (-1) ^ k * I := by rw [pow_succ, pow_mul, I_sq]
      rw [Odd.neg_pow (odd_two_mul_add_one k), h1]
      push_cast
      ring
    rw [hfun]
    exact (Complex.hasSum_ofReal.mpr hasSum_catalan).mul_left (2 * I)
  have h := HasSum.even_add_odd
    (f := fun k : ℕ => I ^ k / (k : ℂ) ^ 2 - (-I) ^ k / (k : ℂ) ^ 2) heven hodd
  rw [zero_add] at h
  exact hdiff.unique h

/-! ### The even part: `Li₂(i) + Li₂(-i) = -π²/24` -/

/-- `∑_{k ≥ 1} (-1)^k / k^2 = -π²/12`, from `ζ(2) = π²/6` by splitting into even and odd terms. -/
theorem hasSum_alternating_inv_sq :
    HasSum (fun k : ℕ => (-1 : ℝ) ^ k / (k : ℝ) ^ 2) (-(π ^ 2) / 12) := by
  have hz := hasSum_zeta_two
  have he : HasSum (fun k : ℕ => (1 : ℝ) / ((2 * k : ℕ) : ℝ) ^ 2) (π ^ 2 / 24) := by
    have hfun : (fun k : ℕ => (1 : ℝ) / ((2 * k : ℕ) : ℝ) ^ 2)
        = fun k : ℕ => 1 / 4 * ((1 : ℝ) / (k : ℝ) ^ 2) := by
      funext k
      push_cast
      ring
    have hval : π ^ 2 / 24 = 1 / 4 * (π ^ 2 / 6) := by ring
    rw [hfun, hval]
    exact hz.mul_left (1 / 4)
  have hso : Summable (fun k : ℕ => (1 : ℝ) / ((2 * k + 1 : ℕ) : ℝ) ^ 2) :=
    hz.summable.comp_injective (i := fun k : ℕ => 2 * k + 1)
      (fun a b (hab : 2 * a + 1 = 2 * b + 1) => by omega)
  have ho := hso.hasSum
  have htot := HasSum.even_add_odd (f := fun n : ℕ => (1 : ℝ) / (n : ℝ) ^ 2) he ho
  have hval : π ^ 2 / 24 + ∑' k : ℕ, (1 : ℝ) / ((2 * k + 1 : ℕ) : ℝ) ^ 2 = π ^ 2 / 6 :=
    htot.unique hz
  have ho' : HasSum (fun k : ℕ => (1 : ℝ) / ((2 * k + 1 : ℕ) : ℝ) ^ 2) (π ^ 2 / 8) := by
    have hodd : ∑' k : ℕ, (1 : ℝ) / ((2 * k + 1 : ℕ) : ℝ) ^ 2 = π ^ 2 / 8 := by linarith
    rw [← hodd]
    exact ho
  have he2 : HasSum (fun k : ℕ => (-1 : ℝ) ^ (2 * k) / ((2 * k : ℕ) : ℝ) ^ 2) (π ^ 2 / 24) := by
    have hfun : (fun k : ℕ => (-1 : ℝ) ^ (2 * k) / ((2 * k : ℕ) : ℝ) ^ 2)
        = fun k : ℕ => (1 : ℝ) / ((2 * k : ℕ) : ℝ) ^ 2 := by
      funext k
      rw [Even.neg_one_pow (even_two_mul k)]
    rw [hfun]
    exact he
  have ho2 : HasSum (fun k : ℕ => (-1 : ℝ) ^ (2 * k + 1) / ((2 * k + 1 : ℕ) : ℝ) ^ 2)
      (-(π ^ 2 / 8)) := by
    have hfun : (fun k : ℕ => (-1 : ℝ) ^ (2 * k + 1) / ((2 * k + 1 : ℕ) : ℝ) ^ 2)
        = fun k : ℕ => -((1 : ℝ) / ((2 * k + 1 : ℕ) : ℝ) ^ 2) := by
      funext k
      rw [Odd.neg_one_pow (odd_two_mul_add_one k), neg_div]
    rw [hfun]
    exact ho'.neg
  have h := HasSum.even_add_odd (f := fun k : ℕ => (-1 : ℝ) ^ k / (k : ℝ) ^ 2) he2 ho2
  have hfinal : -(π ^ 2) / 12 = π ^ 2 / 24 + -(π ^ 2 / 8) := by ring
  rw [hfinal]
  exact h

theorem li2_I_add_li2_neg_I : li2 I + li2 (-I) = -((π : ℂ) ^ 2) / 24 := by
  have hsum := (hasSum_li2 norm_I_le_one).add (hasSum_li2 norm_neg_I_le_one)
  have heven : HasSum (fun k : ℕ => I ^ (2 * k) / ((2 * k : ℕ) : ℂ) ^ 2
      + (-I) ^ (2 * k) / ((2 * k : ℕ) : ℂ) ^ 2) (-((π : ℂ) ^ 2) / 24) := by
    have hfun : (fun k : ℕ => I ^ (2 * k) / ((2 * k : ℕ) : ℂ) ^ 2
        + (-I) ^ (2 * k) / ((2 * k : ℕ) : ℂ) ^ 2)
        = fun k : ℕ => 1 / 2 * (((-1 : ℝ) ^ k / (k : ℝ) ^ 2 : ℝ) : ℂ) := by
      funext k
      rw [Even.neg_pow (even_two_mul k), pow_mul, I_sq]
      push_cast
      ring
    have hval : -((π : ℂ) ^ 2) / 24 = 1 / 2 * ((-(π ^ 2) / 12 : ℝ) : ℂ) := by
      push_cast
      ring
    rw [hfun, hval]
    exact (Complex.hasSum_ofReal.mpr hasSum_alternating_inv_sq).mul_left (1 / 2)
  have hodd : HasSum (fun k : ℕ => I ^ (2 * k + 1) / ((2 * k + 1 : ℕ) : ℂ) ^ 2
      + (-I) ^ (2 * k + 1) / ((2 * k + 1 : ℕ) : ℂ) ^ 2) 0 := by
    have hfun : (fun k : ℕ => I ^ (2 * k + 1) / ((2 * k + 1 : ℕ) : ℂ) ^ 2
        + (-I) ^ (2 * k + 1) / ((2 * k + 1 : ℕ) : ℂ) ^ 2) = fun _ => 0 := by
      funext k
      rw [Odd.neg_pow (odd_two_mul_add_one k), neg_div, add_neg_cancel]
    rw [hfun]
    exact hasSum_zero
  have h := HasSum.even_add_odd
    (f := fun k : ℕ => I ^ k / (k : ℂ) ^ 2 + (-I) ^ k / (k : ℂ) ^ 2) heven hodd
  rw [add_zero] at h
  exact hsum.unique h

/-- The classical evaluation `Li₂(i) = -π²/48 + i G`. -/
theorem li2_I : li2 I = -((π : ℂ) ^ 2) / 48 + I * (catalan : ℂ) := by
  linear_combination (1 / 2 : ℂ) * li2_I_add_li2_neg_I + (1 / 2 : ℂ) * li2_I_sub_li2_neg_I

/-- The classical evaluation `Li₂(-i) = -π²/48 - i G`. -/
theorem li2_neg_I : li2 (-I) = -((π : ℂ) ^ 2) / 48 - I * (catalan : ℂ) := by
  linear_combination (1 / 2 : ℂ) * li2_I_add_li2_neg_I - (1 / 2 : ℂ) * li2_I_sub_li2_neg_I

/-! ### A rational enclosure of `G` -/

private theorem catalan_tendsto :
    Tendsto (fun n => ∑ i ∈ range n, (-1 : ℝ) ^ i * (1 / ((2 * i + 1 : ℕ) : ℝ) ^ 2)) atTop
      (𝓝 catalan) := by
  have hs : HasSum (fun i : ℕ => (-1 : ℝ) ^ i * (1 / ((2 * i + 1 : ℕ) : ℝ) ^ 2)) catalan := by
    simpa only [mul_one_div] using hasSum_catalan
  exact hs.tendsto_sum_nat

private theorem catalan_antitone : Antitone (fun i : ℕ => 1 / ((2 * i + 1 : ℕ) : ℝ) ^ 2) := by
  intro a b hab
  show 1 / ((2 * b + 1 : ℕ) : ℝ) ^ 2 ≤ 1 / ((2 * a + 1 : ℕ) : ℝ) ^ 2
  apply one_div_le_one_div_of_le (by positivity)
  apply pow_le_pow_left₀ (by positivity)
  exact_mod_cast (by omega : 2 * a + 1 ≤ 2 * b + 1)

/-- `1 - 1/9 ≤ G`: two terms of the alternating series. -/
theorem catalan_lower : 8 / 9 ≤ catalan := by
  have h := Antitone.alternating_series_le_tendsto catalan_tendsto catalan_antitone 1
  have hsum : ∑ i ∈ range (2 * 1), (-1 : ℝ) ^ i * (1 / ((2 * i + 1 : ℕ) : ℝ) ^ 2) = 8 / 9 := by
    norm_num [Finset.sum_range_succ]
  calc (8 / 9 : ℝ) = ∑ i ∈ range (2 * 1), (-1 : ℝ) ^ i * (1 / ((2 * i + 1 : ℕ) : ℝ) ^ 2) :=
        hsum.symm
    _ ≤ catalan := h

/-- `G ≤ 1 - 1/9 + 1/25`: three terms of the alternating series. -/
theorem catalan_upper : catalan ≤ 209 / 225 := by
  have h := Antitone.tendsto_le_alternating_series catalan_tendsto catalan_antitone 1
  have hsum : ∑ i ∈ range (2 * 1 + 1), (-1 : ℝ) ^ i * (1 / ((2 * i + 1 : ℕ) : ℝ) ^ 2)
      = 209 / 225 := by
    norm_num [Finset.sum_range_succ]
  calc catalan ≤ ∑ i ∈ range (2 * 1 + 1), (-1 : ℝ) ^ i * (1 / ((2 * i + 1 : ℕ) : ℝ) ^ 2) := h
    _ = 209 / 225 := hsum

theorem catalan_pos : 0 < catalan :=
  lt_of_lt_of_le (by norm_num) catalan_lower

end CatalanVelocity
