import FixedLoop.Series
import upstream.ArcPath
import OAI.NumberTheory.Transcendence.Curves.Connectivity
import OAI.NumberTheory.Transcendence.Curves.PeriodBasic

/-! Membership of the alternating series in OpenAI's curve period field.
This argument uses the two analytic paths, separately from the transfer theorem. -/

namespace CatalanTranscendence

open CatalanProof Complex OAI.NumberTheory.Transcendence Curves

open scoped CatalanSeries

local instance : CurveCoord := CurveCoord.assemblyStep
local instance : CurveTopo := CurveTopo.assemblyStep
local instance : IteratedComparison := IteratedComparison.assemblyStep

/-- The inner form dz/(1-z) is the negative of the standard pole form at 1. -/
private theorem arc_word_mem_periodField (hi : I ∈ qbar) :
    CatalanProof.wordIntegral 1 ∈ periodField := by
  have hp (a : Bool) : complexPoles a ∈ qbar := by
    cases a
    · rw [complexPoles_zero]
      exact qbar.zero_mem
    · rw [complexPoles_one]
      exact qbar.one_mem
  have hx : (arcPt (-1) : ℂ) ∈ qbar := by
    change arc (-1) ∈ qbar
    rw [arc_left]
    exact qbar.neg_mem hi
  have hy : (arcPt 1 : ℂ) ∈ qbar := by
    change arc 1 ∈ qbar
    rw [arc_right]
    exact hi
  have h := poleHolonomy_period hp hx hy (.mk arcPath) [false, true]
  have he := iteratedIntegral_smul (.mk arcPath) [ArcPath.beta] (-1)
    (poleForm complexPoles true) []
  rw [← ArcPath.integrals.2.2]
  simp only [List.cons_append, List.nil_append, neg_one_smul, neg_one_mul] at he
  rw [ArcPath.alpha, he]
  exact periodField.neg_mem (by simpa [poleHolonomy, holonomy_apply, ArcPath.beta] using h)

/-- The actual real series, cast into the complex numbers. -/
theorem catalan_mem_periodField : (G : ℂ) ∈ Curves.periodField := by
  have hi : I ∈ qbar := nf_le_qbar gaussian gaussian_i
  have hi' : I ∈ periodField := qbar_subset_periodField hi
  have ht : tau ∈ periodField := by
    apply log_mem_periodField
    rw [tau, Complex.exp_two_pi_mul_I]
    exact qbar.one_mem
  have hl : logPoint ∈ periodField := by
    apply log_mem_periodField
    rw [logPoint, Complex.exp_log one_add_i_ne_zero]
    exact qbar.add_mem qbar.one_mem hi
  have hw := arc_word_mem_periodField hi
  have he : (G : ℂ) = (2 * CatalanProof.wordIntegral 1 - tau * logPoint) / (4 * I) := by
    rw [catalan_eq_real_denominators]
    change (CatalanProof.G : ℂ) = _
    rw [catalan_integral_identity, mul_div_cancel_left₀ _ (mul_ne_zero (by norm_num) I_ne_zero)]
  rw [he]
  exact div_mem (sub_mem (mul_mem (by simp) hw) (mul_mem ht hl)) (mul_mem (by simp) hi')

end CatalanTranscendence
