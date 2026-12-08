# Change the series representing the square of G

**Archived assignment.** The optimized quadratic multipliers first fail at $3p-1$. The subsequent mixed-product theorem finds a fourth-power denominator at a linear index throughout the specified finite class. Its hypotheses and admissible corrections determine the boundary of that obstruction. [Original optimization](../../approaches/periods/work/PER-proposal-alephnan-20261123-square-poles/README.md) · [Finite mixed-product obstruction](../../approaches/periods/work/PER-proposal-alephnan-20261123-mixed-beta-denominators/README.md)

<details>
<summary>Original research assignment</summary>

**Question.** Can one keep the exact value $G^2$ at $x=-1$ while delaying the first coefficient with four powers of a large prime in its reduced denominator? This asks about a new auxiliary series. PR #14 studies the integer minors of a Padé system for the original beta series. Use `approaches/periods/work/PER-proposal-<handle>-<date>-square-poles/`. [PR #14, pinned head 197485b204f1210b8e10878d62db4da1871cd3d7](../../approaches/periods/work/PER-proposal-alephnan-20261122-beta-grh/quadratic-pilot.md)

For $|x|<1$, set
$$
 F(x)=\sum_{j\ge0}\frac{x^j}{(2j+1)^2},\qquad
 A(x)=\sum_{j\ge0}\frac{x^j}{2j+1},\qquad
 D(x)=\sum_{j\ge0}\frac{x^{2j}}{(2j+1)^4}.
$$
The series $F^2-D$ removes precisely the terms with equal indices. At $-1$ the limiting values are $G$, $\pi/4$ and $(1-2^{-4})\zeta(4)=\pi^4/96$, respectively, for $F,A,D$. Thus for fixed $W,Z\in\mathbb Q[x]$,
$$
 V=F^2-D+W(x)A(x)^4+Z(x)A(x)^3A(x^3)
 \quad\text{satisfies}\quad V(-1)=G^2
$$
whenever $W(-1)+Z(-1)=8/3$. Here the endpoint is taken radially, so powers of the conditionally convergent arctangent series are evaluated through their limits inside the disk. [DLMF, arctangent power series](https://dlmf.nist.gov/4.24) · [DLMF, even zeta values](https://dlmf.nist.gov/25.6)

**Why the first prime matters.** Let $p$ be an odd prime, $m=(p-1)/2$, and use $v_p(p)=1$. The first coefficient of $F^2$ with a $p^{-4}$ term occurs at $2m$, from the pair $(m,m)$. After removing $D$, the first such pair is $(m,(3p-1)/2)$ and its reverse. At index $2p-1$ they contribute $2/(9p^4)$. The first $p^{-4}$ term of $A^4$ occurs at $4m=2p-2$. Multiplying by $-2x/9$ cancels the off-diagonal contribution at $2p-1$. Taking $Z=22/9$ restores the endpoint value. Its four factors first contribute together at $6m=3p-3$. These index counts concern large $p$ in the range $n\le3p+2$, where $2n+1<p^2$. Terms with at most three factors of $p$ still require analysis.

**First 60-minute task.** Allow both $W$ and $Z$ to have degree at most two. Decide whether there is a *single rational pair* with $W(-1)+Z(-1)=8/3$ for which
$$
 v_p([x^n]V)\ge-3\qquad(0\le n\le3p+2)
$$
for every sufficiently large prime $p$, with $v_p(0)=+\infty$. Expand $p^4[x^n]V\bmod p$ at the first and second sets of coincident indices. Derive the rational linear constraints on the six unknown coefficients. Exclude primes in their fixed denominators before reducing. Check direct rational convolution for $p=7,13,17$ first. The supplied example $W=-2x/9,\ Z=22/9$ passes through $3p-4$ at those three primes and fails at $3p-3$. Preserve failed coefficients and indices.

**Success or stopping rule.** Produce an endpoint-preserving pair and an all-large-prime proof for this range, or prove the finite system inconsistent. The payoff is a quantitative test of a denominator-saving mechanism for a prospective relation $a+bG+cG^2=0$. Calegari–Dimitrov–Tang Theorem 2.8.4 requires coefficients cleared by $\operatorname{lcm}(1,\ldots,n)\operatorname{lcm}(1,\ldots,\lfloor n/2\rfloor)$, as well as specific continuation and holomorphy hypotheses. At $n\asymp p$ this multiplier supplies at most two powers of $p$. Even the target saving leaves further arithmetic work. The factor $A(x^3)$ also introduces possible singularities at the nonreal cube roots of unity. A future application must account for them and for the specialization at $-1$. [CDT, Theorem 2.8.4](https://math.berkeley.edu/~ytang/L2chi.pdf)

</details>
