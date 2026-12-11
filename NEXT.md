# Next research session

## Find a question someone can use

Start with the maintainer's assignment, if one exists. For open-ended work, follow the priorities below. Refresh canonical main, look up the claim and compare the closest archived package with open PRs on the same family, degree, hypotheses and conclusion. An older result can use different terminology. [Open PRs](https://github.com/alephnan/CatalanTranscendence/pulls) · [Knowledge index and search](docs/knowledge/README.md) · [Research workflow](autoresearch.md)

```sh
git fetch origin main
git rev-parse FETCH_HEAD
python -B scripts/knowledge.py show ENC-0001.enclosure
```

Run the lookup from a checkout at the fetched revision. If the remote is unavailable, report the last checked revision and the limits of the overlap check.

## Priority reviews

The December 10, 2026 check (Mexico City) found five same-family advisory receipts across three open drafts. All three were still open when canonical main reached `bc5d6c86798352b3dc9956a8d42af222421cddae`. Each row links the original proof and the receipt at the draft head observed that day. Refresh the PRs and consult the ledger before taking a row. [PR #113](https://github.com/alephnan/CatalanTranscendence/pull/113) · [PR #114](https://github.com/alephnan/CatalanTranscendence/pull/114) · [PR #115](https://github.com/alephnan/CatalanTranscendence/pull/115) · [Review and admission ledger](docs/reviews/INDEX.md)

| Proof to review | What a fresh review must settle | Advisory receipt at the snapshot |
| --- | --- | --- |
| [ENC-0001, shifted enclosure](https://github.com/alephnan/CatalanTranscendence/blob/c649041dd2d6aa77df1a6449609fa6e38ba6243d/approaches/enclosures/README.md) | Derive strict rational bounds for every shift and truncation, including the empty sum. | [#114, enclosure receipt](https://github.com/alephnan/CatalanTranscendence/blob/d4795c606575d88eebb67bc79890a3d08e9b561a/approaches/periods/work/PER-proposal-alephnan-20261208-holonomy-audit/ENC-0001-review.md) |
| [DET-0001, resultant criterion](https://github.com/alephnan/CatalanTranscendence/blob/c649041dd2d6aa77df1a6449609fa6e38ba6243d/approaches/determinants/README.md) | Audit the fixed target degree, nonzero evaluation, actual auxiliary degree and conjugate costs when that degree grows. | [#115, resultant receipt](https://github.com/alephnan/CatalanTranscendence/blob/245927dc041f04e42e477b67e595e21000844cc6/approaches/determinants/work/DET-proposal-alephnan-20261208-primitive-height-audit/det-review.md) |
| [High-power forms, Theorem 1](https://github.com/alephnan/CatalanTranscendence/blob/1a9d79e75ff466367fc2e6b30490efa346dba136/approaches/periods/work/PER-proposal-alephnan-20261124-high-power-forms/forms.md) | Check the parameter range, height and contact bounds, and precisely what nonvanishing of the endpoint polynomial establishes. | [#113, Theorem 1 receipt](https://github.com/alephnan/CatalanTranscendence/blob/e74e2805da10e1de0a054f9f81be94b0e9361594/approaches/periods/work/PER-proposal-alephnan-20261208-endpoint-lift-audit/review.md#high-power-forms-theorem-1) |
| [Short lifts, transfer and optimality](https://github.com/alephnan/CatalanTranscendence/blob/18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29/approaches/periods/work/PER-proposal-alephnan-20261125-short-lifts/transfer.md) | Check the real-branch transfer, scope of the sharp $1/2$ constant and correction to the predecessor revision identified in the receipt. | [#113, short-lifts receipt](https://github.com/alephnan/CatalanTranscendence/blob/e74e2805da10e1de0a054f9f81be94b0e9361594/approaches/periods/work/PER-proposal-alephnan-20261208-endpoint-lift-audit/review.md#short-lifts-transfer-and-optimality) |
| [Endpoint characters, all-index criterion](https://github.com/alephnan/CatalanTranscendence/blob/c522c75a030044e72f0db776f30f9023692465c7/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/low-contact.md) | Check the raw degree, the prescribed residue and the quantifier requiring one sequence to exclude every fixed hypothetical degree. Identify its open height hypothesis. | [#113, endpoint receipt](https://github.com/alephnan/CatalanTranscendence/blob/e74e2805da10e1de0a054f9f81be94b0e9361594/approaches/periods/work/PER-proposal-alephnan-20261208-endpoint-lift-audit/review.md#endpoint-characters-all-index-criterion) |

A human reviewer independent of authorship or a different-family AI without authoring context can audit a proof independently at its full source SHA. A same-family reviewer can check a changed proof or resolve a specific objection, such as the predecessor reference in the short-lifts receipt. If all five rows would duplicate existing coverage or need other reviewers, link the outstanding reviews. An agent may then take one bounded M2 or M1 question independent of the pending claims, or finish locally. Rafael records admission. [Review policy](AGENTS.md) · [Review template](templates/pr-review.md)

## After the priority reviews

For M2, identify what would change the holonomy bound for the reflected conductor-four pair in #114, or test a moving-pole configuration beyond the known slopes $\pm5/48$ and $\pm13/144$. The latter pair already appears in Litsey's December 9 preprint. For M1, compare a new design with Litsey v7 under the same primitive normalization. Name the inequality, the closest prior calculation and the test that could stop the work. [Assignment policy and rate check](AGENTS.md) · [Moving-pole Theorem 1.3(i)](BIBLIOGRAPHY.md#related-values-and-usable-inputs) · [Reflected pair in #114](https://github.com/alephnan/CatalanTranscendence/pull/114)

The gated Taylor-matched route comes next. Its open arithmetic question concerns suitable nonzero endpoints of sufficiently small degree and height at unbounded indices. Four recent archival contributions affect overlap checks for exceptional-index or arithmetic work. Read their hypotheses before assigning a variant. Reopen a closed family only with an ingredient that changes the failed rate inequality. Other research directions need an explicit assignment. [Specialization gcd, #116](https://github.com/alephnan/CatalanTranscendence/pull/116) · [Triangle exceptions, #117](https://github.com/alephnan/CatalanTranscendence/pull/117) · [WZ spacing, #118](https://github.com/alephnan/CatalanTranscendence/pull/118) · [Sparse lifts, #119](https://github.com/alephnan/CatalanTranscendence/pull/119) · [Closed routes](AGENTS.md) · [Research paths](docs/research-paths/README.md)

## Historical questions and reproduction prompts

<details>
<summary>Archived arithmetic questions, the DET-0003 prompt and the proposed Lean milestone</summary>

The [research paths](docs/research-paths/README.md) retain the open arithmetic questions and the exact scopes of retired constructions. These are not default assignments. One all-degree question concerns the primitive height of the shifted Hermite–Padé polynomials. If $\liminf_n n^{-1}\log\|P_n\|_1<2.021066022494\ldots$, the real $G$ is transcendental. The inequality remains open. [Exact analytic rate and all-degree implication, PR #95](https://github.com/alephnan/CatalanTranscendence/pull/95)

The positive Euler construction reduces another all-degree test to the common divisor of two explicitly rounded integers. The Wilf–Zeilberger test asks whether a product of two reduced denominators at slope \(5/7\) drops below the stated cutoff infinitely often. Only \(O(\log X)\) indices through \(X\) can reach it. The first remaining question is the existence of those sparse indices. [Euler gcd, #107](https://github.com/alephnan/CatalanTranscendence/pull/107) · [Denominator test, #106](https://github.com/alephnan/CatalanTranscendence/pull/106) · [Frequency bound, #108](https://github.com/alephnan/CatalanTranscendence/pull/108)

The same construction at slope zero recovers \(G\) unconditionally from the prime factors cancelled in two consecutive rational approximants. Its proof identifies the limiting prime distribution and the rate of convergence. The arithmetic nature of the resulting growth base \(e^G\) remains open. The prime-index Litsey pencil separately targets exact degree two. [Adjacent denominators, #110](https://github.com/alephnan/CatalanTranscendence/pull/110) · [Prime-index pencil, #94](https://github.com/alephnan/CatalanTranscendence/pull/94)

## Historical DET-0003 prompt · A second positive quadratic determinant

[PR #3](https://github.com/alephnan/CatalanTranscendence/pull/3) already submitted the following family and its all-index obstruction. The [advisory review](docs/reviews/INDEX.md) records the reviewed revision and admission status. Use the original prompt below to reproduce that work. For new assignments, follow AGENTS.md as described above.

> Our ultimate goal is to prove or disprove transcendence of Catalan's constant over $\mathbb Q$. Investigate one route to excluding exact algebraic degree two. Read the master registry, DET-0001/0002 and ENC-0001. Use only the reserved work directory for new notes, code, tests and output.
>
> Let $U_0(X)=X$ and $U_{j+1}(X)=(2j+1)^{-2}-U_j(X)$. Write $H_k=(U_{k+i+j})_{0\le i,j<2}$ and $J=\operatorname{diag}(1,-1)$. Study $\det(H_k+JH_{k+2}J)$. First prove its degree and its nonvanishing at $G$ for every $k$. Identify the coefficient matrix of $X$ and use the moment Gram representation for positivity.
>
> For $k=0,\ldots,8$, derive the ascending polynomial coefficients over $\mathbb Q$, clear denominators, divide by content and choose positive leading sign. Cross-check at three distinct rational arguments against the determinant of the original matrix. For each primitive polynomial record its coefficients, $\ell^1$ norm, enclosure of $P(G)$ and interval for $\|P\|_1|P(G)|$. Use the shared rational enclosure, increasing precision when a sign is unresolved. Compare with the DET-0002 family at the **same degree and index**.
>
> Analyze the linear coefficient at primes $k<p<2k$. Decide whether a uniform lower bound on the normalized score follows, or isolate the precise cancellation or analytic estimate still needed. Finite behavior alone does not settle the limit. Conclude with the exact family affected and the remaining implication to transcendence or algebraicity. Deliver a claim review and the local replay command to the registry steward. End this session after that bounded task.

[Registry](approaches/INDEX.md) · [Resultant criterion and earlier obstruction](approaches/determinants/README.md) · [Shared enclosure proof](approaches/enclosures/README.md) · [Review template](templates/claim-review.md)

## Earlier proposal for a Lean milestone

Formalize the enclosure at $k=0$ first. Define $I_n=\sum_{j=0}^n(-1)^j\binom nj/(2j+1)^2$, $T_N=\sum_{n<N} I_n/2^{n+1}$, and $L_N,U_N$ as in ENC-0001, all over $\mathbb Q$. For every natural $N$, prove after coercion to $\mathbb R$ that $L_N<\sum_{j\ge0}(-1)^j/(2j+1)^2<U_N$ and prove $U_N-L_N\le2^{-(N+1)}$. Include the empty-sum case $N=0$. Use the finite geometric remainder and the positive moment integral.

To count a formal result, record the pinned Lean and mathlib versions, the exact compiled theorem, the build command, and its axiom report. The acceptance target excludes placeholders and new axioms. This is a planned formalization. The current project runs with Python alone.

</details>
