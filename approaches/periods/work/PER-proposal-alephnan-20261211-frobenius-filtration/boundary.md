# What the saved powers buy

Use the **original** $z$ of [Theorem 1](proof.md) and the analytic hypotheses of [Theorem 2](rank.md#the-analytic-comparison). Take any algebraic $X_0$ of degree $D\ge2$ and $K=\mathbb Q(X_0)$. This covers every hypothetical $X_0=g=G/2$ of degree at least two. The quadratic case is the most favorable degree in the matched comparison of [#131](https://github.com/alephnan/CatalanTranscendence/pull/131). We derive bounds here without assuming that comparison.

**Proposition (proved here).** For even $m=2a$ put $V_m=m\log(a/4)+\log4$. At odd $m\ge3$ take the mean of $V_{m-1}$ and $V_{m+1}$. Then
$$
             mL-I\ \le\ U_m:=4(m-1)\log2+V_m
                       \ <\ 2(B_k-T_k)/m,\qquad m=\binom{k+2}2 .        \tag{16}
$$
The first summand in $U_m$ can be reduced to $8(m-1)\log 2/D$ and dropped altogether unless a dyadic embedding sends $X_0$ to
$$
                       \rho_*=-\tfrac14\sum_{j\ge0}e_j\in\mathbb Q_2.
$$
The match for $g$ is open. Thus no cutoff in this family wins from the new bound alone. The upper bound on the denominator in (3) is **not** a lower bound on its true size.

## Infinite places

Fix an embedding $\sigma:K\to\mathbb C$. In the notation of [the real solution](rank.md#the-real-solution-and-its-monodromy), the corresponding solution is $v(H+\delta E)$ with $\delta=\sigma(X_0)-g$. At $v=-1$ the branch of (13) has logarithmic part $2\kappa C$. On every loop in the signed punctured sphere, with $S=(E,iC)^{\mathsf t}$, the action is
$$
        S\longmapsto M S,\qquad H\longmapsto H+4i\kappa\,b S,\qquad
         M\in\mathrm{SL}_2(\mathbb Z),\quad M\equiv 1\bmod2,\quad
         b\in\mathbb Z^{1\times2}.
$$
Indeed the loops at $1,0$ fix $H$. At $-1$ the increment is $2\kappa$ times that of $C$ by (13). The homogeneous matrix there is an integral conjugate of $M_0$ by $M_1$ or its inverse. These three generators give the assertion by products. Consequently on any arriving path to $-1$ the real part of the $C$ coefficient for $H+\delta E$ is
$$
                2\kappa(1-2b_2)-M_{12}\operatorname{Im}\sigma(X_0).
$$
Indeed $g$ is real and the coefficient from $\delta E$ is $i M_{12}\delta$. This real part cannot vanish. Its first summand is a nonzero rational multiple of $\pi^2$ and the second is algebraic, since complex conjugation preserves algebraicity. We use [Lindemann's theorem on the transcendence of $\pi$](https://mathworld.wolfram.com/Pi.html). For real embeddings the second term is zero.

Continue $v$ from one on the template disk outside the preimages of the cusps. A loop changing its sign would lead back to $v=-1$ above the center. This contradicts meromorphy there, since the logarithm remains under finite ramification. For the same reason the selected branch cannot attain $-1$. It is single-valued and extends holomorphically across the discrete exceptional set by $v^2=1-16\phi$. Thus $u=(1+v)/2$ is holomorphic and nonvanishing.

Take any integer $a\ge1$ and $b=u^{1/a}$, $b(0)=1$. Then
$$
       \phi=b^a(1-b^a)/4,\qquad b'(0)=-4\phi'(0)/a .
$$
The local Taylor determinant of $\phi^j b^l$ for $0\le j<N$, $0\le l<2a$, on orders $0,\ldots,2aN-1$ is explicit. As polynomials in $b$ the columns have consecutive degrees $2aj+l$ and leading coefficients $(-1/4)^j$. The substitution from $b-1$ multiplies by $b'(0)^{\binom{2aN}{2}}$. The log absolute value is therefore
$$
           \{2a^2(L_\lambda+\log(4/a))-a\log4\}N^2+O_a(N).
$$
The infinite-place Jensen argument in (15) bounds it above by $aI_\lambda N^2+o(N^2)$ in the limsup. It uses only holomorphy of these local factors and fixed multiplier blocks, so it applies without any global coefficient hypothesis. Hence $mL_\lambda-I_\lambda\le V_m$ for every even $m$. Averaging gives the odd cases. Using the actual polynomial determinant here is important because the arithmetic savings are comparable to the gap in a tower bound that keeps only the radii.

## Finite places

We give the local details to cover nonlinear disk maps. At each finite place $\|\phi\|_1\ge|\phi'(0)|$. We will show that $L_\lambda\le0$ except at a possible match, where $L_\lambda\le\log256$.

First suppose $\|\phi\|_\rho=R$ on a smaller closed disk with $\rho$ in the value group. Let $\mathcal M_R$ be the fraction field of convergent series on the closed radius-$R$ disk in $z$. If $Y_{X_0}\circ\phi$ is meromorphic on the open unit disk, the formal germ $Y_{X_0}$ is algebraic over $\mathcal M_R$. Indeed we use meromorphic on smaller closed disks in the sense of quotients of convergent series. Scale both disks to radius one. The map $f$ then has Gauss norm one with last unit coefficient of index $n\ge1$. The convergent series ring in the source variable $x$ is finite over the target ring via $s=f(x)$. To check this, divide by $f(x)-s$ over the convergent series ring in $s$. Division by the degree-$n$ truncation, normalized to be monic, does not increase norms for polynomials and extends to convergent series. Iteratively divide the residual error from the tail, which has norm strictly below one. Thus $1,x,\ldots,x^{n-1}$ suffice after substitution, which is injective by positive order. Passage to fractions and injectivity on formal Laurent series prove the assertion. The same division over the coefficient field applied to $x^n$ shows any nonzero analytic denominator is a polynomial times a unit. The quotient differs from one by an element of norm below one after normalization. Thus poles can be cleared as used in (15).

If a series analytic on the open disk of radius $R_0<R$ has unbounded Gauss norms toward $R_0$, it cannot be algebraic over $\mathcal M_R$. Clear the denominators of a putative equation. All coefficients have bounded norms toward $R_0$ with the leading norm bounded away from zero. Multiplicativity of Gauss norms, by reduction after rescaling, would make the term of highest degree strictly dominate.

At an odd prime the radius to use is $R_0=1$. Equation (4) gives convergence inside. For all sufficiently large $s$,
$$
 p^{2s}[z^{p^s}]Y_{X_0}\equiv-[z^{p^s-1}]E/v\ne0\pmod{\mathfrak p}.
$$
Here $\mathfrak p$ denotes the maximal ideal of the valuation ring. As for (5), both integrations must pay the maximum power and the fixed initial term disappears. In the convolution of $E$ with $1/v=\sum 4^j\binom{2j}j z^j$, a unit central binomial coefficient requires every base-$p$ digit of $j$ to be at most $(p-1)/2$, by the factorial valuation formula. The two indices can therefore add to $p^s-1$ only when both equal $(p^s-1)/2$. That contribution is a unit. This proves unboundedness.

At a dyadic place use the local image of $X_0$. Equation (12), with its homogeneous summand omitted, gives
$$
 Y_{X_0}=(X_0-\rho_*)vE+D_*,\qquad
 D_*=-\tfrac14(1-16z)\sum_{j\ge0} e_j(1-16z)^j .                     \tag{17}
$$
Indeed the second term solves (1) and has initial value $\rho_*$. If $s_2(j)$ denotes binary digit sum, $\nu_2(e_j)=4j-2s_2(j)$ by the factorial valuation. Thus $D_*$ converges on $|z|_2<256$ and has unbounded Gauss norms toward that radius. In the variable $16z$, reflection and translation by one preserve Gauss norms at radii above one, and $16^j|e_j|_2=4^{s_2(j)}$. This proves the claimed bound at a match.

Without a match, if a source radius gave $R>1$, shrink it to $1<R<4$ by continuity and density of the value group. The square root $v$ and its reciprocal are analytic there. By (17), $E$ would be algebraic over $\mathcal M_R$. Every conjugate $Z$ solves the same homogeneous equation by uniqueness of extension of differentiation. In a finite extension of the formal Laurent series field at zero,
$$
               (Z/E)'=\frac{c}{z(1-16z)E^2}
$$
by the Wronskian equation, with $c$ constant. Constants in such an extension are in the algebraically closed coefficient field, since differentiation of a minimal polynomial of a constant forces all its coefficients to be constant. Taking the trace of the displayed derivative to the Laurent field shows $c=0$, as a Laurent derivative has zero residue. Therefore $Z$ is a constant multiple of $E$, and taking the norm gives $E^l\in\mathcal M_R$ for some positive $l$.

This power has no poles on the disk. At any candidate away from zero the equation for $E$ is ordinary since $|1/16|_2=16$. The logarithmic derivative $(E^l)'/(l E^l)$ would have negative rational residue $b$ there. The double pole in its Riccati equation has coefficient $b(b-1)\ne0$, impossible. There is no pole at zero by its series. Cancelling all polynomial factors of the denominator thus gives a series analytic on the closed disk. Yet
$$
                 \nu_2([z^{2^j}]E^l)=2+\nu_2(l).
$$
The linear term in $E-1$ has this valuation and the $i$th power terms with $i\ge2$ have valuation at least $2i+\nu_2(l)-\nu_2(i)$, strictly larger. This contradiction completes the finite-place bounds.

## Comparing all cutoffs

At most one dyadic embedding can send $X_0$ to $\rho_*$ since $X_0$ generates $K$. Its image is in $\mathbb Q_2$, hence its weight is $1/D\le1/2$. Each finite place contributes at most $(m-1)L_\lambda$ before weighting. Adding the infinite-place estimates proves the first inequality of (16).

The [replay](replay.py) checks the strict second comparison for $k=1,2,3$ using rational bounds on logarithms. For $k\ge4$, summation by parts gives
$$
 B_k=\sum_{r=1}^k(r+1)^3 H_r
      =m^2 H_k-\tfrac14\sum_{\ell=1}^k\ell(\ell+1)^2
      >m^2(H_k-1/4),\qquad
 T_k\le m(H_{k+2}-3/2).
$$
For the last bound interchange the sums in $\sum_{\ell=1}^k\ell H_{k-\ell+1}$. Also $U_m/m\le\log(2m+2)$ by the definition of $V_m$. Now $H_k-\log(k+1)$ increases and already exceeds $0.445$ at $k=3$. Moreover
$$
 \log\frac{2m+2}{(k+1)^2}\le\log(1.28)<0.25,\qquad
 \frac{2(H_{k+2}-3/2)}{m}\le\frac{19}{150}.
$$
The latter quotient decreases from $k=4$ by subtraction at successive indices. Hence the new cost divided by $m$ exceeds $U_m/m$ by at least $0.89-0.5-0.25-19/150>0$. This concludes the comparison.
