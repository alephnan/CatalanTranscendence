# Odd primes in the signed Catalan determinant

**Proved here, rung none.** For the signed determinant at
Catalan's constant $G=L(2,\chi_{-4})$, the odd part of the
primitive multiplier has upper log rate $2.475040445\ldots$
per $n^2$ as $n$ runs through all positive multiples of four.
This saves $0.010259876\ldots$ over the estimate in
[#163](https://github.com/alephnan/CatalanTranscendence/pull/163).

The [rate and theorem](proof.md) include the explicit constant
and primitive controls. The [local formulas](local.md) reduce
the recurrence at each odd prime to two divided-difference
matrices on the quotient labels. The [rank argument](rank.md)
uses a scalar identity between these matrices to cancel
parts of the Schur complement. The [count](count.md) gives
the saving in each prime band. Exact asymptotic equality for
the multiplier remains open.

**Conditional.** Assuming the two real estimates (20) from
[#165](https://github.com/alephnan/CatalanTranscendence/pull/165),
the [simultaneous bound](application.md) excludes errors
at most $H^{-71}$ at $G$ and $H^{-125}$ at
[the dyadic value](dyadic.md) for all nonzero integer
polynomials of degree at most two and sufficiently large
height $H$. This replaces the earlier $107,188.2$ test with
a smaller pair of exponents. Both places are required.
Quadraticity of $G$ alone remains open.

[Scope](scope.md) · [Finite certificates](controls.md) ·
[Claim records](knowledge.json)

```sh
python3 -B replay.py
```
