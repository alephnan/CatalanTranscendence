import Lean.Replay
import Lean4Lean.Replay

/-!
Compare the actual types to propositions built in an isolated Mathlib
environment. Check the meanings of their constants and the allowed
axioms transitively, then replay the union of the proof closures.
No proof, statement or Mathlib imports enter this executable at build time.
-/

open Lean

deriving instance BEq for InductiveVal, QuotKind, QuotVal, ConstantInfo

namespace ProofAudit

private def allowed := #[`propext, `Classical.choice, `Quot.sound]

private def theoremType (env : Kernel.Environment) (name : Name) : IO Expr := do
  let some (.thmInfo th) := env.find? name
    | throw (IO.userError s!"not a theorem: {name}")
  unless th.levelParams.isEmpty && !th.type.hasFVar && !th.type.hasMVar &&
      !th.type.hasLooseBVars do
    throw (IO.userError s!"open theorem: {name}")
  return th.type

/-- Follow values, including opaque proofs, and whole inductive families.
The additional implicit edges mirror the replay implementations. -/
def traceConstants (env : Kernel.Environment) (roots : Array Name) :
    IO (Std.HashMap Name ConstantInfo) := do
  let mut todo := roots
  let mut seen : Std.HashMap Name ConstantInfo := {}
  while let some n := todo.back? do
    todo := todo.pop
    if seen.contains n then continue
    let some ci := env.find? n | throw (IO.userError s!"missing constant: {n}")
    unless ci.name == n do throw (IO.userError s!"name mismatch: {n}")
    if ci.isUnsafe || ci.isPartial then throw (IO.userError s!"unsafe constant: {n}")
    if ci.isAxiom && !allowed.contains n then throw (IO.userError s!"unexpected axiom: {n}")
    seen := seen.insert n ci
    for dep in ci.getUsedConstantsAsSet do todo := todo.push dep
    if let .inductInfo val := ci then
      for dep in val.all do todo := todo.push dep
      for dep in val.ctors do todo := todo.push dep
    if let .quotInfo _ := ci then todo := todo.push `Eq
    if !seen.contains `String.ofList && ci.hasStrLit then
      todo := (todo.push `String.ofList).push `Char.ofNat
  return seen

private unsafe def compareStatements (sol : Kernel.Environment)
    (targets results : Array Name) : IO Unit := do
  withImportModules #[{module := `Specification}] {} (trustLevel := 0) fun spec => do
    let ref := spec.toKernelEnv
    let mut roots := allowed
    for suffix in targets, result in results do
      let n := Name.append `Expected suffix
      if (sol.find? n).isSome then throw (IO.userError s!"statement leaked: {n}")
      let some (.thmInfo th) := ref.find? n
        | throw (IO.userError s!"missing statement: {n}")
      let .forallE _ expected conclusion _ := th.type
        | throw (IO.userError s!"malformed statement: {n}")
      unless th.levelParams.isEmpty && conclusion == mkConst `True &&
          (← theoremType sol result) == expected do
        throw (IO.userError s!"wrong statement: {result}")
      for dep in expected.getUsedConstantsAsSet do roots := roots.push dep
      IO.println s!"Matched {result}"
    let meaning ← traceConstants ref roots
    for (n, ci) in meaning do
      unless sol.find? n == some ci do
        throw (IO.userError s!"changed statement dependency: {n}")
    IO.println s!"Matched {meaning.size} transitive declarations including the allowed axioms"

-- Retain the distinction between a string component and a numeric component of a name.
private def pieces : Name → List Json
  | .anonymous => []
  | .str n s => toJson s :: pieces n
  | .num n k => toJson k :: pieces n

private def kindOf : ConstantInfo → String
  | .axiomInfo _ => "axiom"
  | .defnInfo _ => "def"
  | .thmInfo _ => "thm"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quot"
  | .inductInfo _ => "types"
  | .ctorInfo _ => "ctors"
  | .recInfo _ => "recs"

/-- Match the replayed declarations against the imported ones. The kernel also
generates recursors for the inductive families even when no proof used them. -/
private def compareReplay (sol fresh : Kernel.Environment)
    (closure : Std.HashMap Name ConstantInfo) : IO Unit := do
  for (n, ci) in closure do
    unless fresh.find? n == some ci do
      throw (IO.userError s!"changed or missing declaration in replay: {n}")
  let file ← IO.FS.Handle.mk "/out/declarations.jsonl" .write
  let mut extras := 0
  for (n, ci) in fresh.constants do
    if !closure.contains n then
      let .recInfo r := ci | throw (IO.userError s!"unexpected declaration in replay: {n}")
      unless r.all.any closure.contains && sol.find? n == some ci do
        throw (IO.userError s!"unexpected recursor in replay: {n}")
      extras := extras + 1
    file.putStrLn (Json.arr #[toJson (kindOf ci), Json.arr (pieces n).reverse.toArray]).compress
  file.flush
  IO.println s!"Compared {closure.size} replayed declarations and {extras} additional recursors"

/-- Compare the named theorems to their isolated specifications, check the
proof dependencies and run one replay. The entry module fixes the list of
theorems and any additional checks on the proof strategy. -/
unsafe def run (solutionModule prefixName : Name) (targets : Array Name)
    (checkUses : Kernel.Environment → Std.HashMap Name ConstantInfo → IO Unit)
    (args : List String) : IO Unit := do
  let results := targets.map (Name.append prefixName)
  initSearchPath (← findSysroot)
  withImportModules #[{module := solutionModule}] {} (trustLevel := 0) fun env => do
    let sol := env.toKernelEnv
    compareStatements sol targets results
    let closure ← traceConstants sol results
    for n in allowed do
      unless closure.contains n do throw (IO.userError s!"expected axiom absent: {n}")
    checkUses sol closure
    IO.println s!"Audited {closure.size} declarations. Axioms {allowed}"
    (← IO.getStdout).flush
    let fresh ← match args with
    | ["kernel"] => (← mkEmptyEnvironment).toKernelEnv.replay closure
    | ["lean4lean"] => do
        let (count, fresh) ← Lean4Lean.Replay.replay {newConstants := closure}
          (.empty solutionModule (stage₁ := false))
        IO.println s!"Lean4Lean added {count} declarations"
        pure fresh
    | _ => throw (IO.userError "expected kernel or lean4lean")
    for n in results do
      unless (← theoremType fresh n) == (← theoremType sol n) do
        throw (IO.userError s!"replay changed the theorem: {n}")
    compareReplay sol fresh closure
    IO.println s!"PASS {args.head!} {results.size} theorems"

end ProofAudit
