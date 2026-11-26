# Irreducible approximants to Catalan's constant with all conjugates under control

**DET-proposal-alephnan-20261125-separated-supports, determinants track.**
Can one produce genuine squarefree integer polynomials of every requested
degree that are nonzero at the real $G=L(2,\chi_{-4})$, locate every root,
and pay the primitive height required for a degree exclusion? Two
constructions answer the first two parts. For the explicit Chebyshev
pencil, a prime-window calculation settles the resultant question against
that family. The full disjoint-support determinant still has an open
primitive-height problem.

| Evidence | Conclusion |
| --- | --- |
| **Proved here** | For every $r\ge1$, a rational affine moment determinant with $r$ disjoint supports has exact degree $r$ and $r$ distinct real roots strictly below $G$. Its exterior-point matrix is strictly totally positive, including every off-principal minor. By fixing suitably separated rational intervals and unequal block sizes, every root approaches $G$ exponentially at an individually bounded rate. [Sign and simplicity](roots.md) · [All root rates](rates.md) |
| **Proved here** | For every $r\ge1$, an integral symmetric matrix with irreducible characteristic polynomial modulo 2 gives a Chebyshev pencil whose primitive polynomial is irreducible over $\mathbb Q$. Its conjugates are $G-\delta_i$, with $-\log\delta_i=b n_i+O_r(1)$, $b=2\log(3+\sqrt8)$, for any nondecreasing positive degree profile. Its primitive height is $\exp(O_r(N))$ with $N=\sum n_i$. [Construction and primitive normalization](irreducible.md) |
| **Obstructed** | For every fixed rank and fixed admissible integral translation, the actual primitive leading coefficient satisfies $\log q\ge(16/3-o(1))N$. Hence $P(G)\ge\exp[(16/3-b-o(1))N]$ on every profile. The proof computes a polynomial coefficient modulo each large prime, bounds the exceptional prime divisors of fixed-index Pell numbers, and proves that the retained prime powers survive removal of the determinant's content. [Prime-window proof](prime-window.md) |
| **Proved here** | Rounding each rational diagonal constant upward to an even integer preserves irreducibility, all root rates, and the sign at $G$. The rounded pencil satisfies $q\mid\prod_i T_{n_i}(3)^2$ and $0<P(G)\le C_r$ for fixed translation. This is a different, index-dependent translation. [Bounded rational corrections](irreducible.md) |
| **Conditional** | For any fixed-rank family of one-sided, converging root clusters, a strict power saving for the product of all Taylor coefficients at $G$ would prove transcendence, in all algebraic degrees, by Schmidt's subspace theorem. The coefficient vectors eventually escape each fixed proper real subspace. Neither the disjoint-support nor the rounded family has the required primitive saving here. [Criterion and principal-minor check](criteria.md) |

All assertions of nonvanishing evaluate the polynomial at the actual
alternating odd-square series. A polynomial whose own roots are
irreducible algebraic approximants to $G$ does not give an algebraic
equation for $G$.

## Finite certificates

The saved data store every tested positive-leading primitive polynomial
in ascending powers, its height and length, and outward rational
intervals for $P(G)$ and each individual root. Dyadic intervals use a
signed power of two and two integer numerators. Sturm counts give one
root in each displayed interval. A separate discrete computation
compares each ordered minor with its signed exterior-point integral.

| Selected family | Parameters | Bits in $q$ | Certified $-\log_2(P(G)/q)$ |
| --- | --- | ---: | ---: |
| Disjoint supports | $C=8$, $(2,4,8)$ | 909 | $(58,59]$ |
| Fixed Chebyshev translation | $(2,4,8)$ | 191 | $(55,56]$ |
| Rounded Chebyshev translation | $(2,4,8)$ | 66 | $(55,56]$ |

[13 disjoint pencils and 88 ordered minors](certificate.json) ·
[19 fixed-translation and five rounded pencils](irreducible.json) ·
[Exact prime-window checks](prime_window_replay.py)

Run from the repository root using Python 3.10 or later and its standard library.

~~~sh
python -B approaches/determinants/work/DET-proposal-alephnan-20261125-separated-supports/replay.py --check
python -B approaches/determinants/work/DET-proposal-alephnan-20261125-separated-supports/irreducible_replay.py --check
python -B approaches/determinants/work/DET-proposal-alephnan-20261125-separated-supports/prime_window_replay.py --check
python -B scripts/verify.py
~~~

## Claim review and integration

**Record.** Rafael Guevara (@alephnan) directed the November 25, 2026
research assignment. The coordinating run authorized 300 minutes; this
scoped investigation received 80 minutes. OpenAI Codex contributors
derived the determinant construction, the primitive prime-window
obstruction, and the all-degree subspace criterion. The actual runtime
variant and effort were not exposed. The work is confined to this
result directory, based on canonical commit
`5bdc0efbb852d3d81a47e25972f5e19c8a44a577`. Python 3.12.14 and Git
2.56.1 were used. Canonical main was rechecked at the same revision. All three dedicated replays passed. The repository verifier passed its 16 tests, reproduced all 3,617 saved cases and resolved 1,165 local links. The prime-window replay checked 2,540 single-pole windows through $n=100$, including 32 zero residues, and 93 primitive valuations across 11 overlapping profiles. The criterion's principal-minor bound was proposed by
a colleague agent. That agent checked the disjoint-support sign, marked
weights, equality signs, and the symmetric finite-field lift. Two
contributors derived the decisive residue congruence independently, via
a binomial sum and a generating series. These author and collaborator
checks are advisory. No formal proof build or global novelty review was
performed.

**Dependencies and overlap.** At the stated base, DET-0001 gives the
fixed-degree integer-resultant criterion. ENC-0001 supplies the
alternating-sum enclosure used only in the finite replay, with shared
implementation blob `1fb285e1a947e624dbaa0fae11925d95e20126b0`.
The real-root and primitive-bound work on the earlier shifted pencils
uses growing determinant degrees and different moment matrices. The
trace-invariant pencil is affine in $G^2-tG$, and the scalar Padé
Christoffel estimate treats one rational approximant. The present degree
is fixed by the number of marked points; every off-principal marked
minor and every distance are controlled. The classical disjoint-support
moment identity, Perron–Frobenius, Chebyshev extremality, the prime
number theorem, and Schmidt's subspace theorem are identified where
used. [DET-0001](../../README.md) · [ENC-0001](../../../enclosures/README.md) · [Critical-spectrum predecessor](../DET-proposal-alephnan-20261124-critical-spectrum/README.md) · [Trace-invariant predecessor](../DET-proposal-alephnan-20261124-trace-invariant/README.md) · [Scalar Padé predecessor](../../../periods/work/PER-proposal-alephnan-20261124-ramanujan-pade/README.md)

PR #59 at `18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29` proves its
Taylor-contact transfer for integer forms $P(y,X)$ at a specified raw
centered height. PR #71 at `2c574fa1ef4b52ee6c86d713e214425c9446940e`
derives endpoint multiplicity for forms satisfying those height and
contact hypotheses. PRs #60 and #68 address endpoint factor escape and
height-one matched examples. These are checked predecessor statements;
none supplies a lift of the primitive polynomials in this contribution
with the required height and Taylor order. The resultant and subspace
tests here use their own actual polynomials and their own evaluated
distances.
[PR #59](https://github.com/alephnan/CatalanTranscendence/pull/59) · [PR #60](https://github.com/alephnan/CatalanTranscendence/pull/60) · [PR #68](https://github.com/alephnan/CatalanTranscendence/pull/68) · [PR #71](https://github.com/alephnan/CatalanTranscendence/pull/71)

**Verdict and next obligation.** Request scoped mathematical review and
archival intake of the two constructions, the complete fixed-translation
obstruction and the one-sided subspace criterion. The first open
arithmetic target is an upper bound on the *primitive* leading
coefficient of the disjoint-support determinant meeting (6) for a fixed
target degree or (15) for all degrees. A bound for one diagonal
Chebyshev moment does not price this larger determinant. The concurrent
integral-moment-corrections contribution studies a separate
integer-polynomial correction and scheduled slopes. Credit its separate
arithmetic conclusions to its contributors. This package establishes
neither a new degree exclusion nor an algebraicity relation for $G$.
No change to shared code, registry or earlier claims is proposed here.
