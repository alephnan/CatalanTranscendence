# A prime-square congruence inside the factorial carry intervals

Let $R(n,k),F(n,k),W(n,k)$ be as in the [endpoint proof](endpoints.md). For the argument below, extend $k$ to any integer by taking reversed horizontal sums in (2). Every denominator in the WZ pair stays nonzero at integer arguments. This extension supplies auxiliary paths to the same endpoint with $n,k\ge0$.

## 1. Reduction to a smaller endpoint

Fix an odd prime $p$, put $\ell=(p-1)/2$, and write
$$
 n=ap+v,\quad k+\ell=mp+y,\qquad 0\le v,y<p,\qquad
 h=2m-1,\quad k_0=mp-\ell=(hp+1)/2 .
$$
Let $\delta=\lfloor 2v/p\rfloor$. Suppose
$$
              y+(2n\bmod p)<p,\qquad p>2|h|+8(a+2).                  \tag{1}
$$
Then $p^2R(n,k)$ is integral at $p$ and
$$
 p^2R(n,k)\equiv\chi_{-4}(p)
       \left(R(a,m)+\frac{\delta}{2}F(a,m)\right)\pmod p.             \tag{2}
$$
The bound on $p$ is deliberately generous. It ensures that all the bounded integer factors isolated below are units at $p$, including those in the two smaller rational evaluations.

Take the path through $(0,k_0)$, $(n,k_0)$, then $(n,k)$. On the bottom segment the odd multiples $p(2j+1)$, $0\le j<m$, have the signs $\chi_{-4}(p)(-1)^j$. If $m=0$, the negative bottom segment has absolute odd factors less than $p$. Thus $p^2 R(0,k_0)\equiv\chi_{-4}(p)R(0,m)$.

For the vertical computation the denominator factors of $F(s,k_0)$ before squaring are $hp+2i,\ 1\le i\le 2s+1$. For $s=up+w,\ 0\le w<p$, $0\le s<n$, their product has $p$-adic order $\lfloor(2s+1)/p\rfloor$. Indeed $p\mid hp+2i$ precisely when $p\mid i$, and $h+2i/p$ is a nonzero odd unit in the range considered. In the numerator the factorials have order $2u+\lfloor2s/p\rfloor$. The last denominator factor of $W/F$, before squaring, is $hp+4s+4$, divisible by $p$ precisely when $w=p-1$. It follows that every vertical step with $w\ne\ell,p-1$ has valuation at least $-1$.

For the two other steps in a complete block, let $\chi=\chi_{-4}(p)$, and use the same $u\ge0$:
$$
\begin{split}
 p^2 W(up+\ell,k_0)&\equiv \tfrac12\chi F(u,m),\\
 p^2 W((u+1)p-1,k_0)&\equiv
    \chi F(u,m)\frac{(2u+1)(h+6(u+1))}{(h+4(u+1))^2}.
\end{split}                                                           \tag{3}
$$
Here are the details of the unit reductions. Wilson's identity gives $(\ell!)^2\equiv-\chi$. Grouping the nonmultiples of $p$ in complete blocks gives the stripped unit of $(ip+j)!$ as $(-1)^i i!j!$ modulo $p$, for $i<p,\ 0\le j<p$. In $\prod_{i=1}^L(hp+2i)$ each full block of nonmultiples contributes $-1$ and its stripped multiple at $i=vp$ contributes $h+2v$. At $s=up+\ell$, the resulting numerator unit together with the sign gives $p^2 F(s,k_0)\equiv\chi F(u,m)$, and the multiplier $W/F$ reduces to $1/2$ since its numerator is $4\bmod p$ and its unsquared final factor is $2\bmod p$.

At the second step set $w'=u+1,\ s=w'p-1$. The same block products, now using $(p-2)!\equiv1$, give $pF(s,k_0)\equiv-\chi(2w'-1)F(u,m)$. The numerator of $W/F$ equals
$$
 p(-12w'-2h)+p^2(40w'^2+12w'h+h^2),
$$
and its denominator is $2p^2(h+4w')^2$. This gives the second line of (3), including its sign. Both steps have order at least $-2$. Adding the two lines gives $\chi W(u,m)$ by substitution in the displayed formula for $W$. Summing the $a$ complete blocks and the possible half-block step therefore gives (2) at $k=k_0$.

For $0\le j<y$ the horizontal denominator of $F(n,k_0+j)$ involves the product of $hp+2i$ over $j+1\le i\le j+2n+1$. By (1) it contains exactly $\lfloor2n/p\rfloor$ multiples of $p$, all of valuation one. Thus
$$
 v_p(F(n,k_0+j))=2\lfloor n/p\rfloor-\lfloor2n/p\rfloor=-\delta.
$$
These steps vanish modulo $p$ after multiplication by $p^2$, proving (2).

For $p\le 2k+4n$, the rational in parentheses in (2) is strictly positive. If $a\ge1$, $U_a(m)\le U_1(0)=32/225$ by the factorial recurrence for $U_a(0)$ and monotonicity in the column. The real error formula gives $R(a,m),R(a,m)+F(a,m)/2>G-32/225>0$. For $a=0,m\ge1$, $R(0,m)\ge8/9$ and $|F(0,m)|\le1/9$. For $a=m=0$ the half-step gives $1/2$. The case $a=m=\delta=0$ in (1) forces $k+\ell+2n<p$, hence $2k+4n<p$. This excludes the sole zero. Positivity over the rationals is used only after fixing $a,m,\delta$; a prime dividing a nonzero numerator can be exceptional at a finite cutoff.

## 2. Summing the protected primes

Suppose $n\to\infty,\ k/n\to t\in[0,\infty)$. Define
$$
 H(t)=(t+2)\log(t+2)-t\log t,\qquad
 \boxed{\quad \liminf\frac{\log q(n,k)}{n}
                 \ \ge\ h(t)=4t+8-2H(t)-4\log2 .\quad}              \tag{4}
$$
For a fixed $\epsilon>0$ and odd $p$ with $\epsilon n<p\le 2k+4n$, the indices $a,m$ in (2) are bounded in terms of $t,\epsilon$. For all sufficiently large $n$ the size condition on $p$ is automatic. All the finitely many positive rational quantities in (2) then have $p$-unit numerator and denominator. Every such prime satisfying the first condition of (1) contributes $2\log p$ to the reduced denominator.

To evaluate their mass observe that the omitted condition is a carry when adding the fractional parts of $k/p+1/2$ and $2n/p$. For odd $p$ the same test results from $y=(k+\ell)\bmod p$, including the integer boundary, since $k/p+1/2=(k+\ell)/p+1/(2p)$. The carry indicator is
$$
 c_p=\left\lfloor\frac{2k+4n}{p}\right\rfloor-\left\lfloor\frac{k+2n}{p}\right\rfloor
       -\left\lfloor\frac{2k}{p}\right\rfloor+\left\lfloor\frac{k}{p}\right\rfloor
       -\left\lfloor\frac{2n}{p}\right\rfloor .
$$
Here $\lfloor z+1/2\rfloor=\lfloor2z\rfloor-\lfloor z\rfloor$. This five-term combination is zero or one for every positive real divisor in place of $p$. Therefore
$$
 T(n,k)=\frac{(2k+4n)!\,k!}{(k+2n)!\,(2k)!\,(2n)!}
$$
is an integer, by Legendre's valuation formula summed over prime powers. For $p^2>2k+4n$ its valuation is exactly $c_p$. Stirling gives $\log T(n,k)/n\to H(t)+2\log2$. Thus the sum of $\log p$ over unprotected primes in $(\epsilon n,2k+4n]$ is bounded by $\log T$. The prime number theorem applied to this full interval, followed by $\epsilon\downarrow0$, proves (4). The same computation gives the exact leading mass of primes satisfying the stated protection test: higher prime powers contribute $O(\sqrt{2k+4n}\log(2k+4n))$ to $\log T$ and primes $p\le\epsilon n$ contribute at most $O(\epsilon n)$ at first order. The valuation of $q$ at unprotected primes remains to be determined.

Every finite $t$ also has an **entire proportional subinterval** of protecting primes. For $x=p/n$ just below 2, $2/x$ is just above 1. The fractional part of $t/x+1/2$ has positive room below 1 on a sufficiently small interval: if $t/2+1/2$ is an integer and $t>0$, the fractional part immediately to its right is near zero. For $t=0$ it is constant $1/2$. Choose a closed interior subinterval so the no-carry condition holds with strict margins stable under $k/n\to t$; when $t=0$ the same positive margins hold. This proves $p^2\mid q$ for every prime on that subinterval for all sufficiently late indices. For $n=o(k)$, the bottom-row prime interval in the [height proof, §1](height.md) supplies such a subinterval on the scale $k$.

## 3. A criterion for excluding every real quadratic irrational

For every fixed real quadratic irrational $\alpha$,
$$
     q(n,k)^2\,|\alpha-R(n,k)|\ \longrightarrow\infty
                        \qquad(n\ge1,\ n+k\to\infty).                 \tag{5}
$$
This application uses the general number-theoretic result in PR #90, §2, which is a submitted mathematical dependency pending maintainer review. It states that if every prime in a fixed proportional interval divides $q>0$ and $\log(2q)$ is at most a fixed power of the indexing scale, then any fixed integral binary quadratic form of positive nonsquare discriminant has absolute value tending to infinity at $(a,q)$. Its proof separates real-quadratic unit orbits using splitting in fixed extensions or multiplicative-order estimates. [PR #90, pinned general quadratic-form theorem](https://github.com/alephnan/CatalanTranscendence/blob/b37bf00c268ed0632f40b730d34f0919257468bf/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/quadratic.md)

Indeed a failure of (5) would give a sequence with bounded left side, from which one can extract $k/n\to t\le\infty$. Use the proportional prime interval above at scale $n$ for finite $t$, or scale $k$ for $t=\infty$. The common denominator in the height proof gives $\log(2q)=O(n+k)$, and the forced interval gives $q\to\infty$. For the primitive minimal quadratic $a_0(X-\alpha)(X-\alpha')$, the associated binary form on the rational numerator and denominator equals $a_0q^2(R-\alpha)(R-\alpha')$. The second factor $R-\alpha'$ is bounded, since the endpoints converge to $G$ as $n+k\to\infty$. This contradicts the cited theorem. Consequently, even an infinite sequence with **bounded** $q^2|G-R|$ would exclude exact degree two for $G$. A fixed inverse power of $q$ beyond the ordinary Roth exponent is a stronger target.

## 4. The remaining carry primes

There is an exact test also when the first inequality in (1) fails. Keep the same bound on $p$. Put $r=2n\bmod p$, and suppose $y+r\ge p$. Set $j_0=p-r-1,\ z=y+r-p+1$, so $1\le z\le r$. The scaled value
$$
 C=p^{2+\delta}F(n,k_0+j_0)
$$
is a $p$-unit. Then
$$
 p^{2+\delta}R(n,k)\equiv
 (1-\delta)\chi_{-4}(p)R(a,m)
 + C\sum_{l=0}^{z-1}(-1)^l\binom rl^2\pmod p.                       \tag{6}
$$
Both sides are integral at $p$. In particular, for $\delta=1$ an odd prime in this range occurs **to exponent three** in the reduced denominator exactly when the displayed alternating prefix is nonzero modulo that prime.

To see this, until $j_0-1$ the horizontal terms at $k_0+j$ have valuation $-\delta$ as above. Starting at $j_0$, their denominator contains one further multiple of $p$, yielding valuation $-2-\delta$ throughout the remaining $z$ terms. At $j=j_0+l$, the quotient of consecutive horizontal terms is
$$
 -\left(\frac{hp+2(j+1)}{hp+2(j+2n+2)}\right)^2
          \equiv -\left(\frac{r-l}{l+1}\right)^2\pmod p
$$
for the transitions used in the prefix. This gives its binomial coefficients. At the canonical column $(n,k_0)$ use (2) with $y=0$; when $\delta=1$ the extra factor of $p$ erases this term. This proves (6).

The primes in (6) are disjoint from the prime-square mass in (4). One sufficient further estimate would give, uniformly on every remaining limiting slope in the closed interval between the two zeros of $\Phi$ in the [height proof](height.md), a liminf exceeding $1/40$ for $n^{-1}\sum\log p$ over the $\delta=1$ primes passing (6) and the displayed size bound. Each contributes $3\log p$; the worst missing height per $n$ is less than $3/40$. This is a sufficient additional estimate, with no positive prime mass currently proved for those binomial prefixes. At $n=192,k=137$, all carry primes larger than $\sqrt{2k+4n}$ together account for a 2,450-bit factor of the actual denominator. That finite diagnostic includes both values of $\delta$ and all surviving exponents. [Exact finite factors](certificate.json)
