import Lean.Replay
import Lean4Lean.Replay

open Lean

private def result := `CatalanFromPeriods.catalan_transcendental
private def source := `CatalanProof.transcendental_odd_square_sum
private def expected := `CatalanVelocity.catalan_transcendental

private def theoremType (env : Kernel.Environment) (n : Name) : IO Expr := do
  let some (.thmInfo th) := env.find? n
    | throw (IO.userError s!"not a theorem: {n}")
  unless th.levelParams.isEmpty && !th.type.hasFVar && !th.type.hasMVar &&
      !th.type.hasLooseBVars do
    throw (IO.userError s!"open theorem: {n}")
  return th.type

/-- Compare raw kernel types against the isolated Mathlib-only challenge.
    Require the constants in that type to have the same meanings. -/
private unsafe def compareChallenge (sol : Kernel.Environment) : IO Unit := do
  let actual ← theoremType sol result
  withImportModules #[{module := `Challenge.Closed}] {} (trustLevel := 0) fun ch => do
    let trusted := ch.toKernelEnv
    let wanted ← theoremType trusted expected
    unless actual == wanted do throw (IO.userError "wrong series or target")
    for n in wanted.getUsedConstantsAsSet do
      let some a := sol.find? n | throw (IO.userError s!"solution lacks {n}")
      let some b := trusted.find? n | throw (IO.userError s!"challenge lacks {n}")
      unless a.type == b.type && a.levelParams == b.levelParams &&
          a.value? true == b.value? true do
        throw (IO.userError s!"changed target constant: {n}")

/-- Follow actual theorem proofs and opaque bodies. Do not trust cached
    axiom reports. Include mutual inductives and their constructors. -/
private def traceProof (env : Kernel.Environment) :
    IO (Std.HashMap Name ConstantInfo) := do
  let mut todo := #[result]
  let mut seen : Std.HashMap Name ConstantInfo := {}
  let mut axs : NameSet := {}
  while let some n := todo.back? do
    todo := todo.pop
    if seen.contains n then continue
    let some ci := env.find? n | throw (IO.userError s!"absent constant: {n}")
    if ci.isUnsafe || ci.isPartial then throw (IO.userError s!"unsafe constant: {n}")
    seen := seen.insert n ci
    if ci.isAxiom then
      unless #[`Classical.choice, `propext, `Quot.sound].contains n do
        throw (IO.userError s!"unexpected axiom: {n}")
      axs := axs.insert n
    for dep in ci.getUsedConstantsAsSet do todo := todo.push dep
    if let .inductInfo val := ci then
      for dep in val.all do todo := todo.push dep
    if let .quotInfo _ := ci then todo := todo.push `Eq
  unless axs.toList.length == 3 do throw (IO.userError "unexpected axiom set")
  unless seen.contains source do throw (IO.userError "attributed source is absent")
  unless (← theoremType env source) == (← theoremType env result) do
    throw (IO.userError "source theorem type differs")
  IO.println s!"Audited {seen.size} declarations. Axioms {axs.toList}"
  return seen

unsafe def main (args : List String) : IO Unit := do
  initSearchPath (← findSysroot)
  withImportModules #[{module := `CatalanResult}] {} (trustLevel := 0) fun env => do
    let sol := env.toKernelEnv
    if (sol.find? expected).isSome then throw (IO.userError "challenge leaked into solution")
    compareChallenge sol
    let closure ← traceProof sol
    IO.println "Exact challenge and source types agree"
    (← IO.getStdout).flush
    let fresh ← match args with
    | ["kernel"] => (← mkEmptyEnvironment).toKernelEnv.replay closure
    | ["independent"] => do
        let ctx : Lean4Lean.Replay.Context := {newConstants := env.constants.map₁}
        let (n, fresh) ← Lean4Lean.Replay.replay ctx
          (.empty `CatalanResult (stage₁ := false)) (some result)
        IO.println s!"Lean4Lean added {n} declarations"
        pure fresh
    | _ => throw (IO.userError "expected kernel or independent")
    for name in [source, result] do
      unless (← theoremType fresh name) == (← theoremType sol name) do
        throw (IO.userError s!"replay changed the theorem: {name}")
    IO.println s!"PASS {args.head!} {result}"
