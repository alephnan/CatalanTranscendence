import Examples.Dirichlet
import Examples.FiniteSums
import Examples.NearFraction
import Lean

/-! Keep diagnostics out of the examples. Check even the private supporting lemmas. -/

open Lean

run_cmd do
  let header := (← getEnv).header
  for name in header.moduleNames, data in header.moduleData do
    if !(`Examples).isPrefixOf name then continue
    let mut checked : Nat := 0
    for ci in data.constants do
      if ci.isAxiom then throwError "unexpected axiom {ci.name}"
      if !ci.isTheorem then continue
      for a in ← collectAxioms ci.name do
        unless #[`propext, `Classical.choice, `Quot.sound].contains a do
          throwError "{ci.name} uses unexpected axiom {a}"
      checked := checked + 1
    logInfo m!"{name} checked {checked} theorems"
