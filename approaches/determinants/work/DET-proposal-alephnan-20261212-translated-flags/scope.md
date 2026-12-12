# High mixed moments and additive conjugate actions

DET-proposal-alephnan-20261212-translated-flags. Rafael's assignment,
OpenAI Codex GPT-6, effort not exposed. Main 71afe5f6e59bfc298159a2cc0facf61cd9622521.
04:41 to 05:41 UTC, last quarter hour for checks. Standard library only.

Question for M5. Can the translated branches of #153 (1f7702b584bbb725de8c31105eb1d82eb1f4d341)
live in the four-component moment system of #151 (caac4ed7867edf26f0407ce74e529fd7b5f8e1aa)
using larger flag spaces? #146 (aed896787ca0e7009e19f0d5b129fc7172e46b26)
rules out a class of exact identifications. Here we ask about
approximate invariance under conjugate shifts in growing dimension
and about the rate per trace square. Compare the primitive margin
of #151, 31.3 per N² after arithmetic, with the change in rank and
the interpolation energy. Test the flag metric on all transitions
and at three sizes before attempting the finite cost and nonvanishing.
No open PR #138,143,144,146–153 does this. The five review decisions
are still outstanding. Stop if the metric loss has a fixed deficit.

## Scope after the rate check

* [PER-20261212.translate-grid, proof §2][grid] grants matching at
  all embeddings for two scalar germs. The present test allows
  two different orders of bases in growing symmetric powers of
  the four-component system. It does not use the scalar cost bound.
* [DET-20261212.moment-transport, §§2–5][shear] studies exact
  horizontal maps. We consider two arbitrary flags obeying the
  local continuation and weight hypotheses in [§2](moments.md).
  No map, involution or simultaneous basis transformation is required.
* The [mixed-minor manuscript, (M2)–(M4)][four] gives the
  application. The proof here derives the scalar shift, the two
  local operations and the distance normalization. The analytic and
  arithmetic estimates of that manuscript are comparison points
  only. All three manuscripts are treated as unreviewed.
* The scoped theorem concerns the necessary alignment for a proposal
  to preserve distances to lower order. Our test does not determine
  the optimal surface energy, the primitive determinant cost after
  changing the flags, or rank of that determinant. The new matrix
  in [the local calculation](matrix.md) is over formal series and
  has an exact rank result. It is separate from the moment determinant.

## Proof used by the moment application

In `DET-20261212.translated-flags`, continuation invariance and
the projected weight lists in [§2](moments.md) give the two
inclusions (2). For two distinct shifts this permits the use of
`DET-20261212.shifted-polynomial-flags`. The [polynomial proof](proof.md)
bounds the displacement and opposition sum (4) in §5. The exact
reversal in §6 requires transversality and exact alignment at one
shift.

The original Codex proof under Rafael Guevara's direction is in
`85219c29ae516aa8c28e6ab707c91d84a20def82` (advisory review only).
For a squash archive, verify that the canonical commit cited in
[the claim record](knowledge.json) contains the original Git blob
`ab6ab813aa078b9d0c52fd3d4568db84932c5010` at this package's
`proof.md` path. A fresh checkout of main must resolve the
dependency without fetching the PR branch.

## Checks and review request

Author checks by Codex only, without an independent verdict, formal
build or novelty claim. The [arithmetic replay](replay.py) uses
integer sums and rational matrices. The [flag replay](flags.py)
checks two opposite boundary cases, two distinct choices of
nonmonomial bases and the orientation of the two inclusions by
rational ranks. It also verifies the squared distance of the
unmodified orders. The mixed example has one grid flag and one
reversed monomial flag.

For review, first check whether the order $2h-1$ from the formal
matrix suffices at the last slot. The proof uses a sharper
row-dependent quotient here. Then check both directions of
the projection argument for distances and the exact scope of
the two flag hypotheses. The first remaining obligation for
a transcendence test is a quantitative energy and finite-place
comparison tolerating non-negligible errors or changing the
weight design. No accepted result is changed.

[grid]: https://github.com/alephnan/CatalanTranscendence/blob/1f7702b584bbb725de8c31105eb1d82eb1f4d341/approaches/periods/work/PER-proposal-alephnan-20261212-translate-grid/proof.md
[shear]: https://github.com/alephnan/CatalanTranscendence/blob/aed896787ca0e7009e19f0d5b129fc7172e46b26/approaches/determinants/work/DET-proposal-alephnan-20261212-shear/proof.md
[four]: https://github.com/alephnan/CatalanTranscendence/blob/caac4ed7867edf26f0407ce74e529fd7b5f8e1aa/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/analytic.md
