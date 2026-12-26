import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! # Passing from the loop period to π and the algebraic numbers -/

noncomputable section
namespace FixedLoop

open Complex

abbrev piField := IntermediateField.adjoin ℚ
  ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {(Real.pi : ℂ)})

private theorem alg_I (R : Type) [CommRing R] [Nontrivial R] [Algebra R ℂ] :
    IsAlgebraic R I := by
  apply IsAlgebraic.of_pow (n := 2) (by decide)
  rw [I_sq]
  exact isAlgebraic_one.neg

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
    have h := hu.mul (h2.mul (alg_I R)).inv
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
  exact ht ((h4.mul (alg_I R)).mul hz')

theorem pi_of_loop (ht : Transcendental ℚ (2 * (Real.pi : ℂ) * I)) :
    Transcendental ℚ Real.pi := by
  intro h
  have h2 : IsAlgebraic ℚ (2 : ℂ) := isAlgebraic_natCast 2
  exact ht ((h2.mul h.algebraMap).mul (alg_I ℚ))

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
  let f : Fin 2 → Option (Fin 1) := ![some 0, none]
  have hf : Function.Injective f := by decide
  have he : (fun o : Option (Fin 1) => o.elim z x) ∘ f = ![(Real.pi : ℂ), z] := by
    funext i
    fin_cases i <;> rfl
  exact he ▸ h.comp f hf

theorem independent_real {z : ℝ} (h : AlgebraicIndependent ℚ ![(Real.pi : ℂ), (z : ℂ)]) :
    AlgebraicIndependent ℚ ![Real.pi, z] := by
  let f : ℝ →ₐ[ℚ] ℂ := { ofRealHom with commutes' := fun _ => by simp }
  have he : f ∘ ![Real.pi, z] = ![(Real.pi : ℂ), (z : ℂ)] := by
    funext i
    fin_cases i <;> rfl
  exact (f.algebraicIndependent_iff ofReal_injective).mp (he.symm ▸ h)

/-- If the relation polynomial vanishes identically, evaluating it at the
origin and the two unit vectors recovers the three zero coefficients. -/
theorem independent_linear {x z : ℝ} (h : AlgebraicIndependent ℚ ![x, z]) :
    LinearIndependent ℚ ![(1 : ℝ), x ^ 2, z] := by
  rw [Fintype.linearIndependent_iff]
  intro c hc
  let F : MvPolynomial (Fin 2) ℚ :=
    MvPolynomial.C (c 0) + MvPolynomial.C (c 1) * MvPolynomial.X 0 ^ 2 +
      MvPolynomial.C (c 2) * MvPolynomial.X 1
  have hF : F = 0 := by
    apply algebraicIndependent_iff.mp h
    simpa [F, Fin.sum_univ_three, Rat.smul_def] using hc
  have he (a b : ℚ) : c 0 + c 1 * a ^ 2 + c 2 * b = 0 := by
    simpa [F] using congrArg (MvPolynomial.aeval ![a, b]) hF
  have h0 : c 0 = 0 := by simpa using he 0 0
  have h1 : c 1 = 0 := by simpa [h0] using he 1 0
  have h2 : c 2 = 0 := by simpa [h0] using he 0 1
  intro i
  fin_cases i
  · exact h0
  · exact h1
  · exact h2

end FixedLoop
