# Periodic Hilbert determinants for rational Catalan slopes

**Obstructed, rung none.** For every rational $b$ a family of
primitive integer polynomials at $G+b\pi^2$ has growing absolute
values, where $G=L(2,\chi_{-4})$. The target was M2.

**Proved here.** In the two factors of a matrix product,
weight successive odd reciprocals alternately by $1,\sqrt q$.
For each fixed rational $q\ge-1$ other than $1$, [Theorem 1](proof.md)
gives a monic rational pencil determinant of degree $n$.
Its specialized value is positive and has log decay rate
$\log3$ per $n^2$. This holds with any nonnegative $o(n)$
shift and increasing nonnegative principal indices
$r_j\equiv j\bmod2$ ending at $n-1+o(n)$.
Equation (1) gives all rational slopes, using shift $0$ or $1$.

The [primitive log cost](arithmetic.md) is at least $5/4$ on
that scale, except at $b=\pm1/8$ where it is at least $81/70$.
The [real estimate](energy.md) uses a constant potential for
$2\log|s-t|-\log(1-st)$. The Laplace expansion in §2 of
the main proof handles imaginary odd weights. At $q=0$ the
two parity blocks use the same variable and their local costs add.

**Decision.** [DET-20261212.trigamma-minors](../../../determinants/work/DET-proposal-alephnan-20261212-trigamma/proof.md),
§1 at `71afe5f6e59bfc298159a2cc0facf61cd9622521`, includes
the even block at $q=-1$. The present obstruction includes
the cross entries. Stop testing individual primitive values in
this class. A different choice of row and column spaces would
need both a new nonvanishing estimate and lower clearing cost.
No algebraic degree is excluded.

**Evidence.** The comparisons are unreviewed and independent
of the proof. The external asymptotic input is the fixed-modulus
prime number theorem cited in the arithmetic note. From here with
Python 3.14.7, standard library, run

```sh
python3 -B replay.py | diff -u output.txt -
python3 -B replay.py --records
```

The [author checks](output.txt) include all twelve reduced
blocks used in (A5) and 21 full polynomial controls. The second
command emits their exact polynomial and interval records.
Rafael Guevara assigned the research. OpenAI Codex (GPT-6,
effort not exposed) wrote and self-checked this
[scope](scope.md). Scoped incorporation of the
[claims](knowledge.json) is requested. Independent review remains open.
