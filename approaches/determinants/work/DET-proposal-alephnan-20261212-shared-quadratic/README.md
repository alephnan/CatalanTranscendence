# Real and dyadic Catalan values cannot share a quadratic

**Proved here, target M3, attained rung none.** No nonzero
polynomial in $\mathbb Q[X]$ of degree at most two vanishes
at both Catalan's constant $G=L(2,\chi_{-4})$ in $\mathbb R$
and the value $\eta$ in $\mathbb Q_2$ of the same rational
Ramanujan series
$$
        \frac12\sum_{k\ge0}\frac{4^k}{(2k+1)^2\binom{2k}k}.
$$

**Quantitative form.** For any nonzero $F\in\mathbb Z[X]$
of degree at most two and sufficiently large maximum
coefficient height $H$,
$$
              \max\{|F(G)|,|F(\eta)|_2\}>H^{-190}.
$$
The [proof of separation](separation.md) also gives
$\mu_2(\eta)<6.609$ for reduced rational height.
There is no effective starting height here.

**Method.** The [rate check and theorem](proof.md) use
a Löwner determinant with disjoint negative node sets.
Two [meromorphic representations](analytic.md) bound the
real value and coefficient length. A unique least term gives
[dyadic nonvanishing](dyadic.md) at every index. After the
[odd-prime cost](odd.md) the normalized exponent of the
resultant product is below $-0.04042625$.
[Minor estimates](stability.md) allow the roots to move.

**Decision.** The [earlier two-place test](../DET-proposal-alephnan-20261124-two-place-pencil/joint.md)
left common quadratic degree open. A putative minimal
quadratic $F$ of $G$ now satisfies $F(\eta)\ne0$. This
removes one alternative from [the split moment
test](https://github.com/alephnan/CatalanTranscendence/pull/162).
The first missing step there is to produce short pairs
violating the required congruence at unbounded indices.
Even a quadratic $G$ would not by itself force $F(\eta)=0$.

**Checks.** Run both [replays](controls.md) with Python 3.10+
and the standard library. The [integer records](witnesses.json)
include the two local evaluations at $n=8,16,24$.
The proof uses no unreviewed input. See [scope and
credit](scope.md) for the assignment, prior work and checks.
Independent review is requested for
[DET-20261212.shared-quadratic](knowledge.json).
