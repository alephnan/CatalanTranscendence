# Short integer forms in a basis centered at the evaluation point

Let $F(z)=\sum_{r\ge0}(-z)^r/(2r+1)^2$ near zero, $E(t)=F(t/(1-t))$, and $f(u)=E(u/2)$. Use $y=u-1$ for the coefficient polynomials. Taylor matching takes place at $u=0$, while the real numerical endpoint is $u=1$, $y=0$, $f(1)=G$. Keep the degree $s$ in $X$ fixed, let $n\to\infty$, and take $M=\lfloor\lambda n\rfloor$ with $1<\lambda<s+1$. Put
$$
 H_s=\sum_{i=1}^s1/i,\quad D=2H_s\lambda^2+\lambda\log2,
 \quad c=D/(s+1-\lambda),\quad L=\lambda\log2-\log3 .
$$
All logarithms are natural. We use $\lambda>\log_2 3$ when $L>0$ is needed.

**Theorem 1.** For every $h>c$ and all sufficiently large integers $n$, there exists $P\in\mathbb Z[y,X]$ of bidegree at most $(n,s)$, maximum coefficient at most $e^{hn}$ in absolute value, satisfying
$$
 R(u)=P(u-1,f(u))=O(u^M),\qquad W(X)=P(0,X)\ne0 .
$$
The function $R$ is not identically zero. Every form with these degree, height and order bounds satisfies, for each fixed $j\ge0$,
$$
 |R^{(j)}(1)|\le \exp((h-L)n+o(n)),\qquad
 \|W\|_1\le(s+1)e^{hn}.                                      \tag{1}
$$
The polynomial may be divided by its content and given positive leading sign in the $j=0$ estimate. Its value may be zero. For fixed $\lambda>\log_2 3$, taking $h=2c$ gives $L/h$ of order $s/\log s$ as $s$ increases. Each limit in $n$ keeps $s,\lambda,h,j$ fixed.

### Two analytic places and the odd denominators

With $w(x)=(-\log x)/(4\sqrt{x})$ one has
$$
 E(t)=(1-t)\int_0^1 \frac{w(x)}{1-(1-x)t}\,dx .
$$
Indeed $\int_0^1 x^r w(x)dx=(2r+1)^{-2}$. Put $\mu_k=\int (1-x)^k w(x)dx$ with endpoints 0 and 1. Then $\mu_0=1$, $\mu_k\downarrow0$, and the coefficient of $t^k$ in $E$ for $k>0$ is $\mu_k-\mu_{k-1}$. Its sum of absolute Taylor coefficients is exactly 2. Consequently $|[u^r]f^a|\le2^s2^{-r}$ for all $0\le a\le s$. For the individual column $(u-1)^i f^a$, $i\le n$, the coefficient at row $r$ has absolute value at most $2^s 2^{-r}3^n$ by the binomial theorem, and also at most $2^{s+n}$. Summing the first bound over all columns and the tail $r\ge M$ proves (1), since $\sum_{r\ge M}r^j2^{-r}=O_j(M^j2^{-M})$.

For odd denominators let $L_o(v)$ denote the lcm of the odd positive integers up to $v$, with empty lcm 1. One common odd clearing denominator for the Taylor prefix through $k$ and all powers through $s$ is
$$
 D_s(k)=\prod_{a=1}^s L_o\!\left(\left\lfloor\frac{2k+s}{a}\right\rfloor\right)^2.          \tag{2}
$$
For an individual product for $[z^r]F^b$, the $b$ odd denominator bases sum to $2r+b$. Sort them in decreasing order. Base $a$ divides the $a$th lcm in (2) when $r\le k$. The substitution $z=u/(2-u)$ has odd-integral Taylor coefficients in the sense of integrality at every odd prime, zero constant term and unit linear coefficient at those primes. This proves the bound. The prime number theorem gives $\log D_s(k)=4H_sk+o(k)$ for fixed $s$ and hence $\sum_{k<M}\log D_s(k)=(2H_s+o(1))M^2$. Omitting powers of two from the lcm costs $O(\log k)$. [Prime number theorem, DLMF §27.2](https://dlmf.nist.gov/27.2)

At the prime 2 the Taylor coefficients of $f^a$ all have bounded denominator as $r$ varies. In fact their valuations are $\ge r-O_s(\log(r+2))$, as proved in [the two-place calculation](dyadic.md). Therefore the integer Taylor row at order $k$ can be formed by multiplying by $2^{C_s}D_s(k)$ with a constant $C_s$ independent of $k,n$. The change to the basis $(u-1)^i$ preserves this clearing. The count below keeps the simple archimedean bound $2^{s+n}$ on rows; no gain from common powers of 2 in individual rows is needed.

### Counting, normalization and plentiful short solutions

There are $U=(s+1)(n+1)$ integer unknowns. Inputs in $\{0,\ldots,B\}^U$ give at most $\prod_{k<M}(1+2 U B 2^{s+n+C_s} D_s(k))$ distinct integer Taylor outputs. With $B=\lfloor e^{h_0 n}\rfloor$ for $h_0>c$, the logarithm of the size of the largest fiber is at least
$$
 ((s+1-\lambda)h_0-D+o(1))n^2.                         \tag{3}
$$
Differences from one fixed member of that fiber are distinct integer kernel vectors of coefficient height at most $B$. Take any nonzero one, then remove the common power of $y$ from its coefficient polynomials. Since $y=-1$ at the Taylor origin this preserves the order there. It just shifts coefficient rows in $y$, without increasing their size, and makes $P(0,X)$ nonzero. Take $h_0<h$. This proves existence.

For completeness $F$ is transcendental over $\mathbb C(z)$. For real $v>0$, $vF(v^2)=\int_0^v(\arctan x)/x\,dx$, first by expansion and then by continuation. Splitting this integral at 1 gives $vF(v^2)=(\pi/2)\log v+O(1)$ at infinity. In a proposed nonzero polynomial identity in $v^2,F(v^2)$, take the maximal power $2i-j$ in the asymptotics of the monomials $v^{2i}F(v^2)^j$, then the maximal $j$ among them. The one leading asymptotic term cannot cancel. The invertible changes of variable give the same functional transcendence for $f$. This proves the asserted functional nonvanishing.
