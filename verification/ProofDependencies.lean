import Lean.Replay

/-!
# Dependencies of a Lean proof

Shared by the interactive review tool and the isolated kernel checks.
Tracing declarations alone does not replay the proof.
-/

open Lean

namespace ProofAudit

def allowed := #[`propext, `Classical.choice, `Quot.sound]

/-- Use the same declaration kinds in review reports and replay manifests. -/
def kindOf : ConstantInfo → String
  | .axiomInfo _ => "axiom"
  | .defnInfo _ => "def"
  | .thmInfo _ => "thm"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quot"
  | .inductInfo _ => "types"
  | .ctorInfo _ => "ctors"
  | .recInfo _ => "recs"

/-- Follow values, including opaque proofs, and whole inductive families.
The additional implicit edges mirror the replay implementations. The optional
visitor receives direct references only, after all edges have been queued. -/
def traceConstants (env : Kernel.Environment) (roots : Array Name)
    (visit : ConstantInfo → NameSet → IO Unit := fun _ _ => pure ()) :
    IO (Std.HashMap Name ConstantInfo) := do
  let usesString (e : Expr) := (e.find? Expr.isStringLit).isSome
  let mut hasStrings := false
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
    let deps := ci.getUsedConstantsAsSet
    for dep in deps do todo := todo.push dep
    if let .inductInfo val := ci then
      for dep in val.all do todo := todo.push dep
      for dep in val.ctors do todo := todo.push dep
    if let .quotInfo _ := ci then todo := todo.push `Eq
    if !hasStrings &&
        (usesString ci.type || (ci.value? (allowOpaque := true)).any usesString) then
      hasStrings := true
      todo := (todo.push `String.ofList).push `Char.ofNat
    visit ci deps
  return seen

def sourceIndex (env : Kernel.Environment) (n : Name) : IO ModuleIdx := do
  let some i := env.const2ModIdx[n]?
    | throw (IO.userError s!"missing source module: {n}")
  return i

/-- Read one module name directly. `header.moduleNames` maps the entire import array. -/
def sourceModule (env : Kernel.Environment) (n : Name) : IO Name := do
  let i ← sourceIndex env n
  return env.header.modules[i.toNat]!.module

/-- Count all reached constants, including private declarations, by defining module.
A row with count zero records an import outside the proof closure. -/
def writeModules (env : Kernel.Environment) (closure : Std.HashMap Name ConstantInfo)
    (emit : String → IO Unit) : IO (Nat × Nat) := do
  let mut counts : Std.HashMap ModuleIdx Nat := {}
  for (n, _) in closure do
    let i ← sourceIndex env n
    counts := counts.insert i (counts.getD i 0 + 1)
  emit "module\tdeclarations"
  let mut imports := 0
  let mut used := 0
  for entry in env.header.modules, i in [:env.header.modules.size] do
    let name := entry.module
    let count := counts.getD i 0
    emit s!"{name}\t{count}"
    if (`OAI).isPrefixOf name then
      imports := imports + 1
      if count > 0 then used := used + 1
  return (used, imports)

end ProofAudit
