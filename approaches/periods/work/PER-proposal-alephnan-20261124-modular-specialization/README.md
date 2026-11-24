# Deformed Legendre periods at the point giving Catalan's constant

**Result ID** — PER-proposal-alephnan-20261124-modular-specialization. Rafael Guevara (@alephnan) directed the investigation. OpenAI Codex derived the arguments and ran the author checks. Runtime model variant and effort were not exposed. The private project assignment set a 400-minute cap across its research routes. This worktree starts at canonical main `76ae2932c966ad00ee6c5cc52c97ce6fdd165b4e`. Its scope is this directory only. The result is submitted for scoped mathematical review.

**Question.** Can known elliptic-period or functional transcendence theorems settle the arithmetic nature of the even Dirichlet beta values at a single algebraic point, in particular $G=\beta(2)=L(2,\chi_{-4})$? The stopping condition is a special-value proof or a rigorous description of the obstruction for this deformation. The first test was to eliminate the $\pi^2$ term in the second hypergeometric parameter derivative at $z=1/2$.

| Evidence | Conclusion |
| --- | --- |
| **Proved here** | Explicit functions $H_k$ for every $k\ge1$ satisfy $H_k(1/2)=4^k\beta(2k)/k$. In particular $H_1(1/2)=4G$. The central gamma quotient is obtained in two ways. [Specialization and integral formula](specialization.md) |
| **Proved here** | Through order $N$, the parameter coefficients add exactly $3N$ to the functional transcendence degree over the field of unperturbed Legendre periods and derivatives. An explicit transcendence basis contains all $H_k(z)$ and $H_k(1-z)$ through that order. [Monodromy proof](monodromy.md) |
| **Proved here** | At $z=1/2$ these opposing coefficients agree in every order. Over the unperturbed numerical field $B$, the field of all specialized coefficients is exactly $B(\beta(2),\ldots,\beta(2N))$. The relative numerical transcendence degree is at most $N$. [Field computation and applicability of external theorems](monodromy.md) |
| **Finite certificate** | Rational intervals for the first six values computed from the hypergeometric recurrence meet intervals computed from the alternating beta series. Lie bracket closure at $0\le N\le10$ gives the predicted dimensions modulo each of 101 and 1009. [Replay](replay.py) · [Saved output](output.txt) |
| **Open** | The argument leaves the first positive coefficient's arithmetic transcendence unresolved. It proves no new exclusion of algebraic degree for $G$. |

## Inputs and checks

The main proof uses the classical Gauss summation and continuation formulas and gamma products with their parameters and numbered DLMF references in [the value calculation](specialization.md). The source statements were checked in the DLMF on 2026-11-24. It uses no predecessor conjectures or unreviewed computational premises from this repository. The known numerical corollaries and scope checks rely on Nesterenko, Corollary 5, Rivoal–Zudilin, Theorem 1, Beukers, Theorems 1.2–1.3, and Bakker–Tsimerman, Theorem 1.1, with the exact hypotheses used and sources in [the final section](monodromy.md). No literature priority is claimed. PR #21 treats rational pullbacks for a different functional-equation method. PR #29 bounds large-prime content for a different polynomial family.

Run the following with Python 3.10+ and its standard library from the project root. The author run used Python 3.12.14 and Git 2.56.1.

~~~sh
python -B scripts/verify.py
python -B approaches/periods/work/PER-proposal-alephnan-20261124-modular-specialization/replay.py
~~~

The baseline passes its 16 tests, reproduces the 3,617-polynomial certificate and resolves local Markdown links. The [second command's output](output.txt) records outward rational bounds with denominator $2^{65}$ and the two series of ranks, and a separate modular Fourier identity check. No Lean build was performed. These are author checks of the derivation and implementation.

**Interval bounds.** The direct series computation uses $0\le n<104$. The unsigned coefficient of $t^k$ in its $n$th hypergeometric coefficient is at most $6^k/k!$ because the unperturbed coefficient is at most one and $\sum_{j\ge0}(j+1/2)^{-2}\le4+\int_0^\infty(x+1/2)^{-2}dx=6$. Indeed the $k$th elementary symmetric sum is at most the $k$th power of the sum of the entries, divided by $k!$, by expanding the latter power. Every coefficient at a fixed order has sign $(-1)^k$ or is zero. Thus for omitted indices $n\ge M$ multiply that bound by $2^{1-M}$ for $F$ or $2^{2-M}(M+1)$ for $F_z$ at the central argument. The logarithms use interval arithmetic in the identity $A'=A(\log A)'$, here in the parameter $t$.

For an independent comparison, the sequence $(2n+1)^{-2k}$ consists of moments of $x^{2n}$ on $[0,1]$ with probability density $(-\log x)^{2k-1}/(2k-1)!$. Its $j$th alternating difference is the integral of $(1-x^2)^j$ at the initial index and lies in $[0,1]$. Expanding $1/(1+x^2)=\sum_{j\ge0}2^{-j-1}(1-x^2)^j$ bounds the error of the 104-term Euler transform by $2^{-104}$. Both methods use exact rational arithmetic before final outward rounding.

**Structural checks.** Two applications of Gauss summation verify the derivative normalization without the Wronskian. The full monodromy uses $t=(a-1/2)^2$ since the family is even about $a=1/2$. Using the first derivative in $a$ would give zero. The ratios are well-defined on the principal interval, and the Wronskian controls the divisors used at a generic ordinary point. The numerical square root in the field reconstruction means formal power-series expansion with a known constant term. No adjoining of arbitrary specialized square roots is required.

## First remaining obligation

At $N=1$ the central computations give $B_1=B(G)$. An arithmetic lower bound $\operatorname{trdeg}_{\overline{\mathbb Q}}B_1\ge3$ would suffice for transcendence. This is stronger than transcendence of $G$ alone, since $G$ could be transcendental and algebraic over $B$. Equation (5) identifies the concrete modular target, the integral of $\theta_2^4\theta_4^4$ from $i$ to the infinite cusp. Equation (6) shows that the three completed critical moments detect only the sum of the zeroth and second incomplete moments and the first incomplete moment. The next test is whether a second, arithmetically controlled endpoint relation has nonzero pairing with the residual vector $(1,0,-1)$. A candidate theorem must bound the zeroth incomplete moment or give a relation to independently controlled periods. A theorem about just the unperturbed elliptic curve cannot supply the new coordinate.

**Integration and credit.** Proposed registry entry: central specialization of the deformed Legendre equation realizes the even beta values, with full parameter-jet monodromy and an explicit arithmetic specialization gap. Proposed credit: research directed by Rafael Guevara with OpenAI Codex assistance. Maintainer review and admission remain pending. All five files are local to this result; there are no shared-code consumers.
