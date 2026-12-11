# Passing from the determinant to its large minors

## 1. Criterion and inputs

The [rank theorem](proof.md) supplies a finite family without common zeros at each size. We verify here why the large-minor replacement keeps the leading exponents. In particular the argument needs estimates inside the source proofs. A bound on the absolute value or the denominator of a full determinant by itself does not imply a corresponding bound for its minors.

**Conditional transfer.** Scale a fixed rational design $(n_0,b_0,q_0,g_0,h_0)$ by $N$ along its integral progression. Take $n_0,b_0,q_0,h_0>0$, $0\le 2g_0<n_0$, $b_0\le H_0/2$, with the notation of the [proof](proof.md). Let $U$ be the integer row operation of §1 there, with determinant one. For increasing subsets $I\subset\{g,\ldots,n-1\}$, $J\subset\{0,\ldots,n-1\}$ of the same size $k\le2$, set
$$
 P_{I,J}(X)=\det (U\mathcal A(X))_{I^c,J^c}.
$$
Each has degree at most $dN=n-g$ since the first $g$ rows are constant. Assume the arithmetic inputs of §2 at exponent $\Lambda$ and the analytic inputs of §3 at decay $D$ and radius exponent $\rho>0$. Then for $D>\Lambda$ and every $\mu>d\rho/(D-\Lambda)$,
$$
 |G-a/b'|>(b')^{-\mu}
$$
for all integers $a$ and all sufficiently large positive integers $b'$.

The control for this transfer is the G239 stride-four design in [the proof, §1](proof.md). We use Sean Litsey's [G239 paper and repository][g239] at `e0600b0eb920c02237c14515057b77f2638423e8`. The classical prime number theorem and the source estimates specified below are inputs, with source statements checked and their use here unreviewed. The proof of [the rank theorem](proof.md) requires none of them. No result of a pending repository submission is assumed.

## 2. Arithmetic

Write $m=n-k$. For every integer $x$, expansion of the row operations, and of the column filter in [equation (3)](proof.md), uses only integer combinations of $m$-minors of the original raw matrix. The same principle holds over the local integers if the raw columns undergo invertible integral changes, by expanding the inverse change. We keep the **filtered** matrix for the corank saving.

Here are the precise local inputs and deductions. The [OpenAI moment estimates][oai] are at `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. [Litsey, §3][sec3] at `1afb01bed3b3cc15af87dd75456210b39711f364` gives the general-design counts, including the dyadic quadratic expression. We use the underlying column estimates, with the same support and contact conditions (2) for this design.

* At two use the column expansion and valuation bounds in [OpenAI, proof of the two-adic estimate][oai]. They are uniform over integers $x$ since the only varying discrepancy is $4x-M_{\rm s}(0,0)$ in the notation there. For $a$ columns of type $E$, $l$ of type $B$, and $m-a-l$ smoothed columns the lower bound on the valuation, up to $O(N\log N)$, is
$$
 \tfrac32 a^2+\tfrac12 l^2-(H+C-b)a-Cl+Cm.
$$
  Indeed the vectors of each exceptional type still have distinct indices within their type by alternation, even after restriction to the retained rows. The $a$ raw input column indices remain distinct and at least $b$. Completion of the square, with $s=m-a-l\ge0$, gives the bound $-\Lambda_2(m)$ plus $2(a-(m+H-b)/4)^2+s(C-m+a)+s^2/2$, where
$$
 \Lambda_2(m)=(m+H-b)^2/8-m^2/2.
$$
  In particular $\Lambda_2(n-k)-\Lambda_2(n)=k(3n-H+b)/4-3k^2/8=O(N)$ uniformly.
* For odd $p\le2\sqrt H$ the source entry loss $O(1+\log_p H)$ costs $o(N^2)$ in log denominator for $m$-minors. Above $H$ all entries at integer $x$ are integral at $p$.
* For odd $2\sqrt H<p\le H$, assume the [digit and central column estimates][digits] detailed just below. The raw columns have loss at most two powers. For any lower bound $\nu^*$ for the corank modulo $p$ of $p^2\mathcal A(0)$ the reduction of $p^2U\mathcal A(x)$ has rank at most $n-\nu^*$ because the slope is integral at $p$. Every retained $m$-minor consequently has valuation at least
$$
 -2m+\max(0,\nu^*-k)\ \ge\ -2n+\nu^* .
$$
  This follows by unit pivot elimination and extraction of one $p$ from each remaining row. It requires no knowledge of which rows or columns are deleted. Use the corank lower bound of [G239, Theorem 3.1][g239] for $p\ge5$, $H\le p^2-p$ and $p\le\min(n,(n+q-g+h)/2)$ and zero outside. The reduction there is of the filtered rational part $p^2\mathcal A(0)$, before the determinant is formed.

For clarity we spell out the other loss, the pole count, at these odd primes. Write $F_j$ for raw column $j$ and $X_j=p^2 F_j\bmod p$. The inputs are the paired-layer and central-layer formulas of [OpenAI, §3][digits], in the notation of [Litsey, §3][sec3]. For $\ell\ge H-2p$, $0\le\ell<p$, they give
$$
 X_\ell=V_\ell,\qquad X_{p+\ell}=U_\ell-V_\ell,\qquad U_\ell=0\quad(\ell<A)
$$
where the equalities are used only for columns in the pool. The residue vectors $V_\ell$ exist even when the low column is absent. The vanishing uses the lower supports of $zP_r,D_r$ in (2). When $p>H/2$, put $K_*=L-p$ and $J_*=H-p$. In addition, for $\max(b,J_*)\le j<\min(p,L)$ the central column has loss at most one and
$$
 p F_j\equiv -\sum_{0\le\ell<J_*}\frac{V_\ell}{j-\ell}\pmod p .
$$
These local formulas use $|i-j|<p$ in the central calculation, $0\le i<H$ and the upper cutoff $2\sqrt H<p$ for the digit calculation. In particular there are no implicit invertibility requirements on the chosen minor.

When $2p\le H$, there are
$$
 d_0=\big(\min(p,L-p,A)-\max(b,H-2p)\big)_+
$$
disjoint low-high pairs with opposite leading residues. Replace each high column by its sum with the low column. Any $m$ chosen from the $n+q$ raw columns contain at least $(d_0-q-k)_+$ improved columns. Hence the loss is at most $2m-(d_0-q-k)_+\le 2n-(d_0-q)_+$.

When $2p>H$, put
$$
 T=(\min(A,K_*)-b)_+,\quad E=(\min(b,J_*)-\max(0,K_*))_+,\quad
 R=(K_*)_++(J_*-b)_+-T .
$$
Here $b<p$, $K_*\le J_*<p$, $b\le A$. If $J_*\ge L$ then $p>L$, $R\ge n+q$ and the claimed minimum below is simply $2m$, already available. Suppose now $J_*<L$. Replace the $T$ high columns with $b\le\ell<\min(A,K_*)$ by pair sums. The $R$ retained noncentral columns have possible loss two. They represent every $V_\ell$ for $0\le\ell<J_*$ up to sign except possibly the $E$ with $\max(0,K_*)\le\ell<\min(b,J_*)$. Indeed the low column suffices for $\ell\ge b$ and the unpaired high column for $\ell<b,\ \ell<K_*$. Use $p$ multiples of the retained columns to cancel their terms in the central formula. The remaining central residues span dimension at most $E$. A basis change of those columns over the local integers leaves at most $E$ with loss one and the rest integral, by lifting an invertible change modulo $p$. Consequently any $m$-minor has loss at most
$$
 \min(2m,m+R,2R+T+E)\ \le\ \min(2n,n+R,2R+T+E).
$$
This uses only changes of the full pool before expansion. No pair partner is required to be in a chosen minor.

Thus the common log clearing bound $(\Lambda+o(1))N^2$ for integer values follows from the **same summation of these local bounds** as for $n$, including the corank profile, assumed in [G239, §3, Theorem 3.2][g239] for the control. Take the common multiple using these prime bounds. Multiplication also by $(dN)!$ clears coefficients, by finite differences with integer arguments in the binomial basis. The added log cost is $O(N\log N)$. For any nonzero polynomial divide the resulting integer coefficients in ascending powers by their positive gcd and choose the sign of the leading coefficient positive. This cannot increase the absolute value at any argument.

## 3. Analytic inputs and extraction of the minors

We state the analytic requirements explicitly to distinguish them from a disk bound for a scalar determinant. Write $A(\alpha,\beta)$ for the auxiliary matrix of [G239, §5.1, Proposition 5.1][g239], and $L_X=\partial_X\mathcal A$. The entries are affine separately in $\alpha,\beta$. We use $A(1,-5)+\omega L_X=\mathcal A(G+\omega)$ **entrywise**. Indeed, substituting $t=2x/(1+x^2)$ on the four branches of the source integral gives the measure $|t|\,|dt|/f(t)$ on each. For $t<0$ both weights are $1/2$, yielding $P_r$. For $t>0$ the two weights give
$$
 \tfrac54 U_r-\tfrac14 U_r^*=P_r+B_r/y.
$$
The mixed moments are thus exactly those of [OpenAI, §2][oai] after the column filter. Their boundary evaluations and (2) give (3) at $G$.

Take a fixed piecewise smooth closed contour $\Gamma$, fixed nonzero scalars $\lambda_N$ of bounded modulus and densities $s_N$ with
$$
 (L_X)_{ij}=\lambda_N\int_\Gamma T_{i-g}(z)z^j s_N(z)\,dz,\qquad T_{-i}=T_i.
 \tag{7}
$$
Use $T$ for first-kind Chebyshev polynomials. For the control, [the displacement formula][disp] takes the cubic in G239 §8 and its reversed conjugate, with $\lambda_N=4(-1)^h/(2\pi i)$ and
$$
 s_N(z)=(1-z)^{h+q} z^{-(C-b+h)}/\sqrt{1-z^2}.
$$
The cuts run outward from $\pm1$ and the square root is one at zero. To see (7) directly, the slope in raw column $a$ of row $i$ from (3) is
$4[z^0]P_i(1/z) z^a/\sqrt{1-z^2}$. Apply the filter and use the residue integral for the constant coefficient on the loop of winding number one around zero.

For each fixed $\sigma>0$ assume a common closed arc of positive length of $|\alpha|=1$, on which, uniformly for $|\beta|\le e^{-\sigma N}$ and all sufficiently large $N$,
$$
 \det A\ne0,\qquad |\det A|\le \exp((-D+o(1))N^2).
$$
On the compact sets used below assume
$$
 \mathcal K(\xi,\zeta)=\sum_{j,i=0}^{n-1}\xi^j(A^{-1})_{ji}T_{i-g}(\zeta),
 \quad
 |\mathcal K(\xi,\zeta)|\le\exp(N(r(\xi)+c(\zeta)+o(1))),
 \quad
 |s_N(z)|e^{N(r(z)+c(z))}\le e^{N(\rho+o(1))}\quad(z\in\Gamma)
 \tag{8}
$$
for continuous real weights $r,c$. The errors in (8) must be uniform on the indicated sets and on the common arc.

**Locator for these hypotheses.** For the stride-four example use the curve of [G239, Theorem 8.1][g239], writing $N=4j$ for the integer design. Use the same local bounds in [the construction][construction] for Theorem 7.4(a) and [the numerator estimate][num]. Multiplying the step bounds from a fixed sufficiently large size to $j$ gives the determinant estimate as in Theorem 6.1, since the disk in $\beta$ only grows at earlier sizes. In this scaling [the rates][rates] are $r=-58\Re g_4$ and $c=58\max(\Re g_1-\gamma_0\log|z_2|,\Re g_2+\gamma_0\log|z_2|)$ with $\gamma_0=21/232$, $z_2=z+\sqrt{z-1}\sqrt{z+1}$ in the upper half-plane and reflected real rates. Definition 7.2 and §8 give the last bound of (8). These are source hypotheses under translation into this notation, taken directly at the pinned revision.

The numerator bound for $(\zeta-\xi)\mathcal K$ away from marked points implies the compact kernel bound required here. Enlarge the compact set with room to spare and remove small disjoint disks around marked points. Use continuity on the remaining set to include real coordinates. Fill the disks in each variable successively by the maximum modulus principle, losing arbitrarily little in the exponent by uniform continuity of the rates. For $|\zeta-\xi|$ less than a fixed small radius, bound the kernel in $\zeta$ on the circle of that radius around $\xi$ and apply the same principle inside. The losses tend to zero by choosing radii first and then taking a limsup. Thus the compact sets may include the unit circle and $[-1,1]$.

**Extraction.** Put $\widetilde A=UA$ and $\widetilde L=UL_X$. Let $t(z)=(T_{i-g}(z))_{i=0}^{n-1}$ and $v(z)=(z^j)_{j=0}^{n-1}$. For $I=(i_1,\ldots,i_k)$ and $J=(j_1,\ldots,j_k)$, the coefficient of $u_1\cdots u_k$ in
$$
 \det\left(\widetilde A+\omega\widetilde L+
                 \sum_{a=1}^k u_a e_{i_a}e_{j_a}^{\,t}\right)
$$
is the desired minor at the auxiliary weights times $(-1)^{\sum I+\sum J}$. The vectors here use zero-based indices. Expanding against $\widetilde A^{-1}$, dividing by $\det A$, and taking that coefficient gives
$$
 \sum_{p=0}^{n-k}\frac{(\omega\lambda_N)^p}{p!}
 \int_{\Gamma^p}
 \mathcal B_{I,J}(\mathbf z)\prod_{a=1}^p s_N(z_a)\,dz_a .
 \tag{9}
$$
Here $\mathcal B_{I,J}$ is the determinant of the pairings $b^t\widetilde A^{-1}a$ of $p+k$ row vectors $b^t$ and $p+k$ columns $a$. The first $p$ are $v(z_i)^t,Ut(z_i)$ respectively. The final $k$ are $e_{j_a}^t,e_{i_a}$ for $1\le a\le k$. Formula (9) follows by multilinearity and Cauchy–Binet for a finite sum of rank-one matrices, then by Riemann sums. Equivalently, symmetrizing the $p$ integrated variables supplies the divisor $p!$.

For a direct expression use $p+k$ variables $\xi$ and $p+k$ independent variables $\zeta$ in $\det[\mathcal K(\xi_i,\zeta_j)]$. In the last $k$ row variables take coefficients of $\xi^{j_a}$ by circle integration on $|\xi|=1$, independently. In the last $k$ column variables take the first-kind Chebyshev coefficient of degree $i_a-g$ by integration on $[-1,1]$. Its functional norm is at most two, by integrating against $\cos((i_a-g)t)$ in $\zeta=\cos t$, $0\le t\le\pi$, with the usual factor $2/\pi$ for positive degrees and $1/\pi$ for zero. This is exact because
$$
 \mathcal K(\xi,\zeta)=v(\xi)^t\widetilde A^{-1}U t(\zeta),
$$
and $U t$ is zero in the changed rows, with **one copy each** of degrees $0$ through $n-g-1$ in the others. Set the first $p$ pairs equal to the integration points. The result is precisely $\mathcal B_{I,J}$. Restricting deletions to $i_a\ge g$ is essential for this extraction.

By (8), on $|\omega|\le e^{-\rho N}$ after division by $\det A$ as in (9), each integrand $|\omega|^p |\mathcal B_{I,J}(\mathbf z)|\prod_{a=1}^p|s_N(z_a)|$ is bounded by
$$
 (p+k)!\,2^k
 \exp\{Nk(\max_{|\xi|=1}r(\xi)+\max_{[-1,1]}c)+N(p+k)o(1)\}.
$$
The bounded length and scalar factors cost at most $e^{O(N)}$, and $(p+k)!/p!\le(n+1)^2$. Since $k\le2$ and $p\le n$, the resulting loss is $e^{o(N^2)}$ uniformly. The same extraction preserves any stronger uniform bound obtained by first extracting factors from alternation **among the first $p$ variables only**, provided those factors and integral bounds are uniform over the $k$ fixed pairs. This is the point relevant to the [separate-alternation proposal, §§3–5][alt]. It is unnecessary for the numerical control in §1.

At $\beta=-5$ the degree-$\le n$ polynomial in $\beta$ costs at most $(5e^{\sigma N})^n$ times its maximum on the smaller disk, by reversing the polynomial. At $\alpha=1$ interpolate at $n+1$ equally spaced angles of a subarc of length $a_0\le\pi$. Pairwise chord distances are at least $2a_0|i-j|/(\pi n)$, giving total Lagrange cost at most $(\pi n/a_0)^n 2^n/n!=e^{O_\sigma(N)}$. Letting $\sigma\downarrow0$ after the limsup gives the uniform estimates
$$
 \sup_{|X-G|\le e^{-\rho N}} |P_{I,J}(X)|
 \le \exp((-D+o(1))N^2).
$$

## 4. Nonzero integers

Choose $d/(D-\Lambda)<u_1<u_2<\mu/\rho$ and a permitted $N$ in $[u_1\log b',u_2\log b']$, possible for all large $b'$ by the fixed stride. If $|G-a/b'|\le(b')^{-\mu}$, choose a nonzero evaluation at $x=a/b'$ by the rank theorem. Multiply the primitive polynomial value by $(b')^{dN}$. Its absolute value is at least one and at most
$$
 \exp((d/u_1+\Lambda-D+o(1))N^2),
$$
which tends to zero. This proves the conditional transfer.

**Scope.** G239's nonvanishing statement about undeleted determinants and the computational discussion of stride 32 remain distinct. Here the conclusion concerns a family of large minors. A proposed larger stride still needs its arithmetic profile, curve, common-arc estimates and their numerical bounds checked. The comparison with [#129][alt] at `4d9d4c30f5474c8a1ab510f1489a34d1b778d348` is advisory. No result of #129 is used as an input.

[g239]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
[sec3]: https://github.com/slitsey/catalan-irrationality-measure/blob/1afb01bed3b3cc15af87dd75456210b39711f364/paper/sec3.tex
[oai]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex
[digits]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/odd-primes.tex
[disp]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Decay/Machine/RH/Beta/Problem/Disc/Displacement.lean
[construction]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Decay/Machine/RH/Solves/Construction.lean
[num]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Decay/Machine/RH/Solves/Kernel/Numerator.lean
[rates]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Decay/Machine/RH/Solves/Kernel/Rates.lean
[alt]: https://github.com/alephnan/CatalanTranscendence/blob/4d9d4c30f5474c8a1ab510f1489a34d1b778d348/approaches/determinants/work/DET-proposal-alephnan-20261211-exponent/proof.md
