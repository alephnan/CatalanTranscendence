import FixedLoop.CoverTransfer
import OAI.NumberTheory.Transcendence.Curves.Connectivity
import OAI.NumberTheory.Transcendence.Curves.Continuation.Conclusion
import OAI.NumberTheory.Transcendence.Curves.Cover.Descent
import OAI.NumberTheory.Transcendence.Curves.Cover.Perfect
import OAI.NumberTheory.Transcendence.Curves.Localization.Carrier
import OAI.NumberTheory.Transcendence.Curves.Localization.Packet
import OAI.NumberTheory.Transcendence.Curves.Localization.Trace
import OAI.NumberTheory.Transcendence.Curves.Paths.Cuts
import OAI.NumberTheory.Transcendence.Curves.Paths.Riemann
import OAI.NumberTheory.Transcendence.Curves.Paths.SheetBounds
import OAI.NumberTheory.Transcendence.Curves.Perfect
import OAI.NumberTheory.Transcendence.Curves.Taylor.SpectralProof
import OAI.NumberTheory.Transcendence.Curves.Taylor.WindowProof
import OAI.NumberTheory.Transcendence.Drive.Closure
import OAI.NumberTheory.Transcendence.Drive.Path

/-!
# The curve hypotheses for the two comparison blocks

Use the covering-space rank formula directly. This keeps the argument about
affine Betti cohomology out of the proof. The instances are scoped so that
importing the result leaves instance search in other developments alone.

The rank calculation and assembly adapt OpenAI's Curves/Paths/Affine.lean,
Proofs/CurvePeriodFoundations.lean and Proofs/ZetaAndExponentials.lean at
0a7d702ba75db81ba09de7600adeefcd637588c1 (Apache-2.0, see OPENAI-LICENSE.txt).
-/

namespace FixedLoop.Readiness

open OAI.NumberTheory.Transcendence Curves

/-- Each fiber away from the punctures has the degree of the cover. -/
scoped instance freeCover : FreeCover where
  basis_card {k} _ {L} A ι _ := by
    have avoids x := (A.proj ι x).property
    have op := (L.poles ι).finite_toSet.isClosed.isOpen_compl
    refine Bipartite.rank_cover (f := A.z) _ (A.isLocalHomeomorph_z ι).continuous avoids
      (.of_isCoveringMap_subtype op avoids (A.isCoveringMap ι))
      (fun z _ => A.finite_fiber ι z) _ ?_
    intro z hz
    change Nat.card (A.Fiber ι z) = _
    rw [Nat.card_eq_fintype_card]
    exact A.card_fiber (mt (L.mem_poles ..).mpr hz)

scoped instance coordinate : CurveCoord := CurveCoord.assemblyStep

scoped instance topology : CurveTopo := CurveTopo.assemblyStep

scoped instance freeLine : FreeLine := Bipartite.assemblyStepFreeLine

scoped instance perfect : Curves.Perfect := by
  have := PerfectCover.assemblyStep
  exact Curves.Perfect.assemblyStep

scoped instance components : CurveComponents := by
  have := Cover.Clopen.assemblyStep
  exact CurveComponents.assemblyStep

scoped instance proGalois : ProGalois := by
  have := Cover.RET.assemblyStep Kernel.SeparatorClaim.assemblyStep
  exact ProGalois.assemblyStep

scoped instance sheets : Cover.FrameSheets := Cover.FrameSheets.assemblyStep

scoped instance window : Cover.WindowKit := by
  have := Cover.SpectralKit.assemblyStep
  exact Cover.WindowKit.assemblyStep

theorem continuation : Continuation.ContinuationClaim := by
  have := Kernel.CarrierClaim.assemblyStep
  have := Kernel.KernelClaim.assemblyStep
  exact Continuation.ContinuationClaim.assemblyStep

scoped instance ready : CoverReady False :=
  Drive.Path.assemblyStepReadyQual CoverTransfer.transfer continuation

scoped instance closure : Drive.Closure := Drive.assemblyStepClosure

end FixedLoop.Readiness
