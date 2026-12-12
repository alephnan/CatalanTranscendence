# Diagonal endpoints and their arithmetic scale

Use $G=\sum_{k\ge0}(-1)^k/(2k+1)^2=L(2,\chi_{-4})$.
We specialize the Markov–Wilf–Zeilberger pair of Kh. Hessami
Pilehrood and T. Hessami Pilehrood,
[Series acceleration formulas for beta values, proof of Theorem 3,
pp. 232–233](https://dmtcs.episciences.org/articles/504/download#page=10),
at $a=0$ and divide both entries by four. The source formulas
were checked. The same paper gives the accelerated rate
$4/729$ in Corollary 2. All identities needed here follow
directly below.
See also [the archived endpoint normalization](../../../enclosures/work/ENC-proposal-alephnan-20261211-wz-exceptional-indices/arithmetic.md)
§1 at `6390ea966eebceca06fd41c8473acc8d0b40e427`. No denominator
estimate from that package is needed.

## 1. A positive diagonal

For integers $j,k\ge0$ define
$$
 F(j,k)=(-1)^{j+k}
   \frac{2^{4j}(j!)^2(2j)!}{\prod_{\ell=0}^{2j}(2k+2\ell+1)^2},
 \qquad
 W(j,k)=F(j,k)\frac{40j^2+56j+19+24jk+16k+4k^2}
                          {2(2k+4j+3)^2}.
$$
Then
$$
             F(j+1,k)-F(j,k)=W(j,k+1)-W(j,k).
$$
For example divide by $F(j,k)$, substitute the two ratios
$$
 \frac{F(j+1,k)}{F(j,k)}
  =-\frac{32(j+1)^3(2j+1)}{(2k+4j+3)^2(2k+4j+5)^2},
 \qquad
 \frac{F(j,k+1)}{F(j,k)}
  =-\frac{(2k+1)^2}{(2k+4j+3)^2},
$$
and clear the two squared factors to obtain the same polynomial.
Consequently a path from $(0,0)$ to $(j,k)$ summing $F$ on
unit increases in $k$ and $W$ on unit increases in $j$ has
path-independent value. Write $R_j$ for the path to $(j,j)$
and $F_j=F(j,j)$. Moving right to infinity gives $G$ on any
fixed row after the initial path, by telescoping the identity
and using $W(j,k)\to0$ for fixed $j$. Thus
$$
   \frac89 F_j\le G-R_j=\sum_{k\ge j}F(j,k)\le F_j.                 \tag{1}
$$
This uses the alternating-series bound and the ratio $-1/9$
at the first horizontal step.

Set
$$
 b_j=\frac{F_j}{18(6j+5)^2},\qquad
 U_j=32(j+1)^3(2j+1),\quad V_j=9(6j+7)^2(6j+11)^2,\quad
 T_j=580j^2+976j+411 .
$$
Taking a horizontal and then a vertical step gives
$$
 \boxed{\quad
 R_0=0,\quad b_0=1/450,\qquad
 R_{j+1}=R_j+T_j b_j,\qquad b_{j+1}=(U_j/V_j)b_j .
 \quad}                                                             \tag{2}
$$
Indeed $W(j,j+1)=-F_j(68j^2+104j+39)/(18(6j+5)^2)$.
In particular $R_j$ increases strictly, and
$$
  \frac{F_{j+1}}{F_j}
    =\frac{32(j+1)^3(2j+1)}{9(6j+5)^2(6j+7)^2}
    \le\frac{64}{9\cdot35^2}<1/160
$$
since $(6j+5)(6j+7)=36(j+1)^2-1$. The ratio tends to
$4/729$. We have $G<23/25$ by $R_1=137/150$ and (1).
For $j\ge1$ put $L_j=V_{j-1}$. Then
$$
    L_j b_j=U_{j-1} b_{j-1}
       \le \tfrac16 j^2 160^{-(j-1)},\qquad
        R_j+ L_j b_j < 99/100 .                                    \tag{3}
$$
The first bound uses $6j-1\ge5j$. For the second, at $j=1$
use $L_1b_1=32/450$, and from $j=2$ on the first bound is
at most $1/240$.

## 2. Exact prime accounting

Let $B_N$ be the least positive common denominator of
$b_0,\ldots,b_N$. Write $\nu_p$ for the ordinary prime
valuation, $\nu_p(p)=1$. For $p=2$ the exponent in $B_N$ is
one, since $b_0=1/450$ and $V_j$ is odd. At $p=3$ or any
other prime one may compute
$$
      \nu_p(B_N)=\max_{0\le j\le N}\left(
       \nu_p(450)+\sum_{l<j}(\nu_p(V_l)-\nu_p(U_l))\right).           \tag{4}
$$
In particular $J_j=B_j/B_{j-1}$ divides $L_j$ for $j\ge1$.

For $p\ge5$ define the integer function
$$
 f_Q(s)=
    2\mathbf1_{s\ge\lfloor Q/6\rfloor}
     -\mathbf1_{s> Q/2}
     +2\mathbf1_{s\ge\lfloor5Q/6\rfloor},\qquad
       Q=p^l,\quad 0\le s<Q,\quad l\ge1 .
$$
We have
$$
        -\nu_p(b_j)=\sum_{l\ge1} f_{p^l}(j\bmod p^l).               \tag{5}
$$
In fact, for fixed $Q$ the number of odd multiples of $Q$
in $[2j+1,6j+1]$ is
$$
   \left\lfloor\frac{6j+1+Q}{2Q}\right\rfloor
      -\left\lfloor\frac{2j-1+Q}{2Q}\right\rfloor .
$$
Twice this count, less $2\lfloor j/Q\rfloor+\lfloor2j/Q\rfloor$
from the factorials, plus $2\mathbf1_{Q\mid6j+5}$, is
$f_Q(s)$ by writing $j$ modulo $Q$ and using $Q\equiv1,5\bmod6$.
This proves (5). The values are between zero and three and
all terms with $Q>6j+5$ vanish. The same factorial count at
three, with the fixed factor 18 restored, gives
$\nu_3(B_N)=O(\log(N+2))$.

For $p>\sqrt{6N+5}$ and $p\ge5$, (5) gives the exact prefix profile
$$
       \nu_p(B_N)=
         2\mathbf1_{\lfloor p/6\rfloor\le N}
            +\mathbf1_{\lfloor5p/6\rfloor\le N}.                     \tag{6}
$$
The maximum first reaches two in the first period, then three.
Smaller primes contribute $O(\sqrt N\log(N+2))$ in total
to $\log B_N$. Thus
$$
   \log B_N=
        2\sum_{p<6(N+1)}\log p
        +\sum_{5p<6(N+1)}\log p+O(\sqrt N\log(N+2))
        =(66/5+o(1))N.                                              \tag{7}
$$
Here we use the prime number theorem for the sum of log primes,
for instance [Bennett, Martin, O'Bryant and Rechnitzer, Theorem 1.2,
(1.12)](https://arxiv.org/pdf/1802.00085#page=5), summing the
two coprime classes modulo four (source statement checked).
The only prime omitted by the progression sum is two.
