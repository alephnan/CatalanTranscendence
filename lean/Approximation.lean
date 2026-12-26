import Approximation.OneVariable
import CatalanTranscendence

/-!
# Simultaneous polynomial approximation of π and Catalan's constant

For a polynomial in two variables the sharp exponent uses algebraic
independence of the pair. The one-variable results do not need this step.
-/

namespace CatalanTranscendence

open Filter OAI.NumberTheory.Transcendence CurvePeriods
open scoped CatalanSeries

/-- In two variables the exponent is the number of monomials minus one. -/
theorem pi_catalan_polynomial_approximation (d : ℕ) (ε : ℝ) (hε : 0 < ε) :
    let w := (Nat.choose (2 + d) d : ℝ) - 1
    ∀ᶠ H : ℝ in atTop,
      (∀ P : MvPolynomial (Fin 2) ℤ, P ≠ 0 → P.totalDegree ≤ d →
        (⨆ j, ‖AddMonoidAlgebra.coeff P j‖) ≤ H →
        H ^ (-w - ε) ≤ |MvPolynomial.aeval ![Real.pi, G] P|) ∧
      ∃ P : MvPolynomial (Fin 2) ℤ, P ≠ 0 ∧ P.totalDegree ≤ d ∧
        (⨆ j, ‖AddMonoidAlgebra.coeff P j‖) ≤ H ∧
        |MvPolynomial.aeval ![Real.pi, G] P| ≤ H ^ (-w + ε) := by
  have both : ∀ i, ![Real.pi, G] i ∈ PeriodReal := by
    intro i
    fin_cases i
    · exact pi_mem_periodReal
    · exact catalan_mem_periodReal
  have h := FixedLoop.Approximation.periodLists.independentSupported _
    (Approx.MV.supportLE_nonempty (Fin 2) d) _ pi_catalan_algebraicIndependent both
  simp only [← Approx.MV.totalDegree_le, Approx.MV.supportLE_card, Fintype.card_fin] at h
  dsimp only
  filter_upwards [h.asymptotic ε hε] with H bounds
  obtain ⟨lo, P, ⟨hne, hdeg⟩, hheight, hhi⟩ := bounds
  exact ⟨fun Q hQ hQd hQH => lo Q ⟨hQ, hQd⟩ hQH, P, hne, hdeg, hheight, hhi⟩

end CatalanTranscendence
