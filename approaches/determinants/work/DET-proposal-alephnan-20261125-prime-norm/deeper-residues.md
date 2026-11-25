# Testing higher digits after fixing the entire clearing

Fix a real algebraic irrational $\xi$ of degree $t\ge2$. At the prime index $p$ let $m=53p$, $L_p=(53p)!D_p$ with the specific $D_p$ constructed in Litsey v7 Proposition 3.4, and $Q_p=L_p\Delta_p$. Write $P_p$ for the primitive positive-leading part of $Q_p$. Use $\rho=278.376313578$, $\eta=54.68745$ and the exact coefficient-height exponent $c=911.78586199\ldots$ of the [weighted bound](weighted-height.md). The asserted smallness at $\xi$ is conditional on $\xi=G$. A class is *feasible* if it contains a degree-$\le m$ integer polynomial of length at most $H_p=L_p\exp((c+o(1))p^2)$ and real sup norm at most $S_p=e^{-\eta p^2}$ on $|x-\xi|\le e^{-\rho p}$. The error in $H_p$ may be any fixed sequence tending to zero for which the proved bound on $Q_p$ holds. These bounds also apply to $P_p$ under the same hypothesis. [Litsey v7, (3.5) and §8(d)](https://hexagonmath.org/pdf/2610.00187v7#page=52)

## A larger lower bound for the actual clearing

**Proved here from the published pole profile.** The constructed clearing satisfies

$$
 \liminf_{p\to\infty}p^{-2}\log L_p\ \ge\ \lambda=\frac{133807}{28}=4778.821428\ldots .                                      \tag{1}
$$

In §3.4 of v7 the pole count for odd primes $\sqrt{78p}<\ell\le78p$ is $p f(\ell/p)+O(1)$. The piecewise affine $f$ is specified by its successive vertices

$$
 (0,116),\ (59/2,116),\ (69/2,106),\ (39,106),\ (81/2,103),\ (48,73),\ (69,10),\ (70,8),\ (78,0).
$$

Its integral is $24733/4$. In the construction of $D_p$, the exponent at these primes is the minimum of the pole count and $116p-\nu^*_p(\ell)$. The corank subtraction $\nu^*_p$ vanishes outside $(16p/7,53p/2]$ and is at most the row count $58p$. Since $f\le116$, the exponent is at least $p f(\ell/p)-58p\,\mathbf1_{(16/7,53/2]}(\ell/p)-O(1)$. Weighted prime summation (3.4) gives $24733/4-58(53/2-16/7)=133807/28$. Removing primes at most $\sqrt{78p}$ changes this bounded profile sum by $o(p^2)$, and the rounding errors cost $O(p)$. The factors at 2 and in $(53p)!$ can both be omitted in this lower bound. [Litsey v7, §3.4 and the proof of Proposition 3.4](https://hexagonmath.org/pdf/2610.00187v7#page=13)

At $M=L_p$ the derivation of (4) in the [simultaneous residue test](sieve.md) therefore works through degree six. Replace its $B_t$ by $\lambda+\eta-(t-1)c$. The table gives strict lower bounds. The fraction applies after fixing any coefficient class modulo the full $[p,2p]$-part of $L_p$.

| Degree $t$ | $B_t/\rho$ exceeds | $B_t^2/(2\rho)$ exceeds |
| ---: | ---: | ---: |
| 2 | 14.08 | 27624 |
| 3 | 10.81 | 16272 |
| 4 | 7.53 | 7906 |
| 5 | 4.26 | 2527 |
| 6 | 0.98 | 135 |

For these five rows, $t B_t/\rho<53$. The logarithmic rate of the fixed window is 116. Even in degree two it is less than $((t-1)(\lambda+c)-\eta)/t$, which justifies the same counting estimate for the prescribed window.

## Conditioning on the full coefficient vector modulo the clearing and its graded window

Set $w=106$, $\delta=(c-w)/2$, and

$$
 W_p=\prod_{p\le\ell\le2p,\ \ell\text{ prime}}\ell^{2m},\qquad
 \widehat K_p=L_pW_p,\qquad
 d_t=c-w-\delta/t,\qquad
 M_p=\widehat K_p\,p^{\lfloor d_t p^2/\log p\rfloor}.
$$

Here $\widehat K_p$ denotes the **entire** product $L_pW_p$. At every prime of the clearing it fixes all coefficients through the clearing exponent. At every prime of $[p,2p]$ it fixes a further $2m$ digits. The only extra digits between $\widehat K_p$ and $M_p$ are at the index prime $p$.

**Theorem.** Uniformly for every coefficient vector prescribed modulo $\widehat K_p$, the fraction $F_{p,t}$ of its coefficient-vector extensions modulo $M_p$ that are feasible satisfies

$$
 \limsup_{p\to\infty}p^{-3}\log F_{p,t}\le -s_t\min(t d_t,B/2)<0,\quad
 B=\lambda+c+\eta-\delta,\qquad s_t=\min(53/t, B/(2\rho)).
                                                                                 \tag{2}
$$

Use $\log 0=-\infty$. The estimate holds in particular for the actual vector of $P_p$, or separately for the actual vector of $Q_p$, prescribed modulo $\widehat K_p$. It also holds after fixing only the coefficients modulo $L_p$, by averaging over its refinements modulo $\widehat K_p$. For example, even conditional on all the stated data, the cubic exponent in (2) exceeds 11598 in degree two. Each of the first $\lfloor s_t p\rfloor$ field-valued Taylor coordinates has at most one admissible value in its residue modulo $M_p$.

**Proof.** The prime number theorem gives $\log W_p=(w+o(1))p^2$. Thus

$$
 \log M_p=\log L_p+(c-\delta/t+o(1))p^2,\qquad
 \log(H_p/M_p)=(\delta/t+o(1))p^2.                                    \tag{3}
$$

Let $J=\lfloor s_t p\rfloor$. For $0\le j<J$ use the integral Hasse coordinates of (1) in the [simultaneous residue test](sieve.md), including its factor $a^{m-j}$ for a nonmonic minimal polynomial. Its image-index estimate on the $tJ$ coordinates costs $I=\exp(O_\xi(p^2))$ even at ramified primes. With $K=\widehat K_p$, $M=M_p$, the count of admissible values in one prescribed coset of $K\mathbb Z[a\xi]$ and the equal sizes of the coefficient fibers give

$$
 F_{p,t}\le I\prod_{j=0}^{J-1}
 \left( (K/M)^t+
     \frac{S_p H_p^{t-1}\exp(\rho pj+O_\xi(p))}{M^t}\right).             \tag{4}
$$

Indeed the size of the image in one fixed coefficient class is at least $(M/K)^{tJ}/I$. The $j$th coordinate has at most $1+K^{-t}S_pH_p^{t-1}\exp(\rho pj+O_\xi(p))$ admissible values. Keeping both terms in this last bound permits $K$ to be as large as the full clearing and window.

The logarithm of the first term in each parenthesis of (4) is $(-t d_t+o(1))p^2$. By (1) and (3), the logarithm of the second term is at most $(-B+\rho j/p+o(1))p^2\le(-B/2+o(1))p^2$, uniformly for $j<J$. Summing over $J=s_t p+O(1)$ proves (2). The same bound puts the product of the coordinate widths at all embeddings strictly below $M^t$, so the norm of a nonzero difference in $M\mathbb Z[a\xi]$ proves the uniqueness assertion.

Finally (3) and the published upper bound $\limsup p^{-2}\log L_p<6393$ give $\limsup p^{-2}\log M_p<7305$. This is below the sharp uniform disk-lifting cutoff $7322.284859817$. Prescribing $P_p\bmod \widehat K_p$ makes every extension modulo $M_p$ locally primitive, since the two moduli have the same prime support. Thus every extension still has an irreducible primitive positive-leading representative satisfying the disk estimate when its coefficient length is unrestricted. [Exact scalar and content conventions](lifts.md)

**Open for the actual sequence.** For a fixed candidate, the residue of its actual $Q_p$ or $P_p$ modulo $M_p$ selects one extension. To exclude that candidate by this test, one needs to compute or control the higher $p$-adic digits of the same polynomial and prove that its joint Taylor residue misses the admissible box at an index with verified bounds. An infinite sequence of such misses suffices if the asymptotic onset is ineffective. The count supplies neither a missed actual extension nor an exclusion of an algebraic degree.
