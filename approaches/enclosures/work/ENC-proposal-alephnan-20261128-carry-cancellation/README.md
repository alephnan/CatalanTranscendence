# The primitive denominator on almost the entire Catalan WZ grid

**ENC-proposal-alephnan-20261128-carry-cancellation.** For the actual rational endpoints $R(n,k)=a/q(n,k)$ of the Hessami Pilehrood–Hessami Pilehrood approximation to real $G=L(2,\chi_{-4})$, the prime powers missing from the individual lower bound in PR #100 usually survive reduction. For each fixed $\gamma>0$, among **all** integer endpoints $n\ge1$, $k\ge0$, $n+k\le X$, at most $O_\gamma(\log(2X))$ violate
$$
               |\log q(n,k)-n\Lambda(k/n)|<\gamma(n+k).
$$
The explicit $\Lambda$ is twice the full proportional prime-interval length plus the additional mass of cubic carry primes. On every bounded slope cone the same logarithmic count holds with the sharper tolerance $\gamma n$. [Full theorem, (1), (6) and (7)](proof.md)

**Generic-slope retirement.** Outside one set of slopes of Hausdorff dimension zero, the denominator rate on $k=\lfloor tn\rfloor$ equals $\Lambda(t)$ along every sequence of indices. On any such slope the scalar Roth test and the stated rational diagonal-contact mixed tests at every fixed bidegree have exponentially growing products. This removes those slope families from these specific approaches to transcendence. Membership of an explicitly prescribed rational slope in the exceptional set remains open. [Dimension and real-error argument](proof.md)

**Growth constants.** For every rational slope, the proof also identifies the additional cubic-prime mass as a nonzero algebraic linear combination of logarithms of algebraic numbers. Baker's theorem implies that both the logarithmic growth rate and its exponential are transcendental. This assertion concerns denominator growth. [Arithmetic of the growth rate](proof.md)

**The fixed candidate $t=5/7$.** With $Q_n=q(n,\lfloor5n/7\rfloor)q(5n,\lfloor25n/7\rfloor)$, the typical value of $\log Q_n/n$ is $6\Lambda(5/7)$, between 69.144 and 69.150, with $O_\gamma(\log(2X))$ exceptions to any fixed tolerance. The proposed transcendence tests require this rate below about 14.93 or 15.39 on infinitely many rows. Every infinite sequence of hits of either concrete integer cutoff has successive indices separated by a multiplicative factor bounded away from one. The existence of infinitely many sparse hits is unresolved. At $n=192$ the actual product uses 19,087 bits; the two cutoffs use 4,136 and 4,264 bits. [Fixed-ray result and proof of the spacing](proof.md) · [Exact certificate](certificate.json)

## Evidence and dependencies

| Status | Scope |
| --- | --- |
| **Proved here** | A common odd factorial divisor for every normalized path increment gives log height $O_T(m(1+\log(1+N/m))+\log(N+2))$ over a total displacement $m$. This includes horizontal-only and vertical-only moves. [Proof](displacements.md) |
| **Proved here using PR #100** | A protected prime lost by one endpoint must divide its normalized path denominator. A carry prime lost by two endpoints must divide the numerator of their normalized difference. Summing these charges in short rectangles yields the stated count over the full grid and the stronger two-point spacing threshold. [Prime charges, (3) and (4)](proof.md) |
| **Obstructed** | No positive-density set of rows can meet the fixed $5/7$ cutoffs, and no generic fixed floor-ray can meet the specified scalar or diagonal-contact mixed tests even on a sparse subsequence. The project goal concerns all algebraic degrees of the real $G$ and remains open. |
| **Finite certificate** | The replay tests divisibility for each cleared rational summand, verifies both kinds of lost prime factor across changes of cell, and brackets the integral for $\Lambda$ with rational arithmetic. [Replay](replay.py) · [Output](certificate.json) |

The base is canonical main at 9563b902a69e74bb37496c33d32a129ca894df1f. Rafael Guevara directed the November 28, 2026 research campaign and authorized research PRs. The coordinator reserved this ID for a 30–40 minute follow-up on the primitive height gap in the WZ test. The stopping condition was a new quantitative estimate on the actual reduced denominators or a documented obstruction. An OpenAI Codex research worker derived the proof, implemented the replay and ran the author checks. The running model variant and effort were not exposed. All submitted files lie in this directory on its matching research branch.

- **Primary input.** Hessami Pilehrood and Hessami Pilehrood (2010), Theorem 3 and Corollary 2, specialized at zero and divided by four. The two rational path steps used here are the published WZ pair. [Primary paper, pp. 232–233](https://dmtcs.episciences.org/504/pdf#page=10)
- **Submitted predecessor.** ENC-proposal-alephnan-20261128-alternative, PR #100 at 243887a4031df7d0dea1a76b7fabd21483e197cb. We use its endpoint identity and distinctness, its real rate and dyadic errors, the exact large-prime valuation of a horizontal increment, the no-carry residue and upper exponent in the carry cell, and its primitive upper bound and $n=o(k)$ asymptotic. The matched local replay and its finite exceptional coarse numerators are documented in #100. Its published proof, replay and certificate blobs were compared against the locally replayed files. The present conclusions inherit this submitted and unpromoted mathematical input. [Pinned arithmetic package](https://github.com/alephnan/CatalanTranscendence/tree/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative)
- **Application and limits.** DET-proposal-alephnan-20261128-mixed-endpoints, PR #104 at af445270c8a33571d294c07415d4848437553c9b, gives the conditional all-degree implication using the smaller fixed integer cutoff. DET-proposal-alephnan-20261128-tensor-rank, PR #106 at d35481331f8c9ca6ed4c3c940c7ee73746af0a85, gives the larger cutoff using fixed higher bidegrees. The primitive-height theorem and the spacing of either numerical cutoff use no transcendence implication. The last part of the proof includes the local multiplicity calculation needed for the generic-slope retirement. [PR #104](https://github.com/alephnan/CatalanTranscendence/pull/104) · [PR #106](https://github.com/alephnan/CatalanTranscendence/pull/106)
- **Classical inputs.** The ordinary prime number theorem for fixed proportional intervals, Legendre's formula for factorial valuations, Stirling's formula, and the definition of Hausdorff measure. All limiting statements here use the analytic and arithmetic argument; the finite replay supplies separate checks. [PNT](https://dlmf.nist.gov/27.12) · [Stirling](https://dlmf.nist.gov/5.11)

## Reproduction and integration

Run from the repository root with Python 3.10 or later and the standard library. The author used CPython 3.12.2 and Git 2.46.0.windows.1 on Windows.

~~~sh
python -B scripts/verify.py
python -B approaches/enclosures/work/ENC-proposal-alephnan-20261128-carry-cancellation/replay.py
~~~

The baseline passed all 16 tests, reproduced the 3,617 original polynomial exclusions, and resolved all 1,675 local Markdown links. The contribution replay covers 5,388 cleared summands in 408 rectangles, 3,207 weighted prime comparisons, 8,677 charges for pairs losing the same carry prime, and 10,051 changes of cell. Its output reports the exact denominators and the interval calculations separately.

For the integral certificate put $z=1/x$. At rational $t=a/b$, the cubic indicator is periodic of period $b$ in $z$. Its support starts beyond $1/(2t+4)$ since its first possible half-step is $z=1/2$. The replay partitions one period at every fractional-part boundary, integrates each positive cell $[A,B]$ in period $j$ as $1/(jb+A)-1/(jb+B)$, and rounds outward. The discarded tail after 1,024 periods is at most $1/(1024b)$. In particular $11.524524\le\Lambda(5/7)\le11.524666$. The exact grid checks include noncomparable points in a rectangle, horizontal moves at $h=0$, zero shifts, a prime whose cell changes within a block, loss of a protected prime, and several endpoints losing the same carry prime. The detailed bounds and witness indices appear in the saved output. These are author-side tests; they do not decide a prescribed infinite subsequence. [Exact certificate](certificate.json)

**First remaining obligation.** At $t=5/7$, determine whether the sparse exceptional rows can hit one of the explicit transcendence cutoffs infinitely often. A pointwise lower bound ruling them out would retire that prescribed slope. The general height law alone allows such a sequence.

**Proposed integration.** Record the grid-wide primitive-height rate and the zero-dimensional exceptional slope set. Retire positive-density cutoff searches, dense index schedules at the severe threshold, and generic floor-rays for the specified real and mixed tests. Preserve the precise sparse question for explicitly chosen slopes and the previously documented local residue formulas. Credit the primary WZ authors, the #100 and #104 workers, the separate arithmetic review worker for the Fourier and Baker argument, and Rafael Guevara. The maintainer determines admission and promotion; this package changes no shared code or prior evidence.
