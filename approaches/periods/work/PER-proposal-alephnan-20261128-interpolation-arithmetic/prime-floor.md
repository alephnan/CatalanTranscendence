# A sharp mass threshold for the cubic-pole obstruction

Use the Euler germs and their ordinary Taylor cutoffs from PR #77. Write

$$
 Y=-u/(2-u),\qquad f_w=\sum_{d\ge0}\frac{Y^d}{(2d+1)^w},\qquad
 a_j=[u^j]f_1,\quad c_j=[u^j](f_1 f_2),\quad
 A_\ell=\sum_{j\le\ell}a_j,\quad C_\ell=\sum_{j\le\ell}c_j .
$$

The sums over Taylor indices start at zero. At the real place the endpoint values of the germs are $\pi/4$ and $G=L(2,\chi_{-4})$. Choose nonnegative integer weights $w_0,\ldots,w_N$ with $w_N>0$. Put $S=\sum w_\ell$, $s=\#\{\ell:w_\ell>0\}$, $U=\sum w_\ell A_\ell$, $V=\sum w_\ell C_\ell$, and write $V/U=P/q$ with coprime integers and $q>0$. The least mass of a given projective weight vector is obtained by dividing its coefficients by their common gcd. The results hold for the displayed integer representation.

**Theorem 1.** Along any such sequence with $N\to\infty$, either condition
$$
 S=o(N^2/\log N),\qquad\text{or}\qquad s\log(2S)=o(N)                     \tag{1}
$$
implies
$$
 \sum_{\substack{p\le N\\ p^2\mid q}}\log p=(1+o(1))N,\qquad
 \liminf_{N\to\infty}\frac{\log q}{N}\ge2 .                              \tag{2}
$$
The weights and support may be chosen from the actual values of the cutoffs. If every nonzero weight lies at an index tending to infinity, then $q|G-P/q|\ge\exp((2-\log 2-o(1))N)$. This rules out a fixed-power gain using the real forms $X-GY,Y$ and any two independent fixed rational dyadic forms on the primitive pair. The matching construction at mass $O(N^2/\log N)$ is in [the next note](construction.md).

## The positive residue before and at a jump

Set $E(z)=f_1(z)f_2(z)/(2-z)=\sum e_i z^i$, $D_i=\sum_{h=0}^i e_h$ and $D_{-1}=0$. Every $e_i$ is **strictly positive**. Indeed, set $v=\sqrt{z/2}$ and $t=v/\sqrt{1-v^2}$. Near zero,
$$
 f_1(z)=\arctan(t)/t,\qquad f_2(z)=\operatorname{Ti}_2(t)/t,\qquad
 E(z)=\frac{\arcsin(v)\operatorname{Ti}_2(t)}{2v^2},
 \qquad \frac{d}{dv}\operatorname{Ti}_2(t)=\frac{\arcsin(v)}{v(1-v^2)} .
$$
Here $\operatorname{Ti}_2(t)=\int_0^t\arctan(y)\,dy/y$. Both odd series in the displayed numerator have strictly positive coefficients at every odd power. Their product proves the claim. Also $\sum e_i=E(1)=(\pi/4)G<1$.

Fix $0<\delta<1$ and restrict to odd primes $\delta N<p\le N$. All quotients $\lfloor(\ell+1)/p\rfloor$ for $\ell\le N$ are bounded by a constant $J_\delta$. For large $N$ we have $p^2>2N+1$. Through degree $N$, $pf_1$ and $p^2f_2$ are integral at $p$. Only indices $d=(p-1)/2+ip$ in the two original $Y$-series survive reduction. Since $Y(u)^p=Y(u^p)$ modulo $p$, their product gives
$$
 p^3 f_1(u)f_2(u)\equiv u^{p-1}(2-u)E(u^p)\pmod p .
$$
This is a coefficient identity of truncated series. Cumulative coefficients introduce $(1-u)^{-1}$, whose product with $2-u$ has coefficients $2,1,1,\ldots$. Thus $p^3 C_\ell$ reduces to $0$ for $\ell+1<p$. With $\ell+1=rp+t$, $r\ge1$, $0\le t<p$, it reduces to $D_{r-1}+\mathbf1_{t=0}e_{r-1}$. This includes every endpoint. The individual-cutoff congruence is the one in [PR #77's pole calculation](../PER-proposal-alephnan-20261125-zero-ratio/simultaneous-poles.md). Positivity of each *jump* $e_i$ is needed below.

Choose a single positive integer $B_\delta$ clearing all $e_i,D_i$ at the finitely many indices used. For real $t\in[\delta N,N]$ put
$$
 F(t)=B_\delta\sum_\ell w_\ell D_{\lfloor(\ell+1)/t\rfloor-1},
 \qquad J(t)=F(t)-F(t+).
$$
Extend the definition a little past $N$ for the right limit. The function is nonnegative, integer-valued, decreasing in the weak sense, and left-continuous in the interior. Its downward jumps have total size $O_\delta(S)$, and $F(t)>0$ on this range since $w_N>0$. For all sufficiently large $N$ the preceding identity gives
$$
             B_\delta p^3 V\equiv F(p)+J(p)\pmod p .                       \tag{3}
$$
If the positive integer on the right is not divisible by $p$, then $v_p(V)=-3$ while $v_p(U)\ge-1$. In particular $p^2\mid q$ **after reduction**.

## Small total mass

Call a prime bad if $p\mid F(p)+J(p)$. Write $F(p)+J(p)=m p$ at such a prime. The integer $m$ belongs to $[1,M]$ with $M=\lfloor C_\delta S/N\rfloor$ for a fixed constant large enough. The number of primes with $J(p)\ge p$ is $O_\delta(S/N)$ by the total variation. Discard them.

Given $0<\epsilon<1$, we can also discard $O(\epsilon N/\log N)$ primes so that the rest have pairwise spacing at least $g=\epsilon\log N$ for all sufficiently large $N$. Here the implied constant can be taken absolute. Indeed for $1\le h\le 2\epsilon\log N$ the unconditional Selberg upper bound for prime pairs is $O(\mathfrak S(h)N/\log^2 N)$, uniformly on this range, with odd $h$ giving at most the pair containing 2. For even $h$ the singular series is bounded by a constant times $\prod_{\ell\mid h,\ \ell>2}(1+1/(\ell-2))$. Summation over $h\le H$ costs $O(H)$ because the divisor expansion is bounded on average by $\prod_{\ell>2}(1+1/(\ell(\ell-2)))<\infty$. Remove the endpoints of the close pairs. This uses the unconditional uniform upper bound in Gallagher's (4), stated there with attribution to Klimov and Halberstam–Richert, Theorem 5.7. The prime-tuple asymptotic in his (1) is unnecessary. [Gallagher, *On the distribution of primes in short intervals*, Mathematika 23 (1976), pp. 4–5](https://doi.org/10.1112/S0025579300016442)

For two retained bad primes $p<p'$ with the same $m$, monotonicity gives $F(p')\le F(p)-J(p)$. Therefore
$$
               J(p')=m p'-F(p')\ \ge\ 2J(p)+m(p'-p).                       \tag{4}
$$
A list of $r$ such primes forces the final jump to be at least $(2^{r-1}-1)mg$. It is less than $p'\le N$. Thus the number at $m$ is $O(1+\log(1+N/(mg)))$. If $M=0$ there were no bad primes. Otherwise write $L=N/g$. Under the first hypothesis of (1), $M=o_{\delta,\epsilon}(L)$. Summing over $1\le m\le M$ gives
$$
 O\!\left(M\,[1+\log(1+L/M)]\right)=o_{\delta,\epsilon}(N/\log N)
$$
by the factorial bound $\log(M!)\ge M\log M-M$. The discarded jumps with $J(p)\ge p$ also cost $o_\delta(N/\log N)$. First let $N$ grow and then let $\epsilon$ decrease to zero. This proves that only $o_\delta(N/\log N)$ of the primes in this band are bad.

## Few supported cutoffs

For the other hypothesis of (1), $F$ has at most $O_\delta(s)$ discontinuities on the band. For each supported $\ell$ the number of breakpoints $(\ell+1)/j$ there is bounded by $J_\delta$. The positive integer $F(p)+J(p)$ assumes at most $O_\delta(s+1)$ distinct values, each at most $C_\delta S$, including the values at the breakpoints. The log mass of their prime divisors is $O_\delta((s+1)\log(2S))=o_\delta(N)$. Every remaining prime satisfies the square test in (3).

In both cases the prime number theorem gives log mass $(1-\delta+o_\delta(1))N$ on the band. Letting $\delta\downarrow0$ proves (2). For an explicit support lower bound on the top half, at $(N+1)/2<p\le N$ the residue of $2p^3 V$ is
$$
                  2w_{p-1}+\sum_{\ell\ge p}w_\ell.
$$
There are at most $2s+1$ distinct positive values here, each at most $2S$. Thus if $q$ is coprime to primes of log mass $(1/2-o(1))N$ on the top half, then $(2s+1)\log(2S)\ge(1/2-o(1))N$. In particular polynomial mass requires support of order at least $N/\log N$ to clear this band.

## Consequence for the real constant

PR #77's [Proposition 1](../PER-proposal-alephnan-20261125-zero-ratio/real.md) gives $A_\ell>0$ and $G-C_\ell/A_\ell\sim\kappa\,2^{-\ell}\ell^{-3/2}$ with $\kappa>0$. Each ratio $V/U$ is the average of $C_\ell/A_\ell$ with nonnegative weights proportional to $w_\ell A_\ell$. On support tending to infinity its positive error is at least a fixed multiple of $2^{-N}N^{-3/2}$. The real product for $X-GY,Y$ is $q^2|P/q-G|$. Given two independent integral dyadic forms, the smaller of their two valuations at $(P,q)$ is bounded by the 2-valuation of their nonzero determinant by primitivity. Their nonzero ordinary values are $O(q)$, so their dyadic product is $\gg 1/q$. The rational forms follow by clearing their fixed denominators. The strict convergence $P/q\to G$ from below excludes eventual coincidences with any fixed rational root. This proves the final assertion of Theorem 1.
