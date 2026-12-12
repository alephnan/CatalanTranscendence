# One explicit box at every size

In [the joint test](joint.md), $K_0=65536$ suffices for the
inner strip inclusion at **every** $N\ge3$. Here is a
finite and analytic proof. Only the two coordinate integrals
with densities $K/4,C/4$ are needed, so there is no slope
dependence.

## 1. A bound on consecutive homogeneous terms

Use §1 of [the filter estimate](analytic.md), with unnormalized
integration over both angles, and put
$$
     U_l(w)=w^l+w^{-l},\qquad
     M_j^*=\iint (16z(1+z))^h U_{m-1}(w).
$$
For $j\ge256$,
$$
   M_j^*\ge \frac{32^h W^{m-1}}{4j},\qquad
        M_{j+1}^*\le32 M_j^* .
$$
For the first bound use the two intervals of width $1/\sqrt j$
at $\pi/2$ and $w(z)\ge z W$, immediate from the formula for
$w$. The loss in the integrand is at most a factor four since
$(1-1/j)^{j-1}\ge e^{-1}$. For the second, increasing $j$
either increases $m$ by one, costing at most $W$, or increases
$h$ by one and decreases $m$ by one.

On $z<9/10$ we have $w<(94/100)W$, and the fraction of
$M_j^*$ there is at most
$$
    20j(94/100)^{3j/4-1}(9/10)^{j/8-1}<1/500 .
$$
This uses $\pi^2/4<5/2$, $U_{m-1}\le2w^{m-1}$ and
$16z(1+z)\le32z$. The last expression decreases, as seen by
differentiating its log, and the inequality at 256 follows by
integer powers. On $z\ge9/10$ one has
$$
     5.3<\frac{U_m}{U_{m-1}}\le W<35/6
$$
by $w>5.4$ and $m\ge192$. Thus the difference of this ratio
from $k_j$ has constant sign there and magnitude at least
$k_j/40$, considering $4\le k_j\le5$ and $k_j\ge6$ separately.
Everywhere its magnitude is at most $3k_j$. The entire positive
argument term in $a(P_j)$ has absolute integral at most
$5(1+k_j)4^h<k_j M_j^*/1000$ by the displayed lower bound.
These facts give
$$
   \frac{k_j M_j^*}{60}
       \le\frac{\pi^2}2 |A_j|\le4 k_j M_j^*.
$$
Indeed $(499/500)/40-3/500-1/1000>1/60$.
Consequently $A_j\ne0$ and $|A_{j+1}/A_j|\le9600$ for
$j\ge256$, using $k_{j+1}/k_j\le5/4$.
In (11) and its joint analogue, the digit bound
$10^4(j+1)^2$ now applies at each such index, also at the
starting index.

## 2. Uniform tails for both errors

For $j\ge256$ each error has magnitude at most
$$
                     10^6(j+1)2^{-j/2}.                             \tag{23}
$$
Use (8)–(9) with either density. On $0<s\le1$ the sum of
the two absolute real boundary values is at most $5/s^2$.
Indeed $b\ge s^2/4$, $b<1/2$ and
$K(t)\le\pi/(2\sqrt{1-t^2})$, $C(t)\le\pi/(2t)$ for real
$0<t<1$. In (9) first extract the exponential factor
$e^{(j-16)f(s)}\le2^{-(j-16)/2}$. The remaining factor is at
most $4^d(2s)^{2d+1}\le512s^3$, where
$d=h-(j-16)/8\in[1,2]$, since both frequencies are at least
$3(j-16)/4$. This bounds one vertical contribution, with
both endpoints included, by $1280\cdot 2^8\,2^{-j/2}$.

On the top segment $1/4<|t|,|1-t|<1.3$ and
$\Re t>-0.3$. Thus for $w=t^2$ or $1-t^2$,
$1/16\le |w|,|1-w|\le3$. For either of the principal integrals
with integrand $(1-w\sin^2\phi)^{-1/2}$ the absolute integral
is at most $100$. In the variable $y=\sin^2\phi$, within
$1/100$ of the endpoints $|1-wy|>1/32$ by the given bounds.
On the middle interval $d\phi/dy\le6$ and the absolute
integrand is at most $4|y-\Re(1/w)|^{-1/2}$. Integrating gives
the estimate since $\int_0^1 |y-a|^{-1/2}dy\le3$ for real $a$.
For $\Re t<0$, $C(t)$ uses $C(-t)$ plus a multiple of $K(t)$
of modulus two. In fact the coefficient $c$ of the logarithm
in §2 of the filter proof is $-2/\pi$, by taking
$t(1-t^2)K'(t)\to1$ at one in
$K(t)=C(t)(\tfrac12 c\log(1-t^2)+g(1-t^2))$.
Thus the two densities are each bounded by $100$ on top,
including the imaginary-axis crossing by continuity. Use
$\cosh1<2$ and $l\ge3j/4-1$ to bound that segment by
$200\pi e\,2^{-j/2}$. This proves (23) after summing the
two frequencies with their weights.

The combined digit bound times (23), summed from 256 on,
is bounded by
$$
       10^{10}\sum_{j\ge256}(j+1)^3 2^{-j/2}<1 .
$$
For example the ratio is less than $3/4$ and four times
the first term suffices.

## 3. Low degrees

The [replay](replay.py) verifies $A_j\ne0$ for $2\le j\le256$.
Write $J_j'$ for the joint jumps in (17). For $3\le j<256$
use the ceiling bound
$$
 W_j=\max\left(
 1+\lceil J_j'/2\rceil,\quad
 \left\lceil\frac{|A_{j+1}|J_{j+1}'}{2|A_j|}\right\rceil
                      +\lceil J_j'/2\rceil\right).
$$
It covers both starting and interior digits. The exact checks in
`uniform_limit` bound these by $4(j+1)^2$ and their weighted
sum against the larger absolute error at each index by 29.
After subtracting through degree three the residual satisfies
$|a'|\le 9\cdot20/2=90$ and $|b'|,|c'|\le90+1+1+29=121$
since $0<X,Y<1$. The three initial rows are
$(1,0,0),(0,1,1),(4,-2,-3)$. Solve with
$z_2=b'-c'$, $z_1=3b'-2c'$, $z_0=a'-4z_2$.
All three magnitudes are at most $1058$.
Together with the tail this proves the stated box bound.
