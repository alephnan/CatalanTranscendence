# What happens to the triangle determinants when the weight grows faster than their order?

**PER-proposal-alephnan-20261127-triangle-spectrum.** In the triangle Hankel family of issue #11, let $n$ be the matrix order and $t^h(1-t)^k$ the weight, with nonnegative integer exponents. Put $m=h+k$. For **every** sequence with $m\to\infty$ and $n/m\to0$, the primitive integer determinant $P$ satisfies

$$
             \big(P(G)\,\|P\|_1^{\,d-1}\big)^{1/n}\longrightarrow\infty
             \qquad\text{for every fixed integer }d\ge2 .
$$

This rules out the coefficient-norm resultant test throughout this regime, including unequal and oscillating shifts. For the **actual** conjugates of a hypothetical degree-$d$ Catalan constant, the only limiting weight ratios that can still produce sufficient cancellation correspond one-to-one to real conjugates below $G$. For degree two, there is at most one such ratio. Its formula and the necessary exponential rate are explicit. [Primitive height and resultant proof](primitive.md)

## Where the roots go

Write $x=\lim h/m$ where this limit exists. The triangle coordinate $t=(2xy)^2$ takes values in $[0,1/4]$, whereas the coefficient of $X$ in the moment pencil comes from the arcsine measure on $[0,1]$. Under the weight, the latter concentrates at $x$. The exact density of the triangle measure relative to the arcsine measure is a decreasing function $F$ on $(0,1/4)$, extended by zero on $[1/4,1]$. The comparison holds uniformly for all test polynomials of degree less than $n$. [Density, uniform localization and spectral proof](spectrum.md)

| Limiting $h/m$ | Location of every root of the primitive polynomial | Consequence |
| --- | --- | --- |
| $0$ | All roots go to $-\infty$. On every fixed compact set, $\lvert P(z)/A\rvert^{1/n}=(\pi/4)\log(1+k/(h+n))+O(1)$, with $A$ the positive primitive leading coefficient. | Every fixed conjugate evaluation grows on the $n$th-root scale. |
| $0<x<1/4$ | All roots tend to $G-F(x)$, strictly below $G$. | A conjugate can affect the leading resultant rate only if it equals this point. |
| $x=1/4$ | All roots tend to $G$ at a subexponential rate on the $m$ scale. | The prime factors already force a positive resultant rate. |
| $1/4<x\le1$ | All root distances to $G$ equal $\exp(-mI(x)+o(m))$, with $I(x)=x\log(4x)+(1-x)\log(4(1-x)/3)$. At $x=1$ use $0\log0=0$. | The primitive leading coefficient overcomes the gain, including in the product over the actual conjugates. |

For $x\ge1/4$ the lower limit of $\log|\operatorname{Res}(T,P)|/(nm)$ exceeds $1/2$ if $T$ is a hypothetical minimal polynomial of $G$ of degree at least two. The height estimate counts three disjoint prime intervals. One gives an exact valuation $v_p(A)=2n$ with opposite residue roots when $h$ and $k$ are interchanged. As a small check, $(n,h,k)=(3,12,20)$ and $(3,20,12)$ both have $v_{31}(A)=6$. The distances of their closest roots to $G$ lie in $(1.31,1.32)10^{-5}$ and $(5.73,5.74)10^{-12}$ respectively. [Exact polynomials and rational enclosures](certificate.json)

## Claim review

- **Proved here, submitted for review.** Theorems 1–3 and the unequal-shift prime lemma concern the rational moments of the specific simple-pole triangle and their positive-leading primitive polynomial over $\mathbb Z$. They assume no arithmetic degree for $G=L(2,\chi_{-4})$; the character is the odd primitive character of conductor four. **Conditional.** The actual-conjugate conclusion supposes that $G$ has a fixed minimal polynomial $T$ of degree $d\ge2$ over $\mathbb Q$. **Obstructed.** The coefficient-norm test fails for all the specified shifts. **Open.** The arithmetic nature of $G$ and the rate at any exceptional conjugate.
- **Assignment and scope.** Rafael Guevara (@alephnan) directed the contribution and requested a private PR for review. OpenAI Codex derived the arguments, wrote the replay and performed the author self-checks. The specific runtime variant and effort were not exposed. The single-writer scope is this directory on branch `research/PER-proposal-alephnan-20261127-triangle-spectrum`, based on `9563b902a69e74bb37496c33d32a129ca894df1f`. The 60-minute foreground assignment reserved the final quarter for checks and handoff. The initial test was to derive the density and compare its first moments with the original pencil. The stopping condition was a proved range of root locations and a conclusion for the same primitive resultant, or a precise obstruction. At selection, the repository had no open PRs. Issues #9 and #13 track different pencils. [Continuing research issue #11](https://github.com/alephnan/CatalanTranscendence/issues/11)
- **Finite certificate.** The exact replay integrates outward bounds for the first three moments of the derived density and encloses the published affine values. It checks all 5,778 eligible prime/index cases for $1\le n\le5$, $0\le h,k\le40$, verifies the localization bound on 756 entire polynomial spaces using positive leading minors, and bounds all seven rate endpoints by rational logarithm series. Ten primitive polynomials have ascending coefficients, content one, positive leading sign, degree, height, $\ell^1$ norm, and rational enclosures for $P(G)$ and both extreme root distances. The replay tests each polynomial at three additional rational arguments by a permutation determinant, checks both signs of $\chi_{-4}(p)$ and both weight orders, and recovers the known pencil $M(X)=X$ at $(1,0,0)$. Dropping the smaller-shift constraint in (8) would predict $v_{13}(A)=2$ at $(1,9,10)$, where the primitive polynomial gives zero valuation. All ten intervals for $P(G)$ are strictly positive. These are finite author checks. [Replay](replay.py) · [Full certificate](certificate.json)
- **Proposed registry and credit.** Record the obstruction for every $n=o(h+k)$ and the finite set of exceptional limiting ratios for the actual conjugates under this provisional ID. Credit the source authors for the triangle periods and the project contributors to #12, #27, #30 and #42 for the affine moments and prime arithmetic. Scoped mathematical review and validated incorporation are requested. Rafael retains stable-ID assignment, admission and merge decisions.

### Inputs and verification status

| Source and revision | Input actually used |
| --- | --- |
| [Eskandari, Murty and Nemoto, arXiv:2510.20648v3, Theorem 1.1.1 and its examples](https://arxiv.org/html/2510.20648v3#S1.SS1) | **Source statement checked.** The source's pole parameter is zero. The numerators $(2xy)^{2j}$ are fixed by $(x,y)\mapsto(-y,x)$ and the divisibility condition is automatic. This gives rational linear forms in $1,G$. The first two nonconstant moments agree after rescaling. |
| [PR #12, PER-proposal-alephnan-20261122-triangle-hankel, c61c6abeb07d53eb105d6cd2a5dd77b571adabff](https://github.com/alephnan/CatalanTranscendence/tree/c61c6abeb07d53eb105d6cd2a5dd77b571adabff/approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel) | Sections 1–2, (4)–(5), and §5 supply the affine moments, beta determinant for $a,b>0$, and Gram pencil. Proof inspected and saved replay matched. |
| [PR #30, PER-proposal-triangle-terminal-residue, d074ef753286edf5c5a45a29d1e51598ae6d4866](https://github.com/alephnan/CatalanTranscendence/tree/d074ef753286edf5c5a45a29d1e51598ae6d4866/approaches/periods/work/PER-proposal-triangle-terminal-residue) | Residue proposition (2) and primitive valuation (3)–(5) for $m+n<p<2h$. Includes the centered residue from [PR #27 at 2296795cfa94222ca9c157830f5070a4ad5c2e9b](https://github.com/alephnan/CatalanTranscendence/tree/2296795cfa94222ca9c157830f5070a4ad5c2e9b/approaches/periods/work/PER-proposal-alephnan-20261124-triangle-linear-shifts). Proofs inspected and #30 replay matched. |
| [PR #42, PER-proposal-heavy-diagonal-crossed-pencil, 289f18f48f71737e8e8aaae4b0e9d86cd066cf88](https://github.com/alephnan/CatalanTranscendence/tree/289f18f48f71737e8e8aaae4b0e9d86cd066cf88/approaches/periods/work/PER-proposal-heavy-diagonal-crossed-pencil) | Two-digit congruence (1)–(2) for $Q=1$, $p>11$, and the finite bulk-strip lemma (1)–(2) for $p>131$. The two prime intervals from predecessors are used with their published finite hypotheses. Proofs inspected and block replay passed. These merged research packages retain their recorded admission status. |
| [ENC-0001](../../../enclosures/README.md) and [DET-0001](../../../determinants/README.md) at base `9563b902a69e74bb37496c33d32a129ca894df1f` | Offset-zero strict enclosure with 640 moments for finite evaluations, and the integer resultant for a fixed hypothetical minimal polynomial. The shared enclosure implementation is blob `1fb285e1a947e624dbaa0fae11925d95e20126b0`. |

The analytic estimates use the ordinary prime number theorem and the Jacobi differential operator. The proof gives the operator bound directly by integration by parts and eigenvalues on polynomials. The prime sum is used only on intervals of fixed proportional width. [Prime number theorem, Theorem 1](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/) · [Jacobi equation, DLMF Table 18.8.1](https://dlmf.nist.gov/18.8#T1)

### Reproduction and remaining obligation

From the project root with Python 3.10+ and the standard library, run

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/replay.py
~~~

The author session used CPython 3.12.2 and Git 2.46.0.windows.1. The baseline passed all 16 tests, reproduced all 3,617 ENC-0002 exclusions and resolved 1,680 local Markdown links. The following inherited checks also passed at the pinned base tree.

~~~sh
python -B approaches/periods/work/PER-proposal-alephnan-20261122-triangle-hankel/replay.py
python -B approaches/periods/work/PER-proposal-triangle-terminal-residue/replay.py
python -B approaches/periods/work/PER-proposal-heavy-diagonal-crossed-pencil/block_replay.py
~~~

For a hypothetical smaller real conjugate $\alpha$, the first remaining question on these shifts is how small the product of distances from the roots to $\alpha$ can be at the uniquely specified ratio $x_\alpha$. A concrete first test is the order-one pencil with $h$ on either side of $m x_\alpha$. Derive its signed first correction to $F(x_\alpha)$ from the beta expectation, retaining the integer displacement $h-mx_\alpha$. Compare its error with the necessary exponential rate in [§3](primitive.md). Weights with $h+k=O(n)$ have a separate analysis; the new obstruction covers those with $(h+k)/n\to\infty$.
