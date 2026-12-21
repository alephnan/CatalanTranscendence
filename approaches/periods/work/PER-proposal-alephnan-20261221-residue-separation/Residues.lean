import Mathlib.Algebra.Algebra.Rat
import Mathlib.RingTheory.Localization.Integral
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Algebra.InfiniteSum.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

open Polynomial Finset
noncomputable section
namespace PowerResidues

/-- All coordinates below d are multiples of q and the last is 1 modulo q.
    A witness encodes the multiples by k and an error bound at every index. -/
def Row (x : ℝ) (d q : ℕ) (b E : ℝ) (k : ℕ → ℤ) : Prop :=
  ∀ i ≤ d, |(((q : ℤ) * k i + if i = d then 1 else 0 : ℤ) : ℝ) - b * x ^ i| ≤ E

/-- Exact tests at the two endpoints enclose every power on a
nonnegative interval. Both signs of the scalar b are allowed. -/
theorem row_of_endpoints {x L U : ℝ} {d q : ℕ} {b E : ℝ} {k : ℕ → ℤ}
    (hL : 0 ≤ L) (hl : L ≤ x) (hu : x ≤ U)
    (left : Row L d q b E k) (right : Row U d q b E k) : Row x d q b E k := by
  intro i hi
  obtain ⟨ll, lr⟩ := abs_le.mp (left i hi)
  obtain ⟨rl, rr⟩ := abs_le.mp (right i hi)
  have low := pow_le_pow_left₀ hL hl i
  have high := pow_le_pow_left₀ (hL.trans hl) hu i
  rcases le_total 0 b with hb | hb
  · have bl := mul_le_mul_of_nonneg_left low hb
    have br := mul_le_mul_of_nonneg_left high hb
    exact abs_le.mpr ⟨by linarith only [br, rl], by linarith only [bl, lr]⟩
  · have bl := mul_le_mul_of_nonpos_left low hb
    have br := mul_le_mul_of_nonpos_left high hb
    exact abs_le.mpr ⟨by linarith only [bl, ll], by linarith only [br, rr]⟩

/-- ℓ¹ norm of the integer coefficients, including the constant term. -/
def mass (P : ℤ[X]) : ℝ :=
  ∑ i ∈ range (P.natDegree + 1), |(P.coeff i : ℝ)|

/-- A single row separates all polynomials up to degree d whose leading
coefficient survives modulo q. Shift by d - deg P inside the pairing. -/
theorem separation {x : ℝ} {d q : ℕ} {b E : ℝ} {k : ℕ → ℤ}
    (h : Row x d q b E k) (P : ℤ[X]) (hd : P.natDegree ≤ d)
    (hq : ¬ (q : ℤ) ∣ P.leadingCoeff) :
    1 ≤ |b * x ^ (d - P.natDegree) * aeval x P| + mass P * E := by
  let s := d - P.natDegree
  let I := range (P.natDegree + 1)
  let a (j : ℕ) : ℤ := (q : ℤ) * k j + if j = d then 1 else 0
  let z : ℤ := ∑ i ∈ I, P.coeff i * a (s + i)
  have hshift (i : ℕ) : s + i = d ↔ i = P.natDegree := by dsimp [s]; omega
  have heq : z = (q : ℤ) * (∑ i ∈ I, P.coeff i * k (s + i)) + P.leadingCoeff := by
    have hid : ∑ i ∈ I, (if i = P.natDegree then P.coeff i else 0) = P.leadingCoeff := by
      rw [sum_ite_eq', ite_eq_left (by simp [I])]
      rfl
    unfold z
    rw [← hid, Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    unfold a
    rw [if_congr (hshift i) rfl rfl]
    split <;> ring
  have hz : z ≠ 0 := by
    intro hzero
    apply hq
    refine ⟨-(∑ i ∈ I, P.coeff i * k (s + i)), ?_⟩
    rw [mul_neg]
    exact eq_neg_of_add_eq_zero_right (heq.symm.trans hzero)
  have hbound : |(z : ℝ) - b * x ^ s * aeval x P| ≤ mass P * E := by
    unfold z mass
    rw [Int.cast_sum, Polynomial.aeval_eq_sum_range, Finset.mul_sum,
      ← Finset.sum_sub_distrib, Finset.sum_mul]
    refine le_trans (abs_sum_le_sum_abs _ _) (sum_le_sum ?_)
    intro i hi
    have hi' : i ≤ P.natDegree := Nat.le_of_lt_succ (mem_range.mp hi)
    have hrow : |(a (s + i) : ℝ) - b * x ^ (s + i)| ≤ E :=
      h _ (by dsimp [s]; omega)
    rw [Int.cast_mul, zsmul_eq_mul]
    have ht : (P.coeff i : ℝ) * a (s + i) - b * x ^ s * (P.coeff i * x ^ i) =
        P.coeff i * ((a (s + i) : ℝ) - b * x ^ (s + i)) := by rw [pow_add]; ring
    rw [ht, abs_mul]
    exact mul_le_mul_of_nonneg_left hrow (abs_nonneg _)
  calc
    (1 : ℝ) ≤ |(z : ℝ)| := by exact_mod_cast Int.one_le_abs hz
    _ ≤ |b * x ^ s * aeval x P| + |(z : ℝ) - b * x ^ s * aeval x P| := by
      simpa only [add_sub_cancel] using
        abs_add_le (b * x ^ s * aeval x P) ((z : ℝ) - b * x ^ s * aeval x P)
    _ ≤ _ := add_le_add le_rfl hbound

/-- Exact finite use of a row. No unbounded witness or degree claim is assumed. -/
theorem exclude_zero {x : ℝ} {d q : ℕ} {b E : ℝ} {k : ℕ → ℤ}
    (h : Row x d q b E k) (P : ℤ[X]) (hd : P.natDegree ≤ d)
    (hq : ¬ (q : ℤ) ∣ P.leadingCoeff) (hs : mass P * E < 1) :
    aeval x P ≠ 0 := by
  intro hx
  have hsep := separation h P hd hq
  rw [hx, mul_zero, abs_zero, zero_add] at hsep
  exact not_le_of_gt hs hsep

/-- Even an exact row does not exclude a relation if the modulus
divides the leading coefficient. Here a = (2,1), x = 1/2 and P = 2X - 1. -/
theorem modulus_control :
    Row (1 / 2) 1 2 2 0 (fun i => if i = 0 then 1 else 0) ∧
    aeval (1 / 2 : ℝ) (C (2 : ℤ) * X - 1) = 0 ∧
    (2 : ℤ) ∣ (C (2 : ℤ) * X - 1).leadingCoeff := by
  refine ⟨?_, ?_, ?_⟩
  · intro i hi
    rcases Nat.le_one_iff_eq_zero_or_eq_one.mp hi with rfl | rfl <;> norm_num
  · rw [map_sub, map_mul, aeval_C, aeval_X, map_one]
    norm_num
  · rw [leadingCoeff_sub_of_degree_lt]
    · rw [leadingCoeff_mul, leadingCoeff_C, leadingCoeff_X, mul_one]
    · rw [degree_one, degree_C_mul_X (by norm_num)]
      exact zero_lt_one

/-- Simultaneous growth matters. An arbitrary finite list of rows is insufficient. -/
def UnboundedRows (x : ℝ) : Prop :=
  ∀ D Q : ℕ, ∀ E : ℝ, 0 < E → ∃ d q : ℕ, D ≤ d ∧ Q < q ∧
    ∃ (b : ℝ) (k : ℕ → ℤ), Row x d q b E k

theorem transcendental_of_rows {x : ℝ} (h : UnboundedRows x) : Transcendental ℚ x := by
  intro hx
  obtain ⟨P, hP, hzero⟩ := (IsFractionRing.isAlgebraic_iff ℤ ℚ ℝ).mpr hx
  obtain ⟨E, hE, hsmall⟩ := exists_pos_mul_lt (show (0 : ℝ) < 1 by norm_num) (mass P)
  obtain ⟨d, q, hd, hq, b, k, hrow⟩ := h P.natDegree P.leadingCoeff.natAbs E hE
  have hnd : ¬ (q : ℤ) ∣ P.leadingCoeff := by
    intro hdvd
    have := Int.natAbs_le_of_dvd_ne_zero hdvd (leadingCoeff_ne_zero.mpr hP)
    exact (not_le_of_gt hq) (by simpa using this)
  exact exclude_zero hrow P hd hnd hsmall hzero

theorem catalan_of_rows
    (h : UnboundedRows (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)) :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) :=
  transcendental_of_rows h

#print axioms row_of_endpoints
#print axioms separation
#print axioms exclude_zero
#print axioms modulus_control
#print axioms catalan_of_rows

end PowerResidues
