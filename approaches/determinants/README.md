# Determinants and polynomial resultants

This track seeks unconditional degree exclusions on the way to proving $G$ transcendental. A verified nonzero polynomial with $P(G)=0$ would instead prove algebraicity and settle the main question. The track owns `approaches/determinants/`. Coefficients in code are ordered from constant to leading term.

## DET-0001 · What a small polynomial value would have to beat

**Proved here from the integer resultant.** Suppose $\alpha$ is algebraic of exact degree $t\ge1$. Write its primitive irreducible polynomial as $Q(X)=a\prod_{j=1}^{t}(X-\alpha_j)$, with $\alpha_1=\alpha$. For a nonzero $P\in\mathbb Z[X]$ put $m=\deg P$ and $h=\|P\|_1=\sum_i|p_i|$. If $P(\alpha)\ne0$, irreducibility makes $P$ and $Q$ coprime over $\mathbb Q$. The resultant is an integer by its Sylvester determinant, and the product formula gives

$$1\le|\operatorname{Res}(Q,P)|=|a|^m\,|P(\alpha)|\prod_{j=2}^{t}|P(\alpha_j)|.$$

For any $z$, $|P(z)|\le h\max(1,|z|)^m$. Thus, with $C_Q=|a|\prod_{j=2}^t\max(1,|\alpha_j|)\ge1$,

$$|P(\alpha)|\,h^{t-1}\ge C_Q^{-m}.$$

For **each** target degree $t$ it would suffice to construct a sequence of integer polynomials of degrees at most a fixed $D_t$ with $P_n(G)\ne0$ and $|P_n(G)|\,\|P_n\|_1^{\,t-1}\to0$. Under the hypothesis that $G$ has degree $t$, every score would be at least $C_Q^{-D_t}>0$. Covering all $t$ would prove transcendence. For $t=2$ the score is $\|P\|_1|P(G)|$. If trial degrees grow, so may the conjugate factor $C_Q^m$. An exact zero would remove the integer lower bound, so each proposed witness needs its own nonvanishing argument.

## DET-0002 · A family that provably misses the quadratic criterion

**Proved here.** Define $a_j=(2j+1)^{-2}$, $s_k=\sum_{j=0}^{k-1}(-1)^ja_j$ and $U_k(X)=(-1)^k(X-s_k)$. At $X=G$ this equals the positive shifted tail $u_k$ of [ENC-0001](../enclosures/README.md). The recurrence $U_{k+1}=a_k-U_k$ is a polynomial identity.

For the ordinary Hankel matrix $(U_{k+i+j}(X))_{0\le i,j<r}$ the coefficient matrix of $X$ is $(-1)^k vv^\top$, where $v_i=(-1)^i$. Any determinant term obtained by selecting the $X$ contribution from two columns vanishes because those columns are proportional. Consequently every such determinant has degree at most one, at every size. At $G$ the matrix is positive definite. Its quadratic form integrates the square of $\sum c_i x^{2i}$ against $x^{2k}(-\log x)/(1+x^2)$ on $(0,1)$. A nonzero polynomial has positive squared integral. For size two and $k=0$ the determinant is $10G/9-1>0$.

A natural way to get a genuine quadratic is to add $U_k(X)$ to the diagonal of the size-two matrix $H_k(X)=(U_{k+i+j}(X))_{0\le i,j<2}$. Set $D_k(X)=\det(H_k(X)+U_k(X)I_2)$. Expanding via the recurrence gives

$$D_k=3U_k^2+2a_{k+1}U_k-a_k^2.$$

Let $P_k$ be its primitive integer multiple with positive leading coefficient $A_k$, so $P_k=(A_k/3)D_k$. For instance $P_0=27X^2+2X-9$. Both eigenvalues of $H_k(G)+u_k I_2$ exceed $u_k$, which exceeds $a_k/2$ by its integral. Hence $D_k(G)>u_k^2>a_k^2/4$.

For every $k\ge4$, Bertrand's postulate supplies a prime $k<p<2k$. Then $p\ge5$ and only one odd denominator base in $s_k$ is divisible by $p$, namely $p$ itself. Thus $v_p(s_k)=-2$, where $v_p$ counts powers of $p$ in the numerator minus those in the denominator. Also $p<2k+3<3p$ and $2k+3$ is odd, so $p\nmid 2k+3$. The linear coefficient $-6s_k+2(-1)^ka_{k+1}$ of $D_k$ therefore has valuation exactly $-2$. Integrality of the linear coefficient of $P_k$ forces $p^2\mid A_k$ since $p\nmid3$. In particular $A_k>k^2$. [Erdős's proof of Bertrand's postulate, section 5](https://users.renyi.hu/~p_erdos/1932-01.pdf)

Combining the analytic and arithmetic bounds yields

$$\|P_k\|_1\,|P_k(G)|\ge\frac{A_k^2}{3}D_k(G)>
\frac{k^4}{12(2k+1)^4}>\frac1{972}\qquad(k\ge4).$$

Even a subsequence of these primitive quadratics cannot achieve the limit required by DET-0001. This rules out this specific diagonal modification for that criterion. The algebraic status of $G$ remains open in this project. The implementation checks the polynomial identity against matrix entries and tests the positive score bound for $4\le k\le24$. The all-$k$ conclusion comes from the preceding proof. [Primitive lift implementation](lift.py) · [Finite checks](tests/test_lift.py)

## Shifted determinant archive

A second degree-two construction is $H_k(X)+JH_{k+2}(X)J$ with $J=\operatorname{diag}(1,-1)$. At $G$ it is a sum of positive definite matrices. Its coefficient of $X$ is $2(-1)^k I_2$, so the determinant has leading coefficient 4 before primitive normalization. The [archived DET-0003 package](work/DET-0003/README.md) records the prime-valuation argument, the all-index score estimate and its overlap with earlier work. [Historical assignment](../../NEXT.md)
