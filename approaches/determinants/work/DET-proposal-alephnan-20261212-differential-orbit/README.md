# DET-20261212.short-orbits · Differential operators on two Catalan lattices

**Proved here, rung none.** For Catalan's constant $G=L(2,\chi_{-4})$ and every fixed rational $r$, two short integer pairs generate growing differential orbits supplying products $p-(G^2-rG)q$ of absolute value at most $e^{-N/8}$.

**Statement.** Use Litsey's design $(58,9,3,5,3)N$ at every sufficiently large prime $N$ in a set of natural density at least $53^{-3}$ among primes. For $d=\lfloor\sqrt{N/50}\rfloor$, the column pair generates $\nu_{2d}\sim N/50$ vectors and the row pair $\nu_d\sim N/200$ by operators of orders at most $d$. Three tests per vector are jointly independent on the full opposite space. The trace equation vanishes on the entire rectangle through weight $d$ on each side. See [the theorem and normalized rates](proof.md).

**Change from previous work.** [The shift and dual manuscripts](scope.md) consider shifts of multiple vectors or independently selected short sets. Here the [weighted derivative](operators.md) and its transpose preserve the two spaces after a sublinear number of extra constraints. A [rank estimate](rank.md) over fields of degree at most 52 handles unbounded operator heights and powers up to 52 in the graph matrix. [Arbitrary deleted rows](analytic.md) allow the [primitive volume](arithmetic.md) argument to cover the extra row constraints. The package includes the [prime reduction](prime.md), [energy estimate](energy.md) and [rational trial](surface.md).

**Limit.** The products can all vanish. Even the two coefficients of each expression can both be zero. For a candidate rational norm $\sigma$, force $p+\sigma q\ne0$ at unbounded indices to rule out $G^2-rG+\sigma=0$. Independence on the ambient space leaves that test open.

**Reproduce.** Run here with Python 3.10+ and the standard library.

```sh
python3 -B replay.py | diff -u output.txt -
python3 -B operator_check.py | diff -u operator_output.txt -
python3 -B matrix_check.py | diff -u matrix_output.txt -
python3 -B surface.py
```

See [scope and checks](scope.md) and [claim records](knowledge.json). Request scoped incorporation of the rank estimate, the volume extension and the orbit theorem with their finite controls, subject to review.
