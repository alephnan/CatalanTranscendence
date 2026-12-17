/-
Bridges from the statements of the OpenAI library to the Mathlib-only reduction.

`CatalanVelocityOAI.Statement` and `CatalanVelocityOAI.Bounds` import only light definition files
of the OpenAI library.  `CatalanVelocityOAI.Velocity` (434-module statement cone) and
`CatalanVelocityOAI.Closed` (3,665-module proof cone) are separate targets and are not imported
here.
-/
import CatalanVelocityOAI.Bounds
import CatalanVelocityOAI.Statement
