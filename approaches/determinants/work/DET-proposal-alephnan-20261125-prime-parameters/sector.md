# A sign-definite sector of the actual real integral

Use the shapes $n,b,q,g,h$ and derived sizes $L,C,H,A,d$ in the [parameter bounds](envelope.md). At $G=\beta(2)$ let $\mathcal I_N^{\rm abs}$ be the double Andréief integral for $|\Delta_N(G)|$ with the absolute value taken inside the *original* integral and with its factor $(n_N!)^{-2}$. The inequalities below constrain every upper estimate obtained from this same absolute integral, even if the estimates of its logarithmic energy are optimized again at the new shape.

## An exact positive product

**Theorem 4, proved here.** Fix a sector with exactly $d_N$ negative row nodes $-x_i$ and $g_N$ positive row nodes $y_j$, and let $s_k$ be the $n_N$ column nodes. Its integrand has constant sign. Apart from the factorial and the positive constant $3^{g_N}2^{\binom{d_N-1}2+\binom{g_N}2}$, its absolute value against Lebesgue measure on $(0,1)^{2n_N}$ is

$$
 \frac{V(x)^2V(y)^2V(s)^2\prod_{i,j}(x_i+y_j)}
      {\prod_{i,k}(1+x_i s_k)\prod_{j,k}(1-y_j s_k)}
 \prod_i\frac{x_i^{A_N+1}(1+x_i)^{h_N}}{\sqrt{1-x_i^2}}
 \prod_j y_j^{L_N}(1-y_j)^{h_N}
 \prod_k s_k^{b_N}(1-s_k)^{q_N}.                                      \tag{6}
$$

Here $V(z)=\prod_{i<j}(z_j-z_i)$ and an empty product equals one. The formula concerns an actual nonzero part of the real integral at $G$. Signs across sectors with different numbers of positive nodes are not prescribed by (6).

The row indexed $g_N+j$ in the source has first-kind component $(1-t)^{h_N}t^{C_N-1} T_j(1/t)$ and companion component $(1-t)^{h_N}t^{C_N-1}U_{j-1}(1/t)$. Its real functional is the first component times $|t|/\sqrt{1-t^2}$ on both halves, minus $3/2$ times the companion on $t>0$. Replace the $g_N-j$ rows by their differences with the $g_N+j$ rows, $1\le j\le g_N$. The differences are pure companion rows, vanish at the negative nodes, and acquire scalar $3$ at the positive nodes. With exactly $g_N$ positive nodes the row evaluation matrix is block triangular. The first-kind degrees $0,\ldots,d_N-1$ on the negative nodes give a Vandermonde in $-1/x_i$. The pure second-kind degrees $0,\ldots,g_N-1$ on the positive nodes give a Vandermonde in $1/y_j$. Their leading coefficients give the displayed power of two. The middle determinant in Andréief is $V(t)V(s)/\prod_{i,k}(1-t_i s_k)$, and the column determinant contributes $V(s)\prod_k s_k^{b_N}(1-s_k)^{q_N}$. Substituting $t=(-x,y)$ gives (6), including the exponents $C_N-d_N+1=A_N+1$ and $C_N-g_N=L_N$. [Pinned original mixed moments and row definitions](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex) · [Pinned double Andréief formula, Lemma 5.5 in v7](https://github.com/slitsey/catalan-irrationality-measure/blob/1afb01bed3b3cc15af87dd75456210b39711f364/paper/sec5.tex)

The sign restriction matters in this same family. At $n_N=4,g_N=1,b_N=q_N=h_N=1$, use $t=2w/(1+w^2)$. Remove the common row-node prefactor $|t|(1-t)^{h_N}t^{C_N-1}/\sqrt{1-t^2}$. The entries for column node $w$ and row $j=r-g_N$ become $(w^j+w^{-j})/2$ at negative $w$ and $(5w^j-w^{-j})/4$ at positive $w$. For the ordered node sets $(-1/3,1/3,3/5,2/3)$ and $(-1/3,1/5,1/2,2/3)$ the resulting row determinants are respectively $-1/30$ and $7/2$. The other factors have the same sign. Thus even the sector with three positive nodes in this one genuine mixed example admits both signs. The replay checks both exact determinants.

For any nondegenerate closed intervals $X,Y,S\subset[0,1]$ write $|Z|$ for the length, $m_Z$ for the midpoint and

$$
 k([u,v])=\left(\frac{\sqrt u+\sqrt v}{2}\right)^2,\qquad
 z_0=\tfrac12(d^2+g^2)\log2 .
$$

Thus $k(1+X)$ and $k(1-Y)$ are computed on the shifted or reflected intervals. Define

$$
\begin{aligned}
 E(X,Y,S)={}& z_0+d^2\log(|X|/4)+g^2\log(|Y|/4)+n^2\log(|S|/4)\\
 &+d A\log k(X)+d h\log k(1+X)+g L\log k(Y)+g h\log k(1-Y)\\
 &+n b\log k(S)+n q\log k(1-S)+d g\log(k(X)+k(Y))\\
 &-d n\log(1+m_Xm_S)-g n\log(1-m_Ym_S).
\end{aligned}                                                            \tag{7}
$$

Then the following lower bound holds for all shapes and all trial intervals,

$$
 \liminf_N N^{-2}\log\mathcal I_N^{\rm abs}\ \ge\ E(X,Y,S).              \tag{8}
$$

Indeed, integrate (6) against independent arcsine point distributions on the three chosen intervals and apply Jensen's inequality to the whole positive integral, including the density change from Lebesgue measure. For the arcsine probability on $Z=[u,v]$, the expected $\log x$ is $\log k(Z)$ and the expected $\log|x-x'|$ at independent points is $\log(|Z|/4)$. Both follow from $x=(u+v)/2+((v-u)/2)\cos\phi$ with uniform $\phi\in[0,\pi]$. For example the first mean is $\log((a+\sqrt{a^2-b^2})/2)$ with $a=(u+v)/2,b=(v-u)/2$, and the second follows from the sine product for $\cos\phi-\cos\psi$. These formulas extend to endpoints touching $0$ or $1$ by integrability of the logarithm. The density change, the extra $x/\sqrt{1-x^2}$ and the factorial cost $O(N\log N)$. For the mixed row interaction, convexity of $(v,w)\mapsto\log(e^v+e^w)$ gives $\mathbb E\log(x+y)\ge\log(k(X)+k(Y))$. The other two mixed terms follow by convexity of $-\log(1+u)$ and $-\log(1-u)$ and independence of the samples. This proves (8).

## What an absolute estimate can achieve

Let $K_N=d_N!D_N$ be a chosen clearing, with $\underline\lambda=\liminf N^{-2}\log K_N$. For a fixed hypothetical quadratic polynomial of $G$, bounding its other conjugate by (1), the real value by the absolute integral, and retaining the whole clearing gives a normalized log upper bound with coefficient at least

$$
 2\underline\lambda+W+\sup_{X,Y,S}E(X,Y,S).                            \tag{9}
$$

This lower bound is on the *method's upper bound*. To see the normalization directly, write $C_N^{\rm pol}$ for the positive content of $K_N\Delta_N$. The quadratic resultant in absolute value contains $(K_N/C_N^{\rm pol})^2|\Delta_N(G)\Delta_N(G')|$ times the leading coefficient of the quadratic to a power $O(N)$. In (9) the full clearing is used and $W$ is the specific valid global upper bound (1). A positive value of (9) excludes a negative exponent from those inputs, even if the real absolute integral is evaluated exactly. Proving a stronger signed estimate, a sharper conjugate height, or sufficiently large primitive content can change the conclusion. Nonzero resultants at varied prime shapes would additionally require a separate nonvanishing proof.

**Corollary 5, proved here.** At the published proportions, the degree-two coefficient in (9) is greater than **161**, even after waiving the dyadic cost and allowing the largest possible corank at every prime in the entire support of v7's certified corank bounds. In fact

$$
 \begin{gathered}
 X=[1/16,1],\qquad Y=[9/10,99/100],\qquad S=[1/64,511/512],\\
 -10308.133<E(X,Y,S)<-10308.132,\qquad
 911.785<W<911.786,\\
 \int F=24733/4,\qquad
 \underline\lambda\ge24733/4-58(53/2-16/7)=133807/28 .
 \end{gathered}                                                          \tag{10}
$$

The last line is an odd-prime lower bound for the specific construction, using $\nu^*_N\le n_N$ on its support $(16N/7,53N/2]$ and zero outside. Combining (10) gives $161.2960\ldots$. With the specified dyadic exponent included one may add $2(2673/8)\log2$. [Pinned certificate for v7's odd-prime lower bound](https://github.com/alephnan/CatalanTranscendence/blob/a4a3c9d430eb24e580ad58548a143f025f839468/approaches/determinants/work/DET-proposal-alephnan-20261125-prime-norm/deeper-residues.md) · [Litsey v7, Theorem 4.10 and corank support](https://github.com/slitsey/catalan-irrationality-measure/blob/1afb01bed3b3cc15af87dd75456210b39711f364/paper/sec4.tex)

For a stronger bound with the same intervals, condition on $x$ before applying convexity in $\log y$ to $\log(x+y)$. The resulting exact arcsine mean is $\log k(X+k(Y))$. Condition on $s$ for each denominator and apply convexity in $x$ or $y$. Their lower bounds become $-\log k(1+m_X S)$ and $-\log k(1-m_Y S)$. In each expression the affine image of an interval has its endpoints ordered. These three improvements raise the right side of (9) to **more than $306.314$**, still with the dyadic contribution removed and maximal corank over the source band. The coarser symmetric estimates in (7) suffice for the full parameter cover.

The same obstruction holds under simultaneous changes of **all five** proportions by at most $\delta=1/100$ from $(58,9,3,5,3)$, in either direction. Here the clearing uses the source pole counts at the changed shape and either no corank savings, or any proved savings of total asymptotic log weight at most $n(53/2-16/7)$ in units of $N^2$. In particular the latter condition holds for arbitrary corank allowances supported on any fixed finite union of intervals of total length at most $53/2-16/7$ in $\ell/N$. This statement does not assign v7's specific nonzero rank bounds to a changed pencil.

Here are exact bounds for the box verification. Divide $[0,78]$ into portions where both $F$ and the vertex's $F_*$ use their first formula or both use their second. In the first case $|F-F_*|\le12\delta$. In the second case the changes in $(t,u,T,S,R,E)$ are at most $(3,5,5,8,15,8)\delta$, so $|F-F_*|\le43\delta$. The switching segment has length at most $5\delta/2$ and a possibly missing tail has length at most $5\delta$. Using $0\le F_*\le116$ there gives $\int F\ge24733/4-4224\delta$. To bound $W$ from below, $I_a(v)$ increases in both variables by convexity and the formula for its derivative, $B(L,h)$ increases in its arguments, and $J(L,h,g)$ increases with $L,g$ and decreases with $h$. The last assertion follows from $\partial_h[B(L+h+x,x)-B(h,x)]=\log(1+x/(L+h+x))-\log(1+x/h)\le0$. Thus only scalar endpoints are needed. The [exact replay](replay.py) encloses (7) on the box and combines all three bounds at the changed shape; the resulting coefficient is greater than **63**.

**Corollary 6, proved here.** For *every* admissible $n,g$ and positive $b,q,h$ with $b+q+h\ge18n$, the coefficient from the absolute real integral, (1) and the odd pole/corank clearing remains greater than $0.14n^2$. Here one may grant maximal corank $n_N$ at **every prime** and remove the complete dyadic cost.

Take $X=Y=[9/16,1]$, $S=[9/25,16/25]$, for which $\log k(X)=2\log(7/8)>-0.27$, $\log k(S)=\log k(1-S)=2\log(7/10)>-0.72$, $\log k(1-Y)=\log(7/64)$ and $\log k(1+X)\ge\log(25/16)$. Since $g\le n/2$, the $h$-contribution in (7) is greater than $-0.89nh$. The portion of the $A,L$ weights independent of $b+q$ is $(2dg+gn)\log k(X)\ge-0.27n^2$. Also $\log(|X|/4)>-2.22$, $\log(|S|/4)>-2.67$, $d^2+g^2\le n^2$ and $\log(1+m_Xm_S)=\log(89/64)<0.34$. The remaining interactions and $z_0$ are nonnegative because $k(X)+k(Y)>1$. Therefore

$$
 E(X,Y,S)\ge-5.50n^2-0.99n(b+q)-0.89nh.
$$

Equation (2) gives $W\ge-0.694nH\ge-1.041n^2-0.694n(b+q+h)$. By (3) the doubled odd-prime cost is at least $2nH-n^2\ge n^2+2n(b+q+h)$. Adding yields

$$
 2\underline\lambda+W+E
 \ge -5.541n^2+0.316n(b+q)+0.416nh\ \ge\ 0.147n^2 .
$$

Thus large external weights in any proportions encounter this limitation even if the real analysis and first-rank corrections are optimized. For bounded intermediate shapes, [Theorem 7](global.md) covers the odd-pole count alone. The effect of larger corank savings at those shapes, stronger valuations, signed cancellation and actual polynomial content remains open.
