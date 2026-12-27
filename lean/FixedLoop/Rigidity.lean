import OAI.NumberTheory.Transcendence.Arith.Geometry.Transference
import OAI.NumberTheory.Transcendence.Compiler.Core.Pack
import OAI.NumberTheory.Transcendence.MixedTate.Kalman.Game
import OAI.NumberTheory.Transcendence.MixedTate.LoopD.Scales
import OAI.NumberTheory.Transcendence.MixedTate.LoopD.Transfer
import OAI.NumberTheory.Transcendence.Mobile.Transfer
import OAI.NumberTheory.Transcendence.Tensor.Diagonal.DiskPanel
import OAI.NumberTheory.Transcendence.Tensor.Diagonal.DiskRouting
import OAI.NumberTheory.Transcendence.Tensor.Diagonal.GrammarStep
import OAI.NumberTheory.Transcendence.Tensor.Diagonal.HostSimulate
import OAI.NumberTheory.Transcendence.Tensor.Diagonal.PatchFinish
import OAI.NumberTheory.Transcendence.Tensor.Diagonal.PhaseA
import OAI.NumberTheory.Transcendence.Tensor.Diagonal.PhaseBOutput
import OAI.NumberTheory.Transcendence.Tensor.Diagonal.SeparatorConstruction
import OAI.NumberTheory.Transcendence.Tensor.Diagonal.SeparatorMeso
import OAI.NumberTheory.Transcendence.Tensor.Diagonal.SeparatorNumeric
import OAI.NumberTheory.Transcendence.Tensor.Dual.Multiplicity
import OAI.NumberTheory.Transcendence.Tensor.Robust.Final
import OAI.NumberTheory.Transcendence.Tensor.Sensor.Core
import OAI.NumberTheory.Transcendence.Tensor.Sensor.Transfer
import OAI.NumberTheory.Transcendence.Tensor.Tropical.Crossing
import OAI.NumberTheory.Transcendence.Tensor.WireGeometry.Crossing
import OAI.NumberTheory.Transcendence.Tensor.WireGeometry.Kirsz

/-!
# Qualitative transfer for the period matrices

This is the deep arithmetic input. We use OpenAI's underlying proofs directly,
stopping at stability of polynomial relations. The assembly follows
`PadicLogarithms/Theorems.lean` and `Proofs/HoffmanBasis.lean` in openai/math
at 0a7d702ba75db81ba09de7600adeefcd637588c1 (Apache-2.0, see OPENAI-LICENSE.txt).
Neither collection of final theorems is imported.
-/

namespace FixedLoop

open OAI.NumberTheory.Transcendence
open Tensor Tensor.Diagonal

private theorem noCrossing : NoCrossing := by
  have := HasNames.assemblyStep
  have := HasPanelCert.assemblyStep
  have := HasOpenLift.assemblyStep
  have := SparseGenus.assemblyStep
  have := HasSeparator.assemblyStep
  have := Graded.Numeric.assemblyStep
  have := HasMeso.assemblyStep
  exact NoCrossing.assemblyStep Host.assemblyStep CrossingImpliesPatch.assemblyStep
    PatchImpliesCompression.assemblyStep CompressionImpliesPhaseA.assemblyStep Recut.assemblyStep

/-- Shared by the qualitative transfer and the optional subspace argument. -/
theorem robustPrice : RobustPrice := by
  have := noCrossing
  have := WireGeometry.PriceGeometry.assemblyStep
  have := WireGeometry.MetricResults.assemblyStep
  have := Tropical.assemblyStepBlock
  exact RobustPrice.assemblyStep

private theorem mobile : Mobile.MobilePrinciple := by
  have := robustPrice
  have := Arith.TransferLaws.assemblyStep
  have := Dual.LaurentMultiplicity.assemblyStep
  have := Sensor.SensorCore.assemblyStep
  -- Validity gives admissibility at each target, so the core already supplies its defender.
  have : Sensor.SensorPrinciple :=
    ⟨fun s h => (Sensor.SensorCore.core s h.admissible).defender h.admissible⟩
  have := Compiler.Principle.assemblyStep
  exact Mobile.MobilePrinciple.assemblyStep

/-- Right multiplication by a Galois action preserves polynomial relations on
a ready comparison matrix. The Catalan orbit uses the rational case. -/
theorem qualitativeTransfer [Drive.Closure] : LoopD.DQual :=
  LoopD.DQual.assemblyStep (LoopD.DRigid.assemblyStep LoopD.Engine.EngineScales.assemblyStep
    (LoopD.WorldLaw.assemblyStep mobile LoopD.WorldScales.assemblyStep)
    (MixedTate.Kalman.ControlLaw.assemblyStep MixedTate.Kalman.ReachLaw.assemblyStep))

end FixedLoop
