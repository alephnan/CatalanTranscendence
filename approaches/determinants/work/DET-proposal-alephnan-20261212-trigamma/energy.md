# The real variational problem

This computes the decay used in [the rate check](proof.md). The argument uses probability measures. Write
$$
 I(\sigma,\tau)=\iint\log|x-y|\,d\sigma(x)d\tau(y),\qquad
 I(\sigma)=I(\sigma,\sigma).
$$
This sign convention makes the energy of a zero-mass signed measure nonpositive.

## 1. The integral limit

Write $\Delta(u)=\prod_{i<j}(u_j-u_i)$. Let $a,b>0$ be fixed, $A\ge a,B\ge b$ and $A+B=o(m)$. We claim
$$
 \lim_{m\to\infty}\frac1{m^2}\log
 \int_{[0,1]^{3m}}W\prod_i u_i^{A-1}v_i^{B-1}\,du\,dv\,ds
 =-\tfrac92\log2,\qquad
 W=\frac{\Delta(u)^2\Delta(v)^2\Delta(s)^2}
 {\prod_{i,j}(1-(1-u_i)s_j)(1-(1-v_i)(1-s_j))}.
 \tag{E1}
$$

For probability measures $\mu_u,\mu_v,\mu_s$ on $[0,1]$ use the functional
$$
 F=\sum_{\ell=u,v,s}I(\mu_\ell)
 -\iint\log(1-(1-u)s)\,d\mu_u d\mu_s
 -\iint\log(1-(1-v)(1-s))\,d\mu_v d\mu_s.
$$
First clamp each log argument from below at $0<\epsilon<1/2$, defining $F_\epsilon$. This is continuous in the weak topology. As we lower the cutoff the additional positive cross terms at scale $r$ can use only $u<r,1-s<r$ or $v<r,s<r$, respectively. Indeed $u+t-ut\ge\max(u,t)$. If the two masses in such a pair of endpoint intervals are $h,k$, the positive term is bounded by $hk$ while the negative self terms count at least $h^2+k^2$. Here we integrate counts against $dr/r$ and the two intervals for $s$ are disjoint. Thus $F_\epsilon$ decreases as $\epsilon$ decreases. Even half the additional self costs suffice to control the positive terms. The limit is $-\infty$ if some self energy is $-\infty$ and otherwise equals $F$ with all logs integrable. We use this convention at infinite energy.

For the empirical measures of lists of $m$ points, clamping gives $m^2 F_\epsilon-3m\log\epsilon$ for the clamped $\log W$, omitting the diagonals. With integer counts $h,k$ at each pair of endpoints, the extra term at scale $r$ is now at most
$$
 hk-h(h-1)-k(k-1)\le\alpha h+(1-\alpha)k \qquad (0<\alpha<1).
$$
The left side is positive only for $h=k=1$. Use $\alpha<\min(a,1)$ for the first pair, $\beta<\min(b,1)$ for the second pair, both positive. After integrating from $0$ to $\epsilon$, exponentiating and including the original powers, the extra factor is bounded by
$$
 \prod_i u_i^{a-1-\alpha}v_i^{b-1-\beta}(1-s_i)^{\alpha-1}s_i^{\beta-1}.
$$
Its integral is at most a fixed constant to the power $m$. This proves an upper limit of $\max F_\epsilon$ for each $\epsilon$. Compactness and monotonicity give $\inf_\epsilon\max F_\epsilon=\sup F$ by taking a convergent subsequence of maximizers and comparing at each fixed cutoff.

For the lower limit choose measures with bounded densities on compact subintervals of $(0,1)$. Replacing Lebesgue measure with their independent product costs at most a factor $C^{3m}$. Jensen's inequality for the log of the integral gives a lower limit at least $F$, since the self sums count $m(m-1)$ terms each, the cross sums count $m^2$ each and the powers contribute $O(m(A+B+1))=o(m^2)$. Below we construct a maximizer with integrable logs and bounded densities away from the endpoints. Normalizing its restrictions to $[\delta,1-\delta]$ then suffices by dominated convergence.

## 2. A four-sheeted map

Change variables to $x=1/(1-u)$ on $[1,\infty)$ and $y=1-1/(1-v)$ on $(-\infty,0]$, retaining $s\in[0,1]$. Denote the pushed measures by $\mu_x,\mu_y,\mu_s$. Direct substitution gives
$$
 F=\sum_{\ell=x,y,s}I(\mu_\ell)-I(\mu_x,\mu_s)-I(\mu_y,\mu_s)
 -\int\log x\,d\mu_x-\int\log(1-y)\,d\mu_y.
 \tag{E2}
$$
We will use (E2) only for compact interior competitors and for measures with convergent logarithmic moments. Every finite-energy triple in the original variables is approximated in $F$ by its normalized compact restrictions since it has no atoms and the logs are integrable.

Put $r=2+\sqrt3$ and $B_0=6(r^2-1)$. The rational map
$$
 Z(w)=-\frac{(w-1)^3(w+r^2)}{B_0 w^2},
 \qquad Z(w)-1=-\frac{(w+r)^3(w-1/r)}{B_0 w^2}
$$
has $Z'(w)=-2(w-1)^2(w+r)^2/(B_0 w^3)$. Its only critical values are $0,1,\infty$. The four inverse functions are single valued in the upper half-plane. Label them by their boundary values on $0<z<1$ as follows.

| inverse | $w_0$ | $w_1$ | $w_2$ | $w_3$ |
| --- | --- | --- | --- | --- |
| value | $(-r^2,-r)$ | lower nonreal | upper nonreal | $(1/r,1)$ |

For $z>1$ the conjugate pair is $w_0,w_1$, with $w_0$ upper. For $z<0$ it is $w_2,w_3$, with $w_3$ lower. Indeed $Z-1$ has a positive cubic coefficient at $-r$. As $z$ passes above $1$ from left to right, the arguments of $w+r$ decrease by $\pi/3$ in the limit. The real left branch has argument $\pi$, and the two others have arguments $\pm\pi/3$. At $w=1$, $Z$ has a negative cubic coefficient. Passing above zero from right to left adds $\pi/3$ to the arguments of $w-1$, starting from $-\pi,\pm\pi/3$. The remaining branches stay real on each interval by monotonicity and absence of further branch points. At upper half-plane infinity, $w_0,w_1$ tend to infinity and $w_2,w_3$ to zero, as follows on $z>1$ from the two real branches approaching zero.

Define
$$
 R(w)=\frac{w-1/r}{w+r^2},\qquad q_j(z)=\log|R(w_j(z))|.
$$
Evaluating the quartic for the four preimages at $1/r$ and $-r^2$ gives
$$
 \sum_{j=0}^3 q_j=\log|(z-1)/z|-6\log r.
 \tag{E3}
$$
Use the even reflections across the real axis of
$$
 U_x=\log|z|+q_0,\qquad
 U_y=\log|z-1|-q_3-3\log r,\qquad
 U_s=U_x+q_1.
 \tag{E4}
$$
They are the logarithmic potentials of positive probability measures on the three indicated intervals.

Here are details of this assertion. The simple preimages $-r^2$ at $0$ and $1/r$ at $1$ cancel the logarithmic singularities in (E4), since these preimages lie on branches $0$ and $3$ respectively. All three functions are continuous with gradients $O(|z-z_0|^{-2/3})$ near $z_0=0,1$. At infinity each is $\log|z|+O(|z|^{-1/2})$, with gradient error $O(|z|^{-3/2})$ by the expansions at the two double poles. On a real interval where a branch is real its $q_j$ has zero normal derivative. The same holds for the sum of $q_j$ on a conjugate pair. This gives harmonic continuation of (E4) away from each indicated support.

On the interior of a support the density is $\partial_{\operatorname{Im}z} U(z+i0)/\pi$. These densities are strictly positive. In fact,
$$
 \frac{d}{dz}\log R(w_j(z))=
 -\frac{r^2+1/r}{2 B_0 z(z-1)}
 \left(w_j+r-1-\frac r{w_j}\right).
 \tag{E5}
$$
The parenthesis has imaginary part with the sign of $\operatorname{Im}w_j$, and the upper normal derivative of the real part of a holomorphic function is minus the imaginary part of its derivative. Use $q_0$ on $x>1$, $-q_3$ on $y<0$, and $q_1$ on $0<s<1$ with the signs of $z(z-1)$ shown in (E5).

For clarity, Green's identity on the two half-disks gives the potential formula at every nonreal $z$. Use the kernel $\log|t-z|$ in the integration variable $t$, omit small half-disks at $0,1$ and send the outer radius to infinity. Endpoint contributions vanish by the gradient bounds. The two traces of $U$ on the diameter cancel the kernel-derivative terms, and the jump of the normal derivatives contributes twice the upper derivative. The outer term from $U\,\partial_n\log|t-z|-\log|t-z|\,\partial_n U$ tends to zero by the estimates at infinity. Thus $U(z)=\int\log|z-t|\,d\mu(t)$ with the given density. Each density has finite log moment by its $O(|t|^{-3/2})$ tail. Comparing growth at imaginary infinity gives mass one. The identity extends to the boundary by integrability of the log against the local density bounds. Returning to $u,v,s$, the pushed densities are $O(\operatorname{dist}(t,\{0,1\})^{-2/3})$, so the required logs are integrable. For instance these densities belong to $L^{4/3}$, while the log kernels on the square belong to $L^4$.

## 3. Maximality and value

On their respective intervals, (E3) and the conjugations above give
$$
 2U_x-U_s-\log x=0,\qquad
 2U_y-U_s-\log(1-y)=0,\qquad
 2U_s-U_x-U_y=-3\log r.
 \tag{E6}
$$
For any interior compact competitor with finite energy, subtract this triple. In the expansion of (E2) the linear terms vanish by (E6) and zero masses. The quadratic form on the three differences is nonpositive. Indeed the coefficient matrix, in order $x,s,y$, has diagonal $1$, neighboring entries $-1/2$ and other entries zero, hence is positive definite by its leading minors. Diagonalizing reduces the assertion to $I(\nu)\le0$ for signed real measures of total mass zero with the integrability just used. Mutual logs with the candidate are integrable by the density and tail bounds. The two outer intervals are separated by one, so their mutual logs are controlled by the log moments.

To see the scalar inequality, send $t$ to $(t-i)/(t+i)$ on the unit circle. The change in the log kernel consists of single-variable terms and a constant, all annihilated by zero mass. Replace the circle kernel by $\log|1-\rho e^{i\theta}|$ where $\theta$ is the angular difference. For $0<\rho<1$ integration gives
$-\sum_{j\ge1}\rho^j|\widehat\nu(j)|^2/j\le0$ by the power series. Dominated convergence as $\rho\uparrow1$ follows from $|1-\rho e^{i\theta}|\ge\sqrt{\rho}|1-e^{i\theta}|$ and the uniform upper bound two. This proves maximality by compact approximation.

Integrate (E6) and compare with (E2). We obtain
$$
 2\max F=-3\log r-U_x(0)-U_y(1).
$$
Both potentials on the right are $\log[32/(r(r-1))]$. More explicitly their exponentials are $(r^2+1/r)|Z'(-r^2)|$ and $(r^2+1/r)|Z'(1/r)|/r^3$ by (E4). Using $(r-1)^2=2r$ gives $\max F=-\tfrac92\log 2$, proving (E1).
