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
      `FixedLoop.Approximation.generators, `FixedLoop.Approximation.realSubspace,
      `FixedLoop.Approximation.periodLists, `FixedLoop.Approximation.exponent_eq_add_one,
      `OAI.NumberTheory.Transcendence.CurvePeriods.Approx.ListLaw.powers_result] do
    unless closure.contains n do throw (IO.userError s!"proof dependency absent: {n}")
  for n in [`OAI.NumberTheory.Transcendence.Arith.irrationalityExponent,
      `OAI.NumberTheory.Transcendence.Arith.mahlerExponent,
      `OAI.NumberTheory.Transcendence.CurvePeriods.real_curve_period_approximation,
      `OAI.NumberTheory.Transcendence.CurvePeriods.RPInteger.assemblyStep,
      `OAI.NumberTheory.Transcendence.CurvePeriods.IQReal.assemblyStep,
      `OAI.NumberTheory.Transcendence.CurvePeriods.Approx.RealCore.assemblyStep,
      `OAI.NumberTheory.Transcendence.CurvePeriods.Approx.ListLaw.headline,
      `OAI.NumberTheory.Transcendence.CurvePeriods.Approx.ListLaw.irrExp,
      `OAI.NumberTheory.Transcendence.CurvePeriods.Approx.ListLaw.poly,
      `OAI.NumberTheory.Transcendence.CurvePeriods.Approx.MVCore.assemblyStep,
      `OAI.NumberTheory.Transcendence.CurvePeriods.Approx.PiTranscendental.assembled,
      `OAI.NumberTheory.Transcendence.CurvePeriods.Approx.PiHeadline.assembled] do
    if closure.contains n then throw (IO.userError s!"unexpected upstream conclusion: {n}")
  let univariate := targets.filter (· != `pi_catalan_polynomial_approximation)
  let single ← traceConstants sol (univariate.map fun t => Name.append `CatalanTranscendence t)
  for n in [`Lindemann.transcendental_of_exp_eq_neg_one, `CatalanTranscendence.pi_transcendental,
      `CatalanTranscendence.pi_catalan_algebraicIndependent] do
    if single.contains n then throw (IO.userError s!"unexpected one-variable dependency: {n}")
  let membership ← traceConstants sol #[`CatalanTranscendence.catalan_mem_periodField]
  reportModules sol membership "membership"
  for n in [`FixedLoop.over_pi_of_comparison, `FixedLoop.qualitativeTransfer,
      `CatalanProof.G_eq_oai, `OAI.InternalCatalan.catalan,
      `CatalanTranscendence.catalan_transcendental,
      `FixedLoop.Approximation.periodLists] do
    if membership.contains n then throw (IO.userError s!"unexpected membership dependency: {n}")
  IO.println s!"Period field membership uses {membership.size} declarations"

unsafe def main (args : List String) : IO Unit :=
  ProofAudit.run `Approximation `CatalanTranscendence targets checkUses args
