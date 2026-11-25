# Dyadic reflection, even zeta values and odd-weight height obstructions

For an integer $w\ge0$ let
$$
 f_w(u)=\sum_{t\ge0}\frac{(-u/(2-u))^t}{(2t+1)^w}\in\mathbb Q[[u]].
$$
Write $f_{w,2}$ for the continuation given by its Taylor series in $u$ over $\mathbb Q_2$. On the full open disk $|u|_2<2$ it satisfies
$$
 u f_{w,2}(u)=(-1)^w(2-u) f_{w,2}(2-u).                                  \tag{1}
$$
For $s\ge1$ its even endpoints are $f_{2s,2}(1)=\zeta_2(2s)$ in the Kubota–Leopoldt convention. For $s\ge0$ every odd-weight endpoint $f_{2s+1,2}(1)$ is **zero of order one**. At weight two the [Ramanujan identification](dyadic-endpoint.md) also gives $f_{2,2}(1)=\eta$ for the signed recurrence used in PR #41. These assertions concern the rational germ in the specified coordinate at the dyadic place.

## Interpolating the polynomial weights

For a nonnegative integer $K$, or $K=-w$, put $h_K(t)=(2t+1)^K$. Replace the coefficient $(2t+1)^{-w}$ in the definition by $h_K(t)$ and denote the resulting germ by $A_K(u)$. Its constant term is $1$. For $j\ge1$ its coefficient at $u^j$ is $(-1)^j2^{-j}\Delta^{j-1}h_K(1)$ with the forward difference operator $\Delta$. This follows from the binomial expansion of $(2-u)^{-t}$. Expand $(1+2t)^K$ in powers $2^a t^a$ with integral binomial coefficients. The value $\Delta^{j-1}t^a$ at $1$ vanishes for $a<j-1$ and is divisible by $(j-1)!$ otherwise, by expanding in falling factorials. For negative $K$ the binomial expansion converges at every $t\in\mathbb Z_2$. Hence
$$
 v_2([u^j]A_K)\ge v_2((j-1)!)-1.
$$
The bound is uniform in $K$ and grows as $j-O(\log(j+1))$. The germs converge in the coefficient Gauss norm at every radius $1\le R<2$. At fixed $w$, set $K_N=2^N-w\ge0$. For each nonnegative $t$, $(2t+1)^{2^N}\to1$ in $\mathbb Q_2$; for example every odd square is $1$ modulo $8$ and repeated squaring increases the precision. The coefficient formula and the uniform tail bound now give $A_{K_N}\to f_{w,2}$ in each of these Gauss norms.

For $K\ge0$ the same difference formula makes $A_K$ a polynomial. Its exponential generating function over $\mathbb Q[[T,u]]$ is
$$
 A(T,u)=\sum_{K\ge0}A_K(u)\frac{T^K}{K!}
       =\frac{(2-u)e^T}{2-u+ue^{2T}}.
$$
Indeed, summing the powers of $-u e^{2T}/(2-u)$ gives this expression. It obeys $uA(T,u)=(2-u)A(-T,2-u)$, an identity of rational functions of $u$ with formal expansions in $T$. Comparing coefficients gives the reflection for polynomial weights. The substitution $u\mapsto 2-u$ preserves the radius-$R$ disk for $1\le R<2$ and is bounded in its Gauss norm. Passing to $K_N$ proves (1).

At $u=1$, the generating function is $1/(2\cosh T)$, with coefficients $E_K/(2K!)$ for signed Euler numbers $E_K$. For even $K$, $E_K/2=L(-K,\chi_{-4})$. For example, the generating function of the generalized Bernoulli numbers attached to $\chi_{-4}$ is $T(e^T-e^{3T})/(e^{4T}-1)=-T/(2\cosh T)$, and $L(1-n,\chi_{-4})=-B_{n,\chi_{-4}}/n$. The two-adic Teichmüller character is $\omega_2=\chi_{-4}$ on odd integers. Consequently $\zeta_2(-K)=L(-K,\chi_{-4})$ for even $K$, since the interpolation twist is $\omega_2^{-K-1}$ and the character vanishes at $2$. For $w\ge2$ even, continuity at $w$ gives $f_{w,2}(1)=\zeta_2(w)$. For odd $w$, (1) itself gives $f_{w,2}(1)=0$. [Beukers, *Irrationality of some p-adic L-values*, introduction and §13](https://webspace.science.uu.nl/~beuke106/padicL.pdf)

Every even $E_K$ is odd: compare coefficients in $\cosh T\cdot\operatorname{sech}T=1$ and use $\sum_{j\text{ even}}\binom Kj=2^{K-1}$ for $K\ge2$ even. Thus all even-weight endpoints have valuation $-1$, including $f_{0,2}(1)=1/2$ from $f_0(u)=(2-u)/2$. For $w\ge1$ coefficient differentiation in $z=u/(2-u)$ gives
$$
 u(2-u)f'_w(u)+ f_w(u)=f_{w-1}(u).
$$
It follows that $f'_{2s+1,2}(1)=f_{2s,2}(1)\ne0$, proving simplicity. Also $f'_{2s,2}(1)=-\zeta_2(2s)$ for $s\ge1$.

## Cost of high Taylor contact at odd weight

Fix an odd $w\ge1$. At the real endpoint $f_w(1)=\beta(w)$ is transcendental. For $w=1$ it is $\pi/4$. At every positive odd weight $2s+1$ it is a nonzero rational multiple of $\pi^{2s+1}$, from the secant expansion $2\sum_{s\ge0}\beta(2s+1)z^{2s}=\pi/(2\cos(\pi z/2))$. [Dirichlet beta function, positive odd values](https://mathworld.wolfram.com/DirichletBetaFunction.html)

Let $P(y,X)$ be integral of bidegree at most $(n,m)$ with centered coefficient height $H$ and $P(u-1,f_w(u))=O(u^M)$. Write $W(X)=P(0,X)$, and suppose $W(0)\ne0$. For $M/n\to\lambda>1$, $m=o(n)$,
$$
 \liminf_{n\to\infty}\frac{\log H}{n}\ \ge\ (\lambda-1)\log2.            \tag{2}
$$
Indeed for fixed $1<R<2$ choose $C=\max(1,\|f_{w,2}\|_R)$. Integrality gives $\|P(u-1,f_{w,2})\|_R\le R^n C^m$. Matching and $f_{w,2}(1)=0$ yield $|W(0)|_2\le R^{n-M} C^m$. The nonzero integer $W(0)$ satisfies $H\ge|W(0)|\ge1/|W(0)|_2$. Take the limit inferior, then let $R$ increase to $2$. In particular the proposed subexponential height is impossible for the actual odd-weight germs in the high-contact range.

The modular target can still be attained at the familiar indices. For any fixed odd prime $p$, take $n=(p^k-1)/2$ and $n<M\le2n$. In $\mathbb Z_{(p)}[[u]]/(u^M)$, write $g=p^{wk}f_w$ for the scaled Taylor prefix. It is integral, and its reduction has order exactly $n$. In the original summation, $2t+1$ has valuation $k$ first at $t=n$ and all denominators through $t<M$ have valuation at most $k$; the substitution $u/(2-u)$ has $p$-unit linear coefficient. Thus the $M$ columns $u^i$ for $0\le i<n$ and $u^j g$ for $0\le j<M-n$ have a triangular reduction with nonzero diagonal. They form a basis of the truncated module over $\mathbb Z_{(p)}$. Solve $A(u)+B(u)g(u)\equiv(1-u)^{-1}\pmod{u^M}$ in this basis. Then
$$
 1+(u-1)[A(u)+B(u)p^{wk}X]
$$
has contact $M$, degree in $u$ at most $n$, and exact constant endpoint one. Clearing denominators and multiplying by an integer unit modulo $p$ gives an integral form with constant endpoint $c\equiv1\pmod p$. Multiplying by any $S\in\mathbb Z[X]$ supplies exact endpoint $cS(X)$, with interior $X$-degree at most $\deg S+1$. In particular the nonzero constant residues required by the cyclotomic profiles are attainable for odd weights even though (2) forces a positive height exponent there.

Run `python -B replay_dyadic_weights.py` for the [exact finite checks](replay_dyadic_weights.py).
