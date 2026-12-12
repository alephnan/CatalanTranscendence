# The last coordinate and Zudilin's recurrence

Let
$$
         U_r=(-1)^r c_r v_r,\qquad V_r=(-1)^r c_r u_r
$$
for the pair at size $2r+1$. We show directly that these are the
solutions in [Zudilin v3, (2)–(4)](https://arxiv.org/pdf/math/0201024v3#page=2).
In conjunction with [(5)](proof.md), this identifies the dyadic
limit of that quotient with the stated Ramanujan value, with an
exact error valuation at every index.

Set
$$
\begin{aligned}
 h(r)&=20r^2-8r+1,\\
 q(r)&=3520r^6+5632r^5+2064r^4-384r^3-156r^2+16r+7,\\
 D(r)&=(2r+1)^2(2r+2)^2 h(r),\qquad
 N(r)=(2r-1)^2(2r)^2 h(r+1).
\end{aligned}
$$
The symbol $D(r)$ here is a polynomial. From (3) and the graph
equation, $(U_0,U_1)=(1,7/4)$ and $(V_0,V_1)=(0,13/8)$.
For $W=U,V$ and $r\ge1$ the asserted recurrence is
$$
 D(r) W_{r+1}-q(r) W_r-N(r) W_{r-1}=0.                               \tag{22}
$$

## 1. Two summands

It suffices to prove (22) for $U_r$ and $G U_r-V_r$.
By [(19)](primes.md) and [(16)](real.md), respectively, these
are sums over $k\ge0$ of
$$
 \begin{aligned}
  A_{r,k}&=\frac{(-r)_k(1/2-r)_k(r+1/2)_k}{k!^3},\\
  B_{r,k}&=\frac{(-1)^r\Gamma(r+1/2)}8
       \frac{\Gamma(k+r+1)^2\Gamma(k+r+1/2)}
        {k!\,\Gamma(k+2r+3/2)^2}.
 \end{aligned}
$$
The first sum stops at $k=r$. We give two polynomial identities
certifying the telescoping, with the exact bivariate interpolation
check in [telescope.py](telescope.py).

## 2. The terminating sum

Write $c=1/2$, $t=(k-r-1)(k-r-c)$, $v=k+r-c$ and
$S_k=A_{r+1,k}/((k+r+c)v)$. In each of the next two
calculations use $D,q,N$ evaluated at $r$. Set
$$
 \begin{aligned}
  L&=t v,\qquad R=k^3,\\
  E&=D\cdot(k+r+c)v r(r+1)-q t v r-N t(k-r)(k-r+c).
 \end{aligned}
$$
Then $R(k+1) S_{k+1}=L(k) S_k$, writing the argument
$k$ of the polynomials explicitly here. Also $E S_k$ is
$r(r+1)$ times the left side of (22) on the summands $A$,
including the two last indices where shorter sums have stopped.
There is a polynomial $P(r,k)$ of bidegree at most $(7,2)$
satisfying
$$
            L(r,k)P(r,k+1)-R(r,k)P(r,k)=E(r,k).                     \tag{23}
$$
Thus $E S_k$ telescopes as the forward difference of $R P S_k$.
It sums to zero since $R(r,0)=0$ and the sequence terminates.

## 3. The positive series with global sign

Now let
$$
 \begin{aligned}
  a&=(k+r)^2(k+r-c),\qquad b=(k+r+1)^2(k+r+c),\\
  w_j&=(k+2r-c+j)^2,\qquad
  S_k=B_{r-1,k}/(w_0 w_1 w_2 w_3),\\
  L&=a,\qquad R=k w_3,\\
  E&=D\cdot(r-c)(r+c) a b+q\cdot(r-c)a w_2 w_3-N w_0 w_1 w_2 w_3 .
 \end{aligned}
$$
The gamma recurrence gives $R(k+1)S_{k+1}=L(k)S_k$.
The first shift ratio $B_{r,k}/B_{r-1,k}$ is
$-(r-c)a/(w_0 w_1)$ and the next is
$-(r+c)b/(w_2 w_3)$. Thus $E S_k$ is precisely the left
side of (22) on these summands. Identity (23) now holds for
a polynomial of bidegree at most $(11,6)$. The forward
difference again starts at zero. At infinity
$B_{r-1,k}=O_r(k^{-r-1/2})$, so $R P S_k=O_r(k^{-r+1/2})$
tends to zero for $r\ge1$. This proves (22) given the two
identities.

## 4. Exact finite polynomial check

For bidegree $(a_0,b_0)$ as above the following specifies
the certificate independently of a symbolic summation routine.

1. At each $r=4,\ldots,4+a_0$ compute values of $P(r,k+1)$
   for $0\le k\le b_0$ from (23) by division by $L(r,k)$.
   These divisors are nonzero. At $k=0$ the coefficient of
   $P(r,0)$ vanishes.
2. Interpolate that rectangle on the $r$ nodes just used and
   $k=1,\ldots,b_0+1$. This defines one polynomial $P$ over
   $\mathbb Q$ of the stated bidegree.
3. Substitute into (23) at every integer point of
   $[0,a_0+3]\times[0,b_0+3]$. The [exact replay](output.txt)
   finds zero residual throughout. Both sides have degree at
   most $a_0+3$ in $r$ and $b_0+3$ in $k$, as seen from the
   displayed products. Univariate interpolation in each variable
   therefore proves (23) identically.

This finite identity certificate involves no assumption on the
irrationality or algebraic degree of either period.
