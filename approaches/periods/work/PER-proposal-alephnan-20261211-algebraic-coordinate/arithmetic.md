# Prime blocks of implicit rows

Use $z=t/16$, $A(z)=vE$, $Y_0(z)=v(gE+V)$ and $\theta=\theta(x)=cx^r+\cdots$ as in [the main note](proof.md#rate-check-and-theorem). Abbreviate $\mathcal A=A(\theta)$ and $Y=Y_0(\theta)$. The [recovery proof](parameter.md#differential-fields) gives $\theta\in xK[[x]]$ and algebraic independence of $Y,Y',\mathcal A,\mathcal A'$ over $\mathbb C(x)$. Below $p$ runs through sufficiently large rational primes and congruences are at **every** prime of $K$ above $p$. Exclude the finite ramified set.

## The first block

Write $E=F(16z)=\sum_{j\ge0}\binom{2j}j^2 z^j$ and $v=\sqrt{1-16z}$. Both and their inverses are integral series. The equation for $V$ gives
$$
 \left(z(1-16z) E^2\,\frac{d}{dz}(V/E)\right)'=-E/v,                \tag{A1}
$$
with derivative in $z$. The first integration has constant zero because of the $z$ factor, and $V(0)=0$ fixes the second. Each integration costs at most one $\operatorname{lcm}(1,\ldots,n)$ through degree $n$. In particular a fixed scalar times that lcm squared clears the coefficients of $Y_0$ in degree $n$ over $K$.

For **every odd** $p$ and $q=p^a$ with $a\ge1$,
$$
 q^2[z^q]V\equiv-[z^{q-1}]E/v\equiv-\chi_{-4}(q)\pmod p.             \tag{A2}
$$
In the first equality only division twice by $q$ survives. In the second use $1/v=\sum 4^j\binom{2j}j z^j$. In the convolution of degrees adding to $q-1$, each central binomial is a unit only if doubling its index creates no base-$p$ carries, by the factorial valuation formula. Thus both indices must be $(q-1)/2$. Use $\binom{q-1}j\equiv(-1)^j$ by the binomial theorem in characteristic $p$, and $2^{q-1}\equiv1$.

For each fixed integer $j$, now taking $q=p$, we have
$$
 p^2[x^{rp+j}]\left(Y,Y'\right)\equiv
       -\chi_{-4}(p)c^p [x^j]\left(\mathcal A,\mathcal A'\right)\pmod p.          \tag{A3}
$$
Indeed through degree $p+O(1)$ in $z$ both integrations in (A1) must use index $p$ to survive scaling by $p^2$. The resulting block is $-\chi_{-4}(p) z^p A(z)$. The substitution has integral coefficients outside a fixed finite set by the recursion below and $\theta^p\equiv c^p x^{rp}+O(x^{rp+p})$. Differentiating gives the other component. Negative coefficients on the right are zero. We keep the Frobenius power $c^p$ over the number field.

## Implicit equations

Let $B=(Y,Y')$ and $T\in K[[x]]$ be algebraic over $\mathbb C(x,B)$. A polynomial equation $P(x,B,T)=0$ with $P_T\ne0$ on this germ exists over $K$ by cross multiplying and solving the linear system on finitely many monomials over $K$. Indeed the coefficients of the series are in $K$, and a relation over $\mathbb C$ with nonzero derivative gives one over $K$ by taking a kernel basis. Derivatives in the two independent variables $B$ extend uniquely through algebraic extensions. All partials of $T$ are rational expressions in $x,B,T$ over $K$ by implicit differentiation.

For $k=1,2,3$ let
$$
 \Delta_k=\sum_{i=0}^k
 \frac{\partial_1^i\partial_2^{k-i}T}{i!(k-i)!}
                 \mathcal A^i(\mathcal A')^{k-i}.
$$
If any partial of order $k$ is nonzero then $\Delta_k$ is transcendental over $\mathbb C(x)$ by the independence above, which persists for $\mathcal A,\mathcal A'$ over the algebraic extension by $T$ of $\mathbb C(x,B)$. Choose a fixed $j_k>0$ with $[x^{j_k}]\Delta_k\ne0$. We claim
$$
 p^{2k}[x^{krp+j_k}]T\equiv
       (-\chi_{-4}(p)c^p)^k[x^{j_k}]\Delta_k\ne0\pmod p.              \tag{A4}
$$

Here are details for a possibly singular initial polynomial. Put $d_0=\operatorname{ord}_x P_T$ and let $J$ be the truncation of $T$ before some fixed $M>d_0$. Substituting $J+x^M U$ for $T$ and dividing by $x^{M+d_0}$ gives an equation with linear constant equation for $U(0)$ of nonzero slope. This follows by expansion around $T$ or $J$. Thus any algebraic Taylor series over $K(x)$, using this argument without $B$, is integral away from finitely many primes. Apply it in particular to $\theta$.

Truncate each entry of $B$ strictly before $N=rp-1$ to obtain $B_0$. This is $p$-integral by (A1), and the same implicit recursion with $B_0$ gives a $p$-integral solution $T_0$ agreeing with $T$ through degree $N-O(1)$. Indeed only a fixed power of $x$ was divided out. In the equation with inputs $B_0+\lambda(B-B_0)$ expand in $\lambda$ around $T_0$ by implicit differentiation in the Laurent field. The term of degree $l\ge1$ has order at least
$$
                             lN-(2l-1)d_0 .
$$
To see this, each input difference has order at least $N$. Solving for the linear unknown costs $d_0$, and every product of two or more lower positive-degree terms has saved at least $2d_0$ compared with $l(N-2d_0)$. The linear input term at $l=1$ gives the same bound. This proves the estimate by induction, so setting $\lambda=1$ converges formally and gives $T$ by uniqueness at the fixed jet.

For each fixed $l$ the implicit Taylor coefficients at $(B_0,T_0)$ are $p$-integral Laurent series with pole order bounded independently of $p$, using the unit leading coefficient of the derivative. They agree with the corresponding full coefficients in every fixed finite range for all large $p$. At $krp+j_k$ terms with $l>k$ are absent. Terms with $l<k$ vanish after scaling and reduction since each input coefficient needed through $krp+O(1)$ loses at most $p^2$ by (A1), as $kp+O(1)<p^2$. For $l=k$ every input difference uses a fixed offset from $rp$, with negative offsets allowed. Now (A3) gives exactly (A4).

## The row cost and the remaining coefficient field

All order-$k$ partials vanish exactly when $T$ is polynomial in $B$ of total degree below $k$ with coefficients algebraic over $K(x)$. For order one, differentiate the monic minimal polynomial over $K(x,B)$. If both derivatives of $T$ vanish, the resulting relations of lower degree in $T$ force the partials of all coefficients to vanish by minimality. Rational functions in two independent variables with both partials zero lie in $K(x)$. For higher orders the partials of order $k-1$ are therefore algebraic over $K(x)$. Subtract the homogeneous polynomial of degree $k-1$ with these divided derivatives as coefficients and descend by induction. The converse follows by differentiation. The procedure also shows that each recovered coefficient belongs to $K(x,B,T)$, so is meromorphic after every template substitution.

At $krp+j_k$ each fixed lcm width contributes at most one power of $p$, and a width below $1/(kr)$ eventually contributes none. The fixed positive offset also defeats a factor $n^a$ at index $n$. Thus when the $k$th partials do not all vanish, at least $2k$ widths are $\ge1/(kr)$. This applies to all smaller positive orders too. The cumulative cost floors are $2/r$, $3/r$ and $11/(3r)$, respectively. They use the actual reduced coefficients, even in the presence of algebraic twists and singular initial branches.
