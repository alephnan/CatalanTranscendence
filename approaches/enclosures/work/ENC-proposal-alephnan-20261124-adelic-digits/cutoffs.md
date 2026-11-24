# Large fixed-prime cancellations can occur at only logarithmically many cutoffs

Use the input, real error and odd denominator $d_N$ from [Theorem 1](bands.md). For each fixed nonzero rational vector $v$ with $X(v)\ne0$ and fixed finite sets of primes $S_1,S_2$, put
$$T_N=q_N^2|X(v)-R_N|\prod_{p\in S_1}|a_N|_p\prod_{p\in S_2}|q_N|_p.$$

**Theorem 4.** For each $\eta>0$, the number of $N\le X$ for which $\log T_N<(4-\eta)N$ is $O_{v,S_1,S_2,\eta}(\log(2X))$. Initial indices with $a_N=0$ can be included in the exceptional set. In particular, even a hypothetical formula $X(v)=G$ of unbounded height, with arbitrary fixed numerator and denominator weights, can only beat Ridout's inequality at logarithmically many cutoffs up to $X$. The result permits an infinite sparse subsequence.

### A short rational difference

Let $1\le N<M$, $L=M-N$, and $C>0$ clear the fixed coefficient denominators. Put
$$D_{N,M}=4096^M(R_M-R_N),\quad
J=\operatorname{lcm}(24N+1,\ldots,24M),\quad I=CJ^2D_{N,M}.$$
The number $I$ is an integer and is nonzero once $N$ is large, because all the interval's increments have the same strict sign there. The archimedean size satisfies $|D_{N,M}|\ll_v 4096^L$. The interval lcm divides
$$\operatorname{lcm}(1,\ldots,24L)\binom{24M}{24L}.$$
Indeed for any $p^e$ dividing an interval term, the interval contains at least $\lfloor24L/p^a\rfloor$ multiples of each $p^a$, and at least one for all $a\le e$. Subtract the valuations of $(24L)!$ using that count. For $a>\lfloor\log_p(24L)\rfloor$ up to $e$ this yields one extra unit each. Taking the largest such $e$ proves divisibility. The Chebyshev bound $\log\operatorname{lcm}(1,\ldots,k)=O(k)$ and $\binom{n}{k}\le(en/k)^k$ give a constant $A_v$ such that
$$
0\le\log |I|\le A_v L(1+\log(M/L)) \qquad(N\ \text{sufficiently large}). \tag{2}
$$
Only $M/L$ enters the logarithm; using the product of all $24L$ integers would lose this property.

### Individual exceptional sets

Fix $\delta>0$. Define $Y_N=4096^N R_N$. Consider the following sets.

- At $2$, use those $N$ with $v_2(Y_N)\log 2\ge\delta N$.
- At a fixed odd prime $p$, use those $N$ with $v_p(a_N)\log p\ge\delta N$.

If $N<M$ belong to the same set, its prime $p$ satisfies $v_p(I)\log p\ge\delta N$. For $2$, use $D_{N,M}=Y_M-4096^L Y_N$. For odd $p$, each tested numerator is divisible by $p$ and the corresponding reduced denominator is a unit, and $4096$ is a $p$-unit. In either case multiplication by $CJ^2\in\mathbb Z$ preserves the lower valuation bound. Since $I$ is a nonzero integer, (2) gives $\delta N\le A_v L(1+\log(1+N/L))$. The right side divided by $N$ tends to zero when $L/N\to0$. Successive large indices in each individual set therefore have ratios at least $1+c_{v,\delta}$ for some $c_{v,\delta}>0$. Each set contains $O(\log(2X))$ indices up to $X$. The finite union has that same counting bound even though its elements from different primes need not be multiplicatively spaced.

### Weighted score

Remove the dyadic set and the odd-prime sets with $p\in S_1$. At every remaining sufficiently large index, for $0<\delta<\log 4096$,
$$v_2(q_N)\log2>(\log4096-\delta)N.$$
Indeed $v_2(R_N)=v_2(Y_N)-12N<0$, hence $v_2(a_N)=0$ there. The fixed numerator weights cost at most $\exp(-|S_1|\delta N)$ as a lower multiplier. Fixed odd denominator primes cost only a fixed power of $N$. Even allowing the denominator weight at 2 gives
$$
\log T_N \ge 2\log d_N+v_2(q_N)\log2+\log|X(v)-R_N|
-|S_1|\delta N-O_{v,S_2}(\log N).
$$
Use the unconditional $\liminf \log d_N/N\ge2$, the signed tail asymptotic, and then a sufficiently small fixed $\delta$ for the specified $\eta$. This gives Theorem 4. Ridout's disjoint-prime-set formulation would require infinitely many coprime approximants with $q_N^\epsilon T_N<1$ at fixed $\epsilon>0$ to contradict algebraic irrationality. The counting result itself holds for arbitrary overlapping fixed sets. [Ridout (1957)](https://doi.org/10.1112/S0025579300001182) · [Product formulation, Bugeaud §3, (3.1)](https://irma.math.unistra.fr/~bugeaud/travaux/NbChang1.pdf)
