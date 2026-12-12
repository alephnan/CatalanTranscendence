# A dyadic exponent below two for ordinary Catalan errors at most one

**Proved here, pending review.** A joint linear estimate for the
real Catalan constant $G=L(2,\chi_{-4})$ and the dyadic series
$\eta$ below gives exponent $1.995$ at ordinary error one, with
attained rung none.

$$
 \eta=\frac12\sum_{k\ge0}\frac{4^k}{\binom{2k}k(2k+1)^2}
       \in\mathbb Q_2 .
$$

For all $a,d\in\mathbb Z$ with $H=\max(|a|,|d|)$ sufficiently
large, if $|aG-d|\le H^{-\alpha}$ then
$|a\eta-d|_2>H^{-\beta}$ for either pair
$(\alpha,\beta)=(0,1.995),(0.052,1.977)$.
No divisibility hypothesis is required.
[Theorem 1 and the product test](proof.md) give positive margins
above $0.001662$ and $0.001357$ in the respective normalizations.

**Decision.** The unreviewed [#186, Theorems 1–2](scope.md)
reaches $2.055$ without arithmetic restrictions and tests a
common divisor at two. Here a growing [Hankel determinant](forms.md)
lets us exclude exponent two outright at ordinary error one.
Apply the second bound to large real convergents.
The argument uses an [odd-prime certificate](odd.md) with six
representations and a [real certificate](real.md) controlling
both determinant size and sign. It is self-contained with respect
to other project proofs.

**Challenge and limits.** The wrong-sign residues on the
negative side are controlled by interpolation on positive
weights. [The author checks](checks.md) include five primitive
polynomials at three sizes with both signs of parameter offset,
all six representations and the exact local pole tests.
The dyadic error in this theorem does not follow merely from a
quadratic equation for $G$. Finding an additional implication
of that kind remains open.

**Handoff.** See [scope and credit](scope.md), [record](knowledge.json)
and [replay](replay.py). Requested decision is scoped incorporation
of Theorem 1 and supporting certificates after review.
