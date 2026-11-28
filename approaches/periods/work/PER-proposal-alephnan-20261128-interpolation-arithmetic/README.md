# Positive mixtures of Euler cutoffs for Catalan's constant

**PER-proposal-alephnan-20261128-interpolation-arithmetic.** How much integer weight does it take to remove the prime-square obstruction in the conductor-four Euler approximants to $G=L(2,\chi_{-4})$, and how small can one prove the resulting primitive linear form to be?

For ordinary Taylor cutoffs $A_\ell$ of $f_1$ and $C_\ell$ of $f_1 f_2$, take nonnegative weighted sums $U,V$ of the two respective coordinates. Write $P/q=V/U$ in lowest terms. Here $N$ is the greatest supported cutoff, $S$ the total integer weight, and $s$ the number of supported cutoffs. All logarithms are natural.

| Evidence | Conclusion |
| --- | --- |
| **Proved here, obstructed family** | If $S=o(N^2/\log N)$ or $s\log(2S)=o(N)$, primes $p^2\mid q$ up to $N$ have logarithmic mass $(1-o(1))N$. On support tending to infinity this forces exponential growth of the primitive form $qG-P$ and obstructs the real and rational-dyadic product. [Theorem 1](prime-floor.md) |
| **Proved here, matching construction** | At mass $O(N^2/\log N)$ and support size $O(N/\log N)$, positive weights remove all but $o(N/\log N)$ of the primes through $2N$ from $q$. A version supported at indices proportional to $N$ keeps an exponentially small real error. [Theorem 2](construction.md) |
| **Proved here, full height** | At $N=4m$, construct positive mixtures with polynomial mass, $G-P/q=2^{-m+O(\log m)}$, and $\log q\le m\log2+o(m)$. Thus $0<qG-P\le\exp(o(m))$. The odd denominator left after the local construction divides that of the single increment $a_{m+1}$ times an explicit subexponential factor. [Theorem 3](saturation.md) |
| **Proved here, limits** | Every nonzero polynomial-mass integral combination of the increments at $m+1,\ldots,4m$ has odd denominator at least $4^m/m^{O(1)}$. Among profiles with the common uniform denominator from Theorem 3, only a bounded number per $m$ can save a fixed exponential factor in the odd denominator. At most one profile per $m$ gains a fixed positive fraction of additional common dyadic digits. [Proposition 4](saturation.md) |
| **Finite certificate** | Exact binomial, convolution, residue, polynomial-identity and primitive-height checks cover both constructors. Six signed evaluations of primitive degree-one polynomials use an independent enclosure of $G$. [Replay](replay.py) · [Exact output](certificate.json) |

The real Roth test with the stated error requires $\liminf (\log q)/m<(\log2)/2$. The constructed height still allows twice that exponential rate, and the upper bound on $qG-P$ allows subexponential growth. The remaining question is whether an exceptional single profile or common integer factor supplies a fixed exponential saving at infinitely many indices. No algebraic degree of $G$ is excluded by these estimates. [Claim review, inputs and integration proposal](claim-review.md)
