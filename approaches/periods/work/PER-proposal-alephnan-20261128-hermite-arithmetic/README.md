# The exact height threshold for the shifted Catalan Hermite–Padé quadratics

**PER-proposal-alephnan-20261128-hermite-arithmetic.** Let $F(z)=\sum_{k\ge0}(-1)^k z^k/(2k+1)^2$, so $F(1)=G=L(2,\chi_{-4})$ for the primitive odd character of conductor four. In the shifted type-I family take $A,B,C\in\mathbb Q[z]$ of degrees at most $n$, with $C(0)=0$ and $R_n=A+BF+CF^2=O(z^{3n+1})$. Let $P_n(X)=A(1)+B(1)X+C(1)X^2$ be primitive integral with positive leading coefficient and $H_n=\|P_n\|_1$. PR #38 establishes uniqueness up to scale and $P_n(G)\ne0$ for every $n\ge1$.

**Proved here.** The ratio of the real evaluation to the primitive coefficient norm has an exact rate over all indices:
$$
 \log\frac{|P_n(G)|}{H_n}=-2\Lambda n+o(n),\qquad
 \Lambda=\frac94\log3-\frac34\log\!\left(27(\sqrt[3]2-1)^3\right)
                =3.031599033741114\ldots .
$$
The complete quadratic score therefore has normalized logarithm $2(\log H_n/n-\Lambda)+o(1)$. This reduces the decision at every fixed exponential margin to a single sequence of positive integers $H_n$. Previously even the real correction relative to the first Taylor coefficient was known only between two exponential bounds.

| Evidence | Consequence |
| --- | --- |
| **Conditional** | If $\liminf_{n\to\infty}n^{-1}\log H_n<\Lambda$, a subsequence of nonzero primitive polynomials of degrees at most two has $H_n|P_n(G)|\to0$. The integer-resultant criterion excludes exact degree two for $G$. |
| **Conditional** | If the shifted primitive growth rate falls below the all-degree threshold $2\Lambda/3=2.021066022494\ldots$ in the lower limit, Schmidt's theorem proves that $G$ is transcendental. |
| **Obstructed** | On every sequence with $n^{-1}\log H_n\ge\Lambda+\epsilon$ for a fixed $\epsilon>0$, the score grows at least as $\exp((2\epsilon-o(1))n)$. In particular any scheme accepting superlinear $\log H_n$ for these primitive shifted witnesses can be retired. |
| **Open** | The actual liminf of the primitive heights is unknown. At equality the subexponential factor decides the score. The arithmetic nature of $G$ remains open. |

A second result concerns the **original** diagonal $A+BF+CF^2=O(z^{3n+2})$ with unrestricted $C(0)$. Its positive-leading primitive specialization has full coefficient norm at most $\exp((11.897361617633834\ldots+o(1))n^2)$. This bound includes every prime and all three coefficients. The earlier $12.6822338\ldots$ bound from PR #29 concerns only the part of the leading coefficient supported on primes $>6n+3$ at indices of exact quadratic specialization. The full-height bound here covers degree drops, while nonvanishing of the original evaluation at $G$ remains open. [All-cofactor bound and common integer lift](applications.md)

## Proof and checks

| Step | Result |
| --- | --- |
| [The two positive measures](ensemble.md) | The two supporting arcs meet at both endpoints. A particle-count estimate handles both logarithmic singularities and compactifies the unbounded exterior cut. The empirical measures concentrate with speed $n^2$. |
| [Explicit equilibrium](equilibrium.md) | The transforms on $w^3=z/(z-1)$ give both measures, uniqueness and the determinant rate $-\tfrac92\log3$. The inner measure has mass two and is the sum of the beta laws with parameters $(1/3,2/3)$ and $(2/3,1/3)$. |
| [Height and first Taylor coefficient](applications.md) | All original cofactors satisfy the sharp upper determinant rate and one attains it. The shifted ratio $R_n(z)/(T_n z^{3n+1})$ has $n$th root tending to $(3((1+z)^{1/3}-1)/z)^3$ for each fixed $z>0$, with the first surviving Taylor coefficient $T_n$ in the same scale. |
| [Inserting particles](insertions.md) | One- and two-particle comparisons control the raw specialized coefficients on both sides of the exterior cut and at its actual point $-1$. They give the necessary height cutoff. |
| [The matching lower bound](dual.md) | Removing particles bounds two dual Cauchy transforms. A polynomial identity equal to 1 at $-1$ gives the reverse rate and the exact primitive-height criterion. |
| [Exact replay](replay.py) and [certificate](certificate.json) | Finite Cauchy measures on both cuts check the signs with fixed inner and exterior nodes, including the dual determinant formulas. Independent rational calculations check the equilibrium constant and evaluate both actual families. |

For the shifted specialization at $G$, each entry below gives the first six decimal places of the $n$th root of $P_n(G)/T_n$ rounded down. Each upper endpoint is the displayed value plus $10^{-6}$. In the two right columns the logarithms are taken **before primitive normalization**, for the prescribed rational cofactor scaling.

| $n$ | Root of the shifted ratio | $\lfloor\log_2 D_n\rfloor$ | Floor of $\log_2$ of the largest absolute original cofactor |
| ---: | ---: | ---: | ---: |
| 1 | 0.387916 | −21 | −19 |
| 2 | 0.434856 | −53 | −51 |
| 4 | 0.456509 | −162 | −159 |
| 6 | 0.463013 | −329 | −325 |
| 8 | 0.466060 | −553 | −548 |
| 10 | 0.467812 | −834 | −828 |
| 12 | 0.468944 | −1173 | −1166 |

The proved limit is $0.474119832060568\ldots$. The [certificate](certificate.json) records the 14 positive-leading primitive polynomials in ascending powers, degrees, heights, coefficient norms and outward signed dyadic intervals for each $P_n(G)$, using 320 terms of ENC-0001. A triple $[a,b,e]$ encloses the value in $[a2^e,b2^e]$. All signs were resolved. The other finite checks include 57 centered beta moments, 529 local count pairs, 48 signed determinant evaluations, six particle-insertion identities and 19 dual polynomial identities. Seven simultaneous integer lifts and their dyadic divisors were checked directly. These finite checks do not determine a height liminf.

From the root with Python 3.10+ and the standard library:
~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261128-hermite-arithmetic/replay.py --check
python -B scripts/verify.py
~~~

## Dependencies, scope and review

| Dependency | Pinned statement and verification |
| --- | --- |
| PER-proposal-alephnan-20261122-beta-grh, PR #14, head `197485b204f1210b8e10878d62db4da1871cd3d7` | Defines the original type-I problem and proves that the changes of Taylor coordinates preserve the primitive endpoint polynomial. Its primitive convention is used throughout. [Quadratic pilot](../PER-proposal-alephnan-20261122-beta-grh/quadratic-pilot.md) |
| PER-proposal-alephnan-20261124-pade-large-prime-content, PR #29, head `125a2f65cc9db68292b84eedeb8113553c2d0183` | Equations (7)–(8) of the border proof give the dyadic finite differences for the actual $u,v$ sequences. Sections 1 and 3 supply the good-prime comparison and lcm asymptotics. The unshifted difference of $v$ is used here. Its rational fraction-free solver was reused, and its 24-index reference replay passed. [Border proof](../PER-proposal-alephnan-20261124-pade-large-prime-content/border-bound.md) |
| PER-proposal-alephnan-20261124-hermite-normality, PR #38, head `af6d32c31100d385f2724ba8c069b1099d35a5d0` | Weight equations (1)–(3) give the actual continuous measures and the odd alternant. Kernel equation (4) gives the shifted normalized remainder, with $\deg q\le n-1$ after reversal. Its eight-index replay passed. [Weights](../PER-proposal-alephnan-20261124-hermite-normality/weights.md) · [Kernels](../PER-proposal-alephnan-20261124-hermite-normality/kernels.md) |
| ENC-0001 and DET-0001, base `9563b902a69e74bb37496c33d32a129ca894df1f` | The exact enclosure is used in the finite certificates. The bounded-degree resultant gives the conditional implication from the shifted score, with a nonzero evaluation and the same primitive normalization. [Enclosures](../../../enclosures/README.md) · [Resultants](../../../determinants/README.md) |
| External context | Cauchy two-matrix models and their three-sheeted curves were studied by Bertola, Gekhtman and Szmigielski. The proofs here give the equilibrium and the estimates for these particular touching arcs and weights. The ordinary prime number theorem is used in (16). Historical priority is unassessed. [Cauchy two-matrix model](https://arxiv.org/abs/0804.0873) · [NIST DLMF](https://dlmf.nist.gov/25.16.E3) |

**Research record.** Rafael Guevara (@alephnan) directed the investigation and requested the private contribution. OpenAI Codex derived the argument, implemented the checks and replayed the predecessors. The runtime model variant and reasoning effort were not exposed. On November 28, 2026 the parent assignment reserved this one directory on a dedicated feature branch from canonical main `9563b902a69e74bb37496c33d32a129ca894df1f`, within the coordinated 240-minute ceiling. The bounded question was whether issue #13's type-I systems admit a sharp analytic or primitive-height estimate. The first tests were the signed fixed-node determinant and the positive-measure equilibrium conditions. The stopping condition was a proved sharp estimate with a test on the same arithmetic normalization. The parent checked the open submissions. PRs #89 and #90 cover the separate triangle-period pencils. No stable ID or shared registry changes are assumed. [Issue #13](https://github.com/alephnan/CatalanTranscendence/issues/13)

**Verification and review status.** On Windows with CPython 3.12.2 and Git 2.46.0.windows.1, the contribution replay and both named predecessor replays passed. The repository baseline passed all 16 tests, reproduced 3,617 finite exclusions and resolved 1,693 local Markdown links. The finite proof checks use rational arithmetic and exact integer comparisons. These are author checks. Independent human review is pending. No formal proof build was performed.

**Integration and first remaining obligation.** The proposed registry entry records the exact primitive-height threshold for the shifted conductor-four type-I quadratics and the full-height upper bound for the original diagonal. Preserve the original #14, #29 and #38 packages and their credit. Retire only the shifted coefficient-norm strategy on sequences with primitive height above (20) by a fixed exponential margin. The first remaining arithmetic question is whether the shifted $H_n$ can be at most $\exp((\Lambda-\epsilon)n)$ at infinitely many actual indices. Measuring the specialization gcd of the jointly primitive shifted Taylor kernel, particularly its odd part, is a concrete test. A proof of $\liminf \log H_n/n>\Lambda$ would retire the full shifted coefficient-norm test. Scoped mathematical review is requested. Admission and integration belong to the maintainer.


**All degrees.** Let $\lambda_*=\liminf n^{-1}\log H_n$ for the shifted primitive integer polynomials. The same exact analytic rate and Schmidt's theorem on approximation by polynomials imply that $\lambda_*<2\Lambda/3=2.021066022494\ldots$ would prove the transcendence of $G$. If $G$ had exact degree $d$, the necessary height floor is $2\Lambda/\min(d,3)$. The arithmetic inequality remains open. The campaign's separate primitive-height reader identified this corollary and checked the reverse partition comparison, both dual determinants, and the specialization identity; the coordinator verified the application of Schmidt. [All-degree proof, (31)–(32)](dual.md#4-a-single-primitive-height-condition-implies-transcendence)

The all-degree cutoff was added to the rational-interval certificate. The updated replay reproduced it and the full baseline again passed, including 1,694 resolved local links.
