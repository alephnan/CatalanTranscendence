# A larger disk for the G239 determinant

## 1. Rate check

**Conditional theorem.** Under the inputs of §2 and [the curve certificate, §1](certificate.md), for $G=L(2,\chi_{-4})$, every integer $a$ and all sufficiently large positive integers $b$,
$$
 |G-a/b|> b^{-238.45}.
$$
Here $\chi_{-4}$ is the primitive odd character modulo four. This targets M1. The inputs are unreviewed here. The conclusion gives no exclusion of quadratic or higher algebraic degree.

**Threshold.** Let $4\mid N$, $d=211/4$, $m=dN$. Write the G239 pencil of [Litsey, §§2–3][paper] as
$$
 \Delta_N(X)=\det(A_N^0+XL_N)\in\mathbb Q[X],\quad
 Q_N=m!\,\mathcal D_N\Delta_N,\qquad
 P_N=\pm Q_N/\gcd_{0\le i\le m}|[X^i]Q_N|.
$$
The degree is at most $m$. The positive multiplier $\mathcal D_N$ clears the values at integers. Taking finite differences in the basis $\binom Xi$ shows $Q_N\in\mathbb Z[X]$. When nonzero take $P_N$ primitive with positive leading coefficient. The factorial costs $O(N\log N)$ in the logarithm, and removing content can only help the upper bound. We assume no additional common divisibility.

Set $D=6519.75127$, $\Lambda=6461.151039$, $\rho=265.483$, $\eta=D-\Lambda=58.600231$. All logarithms are natural. With the same clearing exponent $\Lambda$ and the same nonvanishing window, suppose we enlarge the radius from $\exp(-\rho N)$ to $\exp(-(\rho-\delta)N)$ at cost $\exp((F+o(1))N^2)$ relative to $\exp(-DN^2)$. Proposition 2.1 of [G239][paper] then needs
$$
 \mu>\frac{d(\rho-\delta)}{\eta-F},\qquad F<\eta.
 \tag{1}
$$
At $\delta=1.1$, to beat the paper's **Remark 1.2** ($238.5225$ with stride 32) we need $F<0.1311002\ldots$ and to obtain $238.45$ we need $F<0.1133228\ldots$. A bound using only degree on a larger disk can cost $d\delta=58.025$. The change here is to estimate each minor in the perturbation expansion using **both** its alternating sets of variables. This gives $F\le0.113$. In particular,
$$
 \rho'=264.383,\qquad \eta'=58.487231,\qquad
 d\rho'/\eta'=238.44868378\ldots.
$$

**Controls and samples.** [Litsey v7, Proposition 2.2 and §8](https://hexagonmath.org/pdf/2610.00187v7#page=53) with $d=53$, $\eta_0=54.68745$, $\rho=278.376313578$, $\omega=3/5$ and $\delta_0=2.9\cdot10^{-7}$ gives $d\rho/(\eta_0-4d\delta_0)=269.78696586\ldots$ before rounding to $270$. [The replay](replay.py) checks its strict inequalities at $269.787$ and $270$. For G239, (1) with $\delta=F=0$ gives $238.97906222\ldots$, consistent with Theorem 1.1. These controls use the source bounds, without rerunning the derivations of the bounds.

The third column evaluates the finite product in §5 at $k=l=0.108N$, near the maximizer for the fine bound. The fourth gives the extra cost of coefficient clearing. Both are logarithms divided by $N^2$ for display. They omit the unknown lower-order terms of the source analysis. The proof uses a uniform bound for **all** minor sizes.

| $N$ | $k$ | Product | Factorial |
| ---: | ---: | ---: | ---: |
| 4,000 | 432 | 0.11303734 | 0.14848659 |
| 16,000 | 1,728 | 0.11275716 | 0.04169201 |
| 64,000 | 6,912 | 0.11267315 | 0.01156561 |

## 2. Source inputs and normalization

**Source statement checked, used as hypotheses.** Every reference to G239 below is to Sean Litsey's [preprint][paper] and source at commit `e0600b0eb920c02237c14515057b77f2638423e8`. The underlying estimates and the bridge from the formal declarations to this notation are unreviewed here. The conclusion uses intermediate estimates inside the proof of Theorem 7.4. The final disk estimate in Theorem 8.2 alone would be insufficient.

**Arithmetic.** Use $N=4j$ and $(n,b_*,q,g,h)=(232,35,12,21,15)j$. Thus the matrix size is $n=58N$, and $C=n+b_*+q+g=75N$. We use §§2–3, Theorem 3.2 for the degree and clearing above with $\log\mathcal D_N\le(\Lambda+o(1))N^2$. Assume Theorem 4.4. For each fixed $0<u_1<u_2$ and $\mu>0$, for all large $b$ and any integer $a$ with $|G-a/b|\le b^{-\mu}$, some $N$ divisible by four in $[u_1\log b,u_2\log b]$ satisfies $\Delta_N(a/b)\ne0$.

**Auxiliary matrix.** For the matrix $A=A_N(\alpha,\beta)$ of §5.1 use Proposition 5.1,
$$
 E_N(\alpha,\beta,\omega)=\det(A+\omega L_N),\qquad
 E_N(1,-5,\omega)=\Delta_N(G+\omega),
$$
with degree at most $n$ separately in $\alpha,\beta,\omega$. For $\det A\ne0$ put
$$
 K(\xi,\zeta)=\sum_{0\le k,r<n}\xi^k(A^{-1})_{kr}T_{r-g}(\zeta),
 \qquad s(z)=\frac{(1-z)^{h+q}z^{-(C-b_*+h)}}{\sqrt{1-z^2}}.
$$
Here $T_{-r}=T_r$ is Chebyshev of the first kind and the square root equals $1$ at zero with outward real cuts from $\pm1$. In particular $K$ is a polynomial in both arguments, of degree at most $n-1$ in the first.

Take $\Gamma$ to be [the cubic of §8][paper] followed by its reflection in reverse, writing $t$ for the original parameter minus $1/2$,
$$
 z(t)=w+D_1t+D_2t^2+D_3t^3,\qquad
 D_1=-1.6-1.1i,\quad D_2=-4w-0.9,\quad D_3=0.6+4.4i .
 \tag{2}
$$
Here $w$ is the nonreal node with positive imaginary part. For $-1/2\le t\le1/2$ the path goes from $1/2$ to $-19/20$ through the upper half-plane by the factorization of its imaginary part in §8. The displacement formula [`displacement_contour`][disp] gives
$$
 (L_N)_{rk}=\lambda_N\int_\Gamma T_{r-g}(z) z^k s(z)\,dz,\qquad
 \lambda_N=4(-1)^h/(2\pi i).
 \tag{3}
$$
The cubic is Lipschitz on this interval. Extend it constantly at both ends for the global Lipschitz hypothesis.

**Potentials.** Use the specific curve in the proof of Theorem 8.1, with Definitions 7.1–7.2 and the [additional local data](certificate.md) from its construction. In the upper half-plane let $z_2=z+\sqrt{z-1}\sqrt{z+1}$ with principal roots, $\gamma=21/232$, and define
$$
 r=-58\Re g_4,\qquad
 c_1=58(\Re g_1-\gamma\log|z_2|),\qquad
 c_2=58(\Re g_2+\gamma\log|z_2|),\quad c=\max(c_1,c_2).
$$
Extend these continuous rates by reflection. For $z\ne0,1$ set
$$
 H_i=r+c_i+\tfrac{27}4\log|1-z|-70\log|z|,\qquad H=\max(H_1,H_2).
$$
Thus on $\Gamma$, $e^{N(r+c)}|s|=e^{NH}/|\sqrt{1-z^2}|$ with the last denominator bounded away from zero. By (C5) the logarithmic derivatives cancel,
$$
 dH_i=58\Re((y_i-y_4)\,dz)\quad(\Im z>0).
 \tag{4}
$$
Each $c_i$ is harmonic there. The function $r$ is harmonic on $\mathbb C\setminus[0,1]$. Indeed, on each open real interval outside the slit, (C1) gives $y_4$ real, so $g_4'$ is real there by (C5) and the real part extends harmonically by reflection. The finitely many exceptional points outside the slit are removable by continuity. At infinity $r(z)=58\log|z|+O(1)$.

**Common arc.** For each fixed $\sigma>0$ we use one closed arc $\mathcal A$ of positive length on $|\alpha|=1$ with the following properties, uniformly for $\alpha\in\mathcal A$, $|\beta|\le e^{-\sigma N}$. For all sufficiently large $j$,
$$
 \det A\ne0,\qquad \log|\det A|\le(-D+o(1))N^2 .
 \tag{5}
$$
On any fixed compact subset disjoint from the finitely many marked real points of the curve, for nonreal $\xi,\zeta$ in the set,
$$
 |(\zeta-\xi)K(\xi,\zeta)|\le C_0 e^{N(r(\xi)+c(\zeta))}.
 \tag{6}
$$
The constant and the starting index may depend on the compact set and $\sigma$.

For precision about simultaneous use, in [`curve_estimates`][construct] take the integer design, size $j$ and decay parameter $4\sigma$. Use the **same** local chart bounds `hX` for `steps_of_local_bounds` and [`numerator_bound`][num] with [the rates][rates] divided by four. The latter gives (6). The former supplies Theorem 7.4(a) on that arc. To see (5), multiply the steps from a fixed sufficiently large level $j_0$ through $j-1$ with the same $\alpha,\beta$. The disk for $\beta$ only increases at earlier levels. The initial determinant is a polynomial bounded on the closed unit bidisk. Summing the linear exponents gives at most $(-\Upsilon+o(1))j^2$, as in the first paragraph of the proof of Theorem 6.1. Theorem 8.1 gives $\Upsilon\ge16D$.

In fact on **any** fixed compact set,
$$
 |K(\xi,\zeta)|\le e^{N(r(\xi)+c(\zeta)+\varepsilon_N)},\qquad \varepsilon_N\to0.
 \tag{7}
$$
Enlarge the set to a closed ball with room to spare, remove small open disks about marked points, and use continuity to include the real points by limits in (6). Fill each hole in each variable by the maximum principle for the numerator polynomial. The rate loss can be made arbitrarily small by continuity of $r,c$ as the disks shrink. To remove $\zeta-\xi$, divide directly for $|\zeta-\xi|\ge s_0>0$, and inside that circle apply the maximum principle to $K$ in $\zeta$ on the circle of radius $s_0$ about $\xi$. The rate loss from the oscillation of $c$ tends to zero with $s_0$. Choose these radii before taking $N$ large. This proves (7) with a single error for the given compact set.

## 3. The alternating variables

For $0\le p\le n$ set
$$
 B_p(\boldsymbol \xi,\boldsymbol\zeta)=
 \det[K(\xi_i,\zeta_j)]_{i,j=1}^p,\qquad B_0=1 .
$$
By (3),
$$
 \frac{E_N(\alpha,\beta,\omega)}{\det A}
 =\sum_{p=0}^n\frac{(\lambda_N\omega)^p}{p!}
 \int_{\Gamma^p} B_p(\mathbf z,\mathbf z)\prod_{j=1}^p s(z_j)\,dz_j .
 \tag{8}
$$
Indeed $A^{-1}L_N$ integrates the outer product $a(z)b(z)^t$ against $\lambda_N s(z)\,dz$, with $a(z)=A^{-1}(T_{r-g}(z))_r$ and $b(z)=(z^k)_k$. Thus $b(\xi)^ta(\zeta)=K(\xi,\zeta)$. Expand each principal $p$-minor by multilinearity and average over the $p!$ permutations of the integration variables. This gives the product of the two corresponding minors of the matrices with columns $a(z_i)$ and $b(z_i)$, divided by $p!$. Summation over the principal index sets gives (8) by Cauchy–Binet. All sums and integrals here are finite.

Put $I=[-0.18,0.18]$ and $U=\{z:|z-o|<2\}$, $o=w+1.4i$. The [curve certificate](certificate.md) proves the following bounds with the source data of §2 and the certificate's §1.
* On $U$ and its boundary, $c_1>c_2$. Thus $c$ is harmonic on $U$, and by reflection on $U^-=\{\bar z:z\in U\}$.
* With $M=H_1(w)<\rho$, the portion of (2) outside $I$ has $H\le M-1.1$. On $I$, $z(t)\in U$ and $H(z(t))\le M-53v(t)^2$ for $v(t)=t+t^2/3$. The reflected bounds hold as well.

Separate each integration variable into three possible portions, the two copies of $I$ and the remainder. Suppose $k$ lie in the upper copy and $l$ in the lower copy. Order these indices first, upper then lower, and put $h_*=k+l$. Let $\phi$ be the inverse with modulus less than one in
$$
 z=\tfrac12+\tfrac14(x+x^{-1}),\quad x=\phi(z).
$$
It maps the slit sphere $\Omega=\widehat{\mathbb C}\setminus[0,1]$ to the unit disk, with $\phi(\infty)=0$ and modulus approaching $1$ at the slit. Indeed the two roots have product one and meet the unit circle precisely over the slit. Define
$$
 q(u,v)=\left|\frac{u-v}{1-u\bar v}\right|,\qquad
 q_r(z,z')=q(\phi(z),\phi(z')),\qquad
 q_c(z,z')=q((z-o)/2,(z'-o)/2)
$$
for $z,z'\in U$ in the last expression. Use $\bar o$ for the lower disk.

**Separate alternation bound.** For the indicated variables,
$$
\begin{aligned}
 |B_p(\mathbf z,\mathbf z)|\le{}&
 p!\exp\left(N\sum_{i=1}^p(r(z_i)+c(z_i))+Np\varepsilon_N\right)\\
 &{}\times\prod_{1\le j<i\le h_*}q_r(z_i,z_j)
 \prod_{\substack{1\le j<i\le h_*\\\text{same copy}}}q_c(z_i,z_j).
\end{aligned}
\tag{9}
$$

Start with $\boldsymbol\xi,\boldsymbol\zeta$ **independent**, each coordinate allowed anywhere on the compact union of $\Gamma$, $[0,1]$ and both closed disks. Expanding the determinant using (7) gives the first line of (9) with $r(\xi_i)+c(\zeta_i)$ as summand. We next restrict one variable at a time, leaving the unprocessed ones on this compact set.

For $i=1,\ldots,h_*$ in order, fix all variables except $\xi_i$. Previously processed row variables $\xi_j$, $j<i$, are already restricted to their designated critical arcs. The factors obtained at earlier steps depend only on those earlier variables. Alternation gives a zero at every $\xi_j$. For distinct earlier points, divide the polynomial in $\xi_i$ by the product over $j<i$ of the analytic factors
$$
 \frac{\phi(\xi_i)-\phi(\xi_j)}
      {1-\phi(\xi_i)\overline{\phi(\xi_j)}}.
$$
The apparent poles at $\xi_j$ are removable. The logarithm of the quotient's modulus minus $Nr(\xi_i)$ is subharmonic on $\Omega$, including at infinity by removable extension. In fact the degree is at most $n-1$, every earlier $\phi(\xi_j)$ is nonzero, and $Nr(\xi_i)=n\log|\xi_i|+O_N(1)$ there. On approach to $[0,1]$ each factor has modulus tending to one. The bound before this step holds at every boundary point, and all terms other than $r(\xi_i)$ on its right are independent of $\xi_i$. The maximum principle therefore supplies the additional factors $q_r(\xi_i,\xi_j)$ when restricting $\xi_i$ to its arc. This argument needs no kernel estimate at infinity.

Next process $\zeta_i$, $i=1,\ldots,h_*$, preserving every row factor since these do not depend on any $\zeta_i$. Use the disk of the designated copy and the same argument with $c$ and the linear map to the unit disk. Only earlier column points in that disk are used. Its entire boundary is in the compact set. Repeated row points or repeated column points give determinant zero directly. Setting the two lists equal proves (9). There is no additional constant per pair or loss involving minimum separation. The error $Np\varepsilon_N=o(N^2)$ is uniform because $p\le58N$ and the initial compact set is fixed.

## 4. Pair estimates

For $t\in I$ put
$$
 R(t)=\frac{1}{\sqrt{(|z(t)|+|z(t)-1|)^2-1}},
 \qquad V(t)=R(t)\sqrt{\frac{2}{4-|z(t)-o|^2}} .
$$
If $x=\phi(z(t))$ then $R(t)=2|x|/(1-|x|^2)$ by the inverse formula. For $x'=\phi(z(u))$ use
$$
 |x-x'|=\frac{4|z(t)-z(u)||xx'|}{|1-xx'|},\qquad
 |1-xx'|,\ |1-x\overline{x'}|\ \ge\sqrt{(1-|x|^2)(1-|x'|^2)}.
$$
Consequently $q_r(z(t),z(u))\le |z(t)-z(u)|R(t)R(u)$, also after reflection of either point. The analogous denominator inequality for the disk map gives
$$
 (q_r q_c)(z(t),z(u))\le |z(t)-z(u)|^2 V(t)V(u).
$$
The [pair certificate](certificate.md) thus yields, with $S=v(t)^2+v(u)^2$,
$$
\begin{aligned}
 (q_r q_c)(z(t),z(u)) &\le |v(t)-v(u)|^2\min(1.1,0.395e^{21S}),\\
 q_r(z(t),\overline{z(u)}) &\le \min(0.30,0.215e^{12S}).
\end{aligned}
\tag{10}
$$

## 5. A uniform minor cost

Take $|\omega|\le e^{-\rho'N}$ and set $x=k/N$, $y=l/N$. Outside the two copies of $I$ the weight $|\omega|e^{NH}$ is at most one. In each copy it is at most $\exp(N(\delta-53v^2))$. Use the first constants in (10) for a coarse bound with $(a,A_*,c_*)=(53,1.1,0.30)$. When both $x,y\le1/5$, use the second bounds with $(a,A_*,c_*)=(46,0.395,0.215)$. Indeed, per upper point the extra exponent is $(21(k-1)+12l)v^2\le6.6Nv^2$, and analogously for a lower point.

The derivative $v'\ge0.88$ on $I$. After taking absolute values, change variables to $v$ and extend the resulting positive Gaussian integrals to the real line. The Jacobians, contour lengths, factors $|\lambda_N|$, the square root in the density, and the at most $(n+1)3^n$ choices in (8) cost $\exp(O(N+\log N))$ in total as a multiplier on the largest bound. The $p!$ in (9) cancels. Up to $\exp(o(N^2))$ we obtain the maximum of
$$
 e^{\delta N(k+l)} A_*^{\binom k2+\binom l2} c_*^{kl} J_k J_l,\qquad
 J_k=\int_{\mathbb R^k}e^{-aN\sum v_i^2}
       \prod_{j<i}(v_i-v_j)^2\,d\mathbf v .
 \tag{11}
$$
Here $J_0=1$ and
$$
 J_k=\pi^{k/2}(aN)^{-k^2/2}2^{-k(k-1)/2}\prod_{j=1}^k j!.
$$
To verify it, scale by $\sqrt{aN}$ and replace the monomials in the Vandermonde determinant by monic polynomials $(-2)^{-j}e^{s^2}(d/ds)^j e^{-s^2}$. By $j$ integrations by parts the latter are orthogonal to lower powers with squared norms $\sqrt{\pi}\, j!/2^j$. Expanding the squared determinant gives $k!$ times the product of these norms for $0\le j<k$.

Since $\sum_{j\le k}\log j!=\tfrac12 k^2\log k-\tfrac34 k^2+O(k\log(k+1))$ by integral comparison, the logarithm of (11) divided by $N^2$ is
$$
 F(x,y)=\delta(x+y)+f(x)+f(y)+xy\log c_*,
 \qquad f(x)=x^2\left(\tfrac12\log\frac{A_* x}{2a}-\tfrac34\right)
 \tag{12}
$$
up to $O(\log(N+1)/N)$ uniformly, including $f(0)=0$.

For the coarse constants, $f''(x)=\log(A_*x/(2a))<0$ on $(0,58]$. Also $\partial_xF(1/5,0)<0$. Thus if either coordinate is at least $1/5$, the maximum is bounded by that on $x=1/5,\ 0\le y\le1/5$ using symmetry and decreasing each excessive coordinate. The tangent line at $y=0.11$ gives $F\le0.111248$. On the remaining square use the fine constants. Both diagonal Hessian entries in the interior are less than $\log c_*<0$, with off-diagonal entry $\log c_*$. Concavity and the tangent plane at $(0.10767,0.10767)$ give $F\le0.112642$. The tangents also bound the edges by continuity. [The replay](replay.py) checks both upper bounds by rational log intervals, using the odd series for $2\operatorname{atanh}$ with geometric tail after scaling by powers of two.

## 6. Return to the original weights

Combining (5), (8) and (11)–(12) gives
$$
 |E_N(\alpha,\beta,\omega)|\le e^{(-D+0.113+o(1))N^2}
$$
uniformly on the arc and $\beta$-disk of §2, for $|\omega|\le e^{-\rho'N}$. For the degree-$\le n$ polynomial in $\beta$, the maximum modulus principle applied to its reciprocal polynomial on the rescaled unit disk allows evaluation at $-5$ at cost $(5e^{\sigma N})^n$. Interpolate in $\alpha$ at $n+1$ equally spaced angles of a subarc of length $0<L\le\pi$. Their chord distances are at least $2L|i-j|/(\pi n)$. The Lagrange estimate at $1$ thus costs at most $(\pi n/L)^n2^n/n!=\exp(O_\sigma(N))$. Taking a limsup for fixed $\sigma$ and then sending $\sigma\downarrow0$ removes the $58\sigma N^2$ cost. In particular,
$$
 \limsup_{4\mid N,\ N\to\infty}\frac1{N^2}
 \log\sup_{|\omega|\le e^{-264.383N}}
       |\Delta_N(G+\omega)|\le -6519.75127+0.113.
 \tag{13}
$$
Zeros on this larger disk are permitted throughout.

Finally $d/\eta'<0.901907<0.901910<238.45/\rho'$. If $|G-a/b|\le b^{-238.45}$ for sufficiently large $b$, the window of §2 with these two middle constants supplies a nonzero evaluation $P_N(a/b)$ inside (13). The nonzero integer $b^{dN}P_N(a/b)$ has log absolute value at most
$$
 dN\log b+(-\eta'+o(1))N^2
 \le (d/0.901907-\eta'+o(1))N^2<0.
$$
This is impossible. More generally, choosing any two interior constants in (1) gives the upper bound $d\rho'/\eta'$ on the irrationality exponent under the same hypotheses.

[paper]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
[disp]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Decay/Machine/RH/Beta/Problem/Disc/Displacement.lean
[construct]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Decay/Machine/RH/Solves/Construction.lean
[num]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Decay/Machine/RH/Solves/Kernel/Numerator.lean
[rates]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Decay/Machine/RH/Solves/Kernel/Rates.lean
