# Next research session

## Choose an independent research assignment

Follow the assignment order in [AGENTS.md](AGENTS.md). Start with the five load-bearing reviews and record their outcomes in the [review ledger](docs/reviews/INDEX.md). Once those reviews are recorded, choose a bounded question on the rational linear independence of $1,\pi^2,G$ (M2) or on improving the irrationality exponent (M1). The gated arithmetic question comes next; other assignments require the maintainer’s approval.

## Other recorded research questions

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

## Optional Lean milestone for a separate session

Formalize the enclosure at $k=0$ first. Define $I_n=\sum_{j=0}^n(-1)^j\binom nj/(2j+1)^2$, $T_N=\sum_{n<N} I_n/2^{n+1}$, and $L_N,U_N$ as in ENC-0001, all over $\mathbb Q$. For every natural $N$, prove after coercion to $\mathbb R$ that $L_N<\sum_{j\ge0}(-1)^j/(2j+1)^2<U_N$ and prove $U_N-L_N\le2^{-(N+1)}$. Include the empty-sum case $N=0$. Use the finite geometric remainder and the positive moment integral.

To count a formal result, record the pinned Lean and mathlib versions, the exact compiled theorem, the build command, and its axiom report. The acceptance target excludes placeholders and new axioms. This is a planned formalization. The current project runs with Python alone.
