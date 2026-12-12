# DET-20261212.signed-shifts · Catalan trace products

**Proved here, rung none.** For Catalan's constant $G=L(2,\chi_{-4})$
we construct simultaneous integer forms for $G^2-rG$ and its
dyadic counterpart using shifts of the nonnegative Löwner grid.

Fix $r\in\mathbb Q$. At every sufficiently large size $n$,
[the theorem](proof.md#2-statement) gives many linearly independent
choices of two input pairs, the second chosen after the first.
All prescribed products $p,q$ are integers, possibly both zero.
One design has $n/80+o(n)$ trace equations and
$|p-(G^2-rG)q|\le e^{-n}$. A second has $n/1000+o(n)$
equations and
$$
 |p-(G^2-rG)q|\le e^{-.04n},\quad
 \nu_2(p-(\eta^2-r\eta)q)\ge 5.25n,\quad
 |q|=O_r(e^{3.63n})
$$
for $2G\ne r$, with $\eta$ defined by [the local series](local.md).
The rate check includes joint minor content and both real size
constraints. An individual real row error can grow.

**Decision.** For a proposed quadratic $X^2-rX+\sigma$ missing
$\eta$, the second design forces every product to vanish if
$G$ has that minimal polynomial. It suffices to get a single
nonzero pairing at unbounded sizes. Each input supplies independent
tests on the full opposite space. That independence can fail
on short restricted inputs. [Nonzero products](relations.md#3-a-nonzero-test-at-a-relaxed-row-size)
are achieved with relaxed row bounds $e^{17.7n}$, beyond the
real budget. No algebraic degree is excluded.

**Comparison and checks.** [Scope](scope.md) pins the earlier
differential operators of #152, signed pencil of #163 and
polynomial weights of #166. We prove [a rank bound](rank.md)
for ordinary shifts with polynomial weights over any number
field, and a [real estimate](real.md) for variable caps.
No unreviewed theorem is imported. The auxiliary bound ten in
[the relation test](relations.md) explicitly assumes odd
divisibility. [Author checks](checks.md) include all commands,
precision conventions and three or more sizes.

Rafael Guevara directed the research. OpenAI Codex developed
the proof and supplied self-checks. The coordinator gave a
same-family advisory read. Independent review remains open.
Please consider [this claim](knowledge.json) for scoped incorporation.
