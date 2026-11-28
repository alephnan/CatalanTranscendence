# What survives primitive normalization of the reflected Catalan pencil?

**DET-proposal-alephnan-20261128-reflected-resultants** determines the index-prime arithmetic of the complete Litsey pencil reflected about an arbitrary rational trace. This is the reflection $X\mapsto r-X$ that exchanges the two conjugates of a hypothetical quadratic Catalan constant $G=L(2,\chi_{-4})$. The calculation distinguishes divisibility of the auxiliary polynomial in $r$ from divisibility of the quadratic norm used in the transcendence problem. [Issue #9](https://github.com/alephnan/CatalanTranscendence/issues/9)

Let $P_p$ be the positive-leading primitive polynomial in Litsey's $(58,9,3,5,3)p$ design, $m=53p$ and $r=u/v$ a reduced rational trace, $v>0$. The statements below hold after finitely many prime indices have been removed.

| Evidence | Result |
| --- | --- |
| **Proved here from the listed inputs** | The compositum of the three fixed degree-53 splitting fields from PR #34 has Galois group $S_{53}^3$. The set where all three are irreducible modulo the index prime has exact natural density $1/148877$. |
| **Proved here from the listed inputs** | Put $e=v_p(v)$. For $e\ne2$ the integer $\operatorname{Res}(P_p(X),v^mP_p(r-X))$ has valuation $(2+\min(e,2))m^2$ at every sufficiently large index, uniformly over rational traces. The same formula holds simultaneously for **all** rational traces at a set of primes of exact density $0.0111089965382423\ldots$. This is the full set up to finitely many exceptions. |
| **Obstructed** | For every fixed trace the entire apparent gain of $p^{2m^2}$ is content in the new trace polynomial $\operatorname{Res}_Y(P_p(Y),P_p(X-Y))$. After that polynomial is made primitive, its value at every $p$-integral trace is a unit. This identifies the obstruction to transferring that divisor to the fixed quadratic norm. |
| **Proved here from the listed inputs** | On the simultaneous 53-cycle primes, for any fixed $k$ not divisible by 53, every sum of $k$ roots has exact residue degree 53 after scaling by $p^2$. At $k=53$ there is an actual $\mathbb Q_p$-valued sum of distinct roots. The proof also gives exact content for every fixed additive resultant and exact densities for uniform polynomial tests of a chosen degree. |
| **Finite certificate** | Three Frobenius witness primes suffice for $S_{53}^3$. At index 457 all 457 reflected residue tests are nonzero. At index 331 the scaled root 27 gives the rational reflected residue 54. The three fixed rational root traces lie strictly between 48 and 49. |
| **Open** | Under the exact quadratic hypothesis, one still needs an archimedean upper bound for $a^m|P_p(G)P_p(r-G)|$ relative to its own finite-place divisors. No algebraic degree of $G$ is excluded by this result. |

The density for all rational traces is larger than the density requiring three 53-cycles. It suffices that the three Frobenius permutations have no cycles of lengths 1 or 2. The proof shows conversely why each such short cycle produces a failure at some trace with denominator $p^2$. It gives the analogous criterion when several roots may be added or a higher residue degree is to be excluded. [Proof, Theorem 1 and (4)–(7)](proof.md)

## Reproduction

Run at the root with CPython 3.10 or later. No new dependency is required.

~~~sh
python -B scripts/verify.py
python -B approaches/determinants/work/DET-proposal-alephnan-20261128-reflected-resultants/replay.py
~~~

The contribution-specific command reconstructs the original rational base matrices, verifies 15 modular factorizations, calculates three rational traces, checks every possible trace residue at 457, and exhibits cancellation at 331. It also recomputes both a degree-nine and degree-27 additive resultant by exact integer Sylvester determinants, including the full primitive coefficients, heights and signed intervals at $G$. The cubic control is separate from the actual 58-row design. The option `--print` emits the full certificate for comparison. [Replay](replay.py) · [Exact output](certificate.json) · [Claim review and dependencies](claim-review.md)

Rafael Guevara directed this investigation on 28 November 2026. OpenAI Codex developed the proofs and implementation. Sean Litsey supplied the actual determinant design and OpenAI supplied its mixed-moment foundations. The predecessor contributions supplied the fixed-field polynomials and the prime-index reduction to which the new Galois computation applies. The requested admission is scoped validation after review. The project-level registry and acceptance decision belong to the maintainer.
