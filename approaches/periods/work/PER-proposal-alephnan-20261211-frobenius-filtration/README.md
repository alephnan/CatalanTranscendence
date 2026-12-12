# A Frobenius filtration for the Catalan Legendre determinant

**Proved here.** For the Legendre solution specialized at $G/2$ for Catalan's constant $G$, and uniformly in its formal initial value, we reduce the denominator bound on a common Taylor determinant at every fixed power cutoff. No rung changes.

Let $Y$ be the twisted solution of [equation (1)](proof.md). Take the columns $z^jY^a(Y')^b$ with $a+b\le k$, $j<N$, for fixed $k$. The separate costs of the Taylor rows miss a relation modulo each large prime. Filtering by powers of this relation saves a positive explicit multiple of $N^2$ in the logarithm of the common denominator. A Wronskian correction delays a simple pole to index $3p$. At cutoff one, splitting the scaled columns by residues gives a further saving.

| Cutoff | Number of monomials | Separate cost | New cost | Quadratic upper bound on $mL-I$ |
|---:|---:|---:|---:|---:|
|1|3|5.3333|4.6200|4.1589|
|2|6|16.1667|15.0556|13.5231|
|3|10|33.1667|31.6500|28.5710|

The rank test needs $mL-I$ strictly above the cost. The last column allows an exact dyadic match. It also bounds every hypothetical degree above two. [Local determinants](boundary.md) show that every cutoff still misses the threshold in this coordinate. The denominator bounds may admit further improvement. Neither quadraticity nor any other algebraic degree is excluded.

- [Rate check and Theorem 1](proof.md) give the uniform bound for the determinant polynomial.
- [Lifting and residue counts](residue.md) treat cutoffs one and two.
- [Order bound and Theorem 2](rank.md) pass to the actual selected rows at any algebraic initial value.
- [Scope and checks](scope.md), [claim record](knowledge.json), [frozen replay](output.txt) and [polynomial witnesses](witnesses.json) specify evidence and limits.

From this directory, using Python 3.10+ and the standard library, run

```sh
python -B replay.py --check
```

Rafael Guevara directed the investigation. Incorporation is requested for the common denominator estimate and its stated rank comparison.
