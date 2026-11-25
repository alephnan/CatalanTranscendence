# ENC-proposal-alephnan-20261124-length-frontier · How short can a polynomial relation for Catalan's constant be?

**Finite certificate.** Every nonzero integer polynomial with coefficient length at most 13 is nonzero at the real number $G=L(2,\chi_{-4})$, with no restriction on degree. Here coefficient length is the sum of the absolute values of all coefficients. To compare values, divide out the largest power of $X$ so that the constant term is nonzero. Without this normalization, the values $G^jP(G)$ can approach zero for any fixed $P$. [Cutoff and certificate proof](proof.md)

The table gives the certified global minimum of the normalized absolute value, rounded for display, and the degree of the nearest root in the complex plane of a polynomial subject to the same length bound. These two extremal problems can select different polynomials. The core degree bounds apply to the full search band; all larger degrees are covered by an analytic tail bound. [Exact sparse coefficients, signed intervals and counts](certificate.json) · [Exact isolating intervals and minimal polynomials](phase_roots.json)

| Length bound | Core degree | In-band candidates | Degree minimizing $\lvert P(G)\rvert$ | Minimum $\lvert P(G)\rvert$ | Algebraic degree of nearest root | Side of $G$ |
|---:|---:|---:|---:|---:|---:|---|
| 10 | 442 | 27 | 423 | 1.652061E-21 | 423 | below |
| 11 | 545 | 2 | 386 | 1.534858E-23 | 545 | above |
| 12 | 599 | 7 | 563 | 1.496368E-25 | 563 | below |
| 13 | 651 | 7 | 649 | 8.570240E-29 | 417 | below |

A short defining polynomial can be a multiple of a longer minimal polynomial. At length 13, the nearest root among all defining polynomials has algebraic degree 417 and lies below $G$. Its primitive minimal polynomial has coefficient length 669, and a length-13 multiple of degree 419 defines the same root. If the length restriction applies to the primitive minimal polynomial itself, the nearest qualifying root has degree 649 and lies above $G$. [All-degree comparison](phase_roots.md)

**Proved here for every length.** Let $Z_L$ denote the roots in $0<|z|<1$ of nonzero integer polynomials of coefficient length at most $L$. The accumulation points of $Z_{L+1}$ are exactly $Z_L$. Around a root $\alpha$ whose minimum defining length is $k$, choose any closed disk $K$ in this domain containing $\alpha$ in its interior and disjoint from $Z_{k-1}$. For $L\ge k$, the least number of radius-$\epsilon$ disks covering $Z_L\cap K$ has order $(1+\log(1/\epsilon))^{L-k}$. The proofs allow nonreal and multiple roots. [Accumulation and root isolation](phase_roots.md) · [Two-sided covering estimate](local-geometry.md)

## Provenance and independent checks

- The project’s ENC-0001 moment enclosure supplies the final rational input. PR #4 (head `480dc12b25a2bc2d81d23406a8fb1b21a33f657e`) established the coefficient-length induction through nine. Concurrent PR #39 (head `d15eae0e61ea8f981ad56cdaed7d0369b98e6eef`) established the length-ten minimum. This contribution reproduces those cases, then extends the frontier. It uses its own enumeration and rederives the cutoff. [ENC-0001](../../README.md) · [PR #4](https://github.com/alephnan/CatalanTranscendence/pull/4) · [PR #39](https://github.com/alephnan/CatalanTranscendence/pull/39)
- The phase search independently encloses $G$ using Euler finite differences and searches with outward integer bounds on a $2^{104}$ grid. A separate direct search uses a $2^{112}$ grid, enumerates ordered coefficient units and tests signed pair and triple sums. The final ranking uses fresh moment enclosures on a $2^{240}$ grid. Controls with known genuine polynomial zeros exercise both the three- and five-unit filters as applicable. [Phase search and completeness proof](phase.md) · [Direct search](search.cpp) · [Ranking](replay.py)
- The direct unit enumeration independently reproduced every retained candidate through length 11 at the stated thresholds. Two phase searches with different outward grids agreed on every length-12 candidate. Two complete length-13 searches on different outward grids covered every scheduled prefix. The wider search recovered all seven candidates in the primary band, found 4,177 words in the wider band, and independently ranked 935,058 length-14 extensions. Independent checks also compared against exhaustive dense enumeration on small algebraic controls and exercised interruption and resumption of a checkpoint.
- Individual irreducibility proofs intersect the possible rational factor degrees over explicit finite fields. Complex injectivity on an isolating disk and a rational derivative bound extend the nearest-root certificate over all degrees. A second finite-field implementation checked the reported factor data through length 12 and the indicated length-13 factorization was independently checked. [Factor and root proof](phase_roots.md)

## Replay

From the root of a clone with Python 3.10 or later and a C++20 compiler supporting signed 128-bit integers and threads, run

~~~sh
pkg=approaches/enclosures/work/ENC-proposal-alephnan-20261124-length-frontier
python -B scripts/verify.py
python -B "$pkg/replay.py" --through 13 --engine phase --threads 7 --journal /tmp/catalan-length13.journal
python -B "$pkg/phase_roots.py"
python -B "$pkg/phase_tail.py"
~~~

The first run of the exhaustive phase search is expensive. It writes completed disjoint prefix groups to a local journal and resumes them if interrupted. The replay binds the journal to the C++ source, integer thresholds and every input power. Use an empty journal for a fresh run. Shorter runs can use `--through 10` or `--through 11`. The independent direct algorithm is available with `--engine direct`. Only integer arithmetic decides membership, separation and factor degrees. Linux checks used CPython 3.12.14 and GCC 14.2.0. The first complete length-13 search used seven worker threads and took approximately 83 minutes of wall time on the verification machine. Wall times vary with the hardware.

**Assignment and first open obligation.** Rafael Guevara directed this work. OpenAI Codex contributors developed the two enumerations, the exact root certificates and the all-length geometry. Other workers in the coordinated assignment audited the inclusion tests, rational controls and the geometric proofs. Runtime model and effort were not exposed. The authorized scope is this provisional result directory. Authoring started from canonical commit `76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e`. The PR records the integration base and submitted head. Scoped mathematical review and credit for the extension beyond #39 are requested.

Any polynomial relation for $G$ must have length at least 14. For length 14 the normalized degree is at most 615 if a zero exists. Among all normalized length-14 polynomials of degree at least 616, the unique minimizer up to sign is the degree-649 length-13 winner with one additional term $-X^{736}$ in the recorded sign convention. The certified minimum on that tail is approximately $2.0102809588920444\times10^{-30}$. The sharp minimum over degrees up to 615 remains open in this package. [Degree cutoffs, independent replay and tail proof](phase_tail.md) · [Exact tail certificate](phase_tail_wide.json)

Transcendence requires positive normalized minima at every length. The local covering theorem gives the geometry of the potential roots at each fixed length.
