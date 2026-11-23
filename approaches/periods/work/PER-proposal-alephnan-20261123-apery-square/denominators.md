# The exact common odd denominator

Let $P(X)=\sum_{i=0}^d c_i X^i\in\mathbb Z[X]$ have exact degree $d\ge1$ and let $s_n=\sum_i c_i u_n^{d-i}v_n^i$. All statements concern the reduced rational coefficients of this termwise construction. For a nonzero integer $b$, $b_{\rm odd}$ denotes the odd part of $|b|$. Put $D_M=\operatorname{lcm}(1,\ldots,M)$ for $M\ge1$ and $D_M=1$ for $M\le0$. Define

$$
 L_N(P)=\operatorname{lcm}_{0\le n\le N}\operatorname{den}_{\rm odd}(s_n),
 \qquad \operatorname{den}(0)=1 .
$$

**Theorem.** For all sufficiently large $N$,
$$
 L_N(P)=\frac{(D_{2N-1})_{\rm odd}^{\,2d}}{(c_d)_{\rm odd}} .
\tag{5}
$$
If $|c_d|$ is a power of two, (5) holds for every $N\ge0$. In general it suffices that $2\lfloor\log_p(2N-1)\rfloor>\nu_p(c_d)$ for every odd $p\mid c_d$, with $N\ge1$. In particular $\log L_N(P)/N\to4d$. The common denominator is taken over the whole prefix. Individual indices need not attain it.

## 1. A prime power at its first possible index

Normalize $\nu_p(p)=1$ and put $\nu_p(0)=+\infty$. Zudilin's companion Theorem 1, (3), proves that for every odd prime $p$ we have $\nu_p(u_n)\ge0$ for all $n$ and $\nu_p(v_n)\ge-2\nu_p(D_{2n-1})$. The powers of two in that statement are immaterial here. The inputs required below are exactly these odd-prime upper bounds on denominators. [Zudilin, arXiv:math/0210423v1, §1, Theorem 1](https://arxiv.org/pdf/math/0210423)

Fix any odd prime $p$ and $k\ge1$. Set $m=(p^k-1)/2$ and $a=m+1$. The [adjacent determinant](asymptotics.md) satisfies
$$
 p^{2k}W_m=(-1)^m\frac{h(m+1)}{8(m+1)^2}\equiv(-1)^m\pmod p .
$$
Indeed $m+1\equiv1/2$ and $h(1/2)=2$. For every $n\le m$ the bound on $v_n$ gives $\nu_p(v_n)\ge-2(k-1)$ since $2n-1<p^k$. At $a$, it gives $\nu_p(v_a)\ge-2k$. Now multiply $W_m=u_m v_a-u_a v_m$ by $p^{2k}$. Its second term vanishes modulo $p$, while both factors of the first term are $p$-integral after scaling $v_a$. Consequently
$$
 \nu_p(u_m)=0,\qquad \nu_p(v_a)=-2k,\qquad
 p^{2k}v_a\equiv(-1)^m/u_m\pmod p .
\tag{6}
$$
This includes $p=3,5$ and arbitrarily large powers of a fixed prime.

## 2. Extracting the highest power of v

Fix $N\ge1$ and write $K=\nu_p(D_{2N-1})$ and $e=\nu_p(c_d)$. If $K=0$ every coefficient through $N$ is $p$-integral. Suppose $K\ge1$ and $2K>e$. At $a=(p^K+1)/2\le N$, the highest term $c_dv_a^d$ has valuation $e-2dK$. Every lower term at every $n\le N$ has valuation at least $-2(d-1)K$, strictly greater. The highest term at any $n\le N$ has valuation at least $e-2dK$. The minimum over the whole prefix is therefore exactly $e-2dK$.

For $p\nmid c_d$, this settles all $K$. For each of the finitely many other odd primes the strict inequality holds eventually. Multiplication of the prime powers gives (5). The prime number theorem in the form $\log D_M=M+o(M)$ gives the stated rate since removing the two-part changes the logarithm by $O(\log M)$. [Zudilin v3, introduction, lcm form of the prime number theorem](https://arxiv.org/pdf/math/0201024)

For a quadratic, the very first denominator at $n=(p+1)/2$ already contains $p^4$ for every odd prime outside the leading coefficient. The [finite-shift theorem](shifts.md) decides whether combining neighboring terms can cancel these denominators.
