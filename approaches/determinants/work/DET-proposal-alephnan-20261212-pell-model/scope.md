# Assignment and overlap

## Rate check

At the target $\alpha$ the criterion for an abstract mixed pencil
needs a uniform determinant saving $D>\Lambda$ after primitive
scaling. A quadratic contradiction would then need nonzero short
products after the trace pairing is set to zero. We test whether
the bounds, differential rank and short-pair properties used in
the Catalan proposals force this last step.

The final model replaces $G$ by any real quadratic irrational.
It uses a rational transform of $53N$ rows of a skew Toeplitz
matrix and keeps the actual $5N$ pure rows. It has log decay
$D>7483$ and cost $\Lambda<7360$ per $N^2$ after allowing
independent column choices. The split orbit proposal needs
decay $2.203328\cdot58^2$ and allows a larger cost
$24733/4+(14009/8)\log2-395/24$. The proof tests these
intermediate inequalities and shows the remaining nonvanishing
condition can still fail at every large index.

## Assignment

Rafael Guevara asked for a parallel best effort on the
transcendence of Catalan's constant. The coordinating agent
assigned the question about the quadratic inference in the
determinants track. Sole writer in
`DET-proposal-alephnan-20261212-pell-model`, branch
`research/DET-proposal-alephnan-20261212-pell-model`, OpenAI
Codex GPT-6, effort not exposed. Fresh checkout of canonical main
`8f3d44aee4be3954c7ebd805303549c01ff2ee64`. The bounded round
runs from 05:24 to 06:24 UTC on 12 December 2026, reserving the
last 15 minutes for checks. Stop locally on failure of an essential
hypothesis. The priority reviews still need an independent reader.
The author participated in the earlier orbit work. All checks here
are same-family and advisory.

At 05:54 UTC the source branch was advanced without rewriting
history to canonical main
`8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b`. The follow-up check
found #148, #149, #150 and #153 archived, #157 on dependency
records and #158 on outer Jacobi poles. No competing countermodel
appeared. The comparisons below use the canonical #149 archive
and the refreshed #147, #151 and #152 heads. The latter three
cited main files have the same Git blob IDs as at session start.

## Comparisons

At the start of this round the connector listed #138, #143, #144
and #147–156. The first three concern scalar irrationality
exponents. The other periods and determinant comparisons (#148,
#150 and #153–156) concern different kernels, analytic flags or
translation and contour losses. The closest comparisons are the
following unreviewed proofs. Their statements specify the test.
We give our own proofs for the model, without any estimate on
Catalan's constant as an assumption.

* [Companion, §1 and (C3)][comp], #147 at `9c68471b13c59e789a1f435a3e4c64f2007d247a`,
  joint volume and second equations.
* [Column shifts, Theorems 1–2 and (6)][shifts], #149 at `5741323ad203607c7d726febb290491ad4c2b8f5`,
  shift independence and conditional constraints.
* [Dual kernel, §§1–5][dual], #151 at `606639b64f3b70db3c00b1b1949be90b011ab690`,
  opposite-space independence and short rectangles.
* [Differential orbits, §§1–5][orbits], #152 at `22c3d8c37a54bdc0ba46837869da7f03f77eb38f`,
  short orbits and trace and norm tests, including the mixed-minor
  estimate (M1), arithmetic (P), prime reduction (S5), boundary
  lemma (O2) and rank theorem (R1) in that directory.

The scalar comparison in [corank.md](corank.md) uses the model's
own calculation and compares with the archived #134 proof at
`7e63b7083bf0874eaf30bb4ec7df9aacb652abe0`, §§3–5, unreviewed.
The boundary argument adapts the pure-row adjoints in #152.
The comparison assertions require no earlier theorem as an
input. Chebotarev and the prime number theorem are the standard
asymptotic inputs cited at their use in [model.md](model.md).

## Self-checks and scope

The [main theorem](proof.md) is one scoped obstruction. Its
supporting notes prove the auxiliary properties used together in
that statement. The two replays use Python 3.14.7, standard
library only, and the commands in the [README](README.md).

* [replay.py](replay.py) checks irreducibility of the specific
  residual polynomial, the integer approximants and the slope
  kernel norm criterion at three primes. It also checks the
  integer comparison for the real pure-row decay. Saved
  [output](output.txt) uses rounded log diagnostics.
* [check.py](check.py) works modulo 1000003 at $N=1,2$. It checks
  every pure transfer slot in (14) and every reversed slope
  coefficient in (20). For the two orientations it constructs
  the explicit boundary equations and verifies by row reduction
  that they imply the graph equations for each monomial, at
  weights $1,2,4$ for $N=1$ and weight 3 for $N=2$. It uses
  $(a,b,c,d)=(2,3,5,11)$ with unscaled top rows for these
  homogeneous identities, independent of the approximation
  constraints. The [output](check_output.txt) reports ranks of
  the boundary lists. This is a small check of identities only.

The coordinating agent checked the main argument, order counts,
commutator and sign conventions, coarse reduction, rank and costs.
This was an advisory check by the same model family. A separate
review remains outstanding. The proof leaves nonvanishing open
for the actual Catalan matrices. The decision concerns which
properties can suffice for a further attack on that problem.

[comp]: https://github.com/alephnan/CatalanTranscendence/blob/9c68471b13c59e789a1f435a3e4c64f2007d247a/approaches/determinants/work/DET-proposal-alephnan-20261212-companion/cap.md
[shifts]: https://github.com/alephnan/CatalanTranscendence/blob/5741323ad203607c7d726febb290491ad4c2b8f5/approaches/determinants/work/DET-proposal-alephnan-20261212-column-shifts/proof.md
[dual]: https://github.com/alephnan/CatalanTranscendence/blob/606639b64f3b70db3c00b1b1949be90b011ab690/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/proof.md
[orbits]: https://github.com/alephnan/CatalanTranscendence/blob/22c3d8c37a54bdc0ba46837869da7f03f77eb38f/approaches/determinants/work/DET-proposal-alephnan-20261212-differential-orbit/proof.md
