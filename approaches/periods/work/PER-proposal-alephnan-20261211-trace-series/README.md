# PER-proposal-alephnan-20261211-trace-series · Joint denominators for powers of Catalan’s constant

**Proved here, rung none.** Rational Taylor series with values
$G^j=L(2,\chi_{-4})^j$ at $1$, for every $j\ge0$ simultaneously, can
have arbitrarily small joint exponential denominator rate on a fixed
open neighborhood of $|x-1|\le1$ by analytic continuation.

**Construction.** For each odd $K\ge3$, [the trace theorem](proof.md)
builds $B_K(1)=G$ with rational positive-order jets at $1$ and every
source coefficient through $N$ cleared by
$\operatorname{lcm}(1,\ldots,\lfloor N/K\rfloor)^2$. For
$U_j=\prod_{i=1}^j B_{K(2i-1)}$, the log of the joint least denominator
of every $U_j$ through degree $N$, divided by $N$, tends to
$\pi^2/(3K)$. The uniform complex bound is $C^{Kj^2}$.
[Joint proof and slower delay choices](joint.md)

**Decision.** The [earlier theorem](../PER-proposal-alephnan-20261123-square-lcm-rates/denominators.md)
at `a59b9c57f13ff8989510f88c367e0181a1ec88d5`
gives infimum $4$ for its radial square family. In its variable our
continued square $Z_K^2$ has rate $6/K$. Inverse pairs of algebraic
units preserve the value and cancel prime denominators. Researchers
can now budget source denominators independently of the number of
powers. The stronger CDT clearing still fails for the square. Next,
obtain a nonzero polynomial evaluation at $G$ with enough decay to
pay for its height. No degree is excluded. [Inputs and limits](proof.md#7-inputs-and-scope)

**Finite certificate.** Python 3.14.7 reproduced [the output](certificate.txt)
for $K=3,5,7,9$, powers one through three and shifted squares through
degree 300. The 873,502 prime-prefix comparisons use the exclusions in
[the replay](replay.py). All primes enter the divisibility checks.
Exceptions at 17 and 37 test the need for the large-prime qualification.
From this directory run

~~~sh
python3 -B replay.py | diff -u certificate.txt -
~~~

**Handoff.** Rafael Guevara assigned the [research and scope](scope.md).
OpenAI Codex (GPT-6, effort not exposed) derived the construction and
ran the author checks. Another same-family worker challenged the
single-series proof. Both checks are advisory. No formal build or
priority claim. Request scoped incorporation of the two
[claims](knowledge.json).
