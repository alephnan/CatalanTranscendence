# Algebraic centers that every short Taylor lift must handle

Write $u(v)=8v/(1+v)^2$, $x=3-\sqrt8$, and $A(v)=x(1+v)^2/(1-xv)^2$. Use the inverse $v(u)$ with $v(0)=0$. Let $g$ be a germ such that $g(u(v))$ is holomorphic and bounded on $|v|<1$. The actual Catalan germ has these properties. Put $M=\lfloor\lambda n\rfloor$ with fixed $\lambda>0$ and
$$
 \mathcal L_\lambda(u)=\lambda\log(1/|v(u)|)+\log|A(v(u))|.
$$
The centered integral forms considered here satisfy $\deg_y P\le n$, $\deg_X P\le m$, and $P(u-1,g(u))=O(u^M)$. Their raw endpoints $P(0,X)$ retain exact degree $m$ modulo a fixed prime $p$, and their least irreducible factor degree in $\mathbb F_p[X]$ tends to infinity. A degree-$m$ irreducible reduction suffices. Let $m\to\infty$ and $m=o(n)$. These hypotheses include the [low-contact cyclotomic criterion](low-contact.md).

## A uniform family of necessary field-degree bounds

For each integer $d\ge1$ put $Y=p^{1/d}>1$, $u_d=1-Y$ and $K_d=\mathbb Q(Y)$. If $\beta_d=g(u_d)$ is algebraic, let $e_d=[K_d(\beta_d):K_d]$. Every sequence of such forms satisfies
$$
 \liminf_{n\to\infty}\frac{\log H(P)}n\ \ge\ \frac{\mathcal L_\lambda(u_d)-(d e_d-1)\log Y}{d e_d}. \tag{1}
$$
Here $d$ is fixed before taking the limit in $n$. Thus the existence of a single diagonal with $\log H(P)=o(n)$ forces, simultaneously at every algebraic $\beta_d$,
$$
 e_d\ge\frac{\mathcal L_\lambda(u_d)+\log Y}{\log p}
      =\frac{\lambda}{\log p}\log d+O_{p,\lambda}(1) \qquad(d\to\infty). \tag{2}
$$
In particular $g(u_d)\notin K_d$ for every sufficiently large $d$. For the actual Catalan germ and $p=5$, $\lambda=19/24$, the proposed diagonal would force an algebraic value to have relative degree at least three at $d=1000$ and at least seven at $d=10^6$. These are conditional consequences for other periods; we have not settled their degrees.

**Proof.** The conformal estimate used for the [real endpoint](cyclotomic.md) applies at $v_d=v(u_d)\in(-1,0)$. Indeed $|A(v)^n(u(v)-1)^i|\le1$ for $0\le i\le n$ on the disk. Divide the bounded analytic function $A(v)^n P(u(v)-1,g(u(v)))$ by $v^M$ and apply the maximum principle. Writing $H$ for the largest absolute centered coefficient and bounding the sum over $(n+1)(m+1)$ monomials gives
$$
 |P(-Y,\beta_d)|\le H\exp(-n\mathcal L_\lambda(u_d)+o_d(n)).
$$
Eisenstein at $p$ gives $[K_d:\mathbb Q]=d$. At any prime of $E=K_d(\beta_d)$ above $p$, $Y^d=p$ implies $Y\equiv0$. Consequently $P(-Y,X)$ reduces to the same polynomial as the endpoint. If $\beta_d$ is integral there, its residue belongs to an extension of $\mathbb F_p$ of degree at most $[E:\mathbb Q]=d e_d$. Once the least irreducible factor degree exceeds $d e_d$, it cannot be a root of the endpoint reduction. If $\beta_d$ has negative valuation, the leading coefficient of $P(-Y,X)$ is a unit and its leading term has strictly smaller valuation than all other terms. In both cases $P(-Y,\beta_d)\ne0$.

Choose a fixed positive integer $B$ with $B\beta_d$ integral. Then $B^m P(-Y,\beta_d)$ is a nonzero algebraic integer, since $Y$ is integral. Every embedding of $E$ sends $Y$ to a complex number of modulus $Y$. At each of the other $de_d-1$ embeddings the elementary coefficient bound is
$$
 |P(-\sigma(Y),\sigma(\beta_d))|\le (n+1)(m+1)H Y^n\max(1,|\sigma(\beta_d)|)^m.
$$
This requires no equality between conjugates of the value and evaluations of the germ. Taking the absolute field norm, including $B^{m d e_d}$, gives (1). For fixed $p$, $Y=1+(\log p)/d+O_p(d^{-2})$, $v_d=-(\log p)/(8d)+O_p(d^{-2})$ and $A(v_d)=x+O_p(d^{-1})$. This proves (2).

For the two numerical examples, $Y<1+2/d$ by the first four terms of the binomial expansion of $(1+2/d)^d$, which already exceed five at $d\ge1000$. The defining relation for $v_d$ gives $|v_d|<(Y-1)/8<1/(4d)$. Since $1/6<x<1/5$ and $|v_d|<1/100$, $A(v_d)>1/7$. The exact integer inequalities $4000^{19}>(7\cdot5^2)^{24}$ and $4000000^{19}>(7\cdot5^6)^{24}$ now give the stated bounds.

## One bounded comparison germ obstructs all primes and all positive contact ratios

There exists a single germ $g$ with rational Taylor coefficients, bounded after the same conformal substitution, whose real endpoint $g(1)$ is transcendental and for which no prime and no fixed $\lambda>0$ admit the above diagonals. One may prescribe any finite Taylor prefix of the actual Catalan germ at zero and any positive uniform approximation tolerance on the closed disk. This establishes a limitation of arguments based solely on analytic bounds, finite Taylor data and the free Taylor columns. It does not assert that the actual germ has bounded relative degrees in (2).

Here is a construction. Enumerate the distinct monic irreducible rational polynomials $T_1,T_2,\ldots$ of all algebraic numbers other than the conjugacy class of $x$. Let $R\ge1$ exceed the last Taylor degree to be prescribed. Write $f_*(v)=f(u(v))$. Choose $S\in\mathbb Q[v]$ with the prescribed prefix in $v$ and uniformly close to $f_*$ on the disk. Such an $S$ exists: subtract the Taylor polynomial through degree $R-1$, divide by $v^R$, dilate to $rv$ with $r\uparrow1$, then approximate by a Taylor polynomial with rational coefficients. The boundary continuity of $f_*$ is proved in the [uniform disk estimate](cyclotomic.md). In particular the uniform norm of the comparison can still be taken below $4/3$. Composition back to $u$ preserves rationality and the prefix because $v(u)\in u\mathbb Q[[u]]$ has nonzero linear coefficient.

For $k\ge1$ put $V_k(v)=v^{R+k}\prod_{j\le k}T_j(v)^2$. Each $V_k(x)>0$. Set $b_k=\varepsilon 2^{-k}/(1+\sup_{|v|\le1}|V_k(v)|)$ and $w_k=b_kV_k(x)>0$. Choose a positive rational $q$ such that $q\pi<w_1/2$, and set $\tau=S(x)+q\pi$. This number is transcendental since $S(x)$ is algebraic. Start with $s_0=S(x)$. If $|\tau-s_{k-1}|<w_k/2$, choose a rational $c_k$ with $|c_k|<b_k$ so that $s_k=s_{k-1}+c_kV_k(x)$ satisfies $|\tau-s_k|<\min(2^{-k},w_{k+1}/2)$. Existence follows by rational density, since $(\tau-s_{k-1})/V_k(x)$ has magnitude below $b_k/2$. Then
$$
 g(u(v))=S(v)+\sum_{k\ge1} c_k V_k(v)
$$
converges uniformly on the closed disk, has the specified transcendental endpoint $\tau$, and stays within $\varepsilon$ of $S$. The increasing orders of the terms make every Taylor coefficient rational.

For every prime $p$ and every $d$, $v_d$ is algebraic and cannot be conjugate to $x$, since the rational map $u$ sends $x$ to $1$ and $v_d$ to $1-Y\ne1$. All but finitely many terms vanish at $v_d$. Therefore $g(u_d)\in\mathbb Q(v_d)$, of relative degree at most two over $K_d$ by the quadratic inverse equation. For each $p,\lambda$ choose a fixed sufficiently large $d$ making the right side of (2) greater than two. Formula (1) gives a strictly positive exponential height cost. The same comparison works for every pair $(p,\lambda)$, including parameters for which the underlying endpoint condition is unrestrictedly attainable by the free polynomial $u^M S(X)$ for any integral lift of an admissible residue when $M\le n$.

## A comparison G-function for any finite selection of primes

Fix a nonempty finite set of primes and $\lambda_0>0$. A second construction preserves the same analytic bound, any finite Taylor prefix and arbitrary uniform accuracy, and obstructs every selected prime for every fixed $\lambda\ge\lambda_0$. This comparison is itself a G-function, meaning here that its rational Taylor coefficients and their common denominators through order $n$ grow at most exponentially and that it satisfies a linear differential equation over $\mathbb Q(u)$.

For each selected $p$ choose one $d$ so large that the right side of (2) at $\lambda_0$ exceeds two. Let $T(v)$ be the product of the rational minimal polynomials of the resulting $v_d$. With $S,R$ as above and any sufficiently small nonzero rational $a$, set
$$
 g(u(v))=S(v)+a v^R T(v)\log(1-v/2).
$$
The logarithm is bounded on the closed disk, and the extra term preserves the chosen Taylor prefix. At every selected center $g(u_d)=S(v_d)\in\mathbb Q(v_d)$ has relative degree at most two. At $x$ it is an algebraic number plus a nonzero algebraic multiple of $\log(1-x/2)$, which is transcendental by the Hermite–Lindemann theorem. Thus (1) prevents a subexponential lift. The margin increases with $\lambda$ since $|v_d|<1$.

For the G-function assertion, $v=(u/8)(1+v)^2$ has integral power-series coefficients as a function of $u/8$, by its defining recursion. The logarithmic series $-\sum_{j\ge1} v^j/(j2^j)$ shows that one common denominator through order $n$ divides a fixed integer times $16^n\operatorname{lcm}(1,\ldots,n)$. The latter grows at most exponentially by the standard Chebyshev bound. Analyticity near zero gives exponential coefficient growth. Finally $F=\mathbb Q(u,v)$ has degree at most two over $\mathbb Q(u)$, is stable under differentiation, and the derivative of the logarithm belongs to $F$. The vector space $F+F\log(1-v/2)$ over $\mathbb Q(u)$ has dimension at most four and contains every derivative of this germ. Linear dependence provides the required differential equation. This finite-prime construction has the extra differential and denominator constraints; the preceding all-prime construction does not require them.

The [rational replay](replay_period_obstructions.py) independently checks the two concrete degree inequalities and both representations of the golden-ratio value.
