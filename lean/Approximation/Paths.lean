import FixedLoop.Readiness
import OAI.NumberTheory.Transcendence.CurvePeriods.Armory.Path
import OAI.NumberTheory.Transcendence.Curves.Integrals.Piecewise
import OAI.NumberTheory.Transcendence.Curves.Paths.Spread
import OAI.NumberTheory.Transcendence.Curves.PeriodGeneration

/-!
# Generate curve periods one pointed cover at a time

Ordinary loops on covers generate the period field. Descend one cover
and its base point to a number field, then use the comparison rows of
its loop frame. This avoids simultaneous capture of finite sets of periods
and requires path bases only for covers.

The base change and comparison arguments adapt OpenAI's Curves/Capture.lean
and CurvePeriods/Armory/Path.lean at 0a7d702ba75db81ba09de7600adeefcd637588c1
(Apache-2.0, see OPENAI-LICENSE.txt).
-/

namespace FixedLoop.Approximation

open OAI.NumberTheory.Transcendence Curves CurvePeriods KaehlerDifferential
open scoped FixedLoop.Readiness

attribute [local instance] analyticCurve

/-- The de Rham basis supplies a common index set for all embeddings. -/
private theorem loopFrames {K : IntermediateField ℚ ℂ} [CurveConn]
    {L : Line K} (A : Cover L) (hA : GeoConn K A) (a : Sol (.id K) A) :
    ∃ (α : Type) (_ : Fintype α) (F : LoopFrames A α), F.x = a := by
  have := hA.connected
  obtain ⟨α, _, ⟨b⟩, -⟩ := FreeCover.basis_card A (algebraMap K ℂ)
  obtain ⟨ω, hω⟩ := b.exists_isFormBasis
  have paths (σ : K →+* ℂ) : Nonempty (PathBasis (A.Pt σ) α) := by
    obtain ⟨β, _, ⟨b'⟩, -⟩ := FreeCover.basis_card A σ
    obtain ⟨e⟩ := b'.indices_equiv hω.basis
    exact ⟨b'.reindex e⟩
  exact ⟨α, Fintype.ofFinite α, ⟨a, fun σ => (paths σ).some, ω, hω⟩, rfl⟩

theorem generators : ArcPrimitivesGenerate := by
  classical
  have := Cover.Clopen.assemblyStep
  have := CurveConn.assemblyStep
  have := IteratedComparison.assemblyStep
  refine OrdinaryLoopField.assemblyStep.lower _ ?_
  intro L _ B hB x hx n
  -- Descend the cover together with just this point.
  obtain ⟨p, hp⟩ := exists_extend_of_mem_range x (fun b => ⟨⟨_, hx b⟩, rfl⟩)
  have : NumberField (⊥ : IntermediateField ℚ ℂ) := NumberField.of_module_finite ℚ _
  obtain ⟨K, _, _, _, _, hK⟩ := Cover.spread_qbar (M := fun _ : Unit => L) (fun _ => B)
    (fun _ => Set.finite_empty) (fun _ => Set.finite_singleton p) Set.finite_empty ⊥
  obtain ⟨_, A, e, _, he⟩ := hK ()
  obtain ⟨a, ha⟩ := he p rfl
  let t : Sol (algebraMap qbar ℂ) B ≃ₜ Sol (algebraMap K ℂ) A := e.homeo rfl
  have hA := (CurveConn.iff_connected _ _).mpr (t.connectedSpace_iff.mp (hB.connected _))
  obtain ⟨α, _, F, hF⟩ := loopFrames A hA a
  -- Pull the basis back to the original cover.
  let := (inclQbar K).toRingHom.toAlgebra
  let := e.toRingHom.toAlgebra
  let := Algebra.compHom B (inclQbar K).toRingHom
  have hf := e.isChange
  have : IsScalarTower K qbar B := .of_algebraMap_eq fun _ => rfl
  have : IsScalarTower K A B := .of_algebraMap_eq fun a => (hf.commutes a).symm
  change IsChange (algebraMap K qbar) (algebraMap A B) at hf
  have : Algebra.IsPushout K qbar A B :=
    ⟨.of_equiv hf.tensorEquiv.toLinearEquiv (fun a => by simp)⟩
  let g := IsScalarTower.toAlgHom K A B
  refine ⟨α, inferInstance, fun i => omegaMapTo qbar g (F.ω i),
    (F.basis.baseChange g (HdR.isBaseChange ..)).span, ?_⟩
  intro γ w hw
  -- A row generates all integrals of that word over loops based at x.
  let c : C(Sol (algebraMap qbar ℂ) B, Sol (algebraMap K ℂ) A) := ⟨_, t.continuous⟩
  have ex : c x = F.x.extend (algebraMap K ℂ) := by
    rw [hF]
    exact Sol.ext fun d => (hp (e d)).symm.trans (congrArg Subtype.val (ha d).symm)
  have ew : w.map (fun i => omegaMapTo qbar g (F.ω i)) =
      (w.map F.ω).map (omegaMapTo qbar g) := (List.map_map ..).symm
  rw [ew, ← regularWord.mapTo γ g c (fun _ _ => rfl), ← regularWord.cast _ ex.symm ex.symm]
  refine ((F.b _).compGL_row_mem F.basis n _ _ ⟨w, hw⟩ _).mp ?_ _
  exact fun i => IntermediateField.subset_adjoin _ _
    (F.generates CoverTransfer.transfer Readiness.continuation n ⟨w, hw⟩ i)

end FixedLoop.Approximation
