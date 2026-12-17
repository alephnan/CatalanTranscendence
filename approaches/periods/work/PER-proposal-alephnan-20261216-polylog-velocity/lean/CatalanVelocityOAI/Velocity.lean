/-
Bridge 2: from OpenAI's own structure to the copy used in `CatalanVelocityOAI.Statement`.

This file imports `OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Velocity.lean` of openai/math
at commit `d8a83e95f2784780115951f4e26343f0de305676`, where `PolylogVelocity` and
`PolylogVelocityTheorem` are declared.  Its import cone has 434 OpenAI modules.  It does not import
the proof of `PolylogVelocityTheorem`.  Whether this file was compiled is recorded in the package's
`replay.md`.
-/
import OAI.NumberTheory.Transcendence.MixedTate.Dirichlet.Velocity
import CatalanVelocityOAI.Statement

namespace CatalanVelocity

open OAI.NumberTheory.Transcendence
open OAI.NumberTheory.Transcendence.MixedTate
open OAI.NumberTheory.Transcendence.Groups

/-- OpenAI's `PolylogVelocity` implies the copy, field by field. -/
theorem statement_of_polylogVelocity {k : ℕ} {V : GalC → CDer} (h : PolylogVelocity k V) :
    PolylogVelocityStatement k V :=
  ⟨h.one, h.mzv, h.formula⟩

/-- OpenAI's `PolylogVelocityTheorem` implies the copy. -/
theorem statementTheorem_of_polylogVelocityTheorem (h : PolylogVelocityTheorem) :
    PolylogVelocityStatementTheorem := fun k hk => by
  obtain ⟨V, hV⟩ := h k hk
  exact ⟨V, statement_of_polylogVelocity hV⟩

/-- **Catalan's constant is transcendental, given OpenAI's `PolylogVelocityTheorem`.**
The conclusion is stated with Mathlib definitions only. -/
theorem transcendental_catalan_of_polylogVelocityTheorem (h : PolylogVelocityTheorem) :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) :=
  transcendental_catalan_of_statement (statementTheorem_of_polylogVelocityTheorem h)

/-- Slope form: no rational relation `G = r + c π²`, given OpenAI's `PolylogVelocityTheorem`. -/
theorem irrational_catalan_sub_of_polylogVelocityTheorem (h : PolylogVelocityTheorem) (c : ℚ) :
    Irrational ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) - c * Real.pi ^ 2) :=
  irrational_catalan_sub_of_statement (statementTheorem_of_polylogVelocityTheorem h) c

/-- Transcendence over `ℚ̄(π)`, given OpenAI's `PolylogVelocityTheorem`. -/
theorem transcendental_catalan_over_qbar_pi_of_polylogVelocityTheorem
    (h : PolylogVelocityTheorem) :
    Transcendental
      (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {((Real.pi : ℝ) : ℂ)}))
      ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ) :=
  transcendental_catalan_over_qbar_pi_of_statement (statementTheorem_of_polylogVelocityTheorem h)

/-- `1, π², G` are linearly independent over `ℚ`, given OpenAI's `PolylogVelocityTheorem` and the
classical irrationality of `π²`. -/
theorem linearIndependent_one_pi_sq_catalan_of_polylogVelocityTheorem
    (h : PolylogVelocityTheorem) (hπ : Irrational (Real.pi ^ 2)) :
    LinearIndependent ℚ
      ![(1 : ℝ), Real.pi ^ 2, ∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2] :=
  linearIndependent_one_pi_sq_catalan_of_statement
    (statementTheorem_of_polylogVelocityTheorem h) hπ

end CatalanVelocity
