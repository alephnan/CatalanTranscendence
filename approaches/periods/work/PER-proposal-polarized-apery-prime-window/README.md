# PER-proposal-polarized-apery-prime-window · An unavoidable pole at unequal indices

Pair the $n$th Catalan Apéry approximant with the $\lfloor\theta n\rfloor$th, $0<\theta<1$, and polarize a fixed rational quadratic. Can this avoid the denominator obstruction of the equal-index construction? **No for this construction.** For every sufficiently large prime $p$, some coefficient with index strictly below $p$ has reduced denominator with $p$-part exactly $p^2$. This holds even if the very first possible pole cancels. It does **not** decide whether Catalan's constant is algebraic.

| Evidence | Claim and scope |
| --- | --- |
| **Proved here · two short rows** | For rational $\theta$, test $n_0=(p+1)/2$ and the first $n>n_0$ where the short index advances by one. They differ by at most $\lceil1/\theta\rceil$. The two short rows form an invertible matrix over $\mathbb Z_{(p)}$. At least one polarized coefficient has valuation exactly $-2$. [Theorem and proof, §§1–3](proof.md) |
| **Proved here · three short rows** | For every fixed **real** $\theta\in(0,1)$, one of two adjacent pairs among three short rows works, within $\lceil2/\theta\rceil$ steps. The consecutive determinant numerators cannot both vanish modulo $p>13$. [Proof, §2](proof.md#2-which-short-rows-are-independent) |
| **Obstructed · specified arithmetic holonomy test** | CDT Theorem 2.8.4's coefficient hypothesis fails whether or not $P(G)=0$. Fixed nonzero rational rescalings of the variable and fixed nonzero rational-function weights **in the coefficient index** do not help. Even after multiplying each term by CDT's two lcms, the common odd denominator through $N$ has $\liminf(\log M_N)/N\ge4$. No optimality is asserted. [Proof, §4](proof.md#4-the-cdt-obstruction-and-its-denominator-cost) |
| **Conditional · analytic signature** | For $\lambda=((1+\sqrt5)/2)^5$, the unscaled series has radius $\lambda^{-(1+\theta)}$ if $P(G)\ne0$, versus $\lambda^{-(1-\theta)}$ if $G$ is a simple root. Distinguishing the two possibilities for an arbitrary irreducible quadratic remains open. [Proof, §5](proof.md#5-what-the-real-growth-says-separately) |
| **Finite certificate** | Exact arithmetic checks both residue columns modulo $p^2$, every projective direction modulo $p$ in the tested windows, and deliberate first-index cancellations. [Replay](replay.py) · [output](certificate.json) |

## Why the first congruence is not enough

Write $P=a+bX+cX^2$ and $d=b/2$. At the first long pole, integrality only requires $d u_m+c v_m\equiv0\pmod{p^2}$. At the next short row, a second congruence intervenes. The determinant $u_mv_{m+1}-u_{m+1}v_m$ is a unit at all sufficiently large primes for rational $\theta$. Both congruences together force **both** $d$ and $c$ to be divisible by $p^2$ locally. A fixed rational $c\ne0$ is a unit for almost all $p$.

Here is an adversarial control, not a proposed relation at $G$. At $\theta=1/2$ choose the single polynomial
$$
 P(X)=X^2+14630013392931990X-1.
$$
Its middle coefficient $2d$ was chosen by the Chinese remainder theorem to cancel the first pole at all five primes below. It is primitive and irreducible: $d>0$ and $d^2<d^2+1<(d+1)^2$. Valuations are taken **after** exact rational evaluation and reduction.

| $p$ | First long index $n_0$ | First index at short row $m_0+1$ | Valuations there, in order |
| ---: | ---: | ---: | --- |
| 29 | 15 | 16 | $0,-2$ |
| 31 | 16 | 18 | $0,-2$ |
| 41 | 21 | 22 | $0,-2$ |
| 43 | 22 | 24 | $0,-2$ |
| 59 | 30 | 32 | $0,-2$ |

## Claim review and handoff

**Record.** 2026-11-24 UTC, provisional periods-track ID in the title. Rafael Guevara (@alephnan) commissioned this bounded contribution; OpenAI assisted with planning, mathematical derivation, documentation and implementation. Actual authoring-worker model/effort not exposed inside the session. Independent mathematical review and the maintainer's admission decision are pending. Base: `76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e`. Write scope: this directory only; branch `research/PER-proposal-polarized-apery-prime-window`. Budget: 60 minutes including checks. Stop at an all-large-prime obstruction or the first missing estimate. The PR records the tested revision.

**Coordination.** The assignment follows [PR #19](https://github.com/alephnan/CatalanTranscendence/pull/19), head `b5649a8e6884d34c702ddcd6929ac6620d0729c1`. The then-open PRs #30 and #31 and issues #9, #11 and #13 concern other determinant or Padé constructions. The [registry](../../../INDEX.md) and periods-track proposals were checked for overlap; no separate issue or stable ID is requested. The advance is relative to #19's unequal-index handoff; no general literature priority is claimed.

| Dependency | Exact use and verification |
| --- | --- |
| [Zudilin, math/0201024v3](https://arxiv.org/pdf/math/0201024v3), (2)–(4), Theorem 1 | **Source statement checked.** Recurrence, initial data and limit $v_n/u_n=G$ for $G=L(2,\chi_{-4})$. The introduction recalls the lcm form of the prime number theorem. |
| [Zudilin, math/0210423v1](https://arxiv.org/pdf/math/0210423v1), §1, (1) and Theorem 1 (3) | **Source statement checked.** The later theorem gives odd-prime integrality of $u_n,D_{2n-1}^2v_n$. The exponential rates of $u_n$ and $Gu_n-v_n$ are recorded after the hypergeometric formula. No assertion at $p=2$ is needed. |
| [PER-proposal-alephnan-20261123-apery-square](../PER-proposal-alephnan-20261123-apery-square/README.md), head of #19 above | The [adjacent determinant](../PER-proposal-alephnan-20261123-apery-square/asymptotics.md), [first prime-power pole (6)](../PER-proposal-alephnan-20261123-apery-square/denominators.md) and [half-index residue (8)](../PER-proposal-alephnan-20261123-apery-square/shifts.md) are rederived at the required first-power specialization; the previous finite-shift theorem does not apply to a moving short index. Merged predecessor, not independent approval. |
| [Calegari–Dimitrov–Tang, arXiv:2408.15403v2](https://arxiv.org/pdf/2408.15403v2), Theorem 2.8.4 | **Source statement checked.** Requires the stated arithmetic type at every coefficient and separate complex continuation properties. Only its arithmetic hypothesis is tested; the conductor-three independence theorem is not transferred to $G$. |

**Replay.** Run from the repository root, using only the Python standard library:

~~~sh
python -B scripts/verify.py
python -B docs/research-paths/check_seeds.py
python -B approaches/periods/work/PER-proposal-alephnan-20261123-apery-square/replay.py
python -B approaches/periods/work/PER-proposal-polarized-apery-prime-window/replay.py
~~~

The contribution replay compares the regenerated [certificate](certificate.json) as full text; `--emit` prints it. CPython 3.12.14, Linux x86-64, Git 2.56.1. The baseline passed 16 existing tests, matched the 3,617-polynomial certificate and resolved all 436 local Markdown targets. The roadmap seeds passed. The pinned predecessor replay matched 256 adjacent determinants, 106 odd prime powers and 1,271 polynomial-prefix denominators. These are checks of reproducibility, not independent proof review.

**Adversarial checks.** All odd primes through 509 were considered; the certificate names primes excluded by explicit sufficient hypotheses (not counterexamples). Across the two-row rational and three-row tests, including $\sqrt2-1$ via integer square roots, the replay checked 605 good prime/window instances, 155,232 projective directions and 261 signed adjacent determinants. It tests the case where $d,c$ share precisely one $p$ and the integral case where both have $p^2$. At $p=233$, $\theta=2/3$ genuinely needs the alternate pair in the three-row check. The five-prime cancellation above and a coefficient weight concealing three successive poles at seven primes test failures of a first-index heuristic. A separate pair of rational sequences with a **known** quadratic limit checks the signed comparison identity for all 5,151 pairs $0\le m\le n\le100$. The all-index conclusions come from [the proof](proof.md), not numerical extrapolation.

**Verdict and first remaining obligation.** The single polarized sequence at any fixed slope, even after scalar weighting as above, cannot satisfy this particular coefficient test. Neither the arithmetic nature of $G$ nor the isolated first-index congruence for all primes has been decided. A concrete next question is whether a finite **additive** combination of shifted unequal-index sequences at $\theta=1/2$ can kill the long residues at every offset while retaining a nonzero tail. Split even and odd $n$, propagate the short rows by the recurrence, and distinguish an identically vanishing combination from a true denominator improvement. The scalar multiplier theorem does not establish either outcome.

**Integration and credit.** Request scoped incorporation of (2), the local criterion (5), and the resulting denominator obstruction after maintainer review; (7) is a separate real-growth classification, not an algebraicity result. Credit Rafael's assignment, Zudilin's source inputs and #19's half-index mechanism and handoff. No shared-code consumers or registry files were changed. The four proposed files are this claim review, [proof](proof.md), [replay](replay.py), and [certificate](certificate.json).
