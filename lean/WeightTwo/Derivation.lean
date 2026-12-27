import Mathlib.Algebra.Module.LinearMap.Rat
import Mathlib.Algebra.TrivSqZeroExt.Ideal
import Mathlib.RingTheory.Smooth.Field

/-!
# A derivation with one prescribed value

For a transcendental element z over K, send z to z + vε in the dual
numbers, fixing K. Formal smoothness extends this map from K[z] to the
ambient field. Its ε-coordinate is the required derivation.

The smoothness argument specializes OpenAI's Shared/FieldDerivation.lean
at 0a7d702ba75db81ba09de7600adeefcd637588c1 (Apache-2.0, see OPENAI-LICENSE.txt).
Here one polynomial generator suffices, and the proof imports only Mathlib.
-/

namespace WeightTwo

open Polynomial
open scoped IntermediateField.algebraAdjoinAdjoin

variable {K E : Type*} [Field K] [Field E] [Algebra K E] [CharZero E]

private theorem smooth_over_adjoin (K : Type*) [Field K] [Algebra K E] (z : E) :
    Algebra.FormallySmooth (Algebra.adjoin K {z}) E := by
  let A := Algebra.adjoin K {z}
  let L := IntermediateField.adjoin K {z}
  have : Algebra.FormallySmooth A L := .of_isLocalization (nonZeroDivisors A)
  have : Algebra.FormallySmooth L E := by
    obtain ⟨ι, x, hx⟩ := exists_isTranscendenceBasis' L E
    have := hx.isAlgebraic_field
    exact .of_algebraicIndependent_of_isSeparable hx.1
  exact .comp A L E

/-- Prescribe a derivative at a single transcendental element, with K constant. -/
theorem exists_derivation {z : E} (hz : Transcendental K z) (v : E) :
    ∃ D : Derivation ℚ E E, D z = v ∧ ∀ k : K, D (algebraMap K E k) = 0 := by
  let A := Algebra.adjoin K {z}
  let gen : A := ⟨z, Algebra.self_mem_adjoin_singleton K z⟩
  let ev := aeval (R := K) (A := TrivSqZeroExt E E) (z, v)
  let q := ev.comp (algEquivOfTranscendental K z hz).symm.toAlgHom
  have qz : q gen = (z, v) :=
    (congrArg ev (algEquivOfTranscendental_symm_gen K z hz)).trans (aeval_X _)
  have section_eq : (TrivSqZeroExt.fstHom K E E).comp q = A.val := by
    apply AlgHom.adjoin_ext
    rintro _ rfl
    exact congrArg TrivSqZeroExt.fst qz
  let : Algebra A (TrivSqZeroExt E E) := q.toRingHom.toAlgebra
  let π : TrivSqZeroExt E E →ₐ[A] E :=
    { (TrivSqZeroExt.fstHom K E E).toRingHom with
      commutes' := fun a => DFunLike.congr_fun section_eq a }
  have surj : Function.Surjective π := fun x => ⟨(x, 0), rfl⟩
  have nil : IsNilpotent (RingHom.ker π) := ⟨2, TrivSqZeroExt.kerIdeal_sq E E⟩
  have : Algebra.FormallySmooth A E := smooth_over_adjoin K z
  let f := Algebra.FormallySmooth.liftOfSurjective (AlgHom.id A E) π surj nil
  have fst (a : E) : (f a).fst = a :=
    Algebra.FormallySmooth.liftOfSurjective_apply _ π surj nil a
  have lift (a : A) : f a.val = q a := f.commutes a
  let d := (TrivSqZeroExt.sndHom E E).toAddMonoidHom.comp f.toAddMonoidHom
  have rule (a b : E) : d.toRatLinearMap (a * b) =
      a • d.toRatLinearMap b + b • d.toRatLinearMap a := by
    change (f (a * b)).snd = a • (f b).snd + b • (f a).snd
    simp [TrivSqZeroExt.snd_mul, fst, smul_eq_mul, mul_comm]
  refine ⟨Derivation.mk' d.toRatLinearMap rule, congrArg TrivSqZeroExt.snd ((lift gen).trans qz), ?_⟩
  intro k
  exact congrArg TrivSqZeroExt.snd ((lift (algebraMap K A k)).trans (q.commutes k))

end WeightTwo
