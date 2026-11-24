# No integer relation of coefficient length fourteen for Catalan’s constant

**Theorem with a finite certificate.** Let $G=\sum_{k\ge0}(-1)^k/(2k+1)^2$. If $0\ne P\in\mathbb Z[X]$ and $\sum_e|[X^e]P|\le14$, then $P(G)\ne0$, without a degree restriction. More precisely, if $X^v$ is the largest power of $X$ dividing $P$, then
$$
                 |(P/X^v)(G)|\ \ge\ 2^{-12288}.
$$
Removing $X^v$ matters for the numerical bound because $0<G<1$. This extends the length-13 exclusion in [PR #54](https://github.com/alephnan/CatalanTranscendence/pull/54). The exact least value at length 14 remains open in the low-degree range. Transcendence would require excluding every length.

## How the certificate covers all degrees

Count a coefficient of magnitude $j$ as $j$ units at that exponent. Write $r$ for the number of units at exponents above 256 after normalizing the constant term.

| Normalized polynomials | Why the small-value band is empty |
|---|---|
| Length at most 13 | The exact prior minimum at length 13 exceeds $8.57\times10^{-29}$. |
| Length 14, $r=0$ | The integer rounding equations and a rank-304 matrix modulo 65521 force all nonconstant coefficients to vanish. |
| Length 14, $r=1$ | One certified projection excludes exponents 257 through 96,763. Full-rank equations cover all exponents from 96,764 onwards at once. |
| Length 14, $2\le r\le6$ | Deleting the highest coefficient units bounds the exponents by the prior minima. Exact modular range searches yield zero surviving placements, including all signs, ties and wraparound cases. |
| Length 14, $r\ge7$, degree at most 694 | The low-degree sum leaves 936 possible heads at $r=7$ and three at $r=8$. The signed tails match none within $2^{-200}$. The length-five minimum excludes $r\ge9$. |
| Length 14, degree at least 616 | The prior sharp tail minimum exceeds $2\times10^{-30}$ for all such degrees. This overlaps the preceding finite range. |

The same dual rows prove the $2^{-12288}$ bound at length 15 when at most five units have exponents above 256. A separate exact comparison excludes the band $2^{-200}$ for length 15 with exactly six units above 460. [Rounding equations, rank and signed joins](outliers.md) · [High-degree complements](upper-tail.md) · [Exact length-14 tail in PR #54](https://github.com/alephnan/CatalanTranscendence/blob/c3f9699a8f24717fe6793a9e1e23309b14f969f2/approaches/enclosures/work/ENC-proposal-alephnan-20261124-length-frontier/phase_tail_wide.json)

## Reproduce and audit

The complete replay needs Python 3.10 or later, NumPy (tested at 2.3.5), a 64-bit C++20 compiler and GMP development headers/libraries. It builds its helpers in a temporary directory, constructs a rigorous enclosure for $G$, reconstructs the integer matrix from its [compressed multipliers](p256-v.txt), checks every congruence, and repeats the finite searches. GNU MPFR is optional for a second independent directed check of every rounded low-degree power. A previous lattice reduction is unnecessary. The BBP enclosure uses the rational series in §4.1, equation (18). [Bailey, Borwein, Mattingly and Wightwick](https://www.davidhbailey.com/dhbpapers/bbp-bluegene.pdf)

The reusable phase search and minimum records come from PR #54, head `c3f9699a8f24717fe6793a9e1e23309b14f969f2`. When that exact package is already present next to this directory, run the two commands below from the root. For separate PR checkouts, use a detached worktree for the dependency.

~~~sh
python -B scripts/verify.py
pkg=approaches/enclosures/work/ENC-proposal-alephnan-20261124-digit-block-exclusion
python -B "$pkg/replay.py" --mpfr
~~~

~~~sh
git fetch origin refs/pull/54/head
git worktree add --detach ../catalan-length-frontier c3f9699a8f24717fe6793a9e1e23309b14f969f2
python -B "$pkg/replay.py" --mpfr --frontier ../catalan-length-frontier/approaches/enclosures/work/ENC-proposal-alephnan-20261124-length-frontier
~~~

The replay checks the hashes of the predecessor’s numerical inputs and power-search code. The predecessor’s separate full replays establish its global minima and exhaustiveness. [Length-frontier proof and verification commands](https://github.com/alephnan/CatalanTranscendence/tree/c3f9699a8f24717fe6793a9e1e23309b14f969f2/approaches/enclosures/work/ENC-proposal-alephnan-20261124-length-frontier)

The recorded 304 rows use 48 blocks of 256 bits with a multiplier scale of 32 in the discovery lattice. Its generators are $(q e_i,0)$ and $(-D_j,32e_j)$, with $q=2^{256}$ and $D_j$ the $j$th row of rounded power residues. The flatter reduction sought short representatives. All proof predicates are checked by exact integer or interval arithmetic on the supplied rows, independently of reduction quality. The largest checked bound $14\|w\|_\infty+7\|v\|_1$ is below $1.72\times10^{-9}q$. The additional tests compare the signed joins against exhaustive searches with planted cancellations and compare the accelerated power stream with direct directed powering. [Matrix codec](codec.py) · [Regression controls](outlier_regression.py) · [Replay](replay.py)

**Assignment and credit.** Rafael Guevara directed the 400-minute research assignment. The coordinated OpenAI Codex team developed the digit projections, discovered and certified the lattice rows, derived and checked the signed high-degree complements and performed separate algorithm audits. Runtime variant and effort were not exposed. This package is the entire write scope under provisional ID `ENC-proposal-alephnan-20261124-digit-block-exclusion`. The canonical main commit at the start of this extension was `bc8efb97054729a8cc12e35b772c11209c856e93`. The original length pruning and signed phase enumeration are credited to the cited predecessor, which in turn credits PRs #4 and #39. Independent mathematical admission remains with the maintainer. Suggested integration is the unrestricted length-14 theorem and the stated length-15 subfamilies. An unbounded argument in the coefficient length remains necessary for transcendence.
