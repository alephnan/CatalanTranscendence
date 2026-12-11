# Moving-pole Löwner determinants at the weights $(1,-4,3)$: the slopes $\pm1/16$

Source throughout: S. Litsey, *Löwner determinants with moving poles and irrationality measures*, Hexagon 2612.00901v1, 9 December 2026 ([bibliography entry](../../../../BIBLIOGRAPHY.md)). Section, theorem and table numbers refer to that version.

## 1. Rate check

**Criterion and threshold.** Theorem 3.2 of the source: a configuration has a denominator constant $\Lambda$ and a decay constant $D$, both on the scale $r^2$. If $D>\Lambda$ then $\mu(\xi)\le\rho/(D-\Lambda)$, and a finite exponent in the source's convention gives $\xi\notin\mathbb Q$. The threshold is $D_0-\Lambda>0$.

**Family.** Simple poles at $1/4,1/2,1$ with weights $(1,-4,3)$, speeds $(0,g_{1/2},g_1)$ and ratio $\alpha$. The number is

$$\xi=\psi'(1/4)-4\psi'(1/2)+3\psi'(1)=8G-\tfrac{\pi^2}{2}=8\Bigl(G-\tfrac{\pi^2}{16}\Bigr).$$

With $3/4$ in place of $1/4$ it is $-8(G+\pi^2/16)$.

**Exponents.** $\Lambda$ is computed here exactly. $D_0$ and $\rho$ are the source's Table 9 values for the same $\alpha$ and speeds.

| Source line for $\alpha$, speeds, $D_0$, $\rho$ | $\alpha$ | $g_{1/2}$ | $g_1$ | $\Lambda$ (exact, this package) | $D_0$ | $D_0-\Lambda$ | $\rho$ | $\rho/(D_0-\Lambda)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10 | 1/16 | 5/98 | 16/113 | 91869360949980329572733/25758123109952038041600 = 3.566617045… | 3.60144389303 | 0.034826847… | 7.37833519 | 211.858 |
| 14 | 14/213 | 7/211 | 4/27 | 116140038471174841451/32444591051205693360 = 3.579642544… | 3.59439433272 | 0.014751788… | 7.37622754 | 500.023 |

**Sizes.** The constant $\Lambda$ is an exact rational, so no extrapolation enters. The parameters of line 10 admit only $r$ divisible by $88592$, so actual determinants at these parameters are out of reach. The finite divisibility bound is tested instead at $\alpha=1/2$, speeds $(0,1/4,1/2)$ and $r=8,12,16$ (Section 5).

**Decision.** The margin is positive on seven of the nine tabulated three-pole energy lines. Proceed.

## 2. Statement

**Conditional.** Assume the following statements of the source: Theorem 3.2 (the criterion), Theorem 4.1 (the two content bounds), Theorem 4.6 with formula (4.5) (the denominator constant), Corollary 7.3 with Remark 6.2 (the decay property for every $D<D_0$ and $\rho\ge2U(x_1)$, independent of the weights), and the numerical certificate of Table 9, line 10. Then

$$\mu\Bigl(G-\frac{\pi^2}{16}\Bigr)\le211.858,\qquad\mu\Bigl(G+\frac{\pi^2}{16}\Bigr)\le211.858,$$

and in particular $G-\pi^2/16$ and $G+\pi^2/16$ are irrational. With the certificate of line 14 in place of line 10, the bound is $500.023$.

The configuration $(1,-4,3)$ does not appear in the source. Theorem 1.3(i) there has the slopes $\pm5/48$ and $\pm13/144$ only. The statement says nothing about linear independence of $1,\pi^2,G$: that needs every rational slope.

## 3. What is taken from the source

1. **The number.** For simple poles, $\xi=\sum_jc_j\psi'(a_j)$, with $\sum_jc_j=0$. Here $\psi'(1/4)=\pi^2+8G$, $\psi'(1/2)=\pi^2/2$, $\psi'(1)=\pi^2/6$. Since $\psi'(1/4)+\psi'(3/4)=4\psi'(1/2)$, also $\xi=3\psi'(1)-\psi'(3/4)$.
2. **The decay.** Remark 6.2 says that the energy problem does not involve the weights and depends only on $\alpha$, the speeds and the multiplicities. Section 8.2 says that the curve does not depend on the pole positions $a$. Line 14 of the source has the same poles and speeds as the second row of the table above, so only Remark 6.2 is used there. Line 10 has a pole $a/5$ in place of $1/4$, so the first row also uses the independence of $a$. The source reuses an energy problem across weights itself: its lines 4 and 5 share $\alpha$ and the speeds and differ in the weights (their $D_0$ differ through the choice of curve $x_1$).
3. **The denominators.** Theorem 4.6: $\Lambda=2(1+\alpha)x_*-\frac1{\varphi(Q)}\sum_\iota\int_{x_*}^{x_{\max}}\kappa_\iota(x)\,dx$, where $\kappa_\iota(x)\le0$ is any valid bound for $v_p(P_I)/r$ at primes $p\sim xr$, $p\equiv\iota\pmod Q$. Only this part depends on the weights, and it is recomputed here.

## 4. The denominator constant

Fix a prime $p\equiv\iota\pmod Q$, $Q=\operatorname{lcm}(2,\text{denominators})$. For a pole $a=A/q$ let $\vartheta_a=B/q\in(0,1]$ with $pB\equiv A\pmod q$. The terms $c/(k+a+G_a)$ of $f$ whose numerator is divisible by $p$ are $c/(p\theta)$ with $\theta\in\vartheta_a+\mathbb Z_{\ge0}$. The cut values are

$$V(t)=\sum_jc_j\!\!\sum_{a_j+G_j\le p\theta<a_j+G_j+t}\!\!\theta^{-1},\qquad E(t)=\sum_jc_j\!\!\sum_{0<p\theta<a_j+G_j+t}\!\!\theta^{-2}.$$

For a residue class $\omega$ modulo $p$ the block $B_\omega$ has rows and columns at the row and column nodes $\equiv\omega$, off-diagonal entries $(V(u)-V(t))/((u-t)/p)$ and diagonal entries $-E(t)$. Let $K_\omega,K'_\omega$ be its right and left kernels over $\mathbb Q$, and for $\lambda\in\mathbb Q\cup\{\infty\}$ let $K_\omega(\lambda)$ be the subspace $\sum_u(V(u)-\lambda)x_u=0$ (for $\lambda=\infty$: $\sum_ux_u=0$). With $N'$ the size of $L_I$, Theorem 4.1 gives

$$\text{(i)}\ \ v_p(P_I)\ge-2N'+\sum_\omega\dim K_\omega,\qquad\text{(ii)}\ \ v_p(P_I)\ge-2N'+\sum_\omega\bigl(\dim K_\omega(\lambda)+\dim K'_\omega(\lambda)\bigr).$$

**Why (ii) holds (a check made for this package: simple poles, $p\nmid Q$, $p^2$ larger than every numerator that occurs).** Put $M=p^2L_I$. Within a class, $M\equiv B_\omega\pmod{p^2}$: the terms not divisible by $p$ fill whole periods, and the inverses of the nonzero residues sum to $0$ modulo $p$. Across classes $\omega\ne\omega'$, $M_{t,u}\equiv p\,(V(u)-V(t))/(\omega'-\omega)\pmod{p^2}$. So $M$ has corank at least $\sum\dim K_\omega$ modulo $p$, and for kernel vectors $x'\in K'_\omega$, $x\in K_{\omega'}$ the form $x'^{\mathsf T}Mx/p$ is $0$ modulo $p$ when $\omega=\omega'$ and is $\bigl(\sum x'_t\cdot\sum V(u)x_u-\sum V(t)x'_t\cdot\sum x_u\bigr)/(\omega'-\omega)$ otherwise. The latter vanishes on $K'(\lambda)\times K(\lambda)$. If the reduction of $M$ has corank $k$, then $v_p(\det M)\ge2k-\operatorname{rank}$ of this form on the two kernels (Smith normal form), and a form that vanishes on subspaces of dimensions $k_1,k_2$ has rank at most $2k-k_1-k_2$. Hence $v_p(\det M)\ge k_1+k_2$.

**Asymptotics.** With $p=xr$, a class is a point $y\in[0,x)$ with nodes $y,y+x,\dots<1+2\alpha$. Nodes below $1$ are common. Above $1$ they alternate between row-only and column-only, with both parities equally frequent. The jumps of $V$ and $E$ sit at $x\theta-g_a$ and are $c/\theta$, $c/\theta^2$. Each bound is piecewise affine in $x$ with rational breakpoints, so the integral is an exact rational. [The script](replay.py) takes $\kappa_\iota=\min(0,\max)$ over (i) and (ii) for $\lambda=0$, $\infty$ and every $\lambda$ at which some class kernel is unconstrained. It checks affinity at a third point of every interval.

**Why $(1,-4,3)$ is special.** For $p\equiv1\pmod4$ the first jumps of $E$ are $16c_1$ at the pole $1/4$ and $4c_2$ at the pole $1/2$. They cancel exactly when $c_2=-4c_1$. A class whose only node lies after both jumps and before the first jump of the pole $1$ then has the zero $1\times1$ block, with $V=4c_1+2c_2=-4c_1$. Bound (ii) at $\lambda=-4c_1$ counts it twice. In the replay the gain over generic weights lies entirely in the class $p\equiv1\pmod4$: on line 10, $\int\kappa_1$ rises from $-4.392$ to $-4.094$ and $\int\kappa_3$ is unchanged. The weights $(3,-1,-2)$ of the source's line 14 satisfy the analogous relation $4c_1/3+2c_2+c_3=0$ among the first jumps of $V$ for $p\equiv3\pmod4$.

## 5. Checks

All output is in [output.txt](output.txt).

- **A.** The script reproduces 15 exact rationals of Table 4: lines 1–7 and 9–16, with lines 6 and 10 at the generic weight $t=7/11$. Line 8 was not replayed because its speed was not legible in the text extraction used. The source was read through a text extraction of the PDF, and these 15 agreements are the check that its definitions were transcribed correctly.
- **B, D.** $(1,-4,3)$ has positive margin with the certificates of lines 3, 6, 7, 10, 12, 13, 14 and negative margin with lines 1 and 4. Only the source's assignment of speeds works on line 14.
- **C.** On lines 10 and 14 the weights $(1,t,-1-t)$ have positive margin for $t=0,-1/3,-4$ (slopes $5/48$, $13/144$, $-1/16$). The nearest failures are $t=-3$ (slope $-1/48$, and $+1/48$ with the pole $3/4$; margin $-0.0225$) and $t=-2$ (the same two slopes with the poles exchanged; margin $-0.0505$). Generic weights fail by $0.114$. The candidates $t\in\{-5,-4,-3,-2,-2/3,-4/9,-1/3,-7/27,0,1/3,7/9,1,3,15\}$, the cancellations among the first jumps of $V$ and $E$, were fixed before the scan ($t=-1$ is the two-pole set of E). An exploratory grid of 500 values of $t$ on line 10 ([grid.txt](grid.txt)) found no weight below the generic value outside this list.
- **E.** The two-pole set $\{1/4,1/2\}$, which also gives $G+\pi^2/16$, fails on every two-pole line. The set $\{1/4,1\}$ on line 15 returns the source's $18.856$.
- **F.** For $\alpha=1/2$, speeds $(0,1/4,1/2)$ and $r=8,12,16$, the actual valuations of the content of $\det L(X)$ respect the finite bounds at all 59 tested primes for each of four weight vectors. Summed over the primes at $r=16$, $(1,-4,3)$ has valuation $-335$ against $-346$ for the generic $(1,7,-8)$.

## 6. Limits

- The result is conditional on a preprint two days old. Its Lean formalization (Section 9 of the source) was not replayed, and $D_0$, $\rho$ are copied decimals from Table 9. Nothing here re-derives the decay.
- The transfer of the decay certificate to new weights rests on Remark 6.2 as written. A reader of the source should confirm that Corollary 7.3 has no hypothesis on the weights beyond those of a configuration.
- $\Lambda$ is the source's bound, recomputed. The argument for (ii) above is a check of that theorem for simple poles, not a replacement for its proof.
- M2 is not reached. The known conditional slopes at conductor four become $\pm5/48$, $\pm13/144$, $\pm1/16$.
- No energy data were computed here. New speeds tuned to $(1,-4,3)$ may lower $211.858$, and speeds tuned to $(1,-3,2)$ may decide the slopes $\pm1/48$. That needs the source's $D_0$ computation for new parameters and is the first next step.
