import ProofAudit

/-! Check the closed Catalan statements and the direction of the proof dependencies. -/

open Lean ProofAudit

private def targets := #[
  `catalan_transcendental, `catalan_hasSum, `catalan_aeval_ne_zero,
  `catalan_transcendental_over_qbar_pi, `catalan_sub_rat_mul_pi_sq_transcendental,
  `catalan_sub_rat_mul_pi_sq_irrational, `pi_transcendental,
  `pi_catalan_algebraicIndependent, `pi_catalan_algebraicIndependent_over_qbar,
  `one_pi_sq_catalan_linearIndependent, `weight_two_at_i]

private def checkUses (sol : Kernel.Environment) (closure : Std.HashMap Name ConstantInfo) :
    IO Unit := do
  -- The central proof may use the fixed loop, but must stand without
  -- the later proof about π, the velocity corollary or a prior conclusion.
  let core ← traceConstants sol #[`CatalanTranscendence.catalan_transcendental]
  for n in [`FixedLoop.pi_of_log, `CatalanTranscendence.weight_two_at_i,
      `CatalanVelocity.li2_I, `CatalanVelocity.li2_neg_I] do
    if core.contains n then throw (IO.userError s!"unexpected Catalan dependency: {n}")
  for n in [`FixedLoop.over_pi_of_comparison, `FixedLoop.transcendental_of_fixed_coordinate,
      `CatalanProof.PeriodRows.moves, `CatalanProof.pathComparison_exists,
      `OAI.NumberTheory.Transcendence.Curves.FreeLine.assembled,
      `OAI.NumberTheory.Transcendence.Curves.CurveTopo.assembled,
      `OAI.NumberTheory.Transcendence.Curves.Perfect.assembled,
      `OAI.NumberTheory.Transcendence.Curves.ProGalois.assembled,
      `OAI.NumberTheory.Transcendence.Curves.CoverReadyQual.assembled,
      `OAI.NumberTheory.Transcendence.Drive.Closure.assembled,
      `OAI.NumberTheory.Transcendence.LoopD.DQual.assembled] do
    unless core.contains n do throw (IO.userError s!"proof dependency absent: {n}")
  IO.println s!"Catalan over ℚ uses {core.size} declarations"
  for n in [`FixedLoop.pi_of_log, `CatalanVelocity.li2_I, `CatalanVelocity.li2_neg_I] do
    unless closure.contains n do throw (IO.userError s!"proof dependency absent: {n}")
  for n in [`CatalanProof.transcendental_odd_square_sum, `CatalanProof.transcendental_catalan,
      `CatalanProof.transcendental_catalan_of_openai, `CatalanProof.transcendental_of_comparison] do
    if closure.contains n then throw (IO.userError s!"used upstream conclusion: {n}")

unsafe def main (args : List String) : IO Unit :=
  ProofAudit.run `WeightTwo `CatalanTranscendence targets checkUses args
