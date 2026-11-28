# How much can powers of the same two approximants gain?

**DET-proposal-alephnan-20261128-tensor-rank.** Let \(q(n,k)\) be the reduced denominator of the explicit Wilf–Zeilberger rational approximation to the real \(G=L(2,\chi_{-4})\). On the original slope \(5/7\), the following single inequality on integers would prove transcendence if it holds for infinitely many positive integers \(n\).
\[
  q(n,\lfloor5n/7\rfloor)\ q(5n,\lfloor25n/7\rfloor)
                       \le 4{,}844{,}179^{\,n}.
\]
The preceding bilinear test gave \(3{,}051{,}642^n\). Both tests use precisely the same reduced integers. Increasing the polynomial degrees at the two places makes the larger threshold possible.

| Evidence | Result |
| --- | --- |
| **Proved here** | At fixed positive slope the real endpoint error has a factor \(n^{-1/2}\) multiplying its exponential rate up to fixed constants. This separates every fixed pair of monomial powers on the prescribed rows \(n,\lfloor\lambda n\rfloor\), including resonances on the exact rows \(n,5n\). [Real error, (1)–(2)](proof.md#1-the-half-power-of-the-row-index-separates-every-fixed-bidegree) |
| **Proved here** | The rational dyadic basis at bidegree \((u,v)\) extracts exactly \(M=\sum_{j\ge1}(u-j+1)(v-j+1)\), summed through \(\min(u,v)\), powers of the diagonal difference. This is maximal among pure diagonal polynomial divisibility orders. [Primitive coordinates and exact products, (3)–(4)](proof.md#2-the-exact-product-of-local-forms) |
| **Conditional** | The symmetric height condition above or the weighted product condition (7) suffices in every algebraic degree. For an equal bound on each row's scalar log excess, the best diagonal-filtration weights on the ratio-five ray approach bidegree ratio \(5:3\). The existence of a successful infinite sequence remains open. [Schlickewei application and thresholds](proof.md#3-consequences-for-the-actual-reduced-denominators) |
| **Proved here** | Along bounded, distinct limiting row–column directions, these rational endpoint pairs eventually leave every fixed rational algebraic plane curve. Protected prime squares convert a hypothetical curve into infinitely many distinct projective zeros for its leading homogeneous part. This extends the fixed-bidegree implication to arbitrary distinct grid pairs. [Prime-square reduction and the unrestricted criterion](grid.md) |
| **Obstructed** | The eight multilinear forms in Section 4 on \(n,5n,25n\) give an exponential saving only if the first row already passes the scalar Roth test or the last two rows pass the bidegree \((4,4)\) test. This precise triple can be taken out of the assignment queue. [Dominance proof](proof.md#4-a-three-endpoint-construction-covered-by-smaller-tests) |
| **Finite certificate** | None of 31 tested indices met the new integer cutoff. At \(n=192\) the denominator product takes 19,087 bits and the improved cutoff takes 4,264 bits. There is a substantial arithmetic gap at the sampled indices. [Exact output](certificate.json) |

## Dependencies, claim review and attribution

| Input | Use and scope |
| --- | --- |
| ENC-proposal-alephnan-20261128-alternative, PR #100, 243887a4031df7d0dea1a76b7fabd21483e197cb | Endpoint (2), two-sided real estimate (3), distinctness and exact valuation (6). The prime-square congruence (2) with zero half-block is used for the arbitrary-direction theorem. Its assumptions, signs and size conditions were checked against the pinned note. [Endpoint proof](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/endpoints.md) · [Prime-square congruence](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/prime-cells.md) |
| DET-proposal-alephnan-20261128-mixed-endpoints, PR #104, af445270c8a33571d294c07415d4848437553c9b | Bilinear local forms supply the comparison. The arbitrary-grid extension uses its uniform height bounds and the distinct- and same-row distance formulas. [Pinned proof](https://github.com/alephnan/CatalanTranscendence/blob/af445270c8a33571d294c07415d4848437553c9b/approaches/determinants/work/DET-proposal-alephnan-20261128-mixed-endpoints/proof.md) |
| Classical statements checked | Stirling's expansion, the prime number theorem, Roth's theorem and Schlickewei's two-place Subspace Theorem in fixed finite dimension. The real forms have algebraic coefficients under the contradiction hypothesis and all dyadic forms are rational. [NIST DLMF, (5.11.1)](https://dlmf.nist.gov/5.11.E1) · [DLMF, (25.16.3)](https://dlmf.nist.gov/25.16.E3) · [Schlickewei, stated as Evertse's Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) |

Rafael Guevara directed this 240-minute research campaign. OpenAI Codex derived the fixed-bidegree theorem and implemented the replay. A second worker contributed the coarse prime-square reduction, independently derived the real prefactor and degree optimization, and checked a further 57 same-row prime congruences. The coordinator checked the proof of escape and the unrestricted cases. This is a same-campaign advisory check. The model variant and effort were not exposed. No formal proof build or human mathematical review was performed. A brief literature search checked the theorem formulation and related Subspace Theorem work. Historical priority is unassessed.

The branch was reserved on canonical main 9563b902a69e74bb37496c33d32a129ca894df1f after inspecting the determinants track, current submissions and the same-campaign endpoint work. The bounded question was the attainable diagonal gain in fixed powers of the two normalized approximants. The stopping condition was an exact formula, an all-degree test on the original ray and an actual-height comparison. The new scope consists entirely of this directory. The proposed registry entry records the improved integer threshold and the exact restrictions on the triple search, with credit to the authors of the underlying WZ pair and dyadic arithmetic. Admission is for the maintainer to decide.

## Replay

Run the following from the repository root with the Python standard library.

~~~sh
python -B approaches/determinants/work/DET-proposal-alephnan-20261128-tensor-rank/replay.py
python -B scripts/verify.py
~~~

The replay independently takes the bottom-then-vertical WZ path, checks 256 rectangular spaces and 23,104 basis rows, evaluates 60 full two-place products on rational test arguments, and checks prime-square directions against their actual coarse rational endpoints. The improved integer cutoff is enclosed by exact 21st powers. The files include every sampled denominator bit length. The open obligation is an infinite upper bound on the two actual reduced denominators or a separate construction achieving the unrestricted inequality.
A further same-campaign reader audited both proof files, the fixed-row hypothesis, the local product, the rectangular dimension count, the two optimizations and both limiting-geometry cases. The reader checked 25 additional exact products and 66 coarse congruences with distinct rows and positive columns. The dedicated certificate also checks the horizontal half-power normalization on six indices by rational arithmetic. The repository baseline passed 16 tests, matched 3,617 prior finite exclusions and resolved 1,669 Markdown file links.
