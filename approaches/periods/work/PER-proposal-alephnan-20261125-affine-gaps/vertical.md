# The exact exponential spacing of the third coordinate

For the full band $m/3\le b\le m/2$, let $W_m$ be the third-coordinate spacing in [equation (9)](smith.md). Then
$$
 \lim_{m\to\infty,\ 2\mid m}\frac{\log\operatorname{oddpart}(W_m)}m
 = d_3=\frac32+\frac1{10}+\frac1{21}+\frac1{36}+\frac1{78}
 =\frac{27653}{16380}.                                               \tag{17}
$$
Consequently $\log W_m/m\to2\log2+d_3$. The three-coordinate lattice itself has $\log\Delta_m^{012}/m\to5\log2+d_3$.

We give the stronger underlying rank calculation. With each prime $p$ associate $M=\lfloor m/p\rfloor$ and $x=m/p-M$. On compact subsets of each of the four open quartiles of $x$, at each fixed $M\ge0$ and as $p\to\infty$, the valuation $v_p(\Delta_m^{012})$ for $p<2m$ is
$$
 \begin{cases}
 1,&M=0,\ \text{or }M=1,\ \text{or } M\in\{2,3,4,6\}\text{ and }x<1/2,\\
 0,&\text{otherwise}.
 \end{cases}                                                         \tag{18}
$$
Here $M=0,\ p<2m$ can occur only for $x>1/2$. Small exceptional primes and the exact boundary values of $m/p$ are handled in the limit below.

For $M\ge30$ the proof of [Theorem 2](smith.md) already produced three independent high directions in all three coordinates. PR 74 gives valuation one at $M=0$ by its central determinant and the single-pole congruence. For $1\le M<30$, vary a high digit $D$ and write the low digit ratio of $b$ as $y$. The possible $y$ satisfy
$$
 0\le y\le1,\qquad (M+x)/3\le D+y\le(M+x)/2 .
$$
Split these intervals at $x,\ x-1/2,\ 1/2,\ x+1/2$. Low digit endpoints $h/p$ and $(h+1)/p$ in the exact formulas are interpreted by their respective lower and upper inequalities. For $x$ a fixed distance from the quartile boundaries, these endpoints change no open interval of directions. A direction at an exact integer endpoint of $y$, or at an exact low threshold, occurs on the corresponding side of that threshold as well. The upper and lower band endpoints can coincide with a threshold only at a boundary quartile. Indeed each equality between $(M+x)/3$ or $(M+x)/2$ and $D$ plus one of $0,1,x,x-1/2,1/2,x+1/2$ forces $4x$ to be an integer. The relative order of the other cut points changes only at $x=0,1/2,1$. It therefore suffices to perform rational rank calculations at $x=1/8,3/8,5/8,7/8$.

For the upper bound on rank, include in each interval all the directions of the digit lemma used there. For a lower bound every full pair in the lemma is certified attained in span by the [low-coefficient rank proof](local.md). Single lower or upper directions without a carry have a nonzero representative by that proof as well. Two additional carried cases use the following details.

* If $x<1/2$ and both low digits exceed $h$, only $Z_1(M-1;A,D)$ occurs, with a unit high multiplier. On the surrogate total $p+u$ its raw determinant has valuation two, since both numerator binomials have a carry and the denominator binomial has none. Thus the determinant of $(B,pA_1,pA_2-A_1)/p$ on an interior triple has valuation one. These three rows are integral by the single-pole argument. If all the upper coefficients vanished, both first and second coordinates would vanish modulo $p$, contradicting rank at least two. Universality of the low sums gives a nonzero representative in the original total.
* If $x>1/2$ and the digits carry, include its sole upper direction in the lower rank bound only when the interval reaches $y=x$ or $y=1$. In the former case take $a\bmod p=p-1$ and $b\bmod p=u+1$. In the latter take $b\bmod p=p-1$. In both cases one residual half-binomial permits just $r=h+1$, the other is a unit there, and $\binom u{h+1}\ne0\bmod p$. Either neighboring shape is inside the band once $p$ is large since the macroscopic band endpoint does not coincide with the selected threshold. The high direction is nonzero for large $p$ by its positive first coordinate. Other intervals of this kind are simply omitted from the lower rank bound.

The dependence in some small cells is already visible from the identity
$$
 (D+1/2)(A+1) Z_0(M;A+1,D)-(A+1/2)(D+1) Z_0(M;A,D+1)
 =M(D-A) Z_1(M-1;A,D).
$$
It follows termwise after using $(A+1)d_{A+1}(q)=(q+A+1/2)d_A(q)$ and $q\binom Mq=M\binom{M-1}{q-1}$. A separate worker checking the ranks supplied this identity.

Each column in the resulting finite calculation is a rational vector $Z_e$ from (1) of the digit lemma. Its rank over $\mathbb Q$ equals its rank over $\mathbb F_p$ for all sufficiently large primes, since there are finitely many nonzero rational minors. The [exact finite computation](vertical.py) returns the same answer for the upper and lower tests in every cell. The full rank is three except at $M=1$ in all quartiles and at $M=2,3,4,6$ in the two lower quartiles. At the remaining cells Theorem 2 already supplies rank two. Thus valuation zero is proved everywhere claimed, and valuation at least one in the deficient cases.

For the exact multiplicity with $M\ge1,\ x<1/2$, the interior mixed carried triple chosen in Theorem 2 has exactly one large residual part and constant content valuation one on its three rows. Its raw determinant has valuation one, by the consecutive formula with $u<h$. The column factors $L^3$ supply three powers and the individual content divisions remove three. This gives an actual minor of valuation one. For $M=1,\ x>1/2$, take the three consecutive shapes starting at $a=p-1,\ b=u+1$. They are inside the band eventually since $x>1/2$ and $x<1$. Here $a\ge b$, all contents are units, and the two numerator binomials in the raw determinant each have valuation one. The square of the denominator binomial has valuation two. The factor $(a+1)^2$ in the denominator contributes two more, and the other prefactors are units. Multiplication by $L^3$ therefore gives valuation $1+1-2-2+3=1$. This proves (18).

In fact let $\vartheta(y)=\sum_{p\le y}\log p$. The quantitative cutoff in [the projected proof](smith.md) yields
$$
 \log\operatorname{oddpart}(W_m)
 =\vartheta(2m)-\vartheta(m/2)
 +\sum_{M\in\{2,3,4,6\}}\big[\vartheta(m/M)-\vartheta(m/(M+1/2))\big]
 +O(\sqrt m).
$$
Primes up to $4\sqrt m$ can contribute only $O(\sqrt m)$ after their actual multiplicities are included. Outside this range the rank-three argument works for every $M\ge30$. For the finite smaller quotients, any cell failing the uniform interior condition contributes only $O(\log m)$ in all from the divisors of bounded offsets of $4m$. Endpoint conventions affect at most the same amount. Subtracting the odd part of $\Delta_m$ costs $O(\sqrt m)$ by Theorem 2. Applying the prime number theorem gives (17). The dyadic exponents follow from (8) and (9).
