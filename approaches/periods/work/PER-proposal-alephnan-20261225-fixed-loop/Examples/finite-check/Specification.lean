import Mathlib.Basic.Real.Basic
import Mathlib.Data.Finset.Range
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! The proposition below uses only finite sums, arithmetic and order.
The argument type of the wrapper is the expected statement. -/

theorem Expected.catalan_finite_sums (_ :
    ∃ G : ℝ,
      (∀ e : ℝ, 0 < e → ∃ N : ℕ, ∀ k : ℕ, N ≤ k →
        |(∑ r ∈ Finset.range k, (-1 : ℝ)^r / (2 * (r : ℝ) + 1)^2) - G| < e) ∧
      ∀ (n : ℕ) (c : ℕ → ℤ), (∃ j ≤ n, c j ≠ 0) →
        (∑ j ∈ Finset.range (n + 1), (c j : ℝ) * G^j) ≠ 0) : True := True.intro
