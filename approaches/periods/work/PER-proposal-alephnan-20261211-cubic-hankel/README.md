# Prime-square congruences for the cubic Catalan recurrence

**Proved here, rung none.** The cubic recurrence for $G/2\pm\sqrt3\pi^2/32$, where $G=L(2,\chi_{-4})$ is Catalan's constant, satisfies signed congruences modulo every prime square $p^2$ with $p>3$. These give an exact lattice volume and small formal integer forms at four rational slopes. **Nonvanishing remains open.**

[Rate check and theorems](proof.md) · [Congruences](compression.md) · [Lattice calculation](lattice.md) · [Local and real estimates](inputs.md) · [Dyadic test](dyadic.md)

Select coefficients in $\mathbb Z[\sqrt3]$ for two adjacent rows. Impose the desired direction and integral rational components. For $\theta_r=G/2+r\pi^2/32$, the resulting lattice has rank three. Its volume supplies, at every sufficiently large index $n$, a nonzero polynomial $t X-k$ with integers $t,k$, $t\ne0$ and
$$
             |t\theta_r-k|\le \exp((-\delta+o(1))n).
$$
Both signed errors before projection have this upper bound too. The exponents are $\delta=0.1238107\ldots$ for $r=\pm3/2$ and $\delta=0.0126996\ldots$ for $r=\pm95/64$. The second pair requires both prime powers in the cancellation.

[The one-row obstruction of #136](https://github.com/alephnan/CatalanTranscendence/pull/136) leaves room for changing the input rows. This calculation settles the two-row volume. It gives no proof that $t\theta_r-k\ne0$ on unbounded indices. Under a rationality assumption the vectors with zero value form a rank-two lattice of a precisely computed covolume. A bound on the third successive minimum or a single short vector with a suitable dyadic valuation would suffice. Neither is established at unbounded indices.

**Author checks.** From this directory run

~~~sh
python3 -B replay.py --check | diff -u output.txt -
~~~

[Replay](replay.py) · [Finite controls](output.txt) · [Primitive witnesses](witnesses.json) · [Sources and scope](scope.md) · [Claim record](knowledge.json)

Rafael Guevara directed the work. OpenAI Codex supplied the argument and author checks. Scoped incorporation is requested for the two proved claims.
