# DET-20261212.dual-kernel · Small products for a prescribed trace

**Proved here, rung none.** For Catalan's constant $G=L(2,\chi_{-4})$
and every rational $r$, two families of integer vectors give
exponentially small products $p-(G^2-rG)q$ at all sufficiently
large indices.

**Statement.** For Litsey's design $(n,b,q_{\rm col},g,h)=(58,9,3,5,3)N$,
take $m=\lfloor N/64\rfloor$ vectors in each of the saturated
row and kernel lattices of the rational split matrix $[B\ A]$.
Their respective slope and first projections are independent.
One system of pairings vanishes on the entire $m$ by $m$ rectangle.
The products have absolute value at most $e^{-N/8}$. A quadratic
equation with trace $r$ and rational norm $s$ would force a second
system to vanish on the rectangle. Together the two systems have
rank $2m$ on each full opposite space, simultaneously for all
complex $s$. See [the theorem and rates](proof.md).

**Decision changed.** The [kernel and shift manuscripts](scope.md)
left an analytic hypothesis on prescribed columns. We prove the
[determinant bound](analytic.md) directly here for arbitrary
borders using [a volume inequality](energy.md) and a
[trial field](surface.md). The [joint primitive cost](arithmetic.md)
then gives both weighted volumes below $e^{-31.3N^2}$. The
[corank estimate](rank.md) and [selection lemma](algebra.md)
give the second independent test. Researchers can now study
nonvanishing in either short space.

**Limit.** Full rank on the ambient space allows every short pair
to give $p=q=0$. Even if $q\ne0$, strict nonvanishing remains open.
No degree is excluded.

**Checks.** In this directory, Python 3.10+ with standard library.

```sh
python3 -B replay.py | diff -u output.txt -
python3 -B matrix_check.py | diff -u matrix_output.txt -
```

These check rational trial data, selected rates, small complementary
minors, both rank tests and 17 modular determinant identities.
See [scope and review status](scope.md) and [claims](knowledge.json).
Request incorporation for both estimates and the product theorem,
subject to review.
