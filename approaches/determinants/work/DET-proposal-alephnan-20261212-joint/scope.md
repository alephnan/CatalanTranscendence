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
a39b7706490ecbeb56aa2d0a981cc5c7cdff11d1. At the [previous #143 head](https://github.com/alephnan/CatalanTranscendence/commit/9286bfbd1ecc89a75a875826a369c1f06d44ff09)
all three matched the [#138 repair at 8772562ce4976bd368f418873991554e4ed9d910](https://github.com/alephnan/CatalanTranscendence/tree/8772562ce4976bd368f418873991554e4ed9d910/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional).
The [later #138 revision](https://github.com/alephnan/CatalanTranscendence/tree/0953500476b09eb39a833b51a430cea2459e5f81/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional) updates the first two notes
and supplies [ratios.py](ratios.py). The local charts are unchanged.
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
their application to the growing endpoint block. At the re-reviewed
revision a fixed-annulus estimate still left a question about
uniformity all the way to $x=0$. The current [§4 of the endpoint
proof](jets.md#two-inverse-rows) uses the exact inverse jumps
and the maximum principle to get (J6a) on both faces, including a
limit at zero. The new estimate saves the former $x^{-1/2}$ loss.
No constant for a sequence of shrinking annuli is used.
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
python3 -B ratios.py
python3 -B border.py
python3 -B kernel.py
python3 -B slit.py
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
* [kernel.py](kernel.py) checks (J4) and (J9) on four discrete
  rational versions of (9). It recovers ordinary kernel rows
  from the fourth inverse row and appended rows from $B$, then
  compares both with independent solves against the moment matrix.
  The original $E$ is built from unshifted Chebyshev polynomials.
  For each row type the checks cover 109 polynomial coefficients
  and 30 endpoint entries. The fourth case has $(n,g,h,\kappa)=(12,5,7,4)$
  with $h-\kappa\ge 2$ and $\kappa<g$.
  These checks test the two triangular transformations and their
  signs. They give no bound on the continuous transforms.

Independent review should challenge the inverse-row estimates
on the positive slit, the unit triangular changes for all deletions,
the dyadic expansion of the split basis and the shared analytic
estimates. The self-checks do not certify the mathematical argument
independently. Rafael owns admission.

## Response on the positive slit

Rafael's assignment, OpenAI Codex GPT-6, effort not exposed.
In the 05:30–06:30 UTC correction round the coordinator started
at the [re-reviewed revision](https://github.com/alephnan/CatalanTranscendence/pull/143#issuecomment-7645419386)
43b95a6661cea069831105837e81483a3768e093 in this package.
Canonical main was refreshed to
8cfd3b7c89c3985e4c3b6e8a6527504b47b5121b.
The task is to obtain the inverse-row estimate on both faces,
including the limit at one, and to account for the four blocks
on the same parameter set. Preserve the active conditional claim.
The decisive test is whether the inverse jump can be removed
without shrinking the arc or taking a limit of fixed-annulus
constants. The common-arc theorem and this endpoint reduction
still require independent review.

For a separate algebra check run `python3 -B slit.py` here. Over
$\mathbb F_{1000003}$ the script inverts the jumps on a basis of
four rows, with the formal jump scalar specialized at nonzero
values and the logarithm values separated by one. It checks the
jump of $B$, (J6b) and (J6c) at 80 sets of parameters. At
$\kappa=74,148,296,592$ it also checks the polynomial cancellation
in (J4) in the model $B=(-p,q)$ and $U=(q,p)^t$. The recurrence
produces the coefficient matrix of
$(q(x)p(y)-p(x)q(y))/(y-x)$. The test checks its symmetry on the
endpoint square and compares evaluations of the full polynomial
against the divided difference. There are 465460 entries in the
four squares together. The smallest remaining exponent
$.06n-\kappa$ is $9286/25$. These tests check signs, indices
and polynomial cancellation. The continuous matrix and the
analytic estimate are outside their scope.

## Check of both faces and the four blocks

Rafael assigned this follow-up on 12 December 2026. OpenAI Codex
(GPT-6, effort not exposed) checked the
[previous revision](https://github.com/alephnan/CatalanTranscendence/commit/22a9588550111941743e022baf51c14908573174)
against the [second review](https://github.com/alephnan/CatalanTranscendence/pull/143#issuecomment-7645419386).
The budget was one hour from 08:07 UTC with the final quarter
reserved for verification. The test was whether either face or
the last Taylor order loses an exponential factor. The active
measure claim stays conditional, with attained rung none.

The vertical approach in the previous (J8) suffices to extract
(J3). For a point approaching along a lip the pole can lie on the
original integration path. The [revised argument](jets.md#estimates-up-to-and-along-either-face)
moves the path to the opposite side and uses the same jump bound
on both detours. The exact slack in (J7a), before using $\log4>1$,
is $41427658687/193332774600000$. The new (J9) identifies the
four blocks after the two triangular changes. All estimates
use the same parameter set. The finite checks in [slit.py](slit.py)
also cover the worst derivative order on each detour at the
four listed sizes.

The analytic input for this reduction is the nominal normalized
matrix bound in [compact.md, §2](compact.md#2-bounds-to-prove),
conclusion 2, with the hypotheses of [jets.md, §4](jets.md).
At this stage the three shared blobs matched #138 at 8772562.
[The advisory reading of #138](https://github.com/alephnan/CatalanTranscendence/pull/138#issuecomment-7645418532)
leaves the passage from the local charts to a common arc and
the determinant estimates for every fixed prefix offset open.
Independent review of that passage and of (J6)–(J9) on the
same arc remains necessary before claiming an M1 improvement.

Canonical main was refreshed to
`481d5e651b35012f9e2b57b7f858df8122108ae9`, including the
[historical pin repair](https://github.com/alephnan/CatalanTranscendence/commit/3f2ad157dbbb976cff252c42d26a19fc9df00531).
The [failed check](https://github.com/alephnan/CatalanTranscendence/actions/runs/48937758579)
reported an unavailable revision for DET-20261212.shifts-controls.
The same historical check reproduced that failure before the
repair and passed on the repaired integration tree. No change
to those dependencies is part of the split proof.

## Transfer of the signed ratios and common arc

Rafael assigned the transfer from
[#138 at 0953500476b09eb39a833b51a430cea2459e5f81](https://github.com/alephnan/CatalanTranscendence/tree/0953500476b09eb39a833b51a430cea2459e5f81/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional)
to #143 at `9286bfbd1ecc89a75a875826a369c1f06d44ff09` on December 12, 2026 UTC.
Canonical main was `e6a0a3242e03910742a0dd3df1ef028d42a89873`.
The question was whether the common arc for the determinant also
supports the nominal matrix estimate on both slit faces through the
last Taylor order. [Section 3](proof.md#3-analytic-estimates-needed-on-one-arc)
specifies this use of DET-20261211.mixed-measure.
[The endpoint reduction](jets.md#4-from-a-fixed-circle-to-both-faces-of-the-slit)
distinguishes the exponential row scaling and real phase tolerance
from the notation in the ratio table and kernel normalization.

At that transfer the Git blobs of `compact.md`, `rh.md`, `local.md` and `ratios.py`
matched the pinned source. With the split package's `arithmetic.py`,
[ratios.py](ratios.py) checks all prefixes and both parities,
24 band inputs, 48 signed determinant ratios and eight kernel
identities. [kernel.py](kernel.py) checks the four transformed blocks
and [slit.py](slit.py) checks the jumps and finite Taylor models.
These are same-family author checks by OpenAI Codex (GPT-6, effort
not exposed). The marked-disk argument, its common arc and telescope,
and (J6)–(J9) on that arc still need independent review. The measure
claim remains conditional with attained rung none.

## Explicit arc and historical editions

Rafael assigned the explicit-arc and fixed-disk check on December 12,
2026 UTC with canonical base `3dbee8caca340024cbae3a6944128ffee51f20ae`.
The estimates in [§3 of the proof](proof.md#3-analytic-estimates-needed-on-one-arc)
remain necessary hypotheses of the active measure claim. The
[fixed-disk proof](uniform.md) uses the marked charts for all
prefixes only in its simultaneous extension. The nominal slit
reduction uses the normalized matrix bound at the empty prefix
on the determinant arc. The first possible logarithmic orders are
$Q$ for the third inverse row and $H_0$ for the Taylor row.

The common argument starts at #138 `0953500476b09eb39a833b51a430cea2459e5f81` and #143 `04f4ad7c820186b4fd5987a3478e153cc5eef702`.
Its revised Git blobs are `d14da9d62b7bbfd1406f09203dc0dd23aabefc43` for [compact.md](compact.md)
and `b2b352a8de0b95fb469e2bcc3665339ab672f069` for [rh.md](rh.md).
The [local charts](local.md) and [ratio checks](ratios.py) retain their
source blobs `0deed37591a8dbcbe617ab8ef022e1b2c5887854` and
`35380f200b1b3354ebe97644084ac6aab1f13fc9`.

The four shared files agree byte for byte with [revised #138](https://github.com/alephnan/CatalanTranscendence/tree/934a1314646dc4510133146ab86a1ffa2bdc34f9/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional) at `934a1314646dc4510133146ab86a1ffa2bdc34f9`.
The analytic input remains explicit. No equal-order exponent is used.

### Historical transfer and split measure

The superseded `DET-20261212.endpoint-transfer` and
`DET-20261212.split-measure` retain all their original
source locators at `bf47867f7d1c5a27619ccf979d7375ac71213bed`. The archive
from #176 at `969252db6b951f35fc83ac9ae5c9e5be64d360b4` preserves that
edition of [jets.md](https://github.com/alephnan/CatalanTranscendence/blob/969252db6b951f35fc83ac9ae5c9e5be64d360b4/docs/knowledge/inputs/DET-proposal-alephnan-20261212-joint/bf47867f7d1c5a27619ccf979d7375ac71213bed/jets.md) for J2 and the proposed
endpoint transfer, plus [proof.md](https://github.com/alephnan/CatalanTranscendence/blob/969252db6b951f35fc83ac9ae5c9e5be64d360b4/docs/knowledge/inputs/DET-proposal-alephnan-20261212-joint/bf47867f7d1c5a27619ccf979d7375ac71213bed/proof.md) for the
measure statement and its use of the endpoint block. Compare the
[knowledge.json](https://github.com/alephnan/CatalanTranscendence/blob/969252db6b951f35fc83ac9ae5c9e5be64d360b4/docs/knowledge/inputs/DET-proposal-alephnan-20261212-joint/bf47867f7d1c5a27619ccf979d7375ac71213bed/knowledge.json) submitted with those texts.
The original proposal used those files together, before the
conditional supersession and the signed-ratio correction.

The different `12c3e16c2623b57cf11ca60a087c0c84a11896b9` edition of
[curve.md](https://github.com/alephnan/CatalanTranscendence/blob/969252db6b951f35fc83ac9ae5c9e5be64d360b4/docs/knowledge/inputs/DET-proposal-alephnan-20261212-joint/12c3e16c2623b57cf11ca60a087c0c84a11896b9/curve.md) and [jets.md](https://github.com/alephnan/CatalanTranscendence/blob/969252db6b951f35fc83ac9ae5c9e5be64d360b4/docs/knowledge/inputs/DET-proposal-alephnan-20261212-joint/12c3e16c2623b57cf11ca60a087c0c84a11896b9/jets.md) supplies
the pinned inputs for the active conditional records. These two
versions have distinct relative links to their own local files.
The active rows use the curve and scalar basis facts at that
edition and assume the uniform bounds separately. They retain
attained rung none.

Run `python -B uniform.py` in this directory for the rational
margins and exact polynomial recurrence in log(-Ry). The finite
comparisons exercise the last possible order and its neighbors.
The proof for arbitrary orders is in [uniform.md](uniform.md).
OpenAI Codex (GPT-6, effort not exposed) performed this same-family
author check. Both active claims await independent review.
