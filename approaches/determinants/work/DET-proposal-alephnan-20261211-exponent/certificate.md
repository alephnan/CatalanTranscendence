# Local bounds for the two critical arcs

## 1. Inputs and rate check

To pay at most $0.113N^2+o(N^2)$ in [the determinant estimate](proof.md), we need a harmonic column weight on a disk around the upper critical arc, a quadratic bound for $H$ there, and four uniform pair bounds. This note proves those inequalities from the following G239 hypotheses. Numerical tests on a discrete set without interpolation would not suffice.

**Source statement checked, used as hypotheses.** All links in this section refer to Sean Litsey's [G239 source][paper] at `e0600b0eb920c02237c14515057b77f2638423e8`. Use the notation and curve of [the proof, §2](proof.md). The sheets are the analytic branches of the [quartic][coeff] in §8.1. The node $(w,Y)$ has $Y=y_1(w)=y_4(w)$. The cleared quartic and both first partial derivatives vanish there. Let $M=H_1(w)<265.483$ and assume $H_2(w)-M\le-16.4$ as in §8, dividing the stated heights by four.

The [family box][box] gives enclosures for the four real free coefficients $V_0,\ldots,V_3$ and the complex node coordinates. Here are larger disks with their radii in the last column.

| Variables | Centers | Radius |
| --- | --- | ---: |
| $V_0,V_1$ | $-3.036539677,-3.063226069$ | $3\cdot10^{-8}$ |
| $V_2,V_3$ | $1.929869654,1.608370399$ | $3\cdot10^{-8}$ |
| $w$ | $-0.752677316+0.981438196i$ | $4\cdot10^{-8}$ |
| $Y$ | $0.570334024+0.488774193i$ | $4\cdot10^{-8}$ |

Write $t=s-1/2$ for the centered cubic parameter. Use the [sheet and height enclosures][semantic], also used in [the path proof][path]. There are polynomials $p_1^*,p_4^*,p_2^*$ in the path parameter and real polynomials $Q_0,Q_1$ with the following properties for $|t|\le1/2$ (use interior limits at the endpoints).
$$
 \left|\frac{y_i(z(t))-Y}{t}-p_i^*(t)\right|\le0.001\quad(i=1,4),
 \qquad |y_2(z(t))-p_2^*(t)|\le0.0001 .
$$
The quotients at zero mean their continuous extensions. We use
$$
\begin{aligned}
 |58\Re((p_1^*-p_4^*)z')+2Q_0+tQ_0'|&\le 8,\\
 |58\Re((p_2^*-Y-tp_4^*)z')+Q_1'|&\le 1,\\
 Q_0\ge40,\qquad Q_1&\ge3,\qquad Q_1(0)\le16.4 .
\end{aligned}
$$
The three $p_i^*(0)$ in order $1,4,2$ are the complex numerators in `MIDPOINTS` in [curve.py](curve.py), divided by $2(2^{80}+51)$. The optional `--source` replay reads [the first packed file][unit] and [the second][root], checks inclusion of the family box and the three midpoint values. Indeed the [input polynomial][poly] uses $T_{|i-127|}(2s-1)$ for $0\le i\le254$ with signed coefficients decoded as the $i$-th base-$2^{88}$ digit minus $2^{87}$. At $s=1/2$ these Chebyshev values cycle through $1,0,-1,0$ in the degree.

**Whole-path consequence.** With $|z'(t)|\le16$ (also immediate from (2) and the box), equation (4) of [the proof](proof.md) gives
$$
 |(H_1(z(t))+t^2Q_0)'|\le (8+58\cdot0.002\cdot16)|t|,
 \qquad |(H_2(z(t))+Q_1)'|\le1+58\cdot0.0011\cdot16.
$$
Integrate from zero, using $H_2(w)+Q_1(0)\le M$. This gives $H_1(z(t))\le M-35t^2$ and $H_2(z(t))\le M-1.98$. Hence outside $I=[-0.18,0.18]$, the loss from the maximum exceeds $1.1$.

## 2. Three sheets on a disk

**Finite certificate.** The calculations below use [curve.py](curve.py) with [this driver](replay.py) and [saved output](replay.txt). All inequality decisions use integer arithmetic. The disk representation has center coordinates and radius in units of $10^{-20}$. Moduli use integer square roots with outward rounding. For multiplication about centers $a_0,b_0$ use error $|a|r_b+|b_0|r_a$ with an upper bound for $|a|$. For inversion use $r_a/(|a_0|(|a_0|-r_a))$ with a positive denominator lower bound. Where both center coordinates are rounded down, two more units in the radius suffice. For a polynomial write $\|f\|$ for the sum of absolute values of coefficients, or its outward upper bound, so that $|f(u)|\le\|f\|$ for $|u|\le1$.

Let $A=0.7i$, $h_0=1.02$, and
$$
 f(u)=w+\frac{h_0u}{1+Au}.
$$
This carries $|u|\le1$ onto $|z-w-1.4i|\le2$, as seen from $u=(z-w)/(h_0-A(z-w))$. This disk lies in the open upper half-plane.

For clarity denote the cleared quartic [`GPolynomial`][coeff] by $P(y,z)$. In the source notation of §8.1, $a_1,a_2,a_3,b_1,b_2,\bar b$ equal $(89,30,315,35,12,279)/232$, and
$$
\begin{aligned}
 P={}& z^3(z-1)^3(z+1)y^4\\
 &+z^2(z-1)^2(z+1)((2a_3+b_1)(z-1)-(a_2-b_2)z)y^3\\
 &+z(z-1)N_2(z)y^2-N_3(z)y+N_4(z).
\end{aligned}
$$
The ascending coefficient lists of $N_2,N_3,N_4$ are $(A_0,A_1,V_0,A_3)$, $(B_0,B_1,V_1,V_2,B_4)$, $(C_0,V_3,C_2)$, respectively, with $A_j,B_j,C_j$ as in [the source][coeff] and `quartic` in the replay. Set
$$
 F(y,u)=(1+Au)^7P(y,f(u)),\qquad
 T(v,u)=u^{-2}F(Y+uv,u).
$$
The node equations imply polynomial divisibility. For perturbed parameters in the interval computations define $T$ by dropping the coefficients of $u^0,u^1$ in the numerator before division. This agrees at the actual node and remains polynomial in all parameters.

For sheets $1,4$ we enclose the analytic functions $(y_i(f(u))-Y)/u$ as roots of $T$, and for sheet $2$ we enclose $y_2(f(u))$ directly as a root of $F$. The initial data at $u=0$ are given by §1, multiplying the two path slopes by $h_0/D_1$. For any of the three problems write $R(v,u)$ for the polynomial. The witness generator takes three Newton steps on the constant term and recursively cancels successive powers of $u$ to give a point polynomial $p(u)$ of degree at most 40. Write $R(p(u)+x,u)=\sum_{k=0}^4F_k(u)x^k$. The replay also generates a polynomial $J$ of degree at most 60 approximating $1/F_1$ by formal division. These choices require no accuracy assumptions.

For $\epsilon=0.001$ the replay checks, in units of $10^{-9}$, the strict inequalities in this table.

| Sheet | Upper modulus of $JF_0$ | Lower $(1-\|1-JF_1\|)\epsilon$ | Upper $\sum_{k=2}^4\|JF_k\|\epsilon^k$ |
| --- | ---: | ---: | ---: |
| 1 | 36542 | 591194 | 8889 |
| 4 | 46224 | 775714 | 26588 |
| 2 | 6073 | 247840 | 34663 |

For the first column use the following refinement. Fix $u$ and regard $b=JF_0$ as a polynomial in the six normalized parameter displacements $\theta_i$ from the centers of §1, each of modulus at most one. Compute a bound $B$ for $|b|$ with every radius multiplied by $L=10^6$ using coefficient sums in $u$. The terms of degree at least two in $b(s\theta)$ have sum of absolute values at $s=1$ at most $B/(L(L-1))$ by Cauchy's estimate on $|s|=L$. The same holds along the six coordinate axes. Therefore
$$
 |b(\theta)|\le |b(0)|+\sum_{i=1}^6|b(e_i)-b(0)|+8B/L^2 .
$$
The first seven absolute values on the right are bounded via coefficient sums. The witnesses $J,p$ stay fixed throughout.

The first and last columns sum to less than the middle one. Thus on $|x|=\epsilon$ the linear term $JF_1 x$ strictly dominates all others, uniformly in $|u|\le1$. By Rouché's theorem each disk contains one root counted with multiplicity and none on its boundary. The initial enclosures lie strictly in the corresponding disks by `sheets`. Since the source sheets are continuous on the closed disk and their divided differences extend at zero, none can leave its disk. Denote the resulting point polynomials by $p_1,p_4,p_2$.

## 3. The dominant column and curvature

By (4) and the initial gap, to show $c_1>c_2$ on the entire disk it suffices to prove
$$
 58\Re\int_0^u (y_2(f(s))-y_1(f(s)))f'(s)\,ds<16.4.
$$
Approximate the difference by $p=p_2-Y-up_1$. The two sheet errors integrated along a radius cost at most $2\epsilon h_0/(1-0.7)=0.0068$. Truncate the series of $f'(u)=h_0/(1+Au)^2$ before degree $m=50$. The additional error is bounded by
$$
 \|p\| h_0 (0.7)^m\frac{m+1-0.7m}{(1-0.7)^2}.
$$
Integrate the resulting polynomial exactly with outward rounding. Its real part takes its maximum on $|u|=1$. Use the two semicircles $\pm(1+it)/(1-it)$ on $-1\le t\le1$, with mesh $1/512$. Their speed is at most two, so any point is within chord distance $1/512$ of one sampled point. Multiply this distance by the coefficient sum of the approximating derivative to cover the gaps. The total upper bound including both errors is $0.269178$ before multiplication by $58$, sufficient since $58\cdot0.269178<16.4$.

For curvature and pairs, divide $I$ into $360$ closed intervals of width $0.001$, using a disk about each midpoint with radius $0.0005$. For $u=f^{-1}(z(t))$ and $d(t)=D_1+D_2t+D_3t^2$ use
$$
 u/t=d(t)/(h_0-Atd(t)).
$$
The replay verifies $|u|<1$ on each interval. With $v=t+t^2/3$, the quotient
$$
 -\frac{(H_1(z(t)))'}{2v v'}
 =-29\Re\frac{(p_1(u)-p_4(u)+e)(u/t)z'(t)}{(1+t/3)(1+2t/3)},
 \qquad |e|\le0.002
$$
has the removable quotient on the right at zero. Its lower bound is $53.481$. Integrate on the two sides of zero with the respective signs of $v$ to get $H_1(z(t))\le M-53v(t)^2$. The preceding column inequality makes this an estimate on $H$.

## 4. Pair bounds

Using $R,V$ of [§4 of the proof](proof.md), for all $64{,}980$ unordered pairs of intervals including equal ones enclose
$$
 T=\left|\frac{D_1+D_2(t+u)+D_3(t^2+tu+u^2)}
                   {1+(t+u)/3}\right|^2 V(t)V(u),\quad
 B=|z(t)-\overline{z(u)}|R(t)R(u).
$$
Here $u$ is a second real path parameter. The quotient in $T$ is $(z(t)-z(u))/(v(t)-v(u))$ with the diagonal filled in. All square-root lower bounds in denominators are checked positive. For $S=v(t)^2+v(u)^2$, the four upper bounds on $T,B,Te^{-21S},Be^{-12S}$ are respectively
$$
 1.054660,\qquad 0.291959,\qquad 0.392515,\qquad 0.213582 .
$$
To bound $\exp(-qv(t)^2)$ from above, invert a lower bound for the first eight terms of the positive series of $\exp(qv(t)^2)$. These four inequalities imply (10). This finishes the local checks for every point of the specified compact sets.

[paper]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
[coeff]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Root/G239/Curve/Coefficients.lean
[box]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Root/G239/Curve/Loop/FamilyBox.lean
[semantic]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Root/G239/Curve/Loop/SemanticInputs.lean
[path]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Root/G239/Curve/Loop/FamilyReaches.lean
[unit]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Root/G239/Curve/Loop/CompactUnitData.lean
[root]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Root/G239/Curve/Loop/RootData.lean
[poly]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Root/G239/Curve/Loop/PolynomialInputs.lean
