# Bounding a determinant of local Taylor conditions by Dirichlet energy

## 1. The inequality

Here $N$ is the layer count. The parameter $h$ here is the common degree increment, unrelated to the endpoint parameters in the two applications. We use the four-mark formulation of [#184][four] and [#185][paired], extending the volume argument of [#144][earlier] and [#182][previous]. The scalar trace now contributes to the bound. We include the argument with the uniform estimates for a holomorphic change of frame. There is no zero distribution hypothesis.

Use the sphere with affine coordinate $t$, coordinate $w=1/t$ at infinity and marked points $0,1,-1,\infty$. Fix integers $r,h>0$, nonnegative integers $v_{ai}$ for $1\le i\le r$, with $\sum_{a,i}v_{ai}=rh$, and fixed local holomorphic invertible matrices $C_a$. Take $N\to\infty$ through the positive integers. In addition to the four marked points allow distinct ordinary points $b$ in disjoint compact sets away from the marks. At each such point prescribe $j_b$ independent fixed linear functionals on $\mathbb C^r$, with $\sum j_b=r e$, an integer $e\ge0$ fixed. The case $e=0$ is included.

For vector polynomials $f$ with $r$ entries of degrees $<hN+e$ take the following square map.

* At $a=0,1,-1$ take the first $Nv_{ai}$ Taylor coefficients of $(C_a f)_i$ in $t-a$ for each $i$.
* At $\infty$ do the same in $w$, using $C_\infty(w) w^{hN+e-1} f(1/w)$.
* At $b$ take the prescribed values on $f(b)$.

Write $\tau_N$ for its determinant in monomial and coefficient bases, in any fixed orders. Use the convention $\log 0=-\infty$.
Put
$$
 d_{ai}=v_{ai}-h{\bf1}_{a=\infty},\qquad D_a=\sum_i d_{ai}.
$$

Here are sufficient conditions on a trial system. The applications provide trial systems separately.

1. Off the marks use local holomorphic invertible frames of **component functionals** on $f$, each carrying $r$ smooth real weights $U_i$. On each chart the components have one fixed numbering with the weights in nondecreasing order. They give the same multiset on overlaps. At every strict gap the span of the functionals at the lower weights agrees in the two frames. In particular any change of components $F'=B F$ satisfies $B_{ij}=0$ where $U_i<U_j$ in sorted order. The trace is
$$
                       \sum_i U_i=D_0\log|t|+D_1\log|t-1|+D_{-1}\log|t+1|.             \tag{E1}
$$
2. Near a mark the frame is $C_a$, up to permutations of its rows. There $U_i=d_{ai}\log|\xi|+c_{ai}(\xi)$ in the corresponding local coordinate $\xi$. The $c_{ai}$ are smooth at zero. Away from the marks the frames and weights use a finite cover with room to shrink the charts. They cover compact sets including any ordinary points. Where a gap $g$ can vanish, on compact sets away from the marks we ask
$$
                 |\nabla g|+|\nabla^2g|\le C_\epsilon g^{1-\epsilon}
                 \qquad (0<\epsilon<1).                             \tag{E2}
$$
Near the zero sets in the applications we use finite positive sums and products of translates and dilates of $\exp(-1/(1-|x|^2))$ on the unit disk, extended by zero outside. These satisfy (E2), since the two differentiations cost at most a polynomial in $(1-|x|^2)^{-1}$, absorbed by the $\epsilon$ fraction of the exponential. Flatness at the boundary alone would give no such estimate at an interior zero. Close to each mark we use just its one frame.

**Energy lemma (proved here).** Under these hypotheses, uniformly in the ordinary points,
$$
 \limsup_{N\to\infty} \frac{\log|\tau_N|}{N^2}
 \ \le\ \frac12\left(\sum_{a,i} d_{ai}c_{ai}(0)
             -\int\sum_i U_i\,\frac{\Delta U_i}{2\pi}\,dx\,dy\right). \tag{E3}
$$
Here $\Delta=\partial_x^2+\partial_y^2$ is the ordinary Laplacian away from the marks, without point masses. All densities are interpreted in a local conformal coordinate $x+iy$. Equivalently the right side is
$$
 \sum_{a,i}d_{ai}c_{ai}(0)
 +\lim_{\epsilon\downarrow0}\left(
  \frac1{4\pi}\int_{|\xi_a|>\epsilon\ \forall a}\sum_i|\nabla U_i|^2\,dx\,dy
        +\frac12\sum_{a,i}d_{ai}^2\log\epsilon\right).                \tag{E4}
$$
This follows by integration by parts, using the inward radial normal on each small deleted circle. One can also use different radii at the different marks. The scalar trace part of the weights, $\sum U_i/r$ in every entry, contributes
$$
                       D_1D_{-1}(\log 2)/r
$$
in (E3). Indeed it is orthogonal to the centered weights in both terms, the trace is harmonic off the marks, and its regular parts at $0,1,-1,\infty$ are $0,D_{-1}\log 2,D_1\log 2,0$ respectively.

We prove the lemma by increasing the degree of the test polynomials. We first relate the determinant to a volume in this larger space. We then estimate the change in volume as we impose the local conditions one layer at a time.

## 2. Volume conventions and a lower bound

For the rest of the proof put $K=\lceil N^{4/3}\rceil$, increasing it by a bounded amount if needed for small $N$. Use the ambient vector polynomials of degrees $<K$ and take $K>hN+e$. The infinity chart now always uses $w^{K-1}f(1/w)$. Write $V_m$ for the kernel with the four sets of conditions of sizes $mv_{ai}$ and without ordinary points, $0\le m\le N$. Let $V_N'$ include the ordinary conditions. All conditions are independent for large $N$. Indeed we may specify all the components through the maximum requested jet length at each mark by polynomial interpolation. For the infinity conditions first specify the leading coefficients, then interpolate the remaining data with lower degrees. Only $O(N)$ degrees are needed. The same proof allows one extra layer.

In any of these kernels take the natural exterior vector $W$ specified up to sign by the following rule. Wedging it with any lifts of the standard vectors in the space of conditions gives the monomial exterior vector. Use $W_m,W_N'$ for the resulting vectors. For nested sets of independent conditions the rule is transitive. With an inner product on the larger kernel, adding conditions multiplies the norm of its natural vector by the product of singular values of the added map restricted to that kernel. This follows from an orthonormal basis adapted to the smaller kernel. In particular the factor is at most the product of the dual norms of the new rows.

Use the probability measure and the scalar function
$$
             d\nu=\frac{dx\,dy}{\pi(1+|t|^2)^2},\qquad
             \psi=\tfrac12\log(1+|t|^2).
$$
The reference norm integrates $|f|^2 e^{-2(K-1)\psi}$ against $\nu$. It is invariant in form under passage to the infinity chart. In scalar degree $<k$ the monomial squared norms are $j!(k-1-j)!/k!$ by a beta integral. Denote by $B_k$ the norm of the full monomial exterior vector in rank $r$, with $k$ in place of $K$. Thus
$$
                       \log B_k=-r k^2/4+O(k\log(k+1)),              \tag{E5}
$$
by summation or the integral comparison for $\sum\log(j!)$.

We use a varying Hermitian metric on the component vectors. Write $U_i'=U_i-h\psi$ in the affine plane. Near infinity $\psi=-\log|w|+\frac12\log(1+|w|^2)$, so in every marked chart
$$
 U_i'= v_{ai}\log|\xi|+c'_{ai}(\xi),\qquad
 c'_{ai}(0)=c_{ai}(0)-h\psi_a,\qquad
 (\psi_0,\psi_1,\psi_{-1},\psi_\infty)=(0,\tfrac12\log2,\tfrac12\log2,0).                  \tag{E6}
$$
On the complement of the marks form $H_s$, $s\ge0$, by summing the metrics $\sum_i|F_i|^2e^{-2sU_i'}$ on local frame components $F$ with a fixed smooth partition of unity. Use just the prescribed chart near each mark. The norms on $V_m$ are integrals with this metric at $s=m$ and the reference scalar factor $e^{-2(K-1)\psi}$. Singularities disappear in the frame of regular components $\xi^{-m v_{ai}}F_i$. At $m=0$ the logarithm of the norm of $W_0$ is $\log B_K+O(K)$.

In a frame on a compact set away from the marks write $D_s=\operatorname{diag}(e^{-sU_i'})$. The matrix of the metric is $D_s A_s D_s$ with $A_s$ and its inverse uniformly bounded. In fact each transition in these rescaled coordinates is $D_s B D_s^{-1}$. Its entries are bounded by the gap condition on $B$ and the same holds for the inverse. It follows that in the original component coordinates
$$
                  \tfrac12\log\det H_s=-s\sum_i U_i'+O(1).          \tag{E7}
$$
The same bound near the marks follows from the single chart. Constants in the proof are for the fixed trial system.

Write $k=K-hN-e$. We claim that for the norm at $s=N$,
$$
                   \log\|W_N'\|\ge\log|\tau_N|+\log B_k-O(K).       \tag{E8}
$$
We may assume $\tau_N\ne0$. In degree $<hN+e+1$ the same kernel with the new leading coefficient convention at infinity has dimension $r$. The $r$ extra coefficients, one in each component immediately after the infinity conditions, give an isomorphism to $\mathbb C^r$. Indeed if those coefficients are zero, invertibility of $C_\infty(0)$ first implies that the degree drops by one. After removing the common $w$ in the infinity chart the conditions become those for $\tau_N$. Thus the enlarged square map is injective. Form a polynomial matrix $P$ using the inverse images of the unit vectors as columns. Its determinant has precisely the form
$$
 \det P(t)=c\,t^{N D_0}(t-1)^{N D_1}(t+1)^{N D_{-1}}\prod_b(t-b)^{j_b},
       \qquad c=(\det C_\infty(0))^{-1}.                            \tag{E9}
$$
Indeed all indicated zeros are forced by the local frames and the ordinary row conditions. At infinity the degree is $r(hN+e)-N\sum_i v_{\infty i}$ with the displayed leading coefficient, which accounts for all zeros.

The columns of $t^jP$ for $0\le j<k$ form a basis in $V_N'$. They satisfy the required conditions and are independent by (E9). To check the volume factor exactly, increase the ambient degree by one at each step, according to the preceding convention. The new infinity equations, consisting of the old lengths and the first extra coefficient in each component, are triangular after taking the leading vector first. This vector enters by $C_\infty(0)$ and on its kernel one has the old equations. On the new kernel the extra coefficients send the latest $t^jP$ to the identity and kill the earlier columns. Starting with the zero-dimensional kernel, whose natural exterior vector has modulus $|\tau_N|$, this gives a factor $|\tau_N|\,|\det C_\infty(0)|^k$ relative to the exterior product of the stated basis.

For these columns the norm matrix is the compression to rank-$r$ polynomials of degree $<k$, with reference scalar weight $e^{-2(k-1)\psi}$, of multiplication by
$$
                         P^*H_NP\,e^{-2(K-k)\psi}.
$$
We use the following elementary inequality. For a positive definite matrix function $A$ almost everywhere and a finite-dimensional subspace of square-integrable vectors, the log determinant of its compression is at least the sum of integrals of $f^*(\log A)f$ over any orthonormal basis $f$ of the subspace. Use an eigenbasis of the compression and apply scalar Jensen to the spectral probability measure of $A$ against each basis vector. The sum is basis independent. The inequality also holds for relative metrics by using the square root of the reference metric on the vectors.

Here the pointwise sum of the outer products of the reference orthonormal basis, including its scalar weight, is $k I$ by the binomial theorem. Therefore the log norm of the exterior product is at least
$$
 \log B_k+k\int\left(\log|\det P|+\tfrac12\log\det H_N
                                          -r(K-k)\psi\right)d\nu .
$$
The $N$ terms in the integrand cancel by (E1), (E7), (E9) and $K-k=hN+e$. All remaining integrals are bounded, uniformly for the ordinary points. Logarithmic singularities are integrable. This proves (E8).

## 3. A pointwise volume estimate with its integrated error

Write $\mathcal L f=\Delta f/(2\pi\,d\nu/dx\,dy)$, so $\mathcal L\psi=1$ in the affine plane. We give details of the estimates used to vary the metric. This also avoids requiring an asymptotic theorem about metrics depending on $N$.

To compare successive $m$ fix the space $V_m$ and vary $s=m+\theta$ with $0\le\theta\le1$. For this comparison only, in a marked chart replace $\log|\xi|$ in the **increment** by $\ell_N(\xi)$, a smooth radial function equal to $\log|\xi|$ for $|\xi|\ge N^{-1/2}$. Use
$\ell_N=-\frac12\log N+\ell(\sqrt N\,\xi)$
where $\ell$ is smooth, constant on the disk of radius $1/2$, and agrees with $\log|\xi|$ for $|\xi|\ge1$. In regular components the new exponents in the metric $e^{-2W_i}$ are
$$
                 W_i=s c'_{ai}+\theta v_{ai}\ell_N.                \tag{E10}
$$
Elsewhere use $W_i=s U_i'$ and the matrix $A_s$ from §2. Away from the core the descriptions differ at most by the holomorphic change to regular components and the corresponding harmonic log term in the exponents. The derivative of the log **length** in a marked component is $-c'_{ai}-v_{ai}\ell_N$.

Let $\mathcal B$ be the pointwise sum of the outer products of an orthonormal basis of $V_m$ for the current norm, expressed in pointwise orthonormal coordinates including the scalar weight. Its trace integrates to
$rK-mrh$. A pointwise bound on the evaluation map in a given direction bounds the corresponding quadratic form of $\mathcal B$ by the squared dual norm. We will use, locally, an upper bound
$$
       \mathcal B\ \le\ \operatorname{diag}(K+\mathcal L W_i)
                            +O(N^{1-\delta})I                      \tag{E11}
$$
for some fixed $\delta>0$. In describing the coordinates below one may replace the second terms on a block by a common entry within $O(N^{1-\delta})$. Constants are uniform in $m,\theta$.

First take a chart with diagonal component metric. Recenter the sphere by a rotation taking the point to the origin in a new coordinate $z$. The reference factor becomes $(1+|z|^2)^{-(K-1)}$ up to the squared modulus of a holomorphic unit, by direct substitution in a spherical rotation. Use this unit in the local holomorphic functions. On $|z|\le R=K^{-1/2}\log N$ absorb the constant, linear and pure quadratic terms of $W_i$ into holomorphic multipliers. The remaining exponent in the squared norm is
$$
 -(\mathcal L W_i)(0)|z|^2+O(N^{3/2}R^3).
$$
Indeed $\mathcal L$ at zero is half the real Laplacian. The third derivative bound $O(N^{3/2})$ includes the cutoff in (E10). The reference scalar density contributes $e^{-K|z|^2}(1+O(R^2+K R^4))\,dx\,dy/\pi$ there. The $\mathcal L W_i$ are $O(N)$ including the core, so the combined Gaussian coefficients are positive for large $N$. Integrating the angular average of the squared modulus bounds the integral below by its constant term times the Gaussian integral. The latter equals $(K+\mathcal L W_i(0))^{-1}$ up to relative error smaller than any inverse power of $N$ by the choice of $R$. Since
$$
          K (N^{3/2}R^3+R^2+K R^4)=O(N^{5/6}\log^3 N),
$$
this gives (E11), for instance with $\delta=1/12$. More explicitly it gives a lower bound on the global squared norm of any section by the positive diagonal quadratic form on the value vector whose entries are the reciprocals of the right side of (E11). Taking the adjoint of evaluation gives the asserted matrix bound.

### Several component frames

Write $u_i=U_i'$ in one sorted frame on a smaller chart away from the marks. For a chart of the partition let $\chi_\alpha$ be its cutoff, $B^\alpha$ its change of components and $R^\alpha=D_s B^\alpha D_s^{-1}$. Then
$$
 A_s=\sum_\alpha\chi_\alpha (R^\alpha)^*R^\alpha,\qquad
 a I\le A_s\le b I
$$
for constants $0<a\le b$ independent of $s$. Indeed the entries of $R^\alpha$ and of its inverse are bounded by the corresponding unscaled bounds, by the flag condition in each direction. Use $\sum\chi_\alpha=1$ and compactness of the supports in the chart overlaps.

Put $g=|u_i-u_j|$. In sorted order this is a sum of successive nonnegative gaps, and $\sum_\ell g_\ell^{1-\epsilon}\le r^\epsilon g^{1-\epsilon}$, so (E2) holds for $g$. The entry of $R^\alpha$ is $B^\alpha_{ij}e^{-sg}$ everywhere. Where $u_i<u_j$ the forbidden entry vanishes on an open set. At a tie $g=0$, $\nabla g=0$ by (E2), and the derivative of $B^\alpha_{ij}$ is bounded. With $G$ an upper bound for the gaps, differentiation gives
$$
 \begin{aligned}
 |\partial_s R^\alpha_{ij}|&\le Cg e^{-sg}
             \le C(1+G)/(1+s),\\
 |\nabla R^\alpha_{ij}|&\le C+C_\epsilon s g^{1-\epsilon}e^{-sg}
     \le C+C_\epsilon s^\epsilon\sup_{t\ge0}t^{1-\epsilon}e^{-t}.
 \end{aligned}
$$
For the first bound use $(1+s)g e^{-sg}\le G+\sup_{t\ge0}te^{-t}$. These formulas include $s=0$ and $g=0$. In a nonzero summand $\overline{R^\alpha_{ki}}R^\alpha_{kj}$ one has $u_k\ge\max(u_i,u_j)$, hence $2u_k-u_i-u_j\ge |u_i-u_j|$. The product rule for the Gram sum now gives all three bounds.
$$
 \begin{aligned}
 \|\partial_s A_s\|&\le 2\sum_\alpha\chi_\alpha
      \|R^\alpha\|\|\partial_sR^\alpha\|\le C_s/(1+s),\\
 \|\nabla A_s\|&\le\sum_\alpha|\nabla\chi_\alpha|\|R^\alpha\|^2+
      2\sum_\alpha\chi_\alpha\|R^\alpha\|\|\nabla R^\alpha\|
          \le C_\epsilon(1+s)^\epsilon,\\
 |(A_s)_{ij}|&\le \sum_{\alpha,k}\chi_\alpha
        |B^\alpha_{ki}B^\alpha_{kj}|e^{-s|u_i-u_j|}
          \le C_A e^{-s|u_i-u_j|}.
 \end{aligned}                                                     \tag{E12}
$$
Here $C_s$ denotes a fixed bound for $(1+s)\|\partial_s A_s\|$.

**Lemma (multi-frame evaluation in (E11)).** Center the rotated coordinate $z$ at $p$ in a shrunk chart. For all large $N$ the disk $|z|\le R=K^{-1/2}\log N$ lies inside the original chart with the compact bounds above. At $p$ join consecutive indices when $s(u_{i+1}-u_i)\le10\log N$. Write $J$ for a resulting block, $j$ for its first index, $A_J=(A_s(p))_{JJ}$ and $A_\oplus=\bigoplus_J A_J$. Set $\lambda_J=s\mathcal L u_j(p)$. Let $\operatorname{Re} h_J$ be the linear and pure quadratic terms of $s u_j$ at $p$, with $h_J$ holomorphic and $h_J(0)=0$. For $i\in J$ put
$$
 \widehat D_{ii}(z)=\exp[-s u_i(p)-\operatorname{Re}h_J(z)
                                   -\lambda_J |z|^2/2],\qquad
 \widehat H(z)=\widehat D(z)A_\oplus\widehat D(z).
$$
In the original component frame the following quadratic-form inequality holds on the entire disk, for all large $N$.
$$
 (1-e_N)\widehat H(z)\ \le\ D_s(z) A_s(z) D_s(z)\
       \le (1+e_N)\widehat H(z),\qquad
 e_N=C\big[N^{-10}+N^{1/12}(R+R^2)+N R^3\big].                    \tag{E11a}
$$
In pointwise orthonormal coordinates $A_s(p)^{1/2}D_s(p)F(p)$, including the reference scalar length, the evaluation density therefore satisfies (E11) with $\delta=1/12$. The constant is uniform for $0\le s\le N$ and all centers of the smaller charts.

*Proof.* At the center, $\|A_s(p)-A_\oplus\|\le rC_A N^{-10}$ by (E12). On the disk $\|A_s(z)-A_s(p)\|\le C(1+s)^{1/12}R$. For an intervening gap inside a block, (E2) with $\epsilon=1/24$ gives at $p$
$$
 s(|\nabla g|+|\nabla^2g|)\le C s^{1/24}(s g)^{23/24}
                 \le C N^{1/24}(10\log N)^{23/24}\le C' N^{1/12}.
$$
The rotated coordinates have uniformly bounded chart derivatives. Sum over at most $r-1$ gaps. The mixed quadratic term of $s u_j$ is $\lambda_J |z|^2/2$ since $\mathcal L=\Delta/2$ at the rotated origin. Taylor's formula with bounded third derivatives of $u_i$ gives
$$
 \left|s u_i(z)-s u_i(p)-\operatorname{Re}h_J(z)
                         -\lambda_J |z|^2/2\right|
       \le C\big[N^{1/12}(R+R^2)+N R^3\big].
$$
Thus $E=D_s(z)\widehat D(z)^{-1}$ has $\|E-I\|$ bounded by twice this error for large $N$. Since $A_\oplus\ge aI$, the relative error after conjugation by $\widehat D^{-1}$ is bounded by
$$
 \|A_\oplus^{-1/2}(E A_s(z)E-A_\oplus)A_\oplus^{-1/2}\|
 \le a^{-1}\big(\|A_s(z)-A_\oplus\|+b[2\|E-I\|+\|E-I\|^2]\big).
$$
This proves (E11a) without an estimate on the condition number of $D_s(p)$.

Absorb the spherical reference unit in $F$ as in the diagonal case. Then $Y_J(z)=e^{-h_J(z)}A_J^{1/2}D_s(p)_{JJ}F_J(z)$ is holomorphic. Integrate its squared norm on circles, using (E11a) and the reference density estimate above. With $\sigma_N=C(R^2+KR^4)$ this gives
$$
 \|f\|^2\ge(1-e_N)(1-\sigma_N)
 \sum_J \frac{1-e^{-(K+\lambda_J)R^2}}{K+\lambda_J}|Y_J(0)|^2 .
$$
Here $|\lambda_J|\le C N$, so the Gaussian tail is at most $e^{-(\log N)^2/2}$. If $\|f\|^2\ge\langle M^{-1}\mathrm{ev}\,f,\mathrm{ev}\,f\rangle$, then $\|M^{-1/2}\mathrm{ev}\|\le1$ and $\mathrm{ev}\,\mathrm{ev}^*\le M$. This gives the upper bound $\bigoplus_J(K+\lambda_J)I_J$ on the evaluation density in the $Y(0)$ coordinates up to additive error $O(K[e_N+\sigma_N+e^{-(\log N)^2/2}])I$. The exact coordinates differ by $T=A_s(p)^{1/2}A_\oplus^{-1/2}$ with $\|T-I\|\le\|A_s(p)-A_\oplus\|/(2a)$. For positive matrices bounded below by $aI$ the square-root difference bound follows by solving $X^{1/2}Z+ZY^{1/2}=X-Y$ for $Z=X^{1/2}-Y^{1/2}$ via integration of $e^{-tX^{1/2}}(X-Y)e^{-tY^{1/2}}$ over $t\ge0$. Conjugation by $T$ costs $O(K N^{-10})I$. Finally $|\lambda_J-s\mathcal L u_i(p)|\le C N^{1/12}$ on $J$. In particular
$$
 K(e_N+\sigma_N)=O(N^{3/4}\log N+N^{1/3}\log^3 N+\log^4 N)=O(N^{11/12}).
$$
The tail and the center-coordinate errors also fit in (E11). This proves the lemma.

**Integrated error.** Make a measurable choice of the charts in (E11) and let $M$ denote its main diagonal, with the individual entries $K+\mathcal L W_i$. Outside the cores $\operatorname{tr}M=rK-srh$ by (E1). In the core at $a$, $\mathcal L c'_{ai}=\mathcal L U_i'$ off the mark, and the trace gains $\theta\sum_i v_{ai}\mathcal L\ell_N$. The outward derivative of $\ell_N$ on $|\xi|=N^{-1/2}$ is $1/|\xi|$, so
$$
 \int_{\mathrm{core}}\mathcal L\ell_N\,d\nu
  =\frac1{2\pi}\int_{\partial\mathrm{core}}\partial_n\ell_N\,|d\xi|=1,
 \qquad \int\operatorname{tr}M\,d\nu=rK-(s-\theta)rh=\dim V_m .
$$
Take $b_N=C_B N^{11/12}$ large enough for (E11) on the finite cover. The matrix $P=M+b_N I-\mathcal B$ is positive and $\int\operatorname{tr}P\,d\nu=r b_N$. With $\|\cdot\|_1$ the trace norm, this gives
$$
 \int\|\mathcal B-M\|_1\,d\nu\le 2r b_N .                          \tag{E11b}
$$

## 4. Variation and new rows

For any fixed exterior vector in the top exterior power of $V_m$, differentiating its log norm gives
$$
          \frac12\int\operatorname{tr}\left(\mathcal B\, H^{-1}\dot H
                                                    \right)d\nu,    \tag{E13}
$$
where $H^{-1}\dot H$ is represented in the current pointwise orthonormal coordinates, equivalently as $H^{-1/2}\dot H H^{-1/2}$ in square-root coordinates, and the dot denotes $\partial_\theta$. This is the derivative of half the log Gram determinant computed in a basis orthonormal at the current parameter. The reference scalar factor is fixed in this differentiation.

Write $S$ for the log-length derivative $\tfrac12H^{-1}\dot H$ in these orthonormal coordinates. In a marked chart $S_{ii}=-c'_{ai}-v_{ai}\ell_N$. In a multi-frame chart put $A=A_s(p)$ and $U=\operatorname{diag}(u_i(p))$, with $\|U\|\le M_u$. At this fixed point differentiating $D_s A_s D_s$ gives
$$
 S=\tfrac12 A^{-1/2}V A^{-1/2},\qquad
 V=\partial_s A_s-UA-AU,\qquad
 \|V\|\le C_s+2bM_u=:M_V .
$$
Thus on the full sphere $\|S\|\le C_H(1+\log N)$. Replacing $\mathcal B$ by $M$ in (E13) costs at most $2r b_N C_H(1+\log N)$ by (E11b).

Let $P_J$ project onto the coordinate block $J$, of size $r_J$. Fix these blocks at the value of $s$ under consideration. Only the true metric is differentiated. We have
$$
 \|A^{-1/2}-A_\oplus^{-1/2}\|
       \le (2a^{3/2})^{-1}\|A-A_\oplus\|
       \le (2a^{3/2})^{-1}r C_A N^{-10}.
$$
The first inequality follows by multiplying the square-root difference on the left and right by the inverse square roots. Replacing the two inverse square roots in $S$ costs at most $M_V\|A-A_\oplus\|/(2a^2)$ in operator norm. Taking the partial trace gives
$$
 \begin{aligned}
 \operatorname{tr}(P_J S)
 &=\tfrac12\operatorname{tr}\!\left[
 A_J^{-1}\big((\partial_s A_s)_{JJ}-U_J A_J-A_J U_J\big)\right]+d_J\\
 &=-\sum_{i\in J}u_i+
      \tfrac12\operatorname{tr}\!\left[A_J^{-1}(\partial_s A_s)_{JJ}\right]+d_J,\\
 \left|\operatorname{tr}(P_JS)+\sum_{i\in J}u_i\right|
 &\le r_J\left[\frac{C_s}{2a(1+s)}+
                       \frac{M_V r C_A}{2a^2}N^{-10}\right].
 \end{aligned}                                                       \tag{E13a}
$$
Here $|d_J|\le r_J M_Vr C_A N^{-10}/(2a^2)$. The trace uses $(\partial_s A_s)_{JJ}$ even where the choice of blocks changes with $s$. To compute $\operatorname{tr}(MS)$ multiply (E13a) by $K+\lambda_J$ and sum. Replacing the individual $s\mathcal L u_i$ by $\lambda_J$ in the two traces costs in total at most $r C_\lambda N^{1/12}(M_V/(2a)+M_u)$, where $C_\lambda N^{1/12}$ bounds their difference. The remaining error on the multi-frame region is bounded by
$$
 r(K+C_L N)\left[\frac{C_s}{2a(1+s)}+
                     \frac{M_Vr C_A}{2a^2}N^{-10}\right],
$$
where $C_L N$ bounds $|\lambda_J|$. Integration preserves the bound since the region has $\nu$-mass at most one. In a single frame away from the cores the trace is exactly $-\sum_i(K+s\mathcal L U_i')U_i'$.

On the core $D_{a,N}=\{|\xi|\le N^{-1/2}\}$ put $c=c'_{ai}$, $v=v_{ai}$ and $u=c+v\log|\xi|$. Choose bounds $q_a\ge d\nu/dx\,dy$, $C_a^0\ge|c|$, $L_a\ge|\mathcal L c|$ in the marked chart. On the unit disk $\mathbb D$ in the rescaled variable set
$$
 J_0=\int_{\mathbb D}|\ell(z)-\log|z||\,dx\,dy,\quad
 J_2=\frac1{2\pi}\int_{\mathbb D}|\Delta\ell(z)|\,dx\,dy,\quad
 L_0=\sup_{\mathbb D}|\ell|.
$$
Changing variables $z=\sqrt N\,\xi$ gives $\int_{D_{a,N}}|\ell_N-\log|\xi||\,d\nu\le q_a J_0/N$ and $\int_{D_{a,N}}|\mathcal L\ell_N|\,d\nu=J_2$. In particular the cost of the core replacement, for each $a,i$, is bounded by
$$
 \begin{aligned}
 &\left|\int_{D_{a,N}}\!\left[(K+s\mathcal L c+\theta v\mathcal L\ell_N)
      (c+v\ell_N)-(K+s\mathcal L c)u\right]d\nu\right|\\
 &\hspace{1em}\le (K+s L_a)v q_a J_0/N
     +\theta v J_2\big[C_a^0+v(\tfrac12\log N+L_0)\big].
 \end{aligned}                                                       \tag{E13b}
$$
The ordinary Laplacian of $u$ away from the mark equals that of $c$. Thus (E13b) can be summed against the uncut integrand on the sphere. Replacing $s=m+\theta$ by $m$ in its Laplacian term costs at most $|\int\sum_i U_i'\mathcal L U_i'\,d\nu|$, finite because the logarithms are integrable.

Write $\|\cdot\|_{m,\theta}$ for the comparison norm on the fixed space $V_m$. Integrating in $\theta$ gives
$$
 \log\frac{\|W_m\|_{m,1}}{\|W_m\|_{m,0}}
 =-K\int\sum_i U_i'\,d\nu-m\int\sum_i U_i'\mathcal L U_i'\,d\nu+\mathcal E_m .
                                                                         \tag{E14}
$$
For a constant $C$ of the fixed trial system the bounds just obtained give, uniformly for $0\le m<N$,
$$
 |\mathcal E_m|\le C\left[
 \frac K{1+m}+K N^{-9}+N^{11/12}(1+\log N)
                 +N^{1/12}+K/N+1+\log N\right].
$$
We used $K+C_LN=O(K)$ and weakened $N^{-10}$ in (E13a) to $N^{-9}$. Each term except $K/(1+m)$ is $o(N)$ per step. The latter sums to $O(K(1+\log N))=o(N^2)$.

Next restrict to $V_{m+1}$ at the cutoff metric $\theta=1$ by adding the next layer of $v_{ai}$ conditions in each component. The new rows are coefficients of the regular components used in (E10). Their dual norms are at most
$$
               \exp\!\left(m c'_{ai}(0)+(K-1)\psi_a+O(\log N)\right).
$$
To see this use the reference expression in the corresponding chart and integrate the one component on a disk of radius $K^{-2}$. Across this disk the smooth parts of the weighted log lengths vary by $O(1)$ and the cutoff adds $O(\log N)$. The Taylor coefficient estimate from integrating squared moduli costs only a fixed power of $K$ since the added orders are bounded. By the volume rule in §2 this bounds the increase by the sum of the indicated logs with multiplicities $v_{ai}$.

Finally remove the cutoff on $V_{m+1}$. In the uncut metric on this space the pointwise evaluation bound is $O(K)$ by (E11) with index $m+1$ and $\theta=0$. In regular components the log of the relative metric for passing from the uncut to the cut norm is supported on the cores and bounded in norm by $C|\ell_N-\log|\xi||$. Apply the compression inequality of §2, taking the uncut metric as reference. Using $\mathcal B_{\rm uncut}\le 2K I$ for large $N$ and the integral in (E13b), the excess of the uncut log norm over the cut log norm is at most $2K\sum_{a,i}v_{ai}q_a J_0/N=o(N)$. The same argument works at the final index, where the $\theta=0$ estimate uses just $V_N$.

At $m=N$ the extra ordinary conditions have total dual log cost $O(K+N+\log K)$, uniformly by the pointwise estimate, the bounded weights there and compactness. Combining all steps, including $\sum_{m<N}K/(1+m)=o(N^2)$, gives
$$
 \begin{aligned}
 \log\|W_N'\| \le{}& \log B_K+
 NK\left(\sum_{a,i}v_{ai}\psi_a-\int\sum_i U_i'\,d\nu\right)\\
 &+\frac{N^2}{2}\left(\sum_{a,i}v_{ai}c'_{ai}(0)
             -\int\sum_i U_i'\mathcal L U_i'\,d\nu\right)+o(N^2).
 \end{aligned}                                                     \tag{E15}
$$

## 5. Cancellation of the auxiliary degree

The elementary integrals are
$$
  \int\psi\,d\nu=\tfrac12,\qquad
  \int\log|t|\,d\nu=0,\qquad
  \int\log|t\pm1|\,d\nu=\tfrac12\log 2.
$$
Use radial integration, inversion and the circle mean $\log\max(1,|t|)$ for the last integral. By (E1) the coefficient of $NK$ in (E15) is $rh/2$. By (E5)
$$
   \log B_K-\log B_k=-rh NK/2+r h^2 N^2/4+o(N^2).
$$
The $e$ contributions here are $O(K)$.

At infinity the sum of the regular parts of the $U_i$ vanishes at the mark. Thus by (E6) the primed endpoint sum differs from the unprimed sum by $-h (D_1+D_{-1})\psi_1$. The difference of the **negative** integrals in (E15) and (E3) is
$$
 h\int\sum_i U_i\,d\nu-rh^2\int\psi\,d\nu
                 =h(D_1+D_{-1})\psi_1-rh^2/2 ,
$$
since $\mathcal L\sum_i U_i=0$ away from the marks. These corrections cancel $rh^2N^2/4$. Using (E8) now gives (E3), proving the energy lemma.

## 6. A uniform perturbation on one side of a curve

We record a consequence of the proof for a change of the prescribed rows at one mark. Suppose a simple closed curve separates that mark from the other three, avoiding all four. Assume
$$
                      \max_i U_i-\min_i U_i < \rho
$$
on an open collar of the curve, with a fixed positive slack on a smaller closed collar. At the mark inside replace the chart $C_a$ by $C_a L_N$, with $L_N$ a matrix of holomorphic functions on a fixed open neighborhood of the closed interior satisfying
$$
                         L_N=I+O(e^{-\rho N})\quad\text{uniformly there}.
$$
Make no change at the other marks or to the ordinary conditions. After shrinking the neighborhood by a fixed amount, the estimate holds for the difference $L_N-I$ with every fixed number of derivatives, by Cauchy's estimate. The inverse exists for large $N$ and satisfies the same estimates. In particular the interior frame changes are holomorphic in the polynomial coordinate or the coordinate at infinity. They preserve the local divisibility interpretation of the jets and the interpolation argument for $V_m$ at each fixed $N$. No assumption that $L_N$ acts on global polynomial sections is needed. We change only the local conditions and the metrics in the proof. Then (E3) still holds, uniformly for these perturbations with fixed implied constant.

Take an interior and an exterior region whose overlap is contained in the closed collar. Choose $\gamma>0$ so that $\max u_i-\min u_i\le\rho-\gamma$ there. On the interior precompose every trial frame with $L_N$, and use the original frames on the exterior. The weights stay fixed. Within either region the transition matrices are unchanged, so the flags agree exactly at every strict gap. On a cross-region overlap, a transition $B^\alpha=C_\alpha C^{-1}$ becomes $C_\alpha L_N^{\pm1} C^{-1}$. A formerly forbidden entry can therefore be nonzero there, bounded together with its first spatial derivatives by $C e^{-\rho N}$. All frame matrices and inverses on these compact overlaps have fixed bounds, and $L_N^{-1}=I+O(e^{-\rho N})$ for large $N$.

In the corresponding rescaled transitions the difference has entries
$\delta R_{ij}=e^{-s(u_i-u_j)}\delta B_{ij}$. Subtracting $h\psi$ leaves the spread unchanged. For $0\le s\le N$ the collar slack gives
$$
 \begin{aligned}
 |\delta R_{ij}|+|\partial_s\delta R_{ij}|
   &\le C(1+\rho)e^{-\rho N+s(\rho-\gamma)}\le C'e^{-\gamma N},\\
 |\nabla\delta R_{ij}|
   &\le C(1+s)e^{-\rho N+s(\rho-\gamma)}
       \le C(1+N)e^{-\gamma N}.
 \end{aligned}
$$
Put $\epsilon_N=(1+N)e^{-\gamma N}$. In the respective interior or exterior component coordinates the Gram sum and product rule of (E12) give
$\|A_s^{(N)}-A_s\|+\|\partial_s(A_s^{(N)}-A_s)\|+
\|\nabla(A_s^{(N)}-A_s)\|\le C\epsilon_N$. A spatial derivative on an unperturbed factor costs at most $C(1+s)^\epsilon$, and multiplies an undifferentiated $O(e^{-\gamma N})$ error. In particular the lower bound becomes at least $a/2$ for all large $N$.

In the perturbed charts the volume proof uses the following estimates, with constants uniform in $L_N$ for a fixed perturbation bound.
$$
 \begin{aligned}
 \tfrac12\log\det H_s^{(N)}
   &=-s\sum_i u_i+\log|\det C|+\tfrac12\log\det A_s+O(\epsilon_N),
                                                        &&\text{(E7)}\\
 \mathcal B^{(N)}
   &\le \operatorname{diag}(K+\mathcal L W_i)
               +(C_B N^{11/12}+C K\epsilon_N)I,        &&\text{(E11)}\\
 \|\partial_s A_s^{(N)}\|
   &\le C_s/(1+s)+C\epsilon_N,\\
 \|\nabla A_s^{(N)}\|
   &\le C_\epsilon(1+s)^\epsilon+C\epsilon_N,\\
 |(A_s^{(N)})_{ij}|
   &\le C_A e^{-s|u_i-u_j|}+C\epsilon_N.               &&\text{(E12)}
 \end{aligned}                                                       \tag{E16}
$$
In the first line $C$ is the unperturbed reference frame from the polynomial components. In the interior its determinant picks up $\det L_N=1+O(e^{-\rho N})$. The log determinant of $A_s$ changes by at most $(2r/a)\|A_s^{(N)}-A_s\|$, by integrating the derivative along the segment between the two matrices. Near a mark use its one prescribed frame. The second line is in the **perturbed** orthonormal coordinates. To obtain it, repeat (E11a) on that chart with the same weight blocks. The off-block and disk comparisons now have additional relative error $C\epsilon_N$, and Gaussian integration costs at most $CK\epsilon_N$ in the evaluation bound. This argument estimates evaluation on the actual perturbed space $V_m^{(N)}$.

The dimension and the mass computation in (E11b) are unchanged. The error there increases by at most $2rCK\epsilon_N$. In (E13a) the derivative and the off-block entries each gain $O(\epsilon_N)$, giving $O(K\epsilon_N)$ after multiplication by $K+\lambda_J$. Altogether the additional absolute cost per step in (E14) is at most $CK(1+\log N)\epsilon_N$. Its sum over $N$ steps is $o(N^2)$. In (E8) the determinant error costs $O(k\epsilon_N)$, and the bounded mark matrices, their inverses and the fixed ordinary rows give the same layer and endpoint bounds. This proves the uniform form of (E3).

The steps involving polynomial degrees deserve emphasis. The finite-dimensional space consists of polynomial vectors even when the new chart is not polynomial. At an interior mark write its new regular components with the factors $\xi^{-m v_{ai}}$ as in §2. The evaluation estimate and the bound for the next Taylor coefficients use holomorphicity of these components. Interpolation for independence can prescribe finitely many jets after applying the inverse holomorphic matrix at the mark. In (E9) taking a determinant extracts a local unit with invertible constant coefficient, so the forced multiplicities, the leading degree calculation and the uniform log bound for the leading coefficient persist. This also explains why precomposition in the collar does not amount to a change of polynomial basis. In the application the matrix is a shear with determinant one and a fixed holomorphic coefficient times the disk parameter.

[earlier]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/energy.md
[previous]: https://github.com/alephnan/CatalanTranscendence/blob/c5b41252603b679c92638df2d132962c4a1abf34/approaches/determinants/work/DET-proposal-alephnan-20261212-deformed-energy/energy.md
[four]: https://github.com/alephnan/CatalanTranscendence/blob/012dca35d4494bb8f1fdccff151c813dde9698ef/approaches/determinants/work/DET-proposal-alephnan-20261212-negative-end/energy.md
[paired]: https://github.com/alephnan/CatalanTranscendence/blob/f08cd0420bacaf192b92a1e1f81e7ae52856b3f3/approaches/determinants/work/DET-proposal-alephnan-20261212-all-slopes/energy.md
