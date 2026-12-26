import Examples.Character
import FixedLoop.Core

/-! Transfer the two transcendence results to the Dirichlet series at two. -/

namespace BetaTwo

open CatalanTranscendence

theorem L_two_transcendental_over_qbar_pi :
    Transcendental FixedLoop.piField (LSeries chi4 2) := by
  rw [L_two_eq]
  exact catalan_transcendental_over_qbar_pi

theorem L_two_transcendental : Transcendental ℚ (LSeries chi4 2) :=
  L_two_transcendental_over_qbar_pi.of_tower_top ℚ

theorem character_transcendental_over_qbar_pi :
    Transcendental FixedLoop.piField (LSeries (χ ·) 2) := by
  rw [character_L_two]
  exact catalan_transcendental_over_qbar_pi

theorem character_transcendental : Transcendental ℚ (LSeries (χ ·) 2) :=
  character_transcendental_over_qbar_pi.of_tower_top ℚ

end BetaTwo
