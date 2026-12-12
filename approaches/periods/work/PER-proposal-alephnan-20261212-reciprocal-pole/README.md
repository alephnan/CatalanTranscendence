# Signed Legendre forms with a common Catalan residue

**Proved here, rung none.** One integer combination of nineteen
consecutive Legendre polynomials gives a pair of forms in
$G=L(2,\chi_{-4})$, $\pi^2$, logarithms and $1$, with a common
positive residue and independently prescribed signs at log decay
rate $0.47243\ldots$.

The [main theorem](proof.md) constructs
$$
 g=qG/3+A\log(3/2)+B,\qquad
 h=-q\pi^2/6+D\cdot(\log2,\log3,\log5)+F
$$
with integral $q,A,B,D,F$. The coefficient of
$\sqrt3\log(2+\sqrt3)$ vanishes. At each sufficiently large $n$,
the same $q$ works uniformly for bounded targets for all six
scaled coordinates $A,D,g,h$. We have
$1-o(1)\le(\log q)/n\le1.817$.
The [arithmetic step](arithmetic.md) uses the prime divisors
forced by the vanishing coefficient to clear the two rational
slots simultaneously.

The [supplement](reduction.md) allows separate lower-degree
Legendre rows, preserving both signed real targets while
reducing every log coefficient below $e^{.8n}$. Each output
can then involve all three logarithms.
The [primitive refinement](primitive.md) permits any fixed
finite list of rational directions with subexponential
content in each.

**Remaining M2 step.** The combination $3g+6\kappa h$ has
the coefficient $q$ at $G-\kappa\pi^2$. The open task is exact
cancellation of its three logarithms at unbounded indices
while keeping a nonzero small real value. No new irrational
slope is deduced. [Scope](scope.md) compares the result with
ordinary inhomogeneous approximation and earlier proposals.

[Periods](periods.md) · [Self-checks](checks.md) ·
[Claim](knowledge.json)

Run with Python 3.10+ in this directory.

~~~sh
python3 -B replay.py | diff -u output.txt -
python3 -B compress.py | diff -u compressed.txt -
~~~

Rafael Guevara directed this research. OpenAI Codex developed
the argument and performed author checks. The additional
same-family reading was advisory. Scoped incorporation of the
Legendre construction is requested after review.
