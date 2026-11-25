# Simultaneous contacts at independently prescribed values

Let $G=\beta(2)$ be the actual endpoint of the real Catalan germ. No arithmetic hypothesis on $G$ is made in the construction below. A *center* here is an initial Catalan coordinate at $u=1$ for the same differential system, with a free arctangent coordinate. Different centers are values at the same parameter point.

Fix a reference integer $d\ge1$. Put $H_s=\sum_{j=1}^s1/j$, $N_s=\binom{s+3}{3}$,
$$
 B_s=32(\log64+4H_s)+8\log2,\quad b_s=B_s/(N_s-8),\quad h_s=2b_s,
 \qquad V_s=\log192+2H_s.
$$
Select either one of the two rates from [PR #56, contact theorem](https://github.com/alephnan/CatalanTranscendence/blob/922b805a5817f220b50475f94ef28e9d5e6794b8/approaches/periods/work/PER-proposal-alephnan-20261124-swept-contacts/contact.md):
$$
 \tau_s=1/[4(U_sV_s+\log20)],\qquad
 U_s=d\{1+2^{41}(ds+1)(1+\log(ds+1))\}
 \quad\text{or}\quad U_s=d(1+4ds).
$$
The smaller contact has $s\tau_s\asymp_d(\log s)^{-2}$, the larger one $s\tau_s\asymp_d(\log s)^{-1}$. For each $s$ choose a finite nonempty collection of algebraic numbers $\mathcal A_s$ with pairwise distinct minimal polynomials, and write $D_s=\sum_{\alpha\in\mathcal A_s}[\mathbb Q(\alpha):\mathbb Q]$. The list and its heights may depend on $s$. Require $D_s s\tau_s\to0$ as $s\to\infty$. Thus total degree $o((\log s)^2)$ is permitted at the smaller rate and $o(\log s)$ at the larger one. One can, for example, prescribe the first $\lfloor\sqrt{\log s}\rfloor$ distinct positive integers even at the larger rate.

**Theorem.** For all sufficiently large fixed $s$ and every sufficiently large $n$ there is $E\in\mathbb Z[y,X,Z,K]$ of $y$-degree at most $n$, total functional degree at most $s$, centered height at most $\exp(h_s n)$ and nonzero endpoint. It has order at least $8n$ on the actual rational Taylor germ at $u=0$. For every $\alpha\in\mathcal A_s$ it also has order at least $\lfloor\tau_s n\rfloor+1$ on the horizontal solution at $u=1$ with initial values $(\alpha,Y,0)$, identically in $Y$. There is a **single** non-parameter irreducible factor $F$ in $E$, with multiplicity one and with geometrically irreducible generic functional fiber. It carries all the prescribed terminal contacts. At the source there is an integer $N$ with
$$
 7n\le N\le 8n,\quad \operatorname{ord}_{u=0}F(y,f,j,k)\ge N,
 \quad 6\deg_y F<N,\quad m(F)< h_s N .                            \tag{4}
$$
Here $F$ has primitive integer coefficients and $m$ is logarithmic Mahler measure in all variables. The specialized endpoint of $F$ has the form $J(P)B$ up to a rational scalar, with $B$ geometrically irreducible and coprime to $J(P)$ for the seed $P$ in the construction.

In particular both signed graph factors for every prescribed center occur in $F(0,X,Z,K)$, to a growing power. With $c=-1/32$ let $A_\alpha$ be its primitive positive-leading minimal polynomial. Set
$$
 t_s=\frac{\tau_s}{16s(V_s+2)},\qquad e_s=1+\left\lfloor\frac{t_s}{4h_s}\right\rfloor .
$$
Then, up to a rational scalar, $J(P)$ contains
$$
 \prod_{\alpha\in\mathcal A_s}\ \prod_{\chi=\pm1}
 A_\alpha(X-2ZK/c+\chi K^2/c^2)^{e_s}.                           \tag{5}
$$
All these factors are distinct. The two signs give different $X^{d_\alpha-1}$ coefficients. Across distinct centers, evaluation at $Z=K=0$ distinguishes the minimal polynomials. In the order above, $e_s\asymp_d s/(\log s)^4$ or $s/(\log s)^3$. At the larger rate these artificial contacts are obtained at **every** sufficiently large $n$. The conditional arithmetic theorem for the actual $G$ only gave this larger rate along a common unbounded subsequence. Equation (5) has total degree $4D_s e_s$ and $X$-degree $2D_s e_s$.

## Producing the seed with room to differentiate

Put $b=s-1$ and reserve $3b$ parameter degrees. Choose positive integers $s_0+s_1=b$ with $s_1$ nearest to $\theta s$, where $\theta=(D_s s\tau_s)^{1/3}$. Thus $\theta\to0$ and $\theta s\to\infty$. Fix $s$ before choosing $n$. Set $T=\lfloor\tau_s n\rfloor+b+1$ and allow degree $n-3b-T$ for an origin factor $P_0$. Impose $8n$ rows of matching there. For a terminal factor $P_1$ allow degree $T$ and require $2T$ rows at each of the prescribed centers. The counting estimates in [PR #56, two-center construction](https://github.com/alephnan/CatalanTranscendence/blob/922b805a5817f220b50475f94ef28e9d5e6794b8/approaches/periods/work/PER-proposal-alephnan-20261124-swept-contacts/two-centers.md) apply with these changes. Here are the dimensions and denominators needed to verify the extension.

The origin factor has $(n-3b-T+1)N_{s_0}$ integer coefficients. The row with index $w<8n$ has a clearing and a coefficient bound of logarithm at most $(n-3b-T)\log2+(\log64+4H_{s_0})w+o_s(n)$. At each center the $w$th terminal row is a polynomial of degree at most $s_1$ in $Y$. Its coefficients belong to $\mathbb Q(\alpha)$ with a fixed denominator times the common rational Taylor clearing from #56. Taking an integral basis of each of these fields gives at most $D_s(s_1+1)$ ordinary integer equations per order. No disjointness of the fields is needed. Their coefficient log-height is at most $V_{s_1}w+o_{s,\mathcal A_s}(n)$ uniformly through $w<2T$. The terminal factor has $(T+1)N_{s_1}$ unknowns.

Compare an integer input box of side $\lfloor e^{g n}\rfloor$ with the product of the ranges of the cleared rows. The respective sufficient strict thresholds for a collision are
$$
 g>b_0'=\frac{32(\log64+4H_{s_0})+8(1-\tau_s)\log2}
              {(1-\tau_s)N_{s_0}-8},\qquad
 g>b_1'=\frac{2D_s(s_1+1)V_{s_1}\tau_s}{N_{s_1}-2D_s(s_1+1)}.
$$
The bounded degree reservations and the additive $b+1$ do not affect the limits in $n$. Both denominators are positive for large $s$. In particular $D_s=o(1/(s\tau_s))=O_d((\log s)^2)$ and $s_1^2\gg D_s$. The differences of inputs give nonzero forms. Divide $P_0$ by its largest power of $y$ without losing its source contact. Divide $P_1$ by its largest power of $y$, of order at most $T$, retaining at least $T$ rows at every center. Both now have nonzero endpoint and the division only shifts centered coefficients. The product $P=P_0P_1$ has the two promised jet properties, degrees at most $(n-3b,b)$ and nonzero endpoint.

Indeed $b_0'/b_s\le1+O(\theta+\tau_s+1/s)$ and $b_1'/b_s\ll D_s s\tau_s/\theta^2=\theta$, with constants independent of the list. The estimates follow from $N_m\asymp m^3$, $V_{s_1}\ll B_s$ and the bounds on $D_s,s_1$ above. Thus both strict box margins and the polynomial convolution factor in $n$ fit below $3b_s/2$ for all sufficiently large fixed $s$ and large $n$. Apply the [pencil theorem](pencil.md) to $P$. Its extra height is $\exp(o_s(n))$, its $b$ differentiations fit the reserved terminal rows, and its new degrees fit $(n,s)$. This proves the bounds for $E$.

Write $E=c_n(y)F$ with $c_n$ integral after choosing the primitive integer $F$. Its endpoint is nonzero, so $c_n(0)\ne0$. Write $k=\deg c_n$ and $k_0=\operatorname{ord}_{u=0}c_n(u-1)\le k\le n$. Choose $N=8n-k_0$. Then $N\ge7n$ and $6\deg_y F\le6(n-k)<8n-k_0$. Mahler measure is additive and is nonnegative on a nonzero integer polynomial. The coefficient Euclidean norm bounds $\exp(m(E))$. Consequently $m(F)\le h_sn+O_s(\log(n+1))<h_sN$. The origin has a nonzero scalar germ by the functional independence proved for these three functions in #56. This verifies (4) with the same height statistic used in its single-factor result.

## Applying the prime returns and isolating the remaining arithmetic question

Since $h_s<\tau_s/(16s)$ for large $s$, the two signed prime returns from [PR #56, formulas R1–R4](https://github.com/alephnan/CatalanTranscendence/blob/922b805a5817f220b50475f94ef28e9d5e6794b8/approaches/periods/work/PER-proposal-alephnan-20261124-swept-contacts/return.md) apply to $E$ at each prescribed $\alpha$. Their input R1 is precisely its formal horizontal contact. Once that contact is given, the reductions and norm bounds use only algebraicity of the specified initial coordinate and the centered coefficient bound on $E$. They do not evaluate its formal arctangent variable at $\pi/4$. At each fixed $s$ the finite list of index thresholds can be combined. The return bounds therefore give (5) first in $E(0)$. Each signed graph factor has $X$-degree $d_\alpha$ and total degree $2d_\alpha$ over $\mathbb Q$. It separates into distinct simple conjugate components over $\mathbb C$. Each component in (5) has multiplicity $e_s\ge2$ for large $s$. In the decomposition $J(P)B$, geometric irreducibility and coprimality put every such power entirely in $J(P)$. The same endpoint factors occur in $F(0)$ since $c_n(0)\ne0$.

This yields a direct test on unrestricted **source-only** forms as well. For a fixed hypothetical degree $d$ choose $s$ sufficiently large for the all-index #56 powers to be at least two. If infinitely many $n$ admit a seed of degrees $(n-3(s-1),s-1)$, source order $8n$, nonzero endpoint, centered height $\le\exp((h_s-\epsilon)n)$ for a fixed $\epsilon>0$, and squarefree $J(P)$, that degree is excluded. The corresponding $E$ from the pencil theorem has squarefree endpoint and qualifies for the original #56 necessity theorem. Such seeds without the squarefree condition exist by the same origin count with $s_0=s-1$ and $T=0$. Conversely, a squarefree endpoint of a seed makes its own $J(P)$ squarefree because $J(P)\mid W$. The test allows heavily repeated endpoints when the horizontal derivatives remove those factors. Its infinite squarefree-gcd hypothesis at the actual Taylor origin is open. The simultaneous construction shows why global absolute irreducibility, the Mahler size and both prescribed contacts alone cannot supply it.
