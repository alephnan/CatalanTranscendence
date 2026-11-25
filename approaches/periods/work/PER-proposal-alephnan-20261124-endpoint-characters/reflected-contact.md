# Exact contact at the opposite endpoint

Let an integral polynomial $P(y,X)$ of bidegree at most $(n,m)$ and centered coefficient height $H$ have original contact $P(u-1,f(u))=O(u^M)$. The [dyadic pullback](dyadic-endpoint.md) supplies a second rational germ
$$
 g(v)=f_2(2-v)=\frac{v}{2-v}f(v)=zF(z),\qquad z=\frac v{2-v}.
$$
Here the identity is between Taylor germs in $v$ for the specified dyadic continuation. Define
$$
 C_j=[v^j]P(1-v,g(v)),\qquad K=\operatorname{ord}_{v=0}P(1-v,g(v)).
$$
Infinite order is allowed. Every proposed short moving-degree lift with $m\to\infty$, $m=o(n)$, $M/n\to\lambda>0$ and $\log H=o(n)$ has
$$
 P(1,0)=0\text{ eventually},\qquad
                \liminf \frac{K\log m}{n}\ge\frac{\lambda\log2}{4}.       \tag{1}
$$
In particular the lower-contact routes at $19/24$ and $7/8$ both require an increasing number of additional *exact rational equations* on the mixed coefficients.

## Integral translation and the first surviving coefficient

The [Taylor coefficient formula](odd-square-fibers.md) gives $2f_2(u)\in\mathbb Z_2[[u]]$, convergent on the closed unit disk. Therefore
$$
 2^m P(u-1,f_2(u))=u^M A(u),\qquad A\in\mathbb Z_2[[u]]
$$
with $A$ convergent there. At $u=2-v$, $A(2-v)$ has 2-integral coefficients by binomial translation. Multiplying by $(2-v)^M$ gives $v_2(C_j)\ge M-m-j$ for $0\le j\le M$. In particular $2^{M-m}$ divides the integer $P(1,0)$ for $M\ge m$. Its ordinary absolute value is at most $(n+1)H$, giving the first conclusion in (1).

If $K$ is finite, $(2-v)^M$ is nonzero at $v=0$ in characteristic zero, so $A(2-v)$ itself has order $K$. At its first surviving term one obtains the stronger bound
$$
                              v_2(C_K)\ge M-m.                               \tag{2}
$$
For later $j$, the same product gives $v_2(C_j)\ge M-m-(j-K)$.

Let $L(h)$ be the lcm of the positive odd integers at most $h$ and define
$$
                  D_j=\prod_{i=1}^{\min(j,m)} L(\lfloor2j/i\rfloor)^2,
                 \qquad D_0=1.                                              \tag{3}
$$
The odd denominator of $C_j$ divides $D_j$. Indeed in a coefficient of $g(v)^a$ write $g(v)=\sum_{k\ge1}(-1)^{k-1} z^k/(2k-1)^2$. In each contributing product the positive indices have sum at most $j$. Ordered in decreasing size, the $i$th index is at most $j/i$. The substitution $z=v/(2-v)$ contributes only powers of two to denominators. The factors $(1-v)^h$ are integral. By (2), when $M\ge m$ the rational $D_K C_K$ is a nonzero integer divisible by $2^{M-m}$. Thus
$$
                              2^{M-m}\le D_K|C_K|.                          \tag{4}
$$

For $1\le T\le n/2$ let $r=T/n$. On $|v|=r$, $|z|\le1/3$ and $|zF(z)|\le1/2$ by the geometric series. Cauchy's inequality gives, uniformly for $0\le j\le T$,
$$
     |C_j|\le(n+1)(m+1)H(1+T/n)^n(n/T)^T
            \le(n+1)(m+1)H(\mathrm e n/T)^T.                               \tag{5}
$$
For $T,m\to\infty$ set $d=\min(T,m)$. The prime number theorem implies
$$
                              \log D_T\le(4+o(1))T\log d.                    \tag{6}
$$
For any $\delta>0$, $\log L(h)\le(1+\delta)h$ above a fixed cutoff, by the Chebyshev form of that theorem. The remaining summands in (3) contribute $O_\delta(T)$, giving $4(1+\delta)T\sum_{i\le d}1/i+O_\delta(T)$. This proves (6). [Prime number theorem](https://dlmf.nist.gov/27.2)

Take $T=\lfloor c n/\log m\rfloor$ for $0<c<\lambda\log2/4$. If $K\le T$, (4) and (5) imply $(M-m)\log2\le(4c+o(1))n$, since $T\log(\mathrm e n/T)=o(n)$, $D_K\mid D_T$, and $\log d\le\log m$. This contradicts the choice of $c$ and proves (1). Two finite consequences at $M=\lfloor19n/24\rfloor$ use the exact first bound of (5). If $n=1000$, $m=18$ and $H\le2^{16}$, then $K\ge35$. If $n=10000$, $m=54$ and $H\le2^{80}$, then $K\ge257$. Both are implications for every lift at the stated height.

## The leading odd-denominator cost is sharp even after exact matching

Fix an arbitrary integral endpoint $S(X)$ of degree at most $m$, a nonnegative $M$, and $n\ge M+k+1$. Among integral $P$ with exact endpoint $P(0,X)=S(X)$, original order at least $M$ and reflected order exactly $k$, consider the maximum odd denominator of $C_k$ in lowest terms. As $m,k\to\infty$ its logarithm is
$$
                           (4+o(1))k\log\min(m,k).                            \tag{7}
$$
There is no height restriction in (7). The upper bound is (3) and (6). For each odd prime $p\le2k-1$ let $\ell=(p+1)/2$ and $a=\min(m,\lfloor k/\ell\rfloor)$. Put $B(z)=zF(z)$ and truncate $B_{<\ell}$ before the first coefficient with denominator divisible by $p$. The polynomial
$$
                          z^{k-a\ell}(X-B_{<\ell}(z))^a
$$
has $z$-degree at most $k$, and its substitution at $X=B(z)$ has order $k$ with leading coefficient of valuation $-2a$ at $p$. Homogenize it by $(1+y)^k$ at $z=(1-y)/(1+y)$, and clear denominators with a positive integer prime to $p$. At $y=1-v$ the substitution has linear term $v/2$ and the homogenizing factor has constant $2^k$, both units at $p$. Then multiply by $(1+y)^M$, imposing the original contact with unit factor $2^M$ on the reflected leading coefficient.

Add the polynomials for all these primes before imposing the endpoint, obtaining $V$. For prime $p$ its own contribution to $C_k$ equals $(-1)^{a(\ell-1)}2^M d_p/p^{2a}$ for the chosen denominator-clearing integer $d_p$ prime to $p$: the linear substitution contributes $2^{-k}$ and the homogenizing factor $2^k$. Every other prime's contribution is $p$-integral. The sum therefore has valuation exactly $-2a$ at each such $p$, and $V$ has reflected order exactly $k$. Add
$$
                     (1+y)^M(1-y)^{k+1}\{S(X)-V(0,X)\}
$$
to impose the exact endpoint while preserving both orders and the leading coefficient. The assumed degree bound allows this correction. Thus the logarithm of the attained odd denominator is at least
$$
 2\sum_{i\le\min(m,k)}\ \sum_{\substack{p\le2k/i-1\\p\ \mathrm{odd\ prime}}}\log p
                 =(4+o(1))k\log\min(m,k).
$$
The last estimate uses the prime number theorem with the same fixed-cutoff summation as (6), now for $\vartheta(h)$. The additive $-1$, omission of 2, and bounded arguments cost $O_\delta(k)$. This proves (7). In particular the previously imposed equations alone allow the full leading denominator cost used in (1).

## Reflection and the transition at unit contact ratio

Write
$$
 P^\vee(y,X)=(1-y)^m P\left(-y,\frac{1+y}{1-y}X\right).
$$
This integral polynomial has endpoint $W=P(0,X)$, $X$-degree at most $m$, $y$-degree at most $n+m$ and height at most $(n+1)2^m H$. Its original contact is exactly the reflected order $K$, since the factor $(2-v)^m$ at $y=v-1$ is a unit of $\mathbb Q[[v]]$. Applying the transform twice gives $(1-y^2)^m P$. Simple repetition therefore returns the original form up to this explicit factor.

The two multiplicities can jointly improve the dyadic bound at $W(\eta)$. For $R_0=2^{1-\epsilon}$ with $0<\epsilon\le1/2$, the analytic function $E(u)=P(u-1,f_2(u))$ is divisible by $u^M(u-2)^K$ on the disk of radius $R_0$ if $K$ is finite. Indeed the translated Taylor expansion converges at the same radius since $|2|_2<R_0$. Division by a zero removes a linear factor on the disk, directly by that translated expansion. The Gauss norm of each factor is $R_0$, and $|1|_2=|1-2|_2=1$. The [Gauss estimate for the actual germ](dyadic-endpoint.md) therefore yields
$$
 v_2(W(\eta))\ge(1-\epsilon)(M+K-n)-m\log_2(4/\epsilon).                  \tag{8}
$$
If the reflected order is infinite, $E$ vanishes on the entire disk and $W(\eta)=0$. Suppose $M\le n$, $M/n\to1$, $m\log m=o(n)$ and
$$
 \limsup \frac{(n-M)\log m}{n}<\frac{\log2}{4}.
$$
If $\log H=o(n/\log m)$ and the primitive part of $W$ is irreducible of unbounded degree, these hypotheses would force transcendence of $\eta$ as well as $G$. Indeed choose $\epsilon\downarrow0$ slowly enough that $m\log(4/\epsilon)=o(n/\log m)$, possible since $m\log m=o(n)$. For finite $K$, equations (1) and (8) give
$$
 \liminf \frac{\log m}{n}v_2(W(\eta))
 \ge \frac{\log2}{4}-\limsup \frac{(n-M)\log m}{n}>0.
$$
If $\eta$ were algebraic, $W(\eta)\ne0$ eventually, hence $K$ would be finite. The [norm bound](dyadic-endpoint.md) would give $v_2(W(\eta))=O_\eta(m+\log((m+1)H))=o(n/\log m)$. The real assertion follows from the [original endpoint estimate](low-contact.md) since $L_1>0$. At the fixed ratios $19/24$ and $7/8$, the guaranteed additional order in (1) is sublinear and does not by itself offset $n-M$ in (8).

## Arbitrary linear contact at both centers before prescribing the residue

For any fixed $\lambda,\kappa>0$, $m\to\infty$, $m=o(n)$, there exist nonzero integral mixed polynomials of bidegree at most $(n,m)$ with $M=\lfloor\lambda n\rfloor$ original and $k=\lfloor\kappa n\rfloor$ reflected Taylor rows zero, $P(0,X)\ne0$ over $\mathbb Q$, and
$$
                        \log H=O_{\lambda,\kappa}\big(n\log(m+1)/m\big).
$$
In particular both rates can equal $19/24$. Thus the two contact requirements themselves are compatible with subexponential height. Achieving the specified modular endpoint remains a separate condition.

For row index $t\ge1$, the common integer
$$
               A_t=2^t\prod_{i=1}^{\min(m,t)} L(2\lfloor t/i\rfloor+1)^2
$$
clears the denominators of every centered monomial in either Taylor row. Use the sorted-index argument of (3) on $F(z)^a$. Zero indices have denominator one and $g^a=z^aF^a$ only shifts the available degree. Substituting $z=u/(2-u)$ in $z^b$, $b\ge1$, gives the coefficient $2^{-h}\binom{h-1}{b-1}$ at $u^h$ for $h\ge b$. The centered polynomial factor contributes integral binomials. In both systems $A_0=1$ suffices. Since $\log L(x)=O(x)$, we have $\log A_t=O(t(1+\log(m+1)))$. On the circle of radius $1/2$, both series have modulus at most $3/2$, as do the centered $y$ variables. Each raw entry of either index-$t$ row consequently has ordinary absolute value at most $2^t(3/2)^{n+m}$.

Let $N=(n+1)(m+1)$ and $s=M+k$. On the integer coefficient box $\{0,\ldots,H\}^N$, the $s$ cleared rows have at most
$$
 H^s\prod_{\text{rows of index }t}\big(3N A_t 2^t(3/2)^{n+m}\big)
$$
possible joint outputs for $H\ge1$. The logarithm of the product is $O_{\lambda,\kappa}(n^2(1+\log(m+1)))$, and $N-s\asymp nm$. Taking $\log H$ just above this log-product divided by $N-s$ gives more inputs than outputs. A nonzero difference matches both systems. Removing its maximal exact factor $y^b$ preserves both orders since $y=\pm1$ at the matching centers. The resulting polynomial retains the height bound and has nonzero rational endpoint.

One can even place an irreducible factor in almost the entire degree of the reduced endpoint. Choose $q=2\cdot3^{j-1}\to\infty$ with $q=o(n)$ and make the two-center construction with $t=\lfloor\sqrt q\rfloor$ in place of $m$. Multiply the resulting form by $S(X)=1+X^{q/2}+X^q$. Both linear contacts persist, the centered height grows by at most a factor of three, and the new endpoint has degree between $q$ and $q+t$. For an integral polynomial take its primitive part by dividing by its coefficient gcd. By Gauss's lemma the new primitive endpoint is, up to sign, $S$ times the old primitive endpoint. Its nonzero reduction modulo five contains the irreducible degree-$q$ factor $S$ and has total degree in $[q,q+t]$. The irreducibility calculation is in the [all-index criterion](low-contact.md). The complementary degree is $o(q)$ but can grow without bound. Indeed $S(G)\to1$, so the small real value can still be carried entirely by that complement. Excluding a fixed quadratic factor there would already be further progress.

[Exact reflected-jet and denominator checks](replay_reflected_contact.py)
