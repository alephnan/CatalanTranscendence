# A curve and two conformal estimates at stride 128

## 1. A continuous family through ordinary nodes

**Finite certificate.** For $S=128$ and
$$
 (n_*,b_*,q_*,g_*,h_*)=(7424,1118,405,676,490),
$$
the quartic below satisfies the six curve conditions restated in §4. Its rate per $S^2$ exceeds $6548.63082$, and the cubic in §5 stays strictly below height $266.07372$ per $S$, including at its endpoints. The path and pair bounds supply finite inputs to the proposed common-arc estimate and the disk estimate. [G239, Definitions 7.1–7.2][paper]

We write $n,b,q,g,h$ for the starred integers times $N/S$, $L=n+b+q$, $C=L+g$, $H=C+h$, $A_0=b+q+2g$. Use
$$
 (a_1,a_2,a_3,b_1,b_2,T,\gamma)=(A_0,2h,H,b,q,L,g)/n.
$$
As in the quartic of [G239, §8][paper], let
$$
\begin{aligned}
 P(z,y)={}&z^3(z-1)^3(z+1)y^4\\
 &+z^2(z-1)^2(z+1)\big((2a_3+b_1)(z-1)-(a_2-b_2)z\big)y^3\\
 &+z(z-1)N_2(z)y^2-N_3(z)y+N_4(z).
\end{aligned}
$$
The coefficients in increasing degree of $N_2,N_3,N_4$ are respectively
$$
 (A,B,V_0,D),\qquad (E,F,V_1,V_2,J),\qquad (K,V_3,M),
$$
where $V_0,\dots,V_3$ are real and
$$
\begin{aligned}
 A&=a_3^2+2a_3 b_1,&D&=2a_1T+T^2,&B&=a_2^2/2-2a_2 b_2-A-D-V_0,\\
 E&=a_3^2 b_1,&J&=-a_1 T^2,&F&=-a_2^2 b_2/2-E-J-V_1-V_2,\\
 K&=-(a_2-b_2)a_3^3+(B+A)a_3^2-(F+2E)a_3,\\
 M&=-(a_2-b_2)T^3-(V_0+D)T^2-(V_2+2J)T.
\end{aligned}
$$
Here the coefficient names are local to the polynomial. We prescribe three nodes $(c_a,d)$ real, $(w,Y)$ above the real axis in the $z$ coordinate and its conjugate. Take
$$
 |V_0+3.05482978078579546083611|\le10^{-23}.
$$
The equations $P=P_y=P_z=0$ at the first two nodes are nine real equations $\mathcal E=0$ in $V_1,V_2,V_3,c_a,d,\Re w,\Im w,\Re Y,\Im Y$.

**Enclosures.** The [replay](replay.py) uses [integer balls](exact.py) with center $(x+iy)/R$ and error $r/R$ in the sum of absolute real and imaginary parts, $R=2^{220}$. This norm is submultiplicative. A product uses the two center remainders on division by $R$, the first radius times the second upper norm, and the second radius times the first center norm, with outward rounding. A real interval is the special case with real center and inputs restricted to the real line. An upper bound for Euclidean modulus is also obtained by rounding up the square root of $x^2+y^2$ and adding $r$, all divided by $R$. All printed decimal approximations are for orientation. Tests use exact inequalities on enclosures. Floating inversion and division of centers produce candidates only.

In [`model.py`](model.py) fix a candidate center $v$ and real matrix $U$ for the last nine coordinates. On the closed box of sup radius $r$ about $v$, `certify` checks
$$
 \|I-U\mathcal E'\|_\infty\le k<1/2,\qquad
 \|U\mathcal E(v)\|_\infty<(1-k)r
$$
uniformly in $V_0$, using the maximum absolute row sum for the matrix norm. The Jacobian uses partial derivatives of $P$ and its affine dependence on the $V_i$. Hence $U$ is nonsingular and $x\mapsto x-U\mathcal E(x)$ contracts the box into itself. The unique solution there depends continuously on $V_0$, by uniform convergence of iterates. The radius used is $10^{-20}$ rounded up to a multiple of $1/R$. At each endpoint we repeat with $10^{-47}$, checking strict containment of the new box in the old. All subsequent enclosures apply to the family, except the two endpoint period signs.

## 2. All branch points

The [discriminant tests](curve.py) use, for coefficients $(e,d,c,b,a)$ in **ascending** powers of $y$,
$$
 \Delta=(4I^3-J^2)/27,\qquad I=c^2-3bd+12ae,\qquad
 J=72ace+9bcd-27ad^2-27b^2e-2c^3 .
$$
Here these letters denote only the classical quartic invariants and their arguments. For the three nodes the tests verify $P_{yy}\ne0$ and $P_{yy}P_{zz}-P_{yz}^2\ne0$. Also
$$
 .7<c_a<.8,\qquad -.755<\Re w<-.754,\qquad .984<\Im w<.985 .
$$
The quadratic Taylor part has distinct slopes. Substituting $y=y_0+(z-z_0)v$ at a node and dividing out $(z-z_0)^2$ gives two simple roots in $v$ there. Hence two analytic sheets cross and $\Delta$ vanishes to order at least two.

For the other multiplicities write $Q=P/(z^3(z-1)^3(z+1))$. The limits of the monic polynomials in $\xi$ obtained by scaling are as follows.

| Point | Substitute and multiply | Roots with multiplicities |
| --- | --- | --- |
| $0$ | $z^4 Q(z,\xi/z)$ | $-a_3,-a_3,0,-b_1$ |
| $1$ | $(z-1)^4 Q(z,\xi/(z-1))$ | $a_2/2,a_2/2,0,-b_2$ |
| $\infty$ | $z^4 Q(z,\xi/z)$ | $-a_1,-T,0,-T$ |

The coefficients are analytic in the corresponding local coordinates $z,z-1,1/z$. At zero, the linear term evaluated at $-a_3$ is $-(a_2-b_2)a_3^3+(B+A)a_3^2-(F+2E)a_3-K=0$. At infinity the linear term at $-T$ is $(a_2-b_2)T^3+(V_0+D)T^2+(V_2+2J)T+M=0$. Factoring off the two simple roots leaves a monic quadratic analytic in the local coordinate. In coordinates centered at the double root its constant term vanishes at least quadratically in these two cases. Thus its discriminant vanishes to order at least two there, and at least one at $1$. Recovering $\Delta$ multiplies the scaled discriminant by the sixth power of the leading coefficient of $P$ and divides by the twelfth power of the scaling factor $z$ or $z-1$. This gives orders at least $18-12+2=8$ at zero and $18-12+1=7$ at one, with degree at most $42-12-2=28$ at infinity. At $-1$ the leading two coefficients vanish, so $\Delta$ vanishes too.

The signs of $\Delta$ are opposite at the ends of each of the following brackets, in order for $u_L,c_b,s_1,s_2,m_1,m_2$.
$$
 (-6,-5),\quad(-.5,-.4),\quad(.006,.007),\quad
 (.9999,.99995),\quad(1.00001,1.0001),\quad(5,6).
$$
These six zeros, the three nodes and the special points account for $6+6+8+7+1=28$. The bounds are therefore exact. Each simple zero away from $\pm1,0$ produces two sheets with a square-root difference and two analytic sheets. Indeed a higher collision or second double root would give discriminant order at least two, as seen by factoring the monic polynomial into clusters and using the quadratic, cubic or quartic discriminant in each. The two scaled roots at zero and infinity are analytic with first-order separation. At $1$ they split as a square root before undoing the scaling. At $-1$ the coefficient of $y^2$ must be nonzero and its quadratic must have distinct roots, since the term linear in $z+1$ of the discriminant is that of $-4ac^3(d^2-4ce)$. Thus two roots are finite and analytic there. For the others substitute $y=v/(z+1)^{1/2}$ and multiply by $z+1$. The two nonzero limiting roots in $v$ are simple and opposite. This gives the inverse square-root form of (C3) with nonzero leading coefficient.

There are no remaining singularities in the upper half-plane. In particular continuation across $w$ is analytic with two distinct tangents. By simple connectivity the sheets are single-valued there. We label them at infinity and use the next checks to identify their boundary values.

## 3. Certified continuation and regularized integrals

**Path tests.** In [`paths.py`](paths.py) use a trial polynomial $V(x)$ on a real interval rescaled to $-1\le x\le1$. For the polynomial equation in the current chart let the polynomial after substituting $V(x)+u$ be $\sum_{j=0}^4 A_j(x)u^j$. Write $\|p\|$ for the sum of upper bounds of coefficient moduli. For $A_1$ take a lower bound $d$ by subtracting the norm of the nonconstant part from a lower bound for the constant coefficient modulus. We test
$$
 dr>\|A_0\|+\sum_{j=2}^4\|A_j\|r^j,\qquad r=\epsilon,\ 8\epsilon.
$$
The radius $\epsilon$ is rounded up to a multiple of $1/R$. By Rouché’s theorem there is exactly one root, simple, inside each circle. This is the same root and depends continuously on the parameters. At adjoining endpoints the two trial values differ by less than $3\epsilon$, so the smaller disk of one lies inside the larger disk of the other and their roots coincide. The partition is obtained by bisection and checked in full. The first root is identified by tests on the certified endpoint values, independently of the guesses. In enclosures of values in the complex sum norm we add $2\epsilon$ for a Euclidean disk of radius $\epsilon$.

Write
$$
 y_i(z)=\nu_i/z+\mu_i/z^2+O(z^{-3}),\qquad
 (\nu_1,\nu_2,\nu_3,\nu_4)=(-a_1,-T,0,-T).
$$
Use antiderivatives $Y_i'=y_i$, with $Y_i-\nu_i\log z\to0$ at infinity in the upper half-plane. On $z=a+i(1-t)/t$ for $0<t\le1$ use the regularized derivative
$$
 W=\frac{d}{dt}\left(Y_i-r\log(z-a)-(\nu_i-r)\log(z-a+i)\right)
 =\frac{r+(\nu_i-r)(1-t)-(z-a)y_i}{t(1-t)} .
$$
Here $a=-2,2,1/2,0,1$. Use $r=-b_1,-b_2$ for $i=4$ at $0,1$ respectively and $r=0$ otherwise. At $0,1$ only sheets $3,4$ are needed.

Substitute
$$
 y=-\frac{it}{1-t}\left(r+(\nu_i-r)(1-t)-t(1-t)W\right)
$$
into $t^3(1-t)^4P(z,y)$. The result is polynomial in $W,t$ by the degrees in $P$. Remove $(1-t)^4$ and $t^j$ where $j=2$ for $\nu_i=-T$ and $1$ otherwise. The first factor follows from regularity at $a$ when $r=0$. For $r\ne0$ the possible simple pole of $P$ there cancels by the scaled residue equation in §2. At infinity the second factor follows from the scaled equation and the linear cancellation for its double root. In all chart divisions we remove only known exact factors and check that every discarded remainder encloses zero. The endpoint values satisfy
$$
 W(0)=r-\nu_i+i(\mu_i-a\nu_i),\qquad
 \lim_{z\to a}\left(y_i-\frac{r}{z-a}\right)=i(W(1)-\nu_i+r).
$$
Conversely boundedness in this chart fixes the residues used at the two ends. Thus the tests identify the chosen sheets by their actual limiting data.

The regularized primitive tends to zero at $t=0$. The quantity
$$
 B_i(a)=\int_0^1 \Re W(t)\,dt
$$
is $\Re Y_i(a)$ at a regular point and its finite part after subtraction of $r\log|z-a|$ at a pole, since $|\lim_{t\to1}(z-a+i)|=1$. The polynomial integrals on each piece use the moments of $[-1,1]$, $2/(j+1)$ in even degree and zero otherwise. The replay follows the path backwards, reversing the sign for integration, and adds the uniform error once for the total length one.

**Labels.** With degree $14$ and $\epsilon=2\cdot10^{-10}$ the following strict tests hold on the whole family.

* At $-2,2$ the imaginary parts of $y_1,y_3$ are respectively negative and positive.
* At $1/2$ the real parts of $y_1,y_2$ lie in $(-4,-3)$ and those of $y_3,y_4$ lie in $(0,1)$. The imaginary signs in sheet order are $-,+,-,+$.
* For the paths with $\nu_i=-T$ we have $.18<\Re\mu_2<.20$ and $-.65<\Re\mu_4<-.64$ from $W(0)$. These distinguish both roots, including the paths for $y_4$ to $0,1$. In particular the repeated leading terms at infinity give two real series on the real axis, since a conjugate pair would have equal real parts of $\mu$.
* At $0,1$ the finite endpoint tests for $W$ identify the analytic sheet $3$ and the pole of sheet $4$ with the given residue.

For the **period** at each of the two parameter endpoints rerun the paths for sheets $1,3$ at $-2,2$ with degree $18$ and $\epsilon=10^{-24}$. The difference
$$
 B_1(-2)-B_3(-2)-B_1(2)+B_3(2)
$$
is strictly negative at the left endpoint and strictly positive at the right one. The values before the final error bounds are approximately $-3.41\cdot10^{-23}$ and $2.65\cdot10^{-23}$, respectively, with enclosure radii below $9\cdot10^{-24}$. As $V_0$ varies, the labeled roots along these paths and their regularized integrals are continuous by the uniform tests. Henceforth take a parameter with period zero.

## 4. Verification of (C1)–(C6) and of the rate

Let $I_0,\ldots,I_8$ be the consecutive open intervals from $-\infty$ to $+\infty$ cut by
$$
 u_L<-1<c_b<s_1<s_2<1<m_1<m_2 .
$$
Here $0$ lies inside $I_3=(c_b,s_1)$ and does not split it. Put $s(z)=\sqrt{z-1}\sqrt{z+1}$ with the principal roots in the upper half-plane, and $z_2=z+s(z)$. With the parameters of §1 the six conditions read as follows.

1. **(C1) Sheets.** The $y_j$ are holomorphic above the real axis and continue analytically across every real point except possibly the eight marked points and $0$. On each interval, wherever finite, complex conjugation interchanges $1,3$ on $I_1,I_7$, interchanges $1,2$ on $I_3,I_5$, and interchanges both $1,2$ and $3,4$ on $I_4$. It fixes every sheet outside these pairs.
2. **(C2) Signs and order.** $\Im y_3>0$ on $I_1\cup I_7$, and $\Im y_4>0$ on $I_4$. In real parts the strict inequalities are $y_2<y_1$ on $I_2$, $y_3<y_1$ on $I_0\cup I_6$, $y_1<y_3$ on $I_8$, $y_4<y_3$ on $(0,s_1)$ and $y_3<y_4$ on $I_5$.
3. **(C3) Branch points.** The colliding pair is $(1,3)$ at $u_L,m_1,m_2$, $(1,2)$ at $c_b$, and $(3,4)$ at $s_1,s_2$. At each such $e$ the pair has the form $a(z)\pm b(z)(z-e)^{1/2}$ with $a,b$ analytic and $b(e)\ne0$. At $-1$ the pair $(1,3)$ has the same form with exponent $-1/2$. The two remaining sheets are analytic at each point.
4. **(C4) Poles.** At zero the sheets have at most simple poles with residues $(-a_3,-a_3,0,-b/n)$ in sheet order. At one $y_3$ is analytic, $y_4$ has a simple pole of residue $-q/n$, and $y_1,y_2$ have common pole part $(h/n)/(z-1)$ with an inverse-square-root splitting as in (C3).
5. **(C5) Primitives.** The $g_j$ extend continuously to the closed upper half-plane and sum to zero. There are real $l_j$ such that at infinity $(g_1-\log z,g_2,g_3,g_4+\log z)\to(l_1,l_2,l_3,l_4)$. In the open upper half-plane their derivatives are
   $$
   g'_{1,2}=y_{1,2}\ \pm\gamma/s(z)-\frac{h/n}{z-1}+\frac{a_3}{z},
   \qquad g'_3=y_3,\qquad g'_4=y_4+\frac{b/n}{z}+\frac{q/n}{z-1}.
   $$
6. **(C6) Period and phase constants.** Write
   $$
   \begin{aligned}
   \Phi_{\rm row}(x)&=\Re(g_1-g_3)(x)-\gamma\log|z_2(x)|
       +(h/n)\log|1-1/x|-(C/n)\log|x|,\\
   \Phi_{\rm col}(x)&=\Re(g_3-g_4)(x)+(b/n)\log x+(q/n)\log(1-x),\\
   \Phi_{\rm lens}(z)&=\Re(g_2-g_1)(z)+2\gamma\log|z_2(z)|.
   \end{aligned}
   $$
   The row phase vanishes at $u_L$ and $m_2$, the column phase at $s_1$, and $\Re(g_1-g_2)(c_b)=0$. The last equality gives $\Phi_{\rm lens}(c_b)=0$ since $|z_2(c_b)|=1$.

The roots have the behavior of §2 at every exceptional point. To identify the pairs, the only real discriminant zero inside the intervals away from $0$ is the double node $c_a$.

* All sheets are real near both ends of the line by the expansions at infinity and the $\mu$ tests. There $y_3<y_1$ on the left and $y_1<y_3$ on the right. These orders extend across $I_0,I_8$. On $I_1,I_7$ the unique nonreal pair is $1,3$, by the simple branch from the outer interval and the signs at $-2,2$. Thus $\Im y_3>0$ there, and $1,3$ meet at $u_L,m_2$.
* $P(-.95,y)$ has alternating signs $+,-,+,-,+$ for $y=-4,0,1,2,4$ by `cuts`, giving four real roots on $I_2$. At $-1$ the divergent pair must therefore be $1,3$. Since $\Im y_1<0$ just to the left, the coefficient of $(z+1)^{-1/2}$ in $y_1$ is positive on the right by continuation through the upper half-plane. Thus $y_2<y_1$ on $I_2$.
* At $0,1$ the labels of $3,4$ are fixed by §3. Their simple scaled residues give real sheets on the adjacent real intervals. The pair $1,2$ has the remaining residues. At $c_b$ the simple branch from $I_2$ produces one conjugate pair, which must be $1,2$ near $0$. Conjugacy there extends through $0$ by meromorphic continuation. It holds up to $s_1$. Near $1$ from the left, the sign of the discriminant is negative by the bracket of $s_2$ and the odd order at $1$ with no intervening roots. More explicitly the signs at $.99995$ and $1.00001$ are negative and positive. Thus $1,2$ are conjugate on $I_5$ and real on $I_6$, with inverse square-root splitting at $1$. On $I_6$, $y_1>y_3$ by its positive residue. The simple branch at $m_1$ must involve $1,3$ by the known pair on $I_7$.
* On $(0,s_1)$ we have $y_4<y_3$ by the pole at $0$ and on $I_5$ we have $y_3<y_4$ by the pole at $1$. On $I_4$ there are two nonreal pairs at $1/2$. The analytic continuation through $c_a$ preserves conjugacy identities along the real line by reflection. Therefore the branches at $s_1,s_2$ both join $3,4$, giving the required pairs on $I_4$. Near $s_1$ the difference $y_4-y_3$ is negative on the left, so has positive imaginary part on the right by the square-root convention from above. Near $s_2$ the difference is positive on the right, so has positive imaginary part on the left. A zero of $\Im y_4$ inside $I_4$ would have to be the node $c_a$, where the two distinct tangents of a conjugate pair force a sign change. The two end signs preclude this.

These facts give (C1)–(C4), including the orders throughout the open intervals. Use
$$
\begin{aligned}
 g_{1,2}(z)&=Y_{1,2}(z)\ \pm\gamma\log(z_2/2)-(h/n)\log(z-1)+a_3\log z+l_{1,2},\\
 g_3(z)&=Y_3(z)+l_3,\qquad
 g_4(z)=Y_4(z)+b_1\log z+b_2\log(z-1)+l_4 ,
\end{aligned}
$$
with $z_2=z+\sqrt{z-1}\sqrt{z+1}$ and branches from above as in [§3 of the proof](proof.md). They have the asserted derivatives and normalizations at infinity because $z_2\sim2z$. Residues cancel at $0,1$ and inverse square roots are integrable. This gives continuity including every marked point. The sum of the derivatives vanishes by the coefficient of $y^3$ in $P$. Choose $\sum l_i=0$ to get $\sum g_i=0$.

Put $R_1=B_1(-2)-B_3(-2)=B_1(2)-B_3(2)$. Set
$$
 \begin{aligned}
 l_1-l_3&=-R_1+\gamma\log2,\\
 l_2-l_1&=B_1(1/2)-B_2(1/2)-2\gamma\log2,\\
 l_4-l_3&=B_3(1/2)-B_4(1/2).
 \end{aligned}
$$
In the row phase all variable logarithms cancel, leaving $\Re(Y_1-Y_3)+l_1-l_3-\gamma\log2$, constant on each row band by conjugacy and zero by the period. The column phase becomes $\Re(Y_3-Y_4)+l_3-l_4$, constant and zero on the column band. On $(c_b,1)$, away from zero, $|z_2|=1$ and $\Re(g_1-g_2)$ is constant by conjugacy. It extends across zero and vanishes by the choice at $1/2$. This proves (C5)–(C6).

The word in [G239, §6][paper] uses the starred integers. Its multiplicities scaled by $N/S$ are $n-g,g,H,H-b,q+h,h$ for the six steps $n^+,(ng)^+,(bC)^+,b^-,q^+,h^+$. In units of $N^2$ the rate is
$$
 -\frac{n}{2N^2}\left[
 (n-g)(l_4-l_1+\log2)+g(l_4-l_2)
 +(H-b)B_4(0)-(h+q)B_4(1)+H B_3(0)-h B_3(1)\right].
$$
[`rate`](curve.py) bounds it below by $6548.63082$. The log of two uses the first 48 odd terms of $2\operatorname{atanh}(1/3)$ with tail less than $10^{-46}$ by geometric summation. For the starred design define the height by
$$
 \mathcal H_*(z)=n_*\!\left[-\Re g_4+
 \max\bigl(\Re g_1-\gamma\log|z_2|,\ \Re g_2+\gamma\log|z_2|\bigr)\right]
 +(h_*+q_*)\log|1-z|-(n_*+q_*+g_*+h_*)\log|z|.
$$
Reaching $\rho_*$ means that some continuous path from $(0,1)$ to $(-1,0)$ lies in the open upper half-plane except at its endpoints and has $\mathcal H_*(z)<\rho_*$ everywhere, endpoints included. In the units of [§3 of the proof](proof.md), $\mathcal H_*/S=\max(H_1,H_2)$. The cubic in §5 gives this strict bound for $\rho_*=266.07372S$. Substitution gives
$$
 H_1(1/2)=H_2(1/2)=58(B_1(1/2)-B_3(1/2)-R_1),
 \qquad d H_i=58\Re((y_i-y_4)\,dz).
$$

## 5. The cubic path

Write
$$
 z(t)=w+d_1t+d_2t^2+d_3t^3,\quad
 d_1=-1.6-1.1i,\quad d_2=-4w-.9,\quad d_3=.6+4.4i,\qquad -1/2\le t\le1/2 .
$$
It goes from $1/2$ to $-.95$ and $\Im z=(1-4t^2)(\Im w-1.1t)$ is strictly positive in the interior. Both endpoints are regular. In particular, there is no crossing of the cuts from $\pm1$ used in the contour formula.

[`contour.py`](contour.py) uses the chart $P(z(t),Y+t u)/t^2$ for sheets $1,4$ and $P(z(t),y)$ for sheet $2$. The division is exact from the node equations. Apply the path tests of §3 with degree $14$, $\epsilon=10^{-8}$. The initial values match the sheet labels by the signs of $\Im y_i$ and the side of $\Re y_i=-2$ at $1/2$. At zero the recorded values for $u_1,u_4$ are distinct and $y_2\ne Y$. Hence the continuation follows the analytic sheets through the node. It gives $y_1(w)=y_4(w)=Y$.

For each piece $t=t_0+d x$, $-1\le x\le1$, use the polynomial approximations in
$$
 \frac{H_1'(t)}t=58\Re((u_1-u_4)z'(t)),\qquad
 H_2'(t)=58\Re((y_2-Y-tu_4)z'(t)),
$$
where $H_i(t)$ denotes $H_i(z(t))$. The additional pointwise error in either expression and in $H_1'$ is bounded by $2\cdot58\epsilon\|z'\|$ with coefficient sum in $x$. Integrate $dH_i'$ in $x$ and add the preceding endpoint value, allowing twice $d$ times the pointwise error on the whole piece. For an upper bound anywhere on a piece use the real constant coefficient plus the norm of the nonconstant part. The replay uses $51$ pieces and checks, with $M_0=H_1(0)$,
$$
 \begin{aligned}
 M_0&<266.07372,\qquad M_0-H_2(0)>16.31,\\
 H_2(t)&<M_0-1.15 &&(-1/2\le t\le1/2),\\
 H_1(t)&<M_0-1.15 &&(.18<|t|\le1/2),\\
 H_1'(t)/t+107(1+t/3)(1+2t/3)&<0 &&(|t|\le.18).
 \end{aligned}
$$
At zero the last expression uses the removable limit. Integrating on each side of zero gives $H_1(t)\le M_0-53.5v(t)^2$ on the inner arc, where $v(t)=t+t^2/3$.

## 6. A conformal chart for the column estimate

Use the map
$$
 A=-.11+.95i,\qquad B=-.085-.13i,\qquad h'=1.33,\qquad
 d(u)=1+Au+Bu^2,\qquad f(u)=w+\frac{h'u}{d(u)}.
$$
We prove that $\mathcal U=f(\{|u|<1\})$ lies strictly above the real line and that $H_1>H_2$ on its closure, or equivalently $c_1>c_2$ in [§3 of the proof](proof.md). Write $\|p\|$ for the sum of Euclidean moduli of the coefficients of a polynomial, with outward upper bounds in the tests.

First take the degree-155 approximate reciprocal $J_0$ of $d^2$, implemented in `variation` of [disk.py](disk.py). It gives $\eta_0=\|1-d^2J_0\|<1$, excluding zeros of $d$ on the closed unit disk. The identity
$$
 f(u)-f(v)=\frac{h'(u-v)(1-Buv)}{d(u)d(v)}
$$
gives injectivity and persistence of the conformal chart in a neighborhood of that disk by $|B|<1$. Test the boundary by evaluating
$\Im((w d(u)+h'u)\overline{d(u)})$ at $u=\pm(1+it)/(1-it)$ on the mesh $t=j/1024$, $-1024\le j\le1024$. These parametrizations have speed at most two and cover both semicircles. Every point is within arc length $1/1024$ of a sample. The absolute derivative with respect to arc length is bounded by
$2|w||d||d'|+h'(|d|+|d'|)<20$
using $|w|<2, |d|<2.2, |d'|<1.4$. The computed minimum exceeds $1/10$. Thus $\Im f>(.1-20/1024)/(2.2)^2>.01$ on the boundary and throughout the closed disk by harmonicity.

Use $d(u)^7P(f(u),y)$ for sheet $2$. For sheet $1$ substitute $y=Y+uV$ and divide by $u^2$ as before. For each chart use a trial polynomial of degree 185 and denote the shifted coefficients as in §3 by $A_j$. With $J$ an approximate reciprocal of $A_1$ of degree $215$ and $\epsilon=10^{-5}$, the tests are
$$
 \|J A_0\|+\sum_{j=2}^4\|J A_j\|\epsilon^j
    < \epsilon(1-\|1-J A_1\|).
$$
Thus $JA_1$ has no zero on the disk. Rouché’s theorem applied after multiplication by $J$ gives a unique simple root within $\epsilon$ of the trial polynomial on the closed disk. At zero the checks compare these centers with the values from §5, namely $h'u_1(0)/d_1$ in the first chart and $y_2(w)$ in the second. Both lie strictly in the certified disks. This identifies the two analytic functions everywhere, including their continuations through $w$.

Let $p(u)$ approximate $y_2(f(u))-y_1(f(u))$ by the two trial polynomials after undoing the charts. Its error is at most $2\epsilon$. Put
$$
 D_0(u)=h'(1-Bu^2)J_0(u),\qquad
 e_0=\frac{\|D_0\|\eta_0}{1-\eta_0},\qquad
 e_1=\sum_{j\ge0}\frac{|[u^j]D_0|}{j+1}.
$$
Then $|f'-D_0|\le e_0$ by $f'=D_0/(d^2J_0)$, with the integral of $|f'|$ on each radius at most $e_1+e_0$. The integral $T(u)$ of $p D_0$ from zero differs from the true integral of $(y_2-y_1) f'$ by at most $\|p\|e_0+2\epsilon(e_1+e_0)$, by integration on the radial segment. Bound $\max\Re T$ by its maximum on the unit circle. Use the same mesh as above and add $\|p D_0\|/1024$. Including both errors, the upward variation of $H_2-H_1$ from the center is bounded by 58 times this final bound, less than $16.31$. This proves the strict dominance claimed above.

## 7. Pair estimates

Use the disk factors $q_r,q_c$ of [§4 of the proof](proof.md). For the row slit put $\alpha=.006$, $\ell=1-\alpha$. Define
$$
 B_r(z)^2=\frac{\ell}{(|z-\alpha|+|z-1|)^2-\ell^2},\qquad
 V(z)^2=\frac{B_r(z)^2|d(u)|^2}{h'(1-|u|^2)(1-|B||u|^2)}
 \quad (z=f(u)).
$$
For $a=\phi(z), b=\phi(z')$ in the row disk,
$$
 |z-z'|=\frac{\ell|a-b||1-ab|}{4|ab|},\qquad
 |z-\alpha|+|z-1|=\frac{\ell(1+|a|^2)}{2|a|}.
$$
Both $|1-ab|$ and $|1-a\bar b|$ are at least $\sqrt{(1-|a|^2)(1-|b|^2)}$ by squaring. Hence $q_r(z,z')\le|z-z'|B_r(z)B_r(z')$, also for the mixed upper and lower points. For $z=f(u),z'=f(v)$ use the analogous lower bounds on $|1-u\bar v|$ and $|1-Buv|$, the latter at least $\sqrt{(1-|B||u|^2)(1-|B||v|^2)}$. Together with the difference formula in §6 this gives
$$
 (q_r q_c)(z,z')\le |z-z'|^2 V(z)V(z').
$$
Reflection gives the same bound for the reflected arc.

[pairs.py](pairs.py) covers $[-.18,.18]$ by 432 closed intervals of length $1/1200$. It checks the positive row denominators and $|z(t)-w|/h'<1/3$ throughout. Thus the map
$u\mapsto d(u)(z(t)-w)/h'$
sends $|u|\le3/5$ to itself and has Lipschitz constant below $1/2$, since $|A|<1$ and $|B|<1/5$. Its fixed point gives the required inverse coordinate, proving $z(t)\in\mathcal U$. Starting from zero and iterating 18 times gives an error at most $(3/5)2^{-18}$ in Euclidean norm, hence less than $2^{-18}$ in the sum norm used for the balls.

For the $93528$ unordered pairs including coincidences, use
$$
 \frac{z(t)-z(u)}{v(t)-v(u)}
 =\frac{d_1+d_2(t+u)+d_3(t^2+tu+u^2)}{1+(t+u)/3},
$$
extended to the diagonal. Put $T=v(t)^2+v(u)^2$. The following upper bounds are rounded outwards. The second column is for the same arc after division by $|v(t)-v(u)|^2$, and the third is for the cross term at $z(t),\overline{z(u)}$.

| Weight | Same arc | Opposite arcs |
| --- | ---: | ---: |
| One | 0.728655 | 0.288551 |
| $e^{-20T}$ on the same arc and $e^{-14T}$ across | 0.299056 | 0.210177 |

For each exponential $e^{-x}$ use the reciprocal of the sum through degree seven for $e^x$ at a nonnegative lower bound for $x$. All divisions use positive lower bounds and integer rounding upwards. The replay asserts the slightly weaker thresholds used in [§5 of the proof](proof.md) directly. Together with §§5–6 these cover the full contour, including the diagonal and the endpoints of both inner arcs.

[paper]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
