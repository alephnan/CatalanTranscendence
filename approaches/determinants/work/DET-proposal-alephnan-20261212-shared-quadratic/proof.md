# A quadratic at the real and dyadic Catalan values

## 1. Rate check

Write $G=L(2,\chi_{-4})$, with $\chi_{-4}$ the nontrivial primitive
character modulo four. Put
$$
 c_k=4^{-k}\binom{2k}{k},\qquad
 \eta=\frac12\sum_{k\ge0}\frac{1}{(2k+1)^2 c_k}\ \in\mathbb Q_2.
$$
The same series in $\mathbb R$ gives $G$. These are two different
completions of the **same rational series**, with no algebraic
relation presumed. We ask whether they can be roots of a common
nonzero polynomial over $\mathbb Q$ of degree at most two.

Use $n=4a$, $a\ge1$, and a rational determinant $\Delta_n$ of
degree at most $n$. Let $P_n=\epsilon_n d_n\Delta_n$ be its
primitive positive-leading multiple, with $d_n>0$ rational
and $\epsilon_n=\pm1$. The common quadratic test needs a
nonzero resultant and
$$
  \limsup_{4\mid n,\ n\to\infty}
  n^{-2}\log\left(|P_n(G)|\,\|P_n\|_1\,|P_n(\eta)|_2\right)<0.       \tag{1}
$$
Here $\|\,\|_1$ is the sum of absolute coefficients, and
$\nu=\nu_2$, $|2|_2=1/2$. Write $\log0=-\infty$.
The two conjugate evaluations and the leading coefficient
of the proposed quadratic are included in §3.

The design splits $2a$ negative integer nodes between the two
sides of a Löwner determinant, each also using $3a$ nonnegative
nodes. Its estimates, in natural logarithms per $n^2$ up to $o(1)$,
are as follows. A valuation column is in base-two units.

| Quantity | Bound | Argument |
| --- | ---: | --- |
| $\log\lvert\Delta_n(G)\rvert/n^2$ | $\le-D$ | [Real estimate](analytic.md) |
| $\log\lVert\Delta_n\rVert_1/n^2$ | $\le U$ | [Coefficient estimate](analytic.md) |
| $\nu(\Delta_n(\eta))/n^2$ | $5+o(1)$, finite | [Dyadic evaluation](dyadic.md) |
| $\nu(d_n)/n^2$ | $\le1/24$ | [All coefficients](dyadic.md) |
| $\sum_{p>2}v_p(d_n)\log p/n^2$ | $\le\Lambda$ | [Odd primes](odd.md) |

More explicitly,
$$
\begin{aligned}
 D&=\tfrac1{16}\log2+\tfrac{27}{32}\log(9/2)
      +\tfrac{25}{32}\log(6/5)-\tfrac3{16}\log(4/3)
        =1.4008853299\ldots,\\
 U&=-\tfrac14\log2,\qquad \Lambda=197/96+(5/8)\log 2.
\end{aligned}
$$
The multiplier $d_n$ occurs twice in the real factors and
once inversely at two. Hence (1) is bounded above by
$$
        2\Lambda + U-D-(5-1/24)\log2
                    < -0.04042625 .                                  \tag{2}
$$
The full content is allowed in this comparison. In particular
a common rational scale of all entries has to be accounted
for at both places.

These are [finite controls](controls.md) of the primitive
normalization. The last four columns use natural logarithms
divided by $n^2$, including both local factors in the last column.
The proof does not extrapolate the finite scores.

| $n$ | $\nu(P_n(\eta))$ | $d_n$ | $\lVert P_n\rVert_1$ | $\lvert P_n(G)\rvert$ | (1) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 241 | 1.309800 | 1.466999 | 0.538131 | −0.605003 |
| 16 | 1098 | 1.773053 | 1.794180 | 0.717184 | −0.461588 |
| 24 | 2589 | 1.961702 | 1.928215 | 0.801449 | −0.385888 |

## 2. The two local specializations

**Theorem (proved here, rung none).** No nonzero polynomial
in $\mathbb Q[X]$ of degree at most two vanishes at both the
real $G$ and the dyadic $\eta$. In particular, if $G$ has
quadratic minimal polynomial $F$, then $F(\eta)\ne0$.

For each nonnegative integer $i$ take $T_0=0$, $T'_0=4X$ and
define $T_{i+1},T'_{i+1}$ by the recurrence below and its
formal derivative in $z$ at $i$,
$$
 T(z+1)=\frac{2z+2}{2z+1}T(z)+\frac{2z+2}{(2z+1)^2}.                \tag{3}
$$
Also set $T_{-1}=1-2X$ and use (3) backwards for all
$z\le-2$ integral. No derivative at a negative index is required.
In increasing order put
$$
 I=\{-a,\ldots,3a-1\},\qquad
 J=\{-2a,\ldots,-a-1\}\cup\{0,\ldots,3a-1\}.
$$
Define
$$
 H_{ij}(X)=
 \begin{cases}
  (T_j-T_i)/(j-i), &i\ne j,\\
  T'_i,&i=j,
 \end{cases}
 \qquad
 \Delta_n(X)=\det(H_{ij}(X))_{i\in I,\,j\in J}.                     \tag{4}
$$
The entries are affine polynomials over $\mathbb Q$.

We verify their two evaluations. At $X=G$ in $\mathbb R$
and $X=\eta$ in $\mathbb Q_2$ the generating function is
$$
 T(z)=\sum_{k\ge0}\frac{1}{c_k}
          \left(\frac{1}{2k+1}-\frac{1}{2k+1+2z}\right).
$$
Over $\mathbb C$ the series converges normally off the negative
half-integer poles, since $1/c_k=O(\sqrt{k+1})$ by Stirling's formula.
At two it converges with its derivatives on the closed unit disk,
by $\nu(1/c_k)=2k-s_2(k)$ from the factorial valuation, where
$s_2$ counts binary ones. For each $k$ the corresponding term
of $(2z+1)T(z+1)-(2z+2)T(z)$ is
$$
 (2z+2)\left(\frac{1/c_k}{2k+1+2z}
                 -\frac{1/c_{k+1}}{2k+3+2z}\right).
$$
This telescopes in both fields. It proves (3), and its derivative
at $-1$ gives $T(-1)=1-T'(0)/2$.

The derivative at zero is $4\eta$ at two. To check the real
normalization, write
$$
 b_k=\frac{1}{(2k+1)c_k}=\int_0^1(1-v^2)^k\,dv.
$$
The beta integral follows by parts. Summing the geometric series
gives $\sum b_k y^{2k}=\arcsin(y)/(y\sqrt{1-y^2})$ for $0<y<1$.
Monotone integration, then $y=\sin t$ and integration by parts,
give
$$
 \frac{T'(0)}4=\frac12\int_0^{\pi/2}\frac{t}{\sin t}\,dt
      =-\int_0^1\frac{\log u}{1+u^2}\,du=G.
$$
Here $u=\tan(t/2)$ and the integrated geometric series is
absolutely summable. Thus in either of the indicated fields
$$
                H_{ij}(X)=
   2\sum_{k\ge0}\frac{1/c_k}{(2k+1+2i)(2k+1+2j)}.                 \tag{5}
$$
The distinct sets of negative indices avoid any need for a
second initial derivative there.

## 3. Exclusion

The dyadic computation shows $P_n(\eta)\ne0$ for every $n$.
First, $\eta$ cannot be rational. In fact
$$
 \log\big(\|P_n\|_1\,|P_n(\eta)|_2\big)
 \le (\Lambda+U-5\log2+o(1))n^2
$$
has strictly negative leading rate. If $\eta=b/f$ for fixed
integers $b,f$, $f\ne0$, applying $1\le |z|\,|z|_2$ to
the nonzero integer $z=f^n P_n(b/f)$ contradicts this
inequality, since all factors incurred are at most $e^{O(n)}$.

Consequently any common polynomial as in the theorem would be a
scalar multiple of an irreducible quadratic $F\in\mathbb Z[X]$.
Write $A$ for its leading coefficient and $G^*$ and $\eta^*$
for the other roots in the respective fields. No $P_n$ has
a common factor with $F$, by the dyadic nonvanishing. Hence
$$
 Z_n=\operatorname{Res}(F,P_n)\in\mathbb Z\setminus\{0\},\quad
 Z_n=A^{\deg P_n}P_n(G)P_n(G^*)
     =A^{\deg P_n}P_n(\eta)P_n(\eta^*)
$$
with each expression read in its field. These identities follow
from the Sylvester determinant and the product formula for the
resultant. We have
$$
 |P_n(G^*)|\le\|P_n\|_1\max(1,|G^*|)^n,\qquad
 |P_n(\eta^*)|_2\le\max(1,|\eta^*|_2)^n .
$$
It follows that
$$
 1\le |Z_n|\,|Z_n|_2
 \le e^{O_F(n)}\, |P_n(G)|\,\|P_n\|_1\,|P_n(\eta)|_2 .
$$
This contradicts (2). It completes the proof.

**Scope.** The conclusion rules out a shared polynomial of
degree two. The hypothesis that $G$ alone is quadratic would
supply only the real evaluation. The extra dyadic gain in (1)
then has no justification. Whether $G$ is quadratic, and the
degree of $\eta$ beyond irrationality, remain open here.
The [quantitative corollary](separation.md) allows the height
of the proposed common polynomial to grow.
