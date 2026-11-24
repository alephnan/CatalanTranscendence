# What algebraicity would force at the endpoint

Keep the variables, degrees and bounds of [Theorem 1](forms.md). Suppose temporarily that $G=\alpha$ is algebraic of exact degree $d$, with primitive irreducible polynomial $A(X)\in\mathbb Z[X]$. Define $C_0=0$. For $m\ge1$ put
$$
 u_m=\lfloor20\cdot 2^{5(m-1)/2}\rfloor+1,\qquad
 C_m=m(m+1)u_m m\log u_m .
$$

**Theorem 2.** Fix $k\ge0$ and suppose
$$
 L > d(1+C_{dk})h.                             \tag{3}
$$
For every sufficiently large $n$, **every** integer form of bidegree at most $(n,s)$, height at most $e^{hn}$, and Taylor order at least $\lfloor\lambda n\rfloor$ along $(u-1,f(u))$ at $u=0$ belongs to
$$
 (y,A(X))^{k+1}\ \subset\ \mathbb Q[y,X].
$$
In particular its endpoint polynomial is divisible by $A^{k+1}$, including after primitive normalization when nonzero. The assertion holds simultaneously for all these forms at the index, with a threshold allowed to depend on the fixed algebraic number and parameters. For every prescribed $d,k$ Theorem 1 permits parameters satisfying (3). It does not assert that $G$ is algebraic.

### The period in the first derivative

Let $J(z)=(\arctan\sqrt z)/\sqrt z$ near the positive real axis. With $y=u-1$ the operator $D=(1-y^2)\partial_y+1$ satisfies $Df=J(u/(2-u))$ and $D(J(u/(2-u)))=(1-y)/2$. The power series for $F,J$ verify these equalities. Thus at $y=0$ the germ $f(1+y)$ has value $G$ and first derivative $\pi/4-G$. All fixed higher derivatives belong to $\mathbb Q+\mathbb QG+\mathbb Q\pi$ by differentiating at this ordinary point. Under the algebraic hypothesis put $K=\mathbb Q(\alpha)$. For each $0\le j\le k$ there is $B_j(Y)\in K[Y]$, of degree at most $j$, with $B_j(\pi)=R^{(j)}(1)$. Use the product and chain rules, replacing the fixed derivatives of $f$ by their affine expressions in $Y$. Only the first $j+1$ coefficient rows of $P$ in $y$ enter this calculation. Their coefficients are integers of size at most $e^{hn}$. The powers of $\alpha$ and rational factors belong to a finite list since $s,j$ are fixed. One integer $c_*>0$, independent of $n,P$, thus clears the algebraic denominators of all the $B_j$. At each embedding their coefficients are at most $\exp(hn+o(n))$. The distinguished embedding has the stronger bound $|B_j(\pi)|\le\exp((h-L)n+o(n))$ from (1).

### A fixed-degree estimate for polynomials in pi

For every nonzero $B\in\mathbb Z[Y]$ of degree at most $m$, we use
$$
 |B(\pi)|\gg_m \max(1,\operatorname{height}B)^{-C_m}.            \tag{4}
$$
Here height is the maximum absolute coefficient. To see this with the displayed conservative exponent, write $H=\max(1,\operatorname{height}B)$ and factor over the Gaussian field for each nonreal root, or over $\mathbb Q$ for each real root. Gauss's lemma in $\mathbb Z[i]$ or $\mathbb Z$ gives an integral primitive irreducible factor with leading coefficient of modulus at most $H$ (its leading coefficient divides the original one in the respective integer ring). Each root of the factor has modulus at most $1+H$ by the Cauchy bound. Its coefficient height is therefore at most $2^m H(1+H)^m\ll_m H^{m+1}$. For a root of degree $\nu\le m$ over the indicated field, Mahler's Theorem 2, equation (30), gives
$$
 |\pi-\omega|\gg_m H^{-(m+1)u_m m\log u_m}.
$$
Indeed the height floor, leading constant and exponents in (30) all depend only on $\nu$ once the coefficient height is specified; use $u_\nu\le u_m$. Multiply over at most $m$ roots, with multiplicities, and retain the nonzero integer leading coefficient. Degree zero gives the bound 1. The exponent is explicit in $m$; the construction requires no uniform threshold in a hypothetical $\alpha$. [K. Mahler, *On the approximation of π*, 1953, Theorem 2, p. 41](https://carmamaths.org/mahler/docs/119.pdf)

If $B_j\ne0$, the product $N_j(Y)=\prod_{\sigma:K\hookrightarrow\mathbb C}\sigma(c_* B_j)(Y)$ is a **nonzero** integer polynomial, of degree at most $dj$. The coefficients are rational algebraic integers by the norm construction. They are bounded by $\exp(dhn+o(n))$. At $Y=\pi$, use (1) only at the distinguished embedding and the height estimates at the others. This gives
$$
 |N_j(\pi)|\le \exp\{(dh-L)n+o(n)\}.
$$
Inequality (3) contradicts (4), also for a nonzero constant norm. Hence $B_j=0$ for every $0\le j\le k$.

### Recovering all mixed partial derivatives

Induct on total order $j$. If all mixed partial derivatives of $P$ of order less than $j$ vanish at $(0,\alpha)$, the coefficient of $v^j$ in $P(v,f(1+v))$ is
$$
 \sum_{a=0}^j\frac{(\partial_y^{j-a}\partial_X^aP)(0,\alpha)}
 {(j-a)!\,a!}\,(\pi/4-\alpha)^a .
$$
This coefficient vanishes by $B_j(\pi)=0$. The displayed powers are linearly independent over $K$ by transcendence of $\pi$. Thus every mixed partial of order $j$ vanishes, starting with $j=0$. In $P(y,X)=\sum_r y^r P_r(X)$, this is equivalent to $A^{k+1-r}\mid P_r$ whenever $0\le r\le k$, by separability of $A$ and its minimality over $\mathbb Q$. This proves ideal membership.

For example set $d=2,k=1,s=10^7,\lambda=4,h=1/12000$. Since $H_s\le1+\log s<18$, $c<(576+4)/(10^7-3)<h$. Here $u_2=114$ and $C_2<6840$, while $L=\log(16/3)>3/2>2(1+C_2)h$. Every normalized endpoint at these parameters would contain the **square** of a hypothetical quadratic minimal polynomial at all sufficiently large indices. This example is a proof of existence. It gives neither a computed sequence at these parameters nor a quadratic exclusion.
