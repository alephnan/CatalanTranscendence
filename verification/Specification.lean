-- Select the same Mathlib instance for the topological ring underlying ℂ.
-- The difference affects only the complex sums in the final statement.
import Mathlib.Analysis.CStarAlgebra.Classes
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.FieldTheory.AlgebraicClosure
import Mathlib.FieldTheory.IntermediateField.Adjoin.Defs
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.RingTheory.AlgebraicIndependent.Defs
import Mathlib.RingTheory.Derivation.Basic
import Mathlib.Topology.Algebra.InfiniteSum.Basic

/-!
# Statements for the external check

This file imports only Mathlib. Each expected proposition occurs as the
sole argument type of a trivial theorem. This keeps Lean from pulling
typeclass proofs into auxiliary declarations in a definition body.
The checker compares the entire argument type with the corresponding
solution theorem's type. There are no axioms or proof holes in this file.
-/

namespace Expected

theorem catalan_transcendental (_ :
  Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)) : True := True.intro

theorem catalan_hasSum (_ :
  HasSum (fun j : ℕ => (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)
    (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2)) : True := True.intro

theorem catalan_aeval_ne_zero (_ :
  ∀ P : Polynomial ℤ, P ≠ 0 →
    Polynomial.aeval (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) P ≠ 0) : True := True.intro

theorem catalan_transcendental_over_qbar_pi (_ :
  Transcendental
    (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {(Real.pi : ℂ)}))
    ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ)) : True := True.intro

theorem catalan_sub_rat_mul_pi_sq_transcendental (_ :
  ∀ c : ℚ, Transcendental ℚ
    ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) - c * Real.pi ^ 2)) : True := True.intro

theorem catalan_sub_rat_mul_pi_sq_irrational (_ :
  ∀ c : ℚ, Irrational
    ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) - c * Real.pi ^ 2)) : True := True.intro

theorem pi_transcendental (_ : Transcendental ℚ Real.pi) : True := True.intro

theorem pi_catalan_algebraicIndependent (_ :
  AlgebraicIndependent ℚ ![Real.pi, ∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2]) : True := True.intro

theorem pi_catalan_algebraicIndependent_over_qbar (_ :
  AlgebraicIndependent (algebraicClosure ℚ ℂ)
    ![(Real.pi : ℂ), ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ)]) : True := True.intro

theorem one_pi_sq_catalan_linearIndependent (_ :
  LinearIndependent ℚ
    ![(1 : ℝ), Real.pi ^ 2, ∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2]) : True := True.intro

open Complex
open scoped ComplexConjugate

theorem weight_two_at_i (_ :
    ∃ D : Derivation ℚ ℂ ℂ,
      D (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, I ^ k / (k : ℂ) ^ 2) - conj (∑' k : ℕ, I ^ k / (k : ℂ) ^ 2)) ∧
      D (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
          = 4 * ((∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2)
              - conj (∑' k : ℕ, (-I) ^ k / (k : ℂ) ^ 2))) : True := True.intro

end Expected
