# Scope, comparisons and evidence

Rafael Guevara requested the strongest available attack on
transcendence of Catalan's constant. This assignment addresses
M2. It asks whether one common polynomial can give signed small
forms for both periods after an exact logarithmic elimination
and simultaneous denominator clearing. The first falsifier
would be a loss of real decay in either the arithmetic correction
or the rounding needed for the two real signs.
The next decision is whether to seek relations among the remaining
three integer log coefficients on this common support.

OpenAI Codex, GPT-6, reasoning effort not exposed, one writer in
`PER-proposal-alephnan-20261212-reciprocal-pole`.
The round was budgeted for 05:50–06:50 UTC on December 12, 2026,
with the last quarter hour for checks and handoff.
The initial and refreshed canonical base was
`8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b`.
The full historical pin check used four additional commit objects
from a local checkout for the earlier packages under repair
in #157. None is used by this result.
The opening overlap check included #138, #143–144, #147,
#151–152, #154–158. The refresh included #159–160.
The other proposals mainly concern moment determinants or quadratic
rank tests. All five priority reviews await independent readers.

## Which part uses the Catalan integral?

If one just wants unrestricted integer log coefficients for a
given real value and available $q$, ordinary inhomogeneous
approximation is a natural control. For example, two consecutive
Legendre forms at $c=-80$ have nonzero determinant by their
Wronskian. To approximate $x$ by $A\log(81/80)+B$, solve over
the reals for the vector with log coefficient zero and constant
$x$ in this basis. Round both coordinates. With integral rows
$d_m K_m(c)$ and $d_{m+1}K_{m+1}(c)$, the log coefficient
error has upper rate $\ell_c+1$ and the real error upper rate
$1-\ell_c$ per $m$, where $\ell_c=\log|\lambda_c|$.
This argument applies to arbitrary $x$ and makes no use of
an integral for $G$.

The [main theorem](proof.md) controls a specified image over
the integers. It constructs $q$, supported on many prime divisors,
from the same nineteen Legendre degrees in *both* kernels. It
annihilates the $\sqrt3\log(2+\sqrt3)$ coefficient in this image
and clears both rational slots while retaining the prescribed
real sizes. No independent integer constants are added.
This common support and the two prime congruences are relevant
to an attempt at (3). The [supplement](reduction.md) allows
independent extra rows for the two integrals and gives explicit
degrees, multiplier bounds and final log scales. The reduction
itself is elementary approximation. We do not claim a new
approximation theorem for unrestricted real shifts.

A fixed $q$ and identical exact log coefficients would force
two sufficiently small outputs of the same type to agree,
since their difference is an integer. Choosing nearby targets
in (2) or (10) therefore cannot by itself give two different
real signs at an identical integer log vector.

## Predecessors

These are unreviewed comparisons. No conclusion of another
research package is assumed.

* [#158, theorem and arithmetic §2][outer] at
  58669cc69432629d98451ccaac65f0ce53c7c2dd fixes a real
  pole at 2 for every rational slope. The first elimination
  forces divisibility larger than the allowed cap for a
  specific Jacobi family. Here the pole is $-3$, the polynomial
  comes from a three-dimensional kernel calculation followed
  by sixteen exact differences, and the forced residue factors
  also improve the rational slots modulo primes.
* [#155, Theorems 1–2][six] at
  d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1 uses six Jacobi
  shifts with independent $G$ and $\pi^2$ columns before
  choosing a slope. It leaves the projection and nonvanishing
  conditions. Some elementary interval routines are adapted
  from that revision and justified again in [checks](checks.md).
  [#156, (3)][paths] at
  3bd2a9dde3ecf336ade8c648c70afb84d01650ea already has
  log-free two-path forms for a different fixed-shift test.
* [#160, rate check and theorem][fricke] at
  826738db8eb238961631ff70666bcc15f119d042 targets a prescribed
  rational slope via a cubic recurrence. Its projection has
  no logarithms and still requires strict nonvanishing.
  Here the two real values can be separated and signed on the
  indicated scales, with three logarithms left over.

## Literature controls and checks

**Source statement checked.** [Zudilin][z] and
[Krattenthaler–Rivoal][kr] study the arithmetic of hypergeometric
Catalan forms. [Eskandari][e] describes two families of period
integrals in $1,G$. [Elaissaoui–Guennoun][eg] analyze log-tangent
integrals, including shifted Legendre expansions.
[Zagier, part I][zag] gives the functional-equation context
for the dilogarithm. The [period calculations](periods.md)
include their own branch and constant checks.
For the prime number theorem see [Selberg (1.1)–(1.2)][pnt].
The log of the least common multiple differs from the log
prime sum by $O(\sqrt n\log n)$ from higher powers.
The comparisons did not locate this particular common
Legendre support, arithmetic correction and simultaneous sign
control. We make no priority claim.

The author performed the [exact self-checks](checks.md).
A second same-family Codex worker read the period formulas,
Legendre proof, arithmetic, reduction and primitive refinement
and requested the explicit prime-power step now in
[arithmetic §1](arithmetic.md#1-a-short-combination-killing-the-quadratic-logarithm).
That reading is advisory. Independent mathematical review and
a separate admission decision are still required.

[outer]: https://github.com/alephnan/CatalanTranscendence/blob/58669cc69432629d98451ccaac65f0ce53c7c2dd/approaches/periods/work/PER-proposal-alephnan-20261212-single-outer/proof.md
[six]: https://github.com/alephnan/CatalanTranscendence/blob/d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1/approaches/periods/work/PER-proposal-alephnan-20261212-multilift/rank.md
[paths]: https://github.com/alephnan/CatalanTranscendence/blob/3bd2a9dde3ecf336ade8c648c70afb84d01650ea/approaches/periods/work/PER-proposal-alephnan-20261212-jacobi-contours/proof.md
[fricke]: https://github.com/alephnan/CatalanTranscendence/blob/826738db8eb238961631ff70666bcc15f119d042/approaches/periods/work/PER-proposal-alephnan-20261212-cubic-transfer/proof.md
[z]: https://arxiv.org/abs/math/0210423
[kr]: https://arxiv.org/abs/0810.1927
[e]: https://arxiv.org/abs/2609.26308
[eg]: https://arxiv.org/pdf/1611.01274
[zag]: https://www.maths.dur.ac.uk/users/herbert.gangl/zagier_dilog.pdf#page=5
[pnt]: https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf#page=2
