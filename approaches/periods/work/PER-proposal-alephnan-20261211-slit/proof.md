# A square-root connection at every rational slope

## 1. Rate check

The target for the arithmetic input is strict delay of **both** charges
in the coefficientwise $D(N)D(N/2)$ test of
[CDT, Theorem 2.8.4](https://arxiv.org/html/2408.15403v2), while
retaining rational Taylor coefficients and a branch that disappears
at the correct initial value. Write $D(u)=\operatorname{lcm}_{1\le j\le u}j$,
with empty lcm one. For a rational series the prefix through $N$ uses the
lcm of all **reduced** coefficient denominators from $0$ to $N$.
The table gives its natural log divided by $N$ for two instances of
$T F$ below. The last column uses the proved multiplier
$D(N/2)D(N/3)$.

| $N$ | $G$ | $19G+13\pi^2$ | Upper bound |
|---:|---:|---:|---:|
|480|0.8108151|0.8108151|0.8238116|
|900|0.8241082|0.8241082|0.8350814|
|1800|0.8235641|0.8235641|0.8284104|
|Limit|$5/6$|$5/6$|$5/6$|

The arithmetic margin is $3/2-5/6=2/3$. Proceed with the delay
theorem and the classification of the logarithms. Stop direct radial
coefficient estimates. In this coordinate the surviving singularity is at
$-\alpha$, with $\alpha=3-2\sqrt2$. The log radius is
$-1.762747\ldots$, already negative before clearing. Even the
coefficientwise condition is only one hypothesis in CDT. No application
of its holonomy conclusion is made.

## 2. Statement

Take $G=L(2,\chi_{-4})=\sum_{n\ge0}(-1)^n/(2n+1)^2$ with the primitive
character modulo four. Set
$$
 Q(x)=1-6x+x^2,\quad T(x)=Q(x)^{-1/2},\quad
 s=\frac{4x}{(1-x)^2},\qquad t=\frac{s}{1+\sqrt{1-s^2}} .
$$
Use the branches at zero with positive square roots. Use
$\operatorname{Li}_2(z)=\sum_{n\ge1}z^n/n^2$ near zero. Define
$$
\begin{aligned}
 L(x)&=24\log(1+x)-6\log(1-x)-5\log(1+6x+x^2),\\
 A(x)&=3\int_0^x \frac{L(u)T(u)}{1-u}\,du,\\
 B(x)&=90\operatorname{Li}_2(t^4)-144\operatorname{Li}_2(t^5)
                           +60\operatorname{Li}_2(t^6),\\
 F(x)&=aA(x)+bB(x),\qquad
 Y_X(x)=T(x)(X-F(x)),\quad \theta=aG+b\pi^2 .                         \tag{1}
\end{aligned}
$$

**Theorem 1 (proved here).** For $a,b\in\mathbb Z$, $a\ne0$,
the following hold.

1. $F\in\mathbb Q[[x]]$, $Y_X\in\mathbb Q[X][[x]]$. The value by
   continuation from zero to $\alpha$ is $F(\alpha)=\theta$.
   For $X\in\mathbb C$, $Y_X$ extends holomorphically across $\alpha$
   along this path exactly when $X=\theta$. This branch has radius
   $\alpha$ at zero, with a logarithmic singularity at $-\alpha$.
2. For every $N\ge0$, $D(N/2)D(N/3)$ clears the prefix of $F$ and
   of $Y_X$ coefficientwise in the formal parameter $X$.
   For $F$ and $Y_0$ the first coefficient with denominator divisible by
   $p$ occurs at $2p+1$ and the first with denominator divisible by $p^2$
   at $3p$, for every prime $p\ge5$ not dividing $76a$.
3. Take $U=F$ or $Y_X$ with any fixed rational $X$. For
   $P(x,Z)\in\mathbb Q[x,Z]$ of $Z$-degree $m\ge1$, the exact reduced
   prefix log-rate of $P(x,U)$ is
   $$
         \sum_{j=1}^m\left(\frac1{3j-1}+\frac1{3j}\right).              \tag{2}
   $$
   When $P$ and $X$ are integral, a multiplier at every $N$ is
   $\prod_{j=1}^m D(N/(3j-1))D(N/(3j))$. For rational data a fixed
   clearing of $P$ and the $m$th power of a denominator of $X$ suffice
   in addition.

Thus for a prescribed rational slope the hypothesis
$G+(b/a)\pi^2\in\mathbb Q$ would produce a **rational** series regular
at the positive branch point. For a number-field value $X$ the
coefficientwise bound persists after clearing its fixed denominator,
but a different conjugate of $X$ would retain the singularity.
The [arithmetic proof](delay.md) covers parts 2 and 3.
The [orbit calculation](letters.md) gives a limitation within a class
of logarithms in the same angle.

## 3. The two values

As $0\le x\le\alpha$, let $s=\sin\theta_0$ with
$0\le\theta_0\le\pi/2$. Then
$$
  w=\sqrt{1+s}=\frac{1+x}{1-x},\quad
  d\theta_0=\frac{4T(x)}{1-x}\,dx,\quad t=\tan(\theta_0/2).
$$
Write $L_0=3\log w-\log((1+w)/2)$ and $L_2=\log(2w^2-1)$.
In (1), $L=8L_0-5L_2$. We verify
$$
       \int_0^{\pi/2} L_0\,d\theta_0=G,\qquad
       \int_0^{\pi/2} L_2\,d\theta_0=4G/3.                            \tag{3}
$$

For use in both integrals put $I=\int_0^{\pi/4}\log\cos u\,du$ and
$J=\int_0^{\pi/4}\log\sin u\,du$. Symmetry and doubling give
$I+J=-(\pi/2)\log2$. Also
$I-J=\int_0^1(-\log y)/(1+y^2)\,dy=G$ by $y=\tan u$ and geometric
expansion. The absolute integrals of the individual terms sum to a
finite number. With $u=\theta_0/4$ we have
$$
 w=\sqrt2\cos(2u-\pi/4),\qquad (1+w)/2=\sqrt2\cos u\cos(u-\pi/4).
$$
The two log integrals in $du$ from $0$ to $\pi/8$ are respectively
$(\pi/16)\log2+I/2$ and $(\pi/16)\log2+I$. This gives the first
identity. For the second put $y=(\pi/2-\theta_0)/2$. Then
$2w^2-1=1+2\cos(2y)=\sin(3y)/\sin y$, with its limit used at zero.
The integral equals $2(-\pi\log2-J)/3-2J=4G/3$. Consequently
$A(\alpha)=3(8G-20G/3)/4=G$.

For $B$ the series give
$B(\alpha)=(90-144+60)\operatorname{Li}_2(1)=\pi^2$ by
[the Basel sum](https://dlmf.nist.gov/25.6.E1). Its derivative with respect to $\log t$ is regular at $t=1$ by the following identity.
$$
 t\frac{dB}{dt}=360\log R(t),\qquad
 R(t)=\frac{(1-t^5)^2}{(1-t^4)(1-t^6)}
     =\frac{(u^2+u-1)^2}{(u+2)u(u^2-1)},\quad
 u=t+1/t=\frac{(1-x)^2}{2x}.                                        \tag{4}
$$
Here $R(1)=25/24$ by continuity, and the logarithm is real there.

## 4. The positive and negative points

The power series for $T$ is integral, for example by expanding
$((1-x)^2-4x)^{-1/2}$ in powers of $x/(1-x)^2$. Its inverse
$\sqrt Q$ is integral as well. The equation
$t=2x(1+t^2)/(1-x)^2$ gives $t\in 2x\mathbb Z[[x]]$.
These facts prove the asserted coefficient fields. We have
$$
 F'(x)=T(x)\left(\frac{3aL(x)}{1-x}
                   +360b\,\frac{1-x}{x}\log R(t)\right),\qquad
 QY_X'+(x-3)Y_X=-F'/T .                                               \tag{5}
$$
Indeed $d\log t=ds/(s\sqrt{1-s^2})=(1-x)T(x)dx/x$.
The parentheses in (5) are holomorphic at $\alpha$ by (4).
Thus the primitive relative to its value there is $\sqrt Q$ times a
regular germ, by integrating a convergent power series times
$(\alpha-x)^{-1/2}$. This also proves the converse for $Y_X$.

For $|x|<\alpha$ one has $|s|<1$ and $|t|<1$ by the series for $t$
with nonnegative coefficients. The logarithms in $L$ are regular there.
At $x=-\alpha$, $u=-4$ in (4) and the rational function there is
finite and nonzero. Along the path from zero the logarithm has no
singularity there. The term $-5\log(1+6x+x^2)$ does have a logarithm
there with nonzero coefficient in (5), and $Q(-\alpha)\ne0$.
Integration gives a nonzero multiple of
$(x+\alpha)\log(x+\alpha)$ times a holomorphic unit, plus a regular germ.
This proves the radius assertion, and shows that $F$ and $Y_X$ are
transcendental as functions for every fixed $X$ by their infinite
monodromy. No conclusion about the arithmetic nature of an endpoint
follows from this functional statement.
