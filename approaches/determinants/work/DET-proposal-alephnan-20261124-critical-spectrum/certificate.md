# Certified exclusions at bounded leading coefficient or trace denominator

Let $a(X-G)(X-\alpha)\in\mathbb Z[X]$ be a hypothetical primitive quadratic minimal polynomial with $a>0$. Its real conjugate is $\alpha\ne G$ and its trace $r=G+\alpha$ is rational. The following statements concern the signed determinant for possible conjugates under this hypothesis.

## Uniform coefficient ranges

The predecessor finite certificate gives $a\max(1,|\alpha|)>2^{4093}$. Fix $a\le A<2^{4093}$ and $\tau_0>0$. Put $L_0=\tau_0^{-1/2}$. If
$$
 \frac{\pi}{4}L_0\left(L_0+\frac{2}{\sqrt\pi}\right)e^{L_0^2/2}
       < \frac{2^{4093}}A-1,                                         \tag{12}
$$
then for **every** integer shift sequence with $\liminf l/n^2\ge\tau_0$, the signed limit is $8$ for every such hypothetical conjugate. In particular:

| Leading coefficient | Sufficient lower limit of $l/n^2$ |
| --- | --- |
| $a=1$ | $1/5000$ |
| $1\le a\le2^{1000}$ | $1/4000$ |

Indeed $h'(z)\le e^z(\sqrt z+2/\sqrt\pi)$ for $z\ge0$, by differentiating $h(z)=\sqrt z e^z\operatorname{erf}(\sqrt z)$ and using $\operatorname{erf}(u)\le\min(1,2u/\sqrt\pi)$ for $u\ge0$. The mean-value theorem in (6) gives
$\|S_L\|\le(\pi/4)L(L+2/\sqrt\pi)e^{L^2/2}$ by bounding the kernel supremum and multiplying by $L$. Also $|G-\alpha|>2^{4093}/A-1$ since $0<G<1$. Thus every finite limit $\tau\ge\tau_0$ of the shift ratios is nonresonant by (12). The subsequence limit (8) follows from (5); a subsequence tending to infinity obeys the superquadratic result of #48. Together they imply the asserted limit along the whole sequence. To verify the table, both prefactors are below $2^{13}$ (use $L_0<71$, $\pi<4$, $2/\sqrt\pi<2$). Since $\log 2>2/3$ by strict convexity of $1/x$ on $[1,2]$, $e^{2500}<2^{3750}$ and $e^{2000}<2^{3000}$, leaving room in both displayed inequalities. [PR #44, degree–height certificate and quadratic consequence](https://github.com/alephnan/CatalanTranscendence/blob/4c0c63686a60994676990f1ffc0f8a43c1cb9ff7/approaches/enclosures/work/ENC-proposal-alephnan-20261124-lattice-height/proof.md)

## Exact rational-trace exclusion at $\tau=1$

**Finite certificate.** For every rational $r$ of reduced denominator at most $10^{14}$, with unrestricted numerator, $d=2G-r$ is outside the spectrum of $S_1$, including zero. Thus [the signed limit (8)](crossings.md) holds for $\alpha=r-G$ along **every** integer sequence $l/n^2\to1$, including linear or finer tuning. This uses the trace denominator only and places no upper bound on the primitive leading coefficient.

We give the proof and a replay in Python with exact integer and rational arithmetic. Write $A=x^2,B=y^2$ in (6), now with $0\le x,y\le1$. Keep $0\le i,j<N=34$ in the double series, replace each factor $e^{-z/2}$ by its Maclaurin polynomial $E_M(z)$ of degree $M=27$, and replace $\sqrt\pi/2$ by a lower rational approximation of error $\delta_c\le2\cdot10^{-42}$. Machin's identity $\pi/4=4\arctan(1/5)-\arctan(1/239)$ and 36 terms of each alternating series bound $\pi$; integer square roots transfer this to its square root. The identity follows by the tangent addition law and the angles lying in $(0,\pi/2)$.

The discarded tail in the double series is at most $\sum_{m\ge N}(m+1)/m!\le3(N+1)/N!$ by a geometric majorant. The entire series on the unit square is at most $\sum(m+1)/m!=2e<6$. Each polynomial has sup-norm at most 1 there, since $M$ is odd and $1-z/2\le E_M(z)\le e^{-z/2}$ by alternating truncation. Its uniform error is at most $\delta_e=1/(2^{M+1}(M+1)!)$. As $\sqrt\pi/2<1$, the resulting self-adjoint operator has norm difference from $S_1$ at most
$$3(N+1)/N!+18\delta_e+6\delta_c < 10^{-34};$$
the program verifies the strict rational inequality. This follows already from the kernel sup-norm bound on a unit interval.

For the basis $v_i(x)=x^{2i}E_M(x^2)$, $0\le i<N$, compute the Gram matrix $B_{ij}=\int v_i v_j$ exactly by monomial integration; it is positive definite by linear independence. The rational coefficient matrix $C_{ij}=c/(3/2)_{i+j}$ gives the finite-rank kernel $\sum C_{ij}v_i(x)v_j(y)$. The number of its eigenvalues in this span strictly exceeding $z$ is the positive inertia of $BCB-zB$, by congruence on the span. Its complement has eigenvalue zero. [The verifier](trace_certificate.py) computes all inertia endpoints with fraction-free symmetric elimination and nonzero pivots; the signs of the ratios of consecutive leading principal minors give the positive count. Each of ten proposed disjoint intervals contains exactly one eigenvalue. The central interval $[-10^{-33},10^{-33}]$ contains the remaining 24 from the span and zero. By the spectral theorem and the uniform operator error, widening each interval by $10^{-34}$ encloses the entire spectrum of $S_1$. The printed brackets are the rational finite-matrix brackets *before* widening.

For each widened spectral interval $[u,v]$, use the repository's rational enclosure $G\in[G_-,G_+]$ to bound its possible traces by $[2G_--v,2G_+-u]$. The replay produces two reduced Farey neighbors $p/q<s/t$ strictly surrounding this closed trace interval, and verifies $sq-pt=1$, $q,t\le10^{14}<q+t$. Every rational $h/k$ between the neighbors has $k=q(sk-th)+t(qh-pk)\ge q+t$, so none of the proposed traces is possible. [ENC-0001 implementation, enclosure(172)](../../../../shared/catalan.py) · [Exact output with all brackets and neighbors](certificate.txt)

The proposed spectral centers and continued-fraction searches merely choose certificates. Bounds, inertia and Farey conditions are checked exactly. The certificate does not test algebraicity of the limit eigenvalues and leaves larger trace denominators open.
