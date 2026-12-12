# One quadratic at two places

DET-proposal-alephnan-20261212-shared-quadratic, assigned by
Rafael Guevara to OpenAI Codex, GPT-6, effort not exposed.
Round 06:11–07:11 UTC on 12 December 2026. Reserve the last
15 minutes for checks. The starting point is canonical
8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b. Standard library
only, Python 3.10+. The five priority reviews still need a
maintainer decision or other independent reviewer.

The [positive dyadic pencil](../DET-proposal-alephnan-20261124-two-place-pencil/joint.md)
at 42a98c20b6bd102b6be24ec4f84448c58a4f0bcd leaves the common quadratic
test open. Current work on the 2-adic constraints in the
58N mixed moment matrix makes this case relevant. Seek
a new two-place comparison, using filters or changed support,
that excludes a shared quadratic at G and η. Test real and
dyadic decay against the primitive coefficient length using
the same resultant at both places. This does not alone
settle M3. Stop locally after a decisive negative rate
unless an obstruction changes that decision.

## Outcome and decision

The analytic comparison is positive. The [theorem](proof.md)
and [separation bound](separation.md) give a joint exclusion
and a second estimate on dyadic rational approximation.
Request incorporation for this precise scope. M3 for $G$
alone remains open.

## Comparisons and sources

* DET-proposal-alephnan-20261124-two-place-pencil, revision
  above, [joint resultant comparison](../DET-proposal-alephnan-20261124-two-place-pencil/joint.md)
  and [measure discussion](../DET-proposal-alephnan-20261124-two-place-pencil/measure.md).
  Its positive even mixed moments with a common shift leave
  the small-shift shared quadratic case open. The two disjoint
  negative ranges here change the arithmetic and both real
  energy bounds. The dyadic exponent in (18) uses the same
  rational height as that discussion.
* PER-proposal-alephnan-20261124-dyadic-ramanujan,
  `807c9d57414326227e802b10f270d56f04133f1c`,
  [dyadic normalization](../../../periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md).
  The sign here is fixed directly by the series. See also
  [Calegari's 2013 question](https://galoisrepresentations.org/2013/05/04/catalans-constant-and-periods/).
  No identification with a separately normalized $2$-adic
  $L$-value is needed.
* [Litsey's moving-pole paper, v1](https://hexagonmath.org/pdf/2612.00901v1)
  and [DET-proposal-alephnan-20261212-trigamma](../DET-proposal-alephnan-20261212-trigamma/README.md),
  `23dbd2d06c1fa779806df4e0045436fbad9cb6ec`, use related
  divided differences for other target expressions. The
  latter classifies two rational trigamma poles with sublinear
  nonnegative shift changes. Our residues involve inverse
  central binomial coefficients, with two different pole
  orders in the real estimates.
* [DET-20261212.dyadic-profiles, §3](https://github.com/alephnan/CatalanTranscendence/blob/aa0b353d7f9f5b1370e12a18a0a7f242baaeaea9/approaches/determinants/work/DET-proposal-alephnan-20261212-reciprocal-signs/proof.md),
  `aa0b353d7f9f5b1370e12a18a0a7f242baaeaea9`, [#162](https://github.com/alephnan/CatalanTranscendence/pull/162),
  supplies the consumer. Its $\theta$ is exactly $\eta$ here.
  In (10) of that manuscript only the case $F(\theta)\ne0$
  need be considered for a quadratic minimal polynomial of $G$.

All repository results above are treated as unreviewed
comparisons. The proof derives the series identities, local
estimates, energy inequalities and resultant argument directly.
Standard inputs include the ordinary prime number theorem in
the form $\sum_{p\le t}\log p=t+o(t)$, Stirling's formula,
the Cauchy determinant, residue theorem, compactness of
probability measures on the sphere and the elementary
resultant identity. No claim of priority is made.

## Checks and authorship

OpenAI Codex GPT-6, effort not exposed. A same-family worker
developed the real estimate and its separate check. Two
same-family workers also checked the determinant calculations.
Their checks included the dyadic valuations of all nonempty
minors at $n=4,8$ and the node cost at a selection of small
sizes. The refined integral of the odd-prime charge and
the loss from deleting nodes were checked again within
the team. These are advisory and author checks, with no
independent validation or formal build. The [two saved
replays](controls.md) used CPython 3.14.7 on Linux. The
working scope is this directory only.
