# DET-20261212.six-charts · A real and dyadic linear estimate

**Proved here, rung none.** A single integer pair cannot approximate
Catalan's constant $G=L(2,\chi_{-4})$ and the dyadic value
$\eta=\tfrac12\sum_{k\ge0}4^k/(\binom{2k}k(2k+1)^2)$ at the
following joint rates.

For all sufficiently large $H=\max(|a|,|d|)$ with $a,d\in\mathbb Z$,
$$
          |aG-d|>H^{.075}\quad\text{or}\quad |a\eta-d|_2>H^{-2.055}.
$$
In particular the dyadic lower bound applies when $d$ is the nearest
integer to $aG$ and $a$ is large. The earlier [#183](https://github.com/alephnan/CatalanTranscendence/pull/183),
Theorem 1 at `d4f48413e27e746953b434c8f1578b62a8872f76`, gave
$H^{-1.442}$ and $H^{-3.387}$ respectively. The present proof is
self-contained with respect to the project.

**With divisibility.** At the ordinary threshold $H^{.10}$ and
dyadic threshold $H^{-2}$, simultaneous small errors force
$\gcd(|a|,D(27r)D(29r))<H^{.027}$, where $D(k)$ is the least common
multiple through $k$ and $r=\lfloor.01361\log H\rfloor$.
[Theorem 2](proof.md) also gives a dyadic threshold $H^{-1.155}$
under an explicit multiple condition.

**Decision.** [The two-place determinant test](proof.md) has
unrestricted log margin $.00042278$. [Euler transformations](forms.md)
preserve both rational coefficients, with a computable multiplier.
Taking the best of six bounds at each [odd prime](primes.md) leaves
a log cost below $50.99521$ and forces a divisor on the leading
coefficient. The proof includes [real bounds](real.md) and
[primitive controls](checks.md) at five sizes. Run

```sh
python -B replay.py | diff -u output.txt -
```

[Scope and sources](scope.md) record the assignment and prior art.
See [claim records](knowledge.json) for the requested incorporation
after independent review. [Hankel charts, Theorem 1](https://github.com/alephnan/CatalanTranscendence/blob/615cc4e9d7c56473e89144b7c5ce6edde64dc6f8/approaches/determinants/work/DET-proposal-alephnan-20261212-hankel-charts/proof.md)
proposes exponent $1.995$ for ordinary error at most one. Reaching
exponent $2$ throughout the larger range $|aG-d|\le H^{.075}$
remains open. A quadratic exclusion requires a further arithmetic input.
