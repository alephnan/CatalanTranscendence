/-
Bridge 1: the statement of OpenAI's polylogarithm velocity theorem implies the weight-two velocity
hypothesis, hence the transcendence of Catalan's constant.

OpenAI's structure `PolylogVelocity` lives in
`OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Velocity.lean` of openai/math at commit
`d8a83e95f2784780115951f4e26343f0de305676`.  That file also contains a proof step, so importing it
pulls in 434 modules.  Everything the *statement* mentions is defined in much smaller files:

* `F1`        in `MixedTate/OneField.lean`,
* `mzvField`  in `MixedTate/MZVField.lean`,
* `pathLi`    in `Curves/Integrals/LiStep.lean`, identified with the polylogarithm series by
  `hasSum_pathLi` in `MixedTate/Dirichlet/Li.lean`,
* `CDer`, `CDer.constField` in `Shared/CDer.lean`, `GalC` in `Groups/Affine/Defs.lean`,
  `qbar` in `Basic.lean`.

This file imports only those.  `PolylogVelocityStatement` below repeats the three fields of
OpenAI's structure character for character (the package's `replay.py` compares the texts), over
OpenAI's own definitions.  `CatalanVelocityOAI.Velocity` then needs one projection to pass from
OpenAI's structure to this copy.
-/
import OAI.NumberTheory.Transcendence.MixedTate.Dirichlet.Li
import OAI.NumberTheory.Transcendence.MixedTate.OneField
import OAI.NumberTheory.Transcendence.MixedTate.MZVField
import OAI.NumberTheory.Transcendence.Shared.CDer
import OAI.NumberTheory.Transcendence.Groups.Affine.Defs
import CatalanVelocity.Main

namespace CatalanVelocity

open Complex
open OAI.NumberTheory.Transcendence
open OAI.NumberTheory.Transcendence.MixedTate
open OAI.NumberTheory.Transcendence.Curves
open OAI.NumberTheory.Transcendence.Groups
open scoped ComplexConjugate

/-- Copy of OpenAI's `PolylogVelocity`: a family of derivations for weight `k`, indexed by all
field automorphisms of `ℂ`.  The three fields are those of the original, verbatim. -/
structure PolylogVelocityStatement (k : ℕ) (V : GalC → CDer) : Prop where
  one (σ) : F1 ≤ (V σ).constField
  mzv (σ τ) : mzvField ≤ (V σ - V τ).constField
  formula (σ : GalC) (d : ℕ) {ξ η : ℂˣ} (he : σ ξ = η)
      (hq : ξ.val ∈ qbar) (ho : IsOfFinOrder ξ) :
    V σ (pathLi d ξ) =
      if d+1 = k then 2 * (d+1 : ℂ) *
        (pathLi d η - (-1 : ℂ)^(d+1) * conj (pathLi d η)) else 0

/-- Copy of OpenAI's `PolylogVelocityTheorem`. -/
def PolylogVelocityStatementTheorem : Prop :=
  ∀ k, 2 ≤ k → ∃ V, PolylogVelocityStatement k V

/-- OpenAI's depth-one path coefficient of weight two is the dilogarithm series on the closed unit
disc.  This is OpenAI's `hasSum_pathLi` at `d = 1`. -/
theorem pathLi_one_eq_li2 {ξ : ℂˣ} (hξ : ‖(ξ : ℂ)‖ ≤ 1) : pathLi 1 ξ = li2 (ξ : ℂ) := by
  have hs : HasSum (fun k : ℕ => (ξ : ℂ) ^ k / (k : ℂ) ^ (1 + 1)) (pathLi 1 ξ) :=
    hasSum_pathLi hξ 1 one_pos
  exact hs.tsum_eq.symm

/-- The unit `i` of `ℂ`. -/
noncomputable def unitI : ℂˣ := Units.mk0 I I_ne_zero

/-- The unit `-i` of `ℂ`. -/
noncomputable def unitNegI : ℂˣ := Units.mk0 (-I) (neg_ne_zero.mpr I_ne_zero)

theorem isAlgebraic_I : IsAlgebraic ℚ I := by
  refine ⟨Polynomial.X ^ 2 + 1, ?_, ?_⟩
  · intro h
    have h2 := congrArg (Polynomial.eval (0 : ℚ)) h
    simp at h2
  · simp

theorem I_mem_qbar : (unitI : ℂ) ∈ qbar :=
  mem_algebraicClosure_iff.mpr isAlgebraic_I

theorem neg_I_mem_qbar : (unitNegI : ℂ) ∈ qbar :=
  neg_mem (s := qbar) I_mem_qbar

theorem isOfFinOrder_unitI : IsOfFinOrder unitI := by
  rw [isOfFinOrder_iff_pow_eq_one]
  refine ⟨4, by norm_num, ?_⟩
  ext
  simp [unitI, I_pow_four]

theorem isOfFinOrder_unitNegI : IsOfFinOrder unitNegI := by
  rw [isOfFinOrder_iff_pow_eq_one]
  refine ⟨4, by norm_num, ?_⟩
  have h4 : (-I : ℂ) ^ 4 = 1 := by rw [Even.neg_pow ⟨2, rfl⟩, I_pow_four]
  ext
  simp [unitNegI, h4]

/-- **Bridge.** The identity member of a weight-two polylogarithm velocity family satisfies the
two equations used by the reduction.  Only the field `formula` is used, at `σ = id`, `d = 1` and
`ξ = η = ±i`. -/
theorem isWeightTwoVelocityAtI_of_statement {V : GalC → CDer} (hV : PolylogVelocityStatement 2 V) :
    IsWeightTwoVelocityAtI (V (RingEquiv.refl ℂ)) := by
  constructor
  · have h := hV.formula (RingEquiv.refl ℂ) 1 (ξ := unitI) (η := unitI) rfl I_mem_qbar
      isOfFinOrder_unitI
    simp only [Nat.reduceAdd, ↓reduceIte] at h
    rw [pathLi_one_eq_li2 (by simp [unitI])] at h
    have hI : ((unitI : ℂˣ) : ℂ) = I := rfl
    rw [hI] at h
    rw [h]
    norm_num
  · have h := hV.formula (RingEquiv.refl ℂ) 1 (ξ := unitNegI) (η := unitNegI) rfl neg_I_mem_qbar
      isOfFinOrder_unitNegI
    simp only [Nat.reduceAdd, ↓reduceIte] at h
    rw [pathLi_one_eq_li2 (by simp [unitNegI])] at h
    have hI : ((unitNegI : ℂˣ) : ℂ) = -I := rfl
    rw [hI] at h
    rw [h]
    norm_num

/-- The specialization is not vacuous: OpenAI's path coefficient at `i` is `-π²/48 + i G`. -/
theorem pathLi_one_unitI :
    pathLi 1 unitI = -((Real.pi : ℂ) ^ 2) / 48 + I * (catalan : ℂ) := by
  rw [pathLi_one_eq_li2 (by simp [unitI])]
  exact li2_I

/-- OpenAI's path coefficient at `-i` is `-π²/48 - i G`. -/
theorem pathLi_one_unitNegI :
    pathLi 1 unitNegI = -((Real.pi : ℂ) ^ 2) / 48 - I * (catalan : ℂ) := by
  rw [pathLi_one_eq_li2 (by simp [unitNegI])]
  exact li2_neg_I

/-- The velocity statement implies the hypothesis of the reduction. -/
theorem weightTwoVelocity_of_statement (h : PolylogVelocityStatementTheorem) :
    WeightTwoVelocity := by
  obtain ⟨V, hV⟩ := h 2 le_rfl
  exact ⟨V (RingEquiv.refl ℂ), isWeightTwoVelocityAtI_of_statement hV⟩

/-- **Catalan's constant is transcendental, given the velocity statement.**  The conclusion is
stated with Mathlib definitions only. -/
theorem transcendental_catalan_of_statement (h : PolylogVelocityStatementTheorem) :
    Transcendental ℚ (∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) :=
  transcendental_catalan_of_weightTwoVelocity (weightTwoVelocity_of_statement h)

/-- Slope form: no rational relation `G = r + c π²`, given the velocity statement. -/
theorem irrational_catalan_sub_of_statement (h : PolylogVelocityStatementTheorem) (c : ℚ) :
    Irrational ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2) - c * Real.pi ^ 2) :=
  irrational_catalan_sub_of_weightTwoVelocity (weightTwoVelocity_of_statement h) c

/-- Transcendence over `ℚ̄(π)`, the field generated over `ℚ` by all algebraic numbers and `π`,
given the velocity statement.  The conclusion is stated with Mathlib definitions only. -/
theorem transcendental_catalan_over_qbar_pi_of_statement (h : PolylogVelocityStatementTheorem) :
    Transcendental
      (IntermediateField.adjoin ℚ ((algebraicClosure ℚ ℂ : Set ℂ) ∪ {((Real.pi : ℝ) : ℂ)}))
      ((∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2 : ℝ) : ℂ) :=
  transcendental_catalan_over_qbar_pi_of_weightTwoVelocity (weightTwoVelocity_of_statement h)

/-- `1, π², G` are linearly independent over `ℚ`, given the velocity statement and the classical
irrationality of `π²`. -/
theorem linearIndependent_one_pi_sq_catalan_of_statement (h : PolylogVelocityStatementTheorem)
    (hπ : Irrational (Real.pi ^ 2)) :
    LinearIndependent ℚ
      ![(1 : ℝ), Real.pi ^ 2, ∑' j : ℕ, (-1 : ℝ) ^ j / ((2 * j + 1 : ℕ) : ℝ) ^ 2] :=
  linearIndependent_one_pi_sq_catalan_of_weightTwoVelocity (weightTwoVelocity_of_statement h) hπ

end CatalanVelocity
