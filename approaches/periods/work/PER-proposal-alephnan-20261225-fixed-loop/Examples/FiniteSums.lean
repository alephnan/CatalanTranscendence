import CatalanTranscendence

/-!
# Catalan's constant in elementary terms

The first conjunct gives convergence of the ordinary partial sums.
The second tests the coefficients indexed from zero through d, including
both endpoints. Leading zeros are allowed. The case d = 0 is included.
-/

namespace CatalanTranscendence

theorem catalan_finite_sums :
    ∃ x : ℝ,
      (∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
        |(∑ j ∈ Finset.range n, (-1 : ℝ) ^ j / (2 * (j : ℝ) + 1) ^ 2) - x| < ε) ∧
      ∀ (d : ℕ) (a : ℕ → ℤ), (∃ i ≤ d, a i ≠ 0) →
        (∑ i ∈ Finset.range (d + 1), (a i : ℝ) * x ^ i) ≠ 0 := by
  have h := catalan_hasSum.tendsto_sum_nat
  have hP := catalan_aeval_ne_zero
  push_cast at h hP
  refine ⟨∑' j : ℕ, (-1 : ℝ) ^ j / (2 * (j : ℝ) + 1) ^ 2, ?_, ?_⟩
  · simpa only [Real.dist_eq] using Metric.tendsto_atTop.mp h
  · intro d a ha
    obtain ⟨i, hi, hne⟩ := ha
    let p : Polynomial ℤ := ∑ j ∈ Finset.range (d + 1), Polynomial.monomial j (a j)
    have hcoeff : p.coeff i = a i := by
      simp [p, Polynomial.finsetSum_coeff, Polynomial.coeff_monomial, Nat.lt_succ_of_le hi]
    have hp : p ≠ 0 := by
      intro hp0
      apply hne
      rw [← hcoeff, hp0, Polynomial.coeff_zero]
    simpa [p, Polynomial.aeval_monomial] using hP p hp

#print axioms catalan_finite_sums

end CatalanTranscendence
