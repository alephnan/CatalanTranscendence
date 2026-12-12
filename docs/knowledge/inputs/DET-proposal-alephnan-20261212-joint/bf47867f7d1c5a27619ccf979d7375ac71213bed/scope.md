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
and [local charts](local.md) are reproduced unchanged from
[#138 at a39b7706490ecbeb56aa2d0a981cc5c7cdff11d1](https://github.com/alephnan/CatalanTranscendence/tree/a39b7706490ecbeb56aa2d0a981cc5c7cdff11d1/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional).
The [curve](curve.md) and its code retain that design, with a
stronger lower bound on the imaginary part in [disk.py](disk.py).
The rank, arithmetic, finite tests and disk argument here adapt
the corresponding notes and code to the split basis. The
[endpoint proof](jets.md) and its [bounds](endpoint.py) treat
the new terms. Thus no dependency on the correctness or review
of an earlier manuscript is needed. The arguments use standard
results such as the prime number theorem and the Airy identities
and asymptotics cited in [the local proof](local.md).

## Reproduction

From the repository root with Python 3.10+ and assertions enabled
(the author used 3.14.7 and only the standard library), run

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

The additional tests below are finite regression checks. Proofs at
unbounded sizes are in the notes.

* [checks.py](checks.py) builds the two arrays by recurrence for
  the ten primes $5\le p\le37$ and $0\le i,j<\min(170,(p^2-1)/4)$.
  It verifies (9) of [digits.md](digits.md) on 120,252 pairs and
  the reductions behind (12) on 6,968 central pairs. For each of
  21 listed tuples it tries every $0\le\kappa\le\min(g,h)$. The
  89 tests include 68 positive splits, residue dimensions two
  through eight, tied cuts, empty contact ranges, $g=0$, $2g=n-1$
  and whole prime blocks. Each test compares all retained corank
  estimates with elimination modulo $p$ on the actual filtered matrix.
* [border.py](border.py) checks (J1) at three rational Laurent
  arguments for every base row in three designs and compares 533
  bordered determinants with the corresponding split minors.
  This uses fixed integer linear functionals and all deletions
  of size at most two at those sizes, including the cases
  $\kappa=g$ and $\kappa=h$.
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
