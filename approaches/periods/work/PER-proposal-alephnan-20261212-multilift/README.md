# Six arctangent integrals and the two Catalan coefficients

**Proved here, rung none.** Six explicit integer linear forms
in $G=L(2,\chi_{-4}),\pi^2,\pi,\log2,1$ have formal rank five,
and all their absolute values fall below $e^{-.117d}$ for all
sufficiently large $d=12N$.

Use a common Jacobi polynomial obtained by differentiating
$(y(1-y))^{11N}$ exactly $10N$ times and dividing by $(10N)!$.
Integrate it against the six shifts by $y^j$, $0\le j\le5$, of
$$
                   \frac{\pi+4\arctan y}{1+y^2}
$$
on $[0,1]$. A common normalization gives coefficient height below
$e^{2.912d}$. The first two shifts already separate the $G$ and
$\pi^2$ columns. A Wronskian detects the remaining rank and gives
a lower bound for the size of an exact relation.

**Decision for M2.** [The cubic forms of #142][prior] at
fd059ce44a659a3534cee72f44313c5d7bedd99c, rate check and theorem,
target one rational slope at a time. The arctangent forms retain
both coefficients together, with two additional logarithms.
For fixed rational $\kappa$, any nonzero integer combination
with maximum multiplier at most $e^{.117d}$ that eliminates both
logarithms and leaves the ratio for $G-\kappa\pi^2$ necessarily
retains a nonzero $G$ coefficient for all sufficiently large $N$.
At each such index the possible combinations span at most one
rational line. The [direction test (22)](rank.md) is a first
filter. It remains open to produce such combinations at unbounded
indices with a nonzero real value. No new slope is proved
irrational.

For [a linear number of shifts](shifts.md), up to $d/100$,
the same conclusion holds with $.102$ in place of $.117$
after removing a specified space of exact relations. This
identifies which short combinations can be discarded immediately.

[Theorem and three sizes](proof.md) · [Rank and projection](rank.md) ·
[Comparisons](scope.md) · [Claim record](knowledge.json)

**Author checks.** Python 3.10+, standard library, in this directory.

~~~sh
python3 -B replay.py | diff -u output.txt -
~~~

[Replay](replay.py) · [Output](output.txt) · [Interval details](checks.md)

Rafael Guevara directed the research. OpenAI Codex developed the
argument and performed the self-checks. Scoped incorporation of the
three theorems is requested after review.

[prior]: https://github.com/alephnan/CatalanTranscendence/blob/fd059ce44a659a3534cee72f44313c5d7bedd99c/approaches/periods/work/PER-proposal-alephnan-20261212-filtered-cubic/proof.md
