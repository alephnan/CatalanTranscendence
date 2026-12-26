import ProofAudit

/-! Check the closed Catalan statements and the direction of the proof dependencies. -/

open Lean ProofAudit

private def targets := #[
  `catalan_transcendental, `catalan_hasSum, `catalan_aeval_ne_zero,
  `catalan_transcendental_over_qbar_pi, `catalan_sub_rat_mul_pi_sq_transcendental,
  `catalan_sub_rat_mul_pi_sq_irrational, `pi_transcendental,
  `pi_catalan_algebraicIndependent, `pi_catalan_algebraicIndependent_over_qbar,
  `one_pi_sq_catalan_linearIndependent, `weight_two_at_i]

/-- Check the source module of each reached declaration, including private names. -/
private def excludeModules (sol : Kernel.Environment) (prefixes : List Name)
    (roots : Array Name) : IO Unit := do
  for (n, _) in ← traceConstants sol roots do
    let m ← sourceModule sol n
    if prefixes.any (·.isPrefixOf m) then
      throw (IO.userError s!"unexpected dependency of {roots}: {n} from {m}")

private def checkUses (sol : Kernel.Environment) (closure : Std.HashMap Name ConstantInfo) :
    IO Unit := do
  excludeModules sol [`OAI, `Catalan, `upstream] #[`CatalanTranscendence.catalan_hasSum,
    `FixedLoop.transcendental_of_fixed_coordinate, `FixedLoop.unscale,
    `CatalanTranscendence.pi_transcendental,
    `WeightTwo.exists_derivation, `WeightTwo.li2_I, `WeightTwo.li2_neg_I]

  -- Use Karthigeyan’s rows and displacement, without the construction of the orbit.
  excludeModules sol [`OAI, `upstream] #[`FixedLoop.over_pi_of_orbit]

  let core ← traceConstants sol #[`CatalanTranscendence.catalan_transcendental]
  for n in [`Lindemann.transcendental_of_exp_eq_neg_one, `CatalanTranscendence.pi_transcendental,
      `CatalanTranscendence.weight_two_at_i, `WeightTwo.li2_I, `WeightTwo.li2_neg_I] do
    if core.contains n then throw (IO.userError s!"unexpected Catalan dependency: {n}")
  for n in [`FixedLoop.over_pi_of_comparison, `FixedLoop.over_pi_of_orbit,
      `FixedLoop.transcendental_of_fixed_coordinate,
      `CatalanProof.PeriodRows.moves, `CatalanProof.pathComparison_exists,
      `FixedLoop.CoverTransfer.transfer, `FixedLoop.Readiness.freeLine,
      `FixedLoop.Readiness.topology, `FixedLoop.Readiness.perfect,
      `FixedLoop.Readiness.proGalois, `FixedLoop.Readiness.ready, `FixedLoop.Readiness.closure,
      `FixedLoop.HasDyadicOrbit.of_comparison, `FixedLoop.qualitativeTransfer,
      `OAI.NumberTheory.Transcendence.LoopD.DQual.assemblyStep] do
    unless core.contains n do throw (IO.userError s!"proof dependency absent: {n}")
  -- None of the other ten statements should need further OpenAI results.
  for (n, _) in closure do
    unless core.contains n do
      let m ← sourceModule sol n
      if (`OAI).isPrefixOf m then
        throw (IO.userError s!"additional OpenAI dependency beyond the core: {n} from {m}")
  IO.println s!"Catalan over ℚ uses {core.size} declarations"
  reportModules sol core "core"

  let weight ← traceConstants sol #[`CatalanTranscendence.weight_two_at_i]
  for n in [`Lindemann.transcendental_of_exp_eq_neg_one, `CatalanTranscendence.pi_transcendental,
      `CatalanTranscendence.pi_catalan_algebraicIndependent] do
    if weight.contains n then throw (IO.userError s!"unexpected weight-two dependency: {n}")
  for n in [`WeightTwo.exists_derivation, `WeightTwo.li2_I, `WeightTwo.li2_neg_I] do
    unless weight.contains n do throw (IO.userError s!"proof dependency absent: {n}")
  for n in [`Lindemann.conjugate_sums, `Lindemann.clear_denominators,
      `Lindemann.exp_sum_ne_neg_nat, `LindemannWeierstrass.exp_polynomial_approx] do
    unless closure.contains n do throw (IO.userError s!"Lindemann dependency absent: {n}")
  for n in [`CatalanProof.G_eq_oai, `OAI.InternalCatalan.catalan,
      `OAI.NumberTheory.Transcendence.Curves.Cover.HasTransferQuant.assemblyStep,
      `OAI.NumberTheory.Transcendence.LoopD.DQual.assembled,
      `CatalanProof.transcendental_odd_square_sum, `CatalanProof.transcendental_catalan,
      `CatalanProof.transcendental_catalan_of_openai, `CatalanProof.transcendental_of_comparison] do
    if closure.contains n then throw (IO.userError s!"used upstream conclusion: {n}")

unsafe def main (args : List String) : IO Unit :=
  ProofAudit.run `Results `CatalanTranscendence targets checkUses args
