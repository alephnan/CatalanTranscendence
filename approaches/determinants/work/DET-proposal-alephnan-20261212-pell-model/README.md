# A quadratic model for the short-pair estimates

**Obstructed, rung none.** For the M3 question on Catalan's
constant $G=L(2,\chi_{-4})$, the determinant, rank and
short-pair properties listed in [the theorem](proof.md) cannot
by themselves exclude a real quadratic irrational.

For every such $\alpha$ we construct rational $58N$ by $58N$
pencils retaining all $5N$ pure second rows of the Catalan
design. The first log decay margin exceeds $123N^2$ eventually,
after independent column choices at the two comparison weights
and primitive scaling. We prove a uniform [corank bound](corank.md)
of two, a prime-index [rank theorem](rank.md) through graph
power 52, and the indicated short shifts, rectangles and
differential orbits. Yet at the trace of $\alpha$ every short
pairing with zero trace expression gives a zero product.

The closest predecessor is the [differential orbit proposal][prior]
at `22c3d8c37a54bdc0ba46837869da7f03f77eb38f`, §§1–5,
unreviewed. It leaves strict nonvanishing open for the actual
Catalan entries. We match its listed estimates by different
upper rows and a different residual characteristic polynomial.
No estimate on $G$ is assumed. The [last section](proof.md#5-decision-and-a-separating-test)
identifies a distinction invariant under row operations.
In the actual slope kernel the reversed polynomials have at
least $5N-1$ sign changes. The model admits a strictly positive
one. Using this additional restriction together with the pure
moments is a possible next test.

Run in this directory with Python 3.10+ and its standard library.

```sh
python3 -B replay.py | diff -u output.txt -
python3 -B check.py | diff -u check_output.txt -
```

The [model and finite certificate](model.md) give the rate
controls and the irreducibility witness. The [scope record](scope.md)
specifies the comparison revisions, limits, assignment, base
and advisory checks. The [claim record](knowledge.json) requests
scoped incorporation. Independent review and Rafael's decision
remain open.

[prior]: https://github.com/alephnan/CatalanTranscendence/blob/22c3d8c37a54bdc0ba46837869da7f03f77eb38f/approaches/determinants/work/DET-proposal-alephnan-20261212-differential-orbit/proof.md
