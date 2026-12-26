import Mathlib.Analysis.Complex.IsIntegral
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure

/-! # Passing from the loop period to π and the algebraic numbers -/

noncomputable section
namespace FixedLoop

open Complex

abbrev piField := IntermediateField.adjoin ℚ
  ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {(Real.pi : ℂ)})

/-- All the proposed coefficients are algebraic over ℚ[2πi]. This step
does not require the transcendence of π. -/
theorem unscale {z : ℂ}
    (ht : Transcendental (Algebra.adjoin ℚ {2 * (Real.pi : ℂ) * I}) (4 * I * z)) :
    Transcendental piField z := by
  let u : ℂ := 2 * Real.pi * I
  let R := Algebra.adjoin ℚ {u}
  have hu : IsAlgebraic R u := isAlgebraic_algebraMap (A := ℂ)
    (⟨u, Algebra.subset_adjoin rfl⟩ : R)
  have hπ : IsAlgebraic R (Real.pi : ℂ) := by
    have h2 : IsAlgebraic R (2 : ℂ) := isAlgebraic_natCast 2
    have h := hu.mul (h2.mul (isIntegral_I R).isAlgebraic).inv
    rwa [← div_eq_mul_inv, show u / (2 * I) = (Real.pi : ℂ) from
      (div_eq_iff (mul_ne_zero two_ne_zero I_ne_zero)).mpr (by unfold u; ring)] at h
  intro hz
  have hz' : IsAlgebraic R z := by
    refine IsAlgebraic.adjoin_of_forall_isAlgebraic ?_
      (IntermediateField.isAlgebraic_adjoin_iff.mp hz)
    rintro x ⟨hx, _⟩
    rcases hx with hx | hx
    · exact (mem_algebraicClosure_iff.mp hx).extendScalars (algebraMap ℚ R).injective
    · rw [Set.mem_singleton_iff] at hx
      exact hx.symm ▸ hπ
  have h4 : IsAlgebraic R (4 : ℂ) := isAlgebraic_natCast 4
  exact ht ((h4.mul (isIntegral_I R).isAlgebraic).mul hz')

/-- A rational multiple of π² can be subtracted without leaving the
transcendental numbers. -/
theorem shift {z : ℝ} (hz : Transcendental piField (z : ℂ)) (c : ℚ) :
    Transcendental ℚ (z - c * Real.pi ^ 2) := by
  intro h
  apply hz
  have hp : (Real.pi : ℂ) ∈ piField := IntermediateField.subset_adjoin ℚ _ (Or.inr rfl)
  have ha : IsAlgebraic piField (Real.pi : ℂ) :=
    isAlgebraic_algebraMap (A := ℂ) (⟨_, hp⟩ : piField)
  have hb : IsAlgebraic ℚ ((z - c * Real.pi ^ 2 : ℝ) : ℂ) := h.algebraMap
  push_cast at hb
  simpa using (hb.tower_top piField).add ((isAlgebraic_ratCast piField c).mul (ha.pow 2))

/-- Extend the one-element family π by a value transcendental over ℚ[π],
then put the two coordinates in the order π, z. -/
theorem independent_complex {z : ℂ} (hπ : Transcendental ℚ Real.pi)
    (hz : Transcendental piField z) :
    AlgebraicIndependent ℚ ![(Real.pi : ℂ), z] := by
  let x : Fin 1 → ℂ := ![(Real.pi : ℂ)]
  have h₀ : AlgebraicIndependent ℚ x :=
    algebraicIndependent_iff_transcendental.mpr
      ((transcendental_algebraMap_iff (algebraMap ℝ ℂ).injective).mpr hπ)
  have hx : Transcendental (Algebra.adjoin ℚ (Set.range x)) z := by
    apply (IntermediateField.transcendental_adjoin_iff.mp hz).of_tower_top_of_subalgebra_le
    apply Algebra.adjoin_mono
    rintro _ ⟨i, rfl⟩
    fin_cases i
    exact Or.inr rfl
  have h := (h₀.option_iff_transcendental z).mpr hx
  have hi := h.comp ![some 0, none] (by decide)
  rwa [← FinVec.map_eq] at hi

theorem independent_real {z : ℝ} (h : AlgebraicIndependent ℚ ![(Real.pi : ℂ), (z : ℂ)]) :
    AlgebraicIndependent ℚ ![Real.pi, z] := by
  let f : ℝ →ₐ[ℚ] ℂ := { ofRealHom with commutes' := fun _ => by simp }
  apply AlgebraicIndependent.of_comp f
  rw [← FinVec.map_eq]
  exact h

open MvPolynomial in
/-- Distinct monomials remain linearly independent under evaluation. -/
theorem independent_linear {x z : ℝ} (h : AlgebraicIndependent ℚ ![x, z]) :
    LinearIndependent ℚ ![(1 : ℝ), x ^ 2, z] := by
  let m : Fin 3 → (Fin 2 →₀ ℕ) := ![0, Finsupp.single 0 2, Finsupp.single 1 1]
  have hm : Function.Injective m := by
    intro i j
    fin_cases i <;> fin_cases j <;>
      simp [m, Finsupp.single_eq_single_iff, eq_comm (a := (0 : Fin 2 →₀ ℕ))]
  have he := ((basisMonomials _ ℚ).linearIndependent.comp m hm).map'
    (aeval ![x, z]).toLinearMap (LinearMap.ker_eq_bot.mpr h)
  convert! he using 1
  funext i
  fin_cases i <;> simp [m, ← X_pow_eq_monomial]

end FixedLoop
