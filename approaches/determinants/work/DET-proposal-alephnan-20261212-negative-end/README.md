# DET-20261212.negative-measure · Poles at the negative endpoint

The M1 bound $\mu(G)\le45780833209/349385248<131.033$ for Catalan’s constant $G=L(2,\chi_{-4})$ is **proved here** in an [author manuscript](proof.md) awaiting independent review. For every real exponent strictly above this fraction and every sufficiently large positive denominator, every integer numerator gives an error greater than the denominator raised to the negative exponent. The threshold is ineffective. This leaves degree two and transcendence open.

**Change.** [DET-20261212.deformed-measure in #182, §1][prior] uses polynomial rows and gives an author bound below $224.36$. Allowing a prescribed principal part at $-1$ makes room for more zeros at $1$. For each $N$ divisible by $128$, the new log decay per $N^2$ is at least $7349.59824$ to leading order, with a clearing cost at most $7240.41535$ in the same units. This passes the disk criterion. Review can now focus on the negative endpoint without assuming the conditional estimates of #143.

**Challenge.** Check the [Wronskian](rank.md) after the new pole, the [moment reductions](digits.md) and the [filtered corank](corank.md) used for [clearing](arithmetic.md). The [elimination](analytic.md) requires both determinant powers of two and the [energy bound](energy.md) has a nonzero scalar contribution. The [trial](surface.md) and [modular comparisons](controls.md) account for these changes. Agreement at the displayed sizes cannot justify the asymptotic estimates.

**Replay.** Use Python 3.10+ with assertions and the standard library in this directory. The first command verifies the rate inequalities.

~~~sh
python3 -B replay.py | diff -u output.txt -
python3 -B checks.py | diff -u digits.txt -
python3 -B residual.py | diff -u residual.txt -
python3 -B matrix_check.py | diff -u matrix.txt -
python3 -B finite.py | diff -u finite.txt -
~~~

[Scope and provenance](scope.md) records authorship, revisions and limitations. Request scoped incorporation of the [claims](knowledge.json) following review. No existing claim is superseded.

[prior]: https://github.com/alephnan/CatalanTranscendence/blob/51ea4920733476746eb6a6169dfea8c5080ccb3f/approaches/determinants/work/DET-proposal-alephnan-20261212-deformed-energy/proof.md
