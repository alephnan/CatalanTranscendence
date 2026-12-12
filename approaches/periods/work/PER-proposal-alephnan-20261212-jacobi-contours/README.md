# Two paths cancel all logarithmic terms

**Obstructed, rung none.** For $G=L(2,\chi_{-4})$, primitive
integer forms in $1,G,\pi^2$ from the two paths below grow
exponentially at almost all indices, even after any fixed
finite combination of shifts with polynomial weights that
retains a target coefficient.

**What cancels.** For a Gaussian polynomial $M$,
$$
 \sum_{s=i,-i}\int_1^s M(y)\frac{\log y-\log s}{y-i}dy
             =M(i)(\pi^2/8+2iG)+\mathcal R(M),
             \qquad \mathcal R(M)\in\mathbb Q(i).
$$
[The identity and rate check](proof.md) give all rational slopes
by real projection. The [six-shift Jacobi proposal][multi] at
d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1 has two extra slots
for $\pi$ and $\log2$. The second path here removes both at
once.

**What survives.** Put $P_n=((y-1)^n(y^2+1)^n)^{(n)}/n!$.
For $M_n=\sum_{j=0}^J A_j(n,y)P_{n+j}$ with fixed Gaussian
integer polynomials and $M_n(i)$ eventually nonzero, two
effects persist after taking the real part.

* [A saddle](integral.md) gives raw exponential base
  $1.0525268\ldots$ away from $O(X/\log X)$ indices through
  $X$. The proof recovers the target coefficient by a residue
  after analytic continuation.
* [Prime squares](primes.md) give primitive multiplier at least
  $\exp((2-\tfrac32\log2-\epsilon)n)$ for each $\epsilon>0$
  outside $O_\epsilon(X^{3/4})$ indices, improved to
  $O_\epsilon(X^{2/3})$ for fixed directions.

**Decision.** Stop this fixed family on positive-density sets.
A successful sparse subsequence would still need to overcome
the primitive growth. The results do not decide irrationality
for an additional slope or settle M2.

**Checks.** In this directory with Python 3.10+ run

~~~sh
(python3 -B replay.py && python3 -B shifted.py) | diff -u output.txt -
~~~

See [scope and credit](scope.md), [exact records](witnesses.json)
and [claims](knowledge.json). Request incorporation of the
scoped obstruction after review.

[multi]: https://github.com/alephnan/CatalanTranscendence/blob/d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1/approaches/periods/work/PER-proposal-alephnan-20261212-multilift/proof.md
