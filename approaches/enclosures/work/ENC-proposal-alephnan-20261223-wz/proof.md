# The denominator of an individual diagonal WZ endpoint

## 1. Rate check

Write $G=\sum_{j\ge0}(-1)^j/(2j+1)^2=L(2,\chi_{-4})$ with the primitive odd character modulo four. In the normalization of #177, write $c_j$ for its $b_j$ and put

$$
\begin{aligned}
W_j&=580j^2+976j+411,\qquad R_0=0,\quad c_0=1/450,\\
R_{j+1}&=R_j+W_jc_j,\qquad
\frac{c_{j+1}}{c_j}=\frac{32(j+1)^3(2j+1)}{9(6j+7)^2(6j+11)^2},
\qquad F_j=18(6j+5)^2c_j.
\end{aligned}
$$

Take $h=n,\ q=n+1,\ N=2n^2,\ Y=R_N=A/D$ in lowest terms with $D>0$. The original prescribed degree is $n$. Define

$$
\epsilon=q^3F_n,\qquad
T=2^{\left\lfloor\log_2(F_nq^4/(F_N(N+1)^4))\right\rfloor},\qquad
B=\lfloor T/q^2\rfloor,\qquad M=\left\lceil 2/(qF_n)\right\rceil,\qquad \delta=1/M .
$$

Here $B$ caps a scalar. The common denominator in #177 has a different meaning. With $\lambda=\log(729/4)$, the exact ratio
$e^\lambda F_j/F_{j-1}=(1-1/(2j))(1-1/(36j^2))^{-2}$ gives
$F_j\asymp e^{-\lambda j}/\sqrt{j+1}$ by summing logarithms. In natural logs this yields

$$
\log M=\lambda n-\tfrac12\log n+O(1),\quad
\log B=2\lambda n^2-\lambda n-\tfrac{11}2\log n+O(1),\quad
BF_N=O(\delta n^{-7}).
$$

The arithmetic question is whether reduced denominators and the residues forcing them can force a parity change in a short interval. With $D_N=\operatorname{den}(R_N)$ and $H=\lfloor(D-A)/M\rfloor$, the uniqueness threshold $D_N>2B$ at $N=2n^2$ requires a log rate above $\lambda$ for a positive leading margin. The prefix common-denominator rate $66/5$ in #177 (7) is only an upper bound. We obtain the individual rate

$$
C_*=12+\sum_{a\ge0}\left(\frac1{a+5/6}-\frac1{a+1}\right)\in(12.31351,12.31352).
$$

**Theorem.** For every fixed $\eta>0$, at most $O_\eta(\log(2X))$ integers $1\le N\le X$ have $|\log D_N/N-C_*|>\eta$. The same exception count holds among $1\le n\le X$ at $N=2n^2$ by substituting $2X^2$. Hence $D>2B$ and even $H>B$ with exponential room outside $O(\log(2X))$ exceptions for a suitable fixed tolerance. No assertion of convergence at every index is made.

| $n$ | $N$ | $\log D/N$ | $\log B/N$ | $\log(H/B)/N$ |
|---:|---:|---:|---:|---:|
| 8 | 128 | 12.090260 | 4.768962 | 6.976318 |
| 17 | 578 | 12.241323 | 5.020712 | 7.063728 |
| 34 | 2312 | 12.293340 | 5.119378 | 7.096607 |

The [replay](replay.py) checks both inequalities exactly. It bounds the series using its first 1024 summands $1/[(6a+5)(a+1)]$ rounded down in units of $10^{-14}$, allowing one unit of error each. The tail from $a=L$ is between $1/(6(L+1))$ and $1/(6(L-1))$ by integral comparison. Proceed for uniqueness. The [quadratic model](model.md) stops the inference from this rate and two residue ranges to mixed parity.

### Diagonal identity

Here is a direct check of the input from Kh. Hessami Pilehrood and T. Hessami Pilehrood, [proof of Theorem 3 and Corollary 2](https://dmtcs.episciences.org/articles/504/download#page=10), at parameter zero with both steps divided by four. Take horizontal and vertical increments

$$
f(j,k)=\frac{(-1)^{j+k}16^j(j!)^2(2j)!}{\prod_{i=0}^{2j}(2k+2i+1)^2},\qquad
g(j,k)=f(j,k)\frac{40j^2+56j+19+24jk+16k+4k^2}{2(2k+4j+3)^2}.
$$

The ratios to $f(j,k)$ at $(j+1,k)$ and $(j,k+1)$ are
$-32(j+1)^3(2j+1)/[(2k+4j+3)^2(2k+4j+5)^2]$ and $-(2k+1)^2/(2k+4j+3)^2$. Substitution gives
$f(j+1,k)-f(j,k)=g(j,k+1)-g(j,k)$.
Thus path sums from $(0,0)$ agree. A horizontal then a vertical step on the diagonal sum to $W_jc_j$, with $f(j,j)=F_j$ by the ratios and first value. At fixed row the vertical boundary steps tend to zero as the column tends to infinity. The horizontal tail alternates with decreasing magnitude and first ratio $-1/9$. Hence

$$
\tfrac89 F_j\le G-R_j=\sum_{k\ge j}f(j,k)\le F_j .
$$

In particular $R_1=137/150$ gives $0.9<Y<G<23/25$. The bound $i(23/25)^{i-1}\le25/2$ follows by summing the first $i$ terms of a geometric series.

## 2. Transport through a block of prime length

For a prime $p\ge5$, put $m=(p-1)/2$ and $\sigma=(-1)^m$. We prove in $\mathbb Z_{(p)}$ that

$$
p^2 R_{ap}\equiv\sigma R_a\pmod{p^2}
\qquad(a\ge0,\ 6a-1<p). \tag{1}
$$

Remove $(-1)^k$ from $f(j,k)$ and replace $k$ by $X$, giving a rational function $f_j(X)$. Do the same for $\sum_{i<j}g(i,k)$, giving $V_j(X)$. Use the Gauss valuation, the minimum coefficient valuation of the numerator minus that of the denominator. It is additive on products by reduction of primitive polynomials and invariant under translation by one.

Set $B_j(X)=\sum_{t=0}^{p-1}(-1)^t f_j(pX+t)$. In the Gauss valuation,

$$
p^2B_{ap}(X)\equiv\sigma f_a(X)\pmod{p^2}. \tag{2}
$$

Indeed among the $2ap+1$ linear factors before squaring, $2a$ are divisible by $p$ except at $t=m$, when $2a+1$ are. The factorial numerator has valuation $4a$. Thus only $m$ contributes, with divisible factors $p(2X+1+2i)$ for $0\le i\le2a$.

Let $W=(p-1)!$. The units in each factorial block contribute $W$ modulo $p^2$ and the units between two consecutive odd multiples of $p$ in the odd product contribute $2^{p-1}W$ modulo $p^2$. Expand each translated product to first order and use $\sum_{i=1}^{p-1}1/i\equiv0\bmod p$. This also works for translation by a polynomial multiple of $p$. After extracting the coarse factorials the numerator contributes $W^{4a}$ and the squared odd blocks $(2^{p-1}W)^{4a}$. Their ratio cancels $16^{a(p-1)}$. The signs agree since $p$ is odd.

Telescoping the WZ identity over $p$ columns gives
$-V_j(p(X+1))-V_j(pX)=B_j(X)-B_0(X)$.
The single-column identity is $-V_a(X+1)-V_a(X)=f_a(X)-f_0(X)$. By (2) at $ap$ and zero,
$E(X)=p^2V_{ap}(pX)-\sigma V_a(X)$ satisfies $E(X+1)+E(X)\equiv0\bmod p^2$. If its valuation were below two, divide by the exact power of $p$ and reduce to get a nonzero rational function $e$ over $\mathbb F_p$ with $e(X+1)=-e(X)$. Iterating $p$ times is impossible.

Specialize to $X=a$. After removing scalar $p$ factors every denominator is a unit there, since odd factors divisible by $p$ leave odd numbers at most $6a-1<p$. In row zero from column zero to $ap$ only columns $bp+m$, $0\le b<a$, survive after multiplication by $p^2$ modulo $p^2$. They give $\sigma$ times the row-zero path to $a$. Adding the vertical sum proves (1).

## 3. Valuations and two protected ranges

For arbitrary $N=ap+r$, $0\le r<p$, suppose $p^2>6N+5$, and write $l=\lfloor p/6\rfloor$, $h_p=\lfloor5p/6\rfloor$. For $0\le j\le r$,

$$
-\nu_p(c_{ap+j})=2\mathbf1_{j\ge l}-\mathbf1_{j>m}+2\mathbf1_{j\ge h_p}. \tag{3}
$$

Indeed for $i=ap+j$ count twice the odd multiples in $[2i+1,6i+1]$ and twice the contribution at $6i+5$, then subtract $2\lfloor i/p\rfloor+\lfloor2i/p\rfloor$. For a general prime power $Q=p^v$ the first count before doubling is
$\lfloor(6i+1+Q)/(2Q)\rfloor-\lfloor(2i-1+Q)/(2Q)\rfloor$.
Substitution gives the same step function at $i\bmod Q$ with thresholds $\lfloor Q/6\rfloor,Q/2,\lfloor5Q/6\rfloor$ since $Q\equiv\pm1\bmod6$. Summing over $v\ge1$ gives the general valuation. Each term lies in $[0,3]$ and vanishes for $Q>6i+5$.

Equation (1) applies because $p^2>6N+5$ implies $6a-1<p$. Consequently $\nu_p(D_N)\le2$ if $r\le h_p$ and $\le3$ otherwise. For fixed $a$ and all sufficiently large $p$,

$$
p^2 R_{ap+r}\equiv
\begin{cases}
\sigma R_a & 0\le r\le l,\\
\sigma(R_a+17F_a/18) & m<r\le h_p
\end{cases}\pmod p. \tag{4}
$$

The first range follows by summing (3) up to $r-1$. For $l\le j\le m$,
$c_{ap+j}/(F_a c_j)\equiv1\bmod p$. Here is the unit calculation. For $a=0$ it is immediate. For $a>0$, comparing the factorial numerators at $ap+j$ and $j$ after removing $p^{4a}$ gives $(a!)^2(2a)! W^{4a}$ modulo $p$. In the unsquared odd denominator start with the odds in $(2ap,6ap)$, remove the first $j$ odds and append $3j+1$ odds after $6ap$ and the isolated $6ap+6j+5$. The $2a$ complete unit blocks give $W^{2a}$ modulo $p$, with odd multiples leaving $2a+1,2a+3,\ldots,6a-1$. The removed part contains no multiple of $p$. In the appended part the only extra multiple is $p(6a+1)$ in place of $p$ at the small index, including when this comes from the isolated factor. Indeed $6j+1$ and $6j+5$ bracket $p$ at entry or the first has passed it, and the list reaches no $3p$ (at $j=m$ the isolated factor is $3p+2$). The denominator ratio stripped of $p^{2a}$ is therefore $W^{2a}\prod_{i=a}^{3a}(2i+1)$ modulo $p$. Squaring and using $16^{ap}\equiv16^a\bmod p$ gives the assertion.

### An exact first-block formula

For $0\le j\le m$, let $H_b=\sum_{i=1}^b1/i$, $H_0=0$, $u=\min(2j,m-j)$. Then

$$
p^2R_j\equiv\sigma\left[1-\frac{(-1)^j}{\binom{2j}{j}}
\sum_{b=0}^u(-1)^b\binom{2j}{b}^2
(1+p(H_b-H_{2j-b}))\right]\pmod{p^2}. \tag{5}
$$

Go horizontally first to column $m+1$ then vertically to row $j$. The only pole is the row-zero term at $m$, since the vertical denominators involve odd factors from $p+2$ through at most $3p-2$. The path via $(j,j)$ gives $R_j+\sum_{k=j}^m f(j,k)$. For $k=m-b$ the odd product contains $p$ precisely for $0\le b\le u$. Removing it leaves $p-2i$ for $1\le i\le b$ and $p+2i$ for $1\le i\le2j-b$. Expand inverse squares to first order. The factorial prefactor reduces to $\binom{2j}{b}^2/\binom{2j}{j}$, giving (5).

At $j=m$, $p^2R_m\equiv0\bmod p$ and $p^2F_m\equiv\sigma\bmod p$ since $\binom{p-1}{m}\equiv\sigma\bmod p$. Also $W_m\equiv68$ and $18(6m+5)^2\equiv72$ modulo $p$. Hence $p^2R_{m+1}\equiv17\sigma/18\bmod p$. The increments with $m+1\le j<h_p$ disappear modulo $p$ after multiplication by $p^2$, by (3). The unit calculation and $W_{ap+j}\equiv W_j\bmod p$ transfer this to the second range of (4). At $a=0$ the argument works for $p\ge7$ (and directly for $p=5$). In particular $p^2\parallel D_N$ if $6N/5<p<2N$, $p\ge5$ and $p\ne17$.

## 4. The maximal weight

For every fixed $a$, both right sides in (4) are nonzero rationals except in the first range at $a=0$. Thus they are units for large $p$ with that exception, which lies outside $p\le6N$ up to boundary primes. All primes $p>6N+5$ are absent. The upper exponents for primes up to $6N$ give baseline weight $2\sum_{p\le6N}\log p$ and one extra copy of $\log p$ when $N/p\in(a+5/6,a+1)$. Boundaries of any fixed finite set of ranges cost $O(\log N)$ per endpoint. The prime number theorem $\vartheta(x)=\sum_{p\le x}\log p\sim x$ gives $C_*N+o(N)$ by first truncating at $a\le A_0$ and then bounding the omitted weight by $O(N/(A_0+1))$.

Legendre's formula gives $\nu_2(c_j)=8j-3s_2(j)-1$, where $s_2$ is the sum of binary digits. These valuations increase strictly and every $W_j$ is odd. Thus $\nu_2(R_v-R_u)=\nu_2(c_u)$ for $0\le u<v$, and $2\parallel\operatorname{den}(R_v)$. At three, $\nu_3(c_j)=-2-s_3(j)-s_3(2j)/2$ by Legendre's formula, with $s_3$ the base-three digit sum. Together with the prime-power version of (3), the primes at most $\sqrt{6N+5}$ thus cost $O(\sqrt N\log(N+2))$ in log denominator. All estimates refer to reduced rational endpoints.

## 5. Comparing close endpoints

The remaining ranges are $l<r\le m$ and $h_p<r<p$. In them $-\nu_p(c_N)$ equals the upper endpoint exponent $e_p=2$ or $3$. For $N'=N+d$, $1\le d=o(N)$, the nonzero rational

$$
L(N,N')=(R_{N'}-R_N)/c_N
$$

has numerator and denominator of log size $o(N)$ in lowest terms. Its magnitude is at most $18(6N+5)^2$ by the tail bound. Odd primes $p\le6d+5$ cost $O(\pi(6d+5)\log N)=o(N)$ in the denominator by the valuation bounds and $\nu_p(c_N)\le0$ (split at $d=\sqrt N$). At two there is no denominator. At larger primes the products $c_i/c_N$ have possible denominator factors $6j+7,6j+11$ for $N\le j\le N'-2$. These are distinct integers in $[6N+1,6N'+5]$. Restricted to these primes their squared product divides $\binom{6N'+5}{6d+5}^2$, as $(6d+5)!$ is a unit there. Its log is $O(d\log(eN/d))=o(N)$.

A prime in the remaining ranges for both endpoints with the same upper exponent but falling short at both must satisfy $\nu_p(L(N,N'))>0$. Such primes have total log weight $o(N)$. For fixed finitely many ranges, primes crossing a boundary between close indices likewise have weight $o(N)$ by the prime number theorem. This bounds pairwise intersections of the missing sets.

## 6. Counting exceptions

Fix $\eta>0$. Truncate far enough that the omitted weight with multiplicity is $<\eta N/4$. For large $N$ an exceptional endpoint can only fall below the rate and must lose primes of total weight at least $\eta N/6$ in the retained variable ranges, since each exponent is at most three and all other errors are $o(N)$. If some dyadic intervals $[x,2x]$ held unboundedly many such indices, any fixed number $K_0$ of them could be chosen with pairwise distances $o(x)$ along a subsequence. For instance partition into as many equal pieces as the integer square root of the count and choose a fullest piece. Their missing sets have pairwise intersections of weight $o(x)$. Their union weighs at least $K_0\eta x/6-o(x)$, exceeding the available $(12+o(1))x$ for $K_0>72/\eta$. Thus each dyadic interval contains a bounded number of exceptions. This proves the theorem.
