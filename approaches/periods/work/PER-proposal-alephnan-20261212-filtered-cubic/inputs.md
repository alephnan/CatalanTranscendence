# Inputs for the two-row argument

This is the local derivation of the [cubic input](proof.md) used for the filter. It follows the same author’s [#136](https://github.com/alephnan/CatalanTranscendence/pull/136) and [#140](https://github.com/alephnan/CatalanTranscendence/pull/140), both unreviewed. The arguments are included here so the new theorem needs neither package as a hypothesis. See [the scope](scope.md) for the pinned editions.

## Differential equation

Keep $s=\pm\sqrt3$, $k_s=1-s$, $P=1+2u+2u^2$, $Q=1-2u+2u^2$, $x=uQ/P$, $z=-4u^4$, $M_s=P/(1-k_su)$. Take the inverse $u=x+O(x^2)$ at zero. Write
$$
 \begin{aligned}
 \mathcal L_t&=\frac{d}{dt}t(1-t)\frac{d}{dt}-\frac14,\qquad
 E(t)=\sum_{n\ge0}\binom{2n}n^2(t/16)^n,\\
 \Theta&=x\,d/dx,\qquad F=1-10x-2x^2,\qquad
 \mathcal M_s=F\Theta^2+(\Theta F+2sx)\Theta-(3-s)x-2x^2.
 \end{aligned}
$$
Then $\mathcal L_t E=0$. Put $l=(1+i)u$, $w=2l/(1+l^2)$, $v=(1-l^2)/(1+l^2)$, $t=w^2=1-v^2$ and $D_s=M_s/(1+l^2)$. The chain rule gives
$$
 \mathcal M_s[D_s f(t)]=C_s^*\,(\mathcal L_t f)(t),\qquad
 C_s^*=\frac{F D_s(\Theta t)^2}{t(1-t)}.
$$
Indeed $x'=(1-2u-2u^2)^2/P^2$ and $F=(1-2u-2u^2)^3/P^2$. Substitution gives $C_s^*(1-2t)$ and $-C_s^*/4$ as coefficients of $f'$ and $f$ respectively. For $\Lambda(y)=4y/(1+y)^2$, direct differentiation also gives
$$
 \mathcal L_{y^2}\big[(1+y)^{-1} f(\Lambda(y))\big]
       =\frac{1-y}{y(1+y)^2}(\mathcal L f)(\Lambda(y)).
$$
In particular $E(\Lambda(y))=(1+y)E(y^2)$ by uniqueness at zero, since the indicial equation excludes nonintegral powers. Applying this operator identity at $y=l^2$ gives the homogeneous pullback by $M_s$ for *every* solution in $z=l^4$. It follows that
$$
 A_s(x)=\sum a_n(s)x^n=D_s E(t)=M_s E(z).
$$
In fact the recurrence in (1) is coefficient comparison in $\mathcal M_s A_s=0$ with constant one. The same equation has right side $b_1 x$ for $B_s=\sum b_n(s)x^n$ with constant zero.

The reversion $u(x)$ is integral and $A_s$ is integral at odd primes. From the formula for $M_s$, direct differentiation gives
$$
 \frac{d}{dx}\log(A_s/A_{-s})=-2s/F.
$$
Consequently
$$
 \Theta\!\left(F A_s A_{-s}\Theta(B_s/A_s)\right)=b_1 x A_{-s}.
$$
The last identity follows by substituting $B_s=A_s(B_s/A_s)$ in its differential equation. Inverting $\Theta$ twice with zero constants costs at most $\operatorname{lcm}(1,\dots,n)^2$ through index $n$. The other operations are multiplication or division by series with integral odd-prime coefficients and unit constant. This proves the required odd-prime denominator bound.

## Identifying the real limits

Set $\kappa=\pi^2/16$, $g=G/2$ and
$$
 e_j=\left(\frac{4^j}{(2j+1)\binom{2j}j}\right)^2,\qquad
 W(y)=-\frac y4\sum_{j\ge0} e_j y^{2j},\quad
 H(y)=\kappa E(y^2)+W(y),\quad J(y)=\frac{H((1-y)/(1+y))}{1+y}.
$$
For $0\le y<1$ one has
$$
 H(y)=\frac14\int_0^{\pi/2}\frac{\arccos(y\sin\theta)}
                                      {\sqrt{1-y^2\sin^2\theta}}\,d\theta .
$$
Indeed $\sqrt{e_j}=\int_0^1(1-q^2)^j\,dq$ by integration by parts. Use this twice, sum the resulting geometric series, substitute $q=\cos\theta$ in one integral and use the arctangent in the other. The constant multiple of $E$ follows from the binomial expansion and the even sine integrals. The displayed quotient extends analytically at argument one by the series of $\arcsin z/z$. Thus $H$ is regular there, with
$$
 H(1)=\tfrac14\int_0^{\pi/2}\theta/\sin\theta\,d\theta=g .
$$
Integrate by parts with $\log\tan(\theta/2)$ and expand $1/(1+y^2)$ in $\int_0^1(-\log y)/(1+y^2)\,dy$ to obtain the last equality.

For $\lambda=(s+i)/2$, so $\lambda^2=1+i\lambda$ and $\lambda^3=i$, put
$$
 Y_s=\lambda^2H(v)-i\lambda^2 H(w)-i\lambda J(w)+iJ(v).
$$
The four functions in order have values $g,\kappa,g,\kappa/2$ at $t=0$, and at $t=1$ their values are obtained by exchanging $w,v$. Their images under $-16\mathcal L_t$ are
$$
       1/v,\quad 1/w,\quad 1/[w(1+w)],\quad 1/[v(1+v)].
$$
The first pair follows from the series of $W$ and reflection. The second pair follows from the displayed identity for $\Lambda$. Denote their combination with the coefficients of $Y_s$ by $f_s$. Substituting $w,v,D_s$ gives $C_s^* f_s=8(1+s)x$. Therefore
$$
 T_s=D_sY_s=X_s A_s-B_s,\qquad X_s=g+s\pi^2/32
$$
by the differential equation and the values $Y_s(0)=X_s$, $Y_s(1)=\lambda X_s$ in the $t$ variable.

The map $S:l\mapsto(1+il)/(1-il)$ of order three fixes $x$ and sends $(w,v)$ to $(1/v,-iw/v)$, thus $t$ to $t'=1/(1-t)$. The chain rule gives
$$
 \mathcal L_t[v^{-1}f(t')]=-v^{-3}(\mathcal L f)(t').
$$
With the indicated signs for the roots, $-v^{-3} f_s(t')=\lambda f_s(t)$ by substitution. Thus $v^{-1}Y_s(t')-\lambda Y_s(t)$ solves the homogeneous equation, is regular in $w$ at zero and vanishes there. It is identically zero by the coefficient recurrence. Since $D_s(Sl)=D_s(l)/(\lambda v)$, the function $T_s$ is invariant.

For $0<u<c=(\sqrt3-1)/2$ the parameter $t=8iu^2/(1+2iu^2)^2$ is in the upper half-plane. The roots continued from $(0,1)$ have positive real parts with $\Im w>0$ and $\Im v<0$. The displayed action of $S$ preserves the choices and the half-plane. The differential equation with the displayed forcing has ordinary points there. Hence the identity holds up to and around $u=c$ on those branches. At this fixed point $x-1/\alpha$ has order three by the formula for $x'$. In a local cube root of $x-1/\alpha$, the action is multiplication by a primitive cube root of unity. Invariance removes the possible simple pole of $D_sY_s$ and makes it regular in $x$. As $x$ increases monotonically along this path, $T_s$ is regular at both $0$ and $1/\alpha$ along the interval joining them. Loops around these two points based on that interval generate the fundamental group in $|x|<1/|\beta|$ punctured there, and the differential equation has no other singularities in this disk. Thus $T_s$ extends regularly throughout the disk.

For either sign $a_n>0$ by (1), and $a_n/a_{n-1}\to\alpha$. Indeed in
$$
 R_n=10-(10+2s)/n+(3+s)/n^2+2(1-1/n)^2/R_{n-1}
$$
the ratio $R_n$ is eventually above eight by positivity, then below twelve. The derivative in $R_{n-1}$ has absolute value at most $1/32$ there. Comparing with the positive fixed point of $R=10+2/R$ gives $R_n=\alpha+O(1/n)$ by geometric summation. This estimate will be used to bound the filtered $A_i$ in [the moment calculation](moments.md).

## Dyadic estimates

Normalize $\nu(2)=1$ in $\mathbb Q_2(s)$. This is a field since $3$ is not a square modulo eight. Write $S(n)$ for the binary digit sum. For $n=4j+r$, $0\le r<4$,
$$
 \nu(a_n)=-n/2+2S(n)+\delta_r,\qquad (\delta_0,\delta_1,\delta_2,\delta_3)=(0,-1,1,0).
$$
To verify this set $U_n=(n!)^2 a_n$ and $C_n(s)=10n(n-1)+3-(2n-1)s$. The recurrence has coefficients $C_n(s),2(n-1)^4$, the first of valuation $1/2$ since its norm is two modulo four. For odd $n$, put $K_n=C_{n+1} C_n+2n^4$. Its components in $1,s$ are $16,0$ modulo $32$ by substituting the sixteen odd residues. Thus $\nu(K_n)=4$ and
$$
 U_{n+1}=K_n U_{n-1}+2(n-1)^4 C_{n+1} U_{n-2}.
$$
Inductively the valuations of $U_{4j},\ldots,U_{4j+4}$ are $6j$ plus $0,1/2,4,9/2,6$. From $4j$ the one-step formula gives the next value, the second term having valuation at least $6j+1+8-3/2$ if present. Use the two-step formula for $n=4j+1$ where the first term wins and the second is absent at $j=0$. At $4j+3$ the one-step terms have relative valuations $9/2,11/2$. Finally in the two-step formula with $n=4j+3$ they are $8,6$. Subtract $2(n-S(n))$ to obtain the assertion.

Set $z_n=b_n/a_n$. By (2) the successive differences have valuation $2n-O(\log(n+2))$, giving a limit $\rho_s$ with the same one-sided error estimate. In particular $\nu(z_n)$ is bounded below. We need only these bounds for the lattice volume. [The separate dyadic test](dyadic.md) identifies $\rho_s$ and proves its irrationality.
