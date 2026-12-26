import Catalan.Assembly
import FixedLoop.Transfer
import FixedLoop.Coefficients
import OAI.NumberTheory.Transcendence.Arith.Local.ModCyc

/-!
# The loop period is transcendental

The dyadic cyclotomic character gives a Galois element that scales the
loop entry τ = 2πi of the logarithm matrix by an integer c > 1. Any
rational polynomial vanishing at τ must then vanish at every τ cⁿ.
-/

namespace FixedLoop

open CatalanProof Matrix OAI.NumberTheory.Transcendence
open OAI.NumberTheory.Transcendence.Arith.Local

/-- The dyadic cyclotomic character takes the value 3 over ℚ. A positive
power of that automorphism fixes the number field ℚ(i). -/
private theorem exists_scaling :
    ∃ (g : GK gaussian) (c : ℕ), 1 < c ∧ (cycQ 2 g).val = (c : ℤ_[2]) := by
  have hu : IsUnit ((3 : ℕ) : ℤ_[2]) :=
    PadicInt.isUnit_iff.mpr (PadicInt.norm_natCast_eq_one_iff.mpr (by decide))
  obtain ⟨s, hs⟩ := cycQ_surjective 2 hu.unit
  obtain ⟨k, hk, _, hmem⟩ := Subgroup.exists_pow_mem_of_index_ne_zero
    (H := GK gaussian) Subgroup.FiniteIndex.index_ne_zero s
  refine ⟨⟨s ^ k, hmem⟩, 3 ^ k, one_lt_pow₀ (by decide) hk.ne', ?_⟩
  change (cycQ 2 (s ^ k)).val = ((3 ^ k : ℕ) : ℤ_[2])
  rw [map_pow, hs, Units.val_pow_eq_pow_val, hu.unit_spec, Nat.cast_pow]

/-- The finite Kummer matrices determine the first column integrally.
Only the cyclotomic entry survives the product with the first row. -/
private theorem scaled_loop (L : LogVertex principalLog) (e : ℤ_[2] →+* ℂ) (g : GK gaussian) :
    (L.V.P * GeneralLinearGroup.map (e.comp (ZHat.proj dyadicPrime)) (L.V.gal g)).val 0 0 =
      tau * e (cycQ 2 g).val := by
  have h00 : (L.V.gal g).val 0 0 = (cycHat g).val := by
    apply ZHat.eq_of_mod
    intro n hn
    rw [mod_cycHat]
    change (L.V.galMod n g).val 0 0 = _
    rw [L.action]
    rfl
  have h10 : (L.V.gal g).val 1 0 = 0 := by
    apply ZHat.eq_of_mod
    intro n hn
    rw [map_zero]
    change (L.V.galMod n g).val 1 0 = 0
    rw [L.action]
    rfl
  simp only [Units.val_mul, Matrix.mul_apply, Fin.sum_univ_two,
    GeneralLinearGroup.map_apply, RingHom.comp_apply, L.p00, h00, h10,
    map_zero, mul_zero, add_zero]
  exact congrArg (fun z : ℤ_[2] => tau * e z) (proj_cycHat dyadicPrime g)

/-- The cyclotomic orbit of τ proves transcendence of π using the same
qualitative transfer theorem as the Catalan argument. -/
theorem pi_of_log (d : LoopD.DQual) (L : LogVertex principalLog) :
    Transcendental ℚ Real.pi := by
  obtain ⟨g, c, hc, hg⟩ := exists_scaling
  obtain ⟨e⟩ := dyadic_embedding
  let x : Fin 2 × Fin 2 → ℂ := fun i => L.V.P.val i.1 i.2
  let y : ℕ → Fin 2 × Fin 2 → ℂ := fun n i =>
    (L.V.P * GeneralLinearGroup.map (e.comp (ZHat.proj dyadicPrime))
      (L.V.gal (g ^ n))).val i.1 i.2
  have hloop (n : ℕ) : y n (0, 0) = tau * (c : ℂ) ^ n := by
    unfold y
    rw [scaled_loop, Subgroup.coe_pow, map_pow, Units.val_pow_eq_pow_val, hg,
      map_pow, map_natCast]
  have h := transcendental_of_fixed_coordinate 0 (MvPolynomial.X (0, 0)) x y
    (fun f hf n => d.rat L.V L.ready L.cont f hf dyadicPrime e (g ^ n))
    (fun _ => by rw [map_zero, map_zero])
    (by
      intro a b hab
      simp only [MvPolynomial.aeval_X, hloop] at hab
      have hp := mul_left_cancel₀ tau_ne_zero hab
      exact Nat.pow_right_injective hc (by exact_mod_cast hp))
  rw [MvPolynomial.aeval_X] at h
  apply pi_of_loop
  change Transcendental ℚ tau
  rw [← L.p00]
  exact h.restrictScalars (algebraMap ℚ _).injective

end FixedLoop
