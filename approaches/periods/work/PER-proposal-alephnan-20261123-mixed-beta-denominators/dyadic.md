# The dyadic test for the dilations 1 and 3

The original handoff asked whether two coefficient sequences could be proportional on **all sufficiently large powers of two**. The general obstruction guarantees a nonzero coefficient somewhere. The dyadic question admits a direct answer. [PR #20, final paragraph of §3](../PER-proposal-alephnan-20261123-square-poles/denominators.md)

For any odd $d\ge1$ and even $N>0$ put
$$
 H_d(N)=[u^N]B_2(u)B_2(u^d)
       =\sum_{\substack{a,b>0\ {\rm odd}\\a+db=N}}\frac1{a^2b^2}.
$$
In the notation of the handoff, $H_1(2k)$ is $[t^k]\,tF_1(t)^2$ and $H_3(2k)$ is $[t^k]\,t^2F_1(t)F_3(t)$. Write $S=\sum_{b>0,\ b\ {\rm odd}} b^{-2}$ and $S_{r,d}=\sum_{a>0,\ a\ {\rm odd},\ a\equiv r\bmod d}a^{-2}$. Along even $N\to\infty$ in a fixed class $r$ modulo $d$,
$$
 N^2 H_d(N)\longrightarrow S+d^2 S_{r,d}. \tag{1}
$$

Split the sum at $a=N/2$, assigning equality to the first part. For $a\ge N/2$, index by odd $b$. The scaled summand is at most $4/b^2$, and for every fixed positive odd $b$ it tends to $1/b^2$. For $a<N/2$, index by the odd $a\equiv r\bmod d$. The integer $b=(N-a)/d$ is odd, the scaled summand is at most $4d^2/a^2$, and for fixed $a$ it tends to $d^2/a^2$. Both bounds are summable, proving (1).

Take $k=2^e$ and $N=2k$. For $d=1$ the limit is $2S$. For $d=3$, the ratio $H_3(2k)/H_1(2k)$ has the two subsequential limits
$$
 \frac12+\frac{9S_{1,3}}{2S}\quad(e\ {\rm odd}),\qquad
 \frac12+\frac{9S_{2,3}}{2S}\quad(e\ {\rm even}).
$$
They differ because $S_{1,3}=\sum_{j\ge0}(6j+1)^{-2}>\sum_{j\ge0}(6j+5)^{-2}=S_{2,3}$ term by term. A fixed combination of the two sequences vanishing for every sufficiently large dyadic $k$ therefore has both weights zero. On those dyadic indices any fixed finite set of diagonal corrections has zero coefficients once $k$ exceeds all its dilations $h$, since its support requires $k/h$ to be an odd integer. This settles the two-term test even on the sparse indices proposed in the handoff. [Exact rational bounds for both limits](certificate.txt)
