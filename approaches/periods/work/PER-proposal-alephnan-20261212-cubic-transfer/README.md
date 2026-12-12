# Fricke moments for rational Catalan slopes

**Proved here, rung none.** For every rational $r$, a recurrence
over $\mathbb Q(\sqrt2)$ gives integer forms in
$1,G+r\pi^2/16$ with nonzero leading coefficient and exponentially
small upper bounds at all sufficiently large multiples of 132,
where $G=L(2,\chi_{-4})$.

The Landen involution gives two positive moment densities and
a congruence modulo $p^2$ at every odd prime, including
nonunit offsets. The adjacent rank-three volume with exact
direction fails its rate test at every rational slope.
Allowing a small rational error in the direction produces a
rank-four lattice with positive margin even before filtering.
After filtering, the primitive height exponent is at most
$3.58042$ and the absolute value is at most
$\exp(-0.13834n)$ for large $n$. Both real errors before
projection also decay. See the [rates and theorem](proof.md).

[#142, equations (3)–(6)](../PER-proposal-alephnan-20261212-filtered-cubic/proof.md)
at `fd059ce44a659a3534cee72f44313c5d7bedd99c` treats exact
matching for the cubic pair over $\mathbb Q(\sqrt3)$.
[Scope and sources](scope.md) give the related arithmetic
and review status. All project arguments used here are
derived in the [moment proof](moments.md), [prime calculation](primes.md)
and [lattice proof](lattice.md).

**Decision and limit.** Test strict nonvanishing with the
[sign, rank or arithmetic criteria](lattice.md#nonvanishing-tests).
The sign test succeeds on the [finite controls](output.txt).
The leading coefficient argument excludes a zero polynomial.
It leaves open whether the projected value can be kept nonzero
at unbounded indices. No irrationality measure or independence
claim follows.

**Author checks.** Run `python3 -B replay.py` in this directory
and compare with [output](output.txt). The script also checks
the [primitive witnesses and rational intervals](witnesses.json).
These are standard-library computations, with no formal proof
or independent review claimed.

Rafael Guevara assigned the research. OpenAI Codex prepared
the package. Request scoped incorporation of
[PER-20261212.fricke-lattice](knowledge.json) for the M2
nonvanishing investigation. Review and admission remain
separate decisions.
