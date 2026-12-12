# Research scope and checks

Rafael Guevara requested parallel research on the transcendence of
Catalan's constant. This package targets M1. The assigned question is
whether the arithmetic of the stride-128 mixed moments permits a
material reduction in the exponent claimed in
[#138, §§1–2](https://github.com/alephnan/CatalanTranscendence/blob/a39b7706490ecbeb56aa2d0a981cc5c7cdff11d1/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional/proof.md).
Exploratory second-digit calculations on the original shape did
not establish such a saving. The new design changes the endpoint
orders on the row pairs. The [rate test](proof.md) includes
the basis determinant, all prime costs, the Taylor coefficients
and the enlarged disk. Both the logarithmic gap and the degree
improve over the equal-order control.

**Ownership.** OpenAI Codex, GPT-6, effort not exposed. The
one-hour round started 12 December 2026 at 00:53 UTC with the
last 15 minutes reserved for checks. Work is confined to
`DET-proposal-alephnan-20261212-joint` in the determinants track on
`research/DET-proposal-alephnan-20261212-joint`. Canonical main at
`fe3b5abcf1024f6a8de7fff023a392ad07505226`. The priority reviews
in #113–115 are advisory. The cross-family receipt in #123 at
`1be33fd53ea63f7f7a38b94f0451f272b2b13177` awaits the maintainer's
decision. This proof uses none of the five results in that queue.

## Predecessors

[Sean Litsey's G239, §§2–8](https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex)
and [OpenAI, §§2–3](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections)
supply the underlying methods. The open proposals #129, #134,
#135 and #138 concern the equal-order pencil. The nearest is
`DET-20261211.mixed-measure` in #138. The moving poles of #128
and the period approaches of #130–133 and #136–142 concern other
families. These comparisons describe unreviewed proposals.
No priority or formal verification claim is intended.

The [analytic argument](rh.md), [compactness proof](compact.md)
and [local charts](local.md) originally matched #138 at
a39b7706490ecbeb56aa2d0a981cc5c7cdff11d1. All three now match the Git
blobs in the [#138 repair at 8772562ce4976bd368f418873991554e4ed9d910](https://github.com/alephnan/CatalanTranscendence/tree/8772562ce4976bd368f418873991554e4ed9d910/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional).
With $k=N/128$, both designs have $(n,b,q,g,h)=(7424,1118,405,676,490)k$.
The auxiliary matrix still uses the common order $h$, the same two branch
weights, the column weight $s^b(1-s)^q$ and the same Chebyshev kernel.
Here $n/58=N$, $n-2g=6072k$ and $C-n-g=1523k$, so the fixed prefix
offsets obey the pole and support inequalities of (9) for large $k$.
The signs and sheet normalizations required by the marked-disk lemma
are the ones in [the curve conditions](curve.md). The growing
$\kappa=74k$ enters the appended block after the base matrix is formed.
It is never used as a fixed offset in these three files.

The [curve](curve.md) and its code retain that design, with a
stronger lower bound on the imaginary part in [disk.py](disk.py).
The rank, arithmetic, finite tests and disk argument here adapt
the corresponding notes and code to the split basis. The
[endpoint proof](jets.md) and its [bounds](endpoint.py) treat
the new terms. G239 at e0600b0eb920c02237c14515057b77f2638423e8
is unreviewed by this repository. The revised claim assumes the required
estimates directly on the split design's auxiliary arc.

## Review of the proposed bound

The review at bf47867f7d1c5a27619ccf979d7375ac71213bed reproduced the
rate and the split-order checks. It requested changes to the shared analytic
proof. The conditional implication has target M1 and attained rung none.
The original submission and its evidence remain pinned in the claim record.
[Review of #143](https://github.com/alephnan/CatalanTranscendence/pull/143#issuecomment-7642529649)

The pinned repair supplies the endpoint contour deformation up to either cut
face, a simple negative-phase lens arc from $c_b$, the two-sided marked-disk
lemma on fixed annuli, large-index Airy bounds and the normalized lens shear
at $c_b$. A second referee pass is pending on these expansions and on
their use in (J6)–(J8). In particular, a fixed annulus allows its comparison
constant to depend on the inner radius. On the positive slit §4 of
[jets.md](jets.md) needs one constant in the cofactor bound
$\|e_3^tY_-^{-1}D_l^{-1}\|\le C x^{-1/2}e^{-n\Re g_3(1+x)}$ for
$0<x\le R$, uniformly in large $n$. This is used to extract every
coefficient up to $\kappa-1$.
For $\kappa$ in the hundreds the computation evaluates the closed formula for
the product of endpoint factors. A numerical evaluation of the corresponding
continuous moment block at those orders is still outstanding.
[Shared review of #138](https://github.com/alephnan/CatalanTranscendence/pull/138#issuecomment-7642529500)

## Reproduction

From the repository root with Python 3.10+ and assertions enabled
using only the standard library, run the commands below. The original
submission used Python 3.14.7. The review fixes were replayed on Linux
with Python 3.12.16.

~~~sh
python3 -B scripts/verify.py
python3 -B scripts/knowledge.py check --base origin/main --pins
cd approaches/determinants/work/DET-proposal-alephnan-20261212-joint
python3 -B replay.py
python3 -B checks.py
python3 -B border.py
python3 -B kernel.py
~~~

The [main replay](replay.py) produces [the saved output](output.txt).
Printed approximations may vary slightly. All inequalities used
to certify the result employ exact rational or outward integer
bounds. The replay includes the curve, sheet and period checks,
the endpoint estimates of (J5), the contour and all 93,528 pairs
of boxes, both tangents, the 15,384 arithmetic pieces of (A) and
the final rational threshold.

The additional tests below are finite regression checks.

* [checks.py](checks.py) builds the two arrays by recurrence for
  the ten primes $5\le p\le37$ and $0\le i,j<\min(170,(p^2-1)/4)$.
  It verifies (9) of [digits.md](digits.md) on 120,252 pairs and
  the reductions behind (12) on 6,968 central pairs. For each of
  21 listed tuples it tries every $0\le\kappa\le\min(g,h)$. The
  89 tests include 68 positive splits, residue dimensions two
  through eight, tied cuts, empty contact ranges, $g=0$, $2g=n-1$
  and whole prime blocks. Each test compares all retained corank
  estimates with elimination modulo $p$ on the actual filtered matrix.
  An additional exact test evaluates the pencil at $x=1$ before reducing
  modulo $11$. Its first entry changes by $1763555/16384$ from $x=0$.
  The predicted lower bound and the computed corank both equal one.
* [border.py](border.py) checks (J1) at three rational Laurent
  arguments for every base row in three designs and compares 533
  bordered determinants with the corresponding split minors for seeded
  integer linear functionals. A further 201 comparisons use the rational
  moments of [digits.md, (3)](digits.md) at $x=1$ for
  $(n,b,q,g,h,\kappa)=(8,1,1,2,3,2)$. Integer column scalings clear
  the denominators. Every deletion of size at most two is tested, with
  a nonzero minor for each deletion size.
* [kernel.py](kernel.py) checks the identity (J4) as a rational
  function for six appended rows at three sizes. It uses the
  discrete version of (9) on rational interior and exterior nodes.
  After computing the inverse row from (J3), it compares every
  coefficient of (J4) with the result of solving the discrete
  moment equations directly. These tests check signs and principal
  parts. They give no bounds on the continuous transforms.

Independent review should challenge the inverse-row estimates
on the positive slit, the unit triangular changes for all deletions,
the dyadic expansion of the split basis and the shared analytic
estimates. The self-checks do not certify the mathematical argument
independently. Rafael owns admission.
