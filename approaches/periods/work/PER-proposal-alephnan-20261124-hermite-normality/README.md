# PER-proposal-alephnan-20261124-hermite-normality · At most one exceptional zero for the original Catalan Padé remainder

**Proved here.** For every $n\ge1$, the original diagonal Taylor equations for $1,F,F^2$ have a unique rational solution up to scale with $C(0)\ne0$. On $\mathbb C\setminus(-\infty,-1]$ its remainder has at most one zero beyond the $3n+2$ prescribed at the origin, counting multiplicities. A nonzero exceptional zero is real and simple. The reversed $C$ polynomial has $n$ simple real roots and at most one in $[0,1]$. These statements use the original coefficient system of PRs #14 and #29. They separate uniqueness at the expansion point, nonzero specialized polynomial, the value $C(1)$, and the value of the remainder at $G$.

A nearby type-I problem fixes $C(0)=0$ and prescribes order $3n+1$. Its remainder has *exactly* that order, has no further zeros on the principal slit plane, and satisfies
$$
2^{-2n-1}<\frac{P_n(G)}{T_n}<1
$$
when the specialization $P_n$ is made primitive and the first nonzero Taylor coefficient $T_n$ is taken in the same scale. The coefficient norm times $|T_n|$ is a purely rational proxy for the quadratic resultant score, with at most $2n+1$ bits of uncertainty. This is an infinite family of degree-at-most-two nonvanishing witnesses. The growth of their primitive coefficients remains the arithmetic question.

| Reading order | Content |
| --- | --- |
| [Weights and sign](weights.md) | Explicit ordinary positive moment densities for both coefficient blocks and a Cauchy representation on two exterior cuts. The odd-sized mixed determinant is sign-definite. |
| [Kernels and arithmetic](kernels.md) | Original diagonal rank and real roots, shifted nonvanishing and matched ratio, a lower bound retaining the full-triple specialization gcd. |
| [Principal-branch zeros](zeros.md) | Upper sign-change bound, conjugate zero and multiplicity accounting, rational test for the original positive axis, complete classifications at eight indices. |
| [Replay](replay.py) and [exact records](certificate.jsonl) | Checks of the two-cut determinant, exact rational kernels, Sturm counts, primitive scores and signed intervals. |

## Finite evidence

For $n=1,\ldots,8$ the shifted polynomial always had degree two. Its primitive coefficient norm times its absolute value at $G$ was already in $(2^{1890},2^{1891})$ at $n=8$. Here $d$ is the specialization gcd after joint primitive normalization of **all** polynomial coefficients of $A,B,C$. The counts in the final column refer to the **original** diagonal remainder.

| $n$ | Shifted $d$ | $\lfloor\log_2(\|P_n\|_1 |P_n(G)|)\rfloor$ | Additional original zeros on the principal branch |
| ---: | ---: | ---: | --- |
| 1 | 1 | 24 | 0 |
| 2 | 2 | 98 | 0 |
| 3 | 4 | 231 | 0 |
| 4 | 8 | 444 | 0 |
| 5 | 16 | 711 | 1 in $(16384,65536)$ |
| 6 | 32 | 1032 | 0 |
| 7 | 64 | 1405 | 1 in $(16384,65536)$ |
| 8 | 128 | 1890 | 0 |

The JSONL file records each shifted primitive polynomial in ascending powers with positive leading coefficient, its degree, height, coefficient norm, rational $T_n$ and outward signed dyadic interval for $P_n(G)$. The triple $[a,b,e]$ means $[a2^e,b2^e]$. The three Sturm counts are for $(-\infty,0),(0,1),(1,\infty)$, with endpoints separately checked. The calculations certified every reported sign. The eight observed gcds do not establish a general power of two.

## Reproduction and provenance

Run from the repository root with Python 3.10 or later and its standard library.

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261124-hermite-normality/replay.py --check
python -B scripts/verify.py
~~~

The package replay uses three discrete measures with nodes on both exterior cuts as adversarial tests of the determinant sign and expectation identity. It solves both Taylor systems over the rationals at each $1\le n\le8$, checks 24 strict remainder bounds at $z=1/2,1,2$, and classifies all original principal-branch zeros at those eight indices. The Linux/CPython 3.12.14 baseline passed 16 tests and reproduced all 3,617 saved enclosures. These are author checks. No formal proof build or independent human review was run.

Rafael Guevara commissioned and directed this private research assignment on 2026-11-24. OpenAI Codex derived the proofs and prepared the replay. Exact runtime model variant and effort were not exposed to the contributor. The parent assigned this unique directory in a separate worktree and a 400-minute overall research ceiling. The bounded question was whether the actual type-I systems have an all-index rank or remainder theorem. The stopping condition was a proved analytic theorem and a reproducible accounting of the remaining primitive height. Base and dependency revision: `76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e`. The PR records the submitted head. Refs #13.

- [PR #14](https://github.com/alephnan/CatalanTranscendence/pull/14), head `197485b204f1210b8e10878d62db4da1871cd3d7`, supplied the original diagonal definition, the Möbius change of variables and exact rational kernel solver. Its [pilot](../PER-proposal-alephnan-20261122-beta-grh/quadratic-pilot.md) and [local test](../PER-proposal-alephnan-20261122-beta-grh/prime-factors.md) were read. The new proofs start from the defining coefficients.
- [PR #29](https://github.com/alephnan/CatalanTranscendence/pull/29), head `125a2f65cc9db68292b84eedeb8113553c2d0183`, supplies the [original matched border](../PER-proposal-alephnan-20261124-pade-large-prime-content/real-border.md) and the finite reference triples reproduced at indices 1 through 8. Its arithmetic bounds are independent of the new sign proofs.
- [ENC-0001](../../../enclosures/README.md), as present on the base, supplies the 256-term enclosure of $G$ for the finite shifted certificates. [DET-0001](../../../determinants/README.md) gives the bounded-degree resultant implication for a hypothetical quadratic $G$. Neither proof uses an assumption on the actual algebraic degree of $G$.
- The literature on perfect Nikishin systems motivates looking for Cauchy transforms. The exterior measure here has support on both sides of $(0,1)$. The argument proves the precise mixed determinant sign directly. No literature-priority claim is made. [Fidalgo Prieto and López Lagomasino, 2011](https://doi.org/10.1016/j.jat.2011.03.004)

**Verdict and next obligation.** Scoped mathematical validation is requested for the rank, root-count and normalized-ratio theorems and the eight finite classifications. For the original family one possible simple real zero and a possible root of $q$ at $-1$ remain distinct open questions. For the shifted family the next test is to bound $H_0/(d^2D)$ in equation (6) of the kernel proof, starting with odd primes dividing the specialization gcd. An estimate larger than $2^{(2+\epsilon)n}$ eventually would rule out a useful quadratic score for this shifted family. An infinite subsequence with $\|P_n\|_1 |T_n|\to0$ would instead exclude algebraic degree two. Neither asymptotic is proved. Algebraicity and transcendence of $G$ remain open.

**Proposed integration and credit.** Record the two-cut moment weights, the original diagonal zero-count bound and the shifted normalized-ratio theorem in the periods track after mathematical review. Credit Rafael Guevara for the research project and assignment, the contributors of #14/#29 for the original system and specialization, and OpenAI Codex for this scoped derivation and replay. The package changes no shared implementation or historical record.
