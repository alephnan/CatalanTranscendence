import FixedLoop.Core
import Lindemann

/-!
# Catalan's constant and π

`FixedLoop.Core` proves `catalan_transcendental` and its coefficient-field
strengthening. `Lindemann` proves transcendence of π independently.
Together they give algebraic independence.
-/

namespace CatalanTranscendence

open scoped CatalanSeries

private theorem independent :
    AlgebraicIndependent ℚ ![(Real.pi : ℂ), (G : ℂ)] :=
  FixedLoop.independent_complex pi_transcendental catalan_transcendental_over_qbar_pi

theorem pi_catalan_algebraicIndependent :
    AlgebraicIndependent ℚ ![Real.pi, G] :=
  FixedLoop.independent_real independent

theorem pi_catalan_algebraicIndependent_over_qbar :
    AlgebraicIndependent (algebraicClosure ℚ ℂ) ![(Real.pi : ℂ), (G : ℂ)] :=
  independent.algebraicClosure

theorem one_pi_sq_catalan_linearIndependent :
    LinearIndependent ℚ ![(1 : ℝ), Real.pi ^ 2, G] :=
  FixedLoop.independent_linear pi_catalan_algebraicIndependent

end CatalanTranscendence
