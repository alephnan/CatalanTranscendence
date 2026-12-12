# DET-20261212.twelfths · Two groups of columns

For $G=L(2,\chi_{-4})$, the irrationality exponent bound $\mu(G\pm\pi^2/12)\le3691050/5293<698$ is **proved here** for both signs (rung **none**, target M2).

For each sign, each $\mu$ above that fraction, all integers $p$ and all sufficiently large positive integers $q$, we have $|G\pm\pi^2/12-p/q|>q^{-\mu}$. The [quarter-progression manuscript, §1](https://github.com/alephnan/CatalanTranscendence/blob/642e75800e66d5113d6feaed6f725a02ac68cafb/approaches/determinants/work/DET-proposal-alephnan-20261211-quarter-shift/proof.md) covers eight other shifts. These are individual slopes toward M2. Linear independence of $1,\pi^2,G$, exclusion of degree two and transcendence remain open.

[The proof](proof.md) adds a contact column for each moment column. The contact removes the unwanted constant and produces [extra divisibility](digits.md) at primes in one class modulo four. We estimate a five-component determinant by [Dirichlet energy](energy.md). The [finite certificate](output.txt) rounds the trial energy up to $-2.19377176$, leaving at least $0.00000076$ of slack for the claimed decay $D=2.193771$. The [clearing bound](arithmetic.md) $\Lambda=2.188478$ leaves $\eta=D-\Lambda=0.005293$ per $n^2$, about $0.241\%$ of $D$. On the separating curve the spread $4.473344$ leaves $0.000656$ below the disk parameter $4.474$ per $n$ before smoothing.

**Review priorities**

1. The next referee pass is confined to [energy.md](energy.md). Check the disk comparison (E11a), the integrated trace (E11b), the half-trace and core constants (E13a)–(E13b), and the uniform overlap error (E16) through the sum in (E15).
2. Other review obligations include the [trial smoothing](surface.md), the general-$N$ [prime congruences](digits.md) and their [dimension count](arithmetic.md). The [rank](rank.md) and [border](matrix.md) arguments specify the permitted minors.
3. For other rational shifts the prime identity (11a) can fail in both classes. A general slope requires a new gain or a different argument.

**Replay** here with Python 3.10+ and assertions enabled.

~~~sh
python3 -B replay.py | diff -u output.txt -
python3 -B arithmetic_checks.py
python3 -B chart_checks.py
python3 -B finite.py | diff -u finite.txt -
~~~

[Scope, credit, checks and exact finite records](scope.md) · [Claims](knowledge.json)

Rafael Guevara assigned this research. Codex (GPT-6, effort not exposed) developed it with same-family assistance. All previous proposals are unreviewed inputs for comparison only. The [review of the original head](https://github.com/alephnan/CatalanTranscendence/pull/144#issuecomment-7643560975) requested changes to the energy proof. Independent review of the revised [energy estimates](energy.md) and Rafael’s admission decision are pending.
