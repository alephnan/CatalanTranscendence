# A larger disk for every rational Catalan slope

**Proved here, rung none.** For every $aG+b\pi^2$ with
$a,b\in\mathbb Z$, $a\ne0$ and $G=L(2,\chi_{-4})$, a rational
Taylor construction increases the radius at the regular initial
value from $3-2\sqrt2$ to $1/5$ and decreases the exact prefix
denominator log-rate from $5/6$ to $31/42$.

Let $\alpha=3-2\sqrt2$ and $T=(1-6x+x^2)^{-1/2}$. Each primitive
$F$ below has rational Taylor coefficients and reaches
$aG+b\pi^2$ at $\alpha$. Exactly this initial value $X$ makes
$T(X-F)$ regular there. The arithmetic rates apply to $F$ and to
$T(X-F)$ for every fixed **rational** $X$.

| Result | Regular radius | Prefix log-rate |
|---|---:|---:|
| [Theorem 1](proof.md), non-torsion logarithms | $0.186977\ldots$ or $1/5$ | $5/6$ |
| [Theorem 2](matching.md), cancellation on half the primes | $1/5$ | $31/42$ |
| [Theorem 2](matching.md), weighted combination | $0.186977\ldots$ | limsup $\le27/40$ |
| [Theorem 3](pullback.md), integer substitution for each $K\ge6$ | $>\alpha e^{1/(8K)}$ | $31/(42K)$ |

The [slit proposal, Theorems 1–3](https://github.com/alephnan/CatalanTranscendence/tree/8f23ef55a6d508ce2f428339bb9d20ef6ca273ce/approaches/periods/work/PER-proposal-alephnan-20261211-slit)
retains a logarithm at $-\alpha$ in a specified torsion class.
Here the new divisors use [two extra angles](angles.md).
A [finite congruence](arithmetic.md) gives every prime-power
threshold in Theorem 1 for $p\nmid a$. The first cost at $p\ge5$
depends on the Fermat quotient of two.
[Proposition 4](dilates.md) gives another delay directly in the
angular logarithm for $G$, with a shrinking disk.

**Decision for M2.** A rational value would give a rational
series of larger radius and arbitrarily small denominator rate.
The guaranteed radius stays below one. A positive determinant
margin with proved nonvanishing or another analytic input is
still needed. No irrationality or degree exclusion follows.

Run `python3 -B replay.py --check` here. The author [replay](replay.py)
on Python 3.14.7 checks expansions through 84, prefix arithmetic
through 3600, a cube through 540 and the leading coefficient
for the $K=38$ transfer. We request scoped incorporation of
Theorems 1–3 and Proposition 4. [Results](output.txt) ·
[Claims](knowledge.json) · [Scope](scope.md)
