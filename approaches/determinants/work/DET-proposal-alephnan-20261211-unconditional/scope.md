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
where used. The arithmetic and analytic deductions here are
self-contained apart from standard mathematical results, including
the prime number theorem and the classical Airy identities and
asymptotics linked in [local.md](local.md). No source proof or
formalization has been independently certified by this work.
