# Counting the roots that can approach another real embedding

Let $G=\sum_{k\ge0}(-1)^k/(2k+1)^2$, $n\ge1$, and $l\ge0$ an integer shift. Set $t=n-1+l$ and $p_0(x)=1$, $p_j(x)=\sqrt2\,T_j(2x-1)$ for $j>0$, where $T_j$ is the Chebyshev polynomial of the first kind. We use the positive even mixed-moment pencil from PRs #45 and #48, with positive-leading primitive representative $P_{n,l}=h_{n,l}Q_{n,l}$ and monic $Q_{n,l}$. Its exact Chebyshev coordinates are
$$
 Q_{n,l}(G+u)=\det(uI+H),\quad
 H_{ij}=\frac18\int_0^1\int_0^1
 \frac{x^t y^{t-1/2}p_i(x)p_j(1/y)}
 {\sqrt{1-x}(1-xy)}\,dy\,dx,\qquad 0\le i,j<n.                 \tag{1}
$$
The roots $\beta_j=G-\lambda_j(H)$ are simple and real. For $l/n\to\infty$, $\log h_{n,l}$ and $\log|P_{n,l}(G)|$ both equal $(4+o(1))nl$. These are predecessor inputs for the same pencil and normalization. [PR #48, real roots and large-shift limits (1), (4)](https://github.com/alephnan/CatalanTranscendence/blob/cf57734fb44e17b4ce1cd04f751a576dc43a224f/approaches/determinants/work/DET-proposal-alephnan-20261124-two-place-pencil/real-roots.md) · [Moment measure and orthogonalization](https://github.com/alephnan/CatalanTranscendence/blob/cf57734fb44e17b4ce1cd04f751a576dc43a224f/approaches/determinants/work/DET-proposal-alephnan-20261124-two-place-pencil/height.md)

**Theorem.** Put $a=n^2/t$ for $t\ge2n$. For every $1\le j\le n$, ordering eigenvalues by decreasing absolute value,
$$
 |\lambda_j(H)|\le 4\sqrt a\,e^{16a}2^{-(j-1)/2}.                   \tag{2}
$$
Thus for every fixed $\epsilon>0$ at most $O_\epsilon(1+n^2/t)$ roots lie outside $|\beta-G|<\epsilon$. In particular all but $o(n)$ roots approach $G$ in the sense of convergence of their empirical measures to a point mass whenever $l/n\to\infty$. This includes superlinear subquadratic shifts.

**Proof.** For $z\ge0$ the exact finite expansion is
$$ T_k(1+2z)=\sum_{m=0}^k
 \frac{4^m\prod_{b=0}^{m-1}(k^2-b^2)}{(2m)!}z^m. $$
It follows by substituting $1+2z$ into $(1-X^2)T_k''-XT_k'+k^2T_k=0$ and comparing consecutive coefficients, starting with $T_k(1)=1$. Use $z=(1-y)/y$. Truncating before $m=r$ in the column polynomial gives a matrix of rank at most $r$, as the dependence on the column index has only $r$ coefficient vectors. Absolute values of the omitted terms can be bounded in (1) since $|p_i(x)|\le\sqrt2$.

Expand the Cauchy factor into $\sum_{s\ge0}(xy)^s$. The $x$ integral without $p_i$ is at most $\sqrt{\pi/(t+s)}$, by $x^{t+s}\le e^{-(t+s)(1-x)}$. The $y$ integral for power $m\le n-1$ is the beta integral $m!/\prod_{b=0}^m(t+s+1/2-b)$, at most $m!(2/(t+s))^{m+1}$. For $t\ge1$,
$\sum_{s\ge0}(t+s)^{-m-3/2}\le 3 t^{-m-1/2}$ by integral comparison. Since $(2m)!\ge(m!)^2$, the maximum entry error is bounded by $4t^{-1/2}\sum_{m\ge r}(8a)^m/m!$. These arguments also justify all sums by absolute domination.

The operator norm of a matrix is at most $n$ times its maximum entry magnitude. Since the Poisson-series tail is at most $2^{-r}e^{16a}$, the $(r+1)$st singular value satisfies $s_{r+1}(H)\le4\sqrt a\,2^{-r}e^{16a}$. The spectral radius of the $j$th exterior power is at most its operator norm, equivalently $\prod_{k\le j}|\lambda_k|\le\prod_{k\le j}s_k$. Taking the $j$th root gives (2). This works for a nonnormal matrix.

**Signed consequence.** Fix a real $\alpha\ne G$. Suppose $l/n\to\infty$ and $\log|P_{n,l}(G)P_{n,l}(\alpha)|\le o(nl)$ along a sequence. A zero product with $Q_{n,l}(\alpha)=0$ supplies an exact root. Otherwise some root on the side of $G$ containing $\alpha$ must satisfy, eventually along the sequence,
$$
 |\alpha-\beta|\le \exp\!\left(-c_\alpha\frac{nl}{1+n^2/t}\right)       \tag{3}
$$
with $c_\alpha>0$. Indeed $\log |Q_{n,l}(\alpha)|\le-(8-o(1))nl$ by the two primitive limits. Roots in $|\beta-G|<|\alpha-G|/2$ contribute a product bounded below by $\min(1,|\alpha-G|/2)^n$. At most $O_\alpha(1+n^2/t)$ others remain. The geometric mean of their distances gives (3), and the right side tends to zero. Thus throughout $n\ll l\ll n^2$ the error must be at most $\exp(-c_\alpha l^2/n)$ after reducing the positive constant if necessary.

## An all-shift consequence for other field signatures

Suppose $G$ has odd degree $d\ge3$ with exactly one real embedding and other conjugates $z_2,\ldots,z_d$. For **every** sequence of integer shifts $l_n\ge0$,
$$
 \liminf_{n\to\infty}\frac{1}{n^2}
       \log\left|P_{n,l_n}(G)\prod_{k=2}^d P_{n,l_n}(z_k)\right|
       \ \ge\ 0.07 .
$$
Indeed for fixed nonreal $z$ the function $(1+|x|)/|x-z|$ is bounded on the real line by a fixed $C_z\ge1$. Since all roots $\beta_j$ of $P$ are real, $\|P\|_1\le h_n\prod_j(1+|\beta_j|)\le C_z^n |P(z)|$. The all-shift lower estimate $|P(G)|\,\|P\|_1\ge\exp((0.07-o(1))n^2)$ applied to one such factor, and $\|P\|_1\ge1$ for the others, prove the bound. Multiplication by the positive leading coefficient of a primitive hypothetical minimal polynomial to the power $n$ can only increase the modulus. Thus this pencil cannot give a vanishing-size ordinary resultant in any of these field signatures, including the case of a non-totally-real cubic. This restricts the resultant method and leaves the existence of such a field open. [PR #45, all-shift primitive score theorem](https://github.com/alephnan/CatalanTranscendence/blob/6270860219c5c5685d1f038c2f8951c5aeed5e78/approaches/determinants/work/DET-proposal-alephnan-20261124-design-optimization/real.md) · [PR #48, real-root theorem](https://github.com/alephnan/CatalanTranscendence/blob/cf57734fb44e17b4ce1cd04f751a576dc43a224f/approaches/determinants/work/DET-proposal-alephnan-20261124-two-place-pencil/real-roots.md)
