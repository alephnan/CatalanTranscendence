# Decay with sites between the nodes

For the four rows of [the theorem](proof.md) we prove, uniformly for $|I|\le1$ and $|X-\xi|\le e^{-\rho r}$,
$$
 |P_I(X)|\le \exp((-D+o(1))r^2).
$$
We use the contour and energy strategy of [Litsey, sections 5–7](https://hexagonmath.org/pdf/2612.00901v1), with the adaptation and credit described in [§4](proof.md#4-verification-and-dependencies). The quarter progression reaches the **positive** real axis. We derive the needed estimates here. The trial below uses five real locations, with a repeated location allowed. The locations can be chosen independently of the actual pole shifts. This lets us use the same primitive for a two-pole control and for the three-pole cases.

## 1. A logarithmic primitive

Use $b=1+2\alpha$ and the auxiliary pair $(d_0,g_0)$ of [the rate table](proof.md#1-rate-check). Throughout, sums indexed by $y$ use the paired lists
$$
 y=(-g_0,0,d_0,1,b),\qquad m_y=(1,1,1,-1/2,-1/2).
$$
For real $A$ and $B>0$, write
$$
 R_x=\sqrt{(x-A)^2+B^2},\qquad t_x=(x-A+R_x)/B.
$$
Take the solution certified in §5 of
$$
 \sum m_y\log t_y=0,\qquad \sum m_y R_y=0. \tag{1}
$$
Put $\omega=A+iB$, $\lambda=-\sum m_y y\log t_y>0$, $R_*=\sum m_y y R_y<0$ and $L_2=\sum m_y y^2\log t_y$.

In the upper half-plane of $w$ use the map
$$
 z=A+\tfrac B2(w-1/w),\qquad S=\tfrac B2(w+1/w).
$$
It covers the upper half-plane of $z$ twice, with involution $w\mapsto-1/w$ and branch point $w=i$ over $\omega$. Indeed $\operatorname{Im} z$ has the sign of $\operatorname{Im}w$, and solving the quadratic gives the two roots. Over a real $x$ the first copy has $w=t_x>0$ and the other has $w=-1/t_x$. Put
$$
 H_y=\frac{w+1/t_y}{w-t_y},\qquad
 L_y=\log H_y+i\pi/2,\qquad
 \theta=\sum m_y L_y,\qquad W=\lambda+\sum m_y(z-y)L_y.
$$
Use $-\pi<\arg H_y<0$, since $H_y$ maps the upper half-plane into the lower. At $i$, $L_y=-\log t_y$, so $\theta(i)=W(i)=0$. Direct differentiation gives
$$
 dL_y=-\frac{R_y\,dz}{(z-y)S},\qquad dW=\theta\,dz,\qquad d\log w=dz/S .
$$
The middle equality uses (1). Since $H_y(-1/w)=-1/(t_y^2 H_y(w))$, both $\theta$ and $W$ change sign under the involution. Write $U(x)=\operatorname{Re}W(t_x)$ and $V(x)=\operatorname{Re}\int_i^{t_x} W\,dz$. Both are continuous. With products at logarithmic singularities interpreted by limits, their real formulas are
$$
\begin{aligned}
 U(x)&=\lambda+\sum m_y(x-y)\log|H_y(t_x)|,\\
 2V(x)&= L_2-R_*\log t_x+2\lambda x
              +\sum m_y(x-y)^2\log|H_y(t_x)|.
\end{aligned} \tag{2}
$$
Indeed replacing $\log|H_y|$ by $L_y$, $x$ by $z$ and $t_x$ by $w$ in the second formula gives a primitive of $2W\,dz$ with real part zero at $i$. At $w\to\infty$, expansion using (1) gives
$$
 \theta=\pi i+R_*/(2z^2)+O(z^{-3}),\qquad
 W=\pi i z+C+O(z^{-1}),\quad \operatorname{Re}C=\lambda .
$$
For the constant term use $\sum m_y(t_y+1/t_y)=0$. In particular $U(\pm\infty)=\pm\lambda$.

## 2. The real signs and the free arc

We give the zero count because placing a charge at $d_0>0$ changes the real boundary calculation. Write $\Pi=z(z+g_0)(z-d_0)\sqrt{z-1}\sqrt{z-b}$ using upper half-plane roots positive on $x>b$. Then $M=\Pi\cosh\theta$ is a real polynomial in $z$ of degree four. In fact, $z-y=B(w-t_y)(w+1/t_y)/(2w)$. In $\Pi e^{\pm\theta}$ each positive charge gives a squared linear factor times $B/(2w)$. For $1,b$ each factor is linear times $\sqrt{B/(2w)}$, as follows by fixing the sign at large positive $w$. Thus the sum is a Laurent polynomial, invariant under $w\mapsto-1/w$, hence polynomial in $w-1/w$ by pairing opposite powers. Its leading term in $z$ is $-z^4$.

Consequently $M^2-\Pi^2=\Pi^2\sinh^2\theta$ has degree four with leading coefficient $R_*^2/4$. It vanishes at $\omega,\bar\omega$. On $(d_0,1)$ the imaginary part of $\theta$ is $2\pi$ and its real part goes from $+\infty$ to $-\infty$. A zero $x_m$ of the real part there contributes at least a double root. This exhausts the degree. In particular $\theta$ has only one zero in the open $w$ half-plane, a simple one at $i$, since $z-\omega$ has order two there.

For real $x$ on the first copy,
$$
 v(x)=\operatorname{Im}\theta(t_x)/\pi=1-\sum_{y>x}m_y
$$
away from the five locations. Outside $(1,b)$ this is integral. Thus a zero of $\operatorname{Re}\theta$ there must be $x_m$. On $(1,b)$ each $H_y$ for $y<1$ is positive decreasing as $w$ increases, while $|H_1|,|H_b|\ge t_1/(t_b-t_1)$. Section 5 checks
$$
 \prod_{y<1} H_y(t_1)< t_1/(t_b-t_1),
$$
so $\operatorname{Re}\theta<0$ on that interval too. The logarithmic limits at the positive charges are $+\infty$, and at $1,b$ are $-\infty$. Hence $U$ increases strictly up to $x_m$ and decreases strictly afterwards, with one zero $J<-g_0$ certified in §5.

We spell out the level-line argument for this primitive. The set $\operatorname{Re}W=0$ has six rays leaving $i$ since $W$ has a triple zero and no other critical point in the upper half-plane. Each ray continues to the boundary. Along it $\operatorname{Im}W$ is strictly monotone, so it cannot return to $i$. An interior accumulation at a regular point is impossible by a local $W$ coordinate, in which the ray continues straight through. There are just six boundary ends. At finite nonzero $w$ only the two lifts of $J$ are possible by continuity, each with one transverse end since $U'(J)>0$. Near infinity the expansion gives two ends, graphs with $\operatorname{Im}z=\lambda/\pi+O(1/|z|)$ for large positive and negative real parts, by the nonzero vertical derivative. The involution gives two more at zero. Each end is a single curve there, so the six rays occupy all of them. No separate closed curve is possible by the maximum principle. Any further component would have to use another end.

The rays to the two lifts of $J$ project to the same simple arc $\gamma$ from $J$ to $\omega$, otherwise in the upper half-plane. Their union with $i$ separates the $w$ half-plane into two domains interchanged by the involution. On the domain adjacent to infinity the projection is one-to-one onto the upper half-plane slit along $\gamma$. Its real boundary uses the first copy for $x>J$ and the other for $x<J$. Define $E=-2\operatorname{Re}W$ there, extend by zero on $\gamma$ and reflect across the real axis. In particular
$$
 E(x)=-2|U(x)|,\qquad E(z)=2\pi|\operatorname{Im}z|-2\lambda+O(1/|z|)
 \quad (|z|\to\infty).
$$
The two remaining rays on this sheet go to infinity, dividing it into three sectors. The outer two adjoin the real boundary, with $E<0$, so $E$ is negative close to either side of the open arc. The middle sector has $E>0$, touches $\omega$ and contains a high vertical ray. This gives a path from $J$ along $\gamma$ to $\omega$ and then to infinity with $E\ge0$. These arcs are locally analytic away from the endpoints. Near $i$ use a local cube root of $W$ and the quadratic branching of $z$, so $\gamma$ has finite length and a regular tangent at $\omega$.

## 3. The trial measure

Let $\nu$ have density one on $[0,1]$ and $1/2$ on $[1,b]$, of mass $T_0=1+\alpha$. For a measure $\mu$ write $P^\mu(z)=\int\log(1/|z-t|)\,d\mu(t)$ and $\mathcal E(\mu)=\int P^\mu\,d\mu$. Define
$$
 4\pi\tau=\Delta(2\pi|\operatorname{Im}z|-E),\qquad \sigma=\tau+\nu .
$$
Off the real line and the two arcs the Laplacian vanishes. On the real line $\tau$ has density $1-v$ to the right of $J$ and $1+v$ to the left by the normal derivative jump. On each arc it has density $|\theta|/\pi$ with respect to length, since the derivative of $E$ into either side is $-2|\theta|$. There are no endpoint atoms, as the gradients are at worst logarithmic. Thus $\sigma$ is positive with real density $2$ on $(J,-g_0)$, $1$ on $(-g_0,d_0)$ and zero elsewhere. It has compact support and mass $O(s)$ on any disk of radius $s\le1$ by the bounded densities and the arc regularity.

Since $\Delta P^\tau=-2\pi\tau$, the sum $2\pi|\operatorname{Im}z|-E+2P^\tau$ is entire harmonic with at most logarithmic growth, hence constant. The expansion at infinity now forces $\tau(\mathbb C)=0$ and
$$
 2\pi|\operatorname{Im}z|+2P^\tau(z)=2\lambda+E(z). \tag{3}
$$
In particular $\sigma$ has mass $T_0$. We use the identity
$$
 2\lambda T_0-\mathcal E(\sigma)+\mathcal E(\nu)
   =\pi\int |\operatorname{Im}z|\,d\sigma
       +\int_{\mathbb R}|U|\,d(\sigma+\nu). \tag{4}
$$
To check it, integrate (3) against $(\sigma+\nu)/2$. The cross terms cancel by symmetry of the kernel and $E$ vanishes on the arcs.

On $\gamma$ directed from $J$ to $\omega$, $\operatorname{Im} W$ increases on the lift starting at the first copy of $J$. Indeed $\operatorname{Re} W$ is positive on the right near the starting point, and $dW$ has no interior zero along the arc. Thus $d\operatorname{Im}W=|\theta|\,|dz|$ there. Integration by parts gives
$$
 -\int_\gamma\operatorname{Im}z\,|\theta|\,|dz|
  =\operatorname{Re}\int_\gamma z\,dW=V(J).
$$
Here $W(i)=0$ and $\operatorname{Re}W(t_J)=0$. The first integral on the right of (4), with its factor $\pi$, is therefore $-2V(J)$. The second equals $V(d_0)+V(-g_0)-2V(J)+\tfrac12(V(1)+V(b))-V(0)$ by the real densities.

## 4. From the actual determinant to the field

Choose a small $\epsilon>0$. Take a real $x_0<0$ within $\epsilon$ of $J$ with $|rx_0+a_j+k|\ge r^{-2}$ for all integers $k$ and all large $r$. Such points have full measure locally, since the excluded lengths are $O(r^{-2})$ per $r$. Modify the start of the path of §2 in a disk about $J$ where $|E|<\epsilon$, starting vertically at $x_0$ and rejoining $\gamma$ inside the disk. Take $x_0$ close enough for this and choose a piecewise smooth continuation from $\omega$ into the positive sector, vertical near infinity. With the reflected lower path this gives an upward contour $\Gamma$ on which $E\ge-\epsilon$. We can and do take it simple. All subsequent $O$ constants may depend on this fixed choice.

### The contour expansion

At $X=\xi$ the matrix entry in row $t$ and column $s$ is
$$
 \sum_j c_j\sum_{k\ge K_j}\frac1{(t+a_j+k)(s+a_j+k)}.
$$
For $s\ne t$ this follows by telescoping, and on the diagonal by the oriented sum. Use
$$
 \Theta(\zeta)=\sum_j c_j\pi\cot\big(\pi(\zeta+a_j)\big).
$$
Its residues are $c_j$, and it is $O(e^{-2\pi|\operatorname{Im}\zeta|})$ for $|\operatorname{Im}\zeta|\ge1$ by the zero weight sum. Closing $r\Gamma$ to the left gives the part with all poles $-a_j-k<rx_0$ by integrating $\Theta(\zeta)/((t-\zeta)(s-\zeta))$ with $d\zeta/(2\pi i)$. Indeed the contour crosses the real line only at $rx_0$, and large closing rectangles can stay a fixed distance from the pole classes. The remaining corrections are simple point masses of signed weight $\pm c_j$ on the symmetric difference of the two index ranges. At scale $1/r$ these sites run with mesh $1/r$ between $x_0$ and the corresponding endpoint in $\mathcal S=(\delta,-g,-h)$, omitting $-g$ when $v=0$ in the weight triple. The endpoint count errors are bounded. Even the positive sites stay at least $1/4$ from every integer **before scaling**. No site coincides with a node or another site.

Expand first in the changed diagonal entries $X-\xi$. For $I\subseteq H\subseteq C$ the minor now omits $H$ and the factor is at most $e^{-\rho r|H|+O(r)}$. Expand this minor by multilinearity in the integral and point masses. Symmetrizing the $N-|H|$ variables gives the product of the two Cauchy determinants divided by $(N-|H|)!$ (expand one determinant and permute the variables in each term). Coincident points have zero determinant. Take absolute values. Restore every node of $H$ to both sets and put the same node among the particles. By the Cauchy determinant formula the spatial factor, in scaled coordinates $z_i$, becomes
$$
 \frac{\prod_{t<t'\in R}|(t-t')/r|\,
       \prod_{s<s'\in Q}|(s-s')/r|\,
       \prod_{i<j}|z_i-z_j|^2}
      {\prod_{t\in R,i}'|t/r-z_i|\;\prod_{s\in Q,i}'|s/r-z_i|}.
$$
Primes omit exact coincidences. In restoring one node, each new node difference cancels a denominator involving the added particle, and each new particle difference cancels the two new node denominators. The scaling powers and all ordering factors cost at most $e^{O(r\log r)}$.

The row and column grids each have distribution $r\nu$ with bounded discrepancy on intervals. For grid self-products the logarithmic sum over unordered pairs is $-r^2\mathcal E(\nu)/2+O(r\log r)$ per grid. Each inverse grid product for a particle contributes $rP^\nu(z_i)+O(\log r+\log(2+|z_i|))$ to the logarithm. To see both estimates, truncate the logarithm at distance $c r^{-3}$ for small fixed $c>0$. Non-omitted distances exceed this by the choice of $x_0$, the initial vertical segment, separation of the remaining contour from the real line and the fixed unscaled grid spacing. The integral truncation error is $O(r^{-3})$ against bounded density. The truncated function has total variation and endpoint size $O(\log r+\log(2+|z_i|))$ on the bounded node interval, so bounded discrepancy suffices. Omitted self-terms cost $O(\log r)$ each. For the pair estimate apply the same comparison in both variables.

On $\Gamma$, $|\Theta(rz)|\le r^{O(1)}e^{-2\pi r|\operatorname{Im}z|}$, using the same separation at the start. Thus with $F(z)=2\pi|\operatorname{Im}z|$ on the contour, $0$ at correction sites and $\rho$ at restored nodes, it remains to sum or integrate
$$
 e^{-r^2\mathcal E(\nu)}\,
 \prod_{i<j}|z_i-z_j|^2
 \prod_i (2+|z_i|)^{O(1)} e^{-r(F(z_i)-2P^\nu(z_i))} \tag{5}
$$
over $N$ particles, each discrete site used at most once, up to $e^{O(r\log r)}$.

### Energy inequality and site cost

For completeness the upper bound on the pair product follows by replacing each particle by uniform probability on its circle of radius $r^{-2}$. Denote the sum by $\beta$. Averaging $\log(1/|z|)$ on a circle truncates its singularity, so averaging in both variables cannot increase the pair kernel. Each self-energy is $2\log r$. Hence
$$
 \log\prod_{i<j}|z_i-z_j|^2\le-\mathcal E(\beta)+O(r\log r).
$$
Subtract $r\sigma$ and $(N-rT_0)$ times uniform unit-circle probability from $\beta$. The resulting compact signed measure has zero mass and nonnegative logarithmic energy. Indeed smooth it by convolution with a smooth probability supported on a shrinking disk. For the smooth zero-mass measure integration by parts gives the energy as $1/(2\pi)$ times the integral of the squared gradient of its potential, with the boundary term vanishing by zero mass. The potentials here are continuous by the disk bounds and circle formula, so the smoothed energies converge on compact support.

Expanding this nonnegative energy, the unit-circle term costs $O(r)+O(1)\sum_i\log(2+|z_i|)$ since $N-rT_0=O(1)$ and its potential is $-\log^+|z|$. Circle averaging changes $P^\sigma$ by $O(r^{-2})$ from the disk bound (integrate the disk mass divided by radius). It follows that the log pair product is at most
$$
 r^2\mathcal E(\sigma)-2r\sum_i P^\sigma(z_i)
       +O(r\log r)+O(1)\sum_i\log(2+|z_i|).
$$
Insert this in (5). On the contour (3) gives total field $F+2P^\tau=2\lambda+E$. The integral per particle is at most a constant times $e^{-r(2\lambda-\epsilon)}$, even with the polynomial factors, by linear growth on the vertical ends. A restored node has field $2\lambda-2U(t/r)+\rho\ge2\lambda$ by §5. At a correction site the loss below $2\lambda$ is $2|U|$. Since there are $O(r)$ sites with at most one particle each, the total possible loss in the exponent divided by $r^2$ is at most
$$
 2\sum_{s\in\mathcal S}\int_{\min(J,s)}^{\max(J,s)} |U(x)|\,dx
      +o(1)+O(\epsilon)
 =2\sum_s (V(s)-V(J))+o(1)+O(\epsilon).
$$
This uses the Riemann sums and $|x_0-J|<\epsilon$. The number of choices of sites or assignments is at most $e^{O(r\log r)}$. Using (4), then letting $\epsilon\downarrow0$, proves the decay bound for every $D<D_0$, where
$$
 D_0=\tfrac12(V(1)+V(b))-V(0)+V(-g_0)+V(d_0)-4V(J)
              -2\sum_{s\in\mathcal S}(V(s)-V(J)). \tag{6}
$$
The sum charges every active progression on either side of the crossing. The two-pole row has $\mathcal S=(\delta,-h)$ and $(d_0,g_0)=(\delta,h)$, so the $V(J)$ terms cancel.

## 5. Rational certificate

[curve.py](curve.py) uses closed rational intervals rounded outwards at multiples of $10^{-30}$. A square root uses integer square roots. Logarithms reduce to $[1,2]$ by powers of two. For $t=(x-1)/(x+1)$ there, sum $2t^{2j+1}/(2j+1)$ for $0\le j<32$ and add at most $2t^{65}/(65(1-t^2))$.

For the two left sides of (1) as a vector $F_0$, the Jacobian is
$$
 \begin{pmatrix}-s&-t/B\\-t&Bs\end{pmatrix},
 \qquad s=\sum m_y/R_y,\qquad t=\sum m_y(y-A)/R_y .
$$
On the closed square of radius $10^{-12}$ about the first two supplied centres, the code verifies that $z\mapsto z-CF_0(z)$ moves the centre by less than half the radius in max norm and has derivative with absolute row sums below $1/2$ throughout. Here $C$ is the inverse of the rational midpoint matrix at the centre. Thus a fixed point exists in the square, and invertibility gives (1). All further bounds use the entire square.

The checks include the signs of $\lambda,R_*$, the product inequality in §2 and opposite signs of $U$ and $\operatorname{Re}\theta$ at the endpoints of the respective $10^{-9}$-radius intervals for $J,x_m$. Finally (2) and (6) give the following outward enclosures from [output.txt](output.txt).

| $c$ | $D_0$ | $2U(x_m)$ |
| --- | --- | --- |
| $1/48$ | $[3.31244270,3.31244288]$ | $[7.14249513,7.14249518]$ |
| $13/144$ | $[3.45891039,3.45891057]$ | $[7.27139603,7.27139607]$ |
| $1/16$ | $[3.56290279,3.56290297]$ | $[7.35929802,7.35929807]$ |
| $5/48$ | $[3.62681047,3.62681062]$ | $[7.58778578,7.58778583]$ |

They place $D$ strictly below $D_0$ and $\rho$ above $2U(x_m)$ in all four rows. No numerical quadrature or root-finding accuracy is assumed.
