# DET-20261212.deformed-measure · A disk estimate for Catalan’s constant

The following M1 bound for Catalan’s constant $G=L(2,\chi_{-4})$ is **proved here** in an [author manuscript](proof.md) awaiting independent review.
$$
                    \mu(G)\le 88211203357/393168384 <224.36.
$$
For every real exponent above that fraction and all sufficiently large positive denominators, every rational approximation with that denominator has error greater than the denominator raised to the negative exponent. The threshold is ineffective. Transcendence, exclusion of degree two and linear independence of $1,\pi^2,G$ remain open here.

**What changes.** [DET-20261212.split-measure-conditional, §1][split] needs a common arc and growing endpoint blocks to reach $224.69$ at its ratios. This manuscript changes the ratios. A holomorphic shear at one mark puts the entire disk directly in the Taylor determinant. A single trial gives log decay $7481.5015$ per $N^2$, against a clearing cost at most $7420.06894$ to leading order. The positive gap applies to every allowed minor. One can now test the M1 bound without resolving the analytic hypotheses of #143.

**Challenge.** Review the [energy proof](energy.md), especially (E11a)–(E14) and (E16), under changes of frame where weights tie. Check the [shear and borders](analytic.md) against the [trial](surface.md) and the [allowed deletions](rank.md). The [arithmetic](arithmetic.md) must cover exactly those minors. Multiple direct [controls](controls.md) agreed. They do not verify the asymptotic argument.

**Replay.** Run with assertions enabled in this directory, Python 3.10+ standard library. The first command checks the rational inequalities. The others test finite cases.

```sh
python3 -B replay.py | diff -u output.txt -
python3 -B checks.py | diff -u digits.txt -
python3 -B residual.py | diff -u residual.txt -
python3 -B matrix_check.py | diff -u matrix.txt -
python3 -B primitive.py | diff -u primitive.txt -
```

See [scope and provenance](scope.md) for the assignment, authorship, pinned sources and review status. Request scoped incorporation of the [claims](knowledge.json) after review. No existing claim is superseded.

[split]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-joint/proof.md
