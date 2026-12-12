# Descent by the Landen involution

All constants and the recurrence (1) are as in the [rate check](proof.md).
Take one real sign of $s=\pm\sqrt 2$ at a time. Write
$$
 E(x)=\sum_{j\ge0}\binom{2j}j^2\frac{x^j}{16^j},
 \qquad K(t)=\frac{\pi}{2}E(t^2)
       =\int_0^{\pi/2}\frac{d\phi}{\sqrt{1-t^2\sin^2\phi}},
 \qquad C(t)=K(\sqrt{1-t^2}).
$$
The integral equality follows by expansion and the recurrence of
$\int_0^{\pi/2}\sin^j\phi\,d\phi$. Define the density
$F_s(t)=(K(t)+s C(t)/2)/4$ for $0<t<1$.

## Initial moments

Put $J_j=\int_0^1 t^j K(t)\,dt/4$ and
$h_j=\int_0^1 t^j C(t)\,dt/4$. Substituting $t=xy$ gives
$$
 h_j=\tfrac14\left(\int_0^{\pi/2}\sin^j\phi\,d\phi\right)^2.
$$
Indeed the density of $xy$ for the measures
$dx/\sqrt{1-x^2}$ and $dy/\sqrt{1-y^2}$ on $[0,1]$ is
$\int_t^1 dx/\sqrt{(1-x^2)(x^2-t^2)}=C(t)$ by setting
$x^2=1-(1-t^2)\sin^2\phi$.

Integration first in $t$ gives
$$
 J_0=\tfrac14\int_0^{\pi/2}\frac{\phi}{\sin\phi}\,d\phi=g,
 \qquad J_1=\tfrac14\int_0^{\pi/2}\frac{d\phi}{1+\cos\phi}=\tfrac14.
$$
For $J_0$ integrate by parts with $\log\tan(\phi/2)$ and use
$\int_0^1(-\log y)/(1+y^2)\,dy=G$ by finite geometric expansion
and dominated convergence. In particular $M_j=J_j+s h_j/2$
satisfies $M_0=X_s$ and $M_1=(2+s)/8$.

The series gives $(t(1-t^2)K')'=tK$. Both $K$ and $C$ solve
this equation, the latter by reflection in the variable $t^2$.
At $t=1$ the flux $t(1-t^2)K'$ tends to 1. In fact it vanishes
at zero and $\int_0^1 tK(t)\,dt=1$. This also gives at most
logarithmic growth of $K$ there. Integrating the equation
against $t^{j-1}$ by parts twice gives
$$
 j^2 M_j-(j-1)^2 M_{j-2}=\tfrac14\qquad(j\ge2),                 \tag{M1}
$$
where $h_j$ alone satisfies the homogeneous recurrence by its
squared integral.

Use $a_{2l}=\binom{2l}l^2/16^l,\ a_{2l+1}=0$ and
$b_j=M_j-a_j X_s$. Then $b_j$ belongs to $\mathbb Q(s)$.
For use in [the prime calculation](primes.md), (M1) gives
$$
 \begin{aligned}
 h_{2l+1}&=\tfrac14\left(\frac{4^l}{(2l+1)\binom{2l}l}\right)^2,\\
 b_{2l}&=a_{2l}\sum_{j=0}^{l-1} h_{2j+1},\\
 b_{2l+1}&=h_{2l+1}\left(\frac{s}{2}+\sum_{j=0}^l a_{2j}\right).
 \end{aligned}                                                     \tag{M2}
$$
For example the increment after dividing the even recurrence by
$j^2 a_j$ is $1/(4 j^2 a_j)=h_{j-1}$. The odd increment uses
$1/(4j^2 h_j)=a_{j-1}$.

## The change of variable and the diagonal

Set $u=(1-t)/(1+t)$ and $V(t)=t(1-t)/(1+t)$. Then
$$
 V(u)=V(t),\qquad K(u)=(1+t)C(t)/2,\qquad C(u)=(1+t)K(t).
$$
For a direct verification of the elliptic identity,
$(1+t)^{-1} E(4t/(1+t)^2)$ solves
$(t(1-t^2)f')'=tf$ by substitution in
$(x(1-x)E')'=E/4$. It is analytic at zero with value one,
hence equals $E(t^2)$ by the coefficient recurrence.
Since $1-u^2=4t/(1+t)^2$, this gives the last identity and
the involution gives the other. Consequently
$$
                 F_s(u)\,|du|=\frac{s}{1+t}F_s(t)\,dt.              \tag{M3}
$$

For a rational function with only possible poles at $-1,\infty$,
write $[\,\cdot\,]_{\rm pol}$ for its polynomial part at infinity.
There are unique polynomials $P_j,Q_j$ such that
$$
 V(t)^j=P_j(t)+\frac{Q_j(u)}{1+t}.
$$
Indeed $P_j=[V(t)^j]_{\rm pol}$ and every proper part is a
linear combination of $(1+t)^{-l}$ for $l\ge1$.
Applying the involution shows $Q_j=[2V(t)^j/(1+t)]_{\rm pol}$.
In the integral against $F_s$, the second term therefore gives
$s/2$ times the integral of $Q_j$ by (M3).
Put
$$
 R(z)=\frac{1-z}{1+z},\qquad D_s(z)=1+\frac{s z}{1+z},
 \qquad M(z)=\sum_{k\ge0}M_k z^k.
$$
At infinity $V(1/z)=-R(z)/z$. Taking constant terms now gives
$$
 \int_0^1 V(t)^j F_s(t)\,dt=(-1)^j[z^j]R(z)^j D_s(z) M(z)
                          =A_j X_s-B_j.                            \tag{M4}
$$
Here the last equality is coefficientwise, with $M_k=a_k X_s+b_k$.
The coefficient of the formal constant $X_s$ gives $A_j$ and
the negative of the remaining term gives $B_j$.

To check the recurrence, write $\Theta_w=w\,d/dw$ for any variable $w$.
Take the branch $z=-x+O(x^2)$ of $x=-z/R(z)$ and put
$U=1+2z-z^2$, $W=1-6x+x^2=U^2/(1-z)^2$. The generating function
of (M4) is
$$
 Y(x)=\frac{D_s(z)M(z)}{1-\Theta_z\log R(z)}
       =\frac{1-z}{1+(1-s)z}M(z).
$$
For instance, summing the constant terms gives the residue of
$D_s(z) M(z)\,dz/(z+xR(z))$ at its small simple root.
By (M1),
$$
 \big((1-z^2)\Theta_z^2-2z^2\Theta_z-z^2\big)M
                    =\frac{z}{4(1-z)}+\frac{s z}{8}.
$$
Substituting $\Theta_x=(1-z^2)\Theta_z/U$ in
$$
 \big(W\Theta_x^2+(\Theta_x W+2sx)\Theta_x-(2-s)x+x^2\big)Y
$$
gives $(1+z)/(1+(1-s)z)$ times the preceding operator on $M$,
thus $-(2+s)x/8$. Comparing coefficients proves (1) separately
for $A_j$ and $B_j$. In particular
$$
 A(x)=\sum_{j\ge0}A_j x^j
     =\frac{1-z}{1+(1-s)z}E(z^2),\qquad
 z=\frac{x-1+\sqrt{1-6x+x^2}}2 .                                  \tag{M5}
$$

## Signs

The involution fixes $c=\sqrt2-1$. On $(0,c)$, the function
$C(t)/K(t)$ decreases strictly from infinity to $\sqrt2$ by
the integral formula and the Landen identity. Also $V$ increases strictly
from 0 to $\beta$. Pairing the halves in (M4) expresses the
error as a moment of $V$ on $(0,c)$ with density
$$
        W_s(t)=\left(1+\frac{s}{1+t}\right) F_s(t)>0                \tag{M6}
$$
at both signs. In particular the two signed errors are positive.
Writing $Z=C/(\sqrt2 K)$ on that interval gives the strict ordering
$$
 \frac{W_+(t)}{W_-(t)}
    =\frac{\sqrt2+1+t}{\sqrt2-1-t}\frac{Z+1}{Z-1}
      >3+2\sqrt2=\alpha.
$$
Both factors are strictly increasing.

The homogeneous terms $A_j$ are positive as well. For $j=1$
their values are $2-s>0$. At $j=2$ the ratio $A_2/A_1$ is
greater than one at both signs. The ratio recurrence
$$
 \frac{A_j}{A_{j-1}}=6(1-1/j)+\frac{2-(2j-1)s}{j^2}
                     -\frac{(1-1/j)^2}{A_{j-1}/A_{j-2}}
$$
preserves this lower bound for $j\ge3$, and the negative sign
gives a strictly larger ratio at each $j$. Each ratio tends
to $\alpha$ since it eventually exceeds three and its update
then has derivative at most $1/9$, with limit map $x\mapsto6-1/x$.

## Rates of the filtered rows

Use $f$, $n=132m$, $\mathcal A_i,\mathcal B_i$ as in (2).
By (M6), for $i=0,1$ at either sign
$$
 E_{i,s}=\mathcal A_i X_s-\mathcal B_i
    =\int_0^c V(t)^i f(V(t))^m W_s(t)\,dt>0,\qquad
 E_{i,s}=\exp((-\tau+o(1))n),\quad
        0<E_{1,s}/E_{0,s}<\beta.                                    \tag{M7}
$$
The upper estimate uses the maximum in (4). The lower estimate
follows by integration on any fixed subinterval where $f$ is
arbitrarily close to that maximum.

For the other interval, $A(1/w)$ is holomorphic off $[0,\alpha]$.
Indeed (M5) is regular at infinity, and its differential equation
has no other possible singularities except $0,\beta,\alpha$
in the $w$-plane. Continuation is single-valued off the segment,
since on the sphere the complementary domain containing infinity
is simply connected. For any counterclockwise contour enclosing
the segment, in that domain,
$$
      \mathcal A_i=\frac1{2\pi i}
               \int_\Gamma w^{i-1} f(w)^m A(1/w)\,dw .               \tag{M8}
$$
This already bounds the growth by $\exp((A+o(1))n)$ on shrinking
the fixed contour after taking the limsup.

Here the maximum on $[0,\alpha]$ is uniquely attained at
$w_*\in(4,\alpha)$ by the [rate calculation](proof.md).
On $(4,\alpha)$ the upper boundary value in (M8) has strictly
negative imaginary part at each sign. To see this, put $x=1/w$
and $z=(x-1+i\sqrt{(\alpha-x)(x-\beta)})/2$ in (M5), as follows
by approaching $x$ from below the real axis. Thus
$|z|^2=x\le1/4$. In $E(z^2)$ the real part is at least $2/3$
and the absolute imaginary part at most $1/3$ by the series.
Its imaginary part is negative by the integral, since $z^2$
has negative imaginary part. In $M=(1-z)/(1+(1-s)z)$ the
imaginary part is negative. The real part is positive for
$s=\sqrt2$, while for $s=-\sqrt2$ it is negative with
$$
       \frac{|\operatorname{Im}M|}{|\operatorname{Re}M|}
               =\sqrt{\frac{\alpha-x}{x-\beta}}>1 .
$$
This proves the sign of the product.

Deform (M8) onto the lips of the cut on $[4,\alpha]$, retaining
a contour close to $[0,4]$. The latter can be chosen with
$\sup |f|< f(w_*)$ and with fixed one-sided endpoints at $4$,
since the two analytic branches are regular there. The arc
around $\alpha$ contributes zero in the limit at fixed $m$
because the singularity in (M5) is at most inverse square root.
The lips give integration against
$-\operatorname{Im} A(1/(w+i0))\,dw/(\pi w)$, a positive density.
They dominate the remaining contour exponentially. Concentrating
on every fixed neighborhood of $w_*$ yields
$$
 \mathcal A_0=\exp((A+o(1))n),\quad
                  \mathcal A_1/\mathcal A_0\longrightarrow w_*      \tag{M9}
$$
at both signs. It follows from (M7) that
$$
 \Delta=\mathcal A_0\mathcal B_1-\mathcal A_1\mathcal B_0
        =\mathcal A_1 E_{0,s}-\mathcal A_0 E_{1,s}
        =\exp((A-\tau+o(1))n)>0                                    \tag{M10}
$$
for all large $m$. This proves independence even though the
unscaled determinant decays.
