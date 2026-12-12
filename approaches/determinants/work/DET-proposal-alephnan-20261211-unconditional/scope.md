# Research question and audit boundaries

Rafael Guevara requested parallel research on the transcendence of
Catalan's constant. This determinants package targets M1. It asks
whether the three hypotheses in
[#135, §§2–3](https://github.com/alephnan/CatalanTranscendence/blob/a0f72203e4a8281e163a7b84456b37c3e979a5d2/approaches/determinants/work/DET-proposal-alephnan-20261211-stride/proof.md)
can all be proved in one package, with an improved column estimate.
The closest other inputs are the rank result of #134 and the degree
and disk analysis in #129. Canonical base
`fe3b5abcf1024f6a8de7fff023a392ad07505226`. Work is confined to this
directory. The other open period results concern different constants
or rational functions. The five priority review receipts in #123
await a maintainer decision.

The original stride-128 rate comparison is the control. The closed
numerical test requires $D-\Lambda-F>0$ and
$d(\rho-\delta)/(D-\Lambda-F)<237.97$. A restricted improvement in
the Gaussian cost qualifies only with checks of all ordered point
pairs and a proof controlling the allowed row and column deletions.

The first analytic round begins at 23:43 UTC on 11 December, with
45 minutes for derivation and 15 minutes for review. Its objects are
the determinant estimate on a common auxiliary arc and the bound on
the two-variable kernel numerator, uniformly in the scales. Parallel work treats
nonvanishing, prime costs and the conformal column estimates.
OpenAI Codex, GPT-6, effort not exposed. All internal checks are
author or same-family advisory checks.

## Reproduction and review scope

At the canonical base, the five same-family reviews in #113–115
are advisory. The cross-family receipt was recorded by #123 at
`1be33fd53ea63f7f7a38b94f0451f272b2b13177`. Admission belongs to the maintainer. None of those
five proofs is used here.

From the repository root run

~~~sh
python3 -B scripts/verify.py
python3 -B scripts/knowledge.py check --base origin/main --pins
cd approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional
python3 -B replay.py
python3 -B checks.py
python3 -B ratios.py
~~~

Python 3.14.7, standard library. Compare [the saved output](output.txt)
for the main replay. Rounding in the printed control samples can
depend on the platform. Assertions for the proof use rational and
outward integer bounds. The interval tests check the contraction,
branch counts, regularized integrals, period signs, continuation,
height, conformal chart and every pair of boxes in [curve.md](curve.md).
The arithmetic computation integrates the bounds proved in
[arithmetic.md](arithmetic.md). The final tangent and rate tests
take the constants on the safe sides of all enclosures.

The separate [boundary checks](checks.py) construct the two rational
arrays by recurrence for the ten primes $5\le p\le37$ and
$0\le i,j<\min(170,(p^2-1)/4)$. They verify (9) of
[digits.md](digits.md) on 120,252 pairs and the monomial reductions
behind (12) on 6,968 central pairs. For the 18 listed designs they
form the scaled filtered matrix by Chebyshev recursion, compute
its corank modulo $p$ by elimination and compare to all retained
bounds. The residue-space dimensions run from two to eight and
include ties, $g=0$, $2g=n-1$ and whole prime blocks. These are
regression tests. The argument at unbounded sizes is in the notes.

### Review standing

The [rank proof](rank.md) includes the argument of #134. The
[comparison](proof.md) uses the unreviewed #129 and #135 only to
describe the change. External methods, including the mixed moments,
the prime count, the analytic setup and the model curve, are cited
where used. The conditional argument uses (2) in the main proof.
The proposed derivation also uses standard results including
the prime number theorem and the classical Airy identities and
asymptotics linked in [local.md](local.md). No source proof or
formalization has been independently certified by this work.

### Result K follow-up on December 12, 2026 UTC

Rafael assigned the [common-arc question on #138](https://github.com/alephnan/CatalanTranscendence/pull/138#issuecomment-7645418532)
at `8772562ce4976bd368f418873991554e4ed9d910`. Canonical main was
`481d5e651b35012f9e2b57b7f858df8122108ae9`. The 60-minute budget
reserves 15 minutes for checks. The first test was whether two
different right-band parameters could survive with the same
offset and parity when all other phases vary. A failure there
would leave K conditional. The [band weights and exceptional
sets](compact.md) now give at most one such parameter. The
[signed ratios and scale sum](rh.md) use the same arc at every
prefix. The second size step uses the coefficient of $X^{-1}$.

With Python 3.12.16 and assertions enabled, [ratios.py](ratios.py)
checks the empty prefix and all 27,917 increments, including
the limiting size restriction and the left sign for both parities.
It tests the band transformation on 24 basis inputs using powers
of two and fourth roots of unity. For sizes 3 through 6 it replaces
each integral of (9) by an eight-point sum with rational arguments
and weights, with two choices of the auxiliary parameters.
Scaling the last column by $2\pi i$ and the last row by its
reciprocal keeps the algebra rational. Direct elimination checks
the six signed ratios in each case, including the divided difference
at one, and the kernel identity at a pair of distinct points.

These tests do not establish the uniform analytic bounds. A
qualifying independent referee still needs to check [the local
lemma](local.md) through §§4–5 of [the compactness proof](compact.md)
and §§4–5 of [the determinant argument](rh.md). This follow-up is
a same-family author check by OpenAI Codex (GPT-6, effort not exposed).
The split-order proposal #143 refers to the earlier shared files
at the pinned #138 revision. Its additional endpoint estimates
are outside this check.

## Explicit arc and historical editions

On December 12, 2026 UTC Rafael assigned a repair of the common-arc
argument on #138 and its use in #143. The archive base is
`3dbee8caca340024cbae3a6944128ffee51f20ae`. The active result is
`DET-20261211.mixed-measure-conditional`, target M1, attained rung none.
It assumes (2) of [the proof](proof.md) directly. Under the fixed
curve data and marked-disk lemma the proposed derivation uses
conjugation of an individual exceptional set with at most one
element. The [sum](rh.md#5-using-the-compactness-bound) stops at
the first scale valid for all 27,918 prefixes. The first index is
ineffective. Independent review of these steps remains open.

The common argument starts at #138 `0953500476b09eb39a833b51a430cea2459e5f81` and #143 `04f4ad7c820186b4fd5987a3478e153cc5eef702`.
Its revised Git blobs are `d14da9d62b7bbfd1406f09203dc0dd23aabefc43` for [compact.md](compact.md)
and `b2b352a8de0b95fb469e2bcc3665339ab672f069` for [rh.md](rh.md).
The [local charts](local.md) and [ratio checks](ratios.py) retain their
source blobs `0deed37591a8dbcbe617ab8ef022e1b2c5887854` and
`35380f200b1b3354ebe97644084ac6aab1f13fc9`.

The historical `DET-20261211.mixed-measure` at `0953500476b09eb39a833b51a430cea2459e5f81`
retains its submitted statement, evidence label, rung and all 16 source
locators. For the five changed editions use the archive from #176 at
`969252db6b951f35fc83ac9ae5c9e5be64d360b4`, in particular the submitted
[README.md](https://github.com/alephnan/CatalanTranscendence/blob/969252db6b951f35fc83ac9ae5c9e5be64d360b4/docs/knowledge/inputs/DET-proposal-alephnan-20261211-unconditional/0953500476b09eb39a833b51a430cea2459e5f81/README.md), [proof.md](https://github.com/alephnan/CatalanTranscendence/blob/969252db6b951f35fc83ac9ae5c9e5be64d360b4/docs/knowledge/inputs/DET-proposal-alephnan-20261211-unconditional/0953500476b09eb39a833b51a430cea2459e5f81/proof.md),
[scope.md](https://github.com/alephnan/CatalanTranscendence/blob/969252db6b951f35fc83ac9ae5c9e5be64d360b4/docs/knowledge/inputs/DET-proposal-alephnan-20261211-unconditional/0953500476b09eb39a833b51a430cea2459e5f81/scope.md), [compact.md](https://github.com/alephnan/CatalanTranscendence/blob/969252db6b951f35fc83ac9ae5c9e5be64d360b4/docs/knowledge/inputs/DET-proposal-alephnan-20261211-unconditional/0953500476b09eb39a833b51a430cea2459e5f81/compact.md) and [rh.md](https://github.com/alephnan/CatalanTranscendence/blob/969252db6b951f35fc83ac9ae5c9e5be64d360b4/docs/knowledge/inputs/DET-proposal-alephnan-20261211-unconditional/0953500476b09eb39a833b51a430cea2459e5f81/rh.md).
The earlier finite input `a39b7706490ecbeb56aa2d0a981cc5c7cdff11d1` is represented
by the identical [replay.py](https://github.com/alephnan/CatalanTranscendence/blob/969252db6b951f35fc83ac9ae5c9e5be64d360b4/docs/knowledge/inputs/DET-proposal-alephnan-20261211-unconditional/0953500476b09eb39a833b51a430cea2459e5f81/replay.py) and its eight unchanged
imports. The original labels describe that submission only. The
revision provides no independent approval of the exponent.
