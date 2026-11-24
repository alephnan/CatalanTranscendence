# A lower bound after adding a linear number of Taylor orders

Assume that $G$ has exact degree two over $\mathbb Q$. Write $\alpha=r-G$ for its other real conjugate. Fix $t=G$ or any rational number $t$, and let
$$
 T_{p,k}=\sum_{i=m-k}^{m}[Z^i]Q_p(t+Z)\,(\alpha-t)^i,\qquad m=53p .
$$
For every $0\le\delta\le 18$, let $k_p$ be any depth between 0 and $\delta p$ with $m-k_p\in S_p$. The [support theorem](support.md) gives such depths within 158 orders of any prescribed depth in that interval, for all sufficiently large prime indices. We prove the uniform bound
$$
 \liminf_{p\to\infty}\frac{\log |T_{p,k_p}|}{p^2}
 \ge \kappa-\delta\big(312+336\log2+53\log(1+\sqrt2)\big)+2\delta^2\log2,
 \qquad \kappa=\frac{29061}{7}-1560-597\log2 .                  \tag{2}
$$
At $\delta=18/5$ the lower bound exceeds **65.9**, including the entire sum of the top $3.6p+O(1)$ orders. The full degree is $53p$. A single supported index deeper than the top two can already involve many rational terms of either sign.

## Determinant and coefficient costs

We use the simultaneous monomial row reduction in §1 of the signed-conjugate predecessor at its pinned revision. In its notation
$$
 \Delta_p(X)=u_p\det\binom{XS+W}{E},\quad
 Q_p=(53p)!D_p\Delta_p=\lambda_p\Delta_p.
$$
There are $d=53p=m$ upper rows, $g=5p$ lower rows, $n=58p$ columns, $H=78p$, $s_0=16p$, and $h=q=3p$. The scalar has $\log|u_p|=(1417\log2+o(1))p^2$. Section 4, equation (10) of that predecessor proves $\liminf p^{-2}\log D_p\ge29061/7$ for the specified integer clearing; we use its conservative lower bound. The entries of $E$ have denominator dividing $L_H^2$ and absolute value less than one. An entry of $S$ of offset $s_0+i-j$ is zero at negative offset, and otherwise has denominator dividing $2^{s_0+i-j}$ and magnitude at most $2^{h+q}$. [Signed-conjugate predecessor, §§1–4 at its submitted revision](https://github.com/alephnan/CatalanTranscendence/blob/8cc0c9f2d2b947b2f32ebc8a65ab0d7ed2729b31/approaches/determinants/work/DET-proposal-signed-conjugate-followup/proof.md) · [Triangular changes and signs in PR #17](../DET-proposal-alephnan-20261123-conjugate-minors/proof.md)

Each entry of the upper rational block $W$ has denominator dividing $2^{d+4}U_H$, where $U_H$ is the clearing integer in [the mixed-moment estimate](moments.md). Indeed the original row and column filters are integral, the companion contributes $3/2$, and paired row averages contribute at most one additional 2. For a monomial of degree $l<d$ the subsequent row change expresses $x^l$ as
$2^{-l}\sum_{i=0}^l\binom li T_{|l-2i|}(x)$. Finally the upper rows are divided by $4(-1)^h$.

Set $\rho=1+\sqrt2$. Both families of Chebyshev coefficient lengths satisfy $a_l\le2a_{l-1}+a_{l-2}$, so are $O(\rho^d)$ for the indices in the upper rows. The two filters have coefficient lengths $2^h,2^q$. The nonnegative coefficients of each monomial row change sum to one. Using the polynomial Archimedean bound on the original moments gives
$$
 |W_{ij}|\le 2^{h+q}\rho^d\exp(O(\log H)).
$$

Write $w_s=[X^{d-s}]\,(\Delta_p/u_p)$. A term in $w_s$ uses $s$ rows of $W$ and $d-s$ slopes. The sum of the nonnegative offsets of the latter is at most
$$
 (d-s)s_0+\sum_{i=s}^{d-1}i-\sum_{j=0}^{d-s-1}j
 =d s_0+(d-s_0)s-s^2 .
$$
For $0\le s\le k\le18p$, the right side increases with $s$, since $d-s_0=37p$. Thus one common integer which clears every $w_0,\ldots,w_k$ is
$$
 J=2^{d s_0+(d-s_0)k-k^2}\, L_H^{2g}\,(2^{d+4}U_H)^k .
$$
This counts the distinct columns used by the slopes even when $W$ has many rows. With $z=k/p$, uniformly for $0\le z\le18$ the estimates give
$$
\begin{aligned}
 p^{-2}\log J &\le j(z)+o(1),&
 j(z)&=780+848\log2+z(156+168\log2)-z^2\log2,\\
 p^{-2}\log\max(1,|w_0|,\ldots,|w_k|)&\le b(z)+o(1),&
 b(z)&=318\log2+53z\log\rho .
\end{aligned}                                                        \tag{3}
$$
For the second inequality expand the determinant by row choice, then by permutations. The factors $\binom ds n!$ and the polynomial factors from $W$ have total log size $O(p\log p)$. The $2^{h+q}$ cost occurs in each of the $d$ upper rows, and only the $s$ rational rows pay the additional $\rho^d$.

## Nonzero algebraic integer and its other conjugates

The norm step works more generally. Let $K$ be a *fixed* number field of degree $h_K$, let $x,t\in K$ be distinct, and put $y=x-t$. Use $x$ as the evaluation point instead of $\alpha$. Define
$$
 V=\frac{T_{p,k}}{\lambda_p u_p y^{m-k}}
 =\sum_{i=m-k}^m\sum_{j=i}^m
 w_{m-j}\binom ji t^{j-i}y^{i-m+k}.
$$
The total exponent of $t,y$ in any term is at most $k$. Choose a fixed positive integer $a$ so that $at,ay$ are algebraic integers. Then $Z=a^kJV$ is an algebraic integer. At the certified depths, (1) of [the support theorem](support.md) proves $Z\ne0$. This last fact is essential, since reduction of high powers by a minimal polynomial can cancel both rational coordinates.

At every complex embedding $\sigma$ of $K$, (3) implies $\log |V^\sigma|\le (b(z)+o(1))p^2$. The fixed values of $\sigma(t),\sigma(y)$, the $O(p^2)$ summands and $\binom ji\le2^m$ cost only $O_K(p+\log p)$ at this step. Since $|N_{K/\mathbb Q} Z|\ge1$, at a chosen embedding,
$$
 \frac{\log |T_{p,k}|}{p^2}\ge
 \frac{29061}{7}+1417\log2
 -h_K j(z)-(h_K-1)b(z)-o(1).                                      \tag{4}
$$
Multiplication by $y^{m-k}$ costs only $O_{K,t,x}(p)$ in the logarithm. For the claimed quadratic case take $K=\mathbb Q(G)$ and $x=\alpha$. The right side is decreasing on $[0,18]$, by differentiation, so substituting $z\le\delta$ in (4) gives (2).

## What the block says about the full conjugate

Let $C_p$ again be the content of the *original* integer $Q_p$ and put $R_p=Q_p(\alpha)-T_{p,k}$. The primitive resultant under exact degree two is $a_0^m |Q_p(G)Q_p(\alpha)|/C_p^2\ge1$ for the positive leading coefficient $a_0$ of the minimal polynomial. Litsey's analytic bound is $|Q_p(G)|\le\exp(-54.68745p^2)$. If one tried to pay for the above block separately at depth $\lfloor 18p/5\rfloor+O(1)$ by establishing $|T_{p,k}|/C_p^2\le\exp((54.68745-\epsilon)p^2)$ for a fixed $\epsilon>0$ along an infinite prime subsequence, one would need
$$
 \liminf\frac{\log C_p}{p^2}\ge\frac{K_{18/5}-54.68745+\epsilon}{2}
$$
there, with $K_{18/5}$ the right side of (2). If the content is smaller, the remaining orders must cancel the block at the corresponding exponential precision to reach the same sufficient bound on the full conjugate. There is also a necessary cancellation at the actual small value, with no assumption on the content. In (4) exchange the two quadratic embeddings: take $x=G$ and $t=\alpha$, and call the corresponding top block $T_p^-$ and the rest $R_p^-=Q_p(G)-T_p^-$. The support $S_p$ and hence the selected cutoff are the same. Then Litsey’s bound at $G$ forces $|1+R_p^-/T_p^-|\le\exp(-(K_{18/5}+54.68745-o(1))p^2)$, with $K_{18/5}+54.68745>120.6194$. Thus an exact quadratic hypothesis requires exponential cancellation in these conjugate Taylor coordinates at every sufficiently large prime.

The first missing estimate concerns $R_p+T_{p,k}$ or the actual common content. Equation (4) alone supplies no upper bound on that sum. For larger fields it gives a degree-dependent estimate, which may be negative. There is no conclusion excluding exact quadratic or higher algebraic degree for $G$.
