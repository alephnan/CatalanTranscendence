# Assignment and source checks

Rafael Guevara requested research toward transcendence of Catalan's
constant. The coordinating agent delegated a simultaneous linear
estimate for the real and dyadic series, to be checked before
publication. The sole writer here is OpenAI Codex GPT-6, effort
not exposed, in
`approaches/determinants/work/DET-proposal-alephnan-20261212-hankel-charts/`.
The fresh canonical base is
`30fd5dd14e6480ebecec90d26c0cf47bc4a973d9`.
This proof round began at 18:22 UTC on December 12, 2026, with
a one-hour budget. Checks and handoff moved earlier at Rafael’s
request to finish the current work.
The priority reviews still need independent readers.

The question is whether a growing Hankel determinant can rule out
dyadic exponent two with ordinary linear error at most one, without
any divisibility hypothesis on the coefficients. The first falsifier
is a nonpositive margin in the product test of [the proof](proof.md)
after the odd charges are included. An existing proof of the same
bound or a fixed loss in this test would stop the package locally.
The recipient is the effort to exclude a common short linear
approximation in tests for M3. The attained rung is none.

## Comparisons

We treat the following repository results as unreviewed. No
mathematical claim here relies on them.

* [Six charts, Theorems 1 and 2](https://github.com/alephnan/CatalanTranscendence/blob/afbf7b101c3d00cee49f1d4de3de0c5bdcfeb7d7/approaches/determinants/work/DET-proposal-alephnan-20261212-six-charts/proof.md)
  at `afbf7b101c3d00cee49f1d4de3de0c5bdcfeb7d7`, [#186](https://github.com/alephnan/CatalanTranscendence/pull/186),
  is the closest comparison. It gives dyadic exponent $2.055$
  without extra arithmetic assumptions at ordinary error up to
  $H^{0.075}$, and a support restriction at exponent two. The
  present proof addresses its first open obligation at ordinary
  error one. The recurrence and scalar Euler transformation below
  adapt §§1–3 of that package's
  [forms note](https://github.com/alephnan/CatalanTranscendence/blob/afbf7b101c3d00cee49f1d4de3de0c5bdcfeb7d7/approaches/determinants/work/DET-proposal-alephnan-20261212-six-charts/forms.md).
  We give the arguments again, allowing parameter shifts needed
  by a determinant identity.
* [Critical prefix, Theorem 1](https://github.com/alephnan/CatalanTranscendence/blob/d4f48413e27e746953b434c8f1578b62a8872f76/approaches/determinants/work/DET-proposal-alephnan-20261212-critical-prefix/proof.md)
  at `d4f48413e27e746953b434c8f1578b62a8872f76` (#183)
  treats the same linear forms at exponents $1.442,3.387$.
  The remaining open PRs at reservation, #177–182 and #184–185,
  concern powers, short graph vectors, trace pairings, real
  irrationality exponents or rational slopes. At handoff #187 also
  concerned Laurent pole reductions for real estimates.
* The [Apéry-square obstruction](../../../periods/work/PER-proposal-alephnan-20261123-apery-square/README.md)
  at `091197283b8b64d99c552031336e5485ad10df48` treats fixed
  finite combinations of recurrence shifts. The
  [even mixed-moment obstruction](../DET-proposal-alephnan-20261124-design-optimization/README.md)
  at `716e88a68600321c3488ddebf2362dbb9b645232` treats a different
  pencil and a coefficient-norm resultant test. Here both the
  number of basis polynomials and the number of partial fractions
  grow. The product estimate is on a rational number obtained from
  a pair of integers.

## Other sources

**Source statements checked.** [Zudilin v1, §3, Theorem 3](https://arxiv.org/pdf/math/0210423v1#page=8)
gives the classical $120$ permutations on a normalized scalar
hypergeometric family. No priority claim is made for the scalar
family or for any determinant transformation. The prime number
theorem in the lcm formulation used in the odd-prime proof is
recalled by [Zudilin v3, p. 2](https://arxiv.org/pdf/math/0201024v3#page=2).
Standard tools used here include Stirling's formula, beta
integrals, elementary power series, Cauchy–Binet, polynomial
interpolation and weak compactness of probability measures on a
compact interval. Checks are author checks. No independent review,
formal verification or admission is claimed.
