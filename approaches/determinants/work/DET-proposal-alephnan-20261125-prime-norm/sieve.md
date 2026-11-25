# A simultaneous residue test for the actual coefficients

Use $Q_p,L_p,C_p,P_p$, $m=53p$, $\rho,\eta$ as in the [normalization](height.md). Use the improved exponent $c=911.78586199\ldots$ and $h_*=7305$ from the [global height proof](weighted-height.md). The test concerns the actual residue of $P_p$, or independently that of $Q_p$. All the stated bounds on feasibility can drop the helpful $C_p^{-1}$ if that content is unknown. Fractions below are among specified finite coefficient classes at a single index. They give no probability law for the actual sequence of determinants.

## Evaluation and the exact lattice index

Fix any real algebraic irrational $\xi$ of degree $t$, with primitive positive-leading minimal polynomial of leading coefficient $a$. Put $\theta=a\xi$, let $f$ be its monic minimal polynomial, and $\mathcal O=\mathbb Z[\theta]$. Then $\theta$ is an algebraic integer, $f\in\mathbb Z[X]$ and $\mathcal O$ has basis $1,\theta,\ldots,\theta^{t-1}$. Write $P^{[j]}$ for the Hasse derivative (the coefficient of $Y^j$ in $P(X+Y)$). For $tJ\le m+1$ use the integral linear map

$$
 E(P)_j=[U^j]a^mP((\theta+U)/a)=a^{m-j}P^{[j]}(\xi)\in\mathcal O,
 \quad 0\le j<J .                                                     \tag{1}
$$

The restricted domain of integer polynomials of degrees $<tJ$ has full-rank image in $\mathcal O^J$ of **exact index**

$$
 I=a^{tJm-\binom{tJ}{2}}\,|\operatorname{disc}(f)|^{\binom J2}.       \tag{2}
$$

Indeed the initial dilation $a^mP(X/a)$ has diagonal entries $a^{m-i}$. In the integral monic triangular basis $X^if(X)^k$ ($0\le i<t,0\le k<J$), substitution $X=\theta+U$ has block $k$ equal at order $k$ to multiplication by $f'(\theta)^k$ and zero at all preceding orders. The integer determinant of that multiplication is $N(f'(\theta))^k$, and its absolute norm is the discriminant to power $k$. The domain change has determinant one, proving (2). For any positive modulus $M$ the full domain modulo $M$ therefore has at least $M^{tJ}/I$ images. This does not exclude primes of $a$ or of the discriminant. With $J=O(p)$, $\log I=O_\xi(p^2)$.

## Norm separation for all the derivatives

Suppose a degree-$\le m$ integer polynomial has length at most $H$ and is bounded by $S$ on the real interval $|x-\xi|\le e^{-\rho p}$. At the distinguished embedding, (1) satisfies

$$
 |E(P)_j|\le S\exp(\rho p j+O_\xi(p)),
$$

uniformly for $j\le m$. To see this, expand $P(\xi+e^{-\rho p}x)$ on $[-1,1]$ in the Chebyshev basis. Its cosine Fourier coefficients are bounded by $2S$, and $\|T_k\|_1\le(1+\sqrt2)^k$ by the recurrence. The rescaling and $a^{m-j}$ cost precisely the stated factors. At *each* other embedding, including both members of complex-conjugate pairs, the monomial derivative formula gives $|E(P)_j^{\sigma}|\le H\exp(O_\xi(p))$, since $\binom{i}{j}\le2^m$ and the algebraic conjugates are fixed.

Take $K\mid M$ and impose any one coefficient class modulo $K$. All possible $j$th coordinates are in one fixed coset of $K\mathcal O$. Distinct admissible coordinates therefore differ by an algebraic integer of nonzero absolute norm at least $K^t$. At the first real embedding they have spacing at least $K^t/(2H\exp(O_\xi(p)))^{t-1}$. The number of choices for coordinate $j$ is at most

$$
 1+K^{-t} S H^{t-1}\exp(\rho pj+O_\xi(p)).                         \tag{3}
$$

All coordinate residues modulo $M$ for coefficient vectors with the prescribed class modulo $K$ form a coset with cardinality at least $(M/K)^{tJ}/I$ by (2), applied modulo $M/K$. Fibers of this finite homomorphism have equal size. Thus multiplying (3) and dividing by that image bound bounds the *fraction of the full coefficient class* that can be feasible. If $S H^{t-1}\exp(\rho pj+O_\xi(p))<M^t$, two distinct feasible values of that coordinate cannot have the same residue modulo $M$. This gives uniqueness within the admissible box. It does not assert that an admissible lift exists.

## At the actual clearing modulus

Take $M=L_p$, $K=1$ or $K=K_p$ equal to the full part of $L_p$ supported on primes $p\le l\le2p$ as in [the lift theorem](lifts.md), $S=e^{-\eta p^2}$ and $H=L_p\exp((c+o(1))p^2)$. Write

$$
 B_t=29061/7+\eta-(t-1)c,\qquad J=\lfloor B_t p/\rho\rfloor .
$$

For $t=2,3,4,5$ this is positive and $tJ\le53p+1$. For the window we have $\log K=(116+o(1))p^2$, far below $((t-1)\log H-\eta p^2)/t$ for these $t$. Thus the second term of (3), using the chosen upper envelope $H$, grows exponentially, uniformly in $j$. Taking logarithms in (3), summing and using the *same* $L_p$ in $M,H$ gives

$$
 \limsup_{p\to\infty}\frac{1}{p^3}\log(\text{feasible fraction})
 \le -\frac{B_t^2}{2\rho}.                                         \tag{4}
$$

This holds uniformly over all prescribed window classes, including the actual one, and along prime indices. Floors, (2), and $O_\xi(p)$ per coordinate contribute $o(p^3)$. Each coordinate up to any fixed fraction less than $J$ is uniquely recoverable in its archimedean box from its residue modulo $L_p$ if it is recoverable at all.

| Candidate degree $t$ | $B_t/\rho$ exceeds | $B_t^2/(2\rho)$ exceeds |
| ---: | ---: | ---: |
| 2 | 11.83 | 19494 |
| 3 | 8.55 | 10196 |
| 4 | 5.28 | 3886 |
| 5 | 2.00 | 561 |

## A single prime for each fixed algebraic degree

For **every fixed $t\ge2$**, choose

$$
 \gamma_t=h_*-\frac{h_*+\eta}{2t},\quad
 M_p=p^{\lfloor\gamma_t p^2/\log p\rfloor},\quad
 b=t\gamma_t-(t-1)h_*+\eta=(h_*+\eta)/2,\quad
 s_t=\min\{53/t,\ b/(2\rho)\} .                                      \tag{5}
$$

The modulus rate is separated strictly below the global height envelope $h_*$ for each fixed $t$. It is also below the sharp unrestricted lifting cutoff $7322.284859817$. Use $H=\exp((h_*+o(1))p^2)$, $S=e^{-\eta p^2}$ and $J=\lfloor s_t p\rfloor$. Conditional on *any* fixed residue data modulo $K=p^{O(p)}$ (including all previously used graded index-prime data with that precision), (3) and (2) give

$$
 \limsup_p p^{-3}\log(\text{feasible fraction})
 \le -s_t b+\tfrac12\rho s_t^2<0 .                                   \tag{6}
$$

Every coordinate $j<J$ admits at most one lift in its simultaneous conjugate bounds because $b-\rho s_t\ge b/2>0$. The older root-degree theorem at the index prime tests a first reduction and gives valuation zero for the resultant against a fixed test polynomial of small degree. The new condition reads deeper digits, imposes the upper height at the other conjugates and uses many derivatives of the *same* polynomial. Even with the much larger $M_p$, [Theorem 1](lifts.md) constructs a primitive irreducible small polynomial in every locally primitive coefficient class if the coefficient-height restriction is omitted. Both assertions hold for every one of these algebraic targets.

**First open obligation.** For a putative minimal polynomial and real root $\xi=G$, use (1) to compute the actual determinant's residue in $(\mathbb Z[\theta]/M_p)[U]/(U^J)$, taking account of its clearing and any primitive normalization. A sufficiently large prime with verified estimates and no admissible lift excludes that candidate. Infinitely many misses avoid needing an effective onset for the imported asymptotics. Proving this for every fixed real algebraic candidate would establish transcendence. None of (4) and (6) supplies equidistribution, a missed actual residue, or a new unconditional degree exclusion. At an index prime dividing the clearing, one must scale before division, or compute the raw integer coefficients or integer determinant to enough higher precision. Dividing by a nonunit modulo $M_p$ would invalidate the test.

## Sharp joint height cost in degree two

For a fixed real quadratic $\xi$, suppose every locally primitive coefficient class modulo $M$ has a representative of degree $\le m$, length $H$ and $|P(\xi)|\le S$. Let $\Lambda_m=\sum_{i=0}^m\mathbb Z\xi^i$. It is a free rank-two group inside $a^{-m}\mathcal O$ once $m\ge2$. All $M^2$ classes of $\Lambda_m/M\Lambda_m$ have locally primitive coefficient preimages. Indeed choose any preimage and add an integer multiple of the primitive quadratic minimal polynomial when necessary. At each prime dividing $M$ at least one of the two choices of multiplier $0,1$ makes the full coefficient vector nonzero modulo that prime, so combine the choices by CRT. This does not change the field value. Distinct field values from these $M^2$ classes differ in the real embedding by at least $(2H\exp(O_\xi(m)))^{-1}$, by taking the norm after multiplying by $a^m$. All lie in an interval of length $2S$. Thus

$$
 M^2\le 1+S H\exp(O_\xi(m)).
$$

For $\log M/p^2\to\gamma>0$ and $S=e^{-\eta p^2}$, this requires $\log H\ge(2\gamma+\eta-o(1))p^2$. It matches [the constructive upper bound](lifts.md) throughout the strict disk-feasible range. This lower bound is over *all* residue classes, not a necessary height for one chosen class.
