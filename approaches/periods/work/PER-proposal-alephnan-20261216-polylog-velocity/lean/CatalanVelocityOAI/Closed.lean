/-
Closing file: the closed statements, importing OpenAI's proof.

This file imports `OAI.NumberTheory.Transcendence.Proofs.CommonPeriodFields` of openai/math at
commit `d8a83e95f2784780115951f4e26343f0de305676`, whose import cone has 3,665 OpenAI modules.  It
type-checks only after that whole cone has been compiled.  Whether that replay was performed, and
with which result, is recorded in the package's `replay.md`.  Until it has been, the theorems
below are not established by this package.

The four statements are the conclusions of Theorem D of `proof.md` with OpenAI's declaration
`PolylogVelocityTheorem.assembled` substituted for the hypothesis.  They mention Mathlib
definitions only.
-/
import OAI.NumberTheory.Transcendence.Proofs.CommonPeriodFields
import CatalanVelocityOAI.Velocity

namespace CatalanVelocity

open OAI.NumberTheory.Transcendence.MixedTate

/-- Catalan's constant is transcendental.  The statement uses Mathlib definitions only.  The proof
is OpenAI's `PolylogVelocityTheorem.assembled` followed by the reduction of this package. -/
theorem catalan_transcendental :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) :=
  transcendental_catalan_of_polylogVelocityTheorem PolylogVelocityTheorem.assembled

/-- Catalan's constant is transcendental over `ℚ̄(π)`, the field generated over `ℚ` by all
algebraic numbers and `π`. -/
theorem catalan_transcendental_over_qbar_pi :
    Transcendental
      (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {((Real.pi : ℝ) : ℂ)}))
      ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ) :=
  transcendental_catalan_over_qbar_pi_of_polylogVelocityTheorem PolylogVelocityTheorem.assembled

/-- For every rational `c`, the number `G - c π²` is irrational. -/
theorem catalan_sub_rat_mul_pi_sq_irrational (c : ℚ) :
    Irrational ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) - c * Real.pi ^ 2) :=
  irrational_catalan_sub_of_polylogVelocityTheorem PolylogVelocityTheorem.assembled c

/-- `1, π², G` are linearly independent over `ℚ`, given the classical irrationality of `π²`
(not in Mathlib at the pinned revision, hence an explicit hypothesis). -/
theorem one_pi_sq_catalan_linearIndependent (hπ : Irrational (Real.pi ^ 2)) :
    LinearIndependent ℚ
      ![(1 : ℝ), Real.pi ^ 2, ∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2] :=
  linearIndependent_one_pi_sq_catalan_of_polylogVelocityTheorem PolylogVelocityTheorem.assembled hπ

end CatalanVelocity

#print axioms CatalanVelocity.catalan_transcendental
#print axioms CatalanVelocity.catalan_transcendental_over_qbar_pi
#print axioms CatalanVelocity.catalan_sub_rat_mul_pi_sq_irrational
#print axioms CatalanVelocity.one_pi_sq_catalan_linearIndependent
