import Lindemann.Conjugates
import Lindemann.Estimate
import Mathlib.Analysis.Complex.IsIntegral
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.FieldTheory.AlgebraicClosure

/-!
# Transcendence of π

For an algebraic a with exp a = −1, expand the vanishing product over its
conjugates. The resulting sum is impossible by the exponential approximation
in Mathlib's analytic part of Lindemann–Weierstrass. Apply this to πi.
-/

namespace Lindemann

open Complex

/-- No algebraic number has exponential −1. -/
theorem transcendental_of_exp_eq_neg_one {z : ℂ} (hz : exp z = -1) :
    Transcendental ℚ z := by
  intro h
  let K := algebraicClosure ℚ ℂ
  let a : K := ⟨z, mem_algebraicClosure_iff.mpr h⟩
  obtain ⟨s, x, m, hm, hx, hsum, fixed⟩ := conjugate_sums K a hz
  refine exp_sum_ne_neg_nat (s := s) (x := fun i => (x i : ℂ)) ?_
    (clear_denominators K s x fixed) hm hsum
  intro i hi
  exact ⟨(IsFractionRing.isAlgebraic_iff ℤ ℚ ℂ).mpr
    (mem_algebraicClosure_iff.mp (x i).property), fun he => hx i hi (Subtype.ext he)⟩

end Lindemann

namespace CatalanTranscendence

open Complex

/-- The identity exp(πi) = −1 rules out algebraicity of π. -/
theorem pi_transcendental : Transcendental ℚ Real.pi := by
  intro h
  exact Lindemann.transcendental_of_exp_eq_neg_one exp_pi_mul_I
    (h.algebraMap.mul (isIntegral_I ℚ).isAlgebraic)

end CatalanTranscendence
