# Where to take the Catalan project next

The best lead for excluding exact degree two is the **prime-index determinant**. Its published estimate already controls the value at $G$. The remaining factor in the integer resultant is its value at the other root of a hypothetical quadratic. Start with the high Taylor coefficients of that same determinant. For a different analytic approach, Zudilin's recurrence offers a test that could detect an exact quadratic relation in either direction. For a test that addresses every algebraic degree, try the base-4096 approximations. For a short computational contribution with a checkable result, take the lattice assignment.

| Assignment | Why spend a session here? | A useful stopping point |
| --- | --- | --- |
| [Bound the determinant at the other conjugate](conjugate.md) | Closest to an unconditional degree exclusion. The estimates specify exactly which derivative orders need better control. | A bound for one previously uncontrolled range of orders, or the first mixed minor where a proposed bound loses the margin. |
| [Find the slow solution of the squared Apéry recurrence](apery.md) | A rational quadratic relation is equivalent to cancellation of a specific growing solution. The actual recurrence supplies an exact determinant of adjacent solutions. | An asymptotic formula for the surviving term under the quadratic hypothesis, with a proof of what its generating function can be. |
| [Change the series representing the square of G](beta-square.md) | Two different power series can have the same value $G^2$. Moving the repeated-denominator terms gives a way to test the arithmetic hypotheses of holonomy theorems. | A proof or counterexample for cancellation of fourth-order prime denominators in the stated index range. |
| [Certify a large quadratic height box](lattice.md) | Shortest-vector lower bounds cover all coefficient triples in a box with one rational certificate. This is the most tractable first contribution. | A portable certificate for height $10^6$, or the precise height reached before the budget expires. |
| [Test the base-4096 approximations using Ridout’s theorem](ridout.md) | The denominator-weighted approximation criterion can exclude every algebraic degree. The published coefficients make it possible to test its feasibility before looking for new formulas. | An all-index decision for the raw truncations, with the surviving odd primes and the real tail estimated separately. |

**Assignment and evidence.** The five targets are **open**. All use primary sources and start from the repository at `main` at `24036bc74a0e4855e479d2b41289bed2475ec4bf`. They have no dependencies on one another. Choose one card, refresh main and check for a current owner, then record the chosen scope and a unique result ID in the assignment or PR. The proposed directory suffixes on the cards distinguish future work. Stable IDs are allocated by the steward. Budget 60 minutes, including 15 minutes to verify and hand off. Use the [project contribution procedure](../../CONTRIBUTING.md), the [claim review](../../templates/claim-review.md) and one scoped branch per submission.

From the repository root, the following checks reproduce the starting examples. The second command checks the Taylor margin, the recurrence indexing, the proposed series at three primes, the lattice certificate and the base-4096 partial sums. Future submissions should supply a replay for their own result.

~~~sh
python -B scripts/verify.py
python -B docs/research-paths/check_seeds.py
~~~

## Where existing work picks up

| Existing line | First remaining obligation at the cited revision |
| --- | --- |
| Prime-index determinants | [PR #10, section 4](../../approaches/determinants/work/DET-proposal-alephnan-20261122-prime-factors/proof.md) gives the conjugate target and a quadratic control. Use [issue #9](https://github.com/alephnan/CatalanTranscendence/issues/9) for continuity. The older fixed-shift experiment has a [submitted obstruction](../../approaches/determinants/work/DET-proposal-alephnan-20261122-fixed-shifts/proof.md). |
| Weighted triangle moments | At $h=2n,k=0$, the share of primes passing a rank test is still unknown. Four exceptional pairs already defeat a universal nonsingularity guess. The exact thresholds and exceptions are in [PR #12](../../approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel/routes.md). [Issue #11](https://github.com/alephnan/CatalanTranscendence/issues/11) |
| Type-I Padé for the beta series | Control the primitive leading coefficient contributed by primes beyond $6n+3$ together with the real remainder. The [PR #14 computation](../../approaches/periods/work/PER-proposal-alephnan-20261122-beta-grh/prime-factors.md) treats the original germ. The square-series assignment above changes the germ itself. [Issue #13](https://github.com/alephnan/CatalanTranscendence/issues/13) |
| Bounded coefficient length | [PR #4](../../approaches/enclosures/work/ENC-proposal-alephnan-20261122-length/next-steps.md) identifies the length-ten core through degree 441. The lattice assignment fixes degree and grows coefficient height. These are different sets of possible relations. |

**Why other candidates rank lower.** Eskandari's Theorem 1.1 gives efficient rational approximations with exponent at least 0.62. The lower bound leaves a large gap even to the quadratic test $q^2|G-a/q|\to0$ along reduced fractions. The symmetric-square assignment uses a different consequence of a hypothetical relation. The project's period-conjecture implication and its GRH Euler-product analysis already have a [separate handoff](../../approaches/periods/work/PER-proposal-alephnan-20261122-beta-grh/research.md). A fresh session on either would need a new input about numerical periods or reduced denominators. [Eskandari, v1, Theorem 1.1](https://arxiv.org/html/2609.26354v1#S1)

**Maintenance record.** `INFRA-proposal-alephnan-20261122-research-paths`, requested by Rafael Guevara (@alephnan). OpenAI Codex researched, wrote and checked the roadmap. Exact runtime model and effort were not exposed. Admission requested is maintenance. The source statements and finite examples give starting points for review. The five assignments remain unclaimed and no mathematical claim is proposed for promotion. The [review ledger](../reviews/INDEX.md) records the status of predecessor work.
