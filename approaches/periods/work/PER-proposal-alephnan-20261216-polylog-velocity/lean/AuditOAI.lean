/-
Statement and axiom report for the bridge library `CatalanVelocityOAI` (targets `Statement`,
`Bounds`, `Dirichlet` and `Converse`), which imports light files of openai/math.

  lake build CatalanVelocityOAI
  lake env lean AuditOAI.lean

The recorded output is `logs/AuditOAI.out`.  The axiom lists cover the OpenAI declarations these
theorems use, in particular `hasSum_pathLi` and `FieldDerivation.derivation_of_independent`.
-/
import CatalanVelocityOAI

open CatalanVelocity

#print PolylogVelocityStatement
#print PolylogVelocityStatementTheorem
#check @OAI.NumberTheory.Transcendence.Curves.hasSum_pathLi
#check @pathLi_one_eq_li2
#check @pathLi_one_unitI
#check @pathLi_one_unitNegI
#check @isWeightTwoVelocityAtI_of_statement
#check @weightTwoVelocity_of_statement
#check @transcendental_catalan_of_statement
#check @irrational_catalan_sub_of_statement
#check @transcendental_catalan_over_qbar_pi_of_statement
#check @linearIndependent_one_pi_sq_catalan_of_statement
#check @oai_catalan_series_eq
#check @transcendental_catalan_of_dirichletBounds
#print OAI.NumberTheory.Transcendence.MixedTate.DirichletOver
#print OAI.NumberTheory.Transcendence.MixedTate.DirichletOverOne
#check @OAI.NumberTheory.Transcendence.MixedTate.DLIndex.catalan_val_eq
#check @oai_catalan_index_val_eq
#check @transcendental_catalan_over_F1_of_dirichletOverOne
#check @transcendental_catalan_of_dirichletOverOne
#check @OAI.NumberTheory.Transcendence.FieldDerivation.derivation_of_independent
#check @weightTwoVelocity_of_transcendental_over_adjoin_pi
#check @weightTwoVelocity_iff_transcendental_over_adjoin_pi
#check @velocity_iff_transcendental_catalan_series_over_adjoin_pi

#print axioms OAI.NumberTheory.Transcendence.Curves.hasSum_pathLi
#print axioms pathLi_one_eq_li2
#print axioms pathLi_one_unitI
#print axioms isWeightTwoVelocityAtI_of_statement
#print axioms transcendental_catalan_of_statement
#print axioms irrational_catalan_sub_of_statement
#print axioms transcendental_catalan_over_qbar_pi_of_statement
#print axioms linearIndependent_one_pi_sq_catalan_of_statement
#print axioms transcendental_catalan_of_dirichletBounds
#print axioms OAI.NumberTheory.Transcendence.MixedTate.DLIndex.catalan_val_eq
#print axioms oai_catalan_index_val_eq
#print axioms transcendental_catalan_over_F1_of_dirichletOverOne
#print axioms transcendental_catalan_of_dirichletOverOne
#print axioms OAI.NumberTheory.Transcendence.FieldDerivation.derivation_of_independent
#print axioms weightTwoVelocity_iff_transcendental_over_adjoin_pi
#print axioms velocity_iff_transcendental_catalan_series_over_adjoin_pi
