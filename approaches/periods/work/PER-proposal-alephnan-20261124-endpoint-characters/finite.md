# Centered-height controls in the original coefficient lattice

The Taylor origin is $u=0$, $y=u-1$; the endpoint is $y=0$. All heights below are integer maximum coefficients in $y^iX^a$. All exact-order and rational-interval checks are in the [standard-library replay](replay.py).

## Two short prescribed residues at the first one-contact index

Set $n=2$, $M=3$ so $e^{0.7n}=e^{1.4}>4$. In the degree-31 example put
$$
 W=1-3X^5+X^{10}-3X^{15}+2X^{20}+X^{30},\qquad
 R=-3X+2X^5+3X^{15}-X^{23}-X^{29}.
$$
The form $P=(1+y)^2 W+yR$ has $H(P)=4$ and $P(0,X)=W$. The endpoint has degree 30, positive leading coefficient, height 3, length $\|W\|_1=11$, content one and all unlisted coefficients zero. Its reduction modulo 5 equals $(X^3+X+1)^{10}$ by Frobenius. For verification $R(1)=R'(1)=0$ and $R''(1)/2=-324=324W(1)$. Since $f'(0)=-1/18$, its zero along $f$ cancels the order-two contribution of $u^2W(f)$. The signed interval $-0.91<W(G)<-0.90$ excludes zero.

The shortest height at this same degree-31 index is actually **2**. The bound $H(P)\ge2$ follows from the coefficient $2$ of $X^5$ in the prescribed residue. Write $P=A_0+yA_1+y^2A_2$. The following rows attain it; unlisted coefficients are zero.

| Row | Coefficient $+2$ at exponents | Coefficient $+1$ at exponents | Coefficient $-1$ at exponents | Coefficient $-2$ at exponents |
|---|---|---|---|---|
| $A_0$ | 5, 15, 20 | 0, 10, 30 | | |
| $A_1$ | 0, 1, 2, 5, 6, 7, 8, 9, 10 | 12 | 11 | |
| $A_2$ | 2, 3, 4, 5 | 7, 10, 11, 12 | 29 | 31 |

The primitive endpoint has positive leading coefficient, degree 30, height 2, length 9 and $3<A_0(G)<4$. Direct rational expansion gives all three matched coefficients zero. A search for bounded integer solutions produced these rows; all three equations and every coefficient of the certified witness are checked with rational arithmetic.

A degree-65 witness for the residue $X^{64}-2$ is
$$
 P=(1+y)^2(X^{64}-2)-yX(X^{18}-1)^2.
$$
It has $H(P)=4$ and endpoint $W=X^{64}-2$, which is primitive, has degree 64, positive leading coefficient, height 2, length 3 and $-2<W(G)<-1.99$. Here $X(X^{18}-1)^2$ has quadratic Taylor coefficient 1 along $f$, while $W(1)=-1$. In each case the certificate matches all three value coefficients at $u=0$. These two examples occur at the first index $n=(5^1-1)/2$.

## Both prescribed lifts at the second selected index

At $n=(5^2-1)/2=12$ the required value contact is $M=19$. Let $A$ and $B$ be the two [integer coefficient matrices](witnesses-12.json). Row $i$ gives the coefficients of $y^iX^a$ in ascending $a$. Polynomial multiplication gives the following finite comparisons.

| Target and index | Required value contact | Attained value contact | True centered height |
|---|---:|---:|---:|
| Cubic power, $n=2$ | 3 | At least 3 | 2, proved minimal |
| Cubic power, $n=12$ | 19 | 20 | 649 |
| Binomial, $n=2$ | 3 | At least 3 | 4 |
| Binomial, $n=12$ | 19 | 20 | 3,148 |
| Binomial, $n=62$ | 98 | 98 | 3,476,333,298,899,475,585 |

Both factors have bidegree $(6,15)$, exact value contact 10, and raw endpoint $1+X^5+X^{15}$ modulo 5. Their centered heights are 16 and 20. Thus $P=AB$ has bidegree $(12,30)$, exact contact 20, and endpoint residue $(1+X^5+X^{15})^2=(X^3+X+1)^{10}$ in characteristic five. Its actual largest integer coefficient is 649, which is less than $(5/2)^8<e^{8.4}$. The endpoint has degree 30, positive leading coefficient 96, height 515, length 3,914 and content one. Its signed numerical value lies strictly between $-3/10^6$ and $-2/10^6$.

For the target $X^{64}-2$, the same data file gives two bidegree-$(6,15)$ forms $U,V$ and ordinary polynomials $I,J$ with coefficients between $-2$ and $2$. The two forms have exact contact 10 and centered heights 11 and 12, respectively. Their endpoints are coprime modulo five. Solving the polynomial Bézout relation for the two squared endpoints gives
$$
 P=I(X)V(y,X)^2+J(X)U(y,X)^2,\qquad P(0,X)\equiv X^{64}-2\pmod5.
$$
The expanded form has bidegree $(12,64)$, exact contact 20 and height 3,148. The rational inequality $3148^5<(8/3)^{42}$ and $e>8/3$ give the required height bound. Its monic primitive endpoint has height 1,050 and length 20,209, and $10^{-6}<P(0,G)<2\cdot10^{-6}$.

The [standalone replay](replay_witnesses_12.py) composes the defining series $F(z)$ with $u/(2-u)$ over the rationals and evaluates each form at $y=u-1$, $X=f(u)$ through order 20, including the first nonzero product coefficient. It checks the expanded integer product, its endpoint and a rational enclosure at $G$. The factors were found by reducing the two smaller integer contact lattices and testing products in the centered basis. These witnesses supply the second index; an unbounded sequence is still required.

The [third-index binomial certificate](binomial-62.md) attains exact contact 98 in the original centered coefficient basis. Its replay independently checks the factor contacts and the complete expanded polynomial.

## Original two-jet lattice compared to the scaled subfamily

At $n=4$, $M=6$ write $P_0=\prod_{j=1}^4(1+y B_j(X))$. The exponents of the coefficients $+1$ and $-1$ in $B_j$ are respectively

| $j$ | Positive | Negative |
|---|---|---|
| 1 | 0, 3, 7 | 12, 16 |
| 2 | 0, 2, 3 | 11, 12 |
| 3 | 0, 6, 11 | 14, 21 |
| 4 | 0, 1, 6 | 11, 14 |

Each $B_j(1)=1$ and $B_j'(1)=-18$, hence each factor has order at least two on the branch. Both $P_0$ and $XP_0$ have exact Taylor orders $(8,6)$ for the value and derivative. Their centered height is 15, which is less than $e^{2.8}$. Their endpoint polynomials are $1$ and $X$, degree zero and one, respectively; both are primitive, positive-leading, of height and length 1. Their values are exactly $1$ and $8/9<G<209/225$, by three terms of the alternating series. This verifies a genuinely squarefree nonconstant endpoint in the original lattice at this index. Its height and order alone do not contradict a fixed quadratic algebraicity hypothesis at a single finite index.

In the scaled subfamily $P=Q(y,dX)$ the inequality $H(P)\le e^{0.7n}$ forces $[X^a]P=0$ above the largest $a$ with $d^a\le e^{0.7n}$. The replay uses the rational upper bound $e^{0.7}<1007/500$ and checks nine indices $p^k=5,7,11,13,17,19,23,25,29$. In these cases the effective $X$ degree is at most two. Reducing the exact rational jets modulo the independent prime 1009 gives full column rank or nullity one. Full rank implies no nonzero rational solution. In the two nullity-one cases all admissible nonzero scalars on the degree-two row violate the centered coefficient cap, by exhaustive enumeration. An all-zero top row reduces the system to $X$-degree at most one, where the derivative equation and then the value equation force zero since $M>n$. Thus none of the nine scaled tests contains a nonzero short form.

For comparison, the explicit unrestricted-height local lifting algorithm for $p=5,n=4$ produces a form whose centered height has bit length 382. Its raw endpoint is $D(25^{65}X^{65}-25X)$, $D\equiv1\pmod5$, $D>0$. Its positive-leading primitive part is $V=25^{64}X^{65}-X$, degree 65, height $25^{64}$, length $25^{64}+1$. An interval with positive rational endpoints is
$$
 25^{64}(8/9)^{65}-1<V(G)<25^{64}(209/225)^{65}-8/9 .
$$
These finite tests distinguish short raw lifts from unrestricted lifting and from the globally scaled subfamily.
