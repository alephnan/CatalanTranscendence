# Equilibrium on the inner interval and its exterior

This calculation gives the minimizer of (2) in the [determinant proof](ensemble.md). We use the Cauchy transform convention $C_\rho(z)=\int(z-y)^{-1}d\rho(y)$ and the potential $U^\rho(x)=\int-\log|x-y|\,d\rho(y)$ in the ordinary real coordinate.

## 1. The two measures

Take the branch
$$
 w(z)=\left(\frac{z}{z-1}\right)^{1/3},\qquad w(\infty)=1,\qquad
             \omega=\exp(2\pi i/3)
$$
on $\mathbb C\setminus[0,1]$. In the upper half-plane define
$$
 C_1(z)=\frac{w+w^2}{z},\qquad
 C_2(z)=-\frac{\omega^2w+\omega w^2}{z}, \tag{6}
$$
and use conjugate reflection in the lower half-plane. For $0<x<1$ the upper value is $w=e^{-i\pi/3}r$ with $r=(x/(1-x))^{1/3}$. Thus $C_2$ is real and analytic across that interval, and $C_1$ is real and analytic across its exterior. The jumps give the positive densities
$$
 \frac{d\mu_*}{dx}=\frac{\sqrt3}{2\pi x}(r+r^2)\quad (0<x<1),\qquad
 \frac{d\nu_*}{dt}=\frac{\sqrt3}{2\pi t}(w(t)^2-w(t))\quad (t<0\ \text{or}\ t>1).
 \tag{7}
$$
On $t<0$ one has $0<w(t)<1$ and on $t>1$ one has $w(t)>1$. At the two finite endpoints the densities are $O(|t-e|^{-2/3})$. At infinity the exterior density is asymptotic to $\sqrt3/(6\pi t^2)$. Cauchy's integral formula along the cuts reconstructs (6) from (7). Indeed small circles around the endpoints contribute $O(\epsilon^{1/3})$ to the integral of $C_j(\zeta)/(\zeta-z)$, and the outer circle contributes $O(1/R)$. The upper boundary density is $-\operatorname{Im} C_j/\pi$. From $C_1(z)=2/z+O(z^{-2})$ and $C_2(z)=1/z+O(z^{-2})$ as $z\to i\infty$, their masses are respectively $2,1$.

The circular densities are locally in $L^{4/3}$, including at the two contacts and at projective infinity. Their logarithmic potentials in the circular metric are continuous. This follows from Hölder's inequality and continuity of translation in $L^4$ for the circular logarithmic kernel. Their ordinary potentials are also continuous at finite points, and their logarithmic moments at infinity are finite.

In the interior interval, $2\operatorname{Re} C_1=C_2=(r-r^2)/x$. On both exterior intervals, $2\operatorname{Re} C_2=C_1$. Hence $2U^{\mu_*}-U^{\nu_*}$ is constant on $[0,1]$, and $2U^{\nu_*}-U^{\mu_*}$ is constant on each exterior interval. To see this from (6), integrate the holomorphic transforms along a horizontal segment above the chosen arc and take real parts as its height tends to zero. The real parts of the derivatives tend uniformly to the displayed boundary values on compact interior subarcs. Additive constants at the two endpoints follow by continuity.

For ordinary potentials the exterior constant is zero on both intervals. In fact, with $b(t)=\sqrt{1+t^2}$ and circular potential $U^\rho_\delta$, one has
$$
 U^\rho(x)=U^\rho_\delta(x)-\rho(\mathbb R)\log b(x)-\int\log b(t)\,d\rho(t).
$$
At projective infinity $\delta(\infty,t)=1/b(t)$, so continuity of the circular potentials shows $U^\rho(x)+\rho(\mathbb R)\log b(x)\longrightarrow0$ there. The exterior masses cancel. This also verifies that (6) solves the Euler equations in the compact metric, including the term $-3\log b$ in the first variation with respect to the inner measure.

## 2. Why the minimizer is unique

For a pair of finite-energy competitor measures of the specified masses put $a=\mu-\mu_*$ and $d=\nu-\nu_*$. The first variation vanishes. On each support the corresponding circular potential in the first variation is constant by the preceding equations, and each difference has total mass zero. Expanding (2) gives
$$
 \mathcal E(\mu,\nu)-\mathcal E(\mu_*,\nu_*)=
        \tfrac12\{I(a,a)+I(d,d)+I(a-d,a-d)\}, \tag{8}
$$
where the three quadratic forms use $-\log\delta$. The cross term of each competitor pair is finite by the two-endpoint estimate in the [determinant proof](ensemble.md). Terms involving a candidate and an explicit measure are finite by the bounded circular potentials of the latter.

For a finite-energy signed measure $\lambda$ of mass zero in (8), the energy is nonnegative, with equality only at $\lambda=0$. One direct proof uses the continuous kernels
$$
 K_s(\theta,\phi)=\log 2-\log|1-s e^{2i(\theta-\phi)}|,\qquad 0<s<1.
$$
Their energies on $\lambda$ are $\sum_{k\ge1}s^k|\int e^{2ik\theta}\,d\lambda|^2/k$. As $s\uparrow1$ their pointwise limit off the diagonal is $K=-\log\delta$. They are nonnegative and are bounded above by $K-\tfrac12\log s$ since $|1-se^{2i\vartheta}|^2=(1-s)^2+4s\sin^2\vartheta$. Dominated convergence applies to the finite energies of the positive and negative parts. Equality forces all nonconstant Fourier coefficients to vanish, and the mass gives the constant coefficient. Trigonometric polynomial approximation on the circle implies $\lambda=0$. Infinite-self-energy competitors have infinite $\mathcal E$ by the same two-contact estimate. Formula (8) proves global minimality and uniqueness.

## 3. Energy and the potential at the Catalan specialization

For $s$ real outside $[0,1]$ put
$$
 \Phi(w)=\frac{w^2+w+1}{(w-1)^2}.
$$
One has $w'=-w/(3s(s-1))$ and $(\log\Phi)'_w=-3(w+1)/(w^3-1)$. It follows that $\frac{d}{ds}\log|\Phi(w(s))|=(w+w^2)/s=C_1(s)$. As $s\to\pm\infty$ the quotient $\Phi(w(s))/(27s^2)$ tends to 1. Hence on both real exterior intervals
$$
             \int\log|s-x|\,d\mu_*(x)=\log|\Phi(w(s))|-\log27. \tag{9}
$$
At $s=0$ continuity gives $U^{\mu_*}(0)=\log27$. The exterior equation at the same endpoint gives $U^{\nu_*}(0)=\tfrac12\log27$. Thus the inner constant is $\tfrac32\log27$. On measures of these masses with finite logarithmic moments the terms contributed by $b$ cancel in (2), leaving the ordinary energy $I_{\mathbb R}(\mu,\mu)+I_{\mathbb R}(\nu,\nu)-I_{\mathbb R}(\mu,\nu)$. Integrating each Euler equation against its respective measure, adding and dividing by two yields
$$
                 \mathcal E(\mu_*,\nu_*)=\frac92\log3. \tag{10}
$$

For fixed $z>0$ substitute $s=-1/z$ in (9). Then $w(s)=(1+z)^{-1/3}$ and $\Phi(w(s))=z/((1+z)^{1/3}-1)^3$. Since the mass is 2, this gives
$$
 e^{-\int\log(1+zx)\,d\mu_*(x)}
       =\left(\frac{3((1+z)^{1/3}-1)}{z}\right)^3 . \tag{11}
$$
At $z=1$ the right side is $27(\sqrt[3]2-1)^3$. The quantities in (9)–(11) follow from the explicit transforms and the normalization at infinity.
