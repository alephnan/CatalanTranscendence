# Odd-prime volumes and graph pairings

**Proved here, rung none.** For the rational Löwner pencil of
Catalan's constant $G=L(2,\chi_{-4})$ on the nonnegative labels
$0,\ldots,n-1$, the odd common denominator of all maximal
minors of $[H_0\ H_1]$ has exact log rate $8/3+\log2$ per $n^2$.
In graph coordinates $[M\ I_n]$ the rate is $8/3$.
[Theorem 1](proof.md) gives both rates at every limiting
minor-size fraction. This settles the odd volume charge in
this normalization.

[Theorem 2](proof.md) concerns integer graph inputs $v,u$
satisfying (4), including integrality for the label-weighted
inputs. The largest odd divisor of all $u^t v$ has log rate
$10/3$ per $n$. This persists after arbitrary separate
rational subspace restrictions of codimension $o(n)$ on
each input. Restrictions coupling the inputs or selecting
only short pairs could change the divisor. Nonvanishing
under these additional restrictions remains open.

The [quotient reduction](local.md) proves the necessary
all-size determinant nonvanishing. A [shift identity](smith.md)
bounds the rank lost in the middle prime band and controls
the [pairing](pairing.md) above $n$. The proofs require no
unreviewed repository theorem and give no degree exclusion
for $G$.

[Scope](scope.md) · [Controls](controls.md) ·
[Claims](knowledge.json)

```sh
python3 -B replay.py
python3 -B pairing.py
```
