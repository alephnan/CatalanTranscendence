# Conformal norm margins at integral units

Fix $p=5$, $\lambda=19/24$, $x=3-\sqrt8$, and put
$$
 v=\frac{1-\sqrt{1-u/2}}{1+\sqrt{1-u/2}},\quad
 A=\frac{x(1+v)^2}{(1-xv)^2},\qquad
 L(u)=\log|A|-\lambda\log|v|.
$$
Take the branch with $v(0)=0$. The [uniform disk estimate](cyclotomic.md) supplies the margin $L(u)$ in the exponential bound for a Taylor-matched form of true centered height $H$ at $y=u-1$. For a fixed algebraic value of $X$, the coefficient bound supplies the margin $-\log^+|u-1|$, without information about the germ at that place. Write $L_*(u)=\max(L(u),-\log^+|u-1|)$ for the stronger choice when both are available. At real $u\ge2$, the two boundary determinations of $v$ are conjugate with $|v|=1$. There $L(u)=-\log|u-1|$, since $A(v)(u-1)=(v-x)/(1-xv)$.

## Roots of unity and small height

Set $h_0=\lambda\log 8+\log x$ and $c=(1-\lambda+x)/4$. From $u=8v/(1+v)^2$,
$$
 L(u)+\lambda\log|u|=h_0+\Re H(u),\qquad
 H(u)=2(1-\lambda)\log(1+v)-2\log(1-xv).
$$
On $|u|<2$, $H$ has nonnegative Taylor coefficients and first coefficient $c$. Indeed $v=(u/8)(1+v)^2$ has nonnegative coefficients, and $2u(\log(1+v))'=(1-u/2)^{-1/2}-1$. Consequently on $|u|=1$,
$$
 L(u)\le L(1)-c(1-\Re u).
$$
Here $L(1)=\lambda\log(3+\sqrt8)-\log4<1/100$ and $c>227/2400$. The primitive $5^r$ mean of $\Re u$ is $-1/4$ for $r=1$ and zero for $r\ge2$. The mean of $L$ is at most $L(1)-c$ throughout. More generally each nontrivial primitive orbit of order $N$ has mean $\mu(N)/\varphi(N)\le1/2$, by Möbius inversion, so its mean of $L$ is at most $L(1)-c/2$.

For the $5$-power orbits this also bounds the **optimized** mean by $L(1)-c/2$. Exactly half the primitive $5^r$ roots have negative real part: the count among all $5^r$ roots is $(5^r-1)/2$, and the same count for the $5^{r-1}$ roots is subtracted. On that half both $L\le L(1)-c$ and $-\log^+|u-1|\le-\log\sqrt2<L(1)-c$. On the other half $L_*\le L(1)$ since $L(1)>0$. The same proof applies to Haar measure on the circle. General nontrivial torsion need not have a strictly negative optimized mean; the primitive sixth roots have $L_*=0$.

For any sequence of pairwise distinct nonzero algebraic $u_i$ of absolute logarithmic height $h(u_i)\to0$, Bilu's theorem gives convergence of the uniform complex conjugate measures to circle Haar measure. In one dimension, pairwise distinctness implies Bilu's strictness condition. [Bilu, Theorem 1.1, *Duke Mathematical Journal* 89 (1997), 465–476](https://people.math.harvard.edu/~demarco/Math295/Bilu_equidistribution.pdf)

To apply this to the logarithmic margins, $T=L+\lambda\log|u|+(1-\lambda)\log^+|u|$ extends to a bounded continuous function of $u$ on the Riemann sphere. Conjugate boundary values on the slit give the same real part, $T(0)=h_0$, and at infinity use $2\log|1+v|=\log8+\log|v|-\log|u|$ and $v\to-1$. The same correction for $L_*$ gives the maximum of $T$ and $-\log^+|u-1|+\lambda\log|u|+(1-\lambda)\log^+|u|$. The latter tends to $-\infty$ at zero and to zero at infinity. The correction to either orbital mean has absolute value at most $h(u)$, since both archimedean means of $\log^+|u|$ and $\log^+|1/u|$ are at most $h(u)=h(1/u)$. Hence the orbital means of $L$ converge to $h_0$ by the mean-value property, and those of $L_*$ converge to their circle mean, at most $L(1)-c/2< -3/100$.

It follows that there is some $\eta>0$ such that every $u\ne0,1$ reducing to $1$ at a prime above $5$ with $h(u)<\eta$ has optimized mean less than $-3/100$. Otherwise a sequence of counterexamples tending to height zero has a pairwise distinct subsequence or repeats a height-zero algebraic number. The latter is a root of unity, by Kronecker's theorem. Its order must be a power of five because prime-to-five torsion injects under reduction, and the uniform estimate above applies. This argument gives no numerical value for $\eta$.

## An integral unit of degree four

Take $w$ primitive of order $15$ and $u=2+w+w^{-1}$. This is a unit since $u=(1+w)(1+w^{-1})$ and $\Phi_{15}(-1)=1$. Reduction above $5$ gives $w$ of order $3$ and $u\equiv1$. Its monic minimal polynomial is
$$
 F(U)=U^4-9U^3+26U^2-24U+1,
$$
as follows by expanding $w^4 F(2+w+w^{-1})=\Phi_{15}(w)$. Its four increasing real roots lie in $(.043,.044),(1.790,1.791),(3.33,3.34),(3.82,3.83)$ by exact sign changes. For the first root $u_1$, $v<1/175$ gives $e^{L(u_1)}>(17/100)175^{19/24}>10$. For $u_2$, $1/2<v<13/25$ gives
$$
 e^{L(u_2)}>(17/100)(3/2)^2(1-17/200)^{-2}(25/13)^{19/24}>3/4 .
$$
The product $(u_3-1)(u_4-1)$ is below $7$. Thus the unoptimized product of the four margins $e^L$ exceeds $15/14$. Using the coefficient bound at $u_2$ raises the product above $10/7$.

There is an actual conditional implication for the Catalan germ $f$. Suppose a diagonal of the [low-contact criterion](low-contact.md) exists with $m\to\infty$, $m=o(n)$, $\log H=o(n)$ and full $X$-degree at most $m$. Then $f(u_1)\notin K=\mathbb Q(u_1)$. Indeed, otherwise put $\beta=f(u_1)\in K$. For the specified forms, $P(u_1-1,X)$ reduces to $S_j$ at a prime above five and has a unit leading coefficient. An integral $\beta$ at this prime cannot reduce to a root once the irreducible degree $m$ exceeds the residue-field degree. For nonintegral $\beta$, the leading term is uniquely dominant. Consequently $P(u_1-1,\beta)\ne0$. Choose an integer $b>0$ with $b\beta$ integral, so $b^mP(u_1-1,\beta)$ is an algebraic integer. Bound its norm at $u_1$ by the analytic estimate and at the other three embeddings by coefficient height. The exponential upper bound is $\exp(-n\log(10/7)+o(n))$ because the $b^m$, fixed conjugates of $\beta$, and polynomial factors contribute $e^{o(n)}$. This contradicts its nonzero integral norm. This proof uses only the given value at $u_1$. An assertion of algebraicity for that value alone would permit further embeddings above $u_1$ and would require separate bounds.

## Positive means at every degree in an infinite family

Let $w$ now be primitive of order $N=3\cdot5^r$, $r\ge1$. Then $u=2+w+w^{-1}$ remains an integral unit reducing to $1$ above $5$. Indeed $-w$ has order $2N$, whose cyclotomic polynomial at $1$ is $1$ since $2N$ has more than one distinct prime divisor. Also $[\mathbb Q(u):\mathbb Q]=\varphi(N)/2=4\cdot5^{r-1}$. Although $u$ is a unit, $u-1$ belongs to a prime over five.

**For every $r\ge1$ the mean of $L(u)$ over the conjugates is greater than $1/200$.** Under circle Haar measure on $w$, the variable $u$ has the same distribution as $4\sin^2 t$ with measure $(2/\pi)dt$, $0<t<\pi/2$. On $0<u<2$ use $L(u)\ge h_0-\lambda\log u+cu$. There
$$
 \int_0^{\pi/4}-\log(4\sin^2 t)\,dt=G,\qquad
 \frac2\pi\int_0^{\pi/4}4\sin^2t\,dt=1-2/\pi .
$$
The first identity follows by integrating the Fourier series of $-\log(2\sin t)$, or first integrating $\sum_{k\ge1}\rho^k\cos(2kt)/k$ and letting $\rho\uparrow1$. For $1/2\le\rho<1$, $|1-\rho e^{2it}|^2=(1-\rho)^2+4\rho\sin^2t$ gives an integrable logarithmic majorant. On the outer half, $L=-\log(u-1)$ and the conditional mean of $u-1$ is $1+4/\pi$. Jensen's inequality gives the combined lower bound
$$
 \int L\ge h_0/2+(2\lambda/\pi)G+c(1-2/\pi)-\tfrac12\log(1+4/\pi)
 >21067/1381600>0.015.
$$
Use $h_0>-3/25$, $G>9/10$ from the alternating series, $157/50<\pi<22/7$, $c>227/2400$, and $\log(1+4/\pi)<33/40$.

Both the Haar average and every primitive-orbit average of $\log u$ are zero. For Haar measure use $u=|1+w|^2$ and the same Fourier integral over the full circle. For finite orbits use the positive conjugates of the integral unit. Therefore the same means are obtained from $B(u)=L(u)+\lambda\log u$, a continuous function on $[0,4]$. It increases on $[0,2]$ by the positive series above, and decreases on $[2,4]$ since $B=\lambda\log u-\log(u-1)$ there. The circular total variation of $B(2+w+w^{-1})$ is
$$
 V=2[2B(2)-B(0)-B(4)]=2(\log3-h_0)<5/2 .
$$
The difference between the sum of this function on a uniform grid of $k$ circle points and $k$ times its normalized integral is at most $V$, by adding the oscillations on the $k$ grid intervals. Inclusion-exclusion of divisors $1,3,5,15$ now bounds the discrepancy of the primitive **mean** by $4V/\varphi(N)$. For $r\ge4$, subtracting this error from the Haar lower bound leaves more than $1/200$.

For $r=1,2,3$, the [exact replay](unit_centers_check.py) bounds each orbital mean below by $\log(101/100)$. Let $D(U)=2+(U-2)^5-5(U-2)^3+5(U-2)$, so $D(2+w+w^{-1})=2+w^5+w^{-5}$. Consequently $F(D^{\circ(r-1)}(U))$ gives the desired $4\cdot5^{r-1}$ conjugates. The verifier isolates that many disjoint sign changes on a rational grid, uses the monotonicity of $B$ and rational square-root bounds, and multiplies lower bounds for
$$
 e^{24B(u)}=8^{19}x^{24}(1+v)^{10}(1-xv)^{-48}\quad (0\le u\le2),
 \qquad e^{24B(u)}=u^{19}(u-1)^{-24}\quad (2\le u\le4).
$$
Run `python -B unit_centers_check.py` with the Python standard library.

The positive means quantify the conformal comparison at these algebraic centers. Applying simultaneous analytic gains in a norm requires an algebraic value with the appropriate conjugates at the embeddings where those gains are used. The unconditioned Catalan germ supplies no such arithmetic conjugacy by this argument. The degree-four implication above avoids this requirement by using a single analytic evaluation.

## A one-place degree bound at integral units for every prime

For any fixed prime $p$, contact ratio $\lambda>0$, and odd $d\ge3$, let $-t$ be the root in $(-1,0)$ of
$$
 J_d(Y)=Y^d+pY^{d-2}+p,\qquad u_d=1-t,\qquad K_d=\mathbb Q(u_d).
$$
In fact $t^{d-2}(p+t^2)=p$ has exactly one solution in $(0,1)$ by strict monotonicity. The polynomial is Eisenstein at $p$, and $J_d(-1)=-1$. Hence $[K_d:\mathbb Q]=d$, $u_d$ is an integral unit, and $u_d\equiv1$ at every prime of $K_d$ above $p$. Write $M(J_d)=\prod_{J_d(y)=0}\max(1,|y|)$. The norm of a root has absolute value $p$, so $M(J_d)\ge p$. Jensen's formula and the quadratic mean on the unit circle give
$$
 M(J_d)\le\left(\int_0^1|J_d(e^{2\pi i s})|^2\,ds\right)^{1/2}
 =\sqrt{1+2p^2}.
$$

Assume the hypotheses of the [Eisenstein-center criterion](eisenstein-centers.md), including full endpoint degree modulo $p$ and least irreducible factor degree tending to infinity. Fix $d$ before taking the diagonal limit. If $\beta_d=g(u_d)$ is algebraic, write $e_d=[K_d(\beta_d):K_d]$. Then
$$
 \liminf_{n\to\infty}\frac{\log H(P)}n
 \ge\frac{\mathcal L_\lambda(u_d)-e_d\log M(J_d)}{d e_d}.
$$
Indeed, at every place over $p$ all roots $y$ of $J_d$ have positive valuation by $J_d\equiv Y^d\pmod p$ and integrality. The endpoint reduction at $y=-t$ is therefore preserved. Once its least factor degree exceeds $de_d$, evaluation at an integral $\beta_d$ stays nonzero modulo the place. For nonintegral $\beta_d$ the degree-$m$ term has smallest valuation. Clear the fixed denominator of $\beta_d$ to its $m$th power, and bound the nonzero norm in $K_d(\beta_d)$. The single distinguished embedding earns $\mathcal L_\lambda(u_d)$. At all others the sum of the $y$-costs is exactly $e_d\log M(J_d)$, since each embedding of $K_d$ occurs $e_d$ times and $|-t|<1$. All factors depending exponentially on $m=o(n)$ contribute $e^{o(n)}$. This gives the displayed inequality.

In particular, every subexponential-height diagonal forces the actual germ value, whenever algebraic, to satisfy
$$
 e_d\ge\frac{\mathcal L_\lambda(u_d)}{\log M(J_d)}
 \ge\frac{\lambda\log d+O_{p,\lambda}(1)}{\tfrac12\log(1+2p^2)}
 \qquad(d\to\infty,\ d\text{ odd}).
$$
To see the asymptotic, $(d-2)(-\log t)=\log(1+t^2/p)\le\log(1+1/p)$ implies $t\to1$ and $d(1-t)\to\log(1+1/p)$. Now $v(u_d)\sim u_d/8$ and $A(v(u_d))\to x$. The analytic estimate uses only $g(u_d)$ at this one small positive real argument. Thus every $p,\lambda>0$ has positive one-place margins at integral units of arbitrarily large degree, and bounded relative degrees would force an exponential height cost there.

For instance, $p=5$, $\lambda=19/24$, odd $d\ge1001$ give $u_d\le\log(6/5)/(d-2)<1/[5(d-2)]$. For $0<u<1$, $v=u/(2(1+\sqrt{1-u/2})^2)<u/5$, and $A(v)>1/6$. The [replay](unit_centers_check.py) checks integer powers showing that algebraic values require $e_d\ge4$ at $d=1001$ and $e_d\ge6$ at $d=100001$. These implications use the proposed short-lift hypothesis.
