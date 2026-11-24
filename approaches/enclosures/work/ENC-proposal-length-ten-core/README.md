# ENC-proposal-length-ten-core · No integer relation of length ten

**Result for review.** Every nonzero integer polynomial vanishing at the real Catalan constant $G=\beta(2)=L(2,\chi_{-4})$, if one exists, has coefficient length $\ell(P)=\sum_i|a_i|\ge 11$. There is **no degree restriction**. This excludes length ten in addition to the predecessor's lengths one through nine. It does **not** exclude an algebraic degree with unbounded coefficients or decide transcendence.

After writing $P=\pm X^\nu Q$ with $Q(0)>0$, the unique minimizer of $|Q(G)|$ among all $\ell(Q)\le10$ is
$$
Q_*(X)=1-X^8-X^9-X^{34}-X^{106}-X^{162}-X^{176}+X^{247}+X^{286}+X^{423}.
$$
It has degree 423, height 1, content 1, length 10 and **negative** value. The outward bounds from the primary replay are
$$
\frac{1652060543977357635995761540}{10^{48}}
 \le |Q_*(G)| \le
\frac{1652060543977357635995761646}{10^{48}} .
$$
In particular the minimum is about $1.65206\times10^{-21}$. A possible length-11 zero now has normalized degree at most **545**. That finite core was **not** searched. Without removing powers of $X$, the infimum over nonzero polynomials is zero already at length one.

### What makes the finite search exhaustive?

1. The existing positive gap at length nine proves that a length-ten zero can have no exponent above 441 after normalization. We cover every core case, including repeated coefficients and nonprimitive polynomials, in 38 explicitly checked, disjoint shards.
2. An integer search at scale $2^{59}$ leaves 435 polynomials. Enclosures with denominator $10^{48}$ exclude zero for all 435. A second implementation uses a different scale, power rounding, coefficient representation and sorted suffix index. It recovers all 435 inside a larger set of 2,580; none vanishes.
3. The degree cap for a **zero alone** is not sufficient to identify a minimum. A separate inequality bounds *all* degrees above 441 away from the observed winner by more than two orders of magnitude. Integer separation controls all rejected values inside the core, and the other retained intervals lie strictly above the winner. See the [proof and audit](proof.md).

### Replay

Run from the project root. The first command is the standard repository check; the remaining commands verify this result. Python 3.10+ (standard library) and a C++17 compiler with GCC/Clang-style flags are needed. Set `CXX` to an executable if `c++` is not on PATH. No network, special arithmetic library or compiler installation is part of the replay.

~~~sh
python -B scripts/verify.py
D=approaches/enclosures/work/ENC-proposal-length-ten-core
python -B "$D/test_core.py"
python -B "$D/replay.py" --jobs 2
python -B "$D/crosscheck.py"
~~~

`--jobs 1` is the default primary replay. Its outputs are platform-independent integers; `--emit-directory <destination>` writes freshly rebuilt files rather than comparing them. The alternative uses a single process and holds about 224 MB of suffix records plus 16 MiB of residue bits and allocator overhead; allow about 300 MB. It can emit its small JSON via `--emit`. The primary can also be compiled with undefined-behavior checks by setting `CORE_UBSAN=1` with a compiler that supports them.

| Replay | Coverage/check |
| --- | --- |
| [Primary native search](core.cpp) and [interval/verifier](replay.py) | 3,262,261,858 length-ten prefix visits, 2,048,104,795 signed-final-pair queries, 435 coarse hits, no interval containing zero. Its independent length-nine run recovers the predecessor's unique in-band polynomial with identical interval. |
| [Second native search](crosscheck.cpp) and [direct-power verifier](crosscheck.py) | 3,311,375,489 whole-coefficient prefixes; 13,970,880 indexed suffix records; 2,580 coarse hits; all 435 primary candidates recovered by identity. The same winner is isolated independently. |
| [Tests](test_core.py) | Dense support/composition enumeration, rational roots and closed band boundaries, an irrational quadratic control, gap/overlap rejection, direct powers through 546 and direct reevaluation of every published candidate. The degree-eight, length-ten control alone compares all 598,417 normalized vectors. |

[Primary outputs (including every shard and the two tail comparisons)](certificate.json) · [All 438 primary coarse survivors, including three from the length-nine control](survivors.jsonl) · [Second-enumerator output](crosscheck.json). Sparse coefficient pairs are in ascending exponent order; omitted coefficients are zero. Output orientation is **positive constant coefficient**. All signed interval numerators in the survivor ledger use denominator $10^{48}$.

### Claim review, dependencies and admission

- **Scope and credit.** Assigned by Rafael Guevara (@alephnan), 2026-11-24 UTC. OpenAI Codex performed the derivation, implementation and author checks in this provisional ENC directory and on its dedicated branch. Actual runtime variant/effort were not exposed. Budget: 60 minutes, including verification and submission. Stop after the length-ten conclusion or a complete named subclass. The assignment records the reservation; no separate issue or shared-file edit. No global novelty claim.
- **Source statement checked; predecessor replayed.** [PR #4, submitted 480dc12b25a2bc2d81d23406a8fb1b21a33f657e](https://github.com/alephnan/CatalanTranscendence/pull/4), [pinned proof](https://github.com/alephnan/CatalanTranscendence/blob/480dc12b25a2bc2d81d23406a8fb1b21a33f657e/approaches/enclosures/work/ENC-proposal-alephnan-20261122-length/README.md), normalized $m_9$, all-degree exclusion through nine, strict cutoff at exponent 442. The certificate blob is `9264c61df9db73e64489381c87fee06e05a35cef`. Its full replay reproduced all nine minima, its six package tests passed and the prior advisory checker also passed. [Review ledger](../../../../docs/reviews/INDEX.md): merged predecessor with finite-certificate/advisory evidence; mathematical admission is the maintainer's decision. No assumption of irrationality is used.
- **Enclosure.** [ENC-0001 at 24036bc74a0e4855e479d2b41289bed2475ec4bf](https://github.com/alephnan/CatalanTranscendence/blob/24036bc74a0e4855e479d2b41289bed2475ec4bf/approaches/enclosures/README.md), positive remainder theorem for offset zero, at 180 and 210 moments. Its shared implementation is blob `1fb285e1a947e624dbaa0fae11925d95e20126b0`. The 180-moment endpoints match the predecessor exactly. Both dependency blobs are unchanged in the submission base.
- **Record.** Base `76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e`, branch `research/ENC-proposal-length-ten-core`, dedicated write directory. Open PRs #30/#31 and issues #9/#11/#13 at reservation concerned periods/determinants, not this core. Local verification used CPython 3.12.14, GCC/G++ 14.2.0 and Git 2.56.1 on Linux. All 16 baseline tests passed, the 3,617-case quadratic scan matched exactly and 434 project-local Markdown links resolved. Both full core searches and all package tests passed; the primary full replay also matched with undefined-behavior sanitization. All proof and computations here are author self-checks, including the separately implemented exhaustive enumeration. They are **not** an independent reviewer approval.
- **Evidence and proposed integration.** The finite-to-infinite and isolation implications are **proved here** from the inequalities in the [proof](proof.md); the core exclusion, witness isolation and power comparisons are **finite certificates**. Request scoped validation of the length floor, the normalized minimum, and the new degree cap, crediting ENC-0001 and the length-nine package separately. No shared primitive, registry, credit ledger or dated log was modified. The exact submitted head belongs in the PR record, not self-referential committed text.
- **Open.** Next test: exclude length 11 throughout normalized degree 545, or find a rigorous relation there. A sharp length-eleven optimizer would again require a separate nonzero-target tail comparison. No finite progression in length by itself proves the absence of all algebraic relations.
