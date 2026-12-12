# Prime squares in the primitive normalization

We prove [(2)](proof.md). A prime square may disappear in both Gaussian
coordinates. For example at $n=404$, $p=617$ each double pole of $\mathcal R(P_n)$ drops to a simple one.
We count failed primes with their weights.

## 1. The high coefficients

For an odd prime $n+J<p<2n$ work in
$\mathbb F_p[i]=\mathbb F_p[X]/(X^2+1)$, keeping both
coordinates in the split case as well. Real part means constant
coordinate. All formulas involving inverses of Gaussian constants
here have denominators that are units for sufficiently large $p$.

First write $m=n+j$, $e=p-m$, $1\le e<p/2$.
There are polynomials $U,W$ of degree at most $e-1$ such that
$$
 P_m(y)=U(y)+y^p W(y),\qquad
 W(i)=\omega^{-e}\big[(i^p-1)-((-i)^p-1)I_e\big],
                                                               \tag{5}
$$
where
$$
 I_e=(1-x)^e\sum_{k=0}^{e-1}\binom{e+k-1}{k}x^k,\qquad x=1+i .
$$
Every identity in this section with $P_m$ or $W$ is modulo $p$.

Indeed write $V^{-e}=\sum_s\sum_{l=1}^e c_{s,l}(y-s)^{-l}$
for $s=1,i,-i$. All root differences are units. The coefficient
of $t^m$ in $V(y+t)^p V(y+t)^{-e}$ is
$$
 P_m=\sum_s H_s(y)\prod_{t'\ne s}(y^p-(t')^p),\qquad
 H_s=\sum_l(-1)^m\binom{l+m-1}{m}c_{s,l}(y-s)^{e-l}.
$$
Since $2m<2p$ and the three coefficient blocks are disjoint,
$\sum H_s=0$ and $W=\sum s^p H_s$. The term at $s=i$ gives
$H_i(i)=c_{i,e}=\omega^{-e}$ by $\binom{p-1}m=(-1)^m$.

For $s=-i$ the same expansion gives
$$
 H_s(i)=-(i-s)^p\operatorname{Res}_{y=s}
     \frac{dy}{V(y)^e(y-i)^{m+1}}
   =\operatorname{Res}_{y=s}
     \frac{dy}{(y-i)(y-s)^e(y-1)^e}.
$$
Here $(y-i)^p=(s-i)^p+(y-s)^p$ and $e<p$. Substitute
$u=(y-s)/(1-s)$, so $i$ goes to $x$. Dividing by $H_i(i)$
now gives
$$
 [x(x-1)]^e\operatorname{Res}_{u=0}
           \frac{du}{(u-x)u^e(u-1)^e}=-I_e .
$$
This proves (5) after eliminating $H_1$.

For all large $n$, multiplication by $A_j(n,y)$ preserves the
two disjoint blocks, since $e-1+\deg_y A_j<p$. In the inner
sum in [(4)](proof.md) the only possible multiple of $p$ in
a nonzero coefficient modulo $p$ is $k=p$. In fact we may
restrict to $p>n+C$ for a fixed $C$ larger than $J$ and
$2J+\max\deg_y A_j$, giving $\deg M_n<2p$ over the integers.
The discarded interval costs $O(\log n)$ in prime weight.
We get, with $d=p-n$,
$$
 p^2\mathcal R(M_n)\equiv
 2\omega^{-d}\sum_{j=0}^J \omega^j A_j(n,i)
   \big[(i^p-1)-((-i)^p-1)I_{d-j}\big]\pmod p .                \tag{6}
$$
In particular only evaluation at $i$ enters for each multiplier.

## 2. Reduction to two real coordinates

Over $\mathbb Q(i)$ the binomial sums satisfy
$$
 I_{d+1}-I_d=C_0 t_d,\qquad
 C_0=-2i-1,\quad \zeta=1-i,\quad
 t_d=\binom{2d-1}{d}\zeta^d,\qquad
 \frac{t_{d+1}}{t_d}=4\zeta\frac{d+1/2}{d+1}.                  \tag{7}
$$
For the difference, put $u=1-x$. The defining polynomial in $u$
has derivative $(2d-1)\binom{2d-2}{d-1}u^{d-1}(1-u)^{d-1}$
by telescoping. Differentiating
$(2u-1)\binom{2d-1}{d}[u(1-u)]^d$ gives the difference
of two successive derivatives and both sides vanish at zero.
Setting $u=-i$ proves (7).

Fix $p\bmod 4$ and $d\bmod 8$. Replace $n$ by $-d$ in
polynomials modulo $p$. Put
$$
 \delta=\frac{i^p-1}{(-i)^p-1},\qquad
 Y_d=(\operatorname{Re}(I_d-\delta),\operatorname{Im}(I_d-\delta)).
$$
For $d\equiv a\bmod8$, $0\le a<8$, write
$t_d=\zeta^a T_d$ with $T_d$ rational and nonzero modulo $p$.
This is possible since $\zeta^8$ is a power of two and $2d<p$.
Also $\omega^{-d}$ is $\omega^{-a}$ times a rational unit.
Consequently vanishing of the real part in (6) is equivalent to
$$
             b(d)\cdot Y_d+r(d)T_d=0\pmod p,                   \tag{8}
$$
where $b(D)$ is a nonzero two-coordinate polynomial over
$\mathbb Q$ and $r(D)$ a fixed rational function. Indeed the
functional on $Y_d$ is real part after multiplication by
$-2\omega^{-a}((-i)^p-1)B(-d)$. For each $j$ use
$I_{d-j}=I_d-C_0\sum_{l=1}^j t_{d-l}$ and express $t_{d-l}/t_d$
by (7). This gives $r$, independent of $p$ within the chosen
classes. Its denominators from (7) are units in the given
range. Clear denominators in both $b$ and $r$ from now on,
so both are integral polynomials. If the coefficients of $B$
are on one rational line, then $b(D)=b_0 f(D)$ for a fixed
nonzero vector $b_0$ and polynomial $f$.

## 3. A gap estimate allowing polynomial weights

We show that (8) has $O(p^{3/4})$ hits in its range and residue
class, improved to $O(p^{2/3})$ in the one-line case. The
polynomials are fixed throughout. The proof allows cancellations
between the two coordinates and the last term in (8).

For a shift $h$ divisible by eight put
$$
 M_j(D)=(4\zeta)^j\prod_{l=0}^{j-1}\frac{D+l+1/2}{D+l+1},
 \qquad
 S_h(D)=\operatorname{vec}\left(C_0\zeta^a\sum_{j=0}^{h-1}M_j(D)\right),
$$
where $\operatorname{vec}$ uses the real and imaginary
coordinates of the coefficients. Then $M_h$ is rational over
$\mathbb Q$, $Y_{d+h}=Y_d+S_h(d)T_d$, $T_{d+h}=M_h(d)T_d$.
A hit at $d+h$ therefore annihilates the nonzero column
$(Y_d,T_d)^{\mathsf T}$ by the row
$$
 E_h(D)=\big(b(D+h),\ b(D+h)\cdot S_h(D)+r(D+h)M_h(D)\big)
                                                               \tag{9}
$$
at $D=d$. A common denominator divides
$\prod_{j=1}^h(D+j)$ up to powers of two, so the cleared
degree is $O(h+1)$. In the one-line case replace the first
two entries by $f(D+h)$ and the first two unknowns by
$b_0\cdot Y_d$.

Here is a uniform nonvanishing test for the determinants of
these rows. At $D_s=-1/2-s$ for an integer $s\ge0$ and $h>s$,
we have $M_h(D_s)=0$ and $S_h(D_s)=U_s$ independent of $h$,
where
$$
 U_s=\operatorname{vec}\left(C_0\zeta^a
    \sum_{j=0}^s(4\zeta)^j
       \prod_{l=0}^{j-1}\frac{s-l}{s-l-1/2}\right).
$$
There are arbitrarily many fixed $s$ with
$$
                 r(D_s)-b(D_s)\cdot U_s\ne0 .                 \tag{10}
$$
Indeed let $v$ be the leading vector of $b$. Choose $s\bmod8$
to maximize the absolute projection on $v$ of the unit phases
of $C_0\zeta^{a+s}$. This maximum is positive. For these $s$
the projection of the last summand on $b(D_s)$ has magnitude
at least half the maximum for $v$, times $|D_s|^{\deg b}$
and the magnitude of the summand, for all large $s$. The earlier
summands have projected magnitudes in sum bounded by
$(1+o(1))/(4\sqrt2-1)$ times the same quantity with the
full maximum, since each successive magnitude increases by at
least $4\sqrt2$. Thus the projected sum grows exponentially
on this progression, proving (10).

Choose more than $2\max\deg b+2$ such witnesses, and fix $H$
larger than all their indices. For sufficiently large primes
they stay distinct and satisfy (10) modulo $p$. Suppose
$H\le h<k\le p^{1/3}$ are admissible shifts. At $D_s$ the
determinant of $E_0,E_h,E_k$ is, up to sign,
$$
 [r(D_s)-b(D_s)\cdot U_s]\det(b(D_s+h),b(D_s+k)).
$$
All denominators here are units, since $s$ is fixed and
$k\le p^{1/3}$. If the two polynomials in $b$ are linearly
independent over $\mathbb Q$, they remain so modulo all
large primes by a fixed nonzero minor. Their ratio cannot
have a nonzero additive period in $\mathbb F_p$ as a rational
function. A finite pole over the algebraic closure would give
$p$ poles, and a nonconstant polynomial of degree below $p$
has a nonzero difference under a nonzero translation. Thus
the last determinant is a nonzero polynomial in $D_s$ of
degree at most $2\max\deg b$. Some witness makes it nonzero.
In the one-line case use just $E_0,E_h$. The last factor is
$f(D_s+h)$ up to sign, again nonzero at some witness.
This proves nonvanishing of the cleared determinant in either case.

Retain the first hit of each successive group of $H$ hits in
increasing order, so retained gaps are at least $H$. For three
successive retained hits of span at most $K=\lfloor p^{1/4}\rfloor$
there are $O(K^2)$ choices of $h,k$ and at most $O(K)$
initial $d$ per choice by (9). The number of longer spans is
$O(p/K)$ by summing lengths, counting each gap at most twice.
This proves the $O(p^{3/4})$ assertion. For one line take pairs,
$K=\lfloor p^{1/3}\rfloor$ and $O(K^2+p/K)$ instead.
Restoring the fixed factor $H$ and the residue classes changes
only constants.

## 4. Primitive cost

Write $\gamma=3/4$ or $2/3$ as applicable. Over $X/2<n\le X$
the total log weight of failed primes from (8), summed over $n$,
is at most
$$
 O\left(\sum_{p\le2X}p^\gamma\log p\right)=O(X^{1+\gamma}).
$$
Here we used the [prime number theorem](scope.md). Except for
$O_\epsilon(X^\gamma)$ indices, the failed weight is at most
$\epsilon n/4$. For each other prime in our range the rational
slot has a double pole, so $p^2$ divides the numerator of $h_n$.
The prime log weight before exclusions is $n+o(n)$. The
denominator of $h_n$ divides the absolute value of a nonzero
target slot after multiplication by eight, which is at most
$O(|\omega|^n n^{O(1)})$. This upper bound permits arbitrary
content at all remaining primes. Summing the dyadic estimates
proves (2).
