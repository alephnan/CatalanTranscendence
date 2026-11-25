# The primitive denominator at odd primes

Let $q_n$ be the positive denominator of the unmodified $r_n=C_n/A_n$ in lowest terms, as defined in [the real construction](real.md). All logarithms in this note are natural.

**Theorem.** For every fixed $\epsilon>0$, at most $O_\epsilon(\log X)$ positive integers $n\le X$ satisfy $\log q_n<(1-\epsilon)n$. In addition $\log(q_nq_{n+1})\ge(1-o(1))n$. More generally, for fixed $\delta>0$, two indices at which $\log q_i<(\tfrac12-\delta)i$ are separated, for sufficiently large smaller index $n$, by at least $c_\delta n$.

This gives a quantitative obstruction to the raw approximation. For a real fixed-power saving one needs $\log q_n<(\tfrac12\log 2-\delta)n$ infinitely often; the same leading cutoff applies if the gain in dyadic valuation is $o(n)$. The theorem confines any such indices to the stated sparse set. This prime range by itself permits isolated infinite subsequences, including the powers of two. The disjoint [simultaneous-pole range](simultaneous-poles.md) supplies an additional pointwise contribution of \((2-o(1))n\) and rules out these raw witnesses at every large index. The denominators optimized over rational interpolations in [Theorem 3](prescribed.md) are different.

## Detecting primes in the reduced denominator

For an odd prime $n+1<p\le2n+1$, put $k=(p-1)/2$, $j=n-k$. In the underlying Euler germs only the coefficient of the $k$th power of $-u/(2-u)$ has denominator divisible by $p$. Moreover $2k>n$. Thus $v_p(A_n)\ge-1$, and in $p^2 C_n\bmod p$ only terms using that second-weight coefficient survive. After extracting $(-1/2)^ku^k$, its remaining factor is $(1-u/2)^{-k}$. To degree $j<k$ its reduction agrees with $(1-u/2)^{1/2}$ because $-k\equiv1/2\bmod p$ and the needed factorials are invertible. The first-weight factor to this degree is regular at $p$. Cumulative coefficients introduce $1/(1-u)$. Consequently
\[
 p^2 C_n\equiv(-1/2)^k T_j \pmod p,\qquad
 T_j=[u^j]\frac{(1-u/2)^{1/2}f_1(u)}{1-u}
     =h_j+\tfrac12\sum_{i< j}h_i,\quad
 h_i=\frac{\binom{2i}{i}}{8^i(2i+1)} .
\]
The last identity follows by putting $v=\sqrt{u/2}$ and using $\arctan(v/\sqrt{1-v^2})=\arcsin v$ near zero; it also holds as a formal series. When $T_j\ne0\bmod p$, we have $v_p(C_n)=-2$, hence $p\mid q_n$, regardless of any additional cancellation in $A_n$.

## A prime missing at two nearby indices

Call $p$ exceptional at $n$ if it lies in the above interval and $T_{n-(p-1)/2}=0\bmod p$. For $h\ge1$ let
\[
 D_i(x)=4(x+i+1)(2x+2i+3),\quad U_i(x)=(2x+2i+1)^2,\quad
 R_b(x)=\prod_{i=0}^{b-1}U_i(x)/D_i(x),\quad R_0=1.
\]
The ratio $h_{j+b}/h_j$ is $R_b(j)$. Direct subtraction gives
\[
 F_h(x)=-\tfrac12+\tfrac12\sum_{b=1}^{h-1}R_b(x)+R_h(x),
 \qquad (T_{j+h}-T_j)/h_j=F_h(j).
\]
For $x\ge0$ this function is strictly negative: the marginal increment from $b$ to $b+1$ equals $R_b(x)(-6(x+b)-5)/D_b(x)$. Evaluate
\[
 B_{n,h}=2 F_h(n+1/2)\prod_{i=0}^{h-1}D_i(n+1/2).
\]
This is a nonzero integer. Each factor $D_i,U_i$ at that half-integer is an integer of size $O((n+h+2)^2)$, and the sum has at most $h+1$ terms, so $\log |B_{n,h}|\le C h\log(n+h+2)$ for an absolute $C$. If $p$ is exceptional at both $n,n+h$, then $j\equiv n+1/2\bmod p$ and $j+h<k$. Hence $h_j$ and all rational denominators in the difference are $p$-units and $p\mid B_{n,h}$. In particular the total logarithmic mass of primes exceptional at both indices is at most $C h\log(n+h+2)$. For $h=1$, every such odd prime divides $3n+4$.

## A bound uniform over a short proportional interval

Take $N\le n\le2N$ and $1\le h\le H=\lfloor cN\rfloor$ with $0<c<1/4$ fixed. At the half-integer the products simplify to
\[
 R_i(n+1/2)=\frac{n+1}{n+i+1}\prod_{s=1}^i\frac{n+s}{2n+2s+1}.
\]
For an odd prime power $p^a$, its multiplicities in the two length-$i$ progressions inside the product differ by at most one: both progressions hit one fixed residue every $p^a$ steps. No entries exceed $6N+3$. The denominator valuation of any $R_i$, with its extra endpoint factor, is therefore at most $2\lfloor\log_p(6N+3)\rfloor$. At $p=2$ only the endpoint denominator can contribute. Consequently primes up to $2H+2$ contribute at most $2\pi(2H+2)\log(6N+3)=O(cN)$ to the log of a common denominator of all $R_i$ for $i\le H$, for sufficiently large $N$ at each fixed $c$. The asymptotic constant can be chosen absolute by the prime number theorem.

For primes larger than $2H+2$, a single common denominator is supplied by the large-prime parts of
\[
 \binom{n+H+1}{H}\binom{2n+2H+1}{2H}.
\]
Indeed the first numerator block contains every possible extra $n+i+1$ with $1\le i\le H$, the second every progression denominator $2n+2s+1$, and neither factorial in the denominators has such a prime divisor. The two binomial coefficients together cost $O(c\log(e/c)N)$ in natural log using $\binom{v}{u}\le(ev/u)^u$. Thus twice that combined common denominator clears every $F_h(n+1/2)$, at logarithmic cost $O(c\log(e/c)N)$. Also $-1/2<F_h(n+1/2)<0$, by the positive ratio formula and the strictly negative marginal increments. Its nonzero reduced numerator has absolute value at most the common denominator. All doubly exceptional primes divide that numerator, since the original ratios have prime-unit denominators at such a prime. Thus the intersection has weight at most $C'c\log(e/c)N$ as well as the earlier $C h\log(n+h+2)$ bound.

## Counting exceptional indices

Write $E_n$ for the set of exceptional primes and give a prime weight $\log p$. By the prime number theorem the weight of all primes in $(n+1,2n+1]$ is $n+o(n)$. All primes outside $E_n$ in that interval divide $q_n$. Thus if $\log q_n<(1-\epsilon)n$, then $w(E_n)\ge\epsilon n/2$ for large $n$. [Prime number theorem in Chebyshev form](https://dlmf.nist.gov/25.16#i)

On $[N,2N]$, use blocks of length at most $\lfloor cN\rfloor$ for a small positive $c=c_\epsilon$. All prime sets in that dyadic interval together have available mass at most $K N$ for an absolute $K$ by the same prime estimate. For $M$ exceptional indices in one block let $s(p)$ count how many of their sets contain $p$. Weighted Cauchy–Schwarz gives
\[
 \sum_p s(p)^2\log p\ \ge\ M^2\epsilon^2 N/(4K).
\]
The diagonal part is at most $MKN$ and the off-diagonal part at most $C'c\log(e/c)M^2N$ by the common-prime bound. Choosing $C'c\log(e/c)<\epsilon^2/(8K)$ gives $M=O_\epsilon(1)$. There are $O_\epsilon(1)$ such blocks and $O(\log X)$ dyadic scales up to $X$, proving the count.

For $h=1$ every prime in $(n+2,2n+1]$, except possibly a divisor of $3n+4$, divides at least one of $q_n,q_{n+1}$. This gives the consecutive product bound directly. For general $1\le h\le c n$ the intersection $(n+h+1,2n+1]$ has weight at least $(1-c)n-o(n)$ by the prime number theorem. Its doubly exceptional primes have weight $O(c\log(e/c)n)$. For sufficiently small $c=c_\delta$ the remaining mass exceeds $(1/2-\delta)(2n+h)$, which proves the separation assertion. None of the steps assumes algebraicity or transcendence of $G$.

## Two distinct interpolations at the same index

Take two rational mixing parameters $x/y$ and $b/a$ in $[0,1]$, in lowest terms with positive denominators, and put $\Delta=ax-by\ne0$. Denote the reduced denominators of their real interpolants by $q(x/y)$ and $q(b/a)$. For each odd $p\in(n+2,2n+1]$, the scaled numerator for a mixing pair $(y,x)$ reduces to $(-1/2)^k(yT_j+x(T_{j+1}-T_j))$; the two input denominators still have $p$-valuation at least $-1$. If $p$ divides neither reduced denominator and $p\nmid\Delta$, the resulting invertible two-by-two system forces $T_j=T_{j+1}=0\bmod p$. The one-step formula then implies $p\mid3n+4$. Therefore the following bound holds for any such pairs, even if the pairs depend on $n$:
\[
 \log\big(q(x/y)q(b/a)|\Delta|(3n+4)\big)
       \ \ge\ \sum_{n+2<p\le2n+1}\log p=n+o(n).
\]
In particular two distinct interpolants with reduced denominators both below $\exp((1/2-\delta)n)$ must have coefficient determinant at least $\exp((2\delta-o(1))n)$. No restriction on their dyadic precisions is required.
