# A joint linear estimate from binomial moments

## 1. Rate check and theorem

The criterion is the product formula for a nonzero rational
determinant. With $r=6N$, the charges below are logarithms divided
by $r^2$. For $t=\lim (\log H)/r$ the degree $r+1$ costs $t$.
Writing $h=11.285$, the required inequalities are
$$
   (1+\alpha)t\ge h,\qquad
   \mathcal D(\beta t)-t+3.75285-6.054>0 .                           \tag{1}
$$
Here $-3.75285$ bounds the ordinary charge, $6.054$ the sum at odd
primes and $-\mathcal D$ the dyadic charge, defined in (3) below.
The criterion is invariant under multiplying the determinant by any
nonzero rational constant. Taking $t=11.285$ for $(\alpha,\beta)
=(0,1.995)$ gives $\mathcal D>13.587812$ and margin above $0.001662$.
At $t=10.73$ for $(0.052,1.977)$ one gets $\mathcal D>13.032507$
and margin above $0.001357$. Proceed with both.

As a finite check, take the primitive integer representative $P$
of the determinant (F5) with positive leading coefficient and
$\epsilon=0$. With $h=11.285,\ \beta=1.995$, compute
$$
 A_r=\max_j\left(r^{-2}\log|[z^j]P(G+z)|-hj/r\right),\qquad
 B_r=\min_j\left(r^{-2}\nu_2([z^j]P(\eta+z))\log2+\beta hj/r\right).
$$

| $r$ | $A_r$ | $B_r$ | $B_r-A_r-h(r+1)/r$ |
| ---: | ---: | ---: | ---: |
| 6 | 8.649475 | 23.006351 | 1.191043 |
| 12 | 9.434310 | 21.859590 | 0.199864 |
| 18 | 9.309092 | 21.511566 | 0.290529 |

These are rounded checks of coefficient rates, omitting a possible
factor $r+2$ for summing terms at the real place. See
[the replay](checks.md). The asymptotic proof includes the full sum.

**Theorem 1, proved here.** Let
$$
 G=L(2,\chi_{-4})=\sum_{k\ge0}\frac{(-1)^k}{(2k+1)^2},
 \qquad
 \eta=\frac12\sum_{k\ge0}\frac{4^k}{\binom{2k}k(2k+1)^2}
              \quad\text{in }\mathbb Q_2 .
$$
For either $(\alpha,\beta)=(0,1.995)$ or $(0.052,1.977)$ and
all integers $a_0,d_0$ with $H=\max(|a_0|,|d_0|)$ sufficiently
large,
$$
      |a_0G-d_0|\le H^{-\alpha}
             \quad\Longrightarrow\quad
      |a_0\eta-d_0|_2>H^{-\beta}.                                   \tag{2}
$$
Here $|2|_2=1/2$. There is no coprimality or divisibility assumption.
In particular the first bound works for nearest integers to $a_0G$.
The second works whenever the ordinary error is at most $1/H$,
including all sufficiently large ordinary convergents.

## 2. The dyadic charge

Use (F5) of [the determinant construction](forms.md) with
$$
 r=6N,\quad n=r+1,\quad p=(19N,22N,7N+\epsilon,31N,34N),\qquad
 \epsilon\in\{0,1\}.
$$
Write $\Delta=\Delta_{p,r}$. If $|a_0\eta-d_0|_2\le e^{-vr+o(r)}$
then
$$
 \begin{aligned}
 \log|a_0^n\Delta(d_0/a_0)|_2 &\le(-\mathcal D(v)+o(1))r^2,\\
 \mathcal D(v)&=
   \min_{0\le x\le1}\big((1-x)B+x(v+A)+(1-6x(1-x))\log2\big),\\
 B&=\tfrac{58}{3}\log2,\qquad A=-\tfrac{34}{3}\log2.                 \tag{3}
 \end{aligned}
$$
Take $a_0\ne0$. By (F2)–(F5), multiplying each entry by $a_0$
gives the moment matrix for weights $a_0V_u$ on $u\ge0$ and
$8(d_0-a_0\eta)U_j$ on the double-pole labels $t_j$.
In actual integer parameters,
$$
 \begin{aligned}
 \nu_2(V_u)&=2(d+e-m)+2u+O(\log(r+u)),\\
 \nu_2(U_j)&=-2(a+b-m)+2j+O(\log r).
 \end{aligned}
$$
These follow directly from $\nu_2(O_i)=-i$ and
$\nu_2(i!)=i+O(\log(2+i))$. The two constant parts times
$\log2$ are $Br+O(1)$ and $Ar+O(1)$, respectively.

Expand by Cauchy–Binet on a finite truncation. For $k$ distinct
nonnegative labels and $l=n-k$ negative labels, the product of
weights has valuation times $\log 2$ at least
$$
      krB+lr(v+A)+(k^2+l^2)\log 2-o(r^2).
$$
Indeed the sorted indices on each side are at least $0,1,\ldots$.
For the infinite side $2u-C\log(r+u)$ is increasing for large $r$
for each fixed $C$, giving uniformity over the truncations. Within
each side the Vandermonde is divisible by $\prod_{i=0}^{k-1}i!$
or $\prod_{i=0}^{l-1}i!$ by the integral binomial determinant on
distinct integers. Every cross difference has valuation $-1$.
After squaring the Vandermonde and dividing by
$\prod_{i=0}^r(i!)^2$ for the two bases, the additional valuation
is at least
$$
         k^2+l^2-2kl-r^2-O(r\log r).
$$
Adding gives (3) with $x=l/n$. The nonarchimedean triangle
inequality and convergence of the entries pass the bound to
the full determinant. A lower bound for $\mathcal D(v)$ is
$B+\log2-(B-A+6\log2-v)^2/(24\log2)$ by completing the square.

## 3. Product formula

Suppose (2) fails along a sequence with $H\to\infty$, and choose
$t$ as in §1. Since $0<G<1$, eventually $a_0\ne0$ and
$H=|a_0|$. Put
$$
        N=\left\lfloor\frac{\log H}{6t}\right\rfloor,\qquad
        \delta=d_0/a_0-G .
$$
Then $\log H=tr+O(1)$ and $|\delta|\le e^{-hr+o(r)}$ by (1).
Choose $\epsilon=0$ for $\delta\ge0$ and $1$ otherwise. By
[the real estimate (R1)](real.md), the rational number
$Y=a_0^{r+1}\Delta(d_0/a_0)$ is nonzero for all sufficiently
large indices, with $\log|Y|\le(t-3.75285+o(1))r^2$.

At each odd prime, homogenizing the polynomial to degree $r+1$
and substituting integers costs at most its maximum coefficient
norm. Hence [the odd estimate (O1)](odd.md) bounds the sum of
odd logarithms by $(6.054+o(1))r^2$. Apply (3) with $v=\beta t$.
The sum of the real and all finite logarithms of $Y$ is strictly
negative by (1), contradicting unique factorization in $\mathbb Q$.
This proves the theorem.

The argument addresses simultaneous linear errors only. A
quadratic equation for $G$ would not by itself give the dyadic
error in (2), even on the real convergents. A connection forcing
such errors, or another input excluding that degree, remains open.
