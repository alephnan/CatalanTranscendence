# DET-proposal-signed-conjugate-followup · Signed top two orders at the quadratic conjugate

**Result for review.** Assume Catalan's constant $G=L(2,\chi_{-4})$ has exact degree two and trace $r\in\mathbb Q$. In Litsey's actual $58p$-row pencil let $T_p$ be the sum of Taylor orders $53p$ and $53p-1$ about $G$, both evaluated at $r-G$ with their signs. For the integer polynomial $Q_p=(53p)!D_p\Delta_p$ of v7, the result is
$$
 \liminf_{p\ {\rm prime}} p^{-2}\log |T_p| \ \ge\
 \frac{29061}{7}-1560-597\log 2 = 2177.76256177\ldots .
$$
The same bound holds about each fixed rational center. With $C_p={\rm cont}(Q_p)>0$, budgeting this one signed sum separately against Litsey's exponent $54.68745$ with margin $\epsilon>0$ requires $\liminf p^{-2}\log C_p\ge1061.53755588\ldots+\epsilon/2$ on the candidate subsequence. This is a restriction on the proof method. The complete determinant can still be small through cancellation with the remaining orders. [Proof, including the primitive resultant in §5](proof.md)

## What the bound uses

| Evidence | Scope |
| --- | --- |
| **Proved here** | In monomial rows the antisymmetric rational block is strictly totally positive. Two explicit $2\times2$ minors of the slope block after removing its alternating entry signs have opposite signs at every index. At sufficiently large prime indices the signed replacement terms are diagonal entries of a projected matrix times the leading coefficient. |
| **Conditional** | Under the hypothetical quadratic relation the combined top two orders are a single nonzero quadratic-field linear form times a known scalar. Its conjugate and a common denominator for just those two coefficients give the stated lower bound. The bound before the clearing scalar is $-(1560+597\log 2)$ in units of $p^2$. |
| **Obstructed** | Pairing the highest two orders alone cannot attain the published conjugate budget when the actual content growth is below the displayed threshold. The proof quantifies the relative cancellation that the other orders must supply. |
| **Open** | The size of the complete signed evaluation at each fixed hypothetical trace, on infinitely many primes for that trace. Exact degree two, algebraicity and transcendence all remain undecided. |

The original target is $a^m|Q_p(G)Q_p(r-G)|/C_p^2<1$ with $a>0$ the leading coefficient of the fixed primitive quadratic and $m=\deg Q_p$. The resultant is a nonzero integer for all sufficiently large primes under that hypothesis. The proof uses $m=53p$ there and keeps one clearing factor in each evaluation. The six-cell divisor from #28 controls only part of $C_p$. [Proof, (6), (9) and (11)](proof.md) · [Nonvanishing, #10](../DET-proposal-alephnan-20261122-prime-factors/proof.md)

## Exact checks

| Input | What was checked |
| --- | --- |
| Six-row subpencils of the actual design at $N=1,2,3$ | At $t=2/3$, interpolation of original determinants, direct mixed-column expansion, signed row replacements, and exact rational elimination agree on orders 3 and 4. Rows include two reflected pairs, the central row and one genuinely unpaired row. The finite data give complete ascending primitive coefficients, positive leading sign, height, $\ell^1$ norm, and outward rational intervals at $G$ and $2-G$. |
| Nonmonic quadratic control | For the separate test $2X^2-4X+1$, reducing each primitive polynomial modulo the quadratic gives the same resultant as a Sylvester determinant for the raw pilot divided by the square of its content. The pilot clearing is explicitly recorded. |
| Full $58\times58$ pencil at $N=1$ | The exact rational row solve gives 7 positive and 46 negative leading-normalized row replacements at $2/3$. The unshifted penultimate and leading coefficients of $\Delta_1$ are $412,323\bmod1009$ by interpolation from the original matrix. The ratio of the penultimate to leading coefficient centered at $G$ lies between $1.85534\cdot10^{-8}$ and $1.85536\cdot10^{-8}$. |
| Full $116\times116$ pencil at the prime $p=2$ | The leading-normalized replacements split 11 positive and 95 negative at $2/3$. The unshifted penultimate and leading coefficients of $\Delta_2$ are $230,655\bmod1009$ from 108 original determinant evaluations. At $G$ the coefficient ratio lies between $2.71894\cdot10^{-15}$ and $2.71896\cdot10^{-15}$. A second exact solve of the transposed systems agreed on the rational trace and all 106 signs. |
| Signs and constants | All 251 nonempty square minors of a five-column submatrix of $E$ at $N=1$ are positive. At $p=79$ the slope sign checks use the full-design offsets. The replayed #17 reduction gives residues $26,44,77\pmod{79}$ and a nonzero scaled top determinant $53\pmod{79}$. Thus the upper, lower and stacked ranks are $4187,395,4582$ for that actual prime pencil. The replay also checks the denominator lower envelope against both source formulas on every affine segment and encloses $\log2$ by rational arithmetic. |

For instance, at $p=2$ on the six-row subpencil and trace $2$, the signed two-term magnitude at $t=2/3$ is between $0.40989$ and $0.40991$ times the sum of the two term magnitudes. For both complete matrices ($N=1$ and $p=2$) at the same trace but centered at $G$, the two orders have the same sign because $2-2G>0$ and the certified centered coefficient ratios are positive. The signed-to-absolute ratio is exactly 1 in each case. The asymptotic conclusion comes from the field norm and the row denominator estimates. The complete small-prime profiles are finite checks, with no inference from small primes to the eventual-degree theorem. [Base and six-row certificates](certificate.json) · [Full prime-index certificate](full-prime.json)

Run these commands from the repository root using Python 3.10 or later and its standard library.

~~~sh
python -B scripts/verify.py
python -B approaches/determinants/work/DET-proposal-signed-conjugate-followup/replay.py
python -B approaches/determinants/work/DET-proposal-signed-conjugate-followup/replay.py --full-prime
~~~

The standard replay checks the base certificate. At the verification revision it reproduced all three six-row cases, both conditional rate bounds, and the complete $N=1$ profile. The extended replay checks the exact $p=2$ profile. Each compares its regenerated text with the saved JSON, allowing platform newline translation. The baseline passed all 16 tests, matched the 3,617-case certificate and resolved 437 local Markdown links. The nonvanishing and highest-degree predecessor replays also matched their saved certificates. These are authoring-session checks. Independent mathematical review is pending. [Original-matrix construction and exact solves](pencil.py) · [Replay](replay.py)

## Inputs and credit

| Input and revision | Use and status |
| --- | --- |
| Sean Litsey, *An Irrationality Measure for Catalan's Constant*, Hexagon 2610.00187v7 | **Source statement checked.** Equations (2.1)–(2.4), Lemma 2.1, §3.4, Proposition 3.4 and (3.5) specify the design and clearing. Proposition 3.6 supplies the eventual constant-term unit under its three base-unit hypotheses. Theorem 5.1 with §8(d) supplies the published upper bound at $G$. The package checks a conservative lower envelope for the clearing it actually uses. [Paper](https://hexagonmath.org/pdf/2610.00187v7) · [Typeset pole-count formulas at 1afb01b](https://github.com/slitsey/catalan-irrationality-measure/blob/1afb01bed3b3cc15af87dd75456210b39711f364/paper/sec3.tex) |
| OpenAI, mixed-moment recurrences and Proposition 2.1 at adc7f1241b42e322a6451854ab7e4b4c146bf78a | **Source statement checked.** The entry reconstruction and the one-row factorial denominator argument use the parameter-independent rational moment arrays. [Original definitions](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex) |
| DET-proposal-alephnan-20261122-prime-factors, #10, 072958a1225ea8d1ced55e30cb7cb2d3ae1c063f | Merged predecessor. Its base matrices, nonvanishing argument for a fixed algebraic number and exact elimination are used. Scoped mathematical admission is pending in the project ledger. [Proof](../DET-proposal-alephnan-20261122-prime-factors/proof.md) |
| DET-proposal-alephnan-20261123-conjugate-minors, #17, 6c66caf16f1586aa0cc2f39444b4c2717f05b5e0 | Merged predecessor. Uses §§1–3 for the signed row change, full slope rank and eventual degree. The calculation here begins with the additional rational row needed at order $53p-1$. Scoped mathematical admission is pending. [Predecessor proof](../DET-proposal-alephnan-20261123-conjugate-minors/proof.md) |
| DET-proposal-alephnan-20261124-six-cell-graded-content, #28, c76ab3d591f58605b89852f1bb109bc0f009c227 | Merged, consulted for the meaning of its divisor lower bound. The present proof uses the original clearing and the trivial upper bound on the source corank subtraction. [Six-cell result](../DET-proposal-alephnan-20261124-six-cell-graded-content/cells.md) |
| DET-0001 and ENC-0001 at base 76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e | Inherited project proofs. The first supplies the resultant criterion and the second the exact rational enclosures for the finite evidence. [Resultant criterion](../../README.md) · [Enclosures](../../../enclosures/README.md) |

## Record and integration

Rafael Guevara assigned and directed this determinants-track investigation. OpenAI Codex derived the signed obstruction and prepared the proof and replay. The exact runtime model variant and effort were not exposed. Author checks used CPython 3.12.14 and Git 2.56.1 on Linux. No new Lean build or independent review was performed.

The 300-minute budget included verification and handoff. The stopping condition was a signed estimate or a quantified obstruction for a named block of orders. The repository main at the start was 76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e. The branch is **research/DET-proposal-signed-conjugate-followup** and this directory is its entire write scope. Issue #9 is the continuing assignment. At reservation, the repository had no open PRs and its other remote research branch concerned dilogarithm dynamics. [Existing issue](https://github.com/alephnan/CatalanTranscendence/issues/9)

**Proposed registry entry.** Record the signed top-two obstruction conditional on exact degree two, the ranks and signs of the paired blocks, and the required cancellation by the remaining orders. Credit OpenAI for the mixed moments, Sean Litsey for the design and analytic estimate, and the project contributors to #10 and #17 for nonvanishing and exact degree. Requested admission is scoped validation after Rafael's review.

**First remaining gap.** Bound the sum of orders $0,\ldots,m-2$ relative to the signed top pair on the same candidate primes with the actual $C_p$. The first additional coefficient is computable as a sum of order-two principal minors. The proof gives the two rational coordinates that must both vanish for exact three-order cancellation under the quadratic hypothesis. [Proof, §5](proof.md)
