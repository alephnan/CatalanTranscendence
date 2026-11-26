# A three-dimensional test with upper and lower bounds

Let $I$ be any fixed closed interval of positive length in $[1/3,1/2]$. In this section use all profiles $b/m\in I$, and take $\Lambda_m$ and its projections on this support. The dyadic and odd index estimates of [Theorem 2](smith.md) apply when $I=[1/3,1/2]$. The rounding and real bounds below hold on each such $I$. Put
$$
 s(q)=h(q)+\log2-c(q),\qquad f(q)=-h(q)/2+\log2-c(q),\qquad
 S=\max_I s(q),\quad F=\max_I f(q).
$$
Here $h$ is the real positive-sum growth rate and $c$ the log content rate. The multiindex proofs establish continuity, uniform upper error estimates, and $\log t_b=(\log2-c(b/m))m+o(m)$ uniformly by compactness. The identity $s(q)+2f(q)=3(\log2-c(q))$ will give a lower estimate too.

For any real triple $(u,V,P)$ define its real coordinates
$$
            (u,\ v,\ w)=\left(u,\ V/L-\tfrac\pi4 u,\ P/(2L^2)-G u\right).
$$
Let $\mathcal Z_m$ be the set of such triples obtained with all real coefficients $|x_b|\le1$. It is the linear image of the real coefficient box, a centrally symmetric zonotope.

**Theorem 3.** There is a sequence $\epsilon_m\to0$ such that
$$
 \{|u|\le e^{(S-\epsilon_m)m},\ |v|,|w|\le e^{(F-\epsilon_m)m}\}
 \ \subseteq\ \mathcal Z_m\ \subseteq\
 \{|u|\le e^{(S+\epsilon_m)m},\ |v|,|w|\le e^{(F+\epsilon_m)m}\}.
 \tag{11}
$$
Furthermore, for every point of the integer lattice $\Lambda_m$ the minimum integral coefficient bound differs from the minimum real coefficient bound by at most $e^{O(\sqrt m)}$, uniformly over all lattice points. The integral minimum is taken among *exact* representations of the given three coordinates.

For the outer bound in (11) sum the individual positive-weight and real-error upper bounds over $O(m)$ rows. For the inner bound take any $q\in I$ and three consecutive shapes with $b/m\to q$. This is also possible at either endpoint of $I$. Their row matrix in the real coordinates has determinant $(\prod t_b)D_{a,b}$ up to sign, since subtracting fixed multiples of the first column preserves the determinant. The exact formula of PR 74 gives $\log|D_{a,b}|=O(\log m)$ uniformly on this interval. Indeed the factors of $4$ in the central binomials cancel, with each residual factorial quotient bounded in both directions by a fixed power of $m$ using Stirling's formula. The factors involving $a-b+1,a-b+2,a-b+3$ lie between a fixed positive constant and a fixed power of $m$, including at balance. Divide the three columns by $e^{s(q)m},e^{f(q)m},e^{f(q)m}$. By the displayed identity the determinant of this normalized matrix has absolute value $e^{o(m)}$ and each entry is at most $e^{o(m)}$ in absolute value. Its inverse by the cofactor formula also has entries at most $e^{o(m)}$. Therefore these three rows alone realize every point of the inner box with exponents $s(q),f(q),f(q)$ up to $e^{o(m)}$ slack. Take $q$ maximizing $s$ for the $u$-axis and $q$ maximizing $f$ for the other two axes. Adding half of each inner box stays in the image of the unit coefficient box even if the two triples overlap. This proves (11). In particular no noncancellation hypothesis about an individual saddle phase is needed. [PR 74, determinant (1)](https://github.com/alephnan/CatalanTranscendence/blob/e566dbf9f8eed0e31e627cff53db8727c36777f4/approaches/periods/work/PER-proposal-alephnan-20261125-pade-lattice/determinant.md) · [Multiindex rates, (1), (13)–(14)](https://github.com/alephnan/CatalanTranscendence/tree/c07c35fd2435512d21271c926a62ec5d5ebe7a9f/approaches/periods/work/PER-proposal-alephnan-20261125-multiindex-rates)

For the integral assertion consider the order-three shape recurrence (4) of PR 74. Its normalized raw coefficients have rational height $m^{O(1)}$, and the two endpoint coefficients are nonzero. Consecutive ratios $t_{b+1}/t_b$ have rational height $e^{o(m)}$ uniformly. Indeed the dyadic ratio is a power of two with exponent $O(\log m)$ from the change in the two factorials. At an odd $p>\sqrt{4m+1}$ the content formula depends on the fixed fractional part of $m/p$ and the carry $\lfloor m/p\rfloor-\lfloor a/p\rfloor-\lfloor b/p\rfloor$. The carry changes at adjacent shapes only if $p\mid a(b+1)$, and its change is at most one. All these prime factors together cost $O(\log m)$. At $p\le\sqrt{4m+1}$ the valuations of each content are at most $2\log_p(2m)$ by the constant coefficient, with log cost $O(\sqrt m)$ even before any cancellation, using $\pi(y)=O(y/\log y)$. Thus rescaling the recurrence by the ratios of the four normalizers and clearing denominators gives an exact integral kernel vector supported on those four consecutive profiles, with maximum entry bounded by $K_m=e^{O(\sqrt m)}$. The same bound applies at every start. [PR 74, recurrence (4)](https://github.com/alephnan/CatalanTranscendence/blob/e566dbf9f8eed0e31e627cff53db8727c36777f4/approaches/periods/work/PER-proposal-alephnan-20261125-pade-lattice/determinant.md) · [Multiindex content (12)](https://github.com/alephnan/CatalanTranscendence/blob/c07c35fd2435512d21271c926a62ec5d5ebe7a9f/approaches/periods/work/PER-proposal-alephnan-20261125-multiindex-rates/heights.md)

There are $r-3$ such kernel vectors for $r$ consecutive profiles. Their first nonzero coordinates occur at successive starts, so they are linearly independent. The row rank is three by the same determinant, hence these vectors span the real kernel. Given a lattice point, take any integral representation $z_0$ and any real representation $x$. Expand $z_0-x$ in this real kernel basis and round its coefficients to nearest integers. Subtract the resulting integral kernel vector from $z_0$. This still represents the given point, and at each coordinate at most four basis vectors contribute a rounding error of at most $K_m/2$ each. Its coefficient norm is at most $\|x\|_\infty+2K_m$. The basis need only span the kernel over the reals.

## The affine test

Set $\tau=(\log2)/8$. For every fixed $\delta>0$ and all sufficiently large even $m$, an actual lift $|z_b|\le2^{\lfloor m/8\rfloor}$ of (4) yields integers $u,p,V$ with $p$ odd and
$$
 (u,V,L^2p)\in\Lambda_m,\qquad
 |u|\le e^{(S+\tau+\delta)m},\quad
 |V/L-\tfrac\pi4u|,\ |p/2-Gu|\le e^{(F+\tau+\delta)m}.             \tag{12}
$$
Conversely, if (12) holds with $-\delta$ in each exponent in place of $+\delta$, then there is an actual lift at that same $m$ within the original coefficient budget. For the converse (11) yields a real representation with coefficients at most $e^{(\tau-\delta+o(1))m}$. The integral rounding loss $e^{o(m)}$ fits within the budget. The oddness of $p$ is exactly the required affine residue. An extra condition on the exact $u$, if imposed, survives rounding.

For the full band, the projected lattice has just the index in (8). For fixed projected integer pair $(u,L^2p)$ in that lattice, its possible middle coordinates form a single residue class modulo $W_m$ of (9). The entire width of the permitted $V$ interval in (12) is at most $2L e^{(F+\tau+\delta)m}$. Here $F+\tau<-0.65$ and $\log L/m\to2$, while $\log W_m/m\ge2\log2+4/3-o(1)$. Thus for sufficiently small fixed $\delta$ at most one lift of the middle coordinate can work for each projected pair. Both the index and the residue class are obtained exactly by integer row reduction on $(U_b,V_b,P_b)$.

At each sufficiently large $m$ the outer bounds on $u,p$ of (12) admit at most one primitive slope compatible with the common dyadic congruence, for $\delta$ sufficiently small. This follows by the same integer cross determinant as in [the gap theorem](gaps.md). If it exists, write the primitive pair as $(u_0,p_0)$ with positive $u_0$ and both entries odd. Let $k_0$ be the least positive integer such that $(k_0u_0,k_0L^2p_0)\in\Lambda_m^{02}$. Its positive multiples are exactly the attainable multiples on this ray. The primitive projected pair itself satisfies the dyadic congruence, since division by an odd gcd is invertible there; hence $k_0$ is odd and at most $\operatorname{oddpart}(\Delta_m)$. Fix one middle coordinate $V_0$ lifting this pair multiplied by $k_0$. All admissible triples then have the form
$$
 (j k_0u_0,\quad j V_0+\ell W_m,\quad j k_0L^2p_0),\qquad
 j\ {\rm odd},\quad \ell\in\mathbb Z .
$$
Consequently, for either common exponent slack in (12), one may use its first and last scalar inequalities to bound $j$. The middle inequality is a single nearest-integer test
$$
 \left\|j\,\frac{V_0-L(\pi/4)k_0u_0}{W_m}\right\|
 \le \frac{L}{W_m}\exp((F+\tau\pm\delta)m).
$$
The outer test is necessary and the inner test is sufficient. This reduction retains exact congruence, sign and parity. It leaves open whether the sufficient box contains a suitable primitive slope and odd multiple for infinitely many totals.

The [volume and existence bounds](volume.md) give unconditional homogeneous and odd solutions at larger coefficient exponents, as well as a sufficient two-place criterion using only the first homogeneous minimum.

## Two fixed circle rotations at each total

There is also an equivalent test which does not first need a candidate projected slope. Use all profiles and the physical rational coordinates $(u,r,p)=(u,V/L,P/L^2)$ in the [constrained lattice](volume.md) $\Gamma_m$, where $p$ is integral. Let $g>0$ generate the projection onto the $u$-axis and choose a lattice point $(g,r_0,p_0)$. Write $J_m=W_m/L$ for the pure $r$-axis step and $N_m$ for the positive integer pure $p$-axis step. Then
$$
  \log\operatorname{oddpart}(N_m)=O(\sqrt m),\qquad
  v_2(N_m)=3m+O(\log m).
$$
Indeed at each regular odd prime $\ell>4\sqrt m$ up to $2m-1$, the unconditioned lattice in the common local coordinates $(u,\chi\ell r,\chi\ell^2p/2)$ is full or is the entire inverse image of a plane modulo $\ell$. The physical point $(0,0,1)$ has all three local coordinates zero modulo $\ell$ and has integral $p$. It therefore belongs to the constrained lattice at every such prime. Above $2m$ the physical local lattice is full. At the remaining odd primes the common-ambient index bounds in [equation (19)](cross-total.md) apply to the pure $p$-axis and give total odd log cost $O(\sqrt m)$. At two the lattice has polynomial index in the ambient congruences $r\in2^{2m-O(\log m)}\mathbb Z_2$ and $p-2\eta u\in2^{3m-O(\log m)}\mathbb Z_2$. The pure $p$-axis there has depth $3m+O(\log m)$. Multiplication by the local index gives the matching upper bound for $\Gamma_m$.

Let $\delta_m=\Delta_m/\gcd(L^2,(P_b)_b)$ be the projected $(u,p)$ index from the [volume proof](volume.md). The integer $g$ is odd, since an odd projected pair exists, and $g\mid\delta_m$. At $u=0$ the projected $p$-step is $Q_m=\delta_m/g$. The subgroup generated by
$$
          (g,r_0,p_0),\qquad (0,J_m,0),\qquad (0,0,N_m)
$$
has exact index $h_m=N_m/Q_m$ in $\Gamma_m$. Project both lattices to $(u,p)$: their kernels are the same pure $r$-axis, and their projected indices differ by precisely this step ratio. Consequently $v_2(h_m)=O(\log m)$, $\log\operatorname{oddpart}(h_m)=O(\sqrt m)$, and $\log g=O(\sqrt m)$.

Choose representatives of this quotient with $u=0$, written $(0,r_j,p_j)$; each $p_j$ is even by the dyadic congruence. For any fixed bounds $U,E_1,E_2$, an odd point with $|u|\le U$, $|r-(\pi/4)u|\le E_1$ and $|p-2Gu|\le E_2$ exists if and only if some $j$ and odd $k$ with $g|k|\le U$ satisfy
$$
 \left\|k\frac{(\pi/4)g-r_0}{J_m}-\frac{r_j}{J_m}\right\|\le \frac{E_1}{J_m},
 \qquad
 \left\|k\frac{2Gg-p_0}{N_m}-\frac{p_j}{N_m}\right\|\le \frac{E_2}{N_m}.
$$
Indeed the two axis coefficients are independent integers, while $p_0$ is odd since $g$ is odd. There are at most $e^{O(\sqrt m)}$ shifts in this exact test. For exponential feasibility up to $o(m)$ in each logarithmic bound it suffices to retain its $2$-primary shifts, of which there are only $m^{O(1)}$. Multiplying any successful odd point by $\operatorname{oddpart}(h_m)$ preserves parity, puts its coset in the $2$-primary subgroup and enlarges all three bounds by only $e^{O(\sqrt m)}$. Conversely every retained shift represents an actual lattice coset. Applying (11) and the integral rounding estimate restores the original coefficient test with strict exponential slack. The demands on both angles concern the same odd integer.

At the six total degrees $32,64,128,200,256,320$, the [exact integer replay](replay.py) gives rectangular indices $16,16,16,1,16,1$. The odd part of the pure final-axis step is one in each case.
