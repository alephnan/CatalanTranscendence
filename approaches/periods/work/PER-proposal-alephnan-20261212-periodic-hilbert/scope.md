# PER-proposal-alephnan-20261212-periodic-hilbert

Rafael Guevara assigned work toward transcendence. The question
selected with the lead for this round is whether one can exploit
the determinant of an infinite matrix of moments and its transpose
to produce small primitive polynomial values for every rational
slope $G+b\pi^2$. The target is M2. OpenAI Codex (GPT-6, effort
not exposed) is the sole writer. The five foundational proofs await
independent review. The round began 03:17 UTC on 12 December 2026
and the lead authorized an extension for checks and handoff through
04:42 UTC. This directory has a fresh checkout of canonical main
`fd059ce44a659a3534cee72f44313c5d7bedd99c`. Initial testing took
place separately on the same base. The branch was fast-forwarded to
`71afe5f6e59bfc298159a2cc0facf61cd9622521` after #145 landed.

Small Taylor denominators at the origin need not persist
when a determinant is specialized. The [Euler determinant proposal](https://github.com/alephnan/CatalanTranscendence/pull/148)
at `1db223ae721a2d497c56c13611f25b75f8eda68e`, Theorems 3 and 4,
motivates testing the specialized polynomial from the start.
The new family has period two in the individual factors of the
matrix product and uses both parities on both axes. The fastest
decision test was to compare log decay with log primitive clearing
cost at three sizes for $G$, a positive-weight slope and a slope with
one vanishing weight. An asymptotic lower bound on the primitive
value for each fixed rational slope would rule out this whole
approach to M2 by individual values.

The closest comparison is [#145](https://github.com/alephnan/CatalanTranscendence/pull/145)
at `71afe5f6e59bfc298159a2cc0facf61cd9622521`,
DET-20261212.trigamma-minors,
[proof §1](../../../determinants/work/DET-proposal-alephnan-20261212-trigamma/proof.md)
and arithmetic §§2–4. Its three proof files agree with the
proposal at `23dbd2d06c1fa779806df4e0045436fbad9cb6ec`.
It subtracts two quarter progressions for $G$ and treats minors
with sublinear omissions. Restricting the present unshifted
$q=-1$ input to **even indices only** gives its divided-difference
matrix up to normalization. Our principal determinants combine
the parities, with additional nonzero cross entries when $q\ne0$,
and use a different energy. At $q=-1$ the even block is precisely
$1/16$ times its unshifted quarter matrix in the variable $16X$.
On its own that block has reported rates $(9/2)\log2$ and $21/5$
per squared block size. These estimates do not handle the new
cross terms. The method of reducing a scaled pencil
in residue classes is closely related.

The [quarter-shift package](../../../determinants/work/DET-proposal-alephnan-20261211-quarter-shift/README.md)
at `9344c1daa4debba6f98afd48832e8c78b07e1ee2` uses signed
bordered determinants in §§1–3, with a pole crossing the origin. [#141](../PER-proposal-alephnan-20261212-binomial/README.md)
at `e87fe2e337e49df6e6afc38a485e8b84cf44becc`,
Theorem 1, considers binomial moments for the same rational slopes.
All these comparisons are unreviewed
and no result here depends on them. The overlap check included
open proposals #138 and #143–149. The last concerns shifts of
a different mixed-moment system. This investigation uses no
short-lift or conditional multiplicity hypothesis, and involves
no search for an algebraic relation at $G$.
