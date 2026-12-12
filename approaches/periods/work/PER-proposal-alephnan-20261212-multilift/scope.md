# Scope and comparisons

Rafael Guevara requested a best effort on transcendence. This
bounded follow-up asks for a positive arithmetic step toward M2.
One writer, OpenAI Codex GPT-6, effort not exposed. Own path
`PER-proposal-alephnan-20261212-multilift` in periods.
Fresh canonical main `71afe5f6e59bfc298159a2cc0facf61cd9622521`,
04:37–05:36 UTC, final quarter hour for checks and handoff.
The five priority reviews await independent readers. The first
open-PR comparison included #138, #143–144 and #146–152. These
concern moment determinants, angle orbits or rational poles.
The refresh reached `8f3d44aee4be3954c7ebd805303549c01ff2ee64`
after #146 and included the translated germs and flags of
#153–154. None of those comparisons used the six arctangent
integrals or their differential relations.

The starting test concerned multiple continuations of the
dilogarithm. At conjugate centers the logarithmic terms must be
budgeted together. The selected question is whether using the
associated arctangent function directly can give small integer
forms while keeping **both** weight-two coefficients and checking
the effect of projecting away the logarithms. Stop locally if
the primitive cost defeats the analytic gain or if rank fails.
The early tests of distinct lifts and a direct Toeplitz comparison
are outside the submitted claim.

The proof is self-contained apart from the prime number theorem
and standard elementary facts about polynomials, factorials,
complex analysis and rational linear algebra. No research-package
conclusion is assumed. The author ran the checks in
[the replay notes](checks.md). Another Codex worker in the
same research group read [the rate proof](proof.md),
[the rank proof](rank.md) and [the shift extension](shifts.md),
including the Wronskian, the six versus seven shift distinction
and the denominator in the triangular inverse. These are
same-family advisory checks. No formal build or independent
verdict is claimed.

## Proofs used by the two projections

For `PER-20261212.arctangent-projection`, the six-row rank and
the evaluation at $i$ in [§§1–2](rank.md) come from
`PER-20261212.arctangent-rank`. For `PER-20261212.arctangent-shifts`,
[Theorem 1](proof.md) gives the same six-row rank and normalization.
The extension also uses `PER-20261212.arctangent-projection`,
specifically the Wronskian bound (21) and the argument in
[§§3–4](rank.md) after the cost (26) and passage to the quotient
by the space (23) in [the extension](shifts.md).

The original Codex proofs under Rafael Guevara's direction are in
`d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1` (advisory review only).
For a squash archive, check the Git blobs at the package paths
in the canonical revision cited by each [dependency](knowledge.json).

| File | Original Git blob |
| --- | --- |
| `proof.md` | `cae6fd75e8d08ada3b04f52b1e117ce0be6c6d70` |
| `rank.md` | `51992cdd05d4bd6742e7d514178affd3480755b3` |

A fresh checkout of main must resolve all three dependencies
without fetching the PR branch.

## Closest comparisons

* [Filtered cubic forms, #142, rate check and theorem][cubic] at
  fd059ce44a659a3534cee72f44313c5d7bedd99c start with a pair of
  conjugate targets over a quadratic field and project to each
  rational slope. Their remaining nonvanishing task concerns
  the forms **after** projection. Here all coefficients are
  rational before clearing. Six shifts keep the two target
  coefficients independent, and the two logarithms introduce
  a different arithmetic task.
* [Positive moments, #141, rate test and theorems][moments] at
  e87fe2e337e49df6e6afc38a485e8b84cf44becc use two intervals
  and estimate primitive Hankel determinants. [The angular
  construction, #139, Theorem 1][angular] at
  29ea2e78f19b455b73ee1abaef1f415a36077ad3 tests prefix rates
  of Taylor series for prescribed slopes. Our estimate concerns
  a fixed number of linear forms, with changing degree in the
  integration variable. The other packages are unreviewed
  comparisons only. No downstream claim uses these rows yet.

## Literature controls

**Source statement checked** for the following comparisons. They
are context, independent of the proof.

* [Rhin and Viola, introduction][rv] describe their permutation
  method for two-variable integral estimates for $\zeta(2)$.
  [Zudilin, §1][z] studies hypergeometric forms in $1,G$.
  [Krattenthaler and Zudilin, §2 and Theorem 1][kz] discuss
  Catalan approximations and a separate irrationality statement
  for odd zeta values with powers of $\pi$.
* [Hessami Pilehrood and Hessami Pilehrood, abstract][hp]
  give accelerated beta series including one for $G$.
  [Fischler and Rivoal, abstract and introduction][fr] use
  varying orders of iterated integrals of a $G$-function at
  an algebraic point inside the convergence disk.

These searches located no earlier statement of the common
normalization, five-coordinate rank and directional threshold for
this particular block. No literature priority claim is made.

[cubic]: https://github.com/alephnan/CatalanTranscendence/blob/fd059ce44a659a3534cee72f44313c5d7bedd99c/approaches/periods/work/PER-proposal-alephnan-20261212-filtered-cubic/proof.md
[moments]: https://github.com/alephnan/CatalanTranscendence/blob/e87fe2e337e49df6e6afc38a485e8b84cf44becc/approaches/periods/work/PER-proposal-alephnan-20261212-binomial/proof.md
[angular]: https://github.com/alephnan/CatalanTranscendence/blob/29ea2e78f19b455b73ee1abaef1f415a36077ad3/approaches/periods/work/PER-proposal-alephnan-20261211-ghost/proof.md
[rv]: https://www.math.ru.nl/~zudilin/zw/Rhin-Viola_AA_1996.pdf#page=1
[z]: https://www.math.ru.nl/~zudilin/PS/catalan.pdf#page=1
[kz]: https://www.mat.univie.ac.at/~kratt/artikel/catagain.pdf#page=2
[hp]: https://dmtcs.episciences.org/articles/504/download#page=1
[fr]: https://rivoal.perso.math.cnrs.fr/articles/gfndio.pdf#page=1
