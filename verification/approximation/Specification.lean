import Mathlib.Algebra.MvPolynomial.Degrees
import Mathlib.Algebra.MvPolynomial.Eval
import Mathlib.Algebra.Polynomial.AlgebraMap
import Mathlib.Algebra.Polynomial.Degree.Defs
import Mathlib.Analysis.CStarAlgebra.Classes
import Mathlib.Analysis.Normed.Group.Constructions
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Data.EReal.Basic
import Mathlib.Topology.Algebra.InfiniteSum.Basic

/-!
The six target statements use only Mathlib. Each is stored as the single
premise of a theorem with conclusion True. Both heights are written out as
suprema of the absolute values of integer coefficients.
-/

namespace Expected

open Filter

local notation "β₂" => (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)

theorem catalan_irrationality_exponent (_ :
    (⨆ s : ℝ, ⨆ (_ : ∃ᶠ b : ℕ in atTop, ∃ a : ℤ,
      β₂ ≠ a / b ∧ |β₂ - a / b| < b ^ (-s)), (s : EReal)) = 2) : True := True.intro

theorem catalan_shift_irrationality_exponent (_ : ∀ r : ℚ,
    (⨆ s : ℝ, ⨆ (_ : ∃ᶠ b : ℕ in atTop, ∃ a : ℤ,
      β₂ - r * Real.pi ^ 2 ≠ a / b ∧ |β₂ - r * Real.pi ^ 2 - a / b| < b ^ (-s)), (s : EReal)) = 2) :
    True := True.intro

theorem catalan_shift_rational_lower_bound (_ : ∀ r : ℚ, ∀ ε : ℝ, 0 < ε →
    ∀ᶠ n : ℕ in atTop, ∀ m : ℤ, (n : ℝ) ^ (-(2 + ε)) < |β₂ - r * Real.pi ^ 2 - m / n|) :
    True := True.intro

theorem catalan_polynomial_approximation (_ : ∀ d : ℕ, 1 ≤ d → ∀ ε : ℝ, 0 < ε →
    ∀ᶠ H : ℝ in atTop,
      (∀ p : Polynomial ℤ, p ≠ 0 → p.natDegree ≤ d → (⨆ n, ‖p.coeff n‖) ≤ H →
        H ^ (-(d : ℝ) - ε) ≤ |Polynomial.aeval β₂ p|) ∧
      ∃ p : Polynomial ℤ, p ≠ 0 ∧ p.natDegree ≤ d ∧ (⨆ n, ‖p.coeff n‖) ≤ H ∧
        |Polynomial.aeval β₂ p| ≤ H ^ (-(d : ℝ) + ε)) : True := True.intro

theorem catalan_simultaneous_approximation (_ : ∀ d : ℕ, 1 ≤ d → ∀ ε : ℝ, 0 < ε →
    ∀ᶠ H : ℝ in atTop,
      (∀ b : ℤ, 1 ≤ b → (b : ℝ) ≤ H → ∀ a : Fin d → ℤ,
        H ^ (-(1 / (d : ℝ)) - ε) ≤ ‖fun k : Fin d => (b : ℝ) * β₂ ^ (k.val + 1) - a k‖) ∧
      ∃ (b : ℤ) (a : Fin d → ℤ), 1 ≤ b ∧ (b : ℝ) ≤ H ∧
        ‖fun k : Fin d => (b : ℝ) * β₂ ^ (k.val + 1) - a k‖ ≤ H ^ (-(1 / (d : ℝ)) + ε)) :
    True := True.intro

theorem pi_catalan_polynomial_approximation (_ : ∀ d : ℕ, ∀ ε : ℝ, 0 < ε →
    let r := (Nat.choose (2 + d) d : ℝ) - 1
    ∀ᶠ H : ℝ in atTop,
      (∀ p : MvPolynomial (Fin 2) ℤ, p ≠ 0 → p.totalDegree ≤ d →
        (⨆ m, ‖AddMonoidAlgebra.coeff p m‖) ≤ H →
        H ^ (-r - ε) ≤ |MvPolynomial.aeval ![Real.pi, β₂] p|) ∧
      ∃ p : MvPolynomial (Fin 2) ℤ, p ≠ 0 ∧ p.totalDegree ≤ d ∧
        (⨆ m, ‖AddMonoidAlgebra.coeff p m‖) ≤ H ∧
        |MvPolynomial.aeval ![Real.pi, β₂] p| ≤ H ^ (-r + ε)) : True := True.intro

end Expected
