import ProofAudit

/-! Compare the approximation laws to the statements using only Mathlib. -/

open Lean ProofAudit

private def targets := #[
  `catalan_irrationality_exponent, `catalan_shift_irrationality_exponent,
  `catalan_shift_rational_lower_bound,
  `catalan_polynomial_approximation, `catalan_simultaneous_approximation,
  `pi_catalan_polynomial_approximation]

private def checkUses (sol : Kernel.Environment) (closure : Std.HashMap Name ConstantInfo) :
    IO Unit := do
  for n in [`CatalanTranscendence.catalan_mem_periodField,
      `CatalanTranscendence.catalan_transcendental,
      `CatalanTranscendence.pi_catalan_algebraicIndependent,
      `OAI.NumberTheory.Transcendence.CurvePeriods.real_curve_period_approximation,
      `OAI.NumberTheory.Transcendence.CurvePeriods.IQReal.assembled,
      `OAI.NumberTheory.Transcendence.CurvePeriods.Approx.PeriodLists.assembled] do
    unless closure.contains n do throw (IO.userError s!"proof dependency absent: {n}")
  let membership ← traceConstants sol #[`CatalanTranscendence.catalan_mem_periodField]
  for n in [`FixedLoop.over_pi_of_comparison,
      `CatalanTranscendence.catalan_transcendental,
      `OAI.NumberTheory.Transcendence.CurvePeriods.real_curve_period_approximation] do
    if membership.contains n then throw (IO.userError s!"unexpected membership dependency: {n}")
  IO.println s!"Period field membership uses {membership.size} declarations"

unsafe def main (args : List String) : IO Unit :=
  ProofAudit.run `Approximation `CatalanTranscendence targets checkUses args
