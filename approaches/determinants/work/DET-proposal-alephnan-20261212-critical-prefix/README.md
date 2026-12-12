# Simultaneous linear estimates from the smallest supported Catalan graph

**Proved here**, targeting M3 with attained rung **none**, an integer
linear polynomial cannot be simultaneously too small at Catalan's
constant $G=L(2,\chi_{-4})$ and the dyadic period
$\eta=\frac12\sum_{k\ge0}4^k/((2k+1)^2\binom{2k}k)$.

For all integers $a,d$ with $H=\max(|a|,|d|)$ sufficiently large,
$$
      |aG-d|>H^{-1.442}\quad\text{or}\quad |a\eta-d|_2>H^{-3.387}.
$$
The [product-formula margin](proof.md) exceeds $.000076301$.
It is essential here to bound both evaluations. No irrationality
measure for $G$ alone or quadratic exclusion follows.

The [nonnegative graph](graph.md) from
[the odd-volume proposal](../DET-proposal-alephnan-20261212-odd-volume/proof.md)
at `e6a0a3242e03910742a0dd3df1ef028d42a89873`, equation (1),
has a one-dimensional solution space on its first $r+1$ labels
at size $2r+1$. We compute the vector, [real signs and rates](real.md)
and exact dyadic valuations. The [last coordinate](endpoint.md)
recovers Zudilin's recurrence and its dyadic limit. The linear
estimate uses two interior coordinates near $2r/3$ with
[extra odd divisors](primes.md). A second prime power in
overlapping cases comes from interpolation across low residues.
The [predecessor comparisons](scope.md) are unreviewed.
No theorem from those packages is assumed.

These formulas permit direct tests of a nonzero trace pairing
with an explicit supported input. The first open obligation
is to preserve nonvanishing together with the two required
errors after imposing the trace equation.

**Checks.** In this directory run `python3 -B replay.py | diff -u output.txt -`.
The [controls](checks.md) include exact polynomial identities,
three primitive scales and 219 overlap cases. Rafael Guevara
directed the investigation. OpenAI Codex GPT-6 produced the
proofs and author checks at base
`30fd5dd14e6480ebecec90d26c0cf47bc4a973d9`.
Request scoped incorporation of the [two claims](knowledge.json)
after independent review.
