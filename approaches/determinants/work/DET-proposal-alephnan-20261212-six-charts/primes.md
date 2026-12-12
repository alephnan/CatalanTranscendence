# The odd-prime bound and the leading coefficient

We prove (5) of [the main proof](proof.md), including its divisor
of the leading coefficient. Throughout, $r$ is a positive integer.
In the table each tuple is a vector of slopes $(a,b,m,d,e)$, with
actual parameters $r(a,b,m,d,e)$ in [the formulas](forms.md).
Use $A=a-m,B=b-m,D=d-m,E=e-m,s=d+e-a-b-m$ for slopes as well.

## 1. Six representations

Apply (14) after interchanging $a,b$ or $d,e$ as necessary, then
sort each pair in the result. The first tuple gives our $x,y$.

| tuple | obtained by applying (14) to the ordered tuple |
| --- | --- |
| $(24,26,7,34,36)$ | starting point |
| $(24,27,8,34,37)$ | $(24,26,7,34,36)$ |
| $(24,29,10,36,37)$ | $(24,26,7,36,34)$ |
| $(26,27,10,34,39)$ | $(26,24,7,34,36)$ |
| $(26,29,12,36,39)$ | $(26,24,7,36,34)$ |
| $(27,29,13,37,39)$ | $(27,24,8,37,34)$ from row two |

All satisfy the hypotheses there. The pair at each row, multiplied
by the product of (14)'s rational factors on its path, equals
$(x,y)$. We can use different paths to bound $x,y$ together and
$x$ alone, and make both choices separately at each prime.

## 2. Local costs

Fix an odd prime $p>\max(78,\sqrt{78r})$ with $p\nmid r$. Put
$z=r/p$. For the local summand $0\le j\le Er$ put $u=j/p$, and use
$$
 \begin{array}{lll}
 J=\lfloor u\rfloor,& K=\lfloor Dz-u\rfloor,&T=\lfloor Ez-u\rfloor,\\
 M=\lfloor mz+u+1/2\rfloor,&L=\lfloor Az-u+1/2\rfloor,
   &R=\lfloor Bz-u+1/2\rfloor,\\
 W=\lfloor sz\rfloor+L+R+M-J-K-T .
 \end{array}                                                        \tag{15}
$$
Only the first prime power can occur in an individual factorial
count. For $0\le i\le39r$,
$\nu_p(i!)=\lfloor i/p\rfloor$ and
$\nu_p(O_i)=\lfloor i/p+1/2\rfloor$. The latter count also holds
for $-39r\le i<0$ by reciprocity and $p$ odd. Therefore (9) gives
$\nu_p(u_j)=W$ for $j\le Dr$ and $W-1$ otherwise. Indeed
$\lfloor(j-Dr-1)/p\rfloor=-K-1$. For clarity $u_j$ is the
coefficient in (9), distinct from the variable $u=j/p$.

A pole cost $c$ for a rational number $q$ means $\nu_p(q)\ge-c$.
For $x$ alone take the maximum of $-W$ over $j\le Dr$. For the
pair take the maximum of $h-W$ over $j\le Er$, with these charges.

* For $j>Dr$ use $h=1+\mathbf1_{u>1/2}$.
* For $j\le Dr$ and $u<1/2$ use $h=1$, reduced to $0$ when
  $K=T=M=L=R=0$.
* For $j\le Dr$ and $1/2<u<1$, use $h=1$ if $M=1$ and
  $K=T=L=R=0$. In every remaining case use $h=2$.

Here and below a cost or maximum evaluated on an entire interval
may overestimate the cost on the discrete points.

To justify the charges, $c_j$ is integral at odd primes, and (8)
gives costs $1,2$ for $P_j,Q_j$. The adjacent denominators
$2i+1,2i+2$ there are coprime. Both sequences are integral when
$u<1/2$. The harmonic quantity $h_j$ costs at most one and is
integral in the stated zero-charge case. This also proves the
claim for $j>Dr$, using the simple-pole part of (10).

The reduction from two to one in the third case matters. For
$p/2<j<p$, put $i=(p-1)/2$ and
$\epsilon=c_i\bmod p=(-1)^i$, since
$\binom{p-1}i\equiv(-1)^i$ and $4^i\equiv1$. Equation (8) gives
$$
            pP_j\equiv\epsilon,\qquad
            p^2 Q_j\equiv-4\epsilon\pmod p .
$$
The only index with a multiple of $p$ in $2i+1$ is the displayed
$i$, where $P_i$ is still integral and $2i+2\equiv1$.
No $2i+2$ in the sum is a multiple of $p$ since $j<p$.
Under the floor restrictions the only poles of $h_j$ come from
$-H^*_{mr+j}$ and $-H^*_j$, each contributing $-2/p$.
Thus $p h_j\equiv-4$, so $p^2(P_j h_j-Q_j)\equiv0$. This proves
the last saving.

For the ordered tuple of one Euler step, let
$F(k)=\lfloor kz\rfloor$ and $U(k)=\lfloor kz+1/2\rfloor$.
The valuation of (14)'s multiplier is
$$
 g=F(s)+F(b)+U(m)+U(s)
           -F(e-a)-F(D)-U(d-b)-U(e-a).                              \tag{16}
$$
From each row's two costs subtract the sum of (16) on its path.
Take the minimum over rows for each cost separately. The following
partition implements these upper bounds. Write $P(z)$ for the
resulting pair cost and $X(z)$ for the leading cost.

## 3. Reduction to a finite partition

First take $0<z<1$. The value of $W$ in (15) is invariant under
$u\mapsto u+1$. It suffices to scan $0<u<1$, also imposing
$u<Ez$ for the pair and $u<Dz$ for the leading term. If $T\ge1$,
include the charge $2$ for the pair because a translate by one
is allowed. If $T=0$ use the charges of §2 as stated. For the
leading term, if a translate is allowed then the first representative
is allowed as well. For $z=k+t$ with $k\ge1$ and $0<t<1$, all
$0<u<1$ and their first translates are allowed since $D,E\ge24$.
The charge is then $2$ everywhere. Both $W$ and (16) are invariant
under $z\mapsto z+1$, by $s+A+B+m=D+E$ and the definitions.
Thus we compute the tail using $t$ for the valuation counts,
without support restrictions.

For the $u$ scan it suffices to use the open intervals between
$0,1$ and the fractional parts of
$$
        1/2,\quad Az+1/2,\quad Bz+1/2,\quad Dz,\quad Ez,
                    \quad 1/2-mz.                                   \tag{17}
$$
No discrete $j/p$ can hit a half-integer cut, since $p$ is odd.
At an integer or at a cut from $Dz$ or $Ez$ the floor values
are taken on the adjacent interval to the right for an integer,
to the left for $Dz,Ez$. This includes $j=0,Dr,Er$, and at
$Dr$ the double-pole rule applies. These three kinds of cuts
cannot coincide because $p>78$, $p\nmid r$ and $D,E,E-D$ are
nonzero integers at most 29. When the translated representative
hits $T=1$, the left interval likewise includes its charge.
These facts justify using only open cells for the upper bounds.

Use the same scheme in the $z$ variable on $(0,1)$, taking all
reduced fractions of denominator at most 78 as cuts. Every change
of order in (17), including the endpoints, occurs when an integer
multiple of $z$ is an integer or a half-integer. Every nonzero
slope difference has absolute value at most 39, since the slopes
lie between $-m$ and $E=e-m$. The other floor changes in
(15)–(16) satisfy the same denominator bound. These cuts also
work for the tail in $t$. The prescribed primes cannot hit a cut
in this variable.

The exact midpoint computation in [charts.py](charts.py)
(`charts`, `single`, `profile`, `partition`) checks 1,856
open cells and the corresponding tail cells. For rational input
$z=i/j$ the $u$ cuts are scaled by $4j$ so their integer
midpoints are exact. On all cells it gives
$$
 \begin{gathered}
 0\le P(z)\le3,\qquad
 P(z)=0\text{ for }0<z<1/29,\\
 P(z)-X(z)\ \ge\ \mathbf1_{z>1/29}+\mathbf1_{z>1/27}.
 \end{gathered}                                                       \tag{18}
$$
In particular multiplication by $p^{P(z)}$ clears the pair
at $p$ and forces at least the indicated powers of $p$ in
the leading coefficient.

## 4. Integration and the integer multiplier

The near and tail pair costs merge into 73 common subintervals
$(a,b)$ of $(0,1)$. Let $P_0,P_1$ denote their respective values
there. Integrate against $dz/z^2$, including the near term only
when $P_0>0$, which by (18) requires $a>0$. The certified result is
$$
 \begin{aligned}
 I=\int_0^\infty P(z)\,\frac{dz}{z^2}
 &\le \sum_{(a,b)}
   \left[P_0\left(\frac1a-\frac1b\right)
       +P_1\sum_{k=1}^{499}
         \left(\frac1{k+a}-\frac1{k+b}\right)\right]
       +\frac3{500} \\
 &\le \frac{50995201757387}{10^{12}}<50.99521 .
 \end{aligned}                                                       \tag{19}
$$
The function `mass` rounds each nonnegative summand upwards to a
multiple of $10^{-12}$. The last integral from 500 to infinity
uses $P\le3$.

By the prime number theorem in the form
$\sum_{p\le x}\log p=x+o(x)$, the sum of $P(r/p)\log p$
over the prescribed primes is $(I+o(1))r$. Indeed each fixed
cell $(a,b)$ corresponds to $r/b<p<r/a$. The unbounded tail
$z>L$ costs at most $3\sum_{p<r/L}\log p=O(r/L)$ for fixed
large $L$. One may first take $r\to\infty$ and then $L\to\infty$.
The lcm form of the theorem in [the source note](scope.md) is
equivalent since higher powers contribute $O(\sqrt x\log x)$.

For completeness, all exceptional odd primes together cost $o(r)$.
Let $h=\lfloor\log_p(78r)\rfloor$. For the base row, every
factorial count in (15) now sums over powers $p^j\le78r$.
Each level contributes $W$ for that power, decreased by one
for a simple pole. Since the unfloored linear parts cancel,
$W$ is bounded in absolute value by 8 at each level.
The harmonic terms cost at most $h$, and (8) gives costs
$h,2h$ for $P_j,Q_j$ by coprimality. Therefore $p^{12h}$
suffices for the pair. The primes at most $\max(78,\sqrt{78r})$
have total cost $O(\sqrt r\log(r+1))$ asymptotically. Those
dividing $r$ add at most $O(\log^2(r+1))$.

Use the odd factors just described with the dyadic factor
$2^{1-\nu(x)}$. This defines $C_r$ in (5). By (13) and
$\nu(k!)=k+O(\log(k+1))$ this last factor has logarithm
$(86\log2+o(1))r$, and $\nu(y/x)=-1$ gives the full dyadic
integrality. Finally (18) gives all powers in $D(27r)D(29r)$
outside the exceptional primes and two, since $p^2>78r$ there.
The missed portion has logarithm $o(r)$ by the same exceptional
prime bounds. This proves (5).
