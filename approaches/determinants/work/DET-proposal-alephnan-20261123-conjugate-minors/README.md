# Exact degree of Litsey’s prime-index Catalan polynomial

**Proved here, submitted for mathematical review.** For every sufficiently large prime $p$, Litsey’s mixed-moment determinant for $G=L(2,\chi_{-4})$ has **degree exactly $53p$** over $\mathbb Q$. Its highest coefficient in the rational determinant has $p$-adic valuation $-10p$. At those primes every root in $\overline{\mathbb Q}_p$ has valuation exactly $-2$. Write $Q_p=(53p)!D_p\Delta_p$ for the published integer polynomial and $C_p$ for its positive content. The [proof](proof.md) expresses the highest coefficient in terms of three fixed rational determinants of size 58. A single prime, 1009, certifies that all three are nonzero.

For the quadratic-conjugate problem, this shows that the last term in the proposed absolute Taylor estimate actually occurs. Its absolute size in the published integer polynomial has logarithm at least $(106+o(1))p^2$, even after multiplying it by the $53p$th power of any fixed positive distance. The published bound at $G$ is $|Q_p(G)|\le e^{-54.68745p^2}$. To make the roadmap’s absolute bound work with a strict exponential margin, the coefficient gcd $C_p$ would have to contribute more than $25.656275$ per $p^2$ in $\log C_p$ along the chosen primes. The index prime itself contributes exactly $53\log p$ in Litsey’s normalization. Whether the other primes supply this content, or the signed evaluation at the conjugate supplies sufficient cancellation, remains **open**. [Derivation and quantifiers](proof.md#5-the-conjugate-estimate-now-has-a-necessary-content-bound)

A second consequence controls signed values at many candidate traces. For each sufficiently large $p$, at most $53p$ reduced rational traces $r$ with denominator at most $e^{0.48p}$ can satisfy $|Q_p(r-G)|\le e^{54.68745p^2}$. The successful traces can vary with $p$. The proof also gives the corresponding bound for content-normalized values when the content has a known upper rate. [Trace count](proof.md#6-how-many-rational-traces-can-pass-at-one-prime)

## Reproduce the evidence

From the repository root, using Python 3.10 or later and its standard library, run

~~~sh
python -B approaches/determinants/work/DET-proposal-alephnan-20261123-conjugate-minors/replay.py
python -B scripts/verify.py
~~~

The first command regenerates and compares the [exact certificate](certificate.json). Adding `--emit` prints it. The certificate contains the three rational determinants, the signed raw leading coefficient at $N=1$, the three base residues at each of five primes, and the exceptional base numerators through 5000. The principal $3\times3$ pilot records its primitive positive-leading coefficients in ascending order, degree, height, $\ell^1$ norm and rational interval for its value at $G$. It uses 128 terms of ENC-0001 and the interval is strictly negative.

| Adversarial check | Outcome |
| --- | --- |
| Recover the size-58 polynomial’s top coefficient at $N=1$ from 55 evaluations of the original pencil in $\mathbb F_{1009}$. | Order 53 gives 323, matching the rational coefficient, and the next forward difference vanishes. |
| Interpolate the original principal block at $0,1,2,3$ and expand its determinant by columns about $2/3$. | All four shifted coefficients agree. Three additional evaluations verify the primitive normalization. |
| Construct every entry of the scaled top matrix directly over $\mathbb Q$ for the smaller design $(3,1,1,1,1)$ at $p=11,13,17,47$. | All 25,092 reduced entries match the predicted blocks. Full modular elimination also reproduces the determinant and nullity in each case. At 47 the nullity is 23. |
| At $N=p=79$, compute six slope entries and four scaled paired entries with the original finite-difference filters. | All ten entries of the actual size-4,582 construction agree with the predicted residue blocks, including carries and zero entries. |
| Check every prime from 79 through 5000 on the actual three size-58 rational determinants. | Only 1097 divides a numerator. The base nullities are $0,0,1$, yielding nullity 548 for the scaled top matrix modulo 1097 by the all-prime formula. Its rational leading coefficient could still be nonzero. |

The small designs check the carry, both residue orderings and a singular case. The conclusion for all sufficiently large primes follows from the reduction proof and the three nonzero rational determinants. [Block formulas](blocks.py) · [Replay and controls](replay.py)

## Inputs and scope

| Input | Scope used and verification |
| --- | --- |
| Sean Litsey, *An Irrationality Measure for Catalan’s Constant*, Hexagon 2610.00187v7, (2.1)–(2.4), Lemma 2.1 and §4.1 | **Source statement checked.** These specify the rational pencil, its companion rows and its degree upper bound for the design $(58,9,3,5,3)$. The proof here determines when the highest possible coefficient survives. [Versioned paper](https://hexagonmath.org/pdf/2610.00187v7) |
| Litsey v7, Propositions 3.4 and 3.6, Lemma 3.5, (3.4)–(3.5), Theorem 5.1 and §8(d) | **Source statement checked.** The constant-term reduction requires sufficiently large prime indices. The divisibility for $p<\ell\le2p$, the prime number theorem, and the real bound at $G$ give the absolute-term comparison. The proof states where the exact choice of denominator enters. [Versioned paper](https://hexagonmath.org/pdf/2610.00187v7) |
| `DET-proposal-alephnan-20261122-prime-factors` at `072958a1225ea8d1ced55e30cb7cb2d3ae1c063f`, §§1–4 | Merged predecessor, scoped admission pending. Its result supplies eventual nonvanishing at a fixed algebraic argument. Its reconstruction supplies the base rational parts and exact elimination used in this replay. The three new top-coefficient matrices use different rows and offsets from its three constant-term matrices. [Previous proof](../DET-proposal-alephnan-20261122-prime-factors/proof.md) · [Reconstruction](../DET-proposal-alephnan-20261122-prime-factors/base_matrices.py) |
| DET-0001 and ENC-0001 at `9205478aeaee8724322e694ef473d11fd30aabc0` | Inherited project status **proved here**. DET-0001 gives the resultant product for a nonzero evaluation and fixed hypothetical quadratic minimal polynomial. ENC-0001 encloses the unshifted $G$ for the cubic indexing check. [Resultants](../../README.md) · [Enclosures](../../../enclosures/README.md) |

**Project choice.** The roadmap also proposes the squared Apéry recurrence, changing the beta-square series, bounded-height lattice certificates and base-4096 approximants. This determinant already has both decay at $G$ and eventual nonvanishing under an algebraic hypothesis. It offered a way to test a specific missing factor in the resultant. The existing work in issue #9 concerned nonvanishing and a lower bound on degree. This package takes up its conjugate handoff. A literature check on Litsey’s degree bound, mixed minors and the related algebraic Padé rank problem found the source upper bound. Historical priority for the results here is unassessed. [Five assignments](../../../../docs/research-paths/README.md) · [Selected assignment](../../../../docs/research-paths/conjugate.md) · [Issue #9](https://github.com/alephnan/CatalanTranscendence/issues/9)

## Record and handoff

Provisional result `DET-proposal-alephnan-20261123-conjugate-minors`, 23 November 2026 UTC. Rafael Guevara (@alephnan) directed the contribution. OpenAI Codex derived the proof, wrote the code and performed the self-checks. The exact runtime model variant and effort were not exposed. The replay environment used Python 3.12.2 and Git 2.46.0.windows.1. The base is `9205478aeaee8724322e694ef473d11fd30aabc0`. The branch is `research/DET-proposal-alephnan-20261123-conjugate-minors`. This directory is the entire write scope.

The assignment had a 60-minute foreground budget with 15 minutes reserved for verification and handoff. The first falsifiable test was the mixed-column coefficient of a principal block. The stopping condition was a proof for the highest order or a quantified obstruction to bounding it. The package replay and the repository baseline passed locally, including all 16 baseline tests and the saved 3,617-polynomial scan. The roadmap seed replay and the preceding prime-factor package also passed. At $p=997$ both sets of base matrices are units, giving an explicit degree of 52,841 for the size-57,826 determinant. Independent mathematical review is pending. No formal proof build or axiom audit was performed.

**Proposed registry and credit entry.** Record the eventual degree $53p$, its index-prime leading valuation, and the conditional content requirement for the absolute conjugate estimate. Credit OpenAI for the original mixed moments, Litsey for this design and its bounds, and the project’s previous determinant contribution for the constant-term work. Requested admission is scoped validation of the results in [the proof](proof.md) after maintainer review.

**First remaining obligation.** For the actual $Q_p$, estimate the part of its content supported away from $p$, on the same primes as the proposed conjugate estimate. For each auxiliary prime $\ell$, the relevant quantity is $\min_j v_\ell([X^j]Q_p)$ over the unshifted integer coefficients. An upper bound below the threshold in (4), uniform along all large primes, would rule out that absolute estimate using the published decay rate. A matching lower bound would still leave all the other Taylor orders to control. A bound on the signed value $Q_p(r-G)$ for every hypothetical rational trace $r$ remains an alternative route to excluding exact degree two.
