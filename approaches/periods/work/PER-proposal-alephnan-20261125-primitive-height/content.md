# Forced odd content and the outstanding gcd

We use integral weights and a positive linear polynomial normalization. Put
\[
 w_k=16^n\binom{2n}{k}\binom{n+k-\frac12}{n}^{\!2},\quad
 W=\sum_{k=0}^{2n}w_k,\quad L=\operatorname{lcm}(1,3,\ldots,4n-1).
\]
They are integers since $4^n\binom{n+k-1/2}{n}$ has only dyadic denominators before the scaling and its dyadic valuation after scaling is $s_2(n)$. For odd $p$, integrality follows either from the binomial series of $(1+X)^{n+k-1/2}$ over $\mathbb Z_p$, by continuity from nonnegative integer exponents, or by counting multiples of $p^j$ in the $n$ consecutive factors of the numerator. Define
\[
 N=\sum_{j=0}^{2n-1}(-1)^j\left(\frac L{2j+1}\right)^2
                                 \sum_{k=j+1}^{2n} w_k .
\]
Then $r_n=N/(L^2W)$ is the positive weighted average of the alternating partial sums $\sum_{j<k}(-1)^j/(2j+1)^2$. It lies strictly between zero and one for every $n\ge1$, so its primitive height $h_n$ equals its positive reduced denominator exactly.

## Coefficient content

Let $C_n$ be the odd part of $\gcd(w_0,\ldots,w_{2n})$. Then
\[
                  \log C_n=(\pi/2-\log2)n+o(n).                    \tag{6}
\]
In fact for every odd prime $p>\sqrt{6n}$ its exponent in $C_n$ is the indicator of $1/2<\{n/p\}<3/4$.

To see this, set $n=ap+b$, $0\le b<p$, and $h=(p-1)/2$. The factor $\binom{2n}{k}$ is a unit precisely when $k\bmod p\le2b\bmod p$, and otherwise it has valuation one, by factorial valuations and $p^2>2n$. The binomial $\binom{n+k-1/2}{n}$ has either zero or one additional $p$ after division by $n!$, as its odd numerator factors $2k+1,\ldots,2k+2n-1$ are below $6n<p^2$. Its unit condition is $(k+h)\bmod p\le p-1-b$, by counting the residual block of length $b$, or by the lowest base-$p$ digits of $\binom{(k-1/2)+n}{n}$. If $b\le h$ both binomials are units at $k=0$. If $b>h$ the good residues for the second are $h+1,\ldots,h+p-b$, and $k=h+1$ is an available index. They meet the good residues for the first exactly when $2b-p\ge h+1$. If they do not meet, $k=h+1$ gives valuation one for $w_k$, while all weights are divisible by $p$. This gives the asserted interval; its endpoints cannot arise for odd $p$.

For $p\le\sqrt{6n}$, the exponent in the content is bounded by that of $w_0=\binom{2n}{n}^2$, at most $2\log_p(2n)$, so the total logarithmic contribution is $o(n)$. The prime number theorem $\vartheta(x)\sim x$ now sums the intervals. Keeping $0\le a<A$ fixed costs at most $\vartheta(n/A)+o(n)$ for the tail. Therefore the limiting constant is
\[
 \sum_{a\ge0}\left(\frac1{a+1/2}-\frac1{a+3/4}\right)
 =4\int_0^1\frac{t}{(1+t)(1+t^2)}dt=\frac\pi2-\log2 .
\]
The summation follows by integrating $x^{a-1/2}-x^{a-1/4}$ and substituting $x=t^4$. [Prime number theorem in the Chebyshev normalization](https://dlmf.nist.gov/27.2)

## Exact height accounting

Let $W_{\rm odd}=W/2^{v_2(W)}$. Define the residual gcd entirely on the actual two-weight pair by
\[
 E_n=\gcd\!\left(\frac{L^2W_{\rm odd}}{C_n},\frac{N}{C_n}\right).
\]
This is a positive odd integer. Then
\[
 h_n=\frac{2L^2 W_{\rm odd}}{C_n E_n},\qquad
 \frac{\log_2 h_n+\log_2 E_n}{n}\longrightarrow
 \Lambda=\frac{b+3\log2+8-\pi/2}{\log2}=18.75403444\ldots .          \tag{7}
\]
Indeed $C_n$ divides every integral coefficient of $N$, and the valuation of the reduced denominator at 2 is one by [the exact dyadic remainder](dyadic.md). The positive normalizer has $W=16^n B$ and $v_2(W)=2n+2s_2(n)$ from the binomial-average proof for $B$. Now $\log L=4n+o(n)$ by the prime number theorem, and $\log B=bn+o(n)$ by [the real saddle](real.md). Substitution proves (7). In particular $\limsup \log_2 h_n/n\le\Lambda$ on all indices. Formula (7) determines the entire coefficient-content contribution even if the specialized numerator and denominator have additional cancellation.

An unconditional all-index lower bound is
\[
 \liminf_{n\to\infty}\frac{\log_2 h_n}{n}
 \ge 6\left(1-\frac{4+2/\log2}{8}\right)=0.83595743\ldots .          \tag{8}
\]
For this bound use the distinct reference rationals $a_j/b_j$ from Calegari's recurrence, with normalization and signs as pinned in [the Ramanujan comparison, §2](https://github.com/alephnan/CatalanTranscendence/blob/85794d006a82a46026dadb5f4fad91928f67ef37/approaches/periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md). Their height $J_j$ satisfies $\log_2 J_j\le(4+2/\log2+o(1))j$ by (4.11) of Calegari, and their dyadic error valuation is $8j-5-2s_2(j)-2s_2(j-1)$. Take $j=\lceil3n/4+\sqrt n\rceil$. The latter precision strictly exceeds $t_n$ for large $n$. The two rationals therefore differ, and their cross determinant is a nonzero integer of valuation at least $t_n$ and absolute size at most $2h_nJ_j$. This proves (8), without inference from the finite height data. [Calegari, IMRN 2005, equations (4.11), (4.12), (4.15)](https://www.math.uchicago.edu/~fcale/papers/Beukers.pdf)

## How large a cancellation would give a degree exclusion?

Write $A=\alpha+6$, so $A/2=7.85899064\ldots$. If for some $\epsilon>0$ unbounded indices satisfy $\log_2 h_n\le(A/2-\epsilon)n$, the two-place subspace theorem would exclude simultaneous algebraicity of real $G$ and dyadic $\eta$. At infinity take $X-GY,Y$, and at 2 take $X-\eta Y,Y$ on the primitive representative of $r_n$. The product of all four absolute values is $h_n^2|h_n|_2^2 |G-r_n|\,|\eta-r_n|_2$, at most $h_n^2 2^{-A n+O(\log n)}$. The fixed margin and (7) provide a fixed-power saving in $h_n$. The rational slopes are all distinct by (1), impossible for finitely many proper subspaces of $\mathbb Q^2$. The same real-only test with Roth's theorem makes $G$ itself transcendental under $\liminf(\log_2 h_n)/n<\alpha/2=4.85899064\ldots$. If $G$ were rational the same conclusion would be preceded by the elementary rational separation bound, since the slopes are distinct. One may restrict either sufficient condition to even indices. [Schlickewei, formulation in Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

By (7) the two-place height hypothesis holds **exactly when** the limsup of $\log_2 E_n/n$ exceeds $\Lambda-A/2=10.89504380\ldots$. For the analogous real-only height hypothesis the threshold is $\Lambda-\alpha/2=13.89504380\ldots$. These equivalences concern the stated height hypotheses. Exceptional extra real precision may affect an application that uses the actual errors.

For all $m>n$ the integer cross determinant of the two reduced pairs is nonzero, has valuation at least $t_n$, and has absolute size at most $O(h_nh_m2^{-\alpha n})$ by (5). Thus
\[
 \log_2(h_nh_m)\ge A n-O(\log(n+1))
\]
uniformly in $m>n$. Two indices satisfying the tightened two-place height hypothesis for a fixed $0<\epsilon<A/2$ must eventually be separated by a multiplicative factor at least $(A+2\epsilon)/(A-2\epsilon)-o(1)$. There are at most $O_\epsilon(\log X)$ such indices up to $X$. This permits unbounded exceptional indices. Proving or excluding the required specialized gcd growth on such a subsequence remains open.

## A compulsory contribution from the odd moment denominators

Separate $E_n$ into two actual divisors by writing
\[
 U_n=W_{\rm odd}/C_n,\quad P_n=2^{1-v_2(W)}N/C_n,\quad
 F_n=\gcd(U_n,P_n),\quad J_n=\gcd(L^2,P_n/F_n).
\]
Here $P_n$ is an odd integer by (1), $E_n=F_nJ_n$, and $(P_n,2L^2U_n)$ represents $r_n$. The unreduced denominator has rate $\Lambda$ in bits per index. These definitions make no coprimality assumption about $F_n$ and $J_n$.

With $L=L_n$, the cross determinant of the last pair at $n$ and $n+1$ is a nonzero integer. Its ordinary absolute value is at most $2^{(2\Lambda-\alpha)n+o(n)}$ by (5) and (7). Its dyadic valuation is exactly $t_n+2$ since the difference of the two slopes has valuation $t_n$ and each denominator has valuation one. After division by $F_nF_{n+1}$, the two remaining denominators are still multiples of $2L_n^2$, since $L_n\mid L_{n+1}$. Consequently its odd part is divisible by $L_n^2 F_nF_{n+1}$, with this entire product retained even when the factors share primes. Thus
\[
 \limsup_{n\to\infty}\frac{\log_2(F_n F_{n+1})}{n}
 \le 2\Lambda-A-\frac8{\log2}=10.2485\ldots .
\]
In particular the same upper bound holds for $F_n$ alone. If $\log_2 h_n\le(A/2-\epsilon)n$ along a subsequence, then
\[
 \frac{\log_2 J_n}{n}
 \ge \frac A2+\frac8{\log2}-\Lambda+\epsilon-o(1)
 =0.6465\ldots+\epsilon-o(1)
\]
along that subsequence. Thus exponentially large cancellation involving the *specific* odd moment-denominator modulus $L_n^2$ is necessary. For example, $\log J_n=o(n)$ alone would give $\liminf\log_2 h_n/n\ge A+8/\log2-\Lambda=8.5055\ldots$, obstructing the two-place height hypothesis without any conjecture about primes outside that modulus. Neither this subexponential estimate nor the opposite required growth has been established.
