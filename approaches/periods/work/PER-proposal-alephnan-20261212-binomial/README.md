# Two intervals for every rational Catalan slope

**Proved here, rung none.** Every $G+b\pi^2$ with
$G=L(2,\chi_{-4})$ and $b\in\mathbb Q$ has a positive moment
representation on the same two intervals, with a rational affine
formula and nonzero Hankel determinant at every size.

For $G$ alone use the displayed function on $\pi/4<t<\pi/2$,
its negative on $3\pi/4<t<\pi$, and zero elsewhere.
$$
             \frac{3\log(2\sin^2t)-\log(2\cos^2t)}{8}.
$$
Its mass is $G$. Every other cosine moment is rational.
In $2+2\cos t$ the coefficient of the target in moment $n$
is $\binom{2n}{n}$ and the support ends at $2+\sqrt2$.
[Two piecewise linear corrections](moments.md) and a rational
adjustment give arbitrary slopes. The [classification](companions.md)
allows even real slopes and knots under a fixed-prime denominator
condition. The minimum prefix log-rate in this class is $5/3$ at
$b=\pm1/8$ and $7/4$ elsewhere.

**Obstructed.** The [real determinant](energy.md) decays as
$\exp((-D_E+o(1))n^2)$ with $0.158<D_E<0.304$. But a
[local spectrum bound](spectrum.md) forces a log-cost of at least
$(19/12-o(1))n^2$ after all coefficient content is removed.
This stops the consecutive Hankel test for the entire specified
class. The obstruction survives removing any quarter of the cosine
indices from both rows and columns. Neither exceptional slope is proved irrational.

**Decision.** [#139](https://github.com/alephnan/CatalanTranscendence/pull/139)
improves denominators in a different square-root coordinate.
Here one can start from an explicit positive measure with the
nonvanishing question settled, and test a change of row spaces
against the actual prime-square residues. The full primitive
exponent and any successful mixed determinant remain open.

[Rate check and theorems](proof.md) · [Scope and comparisons](scope.md) ·
[Claim record](knowledge.json) · [Author checks](output.txt)

From here run `python3 -B replay.py | diff -u output.txt -`.
Use `python3 -B replay.py --records` for the exact polynomials
and rational intervals.

Rafael Guevara directed the research. OpenAI Codex (GPT-6, effort
not exposed) wrote and checked the package. Scoped incorporation
of the three claims is requested. No independent review is asserted.
