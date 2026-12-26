import ProofDependencies

/-! Print a theorem's transitive dependencies as TSV. See README.md for the Lake commands. -/

open Lean ProofAudit

/-- List reached declarations in a set of modules, or show just the references
from outside that set. Look up defining modules so private names count too. -/
private def listDeclarations (env : Kernel.Environment) (roots : Array Name)
    (prefixName : Name) (references : Bool) : IO Unit := do
  let names := env.header.moduleNames
  let selected := names.map prefixName.isPrefixOf
  let rows ← IO.mkRef (#[] : Array String)
  discard <| traceConstants env roots fun ci deps => do
    let n := ci.name
    let i := (← sourceIndex env n).toNat
    if selected[i]! then
      unless references do rows.modify (·.push s!"{names[i]!}\t{n}\t{kindOf ci}")
    else if references then
      for dep in deps do
        let j := (← sourceIndex env dep).toNat
        if selected[j]! then
          let some target := env.find? dep | throw (IO.userError s!"missing constant: {dep}")
          rows.modify (·.push s!"{names[i]!}\t{n}\t{names[j]!}\t{dep}\t{kindOf target}")
  IO.println (if references then
      "source_module\tsource_declaration\ttarget_module\ttarget_declaration\ttarget_kind"
    else "module\tdeclaration\tkind")
  for row in (← rows.get).qsort (· < ·) do IO.println row

unsafe def main (args : List String) : IO Unit := do
  let (filter, args) := match args with
    | "--from" :: name :: rest => (some (name.toName, false), rest)
    | "--references" :: name :: rest => (some (name.toName, true), rest)
    | _ => (none, args)
  let mod :: first :: rest := args
    | throw (IO.userError
        "usage: inspect.lean [--from PREFIX | --references PREFIX] MODULE THEOREM ...")
  initSearchPath (← findSysroot)
  withImportModules #[{module := mod.toName}] {} (trustLevel := 0) fun env => do
    let sol := env.toKernelEnv
    let roots := ((first :: rest).map String.toName).toArray
    match filter with
    | none => discard <| writeModules sol (← traceConstants sol roots) IO.println
    | some (name, refs) => listDeclarations sol roots name refs
