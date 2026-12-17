/-
Comparator challenge statement for the closed statements (configuration `Closed.json`, solution
module `CatalanVelocityOAI.Closed`, which imports the proof cone of openai/math at commit
`d8a83e95f2784780115951f4e26343f0de305676`): the conclusions of Theorem D of `proof.md`.  The
statements mention Mathlib definitions only.
Not run, and the solution module was not compiled against OpenAI's modules, in the session that
produced this package; see `replay.md`.
-/
import Mathlib.RingTheory.Algebraic.Basic
import Mathlib.FieldTheory.AlgebraicClosure
import Mathlib.FieldTheory.IntermediateField.Adjoin.Defs
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Topology.Algebra.InfiniteSum.Basic

namespace CatalanVelocity

theorem catalan_transcendental :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) := by
  sorry

theorem catalan_transcendental_over_qbar_pi :
    Transcendental
      (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {((Real.pi : ℝ) : ℂ)}))
      ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ) := by
  sorry

theorem catalan_sub_rat_mul_pi_sq_irrational (c : ℚ) :
    Irrational ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) - c * Real.pi ^ 2) := by
  sorry

theorem one_pi_sq_catalan_linearIndependent (hπ : Irrational (Real.pi ^ 2)) :
    LinearIndependent ℚ
      ![(1 : ℝ), Real.pi ^ 2, ∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2] := by
  sorry

end CatalanVelocity
