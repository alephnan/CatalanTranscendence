# A centered lattice lower bound from the Catalan columns

Let $y=u-1$, $f(u)=F(u/(2-u))$, $F(z)=\sum_{r\ge0}(-z)^r/(2r+1)^2$. Fix $J\ge1$ and rational $a_i\ne0$ and positive integers $w_i,N_i,A_i$. Put
$$
 H_0=1,\qquad H_i=\operatorname{Li}_{w_i}(a_i u^{N_i}(1-u)^{A_i})
 \quad(1\le i\le J),\qquad N_*=\min_i N_i .
$$
Write $\mathcal A$ for the first $M=\lfloor\lambda n\rfloor$ Taylor coefficients of
$$
 \sum_{i=0}^J \big(U_i(y)+f(u)V_i(y)\big)H_i(u),\qquad
 U_i,V_i\in\mathbb Z[y]_{\le n}.
$$
Use the ordinary Euclidean norm on the $D=2(J+1)(n+1)$ **centered** integer coefficients. Let $\Lambda_n=\ker_{\mathbb Q}(\mathcal A)\cap\mathbb Z^D$, and let $\det\Lambda_n$ be its Euclidean covolume in its real span. All the auxiliary parameters and $\lambda$ are fixed before $n$ grows. Define
$$
 I(\lambda,b,x_0)=2\int_{x_0}^{2\lambda}\min\{b,\lambda-x/2\}\,dx,
 \qquad x_0=\lambda/N_* .
$$

**Theorem.** For $1<\lambda<2$, the Taylor matrix has full row rank and
$$
 \liminf_{n\to\infty}{\log\det\Lambda_n\over n^2}
 \ \ge\ I(\lambda,2-\lambda,x_0)
            -(2-\lambda)(\lambda-1)\log 2 .                         \tag{1}
$$
This bound allows arbitrary dependencies among the auxiliary functions. Whenever the $U$ columns by themselves have full row rank along a sequence, the stronger bound on that sequence, for any fixed $\lambda>0$, is
$$
 \liminf {\log\det\Lambda_n\over n^2}\ \ge\ I(\lambda,1,x_0).    \tag{2}
$$
For example, when $1\le\lambda$ the right side of (2) is at least $4\lambda-2-2\lambda/N_*$. For $1<\lambda<2$, $I(\lambda,2-\lambda,0)=2(2-\lambda)(3\lambda-2)$, and dropping $[0,x_0]$ costs at most $2(2-\lambda)\lambda/N_*$. At $\lambda=19/12$ and $N_*\ge2$, (1) is greater than $1.46$, already above $L=(19/12)\log(3+\sqrt8)-\log4<1.41$ from the one-contact conformal estimate. [Conformal estimate, PR #50](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/matched.md)

With $N_*\ge2$, the full-$U$ bound (2) exceeds $L=\lambda\log(3+\sqrt8)-\log4$ for every $\lambda>0$ where its rank hypothesis holds. For $\lambda\le1$ the integral is $2\lambda^2(1-1/(2N_*))^2\ge9\lambda^2/8$, whereas completing the square gives $L/\lambda^2\le\log^2(3+\sqrt8)/(4\log4)<1$. For $\lambda\ge1$ the bound is at least $3\lambda-2>L$, using $\log(3+\sqrt8)<2$ and $\log4>1$.

These inequalities concern the saturated integer kernel itself. For instance a comparison that requires both $(2(J+1)-\lambda)h>\liminf n^{-2}\log\det\Lambda_n$ for a volume lower bound and $2(J+1)h<L$ for its endpoint argument cannot succeed at the displayed example. The covolume alone supplies no lower bound of this size for the least height of an individual form. A chosen sublattice or a particular short vector can have different behavior.

## A projection with controlled Euclidean loss

Set $t=M-n-1$, $k=n+1-t$, so $t,k>0$ for all sufficiently large $n$ in (1). Let $S$ be the integer lattice in the following two coefficient slots:
$$
 U_0\in\mathbb Z[y]_{\le n},\qquad
 V_0\in(1+y)^k\mathbb Z[y]_{\le t-1}.
$$
All other slots are zero. The monic polynomial $(1+y)^k$ makes this a primitive rank-$M$ sublattice by integral polynomial division. The restriction of $\mathcal A$ to $S$ has rank $M$. Indeed the $U_0$ columns span rows $0,\ldots,n$. In the $V_0$ slot we can use $u^k,\ldots,u^n$ as a basis. Reversing their order leaves the square Hankel block $([u^{i+j+1}]f)_{0\le i,j<t}$ on the remaining rows. With $d\mu(x)=(-\log x)\,dx/(4\sqrt{x})$, the integral of $x^j$ equals $(2j+1)^{-2}$. Substituting into $F$ gives
$$
 [u^r]f=-\int_0^1((1-x)/2)^{r-1}\,(x/2)\,d\mu(x),\qquad r\ge1.
$$
Thus the negative of the block is a positive definite Gram matrix on powers of $(1-x)/2$.

Let $\pi$ denote orthogonal projection to $S_{\mathbb R}^{\perp}$. The integral basis of $S$ extends to one of $\mathbb Z^D$ by primitivity. Computing this full determinant using the orthogonal decomposition gives $\det(\pi\mathbb Z^D)=1/\det S$. Full rank on $S$ makes $\pi\Lambda_n$ a full-rank sublattice of $\pi\mathbb Z^D$. Orthogonal projection does not increase volume. Consequently
$$
 \det\Lambda_n\ \ge\ { [\pi\mathbb Z^D:\pi\Lambda_n]\over\det S}.
                                                                    \tag{3}
$$
The centered basis $(1+y)^k y^j$, $0\le j<t$, has vector lengths at most $2^k$, giving $\det S\le2^{kt}$ by Hadamard. This denominator is needed because the high powers of $u$ are not centered coordinate axes. For (2) instead take $S$ to be any $M$ rationally independent centered coordinate axes among the $U$ slots. Its determinant equals one.

## The prime divisors of the projected index

Use odd primes $p$ with $p>(M-1)/N_*$, $p^2>2M+1$ and $p<2M+1$, excluding the finitely many primes dividing an auxiliary denominator. Every $H_i$ is $p$-integral through row $M-1$: its possible denominator index in the polylogarithm series is at most $(M-1)/N_i<p$. Through these rows $p^2 f$ is integral at $p$, its coefficients before $\ell=(p-1)/2$ are divisible by $p^2$, and its coefficient at $\ell<M$ is a unit. This follows from the unique first pole of $F$ at $\ell$ and the change to $u$ having linear coefficient $1/2$. [First-pole argument, PR #53](https://github.com/alephnan/CatalanTranscendence/blob/5b2d875d6c4d06e2c50cdc79e85bfe39ca6da502/approaches/periods/work/PER-proposal-alephnan-20261124-free-taylor-jets/arithmetic.md)

In (1) set $b_n=k$ and in (2) set $b_n=n+1$. Write $r_p=\min(b_n,M-\ell)$ and omit primes with $r_p\le0$. Reduce the rows $\ell,\ldots,\ell+r_p-1$ of $p^2\mathcal A$ modulo $p^2$. They annihilate $S$. All its $U$ slots are integral at $p$, and in (1) its $V_0$ entries start at order $k$, so that only integral coefficients of $f$ occur before row $\ell+k$. The selected rows are onto $(\mathbb Z/p^2)^{r_p}$: the images of $V_0=u^j$, $0\le j<r_p$, form a triangular matrix with unit diagonal. Thus they give a surjection from $\mathbb Z^D/S\simeq\pi\mathbb Z^D$ whose kernel contains $\pi\Lambda_n$. In particular
$$
 p^{2r_p}\mid [\pi\mathbb Z^D:\pi\Lambda_n].
$$
The same projection works for all the primes, so their contributions multiply. The prime number theorem, equivalently $\sum_{p\le x}\log p=x+o(x)$ followed by partial summation, gives $n^{-2}\sum_p 2r_p\log p\to I(\lambda,b,x_0)$, with $b=2-\lambda$ or $1$ as appropriate. Applying (3) yields (1) and (2). This projected index avoids any assumption about common content of maximal minors.

## Sufficient rank conditions for the auxiliary columns

For a single $H_i$ with delay $N$ and opposite order $A$, (2) holds at every sufficiently large index if $\lambda<2N/(N+A)$. More generally suppose $R$ of the auxiliaries share one argument $q=a u^N(1-u)^A$ and have consecutive weights $w_0,w_0+1,\ldots,w_0+R-1$. Then (2) holds if $\lambda<(R+1)N/(N+A)$.

To prove the latter claim, the functions $1,\operatorname{Li}_{w_0}(q),\ldots,\operatorname{Li}_{w_0+R-1}(q)$ with polynomial multipliers of degree $\le l$ span the first $(R+1)(l+1)$ Taylor rows in $q$. Indeed the first $l+1$ columns from the constant function handle rows $0,\ldots,l$. In a relation on the remaining $R(l+1)$ rows, use
$$
 j^{-w}=\int_0^1x^{j-1}(-\log x)^{w-1}\,dx/(w-1)!\qquad(j\ge1).
$$
Reversing the coefficient polynomials shows that a function
$$
 (-\log x)^{w_0-1}\sum_{j=0}^{l} x^j P_j(-\log x),\qquad \deg P_j<R,
$$
is orthogonal to $1,x,\ldots,x^{R(l+1)-1}$. If nonzero, it has at most $R(l+1)-1$ distinct zeros on $(0,1)$. In the coordinate $v=-\log x$, remove the common positive factor and use Rolle's theorem on the exponential polynomial $\sum_j e^{-jv}P_j(v)$. Multiplying by the inverse of the first exponential and differentiating $R$ times eliminates that term and reduces the lower bound for the zero count by at most $R$. Induction proves the bound and linear independence, since the same derivatives preserve the polynomial degrees of the remaining distinct exponentials. A real polynomial of degree at most $R(l+1)-1$ with simple roots exactly at the sign changes would have nonzero integral against the function, contradicting orthogonality. This proves the jet rank.

Choose such combinations beginning in each $q$ order $j<(R+1)(l+1)$. After substitution, multiplying by $u^b$, $0\le b<N$, gives distinct leading orders $Nj+b$. The multiplier degrees in $u$ are at most $(N+A)l+N-1$. Choosing $l=\lfloor(n-N+1)/(N+A)\rfloor$ proves the claimed rank by triangularity. Translation to $y$ is invertible over $\mathbb Q$. Rank over a finite field is unnecessary for this choice of the projected axes.

The [exact computation](delayed_lattice_check.py) checks both projections at $n=12$, $M=19$, $H_1=\operatorname{Li}_3(u^6(1-u))$. It reads the actual projected-index valuations from the full and restricted jet images and also tests the selected congruences modulo $p^2$. Run it with `python -B delayed_lattice_check.py --check` in this directory.
