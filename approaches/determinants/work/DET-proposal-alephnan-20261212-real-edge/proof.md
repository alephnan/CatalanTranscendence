# Real zeros near Catalan's constant for the signed Löwner determinant

## 1. Rate check

Write $G=\sum_{k\ge0}(-1)^k/(2k+1)^2=L(2,\chi_{-4})$,
where $\chi_{-4}$ is the primitive nontrivial character modulo four.
Use $n=4a$ and the rational pencil $\Delta_n$ defined below.
The object is the determinant of
[#163](https://github.com/alephnan/CatalanTranscendence/pull/163),
[§2, (3)–(5)](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/proof.md),
revision `367daea6635e5a5f8a515489177fc821bbc53aeb`.
That unreviewed proposal gives a real upper estimate at $G$ also
valid throughout $|X-G|\le e^{-7.5n}$. It leaves open even
eventual nonvanishing at $G$.

**Real test.** Determine the largest exponential scale of disks
around $G$ where the relative error of the determinant tends
uniformly to zero. The threshold is the exponential rate of
the nearest complex zero. Multiplication by the primitive
normalization cancels from this test. The two constants are
$$
\begin{aligned}
 D&=\frac{\log2}{16}+\frac{27}{32}\log\frac92
       +\frac{25}{32}\log\frac65-\frac3{16}\log\frac43
     =1.40088532\ldots,\\
 \gamma&=\frac94\log\frac{r+7}{r-7}
            +\frac54\log\frac{r+1}{r-1}
     =4.32060142\ldots,\qquad r=\sqrt{1617/17}.
\end{aligned}                                                        \tag{1}
$$
In the [energy computation](energy.md) the density is one
through $49/96$, strictly beyond the last possible sign change
at $1/2$. The potential there is greater than $0.012$.
The [minor ratios](minors.md) and [spectral argument](roots.md)
turn this positive margin into an exact answer. They also give
the individual zero signs.

**Coefficient test.** At every fixed nonreal $X$ both
the log absolute value and the log coefficient length have
rate $-(\log2)/4$ per $n^2$. The [reflected moment form](reflection.md)
and the [double-site calculation](coefficient.md) show that
the coefficient bound in #163 has no remaining exponential slack.

**Two-place test.** The [conditional application](application.md)
uses $\gamma<4.320602$ in place of $7.5$, with one explicit
hypothesis from #163 on odd denominators.
For polynomials of degree at most two and large coefficient
height $H$, it excludes simultaneous errors $H^{-107}$ at
$G$ and $H^{-188.2}$ at the dyadic sum specified there.
The resultant margin exceeds $0.00000315$ per $n^2$,
with $n/\log H\to24.76$. This improves the two thresholds
$H^{-190}$ in [#163, (15)](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/separation.md)
under the stated hypothesis. The real estimates are independent.

**Finite certificate.** Let $P_n=f_n\Delta_n$ have primitive
integer coefficients and positive leading coefficient.
The first four numerical columns give
$\log|f_n|,\log\|P_n\|_1,\log|P_n(G)|,-\log|\Delta_n(G)|$,
each divided by $n^2$. The next three give
$\log|P_n'(G)/P_n(G)|$ and the negative logs of the first two
zero distances, each divided by $n$. The last entry is
$\log|\Delta_n(i)|/n^2$. Each degree is $n$ here.
[Controls](controls.md) include all coefficients and rational
intervals, with no extrapolation.

| $n$ | multiplier | length | value | decay | derivative | first | second | at $i$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 1.309800 | 1.466999 | 0.538131 | 0.771669 | 3.199545 | 3.199480 | 2.253769 | 0.141937 |
| 12 | 1.600022 | 1.672824 | 0.643096 | 0.956926 | 3.558007 | 3.557975 | 2.901940 | 0.056712 |
| 16 | 1.773053 | 1.794180 | 0.717184 | 1.055869 | 3.740174 | 3.740156 | 3.231986 | 0.009485 |
| 20 | 1.894846 | 1.882298 | 0.777095 | 1.117752 | 3.850900 | 3.850888 | 3.433855 | -0.020955 |
| 24 | 1.961702 | 1.928215 | 0.801449 | 1.160253 | 3.925498 | 3.925490 | 3.570669 | -0.042133 |
| 32 | 2.073585 | 2.009340 | 0.858537 | 1.215048 | 4.019879 | 4.019874 | 3.745006 | -0.070046 |

## 2. Definition and theorem

Set $c_j=4^{-j}\binom{2j}{j}$. Use
$T_0=0$, $T'_0=4X$ and $T_{-1}=1-2X$. Generate $T_i$ and $T'_i$
at nonnegative integers by the recurrence and its derivative
$$
         T(z+1)=\frac{2z+2}{2z+1}T(z)
                         +\frac{2z+2}{(2z+1)^2}.                    \tag{2}
$$
Generate $T_i$ at strictly negative integers by backward steps
from $-1$. No derivatives at negative labels occur. Take the
following sets of integers in increasing order,
$$
 I=[-a,3a-1],\qquad
 J=[-2a,-a-1]\cup[0,3a-1],\qquad K=I\cap J=[0,3a-1].
$$
Define the $n$ by $n$ matrix $H(X)$ and the determinant
$$
 H_{ij}(X)=
 \begin{cases}
 (T_i-T_j)/(i-j),&i\ne j,\\
 T'_i,&i=j,
 \end{cases}
 \qquad
 \Delta_n(X)=\det H(X)\in\mathbb Q[X],\qquad \deg\Delta_n\le n.       \tag{3}
$$

**Theorem 1 (proved here, rung none).** As $n\to\infty$ through
all positive multiples of four,
$$
 \Delta_n(G)=(-1)^a\exp\big((-D+o(1))n^2\big).
                                                                         \tag{4}
$$
For every fixed integer $k\ge1$,
$$
 \frac{\Delta_n^{(k)}(G)}{k!\,\Delta_n(G)}
              =\exp\big((k\gamma+o(1))n\big).                         \tag{5}
$$
For each fixed $k$ and all sufficiently large such $n$, the
$k$ closest complex zeros to $G$ are simple real numbers
$z_{n,1},\ldots,z_{n,k}$ with
$$
  G>z_{n,1}>\cdots>z_{n,k},\qquad
        G-z_{n,j}=\exp\big((-\gamma+o(1))n\big)
                              \quad(1\le j\le k).                     \tag{6}
$$
Every other zero is strictly farther away. For every fixed
$\epsilon>0$,
$$
 \sup_{|h|\le e^{-(\gamma+\epsilon)n}}
      \left|\frac{\Delta_n(G+h)}{\Delta_n(G)}-1\right|=o(1).          \tag{7}
$$
In particular the threshold in (7) is sharp on the exponential
scale, since $|h|\le e^{-(\gamma-\epsilon)n}$ includes a zero
eventually. No assertion is made at equality or about the algebraic degree of $G$.

**Theorem 2 (proved here, rung none).** The polynomial (3)
has degree $n$ and only real zeros for every $4\mid n$.
For every fixed $X\in\mathbb C\setminus\mathbb R$,
$$
  \lim_{4\mid n,\,n\to\infty}n^{-2}\log|\Delta_n(X)|
  =\lim_{4\mid n,\,n\to\infty}n^{-2}\log\|\Delta_n\|_1
  =-\tfrac14\log2 .
$$
The proof uses (8) at the index pair $(0,0)$, then [real partial fractions](reflection.md)
and [the two density bounds](coefficient.md).

**Further consequences.** [Corollary 3](application.md) is the
conditional arithmetic application. [Theorem 4](distribution.md)
is unconditional. For every $s$ in some left neighborhood
of $\gamma$, the proportion of zeros at distance at most
$e^{-sn}$ from $G$ tends to a strictly positive limit, and all
such zeros lie below $G$ eventually. The limit is a mass of a
uniquely determined measure. The proof uses Theorem 2 to pass
from a determinant evaluated off the real line to a zero count.

## 3. Recovering the Cauchy representation

Here is a derivation to make Theorem 1 independent of #163.
At the real specialization take
$$
 T(z)=\sum_{\ell\ge0}\frac1{c_\ell}
             \left(\frac1{2\ell+1}-\frac1{2\ell+1+2z}\right).
$$
Since $c_\ell^{-1}=O(\sqrt{\ell+1})$ by Stirling's formula, the
series converges locally uniformly off its negative half-integer
poles. In $(2z+1)T(z+1)-(2z+2)T(z)$ the summand equals $2z+2$
times the difference of successive terms of
$1/[c_\ell(2\ell+1+2z)]$, proving (2). Differentiating (2)
at $-1$ gives $T(-1)=1-T'(0)/2$.
To compute $T'(0)$, put
$$
 b_\ell=\frac1{(2\ell+1)c_\ell}=\int_0^1(1-v^2)^\ell\,dv.
$$
The integral follows by parts. For $0<y<1$ the geometric
series gives $\sum b_\ell y^{2\ell}=
\arcsin y/(y\sqrt{1-y^2})$. Thus by monotone integration,
$y=\sin t$ and integration by parts,
$$
 \frac{T'(0)}4=\frac12\int_0^{\pi/2}\frac{t\,dt}{\sin t}
     =-\int_0^1\frac{\log u}{1+u^2}\,du=G.
$$
The second equality uses $u=\tan(t/2)$ after integration
by parts, and the integrated geometric series is absolutely
summable. Hence
$$
 H_{ij}(G)=\frac12\sum_{\ell\ge0}
              \frac1{c_\ell(\ell+1/2+i)(\ell+1/2+j)}.               \tag{8}
$$
Also, by induction in (2), the linear coefficients in the
input data are
$$
 [X]T_{-j}=-4j c_j\ \ (j\ge1),\qquad
 [X]T_i=0,\qquad [X]T'_i=4/c_i\ \ (i\ge0).                         \tag{9}
$$
In the [signed expansion](minors.md), the signs arise exactly
from the negative labels in (8). The [spectral proof](roots.md)
uses the common diagonal in (9).
