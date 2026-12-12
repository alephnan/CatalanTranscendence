# DET-20261212.translated-flags · Two shifts on symmetric powers

**Obstructed, rung none.** For the four-component moment system
for Catalan's constant $G=L(2,\chi_{-4})$, the translated flags
specified [here](moments.md) cannot preserve both endpoint distances
and polynomial transversality up to vanishing relative errors as the
symmetric power grows.

**Why try it?** Under algebraicity of arbitrary fixed degree, a
grid made of conjugates can align almost all translated branches
at every embedding. [The earlier grid calculation][grid] tests two
Taylor germs. A new possibility is to put such a grid in the
four-component mixed moments, preserving the successful physical
flag distances. The two ends can choose unrelated bases and incur growing errors,
which takes the question beyond [exact symmetries][shear].

**Bound.** Local continuation gives two inclusions between polynomial
flags. In degree $m$, take $R_m=2\binom{m+4}5$. For any two distinct
shears, the sum of the two squared mismatches and the loss of opposition
in [index units (4)](proof.md), divided by $R_m$, has liminf at least
$8/18117$. For transverse bases the first two terms alone give at least
$4/6039$. Exact transverse alignment at one shift forces complete
reversal at every other shift. The main step is a
[truncated matrix identity](matrix.md) with successive local exponents
$1,3,\ldots,2h-1$.

**Limit.** The additive weight lists on the specified pieces are
fixed. The theorem rules out errors of lower order in this distance
comparison. A new analysis could allow positive distance changes,
evaluate a different energy or change the weights. No algebraic
degree is excluded.

**Reproduce.** Python 3.10+, standard library, in this directory.

~~~sh
(python3 -B replay.py && python3 -B flags.py) | diff -u output.txt -
~~~

The scripts check 38 truncated ranks, 15,250 integer bounds, four
finite controls, and 616 flag comparisons. See [scope](scope.md)
and [claims](knowledge.json). Request scoped incorporation after
review.

[grid]: https://github.com/alephnan/CatalanTranscendence/blob/1f7702b584bbb725de8c31105eb1d82eb1f4d341/approaches/periods/work/PER-proposal-alephnan-20261212-translate-grid/proof.md
[shear]: https://github.com/alephnan/CatalanTranscendence/blob/aed896787ca0e7009e19f0d5b129fc7172e46b26/approaches/determinants/work/DET-proposal-alephnan-20261212-shear/proof.md
