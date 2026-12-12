# The uncorrected primitive

Here $\mu=0$. Before substitution, (P1) gives
$F(x)=T(x)+T(h(x))-T(xh(x))$ for all rational $H=a/b\ge0$
in lowest terms. In particular $H=0$ gives $2T(x)-T(x^2)$.
We give the cost for a full rectangle of columns
$t^j Y^k$, $0\le j<N$, $0\le k\le m$, with $m\ge1$ fixed.
All arithmetic estimates already allow removal of row content.

## 1. The pole of order two and the earlier simple pole

At zero, the coefficients of $F$ are obtained from the series for
$T(x)=\sum\chi_{-4}(j)x^j/j^2$, summing over $j\ge1$.
Outside finitely many primes the argument maps are integral series
of positive order. Below index $p^2$ the valuation is at least $-2$.
The first pole is double at $p$, since the order-$p$ coefficient
times $p^2$ reduces to $\chi_{-4}(p)(1+(H+1)^p)$, a unit outside
a fixed finite set.

For the other center write $y=x-1$ and $f(y)=F(1+y)-G$.
Use the expression (P2) for $F'$, now
$$
 rU+sV,\quad r=1/x,\quad s=1/(x(1+Hx)),\quad
 U=\arctan x-\arctan w,\quad V=\arctan h-\arctan w .
$$
The letters $U,V$ in this section denote local functions, not
support points. They vanish at $y=0$, with rational derivatives
$$
                    U'(1)=-1/(2(1+H)),\qquad V'(1)=-1/2
$$
in the $x$ variable at $x=1$. For all sufficiently large odd $p$,
writing $U_j,V_j$ for their coefficients at this center, we have
$$
 p U_p\equiv\chi_{-4}(p)U'(1),\qquad
 p V_p\equiv\chi_{-4}(p)V'(1)\pmod p .                              \tag{D1}
$$
Indeed write each arctangent of an argument $q$ as
$(2i)^{-1}(\log(1+iq)-\log(1-iq))$ up to a constant, and
differentiate. For a rational function $P$ with nonzero finite
constant coefficient, the coefficient of $y^{p-1}$ in $P'/P$
is congruent to its constant coefficient raised to $p$. This follows
by factoring $P$ into a constant and powers of $1-\lambda y$
and reducing the sums of $-\lambda^p$ with their integer
multiplicities. Omit primes dividing fixed denominators. The factor
$1/(2i)$ changes by $\chi_{-4}(p)$ under Frobenius. This proves
(D1), including inert primes.

Except at multiples of $p$, the $U_j,V_j$ are integral for
$j<p^2$, since their derivatives are integral series at such
primes. All coefficients in that range have valuation at least $-1$.
For $r,s$, the order $p-1$ coefficients reduce to their respective
constants 1 and $1/(1+H)$, by the two geometric series in
$s=1/x-H/(1+Hx)$. This also holds for $H=0$.

It follows that $f_j$ below $p^2$ have valuation at least $-2$.
There is no pole below $p$, and no double pole below $2p$.
At order $p$ of $f'$ the only possible nonintegral terms come
from $U_p,V_p$. At order $2p-1$ they are again the only ones.
After multiplication by $p$, both coefficients therefore reduce to
$-\chi_{-4}(p)/(1+H)$, a unit. Hence
$$
                          v_p(f_{p+1})=-1,\qquad v_p(f_{2p})=-2 .    \tag{D2}
$$

## 2. A lower bound for every Taylor row after substitution

Write $e_c$ for the fixed local degree of $\varphi$ at $c$ as in
[the pullback argument](pullback.md). Off a fixed finite set of
primes its Taylor coefficients are integral, with a unit as its
first nonconstant coefficient. This holds at every place over
those primes by the fixed denominators of a rational function.
In the composite germ the first double pole then occurs at
$e_0p$ and $2e_1p$, respectively. All preceding terms can supply
at most simple poles, and that first double pole has a unique
contribution of valuation $-2$. At 1 the first simple pole occurs
at $e_1p$ or $e_1(p+1)$, according to whether $f_p$ has a simple
pole or is integral. Only the leading coefficient of the
substitution multiplies the first polar contribution.

Fix a translation at each mark, with the translates in a fixed
number field. The column span over local integers contains
$(t-c)^j (Y-\beta)^k$ for $j<N,\ k\le m$ whenever the translation
$\beta$ is integral there. This holds outside finitely many primes.
After subtracting $\beta$ the germ has zero constant coefficient.

Let $\ell$ be a row index, from 0 through at most $(m+1)N$.
Ignore primes $p\le\sqrt{2(m+1)N}$ for the moment. At center
$c$ put $d=e_0$ for $c=0$ and $d=2e_1$ for $c=1$. For an integer
$k\in[1,m]$ with $dkp\le\ell$, the coefficient at $dkp$ in the
$k$th power has valuation exactly $-2k$. Indeed each factor
can contribute at most a double pole, and using its first
double pole in all factors is the unique term attaining this
valuation at that index. We can move it to index $\ell$ if
$0\le\ell-dkp<N$.

For a given prime take $k=\min(m,\lfloor\ell/(dp)\rfloor)$.
Count the interval
$$
 \max\left(0,\frac{\ell-N}{dk},\frac{\ell}{d(k+1)}\right)
                  <p\le\frac{\ell}{dk}
$$
for each $1\le k<m$, dropping the last lower bound at $k=m$.
The intervals are disjoint. Summing the widths times $2k$ gives
$$
                          \frac2d\sum_{k=1}^m\min(N,\ell/k) .       \tag{D3}
$$
The $k=m$ interval supplies the term $\min(N,\ell)$.
The [prime number theorem, (1.1)–(1.2)][pnt] in the form $\sum_{p\le x}\log p=x+o(x)$
turns (D3) into a lower bound with additive error $o(N)$ on the
finite log norm of this row, uniformly in $\ell$. This uniformity
follows by splitting the range at a large fixed constant and
using the prime number theorem beyond it, since all arguments
are $O_m(N)$. The omitted small primes have total log $o(N)$
at these bounded multiplicities. The finitely many excluded
primes due to the field and translations are harmless as well.
At all places, possible **negative** local row costs are covered
by (P3), with unit constants outside a fixed finite set and
$M_{v,c}=1$ there. We include the contributions of the fixed
places separately below.

If $m=1$ count the earlier simple pole at $c=1$ also, for
$\ell/(2e_1)<p\le \ell/e_1-1$. Here $\ell\le2N$, so the shift
from either $e_1p$ or $e_1(p+1)$ to $\ell$ is between $0$ and
$N-1$. These primes have not occurred in (D3). They give another
$\ell/(2e_1)+o(N)$.

At the fixed finite places use (P3) and (P4) on a finite set
including all places with $M_{v,c}\ne1$ and all exceptions to
the unit constants in (P3). It is disjoint from the counted
intervals for $N$ sufficiently large, by the cutoff on $p$.
Thus these fixed contributions may be added with their signs.

Write $x_0,x_1$ for the respective numbers of rows divided
by $N$ on one matched pair of translates, with zero for an
absent mark. Define
$$
       A_m(x)=\sum_{j=1}^m\frac{x^2-(x-j)_+^2}{j}.
$$
Summing the row bounds, twice their total cost divided by $N^2$
is at least
$$
 \frac{2A_m(x_0)}{e_0}+\frac{A_m(x_1)+{\bf1}_{m=1}x_1^2/2}{e_1}
                +\sum_c\Lambda_c x_c^2+o(1).                         \tag{D4}
$$
Indeed summing $\min(N,\ell/j)$ in (D3) gives the corresponding
term of $N^2 A_m(x_c)/2$ up to $O(N)$. The bounds are separate
per mark, so they permit rematching at every infinite place.
By (A3) and (A4) of [the pullback proof](pullback.md) the terms
involving the leading coefficients cancel after averaging, just
as in the corrected case. For the identity substitution
$\Lambda_0\ge0$ by the singularity at $i$, while
$\Lambda_1\ge D=\log(a+b)+\tfrac12\log 2$ by (A2a) or by using
the reciprocal moduli at that mark directly.

## 3. The sharper original-coordinate comparison

In this section only, use the identity substitution.

If an injective holomorphic disk map sends zero to $c$ with
derivative modulus $r_c$, omitting distinct $z_1,z_2$, then
$$
 r_c\le\frac4{|1/(z_1-c)-1/(z_2-c)|}.
$$
Postcompose with $(z-c)/(1-(z-c)/(z_1-c))$ and use the Koebe
quarter theorem at the omitted image of $z_2$. For a joint
chart write $g$ for the negative log pseudohyperbolic distance.
The growth theorem at either center gives
$$
             1\le r_c e^{-g}/(1-e^{-g})^2,\qquad
             4\sinh^2(g/2)\le r_c.                                \tag{D5}
$$
Here the two points are at Euclidean distance one.

For completeness, the normalized univalent function
$u(z)=z+a_2 z^2+\cdots$ has $|a_2|\le2$. Indeed
$1/\sqrt{u(z^{-2})}$ on $|z|>1$ has an odd branch
$z-a_2/(2z)+\cdots$ there. It is injective by squaring, using
oddness to separate opposite points. For an injective exterior
map $z+b_0+\sum_{j\ge1} b_j z^{-j}$, integrate
$\bar w\,dw/(2i)$ around the image of $|z|=r>1$ in positive
orientation. The enclosed area is
$\pi(r^2-\sum_{j\ge1}j|b_j|^2r^{-2j})\ge0$. Letting $r$ decrease
to one gives the coefficient bound. For any omitted value $a$
apply this to $u/(1-u/a)$ to get $|1/a|\le4$. After precomposition
with $(z+t)/(1+\bar t z)$ and normalization, the coefficient bound
gives $|(1-|t|^2)u''(t)/(2u'(t))-\bar t|\le2$. Integrating the
radial upper bound on the derivative of $\log |u'|$ gives
$|u'(t)|\le(1+|t|)/(1-|t|)^3$. Radial integration gives (D5).
For comparison, the quarter theorem with this normalization is
[Lawler, Corollary 1.7.8][koebe].

Denote upper bounds for $\log r_0,\log r_1-D,g$ by $a_0,a_1,b_*$.
For single marks use just their respective radius bounds. The
following choices work by the singularities in [§2](poles.md).

| Case | $a_0$ | $a_1$ | $b_*$ |
| --- | ---: | ---: | ---: |
| $H=0$ | .70 | .17 | 1.22 |
| $H=1$ | 0 | .36 | 1 |
| $a+b\ge3$ | .70 | −.05 | 1.32 |

In all cases use $\pm i$ at zero to obtain $r_0\le2$, and
$r_1\le4$ at one. For $H=0$ the two omitted points
$e^{\pm i\pi/4}$ give $r_1\le4/(1+\sqrt2)$. For $H=1$ the
two preimages of $\pm i$ under $h$ give $r_0\le1$.
Apply (D5) from the smaller radius and use the stated $D$.
The constants are bounded with rational arithmetic in the replay.

## 4. All power cutoffs and allocations

For general $\varphi$ use $a_0,a_1,b_*$ as upper bounds for
$\log R_0-D_0,\log R_1-D_1,g$ on the universal cover. Use the
following table as justified in [the covering calculation for
the uncorrected family](bare.md).

| $a+b$ | $a_0$ | $a_1$ | $b_*$ |
| --- | ---: | ---: | ---: |
| 1 | .960 | .706 | .882 |
| 2 through 8 | .45 | .43 | 1.20 |
| At least 9 | −.34 | −.175 | 1.94 |

Let $\delta=1/100$ for this table and $\delta=2/25$ for §3.


For $x,y\ge0$ and $x+y\le m+1$ we claim
$$
 2A_m(x)+A_m(y)+{\bf1}_{m=1}y^2/2
       -a_0x^2-a_1y^2-2b_*xy
                    \ \ge\ \delta(x^2+y^2).                  \tag{D6}
$$
By homogeneity of the quadratic terms and monotonic decrease of
$A_m(x)/x^2$ for $x>0$ (in the weak sense), it suffices to take
$x+y=m+1$. Only $m=1,2,3,4$ need checking. In fact for $m\ge5$
and $0\le z\le1$,
$$
 \frac{A_m((m+1)z)}{(m+1)^2}=
 \frac1{m+1}\sum_{j=1}^m f_z\!\left(\frac j{m+1}\right)
 \ge \frac{A_2(3z)}9,
 \quad f_z(t)=\frac{z^2-(z-t)_+^2}{t}.
$$
The function is decreasing and convex, being $2z-t$ up to $z$
and $z^2/t$ thereafter. The sum dominates the integral from
$1/(m+1)$ to 1. This integral covers $[1/6,1/2]$ and $[1/2,5/6]$.
Their midpoint lower bounds give the assertion. For the four
remaining $m$, subtract the right side of (D6), put $y=m+1-x$
and minimize the resulting quadratic separately on each of the
$m+1$ unit intervals in $x$. [The replay](replay.py) checks both
endpoints and every interior stationary minimum over the rationals.
This proves (D6) including unequal allocations. For a general
substitution put
$$
 B_0(x)=2A_m(x)-a_0x^2,\qquad
 B_1(y)=A_m(y)+({\bf1}_{m=1}/2-a_1)y^2 .
$$
By (D6) on the axes, $B_0(x)\ge\delta x^2$ and
$B_1(y)\ge\delta y^2$. The sharper form of (A4) gives
$g_\Omega\le b_*/E$ for $E=\max(e_0,e_1)$. Hence the lower
bound on twice the excess per $N^2$, up to $o(1)$, is
$$
 \frac{B_0(x)}{e_0}+\frac{B_1(y)}{e_1}-\frac{2b_*xy}E
 \ \ge\ \delta\left(\frac{x^2}{e_0}+\frac{y^2}{e_1}\right).
$$
To see this, use (D6) divided by $E$ and the two axis inequalities
times the nonnegative differences $1/e_c-1/E$. This proves the
claimed strict deficit in both cases.

[koebe]: https://www.math.uchicago.edu/~lawler/bookmaster.pdf#page=44

[pnt]: https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf#page=2
