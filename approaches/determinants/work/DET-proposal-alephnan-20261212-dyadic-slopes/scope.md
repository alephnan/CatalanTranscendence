# Assignment and scope

Rafael Guevara requested a team effort on Catalan's constant. The
coordinator assigned this worker the dyadic roots and fixed-polynomial
test on the signed grid of [#163](https://github.com/alephnan/CatalanTranscendence/pull/163),
including how the result changes the rank question for powers of
the corresponding rational matrix. The worker writes only in
`approaches/determinants/work/DET-proposal-alephnan-20261212-dyadic-slopes/`.
The coordinator handles publication.

* The base is canonical main
  `8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b`, fetched in a fresh clone.
  The branch is `research/DET-proposal-alephnan-20261212-dyadic-slopes`.
* The budget is 07:03–08:03 UTC on 12 December 2026, with the last
  15 minutes reserved for checks. OpenAI Codex (GPT-6, effort not
  exposed) supplied the argument and implementation. The five
  priority reviews await independent readers according to NEXT and
  the ledger.
* The rate test needs an unbounded sequence where the distance
  valuations of all roots from the dyadic target avoid every fixed
  bounded interval. The search stops on a proof, a failure of the
  proposed unique least term, or duplication of the result. A
  separate size estimate is needed for any degree exclusion.
* This package owns the local spectrum and the rank consequences.
  Another worker investigates real signs and nearby roots. There
  is no shared-file dependency.

## Closest results

The open-PR comparison included #138, #143–144, #147, #151–152,
#154–164. At refresh #164 concerns odd-prime trace tests
on the split mixed-moment graph. The [two-place pencil](../DET-proposal-alephnan-20261124-two-place-pencil/README.md)
in the base checkout controls a different mixed-moment determinant.
The proof in §§4–5 uses a different dyadic target and locates
all roots in a ball and one simple rational dyadic root on its
boundary. The signed grids here have
roots at both positive and negative distance valuations.

The [dyadic calculation of #163](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/dyadic.md),
(6)–(7), evaluates minors at the dyadic period and estimates
the cost for all coefficients together. Here each translated
coefficient has a separately determined valuation. The
[rank theorem of #152](https://github.com/alephnan/CatalanTranscendence/blob/22c3d8c37a54bdc0ba46837869da7f03f77eb38f/approaches/determinants/work/DET-proposal-alephnan-20261212-differential-orbit/rank.md)
handles operators of bounded complexity in another matrix family
using a residual degree of 53. Here the scalar and node-weighted
rank results work over every number field, with the opposite-space
tests of (30) in the spirit of its (R7). The operator family and
the underlying graph are different. All three comparisons are
unreviewed here. The package proves its assertions directly.

[Calegari’s abstract](https://arxiv.org/abs/math/0408214) on an
irrational dyadic analogue supplies background only. No historical
priority is claimed. The general Cauchy determinant
and simple-root lifting arguments are classical. Rafael owns the
decision on scoped incorporation.
