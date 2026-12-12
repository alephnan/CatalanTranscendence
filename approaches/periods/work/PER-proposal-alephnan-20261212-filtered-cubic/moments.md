# The signed errors as moments

Use [the recurrence and constants](proof.md). For either sign of $s$, write
$$
 T_s(x)=\sum_{j\ge0}(a_j X_s-b_j)x^j,\qquad
 F(x)=1-10x-2x^2,\quad \Theta=x\,d/dx,
$$
$$
 \mathcal M_s=F\Theta^2+(\Theta F+2sx)\Theta-(3-s)x-2x^2 .
$$
[The cubic calculation](inputs.md#identifying-the-real-limits) gives regularity of $T_s$ at zero and $1/\alpha$ on the principal germ. The equation $\mathcal M_s T_s=-b_1 x$ has no other finite singularity except $1/\beta$. It follows that this germ is single-valued on the plane cut along $(-\infty,1/\beta]$. Indeed after puncturing at $0,1/\alpha$ the two small loops based on their connecting interval generate the fundamental group, and both act trivially.

## Jump of the reciprocal transform

Set
$$
       C_s(z)=z^{-1}T_s(1/z),\qquad V(y)=C_s(-2y) .
$$
Then $C_s$ is analytic off $[\beta,0]$ and vanishes at infinity. In $x=1/z$, $T_s(x)=x^{-1}V(-1/(2x))$. Substitution gives
$$
                        \mathcal M_{-s}V=b_1/2                         \tag{7}
$$
with variable $y$. In fact $\Theta_x$ on $x^{-1}V$ acts by $-1-\Theta_y$ on $V$, and after removing $x^{-1}$ one multiplies the equation by $-2y^2$.

At $y=0$, $V=O(1+|\log y|^2)$ locally on a slit neighborhood. To see this write $A_s(y)=\sum a_j(s)y^j$ as in [the cubic input](inputs.md) and use its Wronskian identity to obtain
$$
       \Theta_y\big\{F A_{-s} A_s\Theta_y(V/A_{-s})\big\}
                       =(b_1/2) A_s.
$$
The two integrations against $dy/y$ give the stated bound because both homogeneous series have unit constant.

At $a=1/\alpha$ the exponents of (7) are $0$ and $\eta=2s/F'(a)=-s/(3\sqrt3)$. Thus each local branch is a sum of a regular function and a constant times $(y-a)^\eta$ times a regular function with nonzero value there. For clarity, substituting powers of $y-a$ into the homogeneous equation gives indicial factor $a^2 F'(a) j(j-\eta)$ at exponent $j$. There is a regular particular solution with arbitrary constant since this factor is nonzero for every positive integer. Substituting exponents $\eta+j$ gives the second homogeneous series with arbitrary leading coefficient. Both recurrences converge locally, since after division by the degree-two indicial factor the finitely many preceding coefficients have bounded multipliers.

Consequently
$$
  \omega_s(t)=\frac{C_s(t-i0)-C_s(t+i0)}{2\pi i},\qquad \beta<t<0,
$$
is real and integrable, and Cauchy's coefficient integral deformed around the cut gives
$$
              a_j X_s-b_j=\int_\beta^0 t^j\omega_s(t)\,dt
                         \qquad(j\ge0).                                \tag{8}
$$
The endpoint circles disappear by the two bounds just obtained. The density cannot vanish identically since that would give $X_s=0$ and $a_1 X_s-b_1=0$, whereas $b_1\ne0$.

## Signs and comparison of the two jumps

Write $a=1/\alpha$ as above. For each sign the real function $\phi_s(y)=\omega_s(-2y)$ solves the equation $\mathcal M_{-s}\phi_s=0$ on $(0,a)$. It has at most one zero there. Otherwise between two distinct zeros there would be a positive maximum or a negative minimum, since the solution is nontrivial. At a stationary point
$$
           \phi_s''(y)=\frac{3+s+2y}{yF(y)}\,\phi_s(y),
$$
which excludes either extremum. Any interior zero is simple by uniqueness.

The two integrations near zero used after (7) give more precisely
$$
       V(y)=\tfrac{b_1}{4}\log^2(-y)+c_s\log(-y)+d_s
                                  +O(|y|(1+|\log y|^2))
$$
with real constants. Indeed the coefficient of the first logarithm after one integration is $b_1/2$, the other factors have constant one, and all constants are real on the negative $y$ axis. At $z=t-i0$ one has $y=-t/2+i0$, so $\log(-y)$ has boundary value $\log y-i\pi$. Thus
$$
                   \phi_s(y)=-\tfrac{b_1}2\log y+O(1)
$$
has the sign of $b_1$ near zero. The sign near $a$ has to agree. To see this use (2) to write
$$
 \frac{b_{j+1}}{a_{j+1}}-\frac{b_j}{a_j}
                 =\frac{(-2)^j b_1}{(j+1)^2a_{j+1}a_j}.
$$
The absolute increments decrease eventually since their successive ratio tends to $2/\alpha^2<1$. As the quotients tend to $X_s$, the sign of $(-1)^j(a_j X_s-b_j)$ is that of $b_1$ for all sufficiently large $j$. A last interval of the opposite sign next to $a$ would contradict this by (8). In fact the moment on any closed subinterval strictly past the last zero would eventually dominate the part up to the zero. We have proved
$$
             \omega_+(t)>0,\qquad \omega_-(t)<0\quad(\beta<t<0),
$$
where the signs abbreviate $s=\pm\sqrt3$.

There is also a strict ordering. The ratio
$$
          R(y)=A_{\sqrt3}(y)/A_{-\sqrt3}(y)
              =\left(\frac{1-\alpha y}{1-\beta y}\right)^{1/3}
$$
is positive and strictly decreasing on $(0,a)$ by the logarithmic derivative in [inputs.md](inputs.md). The functions $R\phi_+$ and $-\phi_-$ satisfy the same equation $\mathcal M_{\sqrt3} f=0$. Indeed the homogeneous quotient identity is
$\Theta_y(F A_{\sqrt3}A_{-\sqrt3}\Theta_y(f/A_s))=0$
for $\mathcal M_s f=0$, so changing the denominator from $A_{-\sqrt3}$ to $A_{\sqrt3}$ multiplies $f$ by $R$. Their ratio tends to positive infinity at $a$. The regular terms of $V$ from the two sides cancel in the jump there, leaving nonzero multiples of $(a-y)^{-1/3}$ and $(a-y)^{1/3}$ in $\phi_+$ and $\phi_-$ respectively. The coefficients cannot vanish since each jump is nontrivial. The two positive solutions are therefore independent. Their Wronskian is nowhere zero by uniqueness, so the derivative of the ratio has a strict constant sign, necessarily positive. Dividing by $R$ and using the logarithmic terms at zero proves
$$
        \frac{\omega_+(-2y)}{-\omega_-(-2y)}
                    >\frac{1+\sqrt3}{\sqrt3-1}=2+\sqrt3,
        \qquad \text{strictly increasing in }y\in(0,a).               \tag{8a}
$$

## Filtered sizes and determinant

Set $E_i=A_i X_s-B_i$ in (3). The moment formula gives
$$
 E_i=\int_\beta^0 t^i p(t)^m\omega_s(t)\,dt,\qquad
                   |E_i|\le \exp((-\tau+o(1))n).
$$
At the negative square root the two real $E_i$ have opposite strict signs, since $p$ is nonnegative with only finitely many zeros. Both $A_i$ are positive by (1) and (3). In particular
$$
            A_0 B_1-A_1 B_0=A_1 E_0-A_0 E_1\ne0                      \tag{9}
$$
as an element of $K$. This proves independence of the two filtered rows, without asserting anything about the sign after taking arbitrary lattice combinations.

The unfiltered ratios satisfy $a_j/a_{j-1}=\alpha+O(1/j)$ at both signs by [the input calculation](inputs.md). Hence $a_j=\alpha^j \exp(O(\log j))$ uniformly on $70m\le j\le80m+1$. Nonnegativity of the filter coefficients yields
$$
                      \log A_i = A n + O(\log n)
$$
for either sign and both indices.

To check the maximum in (5), put $z=-u$. The two interior stationary points with $p(-u)>0$ solve
$$
                    2400u^2-822u+70=0 .
$$
Indeed these are the zeros of $70/u-40/(1-5u)-12/(1-6u)$. Compare the two roots and $-\beta$. The larger root gives the maximum. For example, the two roots lie in $(0.15860500,0.15860502)$ and $(0.18389498,0.18389500)$ by squaring, and $-\beta\in(0.19615242,0.19615243)$. Substitution with outward bounds gives $-\log p(-u)/80$ in $(1.844,1.845)$, $(1.7903,1.7905)$ and $(1.863,1.865)$ respectively. Likewise $2.5300<A<2.5302$. These bounds and (6) can all be checked by first scaling each positive logarithm argument by a power of two into $[1,2]$, then using
$$
         \log x=2\sum_{j\ge0}\frac{b^{2j+1}}{2j+1},\qquad
                      b=\frac{x-1}{x+1},
$$
with the first twelve terms and a geometric remainder. The [exact rate check](replay.py) uses sixteen terms with interval endpoints derived from integer square roots. It gives $2.53009609<A<2.53009610$, $1.79037131<\tau<1.79037132$ and $\delta>0.05506644$.

## Two consequences for nonvanishing

First,
$$
           \frac{E_{1,+}}{E_{0,+}}<\frac{E_{1,-}}{E_{0,-}},\qquad
                 E_{0,+}E_{1,-}-E_{1,+}E_{0,-}<0.                  \tag{9a}
$$
In fact these ratios are the means of $t$ under the two positive densities $p(t)^m\omega_+(t)$ and $-p(t)^m\omega_-(t)$. Their density ratio is strictly decreasing in $t$ by (8a). Writing $d\mu=-p^m\omega_-\,dt$ and $W=\omega_+/(-\omega_-)$, the difference of the means has the sign of
$$
          \int\!\!\int(t-u)(W(t)-W(u))\,d\mu(t)d\mu(u)<0 .
$$
The sign of the determinant follows since $E_{0,+}E_{0,-}<0$.

Second, let $u_\pm,v_\pm$ be the two real embeddings of the input in (4). Put $L_\pm(z)=u_\pm z+v_\pm$. For a nonzero input the elementary conditions
$$
          L_+(z)\ge0,\qquad (2+\sqrt3)L_+(z)-L_-(z)\ge0
                          \quad (z=\beta,0)                          \tag{9b}
$$
imply $t\theta_r-k>0$. Indeed both inequalities hold throughout the interval by affinity. The nonzero affine function $L_+$ is strictly positive in the interior. By (8a),
$$
      t\theta_r-k=\tfrac12\int_\beta^0 p(z)^m
                 \big(L_+(z)\omega_+(z)+L_-(z)\omega_-(z)\big)\,dz>0.
$$
Changing both input signs reverses this conclusion. The sign test depends only on the input and elementary algebraic numbers. Neither (9) nor (9a) guarantees it for the short vector supplied by volume.
