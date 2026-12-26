import Approximation.Paths
import FixedLoop.Rigidity
import OAI.NumberTheory.Transcendence.Arith.Gauge.Minkowski
import OAI.NumberTheory.Transcendence.CurvePeriods.Approx.Rank
import OAI.NumberTheory.Transcendence.CurvePeriods.Boost.Transfer
import OAI.NumberTheory.Transcendence.CurvePeriods.Bridge.Assembly
import OAI.NumberTheory.Transcendence.CurvePeriods.Descent.Main
import OAI.NumberTheory.Transcendence.CurvePeriods.Frames.Proof
import OAI.NumberTheory.Transcendence.CurvePeriods.Geometry.BoxCount
import OAI.NumberTheory.Transcendence.CurvePeriods.Geometry.Integral
import OAI.NumberTheory.Transcendence.CurvePeriods.Geometry.Proof
import OAI.NumberTheory.Transcendence.CurvePeriods.Jets.Global
import OAI.NumberTheory.Transcendence.CurvePeriods.Loop.Proof
import OAI.NumberTheory.Transcendence.CurvePeriods.Projective.Integer
import OAI.NumberTheory.Transcendence.CurvePeriods.Projective.Proof
import OAI.NumberTheory.Transcendence.CurvePeriods.Reduction.Intensity
import OAI.NumberTheory.Transcendence.CurvePeriods.Seed.Trim
import OAI.NumberTheory.Transcendence.CurvePeriods.Swap.Jump

/-!
# The arithmetic input to the approximation results

Specialize the subspace argument to the real period field. This avoids
the separate applications to logarithms and transcendence of π.
The assembly adapts OpenAI's Proofs/PolynomialApproximation.lean and
Proofs/LogarithmIndependence.lean, with the real specialization from
CurvePeriods/Projective/Integer.lean at 0a7d702ba75db81ba09de7600adeefcd637588c1
(Apache-2.0, see OPENAI-LICENSE.txt).
-/

namespace FixedLoop.Approximation

open OAI.NumberTheory.Transcendence CurvePeriods

private theorem gate : GateKeyFromArm := by
  have := robustPrice
  have := Arith.TransferLaws.assemblyStep
  have := Tensor.Dual.Multiplicity.assemblyStep
  have := JetEstimate.assemblyStep
  have := Boost.Results.assemblyStep
  have := Seed.Results.assemblyStep
  exact GateKeyFromArm.assemblyStep
    (Bridge.KeyFromSwap.assemblyStep Bridge.KeyFromBridge.assemblyStep Bridge.SwapToBridge.assemblyStep)

local instance : Arith.Gauge.MinkowskiLaws.{0, 0} := Arith.Gauge.MinkowskiLaws.assemblyStep

/-- The integer-product inequality with only the real place. -/
theorem realSubspace : IQReal := by
  have := Arith.Gauge.ScalarCover.assemblyStep.{0}
  have := GeometryResults.assemblyStep
  have := Reduction.assemblyStep
  have projective := ProjectiveTheorem.assemblyStep generators Loop.ArcLeGate.assemblyStep
    gate FrameTransfer.assemblyStep
  -- Start with no finite places. Only the isometry ℝ → ℂ needs to be supplied.
  exact IntegerProduct.transfer (IntegerTheorem.assemblyStep projective ∅)
    (algebraMap ℝ ℂ) (norm_algebraMap' _) (fun _ hx => hx)
    (fun p => isEmptyElim p) (fun p => isEmptyElim p) (fun p => isEmptyElim p)

/-- This one list law supplies both univariate and multivariate estimates. -/
theorem periodLists : Approx.ListLaw PeriodReal := by
  have boxes : IntegralBoxTheorem := IntegralBoxTheorem.assemblyStep
    (AdelicBoxTheorem.assemblyStep PolygonTheorem.assemblyStep) IntegerEquivalence.assemblyStep
  exact Approx.ListsCore.assemblyStep _ (Approx.RankCore.assemblyStep boxes _ realSubspace)

end FixedLoop.Approximation
