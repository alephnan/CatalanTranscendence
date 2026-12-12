# Odd divisors after imposing the trace equations

**Proved here, rung none.** For the two rational graphs used to
test Catalan's constant $G=L(2,\chi_{-4})$ on the nonnegative labels,
with graph integrality for the inputs and their label multiples,
the largest odd divisor of all input pairings $u^t v$ has
logarithm $(10/3+o(1))n$ even after the simultaneous trace
equations for any fixed rational trace.
[Theorem 2 of #169](https://github.com/alephnan/CatalanTranscendence/blob/b97a1353d556729c83e149b970a66641c19e3021/approaches/determinants/work/DET-proposal-alephnan-20261212-odd-volume/proof.md)
addressed separate restrictions. This proof is independent of
that pending result.

The [theorem](proof.md) gives nonzero pairings at every
sufficiently large size. It includes arbitrary separate rational
subspace restrictions of codimension $o(n)$ and every operator
$O=D^i U^s$ with $0\le i,s\le e_n=o(n)$, where $D$ multiplies
by the label and $U$ shifts the input by one. It allows the
additional commutation equations for these operators. In
particular the number of coupled equations can exceed $n$.
[The corollary](proof.md#4-uniform-coordinate-divisor)
gives a common odd input divisor of log rate $5/3$ across
two sizes of bounded ratio, normalized by the smaller size.

[The extension](span.md) gives full rational span for the
entire array of shifted pairings. For every sequence of nonzero
integer matrices in the rational operator span with log height
$o(n)$, the corresponding pairing still has odd rate $10/3$.

The [local estimates](local.md) give the necessary powers.
The [coupled construction](coupled.md) attains those powers
in three prime bands using a [moment lemma](pearson.md).
A [single minor](exceptional.md) bounds all remaining
primes, including those outside the denominator range.

[A single pair](single.md) can attain a positive odd integer
$u^t v<\exp(3.51n)$ if $\limsup(e_n+1)^2/n\le1/1000$,
using a dyadic rational column and integral row. When
$(e_n+1)^2=o(n)$ the least such pairing has exact log rate
$10/3$. This statement has no height constraints. An odd pairing
cannot meet arbitrarily high column precision at a fixed
2-adic target $\xi$ with $2\xi\ne r$.

The application is a test for a putative quadratic of $G$.
At an integer pairing cap of $\exp((3.63+o(1))n)$ these
unrestricted odd divisors alone cannot force vanishing.
[The height theorem](heights.md) retains the exact rate
and nonvanishing at relaxed real log bounds $4.40n,13.44n$,
with the stated dyadic accuracy supplied by powers of two.
The necessary small real errors remain open. The results
give no degree exclusion.

[Scope](scope.md) · [Controls](controls.md) ·
[Claims](knowledge.json)

```sh
python3 -B replay.py
python3 -B single.py
```
