# Descent by a cycle of three cusps

Here $s$ is either real square root of $3$, $g=G/2$, $\kappa=\pi^2/16=2\gamma$, and
$$
 \lambda=(s+i)/2,\qquad \lambda^2=i\lambda+1,\quad \lambda^3=i,\quad k=1-s.
$$
We derive the nonhomogeneous generating function of [(1)](proof.md) directly.

## The four solutions

Set $w^2=t$, $v^2=1-t$ with positive signs on $(0,1)$,
$$
 \mathcal L=\frac d{dt}t(1-t)\frac d{dt}-\frac14,\quad
 E(t)=\sum_{n\ge0}\binom{2n}n^2(t/16)^n,\quad
 h(u)=\kappa E(u^2)+W(u),\quad
 W(u)=-\frac u4\sum_{n\ge0} e_n u^{2n},\quad
 e_n=\left(\frac{4^n}{(2n+1)\binom{2n}n}\right)^2 .
$$
Matching coefficients gives $\mathcal L E=0$, $\mathcal L h(w)=-1/(16w)$ and, by reflection, $\mathcal L h(v)=-1/(16v)$. The value of $h$ at $1$ is $g$ and the function is regular there. Indeed integrating by parts gives $\sqrt{e_n}=\int_0^1(1-y^2)^n\,dy$. Use this twice, sum the geometric series, set $y=\cos\theta$ in one integral and use the arctangent in the other. Combining with the binomial integral for $E$ yields
$$
 h(u)=\frac14\int_0^{\pi/2}
      \frac{\arccos(u\sin\theta)}{\sqrt{1-u^2\sin^2\theta}}\,d\theta .
$$
The quotient is bounded by $\pi/2$ for $0\le u<1$. At $u=1$ this gives $\tfrac14\int_0^{\pi/2}\theta/\sin\theta\,d\theta=g$ by integration by parts and $\int_0^1(-\log y)/(1+y^2)\,dy=G$. The quotient $\arccos z/\sqrt{1-z^2}$ is regular at $z=1$ by the series of $\arcsin(y)/y$ with $y^2=1-z^2$, so the integral also gives analytic continuation across $u=1$. In particular
$$
 V(t)=h(v)-g E(t)
$$
is the power series over $\mathbb Q$ with zero constant and forcing $-1/(16v)$.

Introduce $J(u)=h((1-u)/(1+u))/(1+u)$. With
$$
 \Lambda(u)=4u/(1+u)^2,\quad w=2p/(1+p^2),\quad v=(1-p^2)/(1+p^2),
$$
one has $E(\Lambda(w))=(1+w)E(t)$ and $E(t)=(1+p^2)E(p^4)$. For the first identity differentiate $(1+w)^{-1}f(\Lambda(w))$ in $\mathcal L$ to get
$$
 \mathcal L[(1+w)^{-1} f(\Lambda(w))]
  =\frac{1-w}{w(1+w)^2}(\mathcal L f)(\Lambda(w)).
$$
For $f=E$ the solution at zero is regular with value one. The coefficient recurrence at zero excludes fractional powers, giving the identity. Substitution $w=p^2$ in that identity gives the second. Consequently
$$
 \begin{array}{c|cccc}
 f & h(v)&h(w)&J(w)&J(v)\\ \hline
 -16\mathcal L f&1/v&1/w&1/[w(1+w)]&1/[v(1+v)]\\
 f|_{t=0}&g&\kappa&g&\kappa/2
 \end{array}                                                        \tag{5}
$$
At $t=1$ interchange $w,v$. At $t=0$ subtracting the listed constant times $E$ leaves, respectively,
$$
 V(t),\quad W(w),\quad V(\Lambda(w))/(1+w),\quad W(p^2)/(1+v).           \tag{6}
$$

## The rational coordinate

Put
$$
 \begin{aligned}
 Y_s&=\lambda^2 h(v)-i\lambda^2 h(w)-i\lambda J(w)+iJ(v),\\
 p&=(1+i)u,\quad P=1+2u+2u^2,\quad Q=1-2u+2u^2,\quad x=uQ/P,\\
 D_s&=\frac{P}{(1-ku)(1+p^2)},\qquad
 A_s=D_s E(t)=\frac{P}{1-ku}E(-4u^4),\qquad T_s=D_sY_s .
 \end{aligned}                                                      \tag{7}
$$
Here $u=x+O(x^2)$ at the origin. Equation (5) gives $Y_s(0)=X_s=g+s\gamma$ and $Y_s(1)=\lambda X_s$ in the $t$ coordinate.

With $\Theta=x\,d/dx$ let
$$
 \begin{aligned}
 \mathcal M_s&=(1-10x-2x^2)\Theta^2+((-10+2s)x-4x^2)\Theta
                          -(3-s)x-2x^2,\\
 f_s&=-16\mathcal L Y_s
   =\lambda^2/v-i\lambda^2/w-i\lambda/[w(1+w)]+i/[v(1+v)] .
 \end{aligned}
$$
The chain rule gives the identities
$$
 \begin{aligned}
 \mathcal M_s[D_s y(t)] &= C_s\,(\mathcal L y)(t),\\
 C_s&=(1-10x-2x^2)D_s\,(\Theta t)^2/[t(1-t)],\quad
 C_s f_s=8(1+s)x .
 \end{aligned}                                                    \tag{8}
$$
For verification, $x'(u)=(1-2u-2u^2)^2/P^2$ and $1-10x-2x^2=(1-2u-2u^2)^3/P^2$. In the first line the coefficients of $y''$, $y'$, $y$ after substituting (7) are $C_s t(1-t)$, $C_s(1-2t)$, $-C_s/4$ respectively. [The replay](replay.py) also checks these rational identities. Thus $\mathcal M_s A_s=0$, $\mathcal M_s T_s=-(1+s)x/2$. Comparing coefficients gives
$$
 A_s=\sum a_n x^n,\qquad T_s=X_s A_s-B_s,\qquad B_s=\sum b_n x^n
$$
with exactly (1).

## The first branch point

The map $S:p\mapsto (1+ip)/(1-ip)$ cycles $0,1,i$, has order three and fixes $x$. It acts by
$$
 (w,v)\mapsto (1/v,-i w/v),\qquad t\mapsto1/(1-t).
$$
Write $Sy$ for $v^{-1} y(1/(1-t))$ using these signs. Direct differentiation gives $\mathcal L(Sy)=-v^{-3}(\mathcal L y)(1/(1-t))$. Substitution in (5) gives $-v^{-3} f_s(1/(1-t))=\lambda f_s(t)$ with the same signed substitutions. Thus $S Y_s-\lambda Y_s$ solves the homogeneous equation. It is regular in $w$ near zero and vanishes there by the two endpoint values. In the $w$ coordinate the indicial polynomial is a nonzero multiple of $n^2$, so the difference vanishes identically. Also $D_s(Sp)=D_s(p)/(\lambda v)$, using $D_s=(1+p)/((1+ip)(1-ku))$. It follows that $T_s(Sp)=T_s(p)$.

We detail the continuation in this identity. Work on $0<u<c=(\sqrt3-1)/2$ with the positive square root in $c$. The point $t=8iu^2/(1+2iu^2)^2$ is in the upper half-plane. On that half-plane the roots $w,v$ continued from $(0,1)$ have positive real parts, with $\Im w>0$ and $\Im v<0$. The transformation above preserves those choices and the upper half-plane. The four functions are single-valued there by the differential equation and (5). Hence the identity at the origin holds up to the fixed point $p=(1+i)c$ and around it on the same branches.

At this fixed point $x=1/\alpha=(-5+3\sqrt3)/2$ and $x-1/\alpha$ vanishes to order three. Both $Y_s$ are regular there. Although $D_s$ may have a simple pole, invariance excludes such a pole in $T_s$, since $S$ has a primitive cube root as derivative. The invariant regular germ is a regular germ of $x$. Indeed a local cube root of $x-1/\alpha$ gives a parameter in which $S$ acts by that cube root of unity. This proves regularity at the first branch point for **both** signs.

The only possible finite singularities of (8) are $0,1/\alpha,1/\beta$. The path just used maps monotonically to the interval $0<x<1/\alpha$, by the formula for $x'(u)$ above. The solution $T_s$ is regular at both ends. Based loops there generate the fundamental group in the disk $|x|<1/|\beta|$ punctured at those two points, so continuation is single-valued on the disk and regular throughout. This proves the analytic assertion used in the [real limits](proof.md#the-real-limits).
