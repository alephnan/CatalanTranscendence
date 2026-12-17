/-
Statement and axiom report for the bridge library `CatalanVelocityOAI` (targets `Statement` and
`Bounds`), which imports light definition files of openai/math.

  lake build CatalanVelocityOAI
  lake env lean AuditOAI.lean

The recorded output is `logs/AuditOAI.out`.  The axiom lists cover the OpenAI declarations these
theorems use, in particular `hasSum_pathLi`.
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
#check @oai_catalan_series_eq
#check @transcendental_catalan_of_dirichletBounds

#print axioms OAI.NumberTheory.Transcendence.Curves.hasSum_pathLi
#print axioms pathLi_one_eq_li2
#print axioms pathLi_one_unitI
#print axioms isWeightTwoVelocityAtI_of_statement
#print axioms transcendental_catalan_of_statement
#print axioms irrational_catalan_sub_of_statement
#print axioms transcendental_catalan_of_dirichletBounds
