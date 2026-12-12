# Scope and comparisons

Rafael Guevara requested a best effort on transcendence of
$G=L(2,\chi_{-4})$. The assigned M2 question here is whether
moving a pair of Jacobi integrals to one **real** outer pole
can remove a directional constraint on the slope while
proving nonvanishing at the required scale. The first
falsifier is a clearing cost larger than the available
decay. A second is a rank or divisibility condition that
would defeat all admissible indices.

One writer, OpenAI Codex GPT-6, reasoning effort not exposed.
The periods directory
`PER-proposal-alephnan-20261212-single-outer` is the full write scope.
Research round 05:16–06:16 UTC on December 12, 2026, final
quarter hour reserved for verification and handoff.
Initial canonical base `8f3d44aee4be3954c7ebd805303549c01ff2ee64`.
The refresh reached `8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b`.
The initial overlap check included #138, #143–144, #147–155.
The next refresh also covered #156–157. Most concern mixed
moments, determinant content or a different analytic germ.
The five priority proof reviews still require independent
readers.

## What changes

* [Six arctangent shifts, #155, Theorems 1–2 and (22)][six]
  at d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1 give integer
  forms with two independent target columns before imposing
  a slope. Their leading coefficients depend on $P(i)$ and
  $T(i)$. One must find a short multiplier in a particular
  Gaussian direction and still prove the resulting value
  nonzero. Here the leading coefficient is $P_N(2)T(2)$ for
  every slope. The common simple pole proves nonvanishing
  directly for $T(2)\ne0$. The cost is five other nonconstant
  slots at a nonzero slope. We test their equations before
  inferring anything about $G$.
* [Two Gaussian paths, #156, rate check and (3)][paths] at
  3bd2a9dde3ecf336ade8c648c70afb84d01650ea cancel all
  logarithms for a different family. The claimed obstruction
  concerns fixed finite combinations with polynomial weights,
  with exponential growth at almost all indices. Here the
  multipliers can vary arbitrarily under the exponential
  cap, and the lower bound comes from the elimination
  equations at every sufficiently large index.
* [Filtered cubic forms, #142, rate check and theorem][cubic]
  at fd059ce44a659a3534cee72f44313c5d7bedd99c use a quadratic
  coefficient field and conjugate projection, leaving a
  nonvanishing problem. [Gaussian dilogarithms, construction
  and weight bounds][gauss] at cbc6f37053aad1467a5211ac985755d5b4c22e24
  concern representations at shrinking arguments. Our
  dilogarithm identities are at fixed arguments. We need
  their logarithmic corrections to produce a specific real
  residue and an exact cancellation of repeated denominators.

These are unreviewed comparisons. No assertion of another
research package is assumed. The [growing shifts](growth.md)
use a polynomial quotient related to [#155, Theorem 3][growth],
proved again here for the new poles. Some elementary
series and replay routines are adapted from #155 and are
justified again in [the verification note](checks.md).

## Source comparisons

**Source statement checked.** [Zudilin, abstract and §1][z]
develops Apéry-type recurrences and integrality for Catalan
approximations. [Abreu, introduction and (1)–(2)][ab]
reviews the inverse tangent integral representation.
[Zagier, I §§1–3][zag] treats special values and functional
equations of the dilogarithm. The particular log branches
and constants needed here are computed in [§2](proof.md).
The prime number theorem is used in the form of
[Selberg (1.1)–(1.2)][pnt]. The comparison did not locate
this exact real pole, the residue test and the eight
prime windows together. We make no priority claim.

The author performed the exact self-checks. A second
same-family Codex worker read the derivatives, the
[prime-window proof](arithmetic.md) including the reduction
modulo $p^2$, and the [shift extension](growth.md).
The reader also checked the second group of prime windows
by a separate coefficient calculation. These checks are
advisory. Independent mathematical review is still required.
No formal proof or admission is represented.

[six]: https://github.com/alephnan/CatalanTranscendence/blob/d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1/approaches/periods/work/PER-proposal-alephnan-20261212-multilift/rank.md
[growth]: https://github.com/alephnan/CatalanTranscendence/blob/d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1/approaches/periods/work/PER-proposal-alephnan-20261212-multilift/shifts.md
[paths]: https://github.com/alephnan/CatalanTranscendence/blob/3bd2a9dde3ecf336ade8c648c70afb84d01650ea/approaches/periods/work/PER-proposal-alephnan-20261212-jacobi-contours/proof.md
[cubic]: https://github.com/alephnan/CatalanTranscendence/blob/fd059ce44a659a3534cee72f44313c5d7bedd99c/approaches/periods/work/PER-proposal-alephnan-20261212-filtered-cubic/proof.md
[gauss]: https://github.com/alephnan/CatalanTranscendence/blob/cbc6f37053aad1467a5211ac985755d5b4c22e24/approaches/periods/work/PER-proposal-alephnan-20261125-gaussian-dilog/descent.md
[z]: https://www.math.ru.nl/~zudilin/PS/catalan.pdf#page=1
[ab]: https://testing.irishmathsoc.org/current/wef/Articles/Catalan/Catalan-wef.pdf#page=1
[zag]: https://www.maths.dur.ac.uk/users/herbert.gangl/zagier_dilog.pdf#page=5
[pnt]: https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf#page=2
