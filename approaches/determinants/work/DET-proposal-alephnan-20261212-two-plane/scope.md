# Scope and predecessor checks

The coordinator assigned an arithmetic test of the short
nonnegative Catalan graph, emphasizing nonvanishing for a
quadratic exclusion or a strict improvement of its costs.
This is part of Rafael Guevara's request for a team effort.
The target is M3. No rung is claimed. The writer owns
`approaches/determinants/work/DET-proposal-alephnan-20261212-two-plane/`,
branch `research/DET-proposal-alephnan-20261212-two-plane`.
Canonical main was fetched at
`30fd5dd14e6480ebecec90d26c0cf47bc4a973d9` and checked out
in a fresh clone. Session 15:57–16:57 UTC on 12 December 2026,
with the last fifteen minutes for checks. OpenAI Codex
(GPT-6, effort not exposed) supplied proofs and code. This is
a local handoff to the coordinator for publication. The priority
proofs still require independent readers.

The opening PR search returned no open requests. Comparisons
include the unreviewed manuscripts below. Every needed estimate
is derived here. We make no historical priority claim.

* [#163 at 03607fb, analytic §§2–4](https://github.com/alephnan/CatalanTranscendence/blob/03607fbfb8a5b957cc13ba371d2db736ec7ec8c6/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/analytic.md)
  uses a signed grid in a joint quadratic test.
* [#169 at e6a0a32, Theorems 1–2](https://github.com/alephnan/CatalanTranscendence/blob/e6a0a3242e03910742a0dd3df1ef028d42a89873/approaches/determinants/work/DET-proposal-alephnan-20261212-odd-volume/proof.md)
  gives the sharp odd maximal-minor cost and a global input
  divisor on the nonnegative grid. We use the coordinate
  dependence at the high end. The local reduction and
  singleton argument here adapt that submission.
* [#170 at 07bf3a0, relations](https://github.com/alephnan/CatalanTranscendence/blob/07bf3a0df7cd13e8e7e6860fca3ecda2214bab9a/approaches/determinants/work/DET-proposal-alephnan-20261212-stable-graph/relations.md)
  studies common relation spaces on a different split graph.
* The concurrent [#178 signed-shifts proposal](https://github.com/alephnan/CatalanTranscendence/blob/d3c0fc96a9fae5e42ced03c18ec27bdefdf54eec/approaches/determinants/work/DET-proposal-alephnan-20261212-signed-shifts/proof.md)
  uses a scaled uniform measure in `real.md` (A1). It leaves a short
  nonzero pairing open. We adapt the rational and local
  calculations from that revision and replace the real
  comparison by a piecewise constant charge. The two-graph
  application here is a numerical comparison of thresholds.

The first falsifiers were a nonpositive primitive volume margin
or a surviving last-coordinate determinant under the exact odd
and dyadic charges. The useful outcome is a short column family
with an automatically missing interval of coordinates and a
separate restriction on possible rational directions, including
across close sizes. Neither assertion rules out a quadratic
value of Catalan's constant.

The coordinator suggested recomputing the volume after a
simultaneous zero suffix. The concurrent short-forms contributor
suggested saving dyadic precision at the omitted labels, which
led here to direct rectangular volumes. Their separate
critical-support investigation concerns an explicit ray at
$m=(n+1)/2$. Our smallest support is $\lfloor4n/7\rfloor$
and our conclusion concerns a linearly growing rank. There is
no dependency between the manuscripts.

The handoff fetch again gave
`30fd5dd14e6480ebecec90d26c0cf47bc4a973d9`. The open requests
were #178 above and these separate unreviewed results, compared
by their submitted scopes.

* [#177](https://github.com/alephnan/CatalanTranscendence/pull/177)
  uses modular tests of powers.
* [#179](https://github.com/alephnan/CatalanTranscendence/pull/179)
  treats odd divisibility and positive pairings under trace
  equations without the input heights used here.
* [#180](https://github.com/alephnan/CatalanTranscendence/pull/180)
  concerns simultaneous tests in a quadratic transfer problem.
  Our relation result is on individual columns and does not
  require a quadratic hypothesis.
