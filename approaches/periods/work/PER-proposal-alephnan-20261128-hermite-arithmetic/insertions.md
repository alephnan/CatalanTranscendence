# A linear height cutoff for the shifted family

Let $P_n$ be the shifted primitive specialization in [equation (18)](applications.md), $H_n=\|P_n\|_1$, $E_0=\tfrac92\log3$ and $\gamma=-\log(27(\sqrt[3]2-1)^3)$. We prove
$$
 \liminf_{n\to\infty}\frac1n\log\frac{|P_n(G)|}{H_n}
              \ge -E_0-\tfrac32\gamma . \tag{19}
$$
Consequently **every** sequence $n_j\to\infty$ with $H_{n_j}|P_{n_j}(G)|\to0$ must satisfy
$$
 \limsup_{j\to\infty}\frac{\log H_{n_j}}{n_j}
        \le\Lambda=\frac94\log3+\frac34\gamma=3.03159\ldots . \tag{20}
$$
More generally, if $\log H_n\ge(\Lambda+\epsilon)n$ for a fixed $\epsilon>0$ along a sequence, its scores exceed $\exp((2\epsilon-o(1))n)$. This rules out a degree-two witness along every such sequence. Whether the actual primitive heights fall below this cutoff infinitely often remains open.

## 1. Two positive comparison integrals

Use $b(t)=\sqrt{1+t^2}$, the ordinary logarithmic potentials with the positive sign $L_1(y)=\int\log|y-x|\,d\mu_*(x)$, $L_2(y)=\int\log|y-t|\,d\nu_*(t)$, and $B_0=\int\log b(t)\,d\nu_*(t)$. The equilibrium equations give
$$
        2L_1-L_2=-E_0 \quad\text{on }[0,1],\qquad
        2L_2-L_1=0 \quad\text{on }E.
$$
For integers $a,l\ge0$ and a positive weight $v$ let $Z(a,l;v)$ be the positive integral in [equation (1)](ensemble.md) with $a$ inner particles, $l$ exterior particles, their factorials $a!l!$, and the additional one-body multiplier $\prod_j v(t_j)$. Besides $D_n=Z(2n+1,n;1)$ take
$$
             Z_q=Z(2n,n-1;b),\qquad Z_g=Z(2n,n;1/b).
$$
For these three measures the compact exterior weight is exactly $|t|d\sigma(t)/b(t)^3$. The inner exponents of $b(x_i)$ in $Z_q,Z_g$ are respectively $3n-1,3n-2$. Absorb the fixed powers into $\beta_1$. The upper estimate (3) and the product-law lower estimate apply in each case: the fixed powers of the inner $b$ are bounded above and below by positive constants. Each normalized integral therefore concentrates at the same $(\mu_*,\nu_*)$ with speed $n^2$. The argument for (5) applies to a sum of continuous bounded tilts on the two compact arcs.

Insert a new inner variable $y$ into $Z_g$ and both an inner variable $y$ and an exterior variable $s$ into $Z_q$. Comparison with $D_n$ gives
$$
 \liminf_{n\to\infty}\frac1n\log\frac{D_n}{Z_g}\ge -E_0+B_0,\qquad
 \liminf_{n\to\infty}\frac1n\log\frac{D_n}{Z_q}\ge -E_0-B_0 . \tag{21}
$$
Here are the details at possible collisions and at infinity. Restrict the inserted $y$ to $J=[1/4,3/4]$ and $s$ to $K=[-2,-1]$, using normalized Lebesgue measure on these intervals. The original one-body weights on the inserted variables dominate fixed positive multiples of these probabilities. Inserting into $Z_g$ introduces
$$
                   \prod_i |y-x_i|^2\prod_j \frac{b(t_j)}{|y-t_j|}.
$$
Inserting into $Z_q$ introduces
$$
 \frac1{|y-s|}\prod_i\frac{|y-x_i|^2}{|s-x_i|}
             \prod_j\frac{|s-t_j|^2}{|y-t_j|\,b(t_j)}.
$$
The extra factorial ratios have logarithms $O(\log(n+1))$. Apply Jensen's inequality to the inserted averages of these positive products while holding the original configuration fixed. The averaged logarithms of the one-particle factors are bounded continuous functions on the respective **compact** arcs. For example, the uniform interval average of $\log|s-t|$ is finite continuous through $t\in K$, by the antiderivative $u\log|u|-u$. At infinity the logarithms of the indicated exterior ratios are bounded and tend to zero uniformly in $y,s$. The mutual factor $1/|y-s|$ is bounded above and below.

The normalized log of each resulting lower bound is thus a continuous linear statistic of the old configuration up to $o(1)$. Restrict the old configurations to any sufficiently small fixed neighborhood of equilibrium, whose probability tends to one. For $Z_g$ the limiting statistic is the $J$-average of $2L_1(y)-L_2(y)+B_0$. For $Z_q$ it is the $J\times K$-average of $2L_1(y)-L_2(y)+2L_2(s)-L_1(s)-B_0$. These averages are exactly the two right sides in (21). Shrinking the tolerance proves the inequalities. This comparison addresses changes in particle count on the linear scale, which the quadratic logarithmic determinant limit alone does not control.

## 2. Cofactors at a complex point

In the shifted problem the $2n$ moment rows carry $n+1$ first-block columns of degrees $0,\ldots,n$ and $n$ second-block columns of degrees $0,\ldots,n-1$. Take the signed cofactor vector in this raw normalization and denote its feature polynomials by $p,q$ as in the [original calculation](applications.md). Write $g(y)=p(y)+h(y)q(y)$, with $h(y)=y\int(y-t)^{-1}\,d\sigma(t)$ off the exterior. With expectations for the positive laws of $Z_q,Z_g$ we have, at nonreal $y$,
$$
 \begin{aligned}
 |q(y)| &\le Z_q\ \mathbb E_q\prod_j \frac{|y-t_j|}{b(t_j)},\\
 |g(y)| &\le Z_g\ \mathbb E_g
                  \left[\prod_i|y-x_i|\prod_j\frac{b(t_j)}{|y-t_j|}\right]. \tag{22}
 \end{aligned}
$$
For the first inequality omit successively one second-block column. Before the cofactor sign, replacing the Vandermonde by the alternant with missing degree $j$ supplies $e_{n-1-j}(t)$. All common orientation signs and the signed exterior density are independent of $j$. The alternating cofactor signs and the sum of the $y^j$ give, up to an overall sign, the **single** polynomial $\prod_l(y-t_l)$. Taking its modulus at this stage preserves the dependence on $y$. For the second inequality append the full feature row at $y$. Its Cauchy–Vandermonde expression supplies the additional factors $\prod_i(y-x_i)/\prod_j(y-t_j)$ precisely as in (13), now with $2n$ ordinary rows and $n$ exterior variables. Truncating the exterior integrals and then taking limits is justified by the displayed positive bounds, whose compact weights are integrable. Both inequalities extend to $y\in J$, interpreting the vanishing inner factors directly.

For each fixed nonreal $y$, all logarithms in the two tilts in (22) are bounded continuous on the compact arcs. Combine their limits from (5) and (21) to obtain
$$
 \begin{aligned}
 \limsup n^{-1}\log(|q(y)|/D_n)&\le E_0+L_2(y),\\
 \limsup n^{-1}\log(|g(y)|/D_n)&\le E_0+L_1(y)-L_2(y). \tag{23}
 \end{aligned}
$$
The factors $B_0$ cancel in both expressions. The bound for $p(y)=g(y)-h(y)q(y)$ is consequently $E_0+\max(L_2(y),L_1(y)-L_2(y))$.

## 3. The specialization on the exterior support

We need $p(-1),q(-1)$, where a Cauchy denominator in $g$ meets the support. To justify passage to the real point first record a uniform bound on $|y|\le2$. The first inequality of (22) directly bounds $|q(y)|/D_n\le e^{C n}$ there, using (21) and $|y-t|/b(t)\le3$. On $J$, the second bounds $|g(y)|/D_n\le e^{C'n}$ since $|y-x|\le1$ and $b(t)/|y-t|$ is bounded uniformly. The same bound with a new constant follows for $p$ on $J$. Lagrange interpolation at $n+1$ equispaced nodes of $J$ bounds its supremum on $|y|\le2$ by $(12e)^n$ times its supremum on $J$. Indeed each numerator product is at most $3^n$, the $i$-th denominator has absolute value $(2n)^{-n}i!(n-i)!$, and $\sum_i1/(i!(n-i)!)=2^n/n!$. This supplies a uniform upper bound for $n^{-1}\log(|p|/D_n)$ on a disk.

For $0<r<1/2$ use the circle centered at $-1$ of radius $r$. The submean inequality for $\log|p|$ and $\log|q|$ evaluates each polynomial at the center from above. It also follows by factoring the polynomial and averaging $\log|y-y_0|$ on the circle. A zero or an identically zero polynomial gives the same inequality with value $-\infty$. Apply the reverse Fatou inequality to the averages using the preceding uniform upper bound. Equations (23) bound the integrands except at the two real points, which have angular measure zero. The potentials are continuous up to $-1$: the exterior density is bounded on a compact neighborhood of $-1$ and the integral of the absolute logarithmic singularity on an interval of radius $\eta$ is $O(\eta|\log\eta|)$ uniformly for centers near that point. The remaining parts are continuous by dominated convergence. Letting $r\downarrow0$ thus gives
$$
        \limsup n^{-1}\log\big(\max(|p(-1)|,|q(-1)|)/D_n\big)
                      \le E_0+\tfrac12\gamma . \tag{24}
$$
Here $L_1(-1)=\gamma$ by (9), and $2L_2(-1)=L_1(-1)$ by the exterior Euler equation.

In this raw cofactor normalization the modulus of the shifted first surviving Taylor coefficient is **exactly** $D_n$. Appending the next moment row pairs it with its cofactor vector and gives the square determinant (1), up to the Taylor sign. Equations (17) and (24) therefore bound the raw specialization without any division by a possibly small exterior cofactor. Indeed $B(1)=(-1)^n p(-1)$, $C(1)=(-1)^nq(-1)$ and $A(1)=R_n(1)-G B(1)-G^2 C(1)$. Thus
$$
 |R_n(1)|=D_n e^{-\gamma n+o(n)},\qquad
 |A(1)|+|B(1)|+|C(1)|\le D_n e^{(E_0+\gamma/2)n+o(n)}.
$$
The ratio of these quantities is invariant under clearing denominators, removing the full specialization gcd, and choosing a sign. This proves (19) and (20).
