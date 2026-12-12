# The cost of one real outer pole for Catalan slopes

**Obstructed, rung none.** For $G=L(2,\chi_{-4})$ a real
simple pole gives small nonzero forms at every fixed rational
slope $G-\kappa\pi^2$, but eliminating the other constants
exceeds the available budget in this Jacobi family.

For $d=7N$ let $P_N$ be the $5N$-th derivative of
$(y(1-y))^{6N}$ divided by $(5N)!$. The
[two integrals](proof.md) use $M=P_N T$ for integral
polynomials $T$ of degree at most twelve. If the maximum
coefficient is at most $e^{d/4}$ and $T(2)\ne0$, the
combination is nonzero and has absolute value below
$e^{-.011d}$ after common clearing, at every sufficiently
large index for the fixed slope.

**Where it stops.** Five additional constants occur at
nonzero slope. The first equation in [the elimination
test (3)](proof.md) alone forces
$$
        \log|T(2)|\ge(29/105-o(1))d
$$
when $T(2)\ne0$. This exceeds both the coefficient budget
and the pole decay after common clearing. The
[prime calculation](arithmetic.md) starts modulo $p^2$
where the Jacobi polynomial itself vanishes modulo $p$.
The [extension](growth.md) still excludes all sufficiently
large indices when the degree cap $J_N$ satisfies
$\limsup J_N/d\le1/5000$. At a fixed rational slope every
short solution gives the formally zero projected row.

**Decision.** The [arctangent shifts, #155, (22)][six] at
d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1 require a Gaussian
direction before projecting to the slope. Here the single
evaluation at $2$ handles that direction. Changing the slope
or taking sparse indices cannot solve the elimination test.
A different Jacobi shape must budget the prime loss again.

[Formal ranks](rank.md) · [Scope and credit](scope.md) ·
[Claim](knowledge.json) · [Checks](checks.md) · [Output](output.txt)

**Author replay.** Python 3.10+, standard library, in this
directory.

~~~sh
python3 -B replay.py | diff -u output.txt -
~~~

Rafael Guevara directed the research. OpenAI Codex performed
the derivation and self-checks. Scoped incorporation of the
theorem is requested after review.

[six]: https://github.com/alephnan/CatalanTranscendence/blob/d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1/approaches/periods/work/PER-proposal-alephnan-20261212-multilift/rank.md
