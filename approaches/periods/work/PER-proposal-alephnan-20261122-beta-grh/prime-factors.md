# Which primes survive specialization of the quadratic approximants?

For each $1\le n\le24$ and every prime $3n+2<p\le6n+3$, we determined the exponents of $p$ in the three primitive coefficients. Exactly four of the 197 pairs contribute to the leading coefficient. Removing **all** primes up to $6n+3$ from that coefficient in the original six-polynomial pilot still leaves a 560-bit integer at $n=6$. The proof below gives a criterion usable for any $n$ in the stated prime window, independent of Dirichlet GRH. [Exact records](prime-factors.txt)

## The two equations modulo a prime

Use the original variable $z$, with $F(z)=\sum_{j\ge0}(-1)^jz^j/(2j+1)^2$ and $F(1)=G$. The [change-of-variable proof](quadratic-pilot.md) identifies the specialized primitive triples in both coordinates. Fix $n\ge1$, $L=3n+1$ and a prime $L+1<p\le2L+1$. Let $m=(p-1)/2$, $h=L-m+1$, $u=(-1)^m$ and work through degree $L$. Thus $n<m$ and $2m>L$. Write
$$
  F=V+p^{-2}u z^m,\qquad
  F^2=V^2+2p^{-2}u z^m V\pmod{z^{L+1}} .
$$
The coefficients of $V$ are rational numbers integral at $p$. Removing the summand with index $m$ removes the unique denominator divisible by $p$ in this truncation.

Let $A,B,C$ have degree at most $n$. Form the coefficient equations in orders $r=0,\ldots,L$ for $A+BF+CF^2$. Multiply each row with $r\ge m$ by $p^2$ before reducing. In $\mathbb F_p[z]$ the two systems that result are
$$
 A+B\bar V+C\bar V^2\equiv0\pmod{z^m},\qquad
 B+2C\bar V\equiv0\pmod{z^h}.                                      \tag{1}
$$
For the second system the scaled high row of order $r$ reduces to $u$ times coefficient $r-m$ of $B+2C\bar V$. The factor $u$ is a unit. In the first system the rows of orders $0,\ldots,n$ determine $A$ from $B,C$. Write $M$ for the remaining $(2n+1)\times(2n+2)$ matrix over $\mathbb Z_{(p)}$, including the above row scaling, before reduction. The rational system and its scaled version have identical kernels over $\mathbb Q$.

## Full rank prevents a common factor at specialization

**Proved here.** Suppose $\bar M$ has row rank $2n+1$. The rational Padé kernel then has dimension one. For a generator of the triple made integral at $p$ with at least one unit coefficient, the three reduced polynomials have no common root $\alpha\ne0$ even over $\overline{\mathbb F}_p$. In particular at least one of $A(1),B(1),C(1)$ is a unit at $p$. This rules out an additional common factor $p$ from the specialization.

Indeed, restoring $A$ gives a one-dimensional solution space of (1), also after extending the residue field. A primitive local generator exists because some maximal minor of $M$ is a unit. Suppose its three reductions vanished at $\alpha\ne0$. Divide them by $z-\alpha$ to get a nonzero triple $T$ of degree at most $n-1$. The divisor is a unit in both truncated rings in (1), so $T$ solves both equations. Then $T$ and $zT$ belong to the original degree bounds and solve (1). They are linearly independent as polynomial triples. This contradicts dimension one. Specialization at $z=1$ is covered for every eligible $p$.

## An exact local formula

Use the coefficient order $B_0,\ldots,B_n,C_0,\ldots,C_n$ for the columns of $M$. Let $\ell_B,\ell_C$ sum their respective blocks. The eliminated rows give the third linear functional
$$
 \ell_A(B,C)=-\sum_{r=0}^{n}[z^r]\bigl(BF+CF^2\bigr).
$$
It is integral at $p$ since $n<m$. For $i=A,B,C$ put $D_i=\det\binom{M}{\ell_i}$, appending the indicated row. Expanding in the last row shows that $(D_A,D_B,D_C)$ is the specialization of the signed vector of maximal minors, up to a common sign. Whenever this triple is nonzero, clear denominators and content to obtain a primitive integer triple $(a_n,b_n,c_n)$ with positive leading sign. With the convention $v_p(0)=+\infty$, we obtain
$$
 v_p((a_n,b_n,c_n)_i)=v_p(D_i)-\min_{j=A,B,C}v_p(D_j).             \tag{2}
$$
Removing the $p^2$ multipliers from the $h$ high rows subtracts the same $2h$ from every finite determinant valuation. It leaves (2) invariant. These formulas track only valuations and therefore also allow a specialization of degree below two.

At a full-rank prime, some unspecialized cofactor is a unit. The preceding theorem then gives $\min_j v_p(D_j)=0$. Thus the primitive leading coefficient is divisible by $p$ exactly when $D_C$ vanishes modulo $p$. Further digits of $D_C$ give its exact exponent. The same test applies to $D_A,D_B$.

The [local solver](prime_factors.py) can also report rank loss. It eliminates using unit pivots over the local integers. If no unit remains, it divides all active rows by $p$ and increases the count of common factors of the maximal minors by the number of divided rows. Prior pivot columns in the active rows are zero. Row swaps, shears and scalings by units preserve the ideal of maximal minors. Once all pivots are units, the total count is $d=\min_K v_p(\det M_K)$ over maximal minors. The lifted kernel generator has a free coordinate equal to one. Let $g$ be the minimum valuation of its three evaluations. Then $\min_i v_p(D_i)=d+g$. The output columns `row_content` and `specialization_content` give $d$ and $g$ respectively. The algorithm increases precision when a zero residue could hide further cancellation and reports an unresolved pair if the precision cap is reached.

## Finite evidence and height

For all 197 pairs through $n=24$, the modular matrix had rank $2n+1$ and $d=g=0$. Exactly eight pairs had any positive coefficient valuation. Each listed exponent is one. Every unlisted coordinate in this finite scan had exponent zero. This includes 92 pairs with $p\equiv1\bmod4$ and 105 with $p\equiv3\bmod4$.

| Primitive coefficient | All pairs $(n,p)$ with positive valuation |
| --- | --- |
| Constant $a_n$ | $(15,53)$, $(15,89)$ |
| Linear $b_n$ | $(3,13)$, $(22,73)$ |
| Quadratic $c_n$ | $(3,17)$, $(13,59)$, $(15,67)$, $(23,89)$ |

For a second calculation the [determinant checker](verify_prime_factors.py) constructs the full system directly from rational Taylor coefficients, appends each of the three evaluation rows and computes all 591 bordered determinants modulo $p^2$. It verifies the valuations and the projective triples using complete pivoting. Eliminating the unit columns for $A$ changes the determinant triple by at most a common sign. For the original six witnesses the exact primitive triples supply another check. The remaining indices give local coefficient information. Their real values at $G$ were outside this scan. [Original sign and norm certificates](certificate.txt)

Every prime dividing an input Taylor denominator is at most $6n+3$. For $n=1,\ldots,6$ we used the exact positive leading coefficient and divided out every prime up to this bound to full multiplicity. The residual is an integer coprime to every such prime. Its exact value is in the second section of the [certificate](prime-factors.txt). Binary lengths are $1+\lfloor\log_2 N\rfloor$.

| $n$ | Bits in $c_n$ | Bits after removing all primes through $6n+3$ |
| ---: | ---: | ---: |
| 1 | 26 | 20 |
| 2 | 84 | 70 |
| 3 | 170 | 144 |
| 4 | 290 | 261 |
| 5 | 430 | 384 |
| 6 | 615 | 560 |

## Where to continue

The next arithmetic target is the part of the primitive leading coefficient supported on primes $p>6n+3$. At those primes every Taylor coefficient in the system is already integral. One can use the unscaled rational bordered determinants there. Equation (2) reduces the estimate to the difference between $v_p(D_C)$ and the common valuation of the three determinants. Equivalently, clear the rows to integers, divide $D_C$ by $\gcd(D_A,D_B,D_C)$, and bound the residual after removing small primes. The six exact sizes above give checkpoints. An argument based only on the count of input primes in the two classes modulo four would miss this contribution.

For a hypothetical quadratic $G$, the decisive comparison remains $S_n=\|P_n\|_1|P_n(G)|$, where $P_n=a_n+b_nX+c_nX^2$. An upper bound tending to zero on an infinite subsequence with nonzero evaluations would exclude exact degree two. A positive lower bound for the liminf would obstruct this family. Both require an estimate on the real remainder after the same primitive normalization. Both asymptotic estimates remain open. [Open research task](https://github.com/alephnan/CatalanTranscendence/issues/13)
