# Signed cancellation without an algebraicity assumption

Here $Q_p$ has Litsey's original integer normalization, $m=53p$, and $q_m$ is its leading coefficient. Put $\eta=54.68745$ and $r_0=278.376313578$. The source gives $|Q_p(x)|\le \exp(-\eta p^2)$ throughout $|x-G|\le\exp(-r_0p)$ for all sufficiently large primes. Write $T(x,t)$ for the Taylor orders $m-k,\ldots,m$ at center $t$ evaluated at $x$, and $R(x,t)=Q_p(x)-T(x,t)$. The denominator and size bounds below refer to equation (3) in [the block estimate](size.md). [Litsey v7, §8(d), pp. 52–53](https://hexagonmath.org/pdf/2610.00187v7#page=52)

The leading coefficient is $q_m=\lambda_pu_p w_0$, with $w_0\ne0$ and $J_0 w_0\in\mathbb Z$ by the denominator estimate at $k=0$. Hence
$$
\liminf_p p^{-2}\log|q_m|\ge L=29061/7-780+569\log2>3765.9721 .
$$

## A fixed rational center and nearby rational evaluations

Take $t=0$ and a supported cutoff $m-k\in S_p$ with $k=(18/5)p+O(1)$. Choose the smallest power of two $b\ge2p(k+2)e^{r_0p}$. Take $a$ to be either $\lfloor bG\rfloor$ or $\lfloor bG\rfloor+1$ so that $p\nmid a$. Every $x_i=(a+ip)/b$, $0\le i\le k$, belongs to the source interval and is a unit at $p$. The lowest term of the block has strictly smaller valuation than the others, by the coefficient grading in [the support proof](support.md). This argument uses only that $x_i$ is a unit at the index prime, so it applies to these varying samples.

The value $J b^k T(x_i,0)/(\lambda_p u_p x_i^{m-k})$ is therefore a nonzero integer. Since $x_i\to G>0$ uniformly, $k/p\to\delta=18/5$ and $\log b=r_0p+O(\log p)$, every grid point has
$$
 p^{-2}\log|T(x_i,0)|\ge 29061/7+1417\log2-j(\delta)-\delta r_0-o(1)>1791.98-o(1).
$$
At some grid point the bound improves to $L-\delta r_0-o(1)>2763.8174-o(1)$. Indeed, $T(x,0)/x^{m-k}$ is a degree-$k$ polynomial with leading coefficient $q_m$. Its $k$th finite difference at step $p/b$ equals $k!(p/b)^k q_m$. The absolute values of its difference weights sum to $2^k$. This latter proof works at arbitrary cutoffs of the same asymptotic depth. Thus at the selected rational sample, $|1+R/T|=|Q_p/T|\le\exp(-(2818.5048-o(1))p^2)$. The ratio is invariant under primitive normalization.

## Evaluation at the actual Catalan constant

Fix $x=G$ and allow the Taylor center to vary. For $0\le k<m$ and $j=m-k$, the quotient
$$
 H_{p,k}(t)=T(G,t)/(G-t)^j=
 \sum_{i=j}^m \frac{Q_p^{(i)}(t)}{i!}(G-t)^{i-j}
$$
is a polynomial of degree $k$ with leading coefficient $q_m\binom{m-1}{k}$. In fact, only the leading monomial of $Q_p$ contributes to degree $k$, and its coefficient multiplier is $\sum_{i=j}^m(-1)^{i-j}\binom{m}{i}=\binom{m-1}{j-1}$. The restriction $j\ge1$ matters. Taking $j=0$ would give the full constant $Q_p(G)$.

For each $p,k\ge1$ in this range, at least one of the rational centers $t_i=i/(4k)$, $0\le i\le k$, satisfies
$$
 |T(G,t_i)|\ge (G-1/4)^j 2^{-k} k!(4k)^{-k}|q_m|\binom{m-1}{k}.
$$
This is the same finite-difference identity, now in the center variable. Stirling's bound $k!\ge(k/e)^k$ shows that the additional factors cost only $O(p)$ in the logarithm. For $k=0$ one can take $t=0$ directly. At the selected center the relative cancellation rate is therefore at least $L+\eta>3820.6595$, uniformly over all depths $k<m$.

There is also a fixed-center result. Outside a set of Hausdorff dimension zero, for every fixed real $t\ne G$ one has
$$
 \liminf_{p\to\infty}\ \min_{0\le k<m}p^{-2}\log|T(G,t)|\ge L .
$$
To see this, fix $\epsilon>0$ and factor each $H_{p,k}$ over $\mathbb C$. Remove the real points within $e^{-\epsilon p/53}$ of any of its roots. At index $p$ the union over all depths consists of at most $m^2$ intervals of length at most $2e^{-\epsilon p/53}$. For each $s>0$ the sum over $p$ of $m^2(2e^{-\epsilon p/53})^s$ converges. The defining Hausdorff covers then show that the set removed infinitely often has dimension zero. Off it each product of at most $53p$ root distances is eventually at least $e^{-\epsilon p^2}$. The additional fixed factor $|G-t|^j$ costs $O_t(p)$ in the logarithm. Taking the union of the exceptional sets for $\epsilon=1,1/2,1/3,\ldots$ proves the assertion. This generic estimate permits every algebraic center to belong to the exceptional set. It supplies no bound at a specified quadratic conjugate.

These examples show concretely that the analytic smallness near $G$ permits large signed blocks to cancel. Excluding a quadratic conjugate requires information specific to that algebraic center or to the complete resultant.
