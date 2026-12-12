# A larger disk for the regular solution

## 1. Rate check

The comparison is [the slit proposal, Theorem 1](https://github.com/alephnan/CatalanTranscendence/blob/8f23ef55a6d508ce2f428339bb9d20ef6ca273ce/approaches/periods/work/PER-proposal-alephnan-20261211-slit/proof.md).
For every rational slope, the test here asks for a regular solution
with radius **strictly above** $\alpha=3-2\sqrt2$ and an exact
prefix log-rate **at most** $5/6$. For a rational series $U$ let
$\mathcal D_N(U)$ be the least common multiple of its reduced
coefficient denominators through degree $N$, including the constant.
The log-rate is the limit of $\log\mathcal D_N(U)/N$. Write
$D(t)=\operatorname{lcm}_{1\le j\le t}j$, with empty lcm one.

The [replay](output.txt) uses $TF$ defined below in the integral
normalizations $(a,b)=(1,0)$ and $(19,13)$. The last column is
$\log(D(N/2)D(N/3))/N$.

| $N$ | $G$ via $A$ | Mixed via $A$ | $G$ via $E$ | Mixed via $E$ | Upper bound |
|---:|---:|---:|---:|---:|---:|
| 900 | 0.82615913 | 0.82288753 | 0.82737981 | 0.82410821 | 0.83508144 |
| 1800 | 0.82417446 | 0.82417446 | 0.82356412 | 0.82356412 | 0.82841036 |
| 3600 | 0.82967105 | 0.82967105 | 0.82967105 | 0.82967105 | 0.83198154 |
| Limit | $5/6$ | $5/6$ | $5/6$ | $5/6$ | $5/6$ |

The two constructions have respective radii $0.186977\ldots$
and $1/5$ at the regular initial value. The latter yields the
gain $\log(1/(5\alpha))=0.15330\ldots$ at unchanged denominator
rate. Proceed with the construction. Stop direct radial coefficient
estimates for proving irrationality. Even if the regular initial
value were rational, the cleared coefficient test would need
$\log r-5/6>0$ at radius $r$ and gives at best $-2.4427\ldots$. A different estimate,
for instance a determinant with a proved nonvanishing bound, is
still required for M2.

## 2. Series and statement

Take $G=\sum_{k\ge0}(-1)^k/(2k+1)^2=L(2,\chi_{-4})$ for the
primitive character modulo four. Use positive square roots at zero
and logarithms zero there. Put
$$
\begin{aligned}
 Q&=1-6x+x^2,\qquad T=Q^{-1/2},\qquad
 s=\frac{4x}{(1-x)^2},\qquad t=\frac{s}{1+\sqrt{1-s^2}},\\
 P&=1+9x+27x^2-5x^3=(1+3x)^3-32x^3,\\
 L&=6\log(1-x)-104\log(1+x)+5\log(1-5x)+15\log P,\\
 L_+&=-24\log(1-x^2)+15\log\left(1-\frac{64x^3}{(1-x)^3}\right),\\
 (A,E)(x)&=-\frac12\int_0^x (L,L_+)(v)T(v)\frac{dv}{1-v},\\
 B(x)&=90\operatorname{Li}_2(t^4)-144\operatorname{Li}_2(t^5)
                         +60\operatorname{Li}_2(t^6).
\end{aligned}                                                        \tag{1}
$$
Here $\operatorname{Li}_2(v)=\sum_{k\ge1}v^k/k^2$ near zero.
For $a,b\in\mathbb Z$, $a\ne0$, and either $U_0=A$ or $U_0=E$, define
$$
 F=aU_0+bB,\qquad \theta=aG+b\pi^2,\qquad Y_X=T(X-F).
$$

**Theorem 1 (proved here).** For both choices and every such $a,b$ the following hold.

1. $F\in\mathbb Q[[x]]$, $Y_X\in\mathbb Q[X][[x]]$ and
   $F(\alpha)=\theta$ by continuation on the real interval.
   For $X\in\mathbb C$ the series $Y_X$ has exact radius
   $\alpha$ if $X\ne\theta$. Its radius for $X=\theta$ is
   $$
     \begin{cases}
    r=(9+3q+q^2)^{-1/2},\quad q=\sqrt[3]{32},\quad
     0.1869<r<0.1870 & (U_0=A),\\
    1/5 & (U_0=E).
   \end{cases}
   $$
2. For every $N\ge0$, $D(N/2)D(N/3)$ clears the prefixes of
   $F$ and of $Y_X$ coefficientwise in $X$. For each prime $p\nmid a$
   let $n_{p,k}$ denote the first index where the reduced denominator
   of a coefficient of $F$ is divisible by $p^k$. The same indices
   apply to $Y_0$. For all $k,j\ge1$ they are
   $$
   \begin{aligned}
    n_{2,k}&=2^{k+3}+1,\\
    (n_{3,2j-1},n_{3,2j})&=
    \begin{cases}
      (2\cdot3^j,4\cdot3^j)&(U_0=A),\\
      (3^{j+1},3^{j+1})&(U_0=E),
    \end{cases}\\
    n_{p,2j-1}&=2p^j+\epsilon_p p^{j-1},\qquad
    n_{p,2j}=3p^j\qquad (p\ge5),\\
    \epsilon_p&=\mathbf1_{\,p\mid 5q_p(2)},\qquad
    q_p(2)=(2^{p-1}-1)/p.
   \end{aligned}                                                     \tag{2}
   $$
3. For $U=F$ or $U=Y_X$ at any fixed rational $X$, and any
   $H(x,Z)\in\mathbb Q[x,Z]$ of $Z$-degree $m\ge1$,
   $$
     \lim_{N\to\infty}\frac{\log\mathcal D_N(H(x,U))}{N}
      =\sum_{j=1}^m\left(\frac1{3j-1}+\frac1{3j}\right).
                                                                        \tag{3}
   $$
   For integral $H$ and integral initial value, a multiplier is
   $\prod_{j=1}^m D(N/(3j-1))D(N/(3j))$. A fixed common
   denominator of $H$ and the $m$th power of a denominator of $X$
   suffice in addition for rational data.

Thus a hypothetical rational $\theta$ selects a rational series of
the larger radius with the advertised arithmetic cost. The proof of
parts 2 and 3 is in [the local calculation](arithmetic.md).
[Theorem 2](matching.md) changes the companion and attains
$31/42$ at radius $1/5$, or an upper rate $27/40$ at radius $r$.
[Theorem 3](pullback.md) makes the rate arbitrarily small while
keeping a strict radius gain at the regular initial value.

## 3. The logarithm and the endpoint

On $0\le x\le\alpha$ write $s=\sin(2u)$ with
$0\le u\le\pi/4$, and $z=e^{iu}$. Then
$$
 w=\frac{1+x}{1-x}=\cos u+\sin u=W(z),\qquad
 W(z)=\frac{1+i}{2z}+\frac{1-i}{2}z,\qquad
 du=\frac{2T(x)}{1-x}\,dx .
$$
Use the factors
$$
 R_A=\frac{1+w}{2},\qquad R_B=w,\qquad
 C_n(z)=3-2W(z^n),\qquad C_6^*(z)=4w^2-6w+3.
$$
Here $R_A,R_B$ denote rational functions of $z$ via $w=W(z)$.
Since $W(z^{-3})=3w-2w^3$, we get
$C_1=(1-5x)/(1-x)$ and $C_{-3}=P/(1-x)^3$. In particular
$$
 \begin{aligned}
 C(z)&=R_A^{48}R_B^{-104} C_1^5 C_{-3}^{15}, &
 C_+(z)&=R_A^{48}R_B^{-24}(C_1 C_6^*)^{15},\\
 (L,L_+)&=(\log C,\log C_+), &
 (A,E)&=-\frac14\int_0^u (L,L_+)\,du .
 \end{aligned}                                                       \tag{4}
$$
Indeed $C_1 C_6^*=1-8(w-1)^3$. All factors are positive on the arc.
Expansion gives $(L,L_+)=(-216,24)x^2+O(x^3)$ and
$(A,E)=(36,-4)x^3+O(x^4)$.

To compute the first two contributions let
$I=\int_0^{\pi/4}\log\cos v\,dv$, $J=\int_0^{\pi/4}\log\sin v\,dv$.
Reflection about $\pi/4$ and the double-angle formula give
$I+J=-(\pi/2)\log2$. The substitution $y=\tan v$ gives
$I-J=\int_0^1(-\log y)/(1+y^2)\,dy=G$ by expansion, with summable
absolute integrals. Now
$$
 w=\sqrt2\cos(u-\pi/4),\qquad
 R_A=\sqrt2\cos(u/2)\cos(u/2-\pi/4).
$$
Integrating gives
$$
 \int_0^{\pi/4}\log R_B\,du=G/2-(\pi/8)\log2,\qquad
 \int_0^{\pi/4}\log R_A\,du=G-(3\pi/8)\log2.
$$

For the last two contributions set $g(v)=\log(3-2\sqrt2\cos v)$.
The substitution $v=nu-\pi/4$ gives the full half-period integral
$$
 \int_0^{\pi/4}(\log C_1+3\log C_{-3})\,du
     =\int_{-\pi}^{0}g(v)\,dv=\pi\log2.
$$
Indeed $g(v)=\log2+2\operatorname{Re}\log(1-e^{iv}/\sqrt2)$
and each nonconstant term of the uniformly convergent cosine
series integrates to zero. Thus the integral of $L$ is $-4G$.
For the second logarithm the needed identity is
$$
  \int_0^{\pi/4}\log(C_1 C_6^*)\,du=\pi\log2-8G/3 .
$$
The [angle calculation](angles.md) proves it by a finite distribution
of the sine series. Hence the integral of $L_+$ is also $-4G$.
This proves $A(\alpha)=E(\alpha)=G$. Finally
$t(\alpha)=1$, so $B(\alpha)=6\operatorname{Li}_2(1)=\pi^2$
by the [Basel identity, DLMF 25.6.1](https://dlmf.nist.gov/25.6.E1).

## 4. Continuation and exact radii

The binomial expansion of
$T=(1-x)^{-1}(1-4x/(1-x)^2)^{-1/2}$ has integer coefficients,
as does $1/T=QT$. From $t=2x(1+t^2)/(1-x)^2$ it follows
recursively that $t\in2x\mathbb Z[[x]]$. This gives the claimed
coefficient fields and $B=1440x^4+O(x^5)$.

Write $L_0=L$ or $L_+$ according to $U_0$, and put $v=t+t^{-1}=(1-x)^2/(2x)$. Logarithmic differentiation of
(1) and $d\log t=(1-x)T\,dx/x$ yield
$$
 \begin{aligned}
 R&=\frac{(1-t^5)^2}{(1-t^4)(1-t^6)}
     =\frac{(v^2+v-1)^2}{(v+2)v(v^2-1)},\\
 F'&=T\,M,\qquad
 M=-\frac{aL_0}{2(1-x)}+360b\,\frac{1-x}{x}\log R .                     \tag{5}
 \end{aligned}
$$
The rational expression for $R$ has value one at $x=0$. Its zeros
and poles can only come from $v=-2,0,\pm1,(-1\pm\sqrt5)/2$.
For $-2\le v\le0$ the equation $x+x^{-1}=2+2v$ has both roots
on the unit circle. For $0<v\le1$ the smaller root is at least
$2-\sqrt3>1/5$. Thus $\log R$ is regular in $|x|<2-\sqrt3$, and
the apparent division by $x$ in (5) is removable.

The three zeros of $P$ are $(q\xi-3)^{-1}$ for $\xi^3=1$.
The real one exceeds one. The conjugate pair has common modulus
$r$ in the statement. Cubing gives $3.1748<q<3.1749$ and
squaring gives $0.1869<r<0.1870$, while
$0.1715<\alpha<0.1716$. The [replay](replay.py) checks these
inequalities over the rationals. For $E$, use
$$
 1-\frac{64x^3}{(1-x)^3}
      =\frac{(1-5x)(1+2x+13x^2)}{(1-x)^3}.
$$
The quadratic roots have modulus $1/\sqrt{13}>1/5$. Consequently
$M$ is holomorphic up to the claimed radius in each open disk,
with nonzero logarithmic terms on its boundary at the two nonreal
roots of $P$ for $A$, or at $1/5$ for $E$, since $a\ne0$.

The only zero of $Q$ inside either disk is $\alpha$. At that point the
local expansion of $T M$ is a convergent series in integer powers
of $x-\alpha$ times $(x-\alpha)^{-1/2}$. Integrating shows that
$F-F(\alpha)$ is $\sqrt Q$ times a holomorphic germ there.
Therefore $Y_X$ is regular at $\alpha$ exactly for $X=\theta$.
In this case the germ extends throughout the disk. Indeed on the
punctured disk the differential equation
$QY_X'+(x-3)Y_X=-M$ allows continuation along every path and
the local regularity gives trivial monodromy around its only
puncture. For $X\ne\theta$ the germ is regular on $|x|<\alpha$
and has a nonzero inverse square-root term at $\alpha$.

At any of the indicated boundary points $\beta$ the factors $T$ and
$1-x$ are regular and nonzero. Integration of (5) gives a nonzero
$(x-\beta)\log(x-\beta)$ term times a holomorphic unit in $F$,
and hence in $Y_X$. This proves exactness of the larger radius.
It also shows that $F$ and every fixed $Y_X$ are transcendental
over $\mathbb C(x)$ as functions, since continuation around
$\beta$ produces infinitely many branches. This statement gives
no algebraic degree exclusion for $\theta$.

## 5. Comparison and dependencies

The square-root coordinate, the regular-solution test, the
$4,5,6$ dilogarithm combination and the polynomial-rate question
come from [the slit proposal at 8f23ef55a6d508ce2f428339bb9d20ef6ca273ce](https://github.com/alephnan/CatalanTranscendence/tree/8f23ef55a6d508ce2f428339bb9d20ef6ca273ce/approaches/periods/work/PER-proposal-alephnan-20261211-slit).
That unreviewed comparison has a logarithm at $-\alpha$ and
prime thresholds $2p+1,3p$ for almost all $p$. Its Theorems 2–3
and Corollary 4 restrict the divisors to specified roots of unity.
Here $C_1=2(1-\lambda z)(1-\overline\lambda/z)$ with
$\lambda=(1-i)/2$ has non-torsion zeros. The finite congruence
in [the arithmetic proof](arithmetic.md) replaces the corresponding
torsion hypothesis. All statements used from that construction
are derived here. No repository theorem is assumed.

**Source statements checked.** The external inputs are the Basel
sum cited above and the prime number theorems cited in the arithmetic
and matching proofs. These comparisons and the numerical replay are author checks.
