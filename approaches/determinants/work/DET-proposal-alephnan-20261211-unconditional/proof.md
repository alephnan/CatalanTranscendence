# An irrationality exponent below 237.97 for Catalan’s constant

## 1. Rate check

**Theorem (proved here).** The irrationality exponent of
$G=L(2,\chi_{-4})=\sum_{j\ge0}(-1)^j/(2j+1)^2$, for the primitive odd character of conductor four, satisfies
$$
 \mu(G)\le \frac{11173157891}{46952040}<237.97 .
$$
In particular $|G-a/b'|>(b')^{-237.97}$ for all integers $a$ and all sufficiently large positive integers $b'$. The target is M1. There is no conclusion about higher algebraic degrees or the independence of $1,\pi^2,G$.

Take $S=128$, $S\mid N$, and
$$
 (n,b,q,g,h)=(7424,1118,405,676,490)\frac NS,\qquad
 d=\frac{n-g}{N}=\frac{1687}{32}.
$$
The polynomial family in §2 consists of determinants with at most two deleted rows and columns. Denote its log clearing exponent by $\Lambda$, log decay by $-D$, and negative log radius by $\rho$, per $N^2,N^2,N$ respectively. We expand the disk by $e^{\delta N}$, paying a log cost $F N^2+o(N^2)$. The criterion of [Litsey G239, Proposition 2.1][paper], applied in §6 directly to this family, needs
$$
 \eta=D-\Lambda-F>0,\qquad \mu>\frac{d(\rho-\delta)}{\eta}.
 \tag{1}
$$
Use
$$
 \begin{aligned}
 D&=6548.63082,& \Lambda&=6489.82164,&\rho&=266.07372,\\
 \delta&=1.15,& F&=0.11913,& \eta&=58.69005 .
 \end{aligned}
$$
Then $\rho-\delta=264.92372$ and the threshold in (1) is $237.969593887\ldots$. The positive margin warrants the proof. Multiplying by the common clearing factor for integer values and by $(dN)!$ clears the coefficients. For every nonzero polynomial take them in ascending powers, divide by their positive gcd and choose the leading coefficient positive. This operation can only improve the upper bound. The bounds below apply to the cleared polynomials before division by the gcd.

**Controls.** The [replay](replay.py) evaluates the rate from [Litsey v7, Proposition 2.2 and §8](https://hexagonmath.org/pdf/2610.00187v7) as $53\cdot278.376313578/(54.68745-4\cdot53\cdot 0.00000029)=269.78696586\ldots$. The corresponding [G239, §§2–3, 8][paper] threshold is $238.97906222\ldots$ at stride four. G239 Remark 1.2 reports $238.5225$ at stride 32, separately from its formal proof. The conditional [stride-four alternation proposal][alt] has threshold $238.44868378\ldots$. The [conditional stride-128 proposal][stride] gives $237.976365402\ldots$ for this same design. Here we prove the three additional inputs, including simultaneous control of the two-variable kernel and of the deleted minors. We also enlarge the domain for the column estimate using a conformal map, reducing $F$ from $0.1208$ to $0.11913$.

The [finite displays](output.txt) below use the Gaussian product of §5 with $k=l$ close to the maximizing point of the fine bound. Both columns on the right are logs divided by $N^2$. They show finite corrections to the cost and coefficient clearing. They omit the other lower-order terms in the proof. The proof bounds all $k,l$.

| $N$ | $k$ | Gaussian product | $(dN)!$ |
| ---: | ---: | ---: | ---: |
| 4096 | 447 | 0.11949281 | 0.14521815 |
| 16384 | 1787 | 0.11920938 | 0.04076514 |
| 65536 | 7150 | 0.11912485 | 0.01130645 |

## 2. Pencil and proof structure

We use the construction of [OpenAI, §2][oai] at `adc7f1241b42e322a6451854ab7e4b4c146bf78a` and the method of [Sean Litsey, G239][paper] at `e0600b0eb920c02237c14515057b77f2638423e8`. We give proofs for the inputs used here. Source statements were checked for comparison. This argument is a mathematical manuscript with exact computer-assisted bounds. It has no independent review or Lean build.

Set $L=n+b+q$, $C=L+g$, $H=C+h$, $A_0=b+q+2g$. For $0\le i,j<n$, put $d_i=|i-g|$ and
$$
 P_i(t)=(1-t)^h t^{C-1}T_{d_i}(1/t),\qquad
 D_i(t)=(1-t)^h t^{C-1}\operatorname{sgn}(i-g)U_{d_i-1}(1/t).
$$
Here $T,U$ are Chebyshev polynomials of first and second kind, $U_{-1}=0$. For $B_j(s)=s^{b+j}(1-s)^q$ the matrix at $G$ is
$$
 \mathcal A(G)_{ij}
 =\int_{-1}^1\int_0^1
  \left(\frac{|t|P_i(t)}{\sqrt{1-t^2}}-\frac32{\bf1}_{t>0}D_i(t)\right)
       \frac{B_j(s)}{1-ts}\,ds\,dt .
$$
Use the rational affine continuation $\mathcal A(X)=\mathcal A(G)+(X-G)L_X$ with
$$
 (L_X)_{ij}=4[t^0]\frac{P_i(1/t) B_j(t)}{\sqrt{1-t^2}} .
$$
Indeed for $w=t/(1+\sqrt{1-t^2})$,
$tP_i/\sqrt{1-t^2}-D_i=t^C(1-t)^hw^{i-g}/\sqrt{1-t^2}=O(t^L)$.
The contact removes the $\pi^2$ term through raw column $L-1$ as in [OpenAI, Proposition 2.1][oai], by [the moment calculation, §1](digits.md). The remaining $G$ coefficient of a monomial $t^a s^u$ in the first moment is $4[t^{a-u}]\left(1-t^2\right)^{-1/2}$, giving the displayed slope. The formula is the same as [(3) of the corank proposal][rank].

Subtract row $g+j$ from row $g-j$ for $1\le j\le g$ by a matrix $U_0$ of determinant one. For increasing sets $I\subset\{g,\ldots,n-1\}$ and $J\subset\{0,\ldots,n-1\}$, $|I|=|J|=e\le2$, use the family
$$
 P_{I,J}(X)=\det (U_0\mathcal A(X))_{I^c,J^c}\in\mathbb Q[X].
$$
The first $g$ rows have zero slope. Thus $\deg P_{I,J}\le n-g=dN$.

Three results enter the argument. We prove all three in this directory.

* **R, nonvanishing.** For each sufficiently large permitted $N$ and each rational $x$, some $P_{I,J}(x)\ne0$. The [rank proof](rank.md) gives this over $\mathbb C$ by a four-row Wronskian. It reproduces the argument of the [earlier rank proposal][rank], claim `DET-20261211.pencil-corank`, #134 at `c2e73f106b83c8d69d59efed4c7d51b232339f20`, with the conventions above. The undeleted determinant is allowed to vanish at $x$.
* **A, arithmetic.** The [arithmetic proof](arithmetic.md) gives a common coefficient multiplier of log at most $(\Lambda+o(1))N^2$ using [the local reductions](digits.md) and [the corank estimates](corank.md). It includes the effect of deleting arbitrary columns.
* **K, analytic estimates.** The [matrix argument](rh.md) gives the auxiliary estimates of §3 for [the certified curve](curve.md). The [compactness proof](compact.md) with [local bounds](local.md) supplies a common arc for all scales, offsets and both kernel arguments.

The preceding proposals #129, #134 and #135 are unreviewed comparisons. No proposed exponent or unreviewed result is a hypothesis here.

## 3. Analytic estimates needed on one arc

Use the auxiliary matrix $A(\alpha,\beta)$ of [G239 §5.1][paper]. It uses $t=2x/(1+x^2)$ with row density
$$
 w_{\alpha,\beta}(x)x^{i-g}(1-t)^ht^{C-1}\frac{4|x|}{(1+x^2)^2}\,dx,
 \qquad
 w_{\alpha,\beta}(x)=
 \begin{cases}
 1/2 &x<0,\\
 -\alpha\beta/4 &0<x<1,\\
 -\alpha/4 &x>1 ,
 \end{cases}
$$
against the same $\int_0^1 B_j(s)/(1-ts)\,ds$. This is affine separately in each auxiliary variable. On each branch the Jacobian gives $|t|\,|dt|/\sqrt{1-t^2}$. The negative branches average the reciprocal powers. The positive ones at $\alpha=1,\beta=-5$ combine them with weights $5/4,-1/4$, so $A(1,-5)=\mathcal A(G)$ entrywise.

Write $g_j$ for the functions of the curve, $\gamma=g/n$, $z_2=z+\sqrt{z-1}\sqrt{z+1}$ on the upper half-plane with the principal branches. Extend the real rates below by reflection.
$$
 \begin{aligned}
 r&=-58\Re g_4,&
 c_1&=58(\Re g_1-\gamma\log|z_2|),&
 c_2&=58(\Re g_2+\gamma\log|z_2|),\\
 c&=\max(c_1,c_2),&
 H_i(z)&=r(z)+c_i(z)+\frac{h+q}N\log|1-z|-\frac{H-b}N\log|z|.
 \end{aligned}
$$
For $\det A\ne0$, set
$$
 K_N(\xi,\zeta)=\sum_{j,i=0}^{n-1}\xi^j(A^{-1})_{ji}T_{|i-g|}(\zeta).
$$

**Result K.** For each fixed $\sigma>0$, there exists a closed arc of positive length of $|\alpha|=1$ that can depend on $\sigma$. For all sufficiently large integral scales $N/S$, uniformly on that arc and $|\beta|\le e^{-\sigma N}$, we have
$$
 \det A\ne0,\qquad |\det A|\le e^{(-D+o(1))N^2},
 \qquad
 |(\zeta-\xi)K_N(\xi,\zeta)|\le C_* e^{N(r(\xi)+c(\zeta))}.
 \tag{2}
$$
The last bound is for nonreal $\xi,\zeta$ on any fixed compact set avoiding the finitely many marked points of the curve. Its constant and first index can also depend on the compact set.

For the corresponding source estimates see [G239, Theorems 6.1 and 7.4(a)][paper], [`curve_estimates`][construction], [`numerator_bound`][num] and [the rate definitions][rates] at the pinned revision. In the integer design use index $j=N/S$, parameter $\sigma S$, and rate $S^2D$. The step inequalities on the common arc telescope up to the final size because the allowed $\beta$-disk only grows at earlier indices. The numerator estimate uses the same chart bounds on that arc. All large-index thresholds and implied constants may depend on $\sigma$, which is held fixed until §6. No uniformity as $\sigma\downarrow0$ is required. The design has $n\ge1$, $2g<n$, $b,q,h>0$, $C=n+b+q+g$. The certificate here verifies the curve conditions and rate. A decay statement for the scalar determinant alone would not supply (2).

On every fixed compact set, including all real points and the diagonal,
$$
 |K_N(\xi,\zeta)|\le e^{N(r(\xi)+c(\zeta)+o(1))}.
 \tag{3}
$$
In fact enlarge the set with room to spare. Remove small disjoint disks around the marked points. By continuity include the remaining real points in the numerator estimate. Fill each removed disk successively in each variable by the maximum modulus principle for the numerator polynomial. The loss in the exponent divided by $N$ can be made arbitrarily small by uniform continuity of the rates. Away from the diagonal divide by $|\zeta-\xi|$. In a small disk around $\xi$ in the second variable apply the maximum principle to $K_N$ using the preceding bound on the boundary. First choose the radii, then take a limsup, giving (3) uniformly.

## 4. Extracting and estimating a minor

Let $\Gamma$ be the upper cubic $z(t)$, $-1/2\le t\le1/2$, of [the certificate, §5](curve.md), followed by its reversed conjugate. Let $v(z)=(z^j)_{j=0}^{n-1}$, $t_*(z)=(T_{|i-g|}(z))_{i=0}^{n-1}$. The constant coefficient in §2 gives
$$
 L_X=\lambda_N\int_\Gamma t_*(z)v(z)^t s_N(z)\,dz,\qquad
 \lambda_N=\frac{4(-1)^h}{2\pi i},\qquad
 s_N(z)=\frac{(1-z)^{h+q}z^{-(H-b)}}{\sqrt{1-z^2}} .
$$
The square root is one at zero, with cuts outward from $\pm1$. The contour lies off the cuts and winds once positively around zero. Thus
$$
 |s_N(z)|e^{N(r(z)+c(z))}
 =e^{N\max_i H_i(z)}/|\sqrt{1-z^2}|.
 \tag{4}
$$

For $I=(i_1,\ldots,i_e)$ and $J=(j_1,\ldots,j_e)$ the coefficient of $u_1\cdots u_e$ in
$$
 \det\left(U_0 A+\omega U_0L_X+\sum_{a=1}^e u_a e_{i_a}e_{j_a}^t\right)
$$
equals $(-1)^{\sum I+\sum J}$ times the desired minor at the auxiliary weights. Indices start at zero. On the common arc divide by $\det A$ and use the expansion for a sum of rank-one matrices. The resulting coefficient is
$$
 \sum_{p=0}^{n-e}\frac{(\omega\lambda_N)^p}{p!}
  \int_{\Gamma^p}\mathcal B(\mathbf z)\prod_{i=1}^p s_N(z_i)\,dz_i .
 \tag{5}
$$
Here $\mathcal B$ is the determinant of the pairings $b^t(U_0 A)^{-1}a$. The first $p$ rows $b^t$ and columns $a$ are $v(z_i)^t,U_0 t_*(z_i)$, and the last $e$ are $e_{j_a}^t,e_{i_a}$ in order. This follows by Cauchy–Binet for finite sums and passage to Riemann integrals. The $p!$ removes the permutations of the integrated points.

To obtain this determinant start with
$$
 B(\boldsymbol\xi,\boldsymbol\zeta)=\det[K_N(\xi_i,\zeta_j)]_{i,j=1}^{p+e}.
$$
In each of the last $e$ row variables take the power coefficient of degree $j_a$ by circle integration on $|\xi|=1$. In each of the last $e$ column variables take the Chebyshev coefficient of degree $i_a-g$ on $[-1,1]$. This has norm at most two by cosine orthogonality. The extraction is exact since $K_N=v^t(U_0 A)^{-1}U_0 t_*$ and $U_0t_*$ is zero on the changed rows and has one copy each of degrees $0,\ldots,n-g-1$ on the rest. Set the first $p$ pairs equal to the integration points after the estimate below.

Write $I_*= [-0.18,0.18]$, and let $\mathcal U$ be the image of the unit disk under the conformal map $f$ of [the certificate, §6](curve.md). On its closure $c_1>c_2$ and it contains $z(I_*)$. Thus $c$ is harmonic on $\mathcal U$ and its reflection. The rate $r$ is harmonic on the complement of $[0.006,1]$ in the plane. Indeed the [curve verification](curve.md) gives $s_1>0.006$ and $y_4$ real on the real intervals outside $[s_1,s_2]$. By (C5) this gives harmonic reflection of $\Re g_4$. Continuity removes the finitely many exceptional points there. At infinity $r(z)=58\log|z|+O(1)$.

Map the slit sphere to the unit disk by $\phi$, choosing $|\phi|<1$ and $\phi(\infty)=0$ in
$$
 z=\frac{1+0.006}2+\frac{1-0.006}4(\phi+\phi^{-1}).
$$
For $q_D(u,v)=|(u-v)/(1-u\bar v)|$, use
$$
 q_r(z,z')=q_D(\phi(z),\phi(z')),\quad
 q_c(z,z')=q_D(f^{-1}(z),f^{-1}(z'))
$$
on $\mathcal U$, and use the conjugate map on the reflected domain. In (5) suppose $k,l$ of the $p$ variables are on the upper and lower copies of $I_*$ respectively. Order their indices first. The determinant bound from (3) improves to
$$
\begin{aligned}
 |B| \le{}& (p+e)!\exp\!\left(N\sum_{i=1}^{p+e}(r(\xi_i)+c(\zeta_i))+N(p+e)o(1)\right)\\
 &{}\cdot\prod_{j<i\le k+l}q_r(\xi_i,\xi_j)
 \prod_{\substack{j<i\le k+l\\\mathrm{same\ copy}}}q_c(\zeta_i,\zeta_j)
\end{aligned}
\tag{6}
$$
when the first $k+l$ row and column variables are on their assigned arcs, still independent.

Start with every coordinate on the compact union of $\Gamma$, the slit, the closures of both conformal images, the unit circle and $[-1,1]$. In $\xi_i$, divide by the disk factors $(\phi(\xi_i)-\phi(\xi_j))/(1-\phi(\xi_i)\overline{\phi(\xi_j)})$ for $j<i$. The poles are removable by alternation for distinct earlier variables. Subtract $Nr(\xi_i)$ from the log modulus of the quotient. The result is subharmonic through infinity by removable extension, since the degree is at most $n-1$, earlier images are nonzero and $Nr=n\log|z|+O_N(1)$. The boundary factors have modulus one. All other bounds are independent of $\xi_i$. The maximum principle therefore gives the row factors successively. Apply the same argument in the $\zeta_i$ variables using the two inverse conformal maps, retaining all row factors since they are independent of these variables. Repeated points give zero directly. The fixed final pairs used in the coefficient extractions cost at most $2^e e^{O(N)}$ by compactness. The error $N(p+e)o(1)=o(N^2)$ is uniform.

## 5. Gaussian cost

Put $M=H_1(z(0))<\rho$, $v(t)=t+t^2/3$. The [certificate, §§5–7](curve.md) proves $\max_i H_i\le M-\delta$ outside the two critical arcs and $\max_i H_i\le M-53.5v^2$ on them. For $T=v(t)^2+v(u)^2$ it gives
$$
 \begin{aligned}
 (q_r q_c)(z(t),z(u))&\le |v(t)-v(u)|^2\min(0.82,0.300 e^{20T}),\\
 q_r(z(t),\overline{z(u)})&\le\min(0.29,0.211 e^{14T}).
 \end{aligned}
$$
Take $|\omega|\le e^{-(\rho-\delta)N}$, $x=k/N$, $y=l/N$. With the first constants use $(A,C_*,a_x,a_y)=(0.82,0.29,53.5,53.5)$. On the square $0\le x,y\le1/5$ use the second constants with
$$
 A=0.300,\quad C_*=0.211,\quad
 a_x=53.5-20x-14y,\qquad a_y=53.5-20y-14x.
$$
The extra exponent for one upper point is $(20(k-1)+14l)v^2$, and the lower one has $k,l$ interchanged. This accounts for the two Gaussian coefficients.

Apply (4)–(6). The quotient $(p+e)!/p!$ is at most $(n+1)^2$. The lengths, scalars, inverse square roots, choices of portions and Jacobians of $t\mapsto v$ ($v'\ge0.88$) cost $e^{O(N)}$ in total. Extend the Gaussian integrals to the real line. Up to a factor $e^{o(N^2)}$, (5) is bounded by the maximum over the counts of
$$
 e^{\delta N(k+l)} A^{\binom k2+\binom l2} C_*^{kl} J_k(a_x)J_l(a_y),\quad
 J_k(a)=\pi^{k/2}(aN)^{-k^2/2}2^{-k(k-1)/2}\prod_{j=1}^k j! .
$$
Indeed $J_k$ integrates $e^{-aN\sum v_i^2}\prod_{j<i}(v_i-v_j)^2$. Scale to $aN=1$ and replace the monomials in the Vandermonde by monic polynomials $(-2)^{-j}e^{s^2}(d/ds)^je^{-s^2}$. Integration by parts gives orthogonality to lower powers and squared norms $\sqrt\pi\,j!/2^j$. Expanding the square now gives $k!$ times their product.

Using $\sum_{j\le k}\log j!=\frac12 k^2\log k-\frac34 k^2+O(k\log(k+1))$ by integral comparison, the normalized log bound is, uniformly up to $o(1)$,
$$
 \mathcal F(x,y)=\delta(x+y)+f(x,a_x)+f(y,a_y)+xy\log C_*,
 \quad f(x,a)=x^2\left(\tfrac12\log\frac{Ax}{2a}-\tfrac34\right)
$$
with $f(0,a)=0$. For the coarse constants $f''(x)=\log(Ax/(2a))<0$ on $(0,58]$, and $\partial_x\mathcal F(1/5,0)<0$. Outside the small square reduce the large coordinates to $1/5$ and by symmetry bound on $x=1/5$, $0\le y\le1/5$. The tangent at $y=0.112$ gives $\mathcal F<0.11781$.

On the small square $a_x,a_y\ge46.7$. The diagonal second derivative in $x$ is
$$
 \log\frac{Ax}{2a_x}+\frac{40x}{a_x}+
 \frac{200x^2}{a_x^2}+\frac{98y^2}{a_y^2}<-6.
$$
The mixed derivative is $\log C_*+14(x/a_x+y/a_y)+140(x^2/a_x^2+y^2/a_y^2)$, of absolute value less than two. Thus $\mathcal F$ is concave and symmetric, with maximum on the diagonal by averaging. Its restriction there is
$$
 2\delta t+t^2\left(\log\frac{AC_*t}{2(53.5-34t)}-\tfrac32\right).
$$
The tangent at $t=0.1091$ bounds it above by $0.11913$ throughout $[0,1/5]$. Continuity covers the boundary. Both tangent tests in [the replay](replay.py) use rational enclosures of logarithms by the odd series for $2\operatorname{atanh}$ after power-of-two scaling.

## 6. Return to rational inputs

Multiplying the bound from §5 by $|\det A|$ in (2) gives exponent $-D+F$ on the common arc. At $\beta=-5$ reverse the polynomial of degree at most $n$ in $\beta$, giving a multiplier at most $(5e^{\sigma N})^n$ relative to its maximum on the small disk. Interpolate at $\alpha=1$ using $n+1$ equally spaced angles on a subarc of length $0<L_0\le\pi$. Pairwise distances between nodes are at least $2L_0|i-j|/(\pi n)$, so the sum of absolute interpolation weights is at most $(\pi n/L_0)^n 2^n/n!=e^{O_\sigma(N)}$. Taking the limsup then letting $\sigma\downarrow0$ removes the cost $58\sigma N^2$. Consequently, uniformly for the allowed deletions,
$$
 \sup_{|X-G|\le e^{-(\rho-\delta)N}} |P_{I,J}(X)|
 \le \exp((-D+F+o(1))N^2).
$$

For any $\mu$ satisfying (1), choose constants $d/\eta<u_1<u_2<\mu/(\rho-\delta)$. For every sufficiently large $b'$ a multiple of $128$ lies in $[u_1\log b',u_2\log b']$. If $|G-a/b'|\le(b')^{-\mu}$, take that size and choose a nonzero evaluation by R. After clearing by A and [the arithmetic calculation](arithmetic.md), take the primitive polynomial and multiply its value by $(b')^{dN}$. The resulting nonzero integer has modulus at most
$$
 \exp((d/u_1-\eta+o(1))N^2),
$$
tending to zero. This contradiction proves the theorem.

## 7. What this bounds for higher degrees

For a nonzero minor let $P(X)=\sum_{j=0}^m a_j X^j$ denote its
primitive polynomial, with $(a_0,\ldots,a_m)$ in ascending powers,
positive leading coefficient, $m\le dN$, $H(P)=\max_j |a_j|$ and
$\|P\|_1=\sum_j |a_j|$. The preceding proof gives the uniform estimates
$$
 |P(G)|\le e^{(-\eta+o(1))N^2},\qquad
 H(P)\le\|P\|_1\le e^{(13907.75731375+o(1))N^2}.
$$
Indeed apply Cauchy's estimate on the disk in §6 after clearing,
then expand each $(X-G)^j$ at cost $(1+G)^j\le 2^j$. For any
specific instance and $J\ge1$ the rational sum
$G_J=\sum_{k=0}^{J-1}(-1)^k/(2k+1)^2$ yields the interval
$$
 P(G_J)-\frac{m\|P\|_1}{(2J+1)^2}\ \le P(G)\le\
 P(G_J)+\frac{m\|P\|_1}{(2J+1)^2}
$$
by the alternating series bound and the derivative bound on $[0,1]$.
An interval containing zero is unresolved. No finite evaluation is
needed to choose the minor in §6. For an input of algebraic degree
two, paying even one further coefficient norm from these estimates
leaves the **upper** log bound $13849.06726375N^2+o(N^2)$.
Thus the estimate used here does not establish the decay needed
for a quadratic exclusion.

[stride]: https://github.com/alephnan/CatalanTranscendence/blob/a0f72203e4a8281e163a7b84456b37c3e979a5d2/approaches/determinants/work/DET-proposal-alephnan-20261211-stride/proof.md
[paper]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
[oai]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex
[construction]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Decay/Machine/RH/Solves/Construction.lean
[num]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Decay/Machine/RH/Solves/Kernel/Numerator.lean
[rates]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/lean-4.37/CatalanCore/Uniform/Decay/Machine/RH/Solves/Kernel/Rates.lean
[rank]: https://github.com/alephnan/CatalanTranscendence/blob/c2e73f106b83c8d69d59efed4c7d51b232339f20/approaches/determinants/work/DET-proposal-alephnan-20261211-pencil-corank/proof.md
[alt]: https://github.com/alephnan/CatalanTranscendence/blob/4d9d4c30f5474c8a1ab510f1489a34d1b778d348/approaches/determinants/work/DET-proposal-alephnan-20261211-exponent/proof.md
