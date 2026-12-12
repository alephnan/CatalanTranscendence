# Filtered cubic forms at all rational Catalan slopes

**Proved here, rung none.** For every fixed rational $r$ and Catalan's constant $G=L(2,\chi_{-4})$, a filtered cubic recurrence gives small formal integer linear forms at $\theta_r=G/2+r\pi^2/32$ with a positive upper-bound margin. **Nonvanishing for arbitrary slopes remains open.**

[Rate check and theorem](proof.md) · [Moment and sign argument](moments.md) · [Arithmetic and rank](lattice.md) · [Cubic input](inputs.md) · [Dyadic test](dyadic.md)

The two signed errors in the [cubic recurrence of #136](https://github.com/alephnan/CatalanTranscendence/pull/136) are moments on $[5-3\sqrt3,0]$. The densities have opposite strict signs. The ratio of their magnitudes is strictly monotone, giving a [sign test for nonvanishing](moments.md#two-consequences-for-nonvanishing) involving only endpoint inequalities. Apply
$$
              \big(z^{70}(1+5z)^8(1+6z)^2\big)^m
$$
and its translate by one power of $z$ to the recurrence. This changes the [four-slope volume test of #140](https://github.com/alephnan/CatalanTranscendence/pull/140) to a positive test at **all** rational slopes, with no exceptional prime class needed.

For every sufficiently large $n=80m$ the resulting rank-three input lattice supplies a nonzero polynomial $tX-k$ with integers $t\ne0,k$ satisfying
$$
  |t|+|k|\le e^{4.266n},\qquad |t\theta_r-k|\le e^{-0.055n}.
$$
Both signed errors before averaging obey the same upper bound. Ruling out $t=0$ uses the dyadic gain and the primes dividing an index in $(70m,80m+1]$.

If $\theta_r$ were rational, all sufficiently short inputs would lie in a fixed rational plane after mapping to output coordinates. To prove irrationality, it would suffice to exhibit three independent short inputs at unbounded indices, or a short input whose $t$ has sufficiently small dyadic valuation. The [lower-bound test (13)](lattice.md#a-lower-bound-test-using-one-minimum) instead uses the first lattice minimum. None of the tests has been established at unbounded indices.

**Author checks.** From this directory run

~~~sh
python3 -B replay.py --check | diff -u output.txt -
~~~

[Replay](replay.py) · [Output](output.txt) · [Rational witnesses](witnesses.json) · [Scope](scope.md) · [Claim record](knowledge.json)

Rafael Guevara directed the research. OpenAI Codex supplied the argument and self-checks. Scoped incorporation is requested for the proved results after review.
