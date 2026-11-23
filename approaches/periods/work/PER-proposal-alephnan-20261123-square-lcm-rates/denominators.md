# The exponential growth of the least common denominator

For $|x|<1$ set
$$
 F(x)=\sum_{j\ge0}\frac{x^j}{(2j+1)^2},\qquad
 A(x)=\sum_{j\ge0}\frac{x^j}{2j+1},\qquad
 D(x)=\sum_{j\ge0}\frac{x^{2j}}{(2j+1)^4}.
$$

Keep $F^2$ in this Taylor variable with coefficient one. Consider finite corrections
$$
 V=F^2+\sum_{t\ge1}U_t(x)D(x^t)
       +\sum_{\mathbf d}W_{\mathbf d}(x)\prod_{i=1}^4 A(x^{d_i})
     =\sum_{n\ge0}v_n x^n . \tag{1}
$$
All weights are fixed polynomials in $\mathbb Q[x]$. The positive integers $t$ are arbitrary, and $\mathbf d$ runs over nondecreasing tuples of four positive odd integers. Combine identical tuples. At $x=-1$ the radial values of $F,A,D(x^t)$ are $G,\pi/4,\pi^4/96$, respectively. Indeed $A(-z)=\arctan(\sqrt z)/\sqrt z$ for $0<z<1$ and $D(\pm1)=(1-2^{-4})\zeta(4)$. Assume $8\sum_t U_t(-1)+3\sum_{\mathbf d}W_{\mathbf d}(-1)=0$, exactly the condition $V(-1)=G^2$. [DLMF 1.2.8, (4.24.3)](https://dlmf.nist.gov/4.24.E3) · [DLMF (25.6.1)](https://dlmf.nist.gov/25.6.E1)

Define $L_N(V)=\operatorname{lcm}_{0\le n\le N}\operatorname{den}(v_n)$ using reduced positive denominators, with $\operatorname{den}(0)=1$. Use natural logarithms, $v_p(p)=1$ and $v_p(0)=+\infty$.

**Theorem.** The limit $\lambda(V)=\lim_{N\to\infty}\log L_N(V)/N$ exists. Let $K$ be the integer defined in §1, so the first fourth power of a sufficiently large prime $p$ occurs at $Kp+O(1)$. At each fixed $K\ge1$ the minimum possible rate is
$$
 \boxed{\ \lambda_{\min}(K)=4+\frac{2}{K}\ } .
$$
Consequently the infimum over all fixed series (1) is $4$ and each individual rate exceeds $4$. Sections 2–3 give the rate of every member, including the extra cost when a third power of $p$ appears early. Section 4 shows that the rate is preserved by every $a+bF+cV$ with $a,b,c\in\mathbb Q[x]$ and $c\ne0$. The [constructions](families.md) attain the displayed minimum for each $K$.

## 1. The fourth power

Take $q=p^r$, $r\ge1$, and $m_q=(q-1)/2$. Up to any fixed multiple of $q$ plus a fixed offset, $2n+1<pq$ for all sufficiently large $p$, uniformly in $r$. Exclude primes in the fixed weights' denominators. Each odd denominator base then has valuation at most $r$. A summand of $q^4v_n$ can survive modulo $p$ only when every base is divisible by $q$. Write the corresponding index as $m_q+a q$, with base $q(2a+1)$.

For these terms define the rational sum $R_{k,h}$ at index $kq+h$ by the following rules. Polynomial shifts are in the original variable.

| Term | $(k,h)$ | Contribution after multiplication by $q^4$ |
| --- | --- | --- |
| $F^2$, ordered indices $m_q+aq,m_q+bq$ | $(a+b+1,-1)$ | $1/((2a+1)^2(2b+1)^2)$ |
| $u_\ell x^\ell D(x^t)$ | $(t(2a+1),\ell-t)$ | $u_\ell/(2a+1)^4$ |
| $w_\ell x^\ell\prod A(x^{d_i})$, $s=\frac12\sum d_i$ | $(s+\sum_i d_i a_i,\ell-s)$ | $w_\ell/\prod_i(2a_i+1)$ |

All $a,b,a_i$ are nonnegative integers. There are finitely many possible offsets $h$, and each $(k,h)$ collects finitely many contributions. At $q=1$ these are the original terms, so $v_n=\sum_{k+h=n}R_{k,h}$. Some group is nonzero since $V(-1)=G^2>0$ (the alternating series gives $G\ge 1-1/9$). Choose the least $k=K$ with a nonzero group and its least such offset $h_4$.

For all sufficiently large primes $p$ and every $r\ge1$, the first coefficient with valuation at most $-4r$ is at $Kq+h_4$ and
$$
 q^4v_{Kq+h_4}\equiv R_{K,h_4}\pmod p,\qquad v_p(v_{Kq+h_4})=-4r. \tag{2}
$$
Take $p$ larger than the spread of the offsets, so indices of successive groups are ordered by $k$ and then $h$. Enlarge $p$ so $2(Kq+h_4)+1<pq$ and $R_{K,h_4}$ is a $p$-adic unit. All other summands in the scaled coefficient are multiples of $p$. Before this index each full group sums to **zero over $\mathbb Q$**, a fact needed to count the third powers next.

## 2. The third power

For the rest of the proof take $r=1$ and $m=(p-1)/2$. The first $p$ in a reduced denominator already occurs twice at $n=m$. The ordered pairs $(0,m),(m,0)$ in $F^2$ give $p^2v_m\equiv2\pmod p$. Each diagonal first introduces a multiple of $p$ at or after $2m$, and a four-factor product can have at most one at $m$. All coefficients before $m$ are $p$-integral.

Before $Kp+h_4$, remove the full groups of §1, which sum to zero exactly. The remaining $F^2$ terms have at most two factors of $p$ and the remaining diagonal terms are $p$-integral. Only a product with exactly three divisible bases can cause a third power. The following finite test locates the first one.

For each positive odd $u<2K$ and each dilation $d$ appearing in a product, form the polynomial
$$
 C_{u,d}(x)=
 \sum_{\mathbf d}\ \sum_{i:\ d_i=d} W_{\mathbf d}(x)
 \sum_{\substack{a_j\ge0\ (j\ne i)\\
                  \sum_{j\ne i} d_j(2a_j+1)=u}}
 \frac{x^{\sum_{j\ne i}d_j a_j}}{\prod_{j\ne i}(2a_j+1)} . \tag{3}
$$
The three indices are ordered. The omitted factor $i$ must have a base coprime to $p$. Indeed, the three chosen indices contribute total exponent $um+\sum_{j\ne i} d_j a_j$, using $p=2m+1$. After multiplication by $p^3$ their contribution, including the omitted factor, is the coefficient of
$$
 x^{um}\sum_d C_{u,d}(x) A_p(x^d),\qquad
 A_p(x)=\sum_{\substack{j\ge0\\p\nmid2j+1}}\frac{x^j}{2j+1}. \tag{4}
$$
Every term with exactly three divisible bases is counted once. If all the polynomials in a row $u$ vanish, (4) vanishes identically, including at offsets that grow with $p$.

The functions $A(x^d)$ for distinct $d$ are linearly independent over $\mathbb Q[x]$. To prove this, take the largest $d$ with a nonzero polynomial multiplier and a primitive $d$th root of unity $\xi$. The terms with smaller dilations are holomorphic near $\xi$ by $A(z)=\int_0^1(1-zt^2)^{-1}dt$ off the slit $[1,\infty)$. Near $z=1$, that integral gives
$$
 A(z)=\frac{2\log(1+\sqrt z)-\log(1-z)}{2\sqrt z},\qquad \sqrt1=1.
$$
A loop around $\xi$ changes $A(x^d)$ by a nonzero analytic germ. Multiplication by a nonzero polynomial preserves that change, even when the polynomial vanishes at $\xi$. A zero combination is single-valued, which gives the contradiction.

If some row of (3) is nonzero, choose its least $u$ and let $h_3$ be the order at zero of $\sum_d C_{u,d}(x)A(x^d)$. This order is finite by the independence just proved. For fixed offsets through $h_3$ and all sufficiently large $p$, the coefficients of $A_p$ agree with those of $A$. Earlier rows vanish identically, later rows start at least $2m$ further on, and $p$ avoids the numerator and denominator of the first nonzero rational coefficient. Thus the first third power is at $um+h_3$. If every tested row vanishes, the first third and fourth powers occur together at $Kp+h_4$. Indeed the next possible odd $u$ is at least $2K+1$, and $(2K+1)m>Kp+h_4$ for sufficiently large $p$.

## 3. Summing over primes

Let $M(t)=\operatorname{lcm}(1,\ldots,\lfloor t\rfloor)$ with empty value $1$. The common denominator divides a fixed integer times $M(2N+1)^4$ since every input base is at most $2N+1$. Hence primes $p\le\sqrt{2N+1}$ contribute $O(\sqrt N\log N)$ to $\log L_N(V)$, and each fixed exceptional prime contributes $O(\log N)$. For the remaining primes, the valuation of the common denominator counts how many of the four thresholds have occurred by $N$. The first threshold occurs twice. We may include the small and exceptional primes in these threshold sums at an additional cost $o(N)$.

Write $\vartheta(t)=\sum_{p\le t}\log p$. With a nonzero third-power row, the three contributions to $\log L_N(V)$ are
$$
 2\vartheta(2N+1)+\vartheta\big((2N+u-2h_3)/u\big)
       +\vartheta\big((N-h_4)/K\big)+o(N).
$$
If all rows vanish the last two sums become $2\vartheta((N-h_4)/K)$. The ordinary prime number theorem $\vartheta(t)\sim t$ for real $t\to\infty$ therefore gives
$$
 \lambda(V)=
 \begin{cases}
 4+2/u+1/K,&\text{first nonzero row }u<2K,\\
 4+2/K,&\text{all rows in (3) vanish}.
 \end{cases} \tag{5}
$$
Since $u<2K$, an early third power strictly increases the rate. [Selberg, *Annals of Mathematics* 50 (1949), (1.1)–(1.2)](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf)

## 4. A polynomial combination for a hypothetical relation

Let $H=a+bF+cV$ with $a,b,c\in\mathbb Q[x]$ and $c\ne0$. At $n=m+h$ for fixed $h\ge0$ and sufficiently large $p$,
$$
 p^2[x^{m+h}]H\equiv[x^h]\bigl(b+2cF\bigr)\pmod p.
$$
This counts the single divisible base in $bF$ and either position in $cF^2$. All other terms here have at most one factor of $p$. Rationality of $F$ would give rationality of $(2x\,d/dx+1)F=A$, contradicting its logarithmic branch at one established in §2. Thus $b+2cF$ is nonzero. The first and second powers of $p$ each occur between $m$ and $m+O(1)$, which contributes the same limiting rate $4$.

For the third and fourth thresholds let $s$ be the least exponent in $c$ with a nonzero coefficient. At sufficiently large $p$ that coefficient is a unit. If $n_0$ is the first index of $V$ with valuation at most $-j$, $j=3$ or $4$, then $cV$ first reaches that threshold at $n_0+s$. The new summand at that index is a unit times $v_{n_0}$ and all other summands are more integral. Up to these indices $a+bF$ has valuation at least $-2$. The two thresholds therefore move by fixed offsets, giving $\lambda(H)=\lambda(V)$ by the same prime count. This applies even when $H(-1)=0$ under a proposed relation.

In particular $M(n)M(n/2)$ cannot clear all the coefficients of $H$. If it did, its $N$th value would clear the entire prefix by divisibility. Its log is $(3/2)N+o(N)$ because $\log M(N)=\vartheta(N)+O(\sqrt N\log^2 N)$. The latter error bounds all contributions from prime powers of exponent at least two. The required rate in (5) exceeds $4$. This answers the coefficient question for the specified Taylor variable. [Calegari–Dimitrov–Tang, arXiv:2408.15403v2, Theorem 2.8.4](https://arxiv.org/html/2408.15403v2)
