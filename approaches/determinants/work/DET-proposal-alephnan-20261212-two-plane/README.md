# DET-20261212.two-plane · Short Catalan columns on a prefix

**Proved here, rung none.** For Catalan's constant
$G=L(2,\chi_{-4})$ we construct simultaneous graph
approximations to $G$ and its dyadic counterpart whose last
$3n/7$ slots vanish in both rational vectors.

For every sufficiently large $n$, row P of [the theorem](proof.md)
gives at least $\exp(.0013 n^2)$ pairs $(v,u)$ in the
nonnegative Löwner graph over $\mathbb Z[1/2]$, supported on
$i<\lfloor4n/7\rfloor$. They satisfy
$$
 \|v\|_2\le e^{2.075n},\qquad
 \|u-Gv\|_2\le e^{-.035n},\qquad
 \nu_2(u-\eta v)\ge\lceil\sqrt n\rceil,\qquad
 \nu_2(v)\ge\lceil\sqrt n\rceil-\lfloor34n/7\rfloor
$$
with $\eta$ defined by [the local series](local.md).
The span has linear dimension. Each nonzero pair has
independent vectors. Larger supports give smaller errors,
including $e^{-.73n}$ on the first two thirds.

The [rectangular volume](support.md) keeps the omitted rows
as equations. It uses [coordinate divisibility](profile.md),
additional odd restrictions on deleted outputs and two
different limiting node distributions. [Full-support caps](real.md)
also improve a two-graph numerical comparison. One full design
has recurring intervals of complete zero tails. Short integer
relations on its concatenated outputs recover the plane of
inputs and outputs.

**Decision.** These estimates permit exact deletion before
seeking a nonzero pairing. That pairing at the required
trace and size constraints remains open. This work excludes
no algebraic degree of $G$. See [scope](scope.md) for the
closest comparisons. No unreviewed result is imported.

Rafael Guevara directed the research. OpenAI Codex supplied
the proofs, certificates and [self-checks](checks.md).
Independent review remains open. Please consider
[the scoped claim](knowledge.json) for incorporation.
