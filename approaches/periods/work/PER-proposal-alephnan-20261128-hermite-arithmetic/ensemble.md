# The mixed determinant and its two measures

Let $F(z)=\sum_{k\ge0}(-1)^k u_k z^k$ with $u_k=(2k+1)^{-2}$, $v_k=\sum_{j=0}^k u_j u_{k-j}$ and $G=F(1)=L(2,\chi_{-4})$. Use the following identities from PR #38, equations (1)–(3) of its [weight calculation](../PER-proposal-alephnan-20261124-hermite-normality/weights.md). Set $I=(0,1)$, $E=(-\infty,0)\cup(1,\infty)$ and $M=\sum u_j$. With $w(x)=-(\log x)/(4\sqrt{x})$,
$$
 u_k=\int_I x^kw(x)\,dx,\qquad v_k=\int_I x^kh(x)w(x)\,dx,\qquad
 h(x)=x\int_E (x-t)^{-1}\,d\sigma(t).
$$
Here $d\sigma/dt=(4M/\pi)(-t)^{-1/2}$ on the left and $(\log t)/(2\sqrt{t})$ on the right. Both densities are positive. In particular $h$ is bounded on compact subintervals of $I$.

Put $N=2n+1$ and let $\mathcal M_n$ be the $N$ by $N+1$ rational matrix with rows $k=0,\ldots,2n$ and two blocks
$$
              u_{1+k+j},\qquad v_{1+k+j},\qquad j=0,\ldots,n.
$$
Write $D_n$ for the absolute determinant after dropping column $j=n$ of the second block. With $\Delta(x)=\prod_{i<j}(x_j-x_i)$, the odd alternant formula gives
$$
 D_n=\frac{1}{N!n!}\int_{I^N\times E^n}
 \frac{\Delta(x)^2\Delta(t)^2}{\prod_{i,j}|x_i-t_j|}
 \prod_i d\alpha(x_i)\prod_j |t_j|\,d\sigma(t_j),\qquad
 d\alpha=xw(x)\,dx. \tag{1}
$$
PR #38 proves the identity by multilinearity, the Cauchy–Vandermonde determinant, and symmetrization. Each exterior factor $t/\prod_{i=1}^N(x_i-t)$ has fixed sign because $N$ is odd. In particular $D_n>0$. We write $\mathbb P_n$ for the probability obtained by normalizing (1).

## 1. Compactifying the exterior integration

On the projective real line take coordinates $\theta=\arctan x\bmod\pi$ and distance $\delta(x,y)=|\sin(\theta_x-\theta_y)|$. For finite arguments put $b(x)=\sqrt{1+x^2}$. Then $|x-y|=b(x)b(y)\delta(x,y)$. In circular coordinates $\overline I$ and $\overline E$ are complementary closed arcs with two common endpoints. The exterior arc contains infinity in its interior.

The exponents of $b$ contributed by the products in (1) are $2(N-1)-n=3n$ for each inner particle and $2(n-1)-N=-3$ for each exterior particle. After the change the fixed measures are $\beta_1=\alpha$ and $\beta_2=|t|\,d\sigma(t)/b(t)^3$. Both have finite total mass. The product also includes $\prod_i b(x_i)^{3n}$. The same estimates below apply when the two counts are $2n+O(1),n+O(1)$, the exponent of $b(x_i)$ is $3n+O(1)$, and the leftover fixed positive weights obey the integrability conditions stated in the proof. We use only the explicit variants identified in the [applications](applications.md).

For positive measures $\mu,\nu$ of masses $2,1$ supported on the respective closed arcs put $K=-\log\delta$, $K_L=\min(K,L)$ and $I_L(\mu,\nu)=\iint K_L\,d\mu\,d\nu$. Consider
$$
 {\cal E}_L(\mu,\nu)=I_L(\mu,\mu)+I_L(\nu,\nu)-I_L(\mu,\nu)
                         -3\int\log b\,d\mu. \tag{2}
$$
In (2), $b$ is used only on the inner arc. This expression is continuous for weak convergence, also when the two masses vary over a bounded set. For all sufficiently large $L$, these functionals increase to a lower semicontinuous $\mathcal E$.

To verify the last assertion, take $u>0$ so small that the arcs of angular radius $\arcsin u$ about the two endpoints are disjoint and shorter than half either supporting arc. A pair of opposite species at distance $\delta<u$ lies in one such endpoint neighborhood. Any two points of the same species in its one-sided part are themselves at distance $\delta<u$. If the local masses there are $a_e,b_e$ at endpoint $e$, the mass of close opposite pairs is at most $\sum_e a_eb_e$, at most half the sum of the masses of close ordered same-species pairs. Integrate this inequality in $du/u$ using
$$
 (K-L)_+=\int_0^{e^{-L}}\mathbf1_{\{\delta<u\}}\,du/u.
$$
The energy increments are nonnegative and control at least half of the same-species increments. Thus $\mathcal E=+\infty$ when either self energy is infinite. At finite self energies the cross integral converges and $\mathcal E$ is (2) with $K$.

## 2. A concentration estimate at the two touching endpoints

Let the empirical measures be $\mu_n=n^{-1}\sum_i\delta_{x_i}$ and $\nu_n=n^{-1}\sum_j\delta_{t_j}$, where $\delta_s$ in this notation is a point mass. With the truncated kernels the logarithm of the density with respect to $\beta_1^{\otimes N}\beta_2^{\otimes n}$ is $-n^2\mathcal E_L(\mu_n,\nu_n)+(N+n)L$. The latter term restores the omitted self diagonals. An $O(1)$ change in the inner exponent of $b$ costs $O(n)$ uniformly.

We bound the positive part of the error when the untruncated density is restored. At a given small distance scale $u$, suppose the one-sided endpoint neighborhoods contain $k,l$ inner and exterior particles. The opposite-pair count minus the two ordered same-species counts is bounded above there by
$$
                    kl-k(k-1)-l(l-1)\le\mathbf1_{\{k>0,\ l>0\}}.
$$
Additional same-species pairs elsewhere only decrease the error. Write $s_e=\min_i\delta(x_i,e)$. For the above one-sided neighborhoods $k>0$ requires $u\ge s_e$. Integration in $du/u$ bounds the multiplicative error from both endpoints by
$$
                       \prod_{e=0,1}\max(1,e^{-L}/s_e). \tag{3}
$$
This bound is at most $\prod_{e=0,1}(1+\sum_i\delta(x_i,e)^{-1})$. Its integral under the fixed product measures is at most $O((N+1)^2)C^{N+n}$ for a fixed $C$. Indeed $d\beta_1/dx$ is proportional to $\sqrt{x}|\log x|$ at zero and to $1-x$ at one. The integral of $1/(\delta(x,0)\delta(x,1))$ against $\beta_1$ is finite, including terms where both factors use the same particle. A finite exterior base measure suffices throughout this upper bound.

It follows for any restriction on configurations closed in the weak topology that
$$
 \limsup_{n\to\infty}n^{-2}\log\!\int_{\mathrm{restriction}}
                   \mathrm{density}\ \le -\inf_{\mathcal F}\mathcal E , \tag{4}
$$
where $\mathcal F$ is the closed set of eligible limit measures of masses $2,1$. For fixed $L$, inequality (3) and compactness give this bound with $\mathcal E_L$. Passing to $L\to\infty$ is valid by monotonicity and compactness. Explicitly, a subsequence of minimizers has a limit and continuity at each fixed truncation bounds its energy from below at the limit of the infima. The factorials in (1) have logarithms $O(n\log n)$ and do not affect (4).

For the reverse bound without restriction, let $(\mu_*,\nu_*)$ be the explicit minimizing measures in the [equilibrium calculation](equilibrium.md). Under independent draws of laws $\mu_*/2$ and $\nu_*$, insert the two densities of $\beta_1,\beta_2$ relative to these laws in the integral and apply Jensen's inequality to the exponential. The density ratios have integrable absolute logarithms. In ordinary coordinates the equilibrium densities have at most a $|x-e|^{-2/3}$ singularity at the endpoints and the exterior density has order $|t|^{-2}$ at infinity. The base densities are explicit powers times at most logarithms at these points. The same-species and cross logarithms are integrable, also when both points approach a shared endpoint. Taking the expectation of the logarithm therefore gives
$$
               \liminf_{n\to\infty} n^{-2}\log D_n
                 \ge -\mathcal E(\mu_*,\nu_*).
$$
The fixed density ratios contribute $O(n)$, and the distinct particle counts divided by $n^2$ converge to the corresponding measure products. By uniqueness and compactness, the normalized probability in (1) assigns at most $e^{-c n^2}$ to the complement of every fixed weak neighborhood of $(\mu_*,\nu_*)$, for all sufficiently large $n$ and a neighborhood-dependent $c>0$. In particular, for every continuous real $\varphi$ on the closed inner arc,
$$
 \lim_{n\to\infty}n^{-1}\log\mathbb E_n
                \exp\!\left(\sum_i\varphi(x_i)\right)
                     =\int\varphi\,d\mu_*. \tag{5}
$$
Indeed the exceptional set costs $e^{-cn^2}$ and the tilt has absolute logarithm $O(n)$. On the remaining configurations its normalized logarithm lies within any prescribed positive tolerance of the displayed integral. This order-$n$ conclusion needs concentration in addition to the order-$n^2$ determinant limit.
