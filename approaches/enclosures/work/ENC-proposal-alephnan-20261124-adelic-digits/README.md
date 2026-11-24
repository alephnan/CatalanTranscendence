# Which base-4096 formulas for Catalan's constant could pass Ridout's test?

**Main result.** Every fixed rational stride-24 BBP formula for $G=L(2,\chi_{-4})$ with squared denominators and common coefficient height at most $10^{1000}$ fails the denominator-weighted Ridout test on every infinite subsequence of complete-block truncations. The height is the maximum of the common positive denominator and the absolute values of the integer numerators after removal of common content. A hypothetical higher-height exception must lie on one of three explicit rational planes or two explicit rational lines. With arbitrary fixed numerator and denominator prime sets, potentially successful indices up to $X$ number only $O(\log(2X))$ for each fixed formula, without a coefficient height bound.

| Evidence | Result |
| --- | --- |
| Proved here, using a finite rational-linear calculation | The odd part $d_N$ of the reduced denominator satisfies $\liminf \log(d_N)/N\ge2$ for every nonzero vector, sharply. Outside the five subspaces the bound is at least $104/25>6\log 2$. This gives an all-index obstruction at any height there. [Theorem 1 and exact vector classification upper bound](bands.md) |
| Finite certificate for actual values | All five candidate spaces fail to represent $G$ up to the stated common height. Directed rational intervals and five small integer lattices prove the exclusion throughout the box. [Theorem 2](exceptional.md) |
| Proved here, formal symbol statement | Every candidate yields a combination of dilogarithms with arguments in $\mathbb Q(\sqrt{-3})$. Acting on arguments separates their symbols from the Catalan symbol modulo five-term relations, even with arbitrary algebraic scalar coefficients and auxiliary algebraic arguments. [Theorem 3](exceptional.md) |
| Proved here, unrestricted fixed-prime sets | For each $\eta>0$, all but $O_{v,S_1,S_2,\eta}(\log(2X))$ indices $N\le X$ have weighted score at least $\exp((4-\eta)N)$. A short-interval lcm estimate controls the gap between large cancellations at the same prime. [Theorem 4](cutoffs.md) |

The statements constrain an all-degree approximation method. They exclude no algebraic degree of $G$. A numerical equality of periods need not give a five-term-symbol equality by any proved result used here.

## Assignment and sources

- **Record.** ENC-proposal-alephnan-20261124-adelic-digits, certified enclosures, 2026-11-24 UTC. Rafael Guevara (@alephnan) directed this coordinated investigation with an aggregate cap of 400 minutes and requested private PR submission. The assigned OpenAI Codex worker developed these proofs, scripts and author checks. A second OpenAI worker discussed the scalar-linear Galois action and the distinction between symbols and values. Exact runtime model variant and effort were not exposed to the author.
- **Scope and stop.** One branch and this result directory, on canonical base `76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e`. The assignment asked whether a replacement for the fixed BBP formulas can decide transcendence by Ridout's theorem. The first test was the nonunit residue family left in PR #18. The stopping condition was a rigorous all-index exclusion or a narrowed numerical and arithmetic obligation. PRs #24 and #26 concern Euler products, with different denominators and approximants. No new issue or shared-file changes.
- **Dependencies.** ENC-proposal-alephnan-20261123-ridout-bbp at submitted `715515d1c7202be684ddd1da1f508a9a0754b2bb`, especially variants §3 for the eight possible unit positions and denominators §§2,5 for prime residues and weighted scores. Its finite and non-formal status stays attached. The prefix computation for the nonunit sector and general fixed local weights is new to this package. [Predecessor PR](https://github.com/alephnan/CatalanTranscendence/pull/18)
- **Numerical inputs.** ENC-0001 and its positive moment recursion at the base above enclose $G$. An independent BBP enclosure checks the Catalan coordinate against Bailey, Borwein, Mattingly and Wightwick, §4.1 (18), June 2013. [ENC-0001](../../README.md) · [Published series](https://www.davidhbailey.com/dhbpapers/bbp-bluegene.pdf)
- **External statements checked.** Bennett, Martin, O'Bryant and Rechnitzer, arXiv:1802.00085v3, Theorem 1.2 for prime-weight sums modulo 24. Zagier, *Polylogarithms, Dedekind zeta functions and the algebraic K-theory of fields*, §2, (4)–(5), for the Bloch–Wigner identities. The derivation of the score inequality uses only the numerical form of Ridout's test recorded in the roadmap. [Prime estimate](https://arxiv.org/abs/1802.00085) · [Five-term source](https://people.mpim-bonn.mpg.de/zagier/files/scanned/PolylogsDedekindZetaAndKTheory/fulltext.pdf) · [Ridout roadmap](../../../../docs/research-paths/ridout.md)

## Verify from the repository root

~~~sh
python -B scripts/verify.py
python -B approaches/enclosures/work/ENC-proposal-alephnan-20261124-adelic-digits/replay.py --check
python -B approaches/enclosures/work/ENC-proposal-alephnan-20261124-adelic-digits/heights.py --check
~~~

Linux and CPython 3.12.14, standard library only. The authoring worker ran these checks. The [band certificate](certificate.txt) records 65,535 nonempty supports, 6,495 direct reduced-fraction congruence checks and 5,050 interval-lcm checks. Its final modular stage retains 2 of 38 isolated candidate lines outside the three planes. The [height certificate](heights.txt) verifies that all squared Gram–Schmidt lengths exceed the contradiction threshold by factors above $2^{173}$. The two Catalan computations overlap at a common dyadic scale of $2^{10304}$. There was no Lean build. Numerical, finite combinatorial and asymptotic parts have separate justifications.

## Integration and open obligation

Propose scoped mathematical review and archival retention of the exact certificates. Credit Rafael Guevara for the assignment, the OpenAI workers for the roles above, and the source authors and precursor contributions. The maintainer owns stable ID allocation, admission and review records. Author-side checks are not independent review.

For an actual exceptional formula at unrestricted height, the first remaining numerical obligation is a rational relation between $G,E_{12},E_{24}$, one of the two other named triples, or one of the two named pairs in Theorem 2. Its common height must exceed $10^{1000}$. Five-term symbolic reductions cannot produce its corresponding formal equality. Even a new numerical identity would still require an infinite sequence with sufficiently favorable local cancellation. The sparse-index bound does not preclude that sequence. Different cutoffs, bases or coefficients varying with $N$ remain outside this analysis.
