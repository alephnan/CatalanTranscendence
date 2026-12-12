# DET-20261212.twelfths · Two groups of columns

**Proved here, rung none.** This manuscript gives irrationality exponents at most $3691050/5293<698$ for both $G-\pi^2/12$ and $G+\pi^2/12$, where $G=L(2,\chi_{-4})$, subject to independent review.

For each sign, each $\mu$ above that fraction, all integers $p$ and all sufficiently large positive integers $q$, we have $|G\pm\pi^2/12-p/q|>q^{-\mu}$. The [quarter-progression manuscript, §1](https://github.com/alephnan/CatalanTranscendence/blob/642e75800e66d5113d6feaed6f725a02ac68cafb/approaches/determinants/work/DET-proposal-alephnan-20261211-quarter-shift/proof.md) covers eight other shifts. These are individual slopes toward M2. Linear independence of $1,\pi^2,G$, exclusion of degree two and transcendence remain open.

[The proof](proof.md) adds a contact column for each moment column. The contact removes the unwanted constant and produces [extra divisibility](digits.md) at primes in one class modulo four. We estimate a five-component determinant by [Dirichlet energy](energy.md). The [trial system](surface.md) gives decay $2.193771$ against [coefficient clearing](arithmetic.md) at most $2.188478$ in units of $n^2$.

**Review priorities**

1. Check the exceptional proportional case and the allowed deletions in [the rank proof](rank.md), then the two prime digits and the exact match of the row spaces.
2. Challenge the integrated error in (E11)–(E15), smoothing in §5 of the trial proof, and the [border and disk arguments](matrix.md). Do the estimates hold uniformly for the minor selected at each rational input?
3. For other rational shifts the prime identity (11a) can fail in both classes. A general slope requires a new gain or a different argument.

**Replay** here with Python 3.10+ and assertions enabled.

~~~sh
python3 -B replay.py | diff -u output.txt -
python3 -B arithmetic_checks.py
python3 -B chart_checks.py
python3 -B finite.py | diff -u finite.txt -
~~~

[Scope, credit, checks and exact finite records](scope.md) · [Claims](knowledge.json)

Rafael Guevara assigned this research. Codex (GPT-6, effort not exposed) developed it with same-family assistance. All previous proposals are unreviewed inputs for comparison only. Request scoped incorporation of the theorem and supporting lemmas after independent review.
