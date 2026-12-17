/-
Bridges from the statements of the OpenAI library to the Mathlib-only reduction.

`CatalanVelocityOAI.Statement`, `CatalanVelocityOAI.Bounds`, `CatalanVelocityOAI.Dirichlet` and
`CatalanVelocityOAI.Converse` import only light files of the OpenAI library.
`CatalanVelocityOAI.Velocity` (434-module statement cone) and `CatalanVelocityOAI.Closed`
(3,665-module proof cone) are separate targets and are not imported here.
-/
import CatalanVelocityOAI.Bounds
import CatalanVelocityOAI.Converse
import CatalanVelocityOAI.Dirichlet
import CatalanVelocityOAI.Statement
