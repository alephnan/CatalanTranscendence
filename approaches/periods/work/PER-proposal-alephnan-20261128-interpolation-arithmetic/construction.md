# Positive integer weights that remove the large primes

Retain $A_\ell,C_\ell,a_j,c_j,U,V,P/q$ and the integer mass $S$ of [Theorem 1](prime-floor.md). A coefficient at level $j$ will mean the increment $(a_j,c_j)=(A_j-A_{j-1},C_j-C_{j-1})$.

**Theorem 2.** For every sufficiently large $N$ there are nonnegative integer weights with $w_N>0$, mass $O(N^2/\log N)$ and support of size $O(N/\log N)$ such that the *reduced* denominator $q$ is coprime to all but $o(N/\log N)$ primes up to $2N$. The least supported cutoff tends to infinity and the resulting rationals converge to $G$ from below. For any fixed $0<\delta<1$, there is a version with support at cutoffs $\ell\ge\delta N/2-2$ and the same conclusion for primes $\delta N<p\le2N$. Its real error is $O_\delta(2^{-\delta N/2}N^{-3/2})$. In particular the order of the mass and the order of the support needed to suppress the prime-square obstruction at polynomial mass are sharp. Factors above $2N$ enter the separate height estimate in Theorem 3.

### The first coefficients at a prime

Let $p\ge5$ be a prime with $p^2>2N+1$, $k=(p-1)/2$, and $\rho=(-1/2)^k\bmod p$. Through degree $N$, the scaled functions $pf_1,p^2f_2,p^3f_1f_2$ have integral coefficients at $p$. The first possibly singular summands of both $f_1,f_2$ are their $Y^k/p^w$ terms. The first cubic term in $f_1f_2$ is in degree $2k=p-1$, with $p^3 c_{p-1}\equiv\rho^2=1$. In degrees below $p-1$, $p^2c_j$ is integral. At $k,k+1$ one obtains
$$
 \begin{pmatrix}p a_k&p a_{k+1}\\p^2c_k&p^2 c_{k+1}\end{pmatrix}
 \equiv
 \rho\begin{pmatrix}1&k/2\\1&k/2-1/6\end{pmatrix}\pmod p .              \tag{5}
$$
Indeed $[u]f_1=-1/6$, and the relative linear term of $(1-u/2)^{-k}$ is $k/2$. Terms in the product using the single pole of $f_1$ and a regular coefficient of $f_2$ vanish upon scaling by $p^2$. Thus the determinant is $-\rho^2/6$, a unit. Both $a_j,c_j$ are $p$-integral for $j<k$.

### Clearing nearly all primes at the sharp mass

Start with the primes $\sqrt{2N+1}<p\le2N$ for which $k+1\le N$ and $p\ge5$. Reserve the two-coordinate block $[k,k+1]$ and, when $p-1\le N$, the one coordinate $p-1$. Keep a subset with disjoint blocks across primes, for example by retaining primes in increasing order when their coordinates are free. A collision can only involve twin primes or a pair of primes $p,2p-1$ or $p,2p-3$. Their total number is $o(N/\log N)$. Indeed for each fixed pair pattern $p,ap+b$, any fixed prime $\ell>3$ coprime to $ab$ rules out one nonzero residue modulo $\ell$, apart from $ap+b=\ell$. On primes $p$, the fixed-modulus prime number theorem for a finite product of such $\ell$ gives upper relative density at most $\prod_\ell(1-1/(\ell-1))$. This tends to zero as the finite product expands. Discarding primes at the cutoff endpoints costs $O(1)$. [Fixed-modulus prime number theorem, Kedlaya, Theorem 5.10](https://kskedlaya.org/ant/chapter-5.html)

Give each reserved coordinate $j$ for a prime $p$ a budget of $p-1$. Its $p-1-t_j$ units at cutoff $j-1$ and $t_j$ units at cutoff $j$ contribute
$$
 (p-1)(A_{j-1},C_{j-1})+t_j(a_j,c_j),\qquad 0\le t_j<p.
$$
In addition put one unit at cutoff $N$. Include *all* the constant terms at the outset, with $t_j=0$. Process the disjoint blocks in decreasing order of their indices.

* At a cubic block set $p^3 V\equiv0\bmod p$ by its unit $p^3c_{p-1}$. Every later increment has smaller index and preserves this equation. If this block is absent, $p^2 V$ was already integral.
* At $[k,k+1]$ the current $pU,p^2V$ are integral. Solve the two equations $pU\equiv1$ and $p^2V\equiv0\bmod p$ using (5), taking both representatives in $[0,p-1]$. Later increments have index below $k$ and preserve both residues. This gives $v_p(U)=-1$, $v_p(V)\ge-1$, so $p\nmid q$.

There are at most three slots per retained prime and $O(N/\log N)$ such primes by the prime number theorem. Total mass is at most $1+3\sum_{p\le2N}p=O(N^2/\log N)$ and the support has the stated cardinality. Least supported index is at least $(\sqrt{2N+1}-3)/2$, which proves convergence and the sign by convexity and PR #77's real asymptotic. Starting instead with $p>\delta N$ gives the proportional-support version by the same argument. The top-half bound in [Theorem 1](prime-floor.md) shows the support order is necessary for polynomial mass. The normalization $w_N\ge1$ fixes the last cutoff independently of the prime set.

The [full-height construction](saturation.md) takes larger polynomial weights to control the remaining denominator, including its unsieved prime factors. It uses the same cutoffs and the first-pole equations above.
