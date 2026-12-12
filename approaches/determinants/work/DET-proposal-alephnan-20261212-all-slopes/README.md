# DET-20261212.all-slopes · Catalan’s constant and $\pi^2$

The M2 statement that $1,\pi^2,G$ are linearly independent over $\mathbb Q$ for Catalan’s constant $G=L(2,\chi_{-4})$ is **proved here** in an [author manuscript](proof.md) awaiting independent review.

For every fixed $c\in\mathbb Q\setminus\{0\}$ the determinant argument gives
$$
        \mu(G-c\pi^2)\le1221392000/2503713<487.833 .
$$
The denominator threshold can depend on $c$ and the exponent. For $c=0$ the independence argument uses [OpenAI’s released irrationality theorem][m0], source statement checked. This conclusion leaves the algebraic degree of $G$ open beyond degree one.

**Uniform version.** The [second argument](uniform.md) treats all integer triples $(a,b,c)$ together and includes its own zero-slope proof. For every $\omega>1218888287/2503713$, with $H=\max(|a|,|b|,|c|)$ sufficiently large depending only on $\omega$,
$$
          |a+b\pi^2+cG|>H^{-\omega}.
$$
It uses total degree in two variables and an interval of uniform bounds from the pointwise estimates.

**Change.** [DET-20261212.twelfths, §1][prior] needed an extra prime saving at $c=\pm1/12$. Allowing poles at $-1$ gives a positive leading gap for all nonzero rational slopes. The [shorter count](raw.md) already suffices for independence. A line common to several residue systems improves the numerical measure. The [Taylor determinant](matrix.md) has log decay above $2.17577333$ per $n^2$ after removal of the basis factors. [Clearing](arithmetic.md) costs below $2.16742762$. The proof at the center alone still has positive gap $0.00036344$ when omitting (S3a), the disk perturbation and the common line count.

**Challenge.** Check the [Wronskian](rank.md) at the pole, the [local reductions](digits.md), the intersection of the two filtered prime counts and the [energy inequality](energy.md). The [trial](surface.md) certifies ranks at every nonzero real parameter. [Small primitive margins](finite.md) are negative. The [direct comparisons](controls.md) test the formulas only.

**Replay.** Use Python 3.10+ with assertions and the standard library in this directory.

~~~sh
python3 -B replay.py | diff -u output.txt -
python3 -B digits_check.py | diff -u digits.txt -
python3 -B matrix_check.py | diff -u matrix.txt -
python3 -B finite.py | diff -u finite.txt -
python3 -B uniform_check.py | diff -u uniform.txt -
~~~

See [scope and provenance](scope.md) for authorship, pinned sources and review limits. Request scoped incorporation of the [claims](knowledge.json) after independent review.

[m0]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/NumberTheory/Catalan/Results/Conclusions.lean
[prior]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/proof.md
