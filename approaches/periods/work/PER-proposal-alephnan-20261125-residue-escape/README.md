# Actual height-one Taylor lifts avoiding a hypothetical Catalan relation

**PER-proposal-alephnan-20261125-residue-escape, periods track.** For $G=L(2,\chi_{-4})$, with $\chi_{-4}$ the odd primitive character of conductor four, we construct integral height-one forms whose raw endpoints are nonzero at $G$. They match arbitrarily far into the true Taylor series. The needed auxiliary degree and the location of the small value can both be quantified.

Put $y=u-1$, $f(u)=\sum_{j\ge0}(-u/(2-u))^j/(2j+1)^2$, $f(1)=G$, and $R=M^2/n$. A bivariate form $P(y,X)$ has height equal to the largest absolute coefficient in this basis. Its contact is the order of $P(u-1,f(u))$ at zero, and $W=P(0,X)$ is its raw endpoint.

| Evidence | Statement |
| --- | --- |
| **Proved here** | If $R\to\infty$ and $R\log(2n)=o(n)$, at every sufficiently large index there is a form of contact $\ge M$, true height one and bidegree at most $(n,O(R\log(2n)))$ with $0<\lvert W(G)\rvert\le\exp[-(1/2-o(1))R]$. Its endpoint cannot contain the hypothetical minimal polynomial. [Construction](height-one.md) |
| **Proved here** | In the sparse range the analytic bound has exponent $-(1/2-o(1))M^2/(n+2m)$ plus $\log H$ for every auxiliary degree $m$ with $M/(n+2m)\to0$ and $M^2/(n+2m)\to\infty$. Its prefactor only costs $O(\log(1+M^2/(n+2m)))$. [Two boundary estimates](mixed-transfer.md) |
| **Proved obstruction** | In the construction the unique lowest monomial has exponent $v\ge(1/2-o(1))R/\log(1/G)$. The remaining factor has absolute value at $G$ between two fixed positive constants. This also prevents degree $o(R)$ for every growing-height design satisfying the explicit initial-coefficient dominance test. [Factor and generalization](height-one.md) |
| **Finite certificate** | At $(n,M,m)=(2^{60},2^{36},12\cdot2^{23})$ a binary collision exists, its endpoint obeys $0<\lvert W(G)\rvert<e^{-1900}$ and begins above power 15,168. The proof counts exact outputs. The separate six-monomial form has exact contact two and its primitive endpoint has interval $(3/100,1/25)$. [Output](output.txt) |

**Dependencies and scope.** PR 59 at submitted head [18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29](https://github.com/alephnan/CatalanTranscendence/tree/18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29/approaches/periods/work/PER-proposal-alephnan-20261125-short-lifts) supplies the sparse conformal chart, its expansions and the single-contact row count. Its upper bound charged $(4/3)^m$ and its small-degree count left endpoint divisibility open. PR 55 at [33d24ee9c3bbf806f7750468172ec5da28035d5d](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/cyclotomic.md) establishes the two-bank formula and bound $4/3$ for the selected branch. These source statements from research submissions were checked against their proofs. The arithmetic choice here uses interval dominance in place of a prescribed irreducible residue.

**Reproduction and verification.** From the repository root, using Python 3.12.14 and Git 2.56.1, run

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261125-residue-escape/replay.py --check
python -B scripts/verify.py
~~~

The standard-library replay checks the genuine rational jets, both boundary inequalities, the finite binary count, and the explicit example. The output describes the finite count as an existence certificate. The asymptotic results use the accompanying proofs. A separate reviewer checked the Stieltjes sign and constant, both banks of the exterior boundary, the degree-uniform geometric sums and the nonvanishing after bivariate deflation. The two independent checks used identical mathematical files before the predecessor's remote revision link was corrected. No formal proof build or global novelty claim is made.

**Integration and next gap.** Proposed registry entry: height-one, provably nonzero Catalan endpoints at contact above square root, with a degree-uniform transfer and a necessary endpoint monomial in the separated family. For a fixed candidate $A$, the standard norm estimate charges $\deg(W)\log\mathcal M(A)$ for the other embeddings and denominators. Here the monomial absorbs all the smallness up to a bounded factor. The first unresolved step is to produce a comparably short matched endpoint that remains sufficiently small after removing such factors and controls this norm cost. The construction does not exclude any new algebraic degree of $G$.

**Credit and coordination.** Rafael Guevara (@alephnan) directed the November 25, 2026 coordinated 300-minute assignment. An OpenAI Codex research worker derived this result from the named predecessors on canonical base **5bdc0efbb852d3d81a47e25972f5e19c8a44a577**. Its assignment was 115 minutes and this directory is its write scope for this submission. The runtime model variant and effort were not exposed. The coordinating worker checked canonical overlap. Mathematical admission remains with the maintainer.
