import ProofAudit

open Lean ProofAudit

private def checkUses (_ : Kernel.Environment) (closure : Std.HashMap Name ConstantInfo) :
    IO Unit := do
  for n in [`CatalanTranscendence.catalan_hasSum,
      `CatalanTranscendence.catalan_aeval_ne_zero,
      `CatalanTranscendence.catalan_transcendental,
      `FixedLoop.transcendental_of_fixed_coordinate] do
    unless closure.contains n do throw (IO.userError s!"proof dependency absent: {n}")

unsafe def main (args : List String) : IO Unit :=
  ProofAudit.run `Examples.FiniteSums `CatalanTranscendence #[`catalan_finite_sums] checkUses args
