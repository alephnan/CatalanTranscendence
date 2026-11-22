# DET-proposal-alephnan-20261122-jshift: the second determinant is obstructed

**Conclusion:** the primitive polynomials obtained from
$\det(H_k+JH_{k+2}J)$ are genuine quadratics and are nonzero at Catalan's
constant for every $k\ge0$, but

$$
\|P_k\|_1|P_k(G)|>1/576\qquad(k\ge5).
$$

This supplies an obstruction to **this family's** use in DET-0001's
exact-degree-two criterion. It does not decide whether $G$ is quadratic,
algebraic, or transcendental. Its contribution toward the ultimate question
is to close a specified unproductive construction with an explicit reason,
preserving exact evidence so future work need not repeat the scan.

## Record, scope, and admission

- Result ID: `DET-proposal-alephnan-20261122-jshift` (provisional; the
  maintainer has not assigned the stable `DET-0003` ID).
- Date: 2026-11-22 UTC. Responsible human: Rafael Guevara (@alephnan), who
  requested a contribution. Argument, implementation and self-check prepared
  with OpenAI Codex assistance in one session; no additional agents.
- Rafael authorized the model used for the research. Its exact runtime
  model and effort were not exposed to the research session. The publication
  session identifies its model as GPT-6.2 Astra and does not expose effort.
- Budget: at most 60 minutes of foreground work beginning at 07:15 UTC,
  with the final 15 minutes reserved for checks/handoff. Research stopped
  after establishing the obstruction; the remaining work packages it.
- The experiment and dependency pin use `4e055b2307af540269a929af59a4357740319a2b`.
  The submission is based on its direct successor,
  `bcebadda190d1ec2725135a2ba4f2bc377e0f0bd`, which updates the
  project's model guidance. Both revisions contain identical mathematical
  dependencies and imported Python modules.
- Owned path: `approaches/determinants/work/DET-proposal-alephnan-20261122-jshift/`.
- Submission branch: `research/DET-proposal-alephnan-20261122-jshift`.
  [Task issue #2](https://github.com/alephnan/CatalanTranscendence/issues/2) tracks the contribution and its PR.
- Admission is **proposed**. The request is for validated incorporation of
  this scoped obstruction after maintainer review. The checks recorded
  here were performed by the authoring session.

## Statement and inputs

The [full proof](proof.md) specifies the rational coefficient field, all
quantifiers, positive-leading primitive integer normalization, degree,
nonvanishing, and the prime-denominator argument. Polynomial coefficients
are always in ascending powers. The target is
$G=\beta(2)=\sum_{n\ge0}(-1)^n/(2n+1)^2$.

| Input | Exact source | Verification and use |
| --- | --- | --- |
| ENC-0001 | [Enclosure proof](../../../enclosures/README.md) at base `4e055b2307af540269a929af59a4357740319a2b`; `shared/catalan.py` blob `1fb285e1a947e624dbaa0fae11925d95e20126b0` | Inherited **proved here** label; integral and finite-geometric-remainder argument read and used for all nonnegative offsets. Baseline tests replayed; no independent formal audit. |
| DET-0001 | [Resultant criterion](../../README.md) at the same base | Inherited **proved here** criterion. For the hypothetical exact degree 2, fixed polynomial degree and nonzero evaluations would still require the score to tend to zero. The new bound obstructs that requirement. |
| DET-0002 | [Earlier family](../../README.md) at the same base; `lift.py` blob `f7e8cc58127efe34697e877f6525287600ec539a` | Inherited **proved here** obstruction; implementation used only for finite, same-index comparisons. Its all-index obstruction is not a premise of the new proof. |
| Bertrand's postulate | Erdős (1932), section 5, pp. 197-198, [primary PDF](https://users.renyi.hu/~p_erdos/1932-01.pdf) | **Source statement checked** for every integer $n>1$: a prime $n<p<2n$ exists. Applied only at $k\ge5$. |

The mathematical source/code files above matched the pinned Git blobs.
The replay checks the LF-normalized Git blob hashes of both imported Python
modules and fails if they change; a later dependency update needs a fresh
review and certificate.

## Exact experiment and reproduction

Run from the repository root with Python 3.10 or later and its standard
library. This session used Python 3.12.2 on Windows (`win32`).

```sh
python -B scripts/verify.py
python -B approaches/determinants/work/DET-proposal-alephnan-20261122-jshift/test_family.py
python -B approaches/determinants/work/DET-proposal-alephnan-20261122-jshift/replay.py --check
```

The [saved certificate](certificate.json) contains all nine new polynomials
and all nine DET-0002 comparison polynomials for $k=0,\ldots,8$. It records
raw rational coefficients, denominator lcm, content, normalization scale,
primitive integer coefficients, degree, height, $\ell^1$ norm, full rational
intervals for values and scores, and original-matrix cross-check values.
All sign conclusions use exact rational interval arithmetic, not decimals.
There are **18 sign-certified evaluations, zero unresolved evaluations, and
27 new-family matrix cross-checks** at $X=-1/2,0,3/4$.

The enclosure uses `terms=64`; no precision increase was needed. The runner
would double the terms up to 512 if a sign were unresolved, then retain that
status and return a failing exit code if needed. Zero inside an interval is
never reported as a sign certificate. `replay.py` without `--check` emits the
complete deterministic JSON to standard output and does not overwrite the
saved evidence. `--check` compares every field with the saved certificate.

For orientation only, the following are rounded displays of the certified
lower endpoints; the exact intervals are in the JSON. Interval separation
certifies that the new score is larger at **each of these nine indices**.

| k | New-family score, approximately | DET-0002 score, approximately |
| --- | ---: | ---: |
| 0 | 1.16124e11 | 5.88420e2 |
| 1 | 1.51643e15 | 7.75210e5 |
| 2 | 4.00688e20 | 1.23833e10 |
| 3 | 6.27661e28 | 5.41449e15 |
| 4 | 8.14394e32 | 2.15507e21 |
| 5 | 1.44090e36 | 4.39599e28 |
| 6 | 2.25073e47 | 9.90371e29 |
| 7 | 1.81974e52 | 2.88568e37 |
| 8 | 3.30751e57 | 1.86303e47 |

These nine comparisons do not assert an all-index ordering between families.

## Adversarial checks and limits

The [eight tests](test_family.py) check the expanded polynomial against the
original recurrence/matrix at three distinct rational arguments for
$0\le k\le24$, with primitive content and leading-sign checks. Exact
quadratic endpoint/vertex extrema independently check containment of the
Horner intervals for these 25 indices. Tests compare the certified values
with the analytic determinant lower bound and, for $5\le k\le24$, the
score obstruction. For every $5\le k\le100$, all primes in $(k,2k)$
are checked for valuation $-2$ and divisibility of the primitive leading
coefficient. Finite tests illustrate the proof; they do not extend it by
extrapolation.

A separate regression test preserves a meaningful boundary failure:
$v_5([X]F_4)=-1$, caused by the denominator base $15=3\cdot5$.
Using a naive $k\ge4$ valuation argument would therefore be wrong.
Zero-containing and negative intervals are also checked so that sign and
absolute-score conventions cannot silently change the certificate.

[Verification transcript](verification.txt) records the commands actually
run: the 16-test baseline, saved ENC-0002 comparison and 113 local links
passed; all eight package tests and the exact JSON replay passed. The
transcript preserves an initial missing-link failure before the transcript
file itself existed, followed by the successful recheck. GitHub Actions
runs the repository baseline. The package tests and certificate replay
use the two additional commands above. Verification here consists of
exact Python computations and the authoring session's proof check.

## Verdict, integration proposal, and credit

- **Proved here / obstructed, pending review:** the full proof establishes
  degree and positive evaluation for every nonnegative index, and score
  greater than $1/576$ for every $k\ge5$.
- **Finite certificate:** the complete $0\le k\le8$ experiment, including
  same-index DET-0002 comparisons. This is separate from the all-index proof.
- **Open:** the algebraic nature of $G$, exact-degree-two exclusion by
  another construction, and every implication toward all finite degrees.

Proposed registry entry: assign a stable ID to this provisional package;
describe the second positive determinant family as obstructed for the
DET-0001 quadratic score, with the explicit bound and its $k\ge5$ scope.
Retain this original provisional reference. The maintainer should record
the full reviewed head SHA and admission decision before any accepted-note
promotion, then update the dated integration log and credit ledger.
No shared-code change is requested.

Credit proposal: Rafael Guevara (@alephnan), project direction and requested
contribution; OpenAI Codex, AI-assisted derivation, implementation and
self-check. Preserve the ENC-0001 and DET-0001/0002 predecessor credit in
the [contributor record](../../../../CONTRIBUTORS.md). This attribution does
not imply that Rafael independently checked the argument.

The first remaining obligation is a maintainer review of the positive
matrix comparison and the valuation argument after primitive normalization.
For a later research session, require a proposed replacement family to
avoid at least one of these two bounds before expanding its numerical scan:
the $k^{-4}$-scale positive determinant lower bound, or the forced
$p^2$ factor in primitive height. Merely finding more members of this
family cannot meet the needed vanishing-score condition. No new mechanism
was pursued in this session after the obstruction was established.
