# Dual short forms in the mixed-moment kernel

DET-proposal-alephnan-20261212-dual-kernel. Work only here, from
canonical main fd059ce44a659a3534cee72f44313c5d7bedd99c, refreshed
to 71afe5f6e59bfc298159a2cc0facf61cd9622521 before submission.
Rafael Guevara assigned parallel
research on Catalan's constant. Codex GPT-6, effort not exposed.

The joint-minor result in #147 bounds the weighted volume of a
kernel. The column-shift follow-up in progress concerns many
simultaneous shifts of a vector. This session tests an independent
input, the saturated row lattice and its bilinear pairings with
the kernel. The aim is to exclude quadratic algebraicity or prove
a new exact constraint on both spaces at unbounded indices.
Open PRs #138, #143–148 have no result of this form. Check first
the weighted volume, cost of a scalar relation and nonvanishing
at three finite scales. Use only the standard library.

## Comparison and review status

The [integer kernel, (6)–(8)][kernel] at
2f58bf74326546b7a1613616328ebd399a87bd6f uses Litsey v7's analytic
estimates as hypotheses for its short vectors. The [shift theorem][shift]
at 13ae1b61a474d070f05f02c0ae4c8377368e9f2a proves independence of
certain products for primes, using *exact* simultaneous shifts. It
uses a prescribed-column hypothesis for its application to short
vectors. Neither asserts small products of complementary vectors.
The [two-slope proof][slope] at
1c1ba49aa67b20bd869b2acc4024b9ed9e6ce580 bounds determinants on
five components with a fixed border size. The present proof uses
four components and treats the full range of border sizes, with
independently prescribed indices. All three predecessors are
unreviewed for this purpose. The present manuscript proves all
needed estimates directly. Its rate calculation does not use the
irrationality or any irrationality measure of $G$.

The [local metric estimates](energy.md) in §§3–4 now include the
several-frame comparison (E11a), the integrated trace (E11b) and
the block and core errors (E13a)–(E13b) from the expanded #144
at `e4036d1edd2b5cf176649fa981e08198efa2901e`. The local proof
here uses no ordinary evaluation until the Taylor layers are
complete. Thus $rK-mrh$ remains the dimension used in the mass
calculation. The ordinary evaluations retain the separate cost
in (E3). The new source is unreviewed for this application.

The five priority reviews have a different-family submission
awaiting a decision. No new independent review by these authors
is claimed. One Codex worker wrote and checked the determinant
and energy proof with its trial data. The other wrote the volume,
arithmetic, algebra and rank arguments and the joint replay.
Both checked the other's main reductions. This is same-family
advisory checking. No formal proof build was attempted.

[kernel]: https://github.com/alephnan/CatalanTranscendence/blob/2f58bf74326546b7a1613616328ebd399a87bd6f/approaches/determinants/work/DET-proposal-alephnan-20261212-companion/proof.md
[shift]: https://github.com/alephnan/CatalanTranscendence/blob/13ae1b61a474d070f05f02c0ae4c8377368e9f2a/approaches/determinants/work/DET-proposal-alephnan-20261212-column-shifts/proof.md
[slope]: https://github.com/alephnan/CatalanTranscendence/blob/1c1ba49aa67b20bd869b2acc4024b9ed9e6ce580/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/proof.md
