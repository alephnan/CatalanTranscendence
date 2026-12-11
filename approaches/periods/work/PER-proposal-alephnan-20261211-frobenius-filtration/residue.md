# Two improvements at low cutoffs

Use the notation, truncations and large-prime range of [Theorem 1](proof.md). Every local denominator bound refers to all coefficients in $X$ simultaneously.

## A lift with a delayed pole

The two polynomials $D,B$ in (6) are coprime modulo $p$. First
$$
 P\equiv \sum_{j=0}^h\binom hj^2(16z)^j,\qquad
 P(1/16)\equiv\binom{2h}h\not\equiv0\pmod p .
$$
Also $P(0)=1$. An ordinary root of $P$ of multiplicity $2\le a\le h$ would give a noncanceling leading second derivative in its homogeneous equation, since $a(a-1)$ is nonzero modulo $p$. Thus $P$ has no multiple roots. Finally $B(1/16)=-8P(1/16)$.

Let $W=A_*\Theta Y-(\Theta A_*)Y$, so $zR=vW$. Its derivative
$$
  \Theta W=-\frac{z A_*}{1-16z}
          -\left(\Theta^2 A_*+\frac{4zA_*}{(1-16z)^2}\right)Y
$$
is $p$-integral because the parenthesis is zero modulo $p^2$. By (6), $pW$ is integral. It follows that
$$
                   pzR\equiv v\,J(z^p)\pmod p                         \tag{9}
$$
for a series $J$ over $\mathbb F_p$ with zero constant term. All $X$-dependence disappears since the $X$ part of $Y$ is integral.

In (5) the linear coefficient of $F$ is nonzero. Indeed (4) gives
$$
        [z^p]p^2Y\equiv-[z^{p-1}]E/v\equiv
                        -\binom{2h}h^2(-16)^h\ne0\bmod p .
$$
For the first equality, in the two integrations only the term of index $p$ at both steps can pay two powers of $p$. For the second, through $p-1$ one has $E\equiv P$ because $\binom{2j}j$ is divisible by $p$ for $h<j<p$. Also $1/v\equiv(1-16z)^h$ there. When needed, take (5) and (9) through $2p$, still below $p^2$.

Choose $c_0,c_1\in\mathbb F_p$ so that $J(s)-(c_0+c_1s)F(s)=O(s^3)$. Solve
$$
            D U+B V=(1-16z)(c_0+c_1 z^p)\pmod p
$$
with $\deg V<d$, $\deg U\le d$. First solve for $V$ modulo $D$, then use $p+1=2d$. Lift $U,V$ integrally with the same degree bounds. Since (5) yields
$$
      p^2(UY+VY')\equiv (DU+BV)F(z^p)/v ,
$$
the new linear form
$$
  R_*=zR-p(UY+VY')\quad\text{has}\quad
  pR_*\ \text{integral},\qquad pR_*\equiv O(z^{3p})\pmod p .          \tag{10}
$$
This is a delay of the possible **simple** pole to index $3p$. It holds up to the available precision. The reduction of the formal linear form is $z(DV_0-BU_0)$ in placeholders $U_0,V_0$ for $Y,Y'$. Hence the filtration (7) still works, replacing $d$ by $d+1$ throughout. The common $z$ factor does not affect addition of degrees.

## Cutoff two

Keep (8) except when $4/3<x=p/N<5/3$. In this interval the ordinary cost per $N$ is
$$
       2(6-x)+2\min(3,6-2x)+O((1+C)/N).
$$
After the original filtration it is bounded by
$$
       2(6-x)+(1+x)+\min(3,6-2x)+O((1+C)/N).
$$
Use (10) instead. Depth two is absent since $2(d+1)>N$. Each row with $n+k\ge p$ pays at most two powers as a first charge. Degree one needs no further charge. At degree two, depth zero has $(1+x)N+O(1)$ columns and needs at most two further powers per column. At depth one the product of one ordinary factor and $R_*$ can need a third power only when $n+k\ge4p$, since the factors then need orders at least $p-1$ and $3p$. Hence the bound becomes
$$
         2(6-x)+2(1+x)+(6-4x)_++O((1+C)/N).
$$
The additional saving is $3x-4$ up to $3/2$ and $5-3x$ thereafter. Its area is $1/12$. With $S_2=13/4$ this gives $T_2=10/3$.

## Cutoff one above $N$

In $1<x<4/3$ the $(1-x/2)N+O(1)$ depth-one columns from (10) have no pole in all but $O(1+C)$ of the rows. The remaining columns pay at most two powers each. The reduction from the ordinary cost $2(3-x)N+O(1+C)$ is at least $(4-3x)N+O(1+C)$, twice (8) in this interval. The extra area is $1/12$.

## Cutoff one below $N$

Here use the original $R$ and $p<N$. Retain all $N$ identity columns. Take $N-d$ columns $z^jR$, $0\le j<N-d$, and complete them to a basis of the $2N$ linear columns by (7). Multiply the $R$ columns by $p$ and the complementary $N+d$ columns by $p^2$. They are now integral, with a total expenditure of $4N-(N-d)$ powers. This is the cost after (8), up to bounded errors. Any rank defect modulo $p$ saves **further** powers since the reduction is independent of $X$. Use row operations invertible modulo $p$ to leave that many rows zero modulo $p$.

For an upper bound on rank enlarge the row set to the consecutive prefix of length $3N+C$. Multiplication of all series by the unit $(1-16z)^d$ preserves the rank on this prefix. Then (5) and (9) place the columns modulo $p$ in the following spans, with $f(z^p)=v^p F(z^p)$ and $j_*(z^p)=v^p J(z^p)$.

| columns | containing span |
|---|---|
| identity | polynomials of degree $<N+d$ |
| ordinary scaled by $p^2$ | $z^b f(z^p)$ for $0\le b<N+d$ |
| $R$ scaled by $p$ | $z^b j_*(z^p)$ for $-1\le b<N-d$ |

Indeed $(1-16z)^d p^2(Y,Y')$ reduces to $(D,B)f(z^p)$, and $(1-16z)^d pR$ reduces to $z^{-1}(1-16z)j_*(z^p)$. Both Frobenius series have zero constant term.

Count each residue $a=0,\ldots,p-1$. Write $J_a,L_a,B_a$ for the numbers congruent to $a$ among the nonnegative integers below $3N,N+d,N-d$ respectively. The extra $C$ rows and the exponent $-1$ change rank bounds by at most $C+1$. Two bounds for the extra rank defect are
$$
 \sum_a[J_a-2L_a-B_a]_+ -O(1+C),\qquad
 \sum_a[J_a-2L_a-B_a+1]_+ -(p-d)-O(1+C).                            \tag{11}
$$
The first counts missing dimensions in the full spans. For the second, the identity columns all carry the factor $(1-16z)^d$. Divide their polynomials by $(1-16z)^p=1-16z^p$ modulo $p$. The possible remainders have dimension at most $p-d$ since they still carry that factor. The quotients have degree below $N+d-p$. Thus their contributions after multiplication back by $1-16z^p$ have at most $L_a-1$ dimensions per residue. Allowing the full $p-d$ remainder dimensions proves the second bound. Use the larger bound on each prime.

To quantify (11), retain only the compact range
$$
 x\le1,\qquad N/p-1/2=l+\theta,\qquad l=0,\ldots,29,\quad 0\le\theta<1.
$$
When $l=0$ start at $\theta=1/2$. Replacing $d$ by $p/2$ in the residue counts changes the sums by $O(1)$. With $s=a/p$, up to endpoint conventions,
$$
  L_a=l+1+\mathbf1_{s<\theta},\qquad B_a=l+\mathbf1_{s<\theta},\qquad
  J_a=3l+\lceil3\theta+3/2-s\rceil.
$$
The first bound in (11), divided by $N$, is
$$
 x u(\theta)+O((1+C)/N),\qquad
 u(t)=[\min(1,3t-1/2)-t]_+ + [\min(1,3t-3/2)-t]_+ .
$$
Indeed the deficit vanishes for $s<t$, and for $s\ge t$ the two possible units occur below $3t-1/2$ and $3t-3/2$ respectively. For $0\le t\le1/2$ use the second bound. At $s<t$ the extra unit inside the positive part still gives zero. For $s\ge t$ it improves the first count by one exactly when $s<3t+1/2$, up to endpoints. Subtracting $(p-d)/N=x/2+O(1/N)$ gives the additional $xw(t)$ with
$$
               w(t)=[\min(2t,1/2-t)]_+ .
$$
Here $w$ is extended by zero for $t>1/2$, where we keep the first bound.
All the functions of $s$ have boundedly many jumps, which justifies replacing counts with lengths to the stated precision.

By the same prime number theorem argument as in (8), the saving beyond $S_1+1/12$ is at least
$$
 \sum_{l=0}^{29}\int_{\max(0,1/2-l)}^1
       \frac{u(t)+w(t)}{(l+1/2+t)^3}\,dt
                 >\frac{23}{150}.
$$
The inequality is a finite rational comparison in [the replay](replay.py). Split at $0,1/6,1/4,1/2,3/4,5/6,1$. In the variable $x=1/(l+1/2+t)$ each integrand with its differential is, up to orientation, $x$ times an affine function of $t$, hence affine in $x$. The trapezoid rule is exact. Thus $5/6+1/12+23/150=107/100$ is valid in (3). The small omitted $x$ range has nonnegative additional savings.
