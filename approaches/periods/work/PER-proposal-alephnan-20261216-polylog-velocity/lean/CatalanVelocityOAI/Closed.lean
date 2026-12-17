/-
Closing file: the unconditional statement, importing OpenAI's proof.

This file imports `OAI.NumberTheory.Transcendence.Proofs.CommonPeriodFields` of openai/math at
commit `d8a83e95f2784780115951f4e26343f0de305676`, whose import cone has 3,665 OpenAI modules.  It
type-checks only after that whole cone has been compiled.  Whether that replay was performed, and
with which result, is recorded in the package's `replay.md`.  Until it has been, the two theorems
below are not established by this package.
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

/-- For every rational `c`, the number `G - c π²` is irrational. -/
theorem catalan_sub_rat_mul_pi_sq_irrational (c : ℚ) :
    Irrational ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) - c * Real.pi ^ 2) :=
  irrational_catalan_sub_of_polylogVelocityTheorem PolylogVelocityTheorem.assembled c

end CatalanVelocity

#print axioms CatalanVelocity.catalan_transcendental
#print axioms CatalanVelocity.catalan_sub_rat_mul_pi_sq_irrational
