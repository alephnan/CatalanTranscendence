# Dyadic roots of signed Catalan determinants

## 1. Rate check and decision

Put $c_k=4^{-k}\binom{2k}{k}$ and
$$
 G=L(2,\chi_{-4})=\sum_{k\ge0}\frac{(-1)^k}{(2k+1)^2},
 \qquad
 \eta=\frac12\sum_{k\ge0}\frac{1}{(2k+1)^2 c_k}\in\mathbb Q_2 .
$$
Here $\chi_{-4}$ is the primitive character modulo four.
Write $\nu=\nu_2$, $\nu(2)=1$, $\nu(0)=+\infty$.
The two completions need no compatibility assumption.

For the [signed grid of #163](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/proof.md)
take $n=4a$, $a\ge1$, with increasing lists of integers
$$
 I=[-a,3a-1],\qquad J=[-2a,-a-1]\cup[0,3a-1].
$$
Use the raw determinant $\Delta_n$ from (1)–(2) below. Let
$P_n=\epsilon_n d_n\Delta_n$ be primitive in $\mathbb Z[X]$
with positive leading coefficient, $\epsilon_n\in\{-1,1\}$,
$d_n>0$ rational. We test two separate requirements.

1. **Fixed-factor avoidance, proved here.** We seek an unbounded
   sequence on which every fixed nonzero polynomial over a number
   field eventually has nonzero resultant with $P_n$. The threshold
   used here is an expanding gap in $\nu(\rho-\eta)$ about zero,
   for all roots $\rho$ of $P_n$, with $\eta$ itself excluded.
   At $n=12\cdot2^j$ the adjacent distance valuations are exactly
   $j-2$ and $-12-5j$. The [rank consequences](applications.md#1-scalar-polynomials-and-orbits)
   include invertibility for every fixed nonzero scalar polynomial
   in the corresponding rational matrix along this sequence.
   At every signed size, [polynomial node weights](operators.md)
   of degree $d$ on powers through $h$ cost nullity at most
   $(h+1)d+h$ for a nontrivial combination, in either order.
2. **Cost for the real target.** The absolute quadratic test needs
   a nonzero resultant and a negative leading rate for
   $\log(|P_n(G)|\,\|P_n\|_1)$, where $\|P\|_1$ sums the absolute
   coefficients. The leading coefficient of $P_n$ has valuation
   $(1/24+o(1))n^2$, and $\nu(\operatorname{disc}P_n)
   =(37/12+o(1))n^3$. This gives the unconditional bound
   $\log\|P_n\|_1\ge((37/24)\log2-o(1))n^2$.
   **Conditional on** $\log|\Delta_n(G)|\ge-(1.401+o(1))n^2$,
   the real score therefore has lower rate at least
   $(37/12)\log2-1.401>0.7362$.
   For a fixed polynomial $F\in\mathbb Z[X]$ with $F(\eta)\ne0$,
   the valuation of the resultant is only $O_F(n)$ on the
   avoidance sequence. A root at $\eta$ contributes
   $(121/24+o(1))n^2$ per unit of multiplicity.
   The [cost calculation](applications.md#2-the-exact-resultant-at-two)
   keeps the same primitive polynomial at both places.

Here are [finite checks](checks.md). The first two valuations are
unscaled. The remaining columns divide by $n^2$ and use natural
logs. The odd cost is $\sum_{p>2}\nu_p(d_n)\log p$. The real
score uses the absolute upper endpoint of the enclosure.

| $n$ | $\nu(P_n(\eta))$ | $\nu(\operatorname{disc}P_n)$ | $\nu(d_n)/n^2$ | Odd cost | Log length | Real score | Real score with $\log\lvert P_n(\eta)\rvert_2$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 48 | 68 | .125000 | .480643 | .958515 | 1.236642 | −.842800 |
| 8 | 241 | 898 | .140625 | 1.212326 | 1.466999 | 2.005129 | −.605003 |
| 12 | 592 | 3608 | .125000 | 1.513379 | 1.672824 | 2.315920 | −.533685 |
| 16 | 1098 | 9380 | .132812 | 1.680994 | 1.794180 | 2.511364 | −.461588 |
| 24 | 2589 | 34478 | .105903 | 1.888296 | 1.928215 | 2.729664 | −.385888 |

The [leading coefficient](leading.md) also has an exact product
at every size, with signed real rate $-0.26670711\ldots$.
The local root theorem and the height lower bound do not assume
the real lower estimate. No algebraic degree of $G$ is excluded.

## 2. The general grid

Let $B,C$ be nonnegative integers with $B$ even and $n=B/2+C\ge1$.
Set $L=B+C$. Partition $[-B,-1]$ into two sets of $B/2$
integers each. Adjoin $[0,C-1]$ to each, obtaining $I,J$,
in increasing order. Empty intervals are allowed.
The signed grid above has $B=2a$, $C=3a$.

Start at $T_0=0$, $T'_0=4X$, $T_{-1}=1-2X$, and use
$$
             T(z+1)=\frac{2z+2}{2z+1}T(z)
                           +\frac{2z+2}{(2z+1)^2}.                 \tag{1}
$$
Iterate it and its formal derivative forward at nonnegative
integers, and iterate (1) alone backwards from $-1$.
Define the affine pencil
$$
 H(X)_{ij}=
 \begin{cases}
 (T_j-T_i)/(j-i),&i\ne j,\\
 T'_i,&i=j,
 \end{cases}
 \qquad
 H(X)=H_0+XH_1,\quad
 \Delta_n(X)=\det H(X).                                             \tag{2}
$$
The negative labels are disjoint, so no derivative there is used.
The recurrence gives
$$
 [X]T_i=0,\quad [X]T'_i=4/c_i\quad(i\ge0),
 \qquad [X]T_{-k}=-4k c_k\quad(k\ge1).                              \tag{3}
$$

For completeness the same series represents (2) at the two
periods, over the respective completions. Use
$$
 T(z)=\sum_{k\ge0} c_k^{-1}\left(\frac1{2k+1}
                         -\frac1{2k+1+2z}\right).
$$
The real series and its derivatives converge locally off the
negative half-integers since $c_k\ge1/(2\sqrt k)$ for $k\ge1$
by the consecutive ratio. Put
$$
 f(t)=\nu(t!)=t-s_2(t),\qquad w_t=\nu(1/c_t)=2t-s_2(t)=t+f(t)
$$
for $t\ge0$, with $s_2$ the binary digit sum. The first equality
for $f$ follows by summing $\lfloor t/2^j\rfloor$ for $j>0$.
Thus the dyadic series and derivatives converge on the closed
unit disk. In the difference
$(2z+1)T(z+1)-(2z+2)T(z)$ the summand telescopes as
$$
 (2z+2)\left(\frac{1}{c_k(2k+1+2z)}
                  -\frac{1}{c_{k+1}(2k+3+2z)}\right).
$$
This gives (1). Differentiating the difference at $-1$ gives
$T(-1)=1-T'(0)/2$. At two, $T'(0)=4\eta$ and $\nu(\eta)=-1$
from the first term.

For the real normalization, integration by parts gives
$1/((2k+1)c_k)=\int_0^1(1-v^2)^k\,dv$. Summing the geometric
series under that integral gives
$\sum_{k\ge0}y^{2k}/((2k+1)c_k)=
\arcsin(y)/(y\sqrt{1-y^2})$ for $0<y<1$.
Integrating in $y$ by monotone convergence, then taking $y=\sin t$,
gives
$$
 \frac{T'(0)}4=\frac12\int_0^{\pi/2}\frac{t}{\sin t}\,dt
       =-\int_0^1\frac{\log u}{1+u^2}\,du=G.
$$
The second step integrates by parts using $\log\tan(t/2)$ and
sets $u=\tan(t/2)$. The last step integrates the geometric series
with summable absolute integrals. Thus at $X=G$ over $\mathbb R$
and at $X=\eta$ over $\mathbb Q_2$,
$$
 H(X)_{ij}=\frac12\sum_{k\ge0}
             \frac{c_k^{-1}}{(k+1/2+i)(k+1/2+j)}.                    \tag{4}
$$
For $B=0$ this gives a positive definite real matrix at $G$,
since a nonzero linear combination of the rational functions
$1/(z+i)$ cannot vanish at all positive half-integers.
In that special case $H_1$ is positive diagonal, so all roots are
real and strictly below $G$. We use no sign assertion for the
signed grid.

## 3. Every Taylor valuation

For an increasing list $A$ let
$V(A)=\prod_{i<j,\ i,j\in A}(j-i)$ and $V_t=V([0,t-1])$,
with empty product one.

**Theorem.** For every general grid, put
$v_r=\nu([Y^r]\Delta_n(\eta+Y))$ for $0\le r\le n$, and
$m=n-r$. Then all those coefficients are nonzero and
$$
\begin{aligned}
 v_r={}&\nu V(I)+\nu V(J)+m(2m-1)
      +\sum_{k<m}(w_k+2f(k))\\
      &+\sum_{y<r}\big(2-B+y+f(y)-2f(L-1-y)\big).                  \tag{5}
\end{aligned}
$$
Each sum starts at zero. In particular $H_1$ is invertible.
With $u=n-1-r$, for $0\le r<n$, the $n$ distinct roots
$\rho_r$ all belong to $\mathbb Q_2$ and have
$$
 \lambda_r=\nu(\rho_r-\eta)=v_r-v_{r+1}
      =B-1-w_r+2f(L-1-r)+5u+3f(u).                                 \tag{6}
$$

**Proof.** To include the Taylor coefficients we place masses
at the integer nodes as well as the half-integers.
Let
$$
 Q(z)=\prod_{i\in I}(z+i)\prod_{j\in J}(z+j),
 \qquad e_p=\begin{cases}1,&p<0,\\2,&p\ge0.\end{cases}
$$
Here $-B\le p<C$ is a label, and $Q_p(z)=Q(z)/(z+p)^{e_p}$.
Put $\kappa_{-k}=4k c_k$ for $k>0$, $\kappa_i=4/c_i$
for $i\ge0$. For polynomials $D$ of degree at most $2n-2$
use the functional
$$
 \mathcal L_Y(D)=
 \sum_{k\ge0}\frac{D(k+1/2)}{2c_k Q(k+1/2)}
    +Y\sum_{p=-B}^{C-1}\frac{\kappa_p D(-p)}{Q_p(-p)}.             \tag{7}
$$
The first sum converges at two by the growth of $w_k$, and
$Q_p(-p)$ never vanishes. Write
$A_i(z)=\prod_{l\in I,\ l\ne i}(z+l)$ and define $B_j(z)$
using $J$ instead. Then
$$
                H(\eta+Y)_{ij}=\mathcal L_Y(A_i B_j).
$$
Indeed the first sum gives (4). For $i\ne j$,
$A_i B_j/Q=1/((z+i)(z+j))$. A nonnegative label contributes
zero to the second sum because at most one of the two copies
of its linear factor is removed. A negative $i$ contributes
$\kappa_i/(j-i)$ and a negative $j$ contributes
$\kappa_j/(i-j)$ before multiplication by $Y$. This also
works when both are negative, by (3). For $i=j$ both copies
of the common nonnegative label are removed and the contribution
is exactly $\kappa_i$.

Truncate the first sum in (7). By the Cauchy determinant
formula, the determinant of the evaluations $A_i(z_l)$
on $n$ points equals $V(I)V(z)$, first away from the zeros
of $\prod_{i\in I}(z+i)$ and then as a polynomial identity.
The same holds for $B_j$. Cauchy–Binet gives the coefficient
of $Y^r$ as a sum over sets of $r$ distinct integer atoms
and $m$ distinct half-integer atoms. Each term is
$V(I)V(J)V(z)^2$ times the product of their weights from (7)
with $Y$ removed.

For a half-integer atom $k+1/2$ the valuation of its weight
is $w_k-1+2n$. Each mixed pair contributes $-2$ from the
squared difference. For any increasing list of $m$ distinct
integers $K$, $V(K)/V_m$ is an integer, by the determinant
of $\binom{k}{j}$, $k\in K$, $0\le j<m$. As
$w_{k+1}-w_k=1+\nu(k+1)>0$, the unique minimizing list of
half-integer indices is $0,\ldots,m-1$. Including the mixed
pairs, its contribution is
$$
          m(2m-1)+\sum_{k<m}(w_k+2f(k)).
$$

At an integer atom $-p$ write $y=B+p$. The weight valuation is
$$
             \alpha_y=2-B+y-f(y)-2f(L-1-y).                        \tag{8}
$$
For $p\ge0$ the denominator valuation is
$f(B+p)+f(p)+2f(C-1-p)$ and the numerator valuation is
$2+w_p$. For $p=-k$ the denominator valuation is
$f(B-k)+2f(k+C-1)-f(k-1)$, and the numerator valuation is
$2+\nu(k)-w_k=2-k-f(k-1)$. These give (8) in both cases.

For $0\le y_0<\cdots<y_{r-1}<L$ minimize
$\sum_i\alpha_{y_i}+2\nu V(y)$. Define
$$
 d=\sum_i(y_i-i),\qquad
 R=\nu(V(y)/V_r),\qquad A=\sum_i(f(y_i)-f(i)).
$$
We have $R\ge0$ and
$$
 d!\,\frac{V(y)}{\prod_i y_i!}
     =d!\det\left(\frac1{(y_i-j)!}\right)_{0\le i,j<r}
     \ \in\mathbb Z,                                                \tag{9}
$$
where a negative factorial gives a zero entry.
Multiplication of each row by $y_i!$ leaves the monic falling
factorials. Each nonzero product in the determinant expansion
becomes a multinomial coefficient after multiplication by $d!$.
Since $\nu V_r=\sum_{i<r}f(i)$, (9) gives $A-R\le f(d)$.
The excess over the initial list $y_i=i$ is at least
$$
            d-A+2R\ \ge\ d-f(d)+R=s_2(d)+R .
$$
The omitted terms $2(f(L-1-i)-f(L-1-y_i))$ are nonnegative.
This is strict unless $d=0$, which forces the initial list.
Its contribution is the last sum in (5).

Consequently a single term has minimum valuation for every
sufficiently long truncation, including $r=0,n$. All other
terms cost at least one more power of two. Passing to the
convergent limit gives (5). In particular the coefficient of
$Y^n$ is nonzero, so the degree is exactly $n$.

Subtraction in (5) gives (6). Its right side strictly decreases
with $r$ since $w_r$ increases and the other variable terms
are nonincreasing. For a fixed $r<n$, substitute
$Y=2^{\lambda_r}Z$ and divide the polynomial by the power of
two equal to the minimum coefficient valuation after substitution.
Precisely indices $r,r+1$ attain that minimum. The scaled
polynomial is integral at two and reduces to $Z^r(1+Z)$.
Its simple residue root $1$ lifts to a unit in $\mathbb Z_2$.
Indeed at each modulus $2^t$, $t\ge1$, changing the unit by
$2^t$ toggles the next digit of the value because the derivative
is odd. This constructs a root with distance valuation
$\lambda_r$. The $n$ valuations are distinct, so these roots
are simple and exhaust the degree. This proves the theorem.

For any $\delta\in\mathbb Q_2$ with $\nu(\delta)>\lambda_0$,
$\Delta_n(\eta+\delta)/\Delta_n(\eta)$ is a dyadic unit by (5).
The strict threshold is sharp for guaranteed nonvanishing on
a ball, by $\rho_0$. For the signed grid $\lambda_0=11n+O(\log n)$.

## 4. Avoiding every fixed polynomial

For the signed grid let $t=2^j$, $a=3t$, $n=12t$, $q=11t$.
Equation (6) becomes
$$
 \lambda_r=11n-11-12r+s_2(r)
                     -2s_2(5a-1-r)-3s_2(n-1-r).                    \tag{10}
$$
In particular
$$
             \lambda_{q-1}=j-2,\qquad \lambda_q=-12-5j .            \tag{11}
$$
At $q-1$ the three digit sums are $j+2,1,1$ and at $q$ they
are $3,j+2,j$.

**Fixed-factor theorem.** For any number field $K$ and any
fixed $0\ne F\in K[X]$, for all sufficiently large $j$ we have
$\gcd(F,\Delta_{12\cdot 2^j})=1$ over $K$. The threshold in
$j$ may depend on $F$.

To prove it, take an embedding of $K$ in an algebraic closure
of $\mathbb Q_2$ and extend $\nu$ there. The finitely many
roots of $F$ different from $\eta$ have a bounded set of
distance valuations from $\eta$. None can occur eventually,
by strict decrease in (6) and (11). Equation (5) excludes
$\eta$ itself. This proves the assertion even if $F$ has
multiple roots or is constant. In particular, on this
subsequence $\Delta_n(G)$ is eventually nonzero unconditionally.
If $G$ is algebraic apply the assertion to its minimal polynomial.
Otherwise use that $\Delta_n$ is a nonzero rational polynomial.

The argument extends to every fixed pair $(B_0,C_0)$ as in §2,
with $n_0=B_0/2+C_0$. Scale $B,C,n$ by $6\cdot 2^j$ from
these initial values, allowing any partition of the negative
labels. In general (10) has $10n+2B$ in place of $11n$ and
$L$ in place of $5a$. If $B_0<n_0$, put
$q=(5n_0+B_0)2^j$. Then $n-q=(n_0-B_0)2^j$ and
$L-q=(n_0+2B_0)2^j$ are positive.
Using $s_2(h2^j-1)=s_2(h-1)+j$ for positive integers $h$,
we get $\lambda_{q-1}=j+O(1)$ and $\lambda_q=-5j+O(1)$.
If $B_0=n_0$, the same calculation at $q-1=n-1$ has
$n-q=0$, giving $\lambda_{n-1}=j+O(1)$. For $B_0>n_0$ the
smallest valuation already grows linearly by (6).
This proves the same fixed-factor theorem on each such ray.
