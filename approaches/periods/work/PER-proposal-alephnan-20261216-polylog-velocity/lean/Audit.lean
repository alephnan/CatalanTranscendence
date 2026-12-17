/-
Statement and axiom report for the Mathlib-only library `CatalanVelocity`.

  lake build CatalanVelocity
  lake env lean Audit.lean

The recorded output is `logs/Audit.out`.
-/
import CatalanVelocity

open CatalanVelocity

#check @transcendental_of_derivation_ne_zero
#check @transcendental_of_le_constants
#check @li2_I_sub_li2_neg_I
#check @li2_I_add_li2_neg_I
#check @li2_I
#check @catalan_lower
#check @catalan_upper
#check @IsWeightTwoVelocityAtI.map_catalan
#check @IsWeightTwoVelocityAtI.map_pi
#check @IsWeightTwoVelocityAtI.transcendental_catalan
#check @IsWeightTwoVelocityAtI.transcendental_catalan_over_constants
#check @IsWeightTwoVelocityAtI.transcendental_catalan_over_algebraicClosure_adjoin_pi
#check @IsWeightTwoVelocityAtI.irrational_catalan_sub
#check @IsWeightTwoVelocityAtI.linearIndependent_one_pi_sq_catalan
#check @transcendental_catalan_of_weightTwoVelocity
#check @transcendental_catalan_series_of_velocity
#check @irrational_catalan_sub_of_weightTwoVelocity
#check @irrational_catalan_series_sub_of_velocity
#check @linearIndependent_one_pi_sq_catalan_of_weightTwoVelocity

#print axioms transcendental_of_derivation_ne_zero
#print axioms transcendental_of_le_constants
#print axioms li2_I_sub_li2_neg_I
#print axioms li2_I_add_li2_neg_I
#print axioms catalan_lower
#print axioms catalan_upper
#print axioms IsWeightTwoVelocityAtI.map_catalan
#print axioms IsWeightTwoVelocityAtI.map_pi
#print axioms IsWeightTwoVelocityAtI.transcendental_catalan_over_algebraicClosure_adjoin_pi
#print axioms transcendental_catalan_of_weightTwoVelocity
#print axioms transcendental_catalan_series_of_velocity
#print axioms irrational_catalan_sub_of_weightTwoVelocity
#print axioms irrational_catalan_series_sub_of_velocity
#print axioms linearIndependent_one_pi_sq_catalan_of_weightTwoVelocity
