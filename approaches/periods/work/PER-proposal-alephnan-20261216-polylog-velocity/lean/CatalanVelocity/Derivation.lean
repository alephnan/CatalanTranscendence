/-
Catalan's constant from a weight-two polylogarithm velocity.

Part 1 (Mathlib only): a derivation that does not vanish at `z` witnesses that `z` is
transcendental over the base field, and over the whole field of constants of the derivation.
-/
import Mathlib.RingTheory.Derivation.Basic
import Mathlib.FieldTheory.Minpoly.Field
import Mathlib.FieldTheory.Separable
import Mathlib.FieldTheory.IntermediateField.Basic
import Mathlib.RingTheory.Algebraic.Integral
import Mathlib.FieldTheory.AlgebraicClosure

namespace CatalanVelocity

open Polynomial

variable {K L : Type*} [Field K] [Field L] [Algebra K L]

/-- In characteristic zero a `K`-derivation of `L` vanishes at every element that is algebraic
over `K`: apply it to the minimal polynomial, which is separable. -/
theorem derivation_eq_zero_of_isAlgebraic [CharZero K] (D : Derivation K L L) {z : L}
    (hz : IsAlgebraic K z) : D z = 0 := by
  have hint : IsIntegral K z := hz.isIntegral
  have hsep : (minpoly K z).Separable := (minpoly.irreducible hint).separable
  have h0 : D (aeval z (minpoly K z)) = 0 := by rw [minpoly.aeval, map_zero]
  rw [Derivation.map_aeval, smul_eq_mul] at h0
  rcases mul_eq_zero.mp h0 with h | h
  · exact absurd h (hsep.aeval_derivative_ne_zero (minpoly.aeval K z))
  · exact h

/-- **Derivation criterion.** If some `K`-derivation of `L` does not vanish at `z`, then `z` is
transcendental over `K`. -/
theorem transcendental_of_derivation_ne_zero [CharZero K] (D : Derivation K L L) {z : L}
    (hz : D z ≠ 0) : Transcendental K z :=
  fun halg => hz (derivation_eq_zero_of_isAlgebraic D halg)

/-- The field of constants `{z | D z = 0}` of a derivation, as an intermediate field. -/
def constants (D : Derivation K L L) : IntermediateField K L where
  carrier := {z | D z = 0}
  mul_mem' := by
    intro a b ha hb
    have ha' : D a = 0 := ha
    have hb' : D b = 0 := hb
    show D (a * b) = 0
    rw [D.leibniz, ha', hb', smul_zero, smul_zero, add_zero]
  add_mem' := by
    intro a b ha hb
    have ha' : D a = 0 := ha
    have hb' : D b = 0 := hb
    show D (a + b) = 0
    rw [map_add, ha', hb', add_zero]
  algebraMap_mem' := fun r => D.map_algebraMap r
  inv_mem' := by
    intro a ha
    have ha' : D a = 0 := ha
    show D a⁻¹ = 0
    rw [D.leibniz_inv, ha', smul_zero]

@[simp]
theorem mem_constants {D : Derivation K L L} {z : L} : z ∈ constants D ↔ D z = 0 :=
  Iff.rfl

/-- Every element of `L` that is algebraic over `K` is a constant of every `K`-derivation. -/
theorem algebraicClosure_le_constants [CharZero K] (D : Derivation K L L) :
    algebraicClosure K L ≤ constants D :=
  fun _ hz => derivation_eq_zero_of_isAlgebraic D (mem_algebraicClosure_iff.mp hz)

/-- A derivation is linear over every field of constants it kills. -/
def overField (D : Derivation K L L) (F : IntermediateField K L) (hF : F ≤ constants D) :
    Derivation F L L :=
  Derivation.mk'
    { toFun := fun x => D x
      map_add' := fun x y => map_add D x y
      map_smul' := fun c x => by
        have hc : D (c : L) = 0 := hF c.2
        show D (c • x) = c • D x
        rw [Algebra.smul_def, Algebra.smul_def, IntermediateField.algebraMap_apply, D.leibniz, hc,
          smul_zero, add_zero, smul_eq_mul] }
    (fun a b => D.leibniz a b)

@[simp]
theorem overField_apply (D : Derivation K L L) (F : IntermediateField K L)
    (hF : F ≤ constants D) (x : L) : overField D F hF x = D x :=
  rfl

/-- **Derivation criterion over constants.** If `D z ≠ 0`, then `z` is transcendental over every
intermediate field on which `D` vanishes. -/
theorem transcendental_of_le_constants [CharZero K] (D : Derivation K L L)
    {F : IntermediateField K L} (hF : F ≤ constants D) {z : L} (hz : D z ≠ 0) :
    Transcendental F z := by
  have : CharZero L := charZero_of_injective_algebraMap (algebraMap K L).injective
  exact transcendental_of_derivation_ne_zero (overField D F hF) hz

/-- If `D z ≠ 0`, then `z` is transcendental over the full field of constants of `D`. -/
theorem transcendental_over_constants [CharZero K] (D : Derivation K L L) {z : L}
    (hz : D z ≠ 0) : Transcendental (constants D) z :=
  transcendental_of_le_constants D le_rfl hz

end CatalanVelocity
