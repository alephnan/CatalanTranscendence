# DET-20261212.dyadic-slopes · Signed Löwner determinants

The signed determinant pencil for Catalan’s constant
$G=L(2,\chi_{-4})$ and the dyadic period $\eta$ has simple
roots in $\mathbb Q_2$ which avoid every fixed nonzero polynomial
over a number field along a specified subsequence (**proved here**,
target M3, rung attained **none**).

**Statement.** For every split of $[-B,-1]$ into equal parts
with common $[0,C-1]$ and $B/2+C\ge1$, [the local
theorem](proof.md#3-every-taylor-valuation) gives every translated
coefficient valuation. In the signed case $n=4a$ of #163,
at $n=12\cdot2^j$ consecutive root-distance valuations equal
$j-2$ and $-12-5j$. Thus for each nonzero polynomial over a
number field the [resultant](applications.md#2-the-exact-resultant-at-two)
is eventually nonzero. Its dyadic valuation is only $O_F(n)$
for fixed integer $F$ with $F(\eta)\ne0$.

**Decision.** For the signed graph matrix $M=-H_1^{-1}H_0$
and diagonal label matrix $D$, a nontrivial combination of
$D^i M^j$, $i\le d$, $j\le h$, has nullity at most
$(h+1)d+h$ at every size over every number field. The
[rank proof](operators.md) also handles reversed products,
transposes and three tests on the opposite graph.
[DET-20261212.signed-leading](leading.md) gives the raw leading
coefficient at all primes and at infinity.

**Challenge.** The [discriminant bound](applications.md#3-primitive-size-from-the-discriminant)
forces primitive log length at least
$((37/24)\log2-o(1))n^2$. Conditional on the real lower
estimate (17), the absolute quadratic score has positive lower
rate above $0.7362$. An M3 argument still needs a stronger
estimate at the other conjugate or additional arithmetic savings.

**Evidence and handoff.** [Scope and sources](scope.md) records
the base and compares #163 and #152. Neither supplies a hypothesis.
[Author checks](checks.md) include primitive polynomials at
five signed sizes, 593 small grids and direct matrix tests.
The coordinating Codex agent gave a same-family advisory read.
Independent review remains open. Rafael Guevara directed the
effort. OpenAI Codex supplied proofs and replays. We request
scoped incorporation of [both claims](knowledge.json).
