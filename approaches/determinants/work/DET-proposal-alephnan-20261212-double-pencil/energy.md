# Bounding a determinant of local Taylor conditions by Dirichlet energy

## 1. The inequality

This note gives an upper bound. It requires just one admissible system of local weights. There is no hypothesis on zeros or on an asymptotic distribution of eigenvalues.

Use the sphere with affine coordinate $t$, coordinate $w=1/t$ at infinity and marked points $0,1,\infty$. Fix integers $r,h>0$, nonnegative integers $v_{ai}$ for $1\le i\le r$, with $\sum_{a,i}v_{ai}=rh$, and fixed local holomorphic invertible matrices $C_a$. Take $N\to\infty$ through the positive integers. In addition to the three marked points allow distinct ordinary points $b$ in disjoint compact sets away from the marks. At each such point prescribe $j_b$ independent fixed linear functionals on $\mathbb C^r$, with $\sum j_b=r e$, an integer $e\ge0$ fixed. The case $e=0$ is included.

For vector polynomials $f$ with $r$ entries of degrees $<hN+e$ take the following square map.

* At $a=0,1$ take the first $Nv_{ai}$ Taylor coefficients of $(C_a f)_i$ in $t-a$ for each $i$.
* At $\infty$ do the same in $w$, using $C_\infty(w) w^{hN+e-1} f(1/w)$.
* At $b$ take the prescribed values on $f(b)$.

Write $\tau_N$ for its determinant in monomial and coefficient bases, in any fixed orders. Use the convention $\log 0=-\infty$.
Put
$$
 d_{ai}=v_{ai}-h{\bf1}_{a=\infty},\qquad D_a=\sum_i d_{ai}.
$$

Here are sufficient conditions on a trial system. The [construction of the trial system](surface.md) addresses these conditions for the determinant in this package.

1. Off the marks use local holomorphic invertible frames of **component functionals** on $f$, each carrying $r$ smooth real weights $U_i$. In any such frame one can number them in nondecreasing order. They give the same multiset on overlaps. At every strict gap the span of the functionals at the lower weights agrees in the two frames. In particular any change of components $F'=B F$ satisfies $B_{ij}=0$ where $U_i<U_j$ in sorted order. The trace is
$$
                       \sum_i U_i=D_0\log|t|+D_1\log|t-1|.             \tag{E1}
$$
2. Near a mark the frame is $C_a$, up to permutations of its rows. There $U_i=d_{ai}\log|\xi|+c_{ai}(\xi)$ in the corresponding local coordinate $\xi$. The $c_{ai}$ are smooth at zero. Away from the marks the frames and weights use a finite cover with room to shrink the charts. They cover compact sets including any ordinary points. Where a gap $g$ can vanish, on compact sets away from the marks we ask
$$
                 |\nabla g|+|\nabla^2g|\le C_\epsilon g^{1-\epsilon}
                 \qquad (0<\epsilon<1).                             \tag{E2}
$$
It suffices to take weights with gaps made from finite sums of nonnegative smooth bumps flat at their boundaries, as specified in [the construction](surface.md). Close to each mark we use just its one frame.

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
This follows by integration by parts, using the inward radial normal on each small deleted circle. One can also use different radii at the different marks. The scalar trace part of the weights, $\sum U_i/r$ in every entry, contributes zero in (E3), since the trace is harmonic off the marks and its regular parts vanish at the marks.

We prove the lemma by increasing the degree of the test polynomials. We first relate the determinant to a volume in this larger space. We then estimate the change in volume as we impose the local conditions one layer at a time.

## 2. Volume conventions and a lower bound

For the rest of the proof put $K=\lceil N^{4/3}\rceil$, increasing it by a bounded amount if needed for small $N$. Use the ambient vector polynomials of degrees $<K$ and take $K>hN+e$. The infinity chart now always uses $w^{K-1}f(1/w)$. Write $V_m$ for the kernel with the three sets of conditions of sizes $mv_{ai}$ and without ordinary points, $0\le m\le N$. Let $V_N'$ include the ordinary conditions. All conditions are independent for large $N$. Indeed we may specify all the components through the maximum requested jet length at each mark by polynomial interpolation. For the infinity conditions first specify the leading coefficients, then interpolate the remaining data with lower degrees. Only $O(N)$ degrees are needed. The same proof allows one extra layer.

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
 (\psi_0,\psi_1,\psi_\infty)=(0,\tfrac12\log2,0).                  \tag{E6}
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
 \det P(t)=c\,t^{N D_0}(t-1)^{N D_1}\prod_b(t-b)^{j_b},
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

Here are details for the charts with several frames. On a fixed smaller chart the following estimates follow from the partition construction:
$$
 \begin{aligned}
 \|\partial_s A_s\|&\le C/(1+s),&
 |\nabla A_s|&\le C_\epsilon (1+s)^\epsilon,\\
 |(A_s)_{ij}|&\le C\exp(-s|U_i'-U_j'|).
 \end{aligned}                                                     \tag{E12}
$$
For the first two, differentiate the rescaled transitions, using $g e^{-s g}=O(1/(1+s))$ for bounded nonnegative $g$ and (E2) for the spatial derivative. At a zero of a gap the derivative of the gap is zero. Where an unscaled transition entry vanishes on a strict forbidden gap it vanishes locally, so no growing factor occurs. For the last estimate, a product in the Gram matrix can mix two columns only through a row of weight at least both of their weights. All frames used here are on compact subsets of their domains.

Freeze $A_s$ at the center of the new disk. This changes the metric by relative $O(N^{1/12}R)$ by (E12), in the rescaled components. Group consecutive indices at the center across gaps satisfying $s g\le 10\log N$. Discard entries of the frozen $A_s$ between different groups at relative cost $O(N^{-10})$. Within a group the first and second derivatives of $s U_i'$ at the center differ by $O(N^{1/12})$. In fact for each intervening gap use (E2) with $\epsilon=1/24$ and $sg\le10\log N$. Thus after absorbing separate constant factors, the Taylor polynomials of degree two can use common linear and quadratic terms in each block, with additional relative error $O(N^{1/12}(R+R^2))$ on the disk. The same Taylor remainder bound as above suffices. Apply the diagonal proof in constant orthonormal coordinates of each frozen block. All errors after multiplication by $K$ fit in (E11). The use of the exact metric at the center in place of the block approximation costs $O(K N^{-10})$ by uniform positivity. This proves (E11) in the asserted coordinates.

For clarity we now explain why this one-sided local bound suffices. Outside the cores the trace of the main part of (E11) is
$$
             rK+s\mathcal L\sum_i U_i'=rK-srh .
$$
Use (E1) and (E6) off the marks. The cores have area $O(N^{-1})$ and the extra Laplacians there have size $O(N)$. Thus the integrated trace of the upper bound exceeds $\int\operatorname{tr}\mathcal B\,d\nu$ by $O(N^{1-\delta})$. On any measurable choice of the stated charts, the difference between the upper bound and $\mathcal B$ is positive semidefinite. Its integrated trace norm has this same bound. Multiplying by any endomorphism of norm $O(\log N)$ thus costs just $o(N)$ in the trace integral.

## 4. Variation and new rows

For any fixed exterior vector in the top exterior power of $V_m$, differentiating its log norm gives
$$
          \frac12\int\operatorname{tr}\left(\mathcal B\, H^{-1}\dot H
                                                    \right)d\nu,    \tag{E13}
$$
where $H^{-1}\dot H$ is represented in the current pointwise orthonormal coordinates, equivalently as $H^{-1/2}\dot H H^{-1/2}$ in square-root coordinates, and the dot denotes $\partial_\theta$. This is the derivative of half the log Gram determinant computed in a basis orthonormal at the current parameter. The reference scalar factor is fixed in this differentiation.

The operator in (E13) has norm $O(\log N)$ by (E10), (E12) and uniform positivity in the rescaled coordinates. In a multi-frame chart its half trace on each of the frozen blocks in §3 equals
$-\sum_{i\ {\rm in\ block}} U_i'+O(1/(1+s))+O(N^{-9})$.
Indeed differentiating the two factors $D_s$ contributes the two copies of the diagonal sum by cyclic invariance on a block. Differentiating $A_s$ gives the first error. Off-block entries of $A_s$ are $O(N^{-10})$ at the point, so ignoring them in changing orthonormal coordinates and in taking the inverse costs the second error. We may use the common Laplacian on a block from (E11), with an $o(N)$ integrated error. The single-frame statement is exact.

Replace $\mathcal B$ in (E13) by its main diagonal estimate using the integrated trace bound. In the core, replacing $c'_{ai}+v_{ai}\ell_N$ by $U_i'$ costs $O(K/N)$ after integration, since $\int_{\rm core}|\ell_N-\log|\xi||\,d\nu=O(1/N)$. The cutoff Laplacian itself contributes $O(\log N)$ there. Everywhere else the Laplacian contribution is $s\mathcal L U_i'$ in each component. We obtain the following upper bound on the change in log norm over the unit step on $V_m$:
$$
 -K\int\sum_i U_i'\,d\nu
 -m\int\sum_i U_i'\mathcal L U_i'\,d\nu
              +O(K/(1+m))+o(N).                                    \tag{E14}
$$
Here and below the $o(N)$ per step is uniform. Replacing $s$ by $m$ in the second coefficient costs $O(1)$. The densities with primed weights are taken off the marks, and the regular parts have bounded Laplacians in regular charts.

Next restrict to $V_{m+1}$ at the cutoff metric $\theta=1$ by adding the next layer of $v_{ai}$ conditions in each component. The new rows are coefficients of the regular components used in (E10). Their dual norms are at most
$$
               \exp\!\left(m c'_{ai}(0)+(K-1)\psi_a+O(\log N)\right).
$$
To see this use the reference expression in the corresponding chart and integrate the one component on a disk of radius $K^{-2}$. Across this disk the smooth parts of the weighted log lengths vary by $O(1)$ and the cutoff adds $O(\log N)$. The Taylor coefficient estimate from integrating squared moduli costs only a fixed power of $K$ since the added orders are bounded. By the volume rule in §2 this bounds the increase by the sum of the indicated logs with multiplicities $v_{ai}$.

Finally remove the cutoff on $V_{m+1}$. In the uncut metric on this space the pointwise evaluation bound is $O(K)$ by (E11) with index $m+1$ and $\theta=0$. In regular components the log of the relative metric for passing from the uncut to the cut norm is supported on the cores and bounded in norm by $C|\ell_N-\log|\xi||$. Apply the compression inequality of §2, taking the uncut metric as reference. The uncut log norm can exceed the cut log norm by at most $O(K/N)=o(N)$. The same argument works at the final index, where the $\theta=0$ estimate uses just $V_N$.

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
  \int\log|t-1|\,d\nu=\tfrac12\log 2.
$$
Use radial integration, inversion and the circle mean $\log\max(1,|t|)$ for the last integral. By (E1) the coefficient of $NK$ in (E15) is $rh/2$. By (E5)
$$
   \log B_K-\log B_k=-rh NK/2+r h^2 N^2/4+o(N^2).
$$
The $e$ contributions here are $O(K)$.

At infinity the sum of the regular parts of the $U_i$ vanishes at the mark. Thus by (E6) the primed endpoint sum differs from the unprimed sum by $-h D_1\psi_1$. The difference of the **negative** integrals in (E15) and (E3) is
$$
 h\int\sum_i U_i\,d\nu-rh^2\int\psi\,d\nu
                 =hD_1\psi_1-rh^2/2 ,
$$
since $\mathcal L\sum_i U_i=0$ away from the marks. These corrections cancel $rh^2N^2/4$. Using (E8) now gives (E3), proving the energy lemma.

## 6. A uniform perturbation on one side of a curve

We record a consequence of the proof for a change of the prescribed rows at one mark. Suppose a simple closed curve separates that mark from the other two, avoiding all three. Assume
$$
                      \max_i U_i-\min_i U_i < \rho
$$
on an open collar of the curve, with a fixed positive slack on a smaller closed collar. At the mark inside replace the chart $C_a$ by $C_a L_N$, with $L_N$ a constant matrix satisfying
$$
                         L_N=I+O(e^{-\rho N}).
$$
Make no change at the other marks or to the ordinary conditions. Then (E3) still holds, uniformly for these perturbations with fixed implied constant.

Indeed use two overlapping regions, with the overlap contained in the smaller collar. In the interior region precompose **all** the trial frames with $L_N$. Keep the exterior frames unchanged. Use the same weights. Each transition within a single region is unchanged. On overlaps between the two regions the unscaled transition differs from the old one by $O(e^{-\rho N})$, including its first spatial derivatives, by the fixed compact chart bounds. In the matrices $D_s B D_s^{-1}$ this error and its first spatial and $s$ derivatives are exponentially small uniformly for $0\le s\le N$, since the weight spread on the overlap is less than $\rho$ by a fixed amount. Subtracting $h\psi$ from all weights leaves the spread unchanged. Thus the estimates (E7), (E11) and (E12) remain valid with exponentially small additional errors, including in the block argument. In the local polynomial steps the matrices at the marks are fixed throughout the $m$ steps for this $N$. Their determinants and inverses at the centers are uniformly bounded, so (E8), the layer estimates and all other errors retain the stated bounds. The estimate at ordinary points only uses the size of their fixed evaluation rows. This proves the consequence directly, without requiring exact gap preservation across the altered overlap.
