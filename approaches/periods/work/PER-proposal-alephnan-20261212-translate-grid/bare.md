# Covering bounds for the uncorrected primitive

## Rate and hypotheses

**Proved here.** For every reduced $H=a/b\ge0$ with $b>0$, take
$h(x)=(H+1)x/(1+Hx)$ and $w(x)=xh(x)$. Let the finite omitted set
$S\subset\mathbb P^1\setminus\{0,1\}$ contain all preimages of
$\pm i$ under $x,h,w$. These are genuine singularities by
[the pole calculation](poles.md). With $\pi_S,R_j,g$ as in
[the corrected covering estimate](covering.md), take
$$
 D_0\ge\log b-\mathbf1_{2\mid a}\tfrac14\log 2,\qquad
 D_1\ge\log(a+b)+\tfrac12\log 2.
$$
Then for every choice of the two lifts the quantities
$\log R_0-D_0,\log R_1-D_1,g$ have the following strict upper
bounds. This is the input to [the rate test (D6)](direct.md).
The finite costs here are separate from the moving-prime costs in
that test.

| $a+b$ | $a_0$ | $a_1$ | $b_*$ |
| --- | ---: | ---: | ---: |
| 1 | .960 | .706 | .882 |
| 2 through 8 | .45 | .43 | 1.20 |
| At least 9 | −.34 | −.175 | 1.94 |

All numerical inequalities below have a [rational replay](bare.py).
We use (C3) of [the covering estimate](covering.md) with $C<4.38$,
tightening just the numerical enclosure. Use curvature $-1$ and
write $d(u,v)=|(u-v)/(u-\bar v)|$ for pseudohyperbolic separation
in $\mathbb H$. Hyperbolic distance is $2\operatorname{artanh} d$.

## The range $a+b\ge9$

The roots $r,s$ of $w(x)=i$ satisfy
$$
 1/r=u-iv,\qquad 1/s=-H-u+iv,\qquad
 u,v>0,\qquad v^2=u(u+H).
$$
Indeed their reciprocals solve $Y^2+HY+i(H+1)=0$, and the principal
square root of $H^2-4i(H+1)$ has real part greater than $H$.
Both $z=h(r)=i/r$ and $z=s$ therefore satisfy
$|\Im z|\le|\Re z|$. For either such $z$ put
$$
 M_z(y)=\frac{y-i}{y+i}\frac{z+i}{z-i},\qquad
 q=\left|\frac{z+i}{z-i}\right|.
$$
Since $2|\Im z|/(1+|z|^2)\le1/\sqrt2$, we have
$|\log q|\le\log(1+\sqrt2)<.89$. At $y=0,1$ the modulus of
$M_z$ equals $q$ and the absolute logarithmic derivatives are
$2,1$ respectively. Apply (C3) at zero to $M_{h(r)}\circ h\circ\pi_S$
and at one to $M_s\circ\pi_S$. Both omit $0,1,\infty$, using
injectivity of $h$. With $K=5.34$ this gives
$$
 R_0<K/(H+1),\qquad R_1<2K,\qquad
 e^{-D_0}R_0<K2^{1/4}/(a+b),\qquad
 e^{-D_1}R_1<2K/((a+b)\sqrt2).
$$

Take a holomorphic logarithm $L$ of $M_s\circ\pi_S$ on the disk.
By (C3), mapping any smooth disk path to
$\Im L+i(C+|\Re L|)$ in $\mathbb H$ cannot increase hyperbolic
length. Indeed the almost-everywhere speed in the upper half-plane
metric is at most $|dL|/(C+|\Re L|)$. The two images at the marks
have equal height below $K$ and horizontal difference at least
$\pi/2$, since $M_s(0)/M_s(1)$ is purely imaginary. It follows that
$$
 e^{-g}\ge\frac{\pi/2}{\sqrt{(\pi/2)^2+4K^2}},\qquad
 g\le\tfrac12\log(1+(4K/\pi)^2)<1.94 .
$$
This proves the last row of the table.

## An elliptic integral estimate with its normalization

For the smaller parameters we need finer bounds on
$Y=\mathbb P^1\setminus\{0,1,\infty\}$. We derive the required
facts to specify both the derivative and the allowed changes of lift.
On $\mathbb C\setminus[1,\infty)$ use the principal integral
$$
 E(z)=\frac2\pi\int_0^{\pi/2}\frac{dt}{\sqrt{1-z\sin^2t}}
     =\sum_{j\ge0}\binom{2j}j^2(z/16)^j \qquad (|z|<1).
$$
The series follows by the binomial theorem and the elementary
integrals of $\sin^{2j}t$. Its coefficient recurrence gives
$\mathcal L E=0$ with
$\mathcal L f=(z(1-z)f')'-f/4$. Thus the same equation holds for
$E(1-z)$ and both solutions continue along every path in $Y$.

On the plane cut along $(-\infty,0]$ and $[1,\infty)$ put
$$
 \tau(z)=i\,E(1-z)/E(z).
$$
This lies in $\mathbb H$. For $\Im z>0$ the integral gives
$0<\arg E(z)<-\arg(1-z)/2$ and
$-\arg z/2<\arg E(1-z)<0$. Here
$\arg z-\arg(1-z)<\pi$ since $z/(1-z)$ lies in $\mathbb H$.
Conjugation and positivity on $(0,1)$ give the other cases.
At a real cut point in $Y$, the two boundary branches still have
positive imaginary part for $\tau$. Indeed at real $x>1$, the
boundary value of $E(x)$ has positive real part from the portion
$\sin^2t<1/x$ of the integral. Vertical approach is dominated by
the integrable $|1-x\sin^2t|^{-1/2}$, and $E(1-x)>0$. Interchange
the arguments for the other cut.

The differential equation gives the Wronskian identity
$$
                 \tau'(z)=\frac{-i}{\pi z(1-z)E(z)^2}.             \tag{B1}
$$
To fix the constant, differentiate $E(1-z)$ and put
$\cot t=\sqrt z\,y$ for $z>0$. This gives
$$
 z\frac{dE(1-z)}{dz}
   =-\frac1\pi\int_0^\infty
    (1+zy^2)^{-1/2}(1+y^2)^{-3/2}\,dy \ \longrightarrow\ -1/\pi
 \quad(z\downarrow0),
$$
which also implies $E(1-z)=O(\log(1/z))$ there. By (B1),
$\tau(z)+(i/\pi)\log z$ extends holomorphically at zero. A positive
loop there adds $2$ to $\tau$. Since $\tau(1-z)=-1/\tau(z)$, the
two standard loops around $0,1$ based at $1/2$ act by real integral
matrices of determinant one congruent to the identity modulo two.
These loops generate the fundamental group of $Y$. Write $\Gamma(2)$
for the group of all such matrices acting by fractional linear
transformations. Every continued branch of $\tau$ at a point differs
from a chosen branch by some element of $\Gamma(2)$. In particular
every branch is locally univalent and has image in $\mathbb H$.

We will also use that branches above different points cannot coincide.
Here are details to justify this for the extra omitted point used
below. The metric $|\tau'|/\Im\tau$ on $Y$ is single valued.
At zero it is asymptotic to $1/(|z|\log(1/|z|))$, and at one the
analogous estimate follows by $z\mapsto1-z$. To treat infinity,
put $p(z)=z/(z-1)$. The substitution $t\mapsto\pi/2-t$ gives
$E(p(z))=\sqrt{1-z}\,E(z)$ near zero. By (B1),
$(\tau\circ p)'=\tau'$. On the two sides near zero the difference
is $1$ or $-1$ by the logarithmic expansion. Continuation therefore
makes $p$ a metric isometry, interchanging infinity and one.
All three cusps are at infinite distance, so this metric is complete.

A local inverse of $\tau$ can now be continued along every piecewise
smooth path of finite length in $\mathbb H$. At any prospective
stopping time the path lifted to $Y$ is Cauchy in the complete
metric, by equality of lengths. Near its limit choose a simply
connected neighborhood. The branch there agrees along the final
part of the lift and has nonzero derivative at the limit, giving
continuation. The monodromy theorem in $\mathbb H$ gives a single
inverse function $\lambda:\mathbb H\to Y$. Continuing the inverse
identity along paths in $Y$ gives $\lambda(\tau(z))=z$ for every
branch, as claimed.

For any rational map $Z$ taking $\mathbb P^1\setminus S$ into $Y$,
a chosen branch of $\tau\circ Z\circ\pi_S$ continues to the disk.
Schwarz–Pick and (B1), for $z=Z(c)$ and $Z'(c)\ne0$, give
$$
 R_c\le
 \frac{2\pi|z(1-z)|\Re(\overline{E(z)}E(1-z))}{|Z'(c)|}.       \tag{B2}
$$
In this formula we take principal branches away from the cuts.
For the two-point bound we have
$$
 e^{-g}\ \ge\ \inf_{\gamma\in\Gamma(2)}
 d\big(\tau(Z(0)),\gamma\tau(Z(1))\big).                      \tag{B3}
$$
If $Z$ also omits $z'\in Y$ on the punctured sphere, multiply
the right side of (B2) by the improvement factor
$$
 \frac{2s\log(1/s)}{1-s^2},\qquad
 s=d\big(\tau(z),\tau(z')\big).                              \tag{B4}
$$
Indeed choose the branch at the mark to be the displayed $\tau(z)$.
Its continuation on the disk misses $\tau(z')$ by the inverse
identity. An isometry from $\mathbb H$ to the disk sending this
omitted point to zero produces a nonvanishing disk map $f$ with
modulus $s$ at the mark. Apply Schwarz–Pick to $-\log f$ in the
right half-plane to get $(1-|z_c|^2)|f'(z_c)|\le2s\log(1/s)$,
in place of the bound $1-s^2$. The factor in (B4) is increasing
in $s$, since $t/\sinh t$ decreases for $t=-\log s>0$.

## The case $H=0$

Here $w=x^2$, so the four roots of $-1$ are omitted. With
$\alpha=e^{i\pi/4}$ the map
$$
 Z(x)=-\left(\frac{x-\alpha}{x+\alpha}\right)^2
$$
takes the punctured sphere into $Y$. Its values at $0,1$ are
$-1,r=(\sqrt2-1)^2$ respectively and the absolute logarithmic
derivatives are $4,2\sqrt2$. Equation (C3) at zero and (B2) at
one give
$$
 R_0\le C/2<2.19,\qquad
 R_1\le\pi(1-r)E(r)E(1-r)/\sqrt2<2.857 .
$$
These imply the two diagonal bounds in the first row.

The lift of $r$ is purely imaginary. One lift of $-1=p(1/2)$
is $i\pm1$, using $\tau(1/2)=i$ and the identity for $p$ above,
continued along $(0,1/2]$ with boundary values at its image.
For $\gamma=\left(\begin{smallmatrix}A&B\\ C&D\end{smallmatrix}\right)
\in\Gamma(2)$ the ratio of real to imaginary part at
$\gamma(i\pm1)$ is $(\pm A+B)(\pm C+D)+AC$, an odd integer.
For a point $x+iy$ with $|x|\ge y>0$ the least pseudohyperbolic
separation from the positive imaginary axis occurs at
$i\sqrt{x^2+y^2}$ and is at least $\sqrt2-1$. By invariance in
(B3) we can vary the lift of $-1$ instead of the lift of $r$.
Thus $g\le\log(1+\sqrt2)<.882$.

## The 21 reduced parameters with $2\le a+b\le8$

The following is a **finite certificate** for the middle row of
the table. Set
$$
 p=\frac{i}{1+H-iH},\qquad
 u,v=\frac{iH\pm\sqrt{4i(1+H)-H^2}}{2(1+H)}
$$
with the plus sign for $u$ and principal square root. Thus $h(p)=i$
and $w(u)=w(v)=i$. Define
$$
 Z_{ABC}(x)=\frac{x-A}{x-C}\frac{B-C}{B-A},\qquad
 Z_0=Z_{p,\bar p,u},\qquad Z_1=Z_{u,v,\bar u}.
$$
Apply (B2) to $Z_0$ at zero and $Z_1$ at one. Only for $H=1$
also use (B4), with $z'=Z_0(v)$ and $Z_1(p)$ respectively. These
values are omitted since the maps are Möbius. The replay checks
$s<.30,.38$ respectively, and upper bounds $1.21,.97$ on the
logarithms of the reciprocals of these **thresholds**. It uses
monotonicity in (B4). The resulting upper bounds for
$e^{-D_0}R_0,e^{-D_1}R_1$ are below $1.505332,1.525956$.

For $t=\tau(Z_1(0))$ and $s=\tau(Z_1(1))$ the replay checks
$$
 \Im t>.69,\qquad \Im s>.98,\qquad
 |\Re(t-s)|<1,\qquad d(t,s)^2>.302^2 .
$$
If the lower left entry of $\gamma\in\Gamma(2)$ is nonzero, its
absolute value is at least $2$. Hence
$\Im\gamma s\le1/(4\Im s)<\Im t/2$, giving $d(t,\gamma s)>1/3$.
Otherwise $\gamma$ acts as translation by an even integer and
the minimum occurs at zero translation. Thus (B3) gives
$e^{-g}>.302>e^{-1.20}$.

## Replay details

Run `python3 -B bare.py`. Real intervals have endpoints on
$2^{-96}\mathbb Z$, rounded outwards by integer arithmetic including
integer square root. Complex boxes use the principal square root
$a+i\Im z/(2a)$, $a=\sqrt{(|z|+\Re z)/2}$, with checks excluding
the cut and every zero denominator. For the integral use three
steps of
$$
 E(z)=(1+y)E(y^2),\qquad
 y=\frac{1-\sqrt{1-z}}{1+\sqrt{1-z}}.
$$
Indeed $z=4y/(1+y)^2$ and the chain rule gives
$\mathcal L_z((1+y)E(y^2))=
y(1+y)^2(\mathcal L E)(y^2)/(1-y)$. The holomorphic solution at
zero with value one is unique by the coefficient recurrence.
Continuation gives the identity on the slit plane since $|y|<1$.
The final argument has modulus at most $1/4$ as checked in the
replay. Each series coefficient has modulus at most one, so the
first 20 terms have error at most $4/(3\cdot4^{20})$ before the
three prefactors are applied.

The gamma bound in [the covering estimate](covering.md) and
$3.14159<\pi<3.14160$ give $C<4.38$. The latter enclosure uses
Machin's formula and alternating arctangent sums. Each exponential
comparison uses a strict lower bound by the Taylor polynomial of
degree 19 at zero for nonzero real arguments, including negative
ones. No floating point evaluations enter the certificate.
