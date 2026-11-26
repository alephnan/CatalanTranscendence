# A uniform denominator obstruction from simultaneous odd poles

Let $A_n,C_n,r_n,q_n$ be the [ordinary Euler cutoffs and reduced denominators](real.md). All logarithms in this note are natural. For a positive integer $y$, put $\operatorname{rad}_{\le n}(y)=\prod_{p\le n,\ p\mid y}p$.

**Theorem.** For every large $n$ and every rational $x/y\in[0,1]$ in lowest terms, write
\[
 s=\frac{yC_n+x c_{n+1}}{yA_n+x a_{n+1}}=\frac ab,\qquad b>0,\quad \gcd(a,b)=1 .
\]
Uniformly in $x,y$,
\[
 \log b+2\log\operatorname{rad}_{\le n}(y)\ \ge\ (2-o(1))n.       \tag{P}
\]
In particular $\liminf_{n\to\infty}\log q_n/n\ge2$. Together with [the disjoint upper prime range](odd-primes.md), this implies that for every $\epsilon>0$ at most $O_\epsilon(\log X)$ indices $n\le X$ have $\log q_n<(3-\epsilon)n$. For every sufficiently large $n$, the original sequence fails the fixed-power test using any two independent fixed rational linear forms at the dyadic place. The elementary direct interpolation in [Theorem 3](prescribed.md) also fails the test at the local target 1 for **every** choice of the requested number of bits. The optimal interpolation over all rational mixing parameters is a separate case.

## The Frobenius congruence

Write $Y=-u/(2-u)$, so $f_w=\sum_{j\ge0}Y^j/(2j+1)^w$. Fix an integer $J\ge1$, and take $(n+1)/(J+1)<p\le n$, $p$ an odd prime. For large $n$ we have $p^2>2n+3$. All degree-$\le n+1$ terms of $pf_1$ and $p^2 f_2$ are $p$-integral because $Y(0)=0$. Modulo $p$ only indices $j=(p-1)/2+ap$, with integer $a\ge0$, survive. Their remaining denominators are $(2a+1)^w$, which are $p$-units in the range that can contribute. Applying Frobenius to the rational germ $Y$ gives, through degree $n+1$,
\[
 p^3 f_1(u)f_2(u)
 \equiv Y^{p-1}f_1(u^p) f_2(u^p)
 \equiv u^{p-1}\frac{2-u}{2-u^p} f_1(u^p)f_2(u^p)\pmod p .
\]
These are identities of truncated series. Evaluation of an infinite positive-characteristic rational series with a singular coefficient is unnecessary.

Put $e_i=[v^i]f_1(v)f_2(v)/(2-v)$ and $D_i=\sum_{h=0}^i e_h$. Each
\[
 D_i=\sum_{h=0}^i 2^{-(i-h+1)} C_h
\]
is a **positive rational**. In fact every $c_j$ for $j\ge1$ is negative, by (2)–(3) in [the real proof](real.md). The partial sums $C_h$ decrease to $(\pi/4)G>0$. Thus for each fixed $J$ all sufficiently large primes are units on $D_0,\dots,D_{J-1}$.

Write $n+1=\ell p+t$ with $1\le\ell\le J$ and $0\le t<p$. Multiplication by $(1-u)^{-1}$ makes the remaining factor $(2-u)/(1-u)$, whose coefficients are $2,1,1,\ldots$. If $t>0$ this gives $p^3C_n\equiv D_{\ell-1}\bmod p$. If $t=0$ the residue is $D_{\ell-1}+e_{\ell-1}$. Exclude prime divisors of $(n+1)(n+2)$, whose combined logarithmic mass is $O(\log n)$. At the remaining primes the same formula has the same $\ell$ at $n+1$, so $p^3 c_{n+1}=p^3(C_{n+1}-C_n)\equiv0\bmod p$.

For all such large primes with $p\nmid y$, the interpolated numerator has valuation exactly $-3$, while $yA_n+x a_{n+1}$ has valuation at least $-1$. Therefore $p^2\mid b$. By the prime number theorem the logarithmic mass in $((n+1)/(J+1),n]$ is $(1-1/(J+1)+o_J(1))n$. Losing primes dividing $y$ costs at most $\log\operatorname{rad}_{\le n}(y)$, independently of the parameter. First fix $J$, then let it grow to prove (P) uniformly. Taking $x=0,y=1$ gives the pointwise bound. The primes in $(n+1,2n+1]$ used in the upper-range argument are disjoint from these, proving the stronger exceptional count by taking the two fixed losses smaller than $\epsilon$.

## Consequences for primitive two-place products

For any two independent fixed integer linear forms $L_1,L_2$, the smaller of $v_2(L_1(a,b)),v_2(L_2(a,b))$ is bounded by the valuation of their nonzero determinant since $(a,b)$ is primitive. When $a/b\to G$, both evaluations are eventually nonzero by irrationality of $G$, and each has ordinary absolute value $O(b)$. It follows that $|L_1(a,b)L_2(a,b)|_2\gg1/b$. Clearing fixed rational denominators changes only the constant. For the raw cutoffs the real product for $X-GY,Y$ times these two dyadic forms is thus at least
\[
 c\,q_n|r_n-G|\ \ge\ \exp((2-\log 2-o(1))n).
\]
This proves uniform failure, even on subsequences with exceptionally good dyadic accuracy.

The congruence construction gives $y_0=2^{k+2}+1$ and $x/y$ in lowest terms with $y\mid y_0$. Whenever $k=O(n)$ its small-prime divisor mass satisfies
\[
 \log\operatorname{rad}_{\le n}(2^{k+2}+1)=O\!\left(\tau(2k+4)\sqrt n\log(n+2)\right)=o(n).
\]
Indeed every such prime has multiplicative order $d=\operatorname{ord}_p(2)\mid2(k+2)$. For $d\le\sqrt n$ their product at each $d$ divides $2^d-1$ and costs $O(\sqrt n)$ in log. For $d>\sqrt n$ there are at most $1+n/d$ integer candidates $p\le n$ in its congruence class $1\bmod d$. Sum over the divisors of $2(k+2)$ and use the elementary $\tau(m)=m^{o(1)}$ bound. For completeness, $\tau(m)\le C_\delta m^\delta$ for each $\delta>0$ follows by bounding $(a+1)/p^{\delta a}$ by 1 at all sufficiently large primes and by a finite constant at each of the finitely many other primes. Taking $k\le 2n$ already suffices here.

Consequently (P) gives $\log b\ge(2-o(1))n$ throughout $k\le2n$, and the same product lower bound applies to the direct interpolation, using its uniform signed real error. For $k>2n$, $2^k\mid a-b\ne0$ and $|a-b|\ll b$, so $b\gg2^k$ and even the lower bound $b|s-G|$ grows exponentially. All these direct interpolants therefore miss the sufficient criterion. For an arbitrary optimized interpolation that could pass it, a successful fixed-power saving would require $k\le(1-\delta)n$ along its sequence for some $\delta>0$, by [the boundary argument](prescribed.md), and (P) requires a mixing denominator satisfying
\[
 \log\operatorname{rad}_{\le n}(y)
    \ \ge\ n-\tfrac14(n+k)\log 2-o(n)
\]
on a sequence with $2\log b<(n+k)\log 2$. This gives an arithmetic restriction on any remaining candidate.
