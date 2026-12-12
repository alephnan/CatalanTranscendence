# Why the evaluation at 2 needs more than the available budget

Keep [the definitions in (1)–(3)](proof.md) and put $t=T(2)$.
We prove the lower bound from the first equation of (3) alone.
In particular it is uniform even if the slope changes with $N$.

## 1. Prime windows and reduction

For Hasse derivatives use the notation
$D_j f(y)=[X^j]f(y+X)$. For real polynomials put
$$
 V_f(y)=\int_0^y\frac{f(u)-f(2)}{u-2}\,du,\qquad
 C(f)=3V_f(c)-2V_f(-a)-V_f(1),\qquad a=2i,\quad c=2+2i.
$$
The first equation of (3) is $C(P_N T)=0$.

Consider integral $M$ of degree $<p^2$ for a prime $p$.
If modulo $p$ one has
$M(y)=\sum_j U_j(y) f_j(y^p)$ with
$\deg U_j,\deg f_j<p$, then
$$
                 p V_M(z)\equiv
              \sum_j U_j(2)V_{f_j}(z^p)\pmod p                    \tag{A1}
$$
for Gaussian integers $z$. Indeed $[y^k]V_M$ for $k\ge1$
equals $k^{-1}\sum_{s\ge k} M_s 2^{s-k}$ with
$M_s=[y^s]M$. Only $k$ divisible by $p$ survives after
multiplication by $p$. For $k=mp$ the inner sum on a product
uses exactly the powers of $y^p$ with index at least $m$,
and $2^p\equiv2$. All reductions are coefficientwise.
For odd $p$, applying (A1) to $p C(M)$ gives the same
combination of $C(f_j)$ or their conjugates according as
$i^p=i$ or $-i$ modulo $p$.

Use the following eight open intervals for $x=N/p$.
Read $k=\lfloor5x\rfloor$ in both columns. Write
$5N=kp+l$, $6N=hp+r$ with $0\le l,r<p$.
For column A, $h=k$ and $2r-l\ge p$. For B, $h=k+1$
and $2r<l$.

| $k$ | A | B | Determinant of (A2) |
| ---: | --- | --- | ---: |
| 1 | $(2/7,1/3)$ | $(1/3,2/5)$ | $150$ |
| 2 | $(3/7,1/2)$ | $(1/2,4/7)$ | $25350$ |
| 3 | $(3/5,2/3)$ | $(2/3,5/7)$ | $2236750/3$ |
| 4 | $(4/5,5/6)$ | $(5/6,6/7)$ | $45196625/3$ |

In each row set $f=D_k S^k,\ g=D_k(yS^k)=y f+D_{k-1} S^k$.
The two rational columns
$$
             \binom{\Re C(f)}{\Im C(f)},\qquad
             \binom{\Re C(g)}{\Im C(g)}                            \tag{A2}
$$
have the determinants in the table. One direct check uses
$D_j S^k=\sum_{s=0}^k(-1)^s\binom ks\binom{k+s}j y^{k+s-j}$
and the coefficient formula following (A1). These determinants
are units modulo all sufficiently large primes in the windows.
Conjugation only changes their signs.

Write $J=12$ for the degree cap on $T$. The argument also
applies with the larger caps in [part 4](growth.md).
Omit primes with $l\le J$ in A and with $l-2r\le J$ in B.
Throughout the proof $p\asymp N$, so $p^2>d+J$ for large $N$.
We will show that both types of retained primes must divide $t$.
The difference is that in B we apply (A1) **after dividing the
input polynomial by $p$**. This extracts information even from
primes already used in the common normalization.

## 2. Window A

Here $r-l=N$ and $0<l<r<p$. Split modulo $p$
$$
     D_l S^r=U+y^p Z,\qquad \deg U<p,\qquad Z=D_{l+p} S^r .
$$
The last equality follows by applying $D_p$ to the split and
using $\binom{l+p}p\equiv1$. We have $\deg U,\deg Z<p-l$.
Indeed powers $y^j$ with $p-l\le j<p$ in $U$ would require
a factor $\binom{j+l}l$ divisible by $p$, and
$\deg Z=2r-l-p<p-l$. As $S^{6N}\equiv S^r S(y^p)^k$,
extracting the coefficient of $X^{5N}$ after substituting
$y+X$ gives
$$
          P_N\equiv U(y) f(y^p)+Z(y) g(y^p)\pmod p.               \tag{A3}
$$
Only low derivative orders $l,l+p$ occur.

At zero $U$ has order $r-l=N$ and leading coefficient
$\binom rl\ne0$. The constant term of $Z$ is
$(-1)^{l+p-r}\binom r{l+p-r}\ne0$ modulo $p$.
We will use these facts to show that $U(2)$ and $Z(2)$
cannot both vanish.

## 3. Window B and the next power of the prime

Here $N=p+r-l$ and $2r<l<p$. Put
$$
 L(y)=\sum_{j=1}^{p-1}\frac{y^j}{j},\qquad
 E(y,X)=\frac{(y+X)^p-y^p-X^p}{p}.
$$
All coefficients are integral at $p$. The binomial identity
$\binom pj/p\equiv(-1)^{j-1}/j\bmod p$ gives
$S(y)^p\equiv S(y^p)-p y^p L(y)\bmod p^2$. Hence
$$
 S^{6N}\equiv
 S^r S(y^p)^{k+1}
       -p(k+1) S^r L(y)y^p S(y^p)^k\pmod {p^2}.                  \tag{A4}
$$
Define in $\mathbb F_p[y]$
$$
      U=[X^l]\,S(y+X)^r E(y,X),\qquad Z=D_l(S^r L).
$$
We claim $P_N$ has every coefficient divisible by $p$, and
$$
 \frac{P_N}{p}\equiv(k+1)\big(
          U(y) f(y^p)-(2U(y)+Z(y))g(y^p)\big)\pmod p .           \tag{A5}
$$
To see this, apply $D_{kp+l}$ in (A4). In the first summand
put $H=S^{k+1}$ and expand
$$
 H((y+X)^p)\equiv H(y^p+X^p)+p E(y,X) H'(y^p+X^p)\pmod {p^2}.
$$
The low factor $S(y+X)^r$ has degree $2r<l$ in $X$, so
$H(y^p+X^p)$ contributes zero. Multiplying that low factor
by $E$ gives $X$-degree at most $2r+p-1<l+p$.
After division by $p$ the contribution is
$U (D_k H')(y^p)=(k+1)U(f-2g)(y^p)$.
In the second summand $S^r L$ has degree below $l+p$ as
well. Its contribution after division is $-(k+1)Zg(y^p)$,
which proves (A5).

We have $\deg U\le p+2r-l$, $\deg Z\le p+2r-l-1$.
The lowest possible power of $U$ is $p+r-l=N$. The coefficient
there and the constant coefficient of $Z$ are respectively
$$
 \begin{split}
 \sum_{j=0}^r\binom rj\frac{(-1)^{l-j-1}}{l-j}
       &=(-1)^{l-r-1}\frac{r!(l-r-1)!}{l!},\\
 \sum_{j=0}^r\binom rj\frac{(-1)^j}{l-r-j}
       &=(-1)^r\frac{r!(l-2r-1)!}{(l-r)!}.
 \end{split}                                                       \tag{A6}
$$
For the first coefficient take the terms of degree $r$
in $S(y+X)^r$ and use the displayed binomial identity for $E$.
Both sums follow by expanding the integer beta integrals
$\int_0^1 s^{l-r-1}(1-s)^r\,ds$ and
$\int_0^1 s^{l-2r-1}(1-s)^r\,ds$ with the indicated signs,
then reducing the rational equalities modulo $p$.
Both expressions are units.

## 4. A common Wronskian argument

In each case $U,Z$ have degree below $p$ and satisfy
$$
              (S Y'-N S'Y)'+5N(7N+1)Y=0
                       \quad\text{over }\mathbb F_p .              \tag{A7}
$$
In fact this equation holds over the integers for $P_N$
by [(R1)](rank.md), and also for the integral polynomial
$P_N/p$ in B. The operator preserves degree bounds and commutes
in characteristic $p$ with multiplication by polynomials in
$y^p$. In (A3) and (A5), $f,g$ are independent modulo $p$
by their distinct degrees $k,k+1$ and fixed nonzero leading
coefficients for large $p$. By separating the powers with
each remainder modulo $p$, the equation holds for both low
coefficients, hence for $U$ and $Z$ in either case.

Since $0<N<p$, the order $N$ of $U$ and the unit constant
term of $Z$ give a nonzero Wronskian $W=UZ'-U'Z$ of order
$N-1$ at zero. Equation (A7) gives $S W'=(N-1)S'W$.
Comparing lowest terms at $1$ gives order congruent to $N-1$
modulo $p$, at least $N-1$. At a point away from $0,1$
any positive order must be a multiple of $p$. The degree
bounds give
$$
 \begin{array}{ll}
 \text{A:}& \deg W\le(p-l-1)+(2r-l-p)-1=2N-2,\\
 \text{B:}& \deg W\le2(p+2r-l)-2=2N-2+2r<2N-2+p .
 \end{array}
$$
Thus $W(2)\ne0$ and $U(2),Z(2)$ cannot both vanish.

By the omitted-prime conditions, $\deg(UT),\deg(ZT)<p$.
If $C(P_N T)=0$, apply (A1) to $P_N T$ in A or $(P_N/p)T$
in B, using linearity in the latter case. In A, invertibility
of (A2) gives $tU(2)=tZ(2)=0$. In B, the same reasoning gives
$tU(2)=t(2U(2)+Z(2))=0$, since $k+1$ is a unit.
Therefore $p\mid t$ in both windows.

Let $F_N$ be the product of the retained primes in the
eight intervals. When $J=12$ the omitted primes and endpoints
have total log weight $O(\log N)$. The sum of the differences
of reciprocal endpoints over the four pairs of windows is
$1+7/12+4/15+1/12=29/15$. Thus the prime number theorem gives
$$
             F_N\mid t,\qquad
             \frac{\log F_N}{d}\longrightarrow\frac{29}{105}
                           >.2761 .                              \tag{A8}
$$
For $t\ne0$ this exceeds both the evaluation budget in (2)
and the available decay rate after (9). The proof for larger
$J$ is completed in [the extension](growth.md).
