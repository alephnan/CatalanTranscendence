# No integer relation of coefficient length at most seventeen for Catalan’s constant

**Theorem with finite certificates.** Let $G=\sum_{k\ge0}(-1)^k/(2k+1)^2$. Every nonzero $P\in\mathbb Z[X]$ with $\sum_e|[X^e]P|\le17$ satisfies $P(G)\ne0$, without a degree restriction. Write $Q=P/X^v$, where $X^v$ is the largest monomial dividing $P$. The length-17 and length-16 certificates give $|Q(G)|\ge2^{-32768}$. Two further methods certify the length-15 conclusion. The sharper gives $|Q(G)|\ge2^{-12288}$, and the smaller set of numerical witnesses gives $|Q(G)|\ge2^{-32768}$. Removing $X^v$ matters for the numerical bounds because $0<G<1$. A polynomial relation for $G$ now requires coefficient length at least 18. [Previous sharp minimum at length 13](https://github.com/alephnan/CatalanTranscendence/pull/54)

## The length-17 certificate

With at most three coefficient units above degree 615, exact modular searches and a scalar condition cover every possible exponent, including the infinite terminal range. Four high units split according to the fourth exponent. A modular search covers exponents 616 through 631, and a real-interval check uses all 4,177 certified lower-degree words from the predecessor for the remaining range. Removing a suitably chosen extra monomial from those same known words also covers five or more high units. The supplied compressed archive reproduces the predecessor’s exact digest. [Complete proof, cases and reproduction](length-seventeen-global.md)

## The length-16 certificate

The argument covers two exhaustive cases. With at most four coefficient units above exponent 461, six exact modular projections and a separate scalar test certify $|Q(G)|\ge2^{-32768}$. The largest join checks more than 390 million candidate visits. With five or more units above exponent 460, an independent enumeration of the low-degree part and every relevant high-degree completion proves $|Q(G)|>2^{-130}$. The cutoffs overlap, including repeated exponents and constants of either sign. [Modular proof](length-sixteen.md) · [Independent high-degree proof](length16_high_tail.md) · [Modular counts](compact16-output.txt)

## The length-15 certificate

Count a coefficient of magnitude $j$ as $j$ units. If $r$ units have exponents above 461, deleting six such units would leave a prefix of length at most nine. Its certified minimum forces the sixth-largest exponent to be at most 461 in the proposed small-value band. Thus it suffices to check $0\le r\le5$. One rational number $t=A/31$ satisfies a stringent simultaneous approximation inequality on all 461 low powers, while $t$ itself stays at distance $1/31$ from an integer. This excludes every possible nonzero constant paired only with low powers. Six modular projections then test all placements with high exponents. Exactly 96 single exponents need an additional check using $t$. Every signed placement with two to five high units fails a projection. A bound on all sufficiently large exponents completes the proof. The two input certificates occupy 63,804 bytes in total. [Compact certificate and full proof](outliers.md) · [Six multipliers](d461-six.json) · [Rational multiplier](shift461.json)

## An independent degree-256 computation through length 15

Among normalized length-14 polynomials with at least three coefficient units above exponent 256, the unique minimum, up to overall sign, occurs at degree 736 and is approximately $2.0102809588920444\times10^{-30}$. A better global candidate can only have degree at most 615 and at most two such high units. Among length-15 polynomials with at least six units above 256, the unique normalized minimum up to sign occurs at degree 710 and is approximately $2.407495068039310\times10^{-33}$. Exactly two normalized candidates of positive constant sign in that latter class have absolute value at most $2^{-107}$. [Sharp length-14 search](length14_three.md) · [Four-high case](length14_four.md) · [Length-15 bands and both certificates](length15_components.md)

## The length-14 verification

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

## A bounded-degree consequence

At degree at most 256 the same rows exclude every nonzero polynomial of coefficient length at most 7,521,661,779, giving a full coefficient-height box of 29,267,166. In the rounding proof let $L$ be this larger length. The nonconstant coefficient length is at most $L-1$ after monomial normalization and the integer rounding carries have size at most $\lfloor L/2\rfloor$. Every independent row satisfies $(L-1)\|w\|_\infty+\lfloor L/2\rfloor\|v\|_1<2^{256}$. Full rank therefore proves the normalized absolute-value bound $2^{-12288}$ over this box as well. [Exact norm and rank check](bounded_window.py)

A second compact certificate excludes the full degree-460 height box $H(P)\le2{,}329{,}157$, including polynomials of either sign and with a vanishing constant coefficient. It uses 30 rational multipliers selected by the power of two dividing the normalized constant coefficient. [Degree-460 proof and exact inputs](dyadic-box.md)

The general character argument also describes what is missing for an unbounded result. Arbitrarily accurate shifts by $1/h$ test divisibility of the constant term of every degree-bounded integer relation by $h$. An unbounded sequence of moduli and degrees with the stated decay is equivalent to transcendence. [Kronecker criterion and its precise quantifiers](characters.md)

## Reproduce and audit

The complete replay needs Python 3.10 or later, NumPy (tested at 2.3.5), a 64-bit C++20 compiler and GMP development headers/libraries. It builds its helpers in a temporary directory, constructs a rigorous enclosure for $G$, reconstructs the integer matrix from its [compressed multipliers](p256-v.txt), checks every congruence, and repeats the finite searches. GNU MPFR is optional for a second independent directed check of every rounded low-degree power. The same replay also verifies the 461-degree compact certificate, its 96 single-exponent comparisons, and its infinite tail. A previous lattice reduction is unnecessary. The BBP enclosure uses the rational series in §4.1, equation (18). [Bailey, Borwein, Mattingly and Wightwick](https://www.davidhbailey.com/dhbpapers/bbp-bluegene.pdf)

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

The remaining commands reproduce the sharper length-15 bound, the restricted minima at lengths 14 and 15, and the supplementary degree-460 height box. The sharp searches can take longer than the principal exclusion replay.

~~~sh
frontier=../catalan-length-frontier/approaches/enclosures/work/ENC-proposal-alephnan-20261124-length-frontier
python -B "$pkg/length15_components.py" --frontier "$frontier" --sharp
python -B "$pkg/length14_four.py" --frontier "$frontier"
python -B "$pkg/length14_three.py" --frontier "$frontier" --workers 4 --journal /tmp/catalan-length14-three-journal
python -B "$pkg/dyadic_box.py" "$pkg/dyadic460.json"
~~~

The replay checks the hashes of the predecessor’s numerical inputs and power-search code. The predecessor’s separate full replays establish its global minima and exhaustiveness. [Length-frontier proof and verification commands](https://github.com/alephnan/CatalanTranscendence/tree/c3f9699a8f24717fe6793a9e1e23309b14f969f2/approaches/enclosures/work/ENC-proposal-alephnan-20261124-length-frontier)

The recorded 304 rows use 48 blocks of 256 bits with a multiplier scale of 32 in the discovery lattice. Its generators are $(q e_i,0)$ and $(-D_j,32e_j)$, with $q=2^{256}$ and $D_j$ the $j$th row of rounded power residues. The flatter reduction sought short representatives. All proof predicates are checked by exact integer or interval arithmetic on the supplied rows, independently of reduction quality. The largest checked bound $14\|w\|_\infty+7\|v\|_1$ is below $1.72\times10^{-9}q$. The additional tests compare the signed joins against exhaustive searches with planted cancellations and compare the accelerated power stream with direct directed powering. [Matrix codec](codec.py) · [Regression controls](outlier_regression.py) · [Replay](replay.py)

**Assignment and credit.** Rafael Guevara directed the 400-minute research assignment. The coordinated OpenAI Codex team developed the digit projections, discovered and certified the lattice rows, derived and checked the signed high-degree complements and performed separate algorithm audits. Runtime variant and effort were not exposed. This package is the entire write scope under provisional ID `ENC-proposal-alephnan-20261124-digit-block-exclusion`. The canonical main commit at the start of this extension was `bc8efb97054729a8cc12e35b772c11209c856e93`. The original length pruning and signed phase enumeration are credited to the cited predecessor, which in turn credits PRs #4 and #39. Independent mathematical admission remains with the maintainer. Suggested integration is the unrestricted length-17 theorem, the two independent length-15 lower-bound certificates, and the degree-256 and degree-460 height boxes. An unbounded argument in the coefficient length remains necessary for transcendence.
