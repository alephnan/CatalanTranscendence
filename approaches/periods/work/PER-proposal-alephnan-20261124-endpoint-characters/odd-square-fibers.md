# Odd-square poles force divisors in the first nonzero coefficient row

Let $P\in\mathbb Z[y,X]$ have bidegree at most $(n,m)$ and centered height $H$. Suppose $P(0,0)\ne0$ and $P(u-1,f(u))=O(u^M)$, where $f(u)=F(u/(2-u))$ and
$$
 F(z)=\sum_{k\ge0}\frac{(-z)^k}{(2k+1)^2}.
$$
These assumptions hold for every proposed [lower-contact lift](low-contact.md). The results apply even when the contact is obtained through mixed terms. Assume $m\ge1$. Remove the largest common power $(1+y)^e$ from $P$, and call the resulting integral polynomial $Q$. Its initial coefficient polynomial
$$
 B(X)=Q(-1,X)=[u^e]P(u-1,X)
$$
is nonzero. Write $r=M-e$, and suppose $r>0$. The content of a nonzero integer polynomial is the positive gcd of its coefficients.

## A finite divisor at every odd prime

For each odd prime $p$ write $\ell=(p-1)/2$. If $m\ell<r$ then
$$
                              p^2\mid\operatorname{cont}B.                   \tag{1}
$$
This includes primes smaller than $m$ and prefixes reaching higher powers of $p$. To prove it, put $d=\deg_y Q$ and
$$
 \widetilde Q(z,X)=(1+z)^d Q((z-1)/(z+1),X).
$$
This integral polynomial has $\widetilde Q(0,X)=B(X)$ and $E(z)=\widetilde Q(z,F(z))=O(z^r)$. The change $u=2z/(1+z)$ preserves order in characteristic zero.

For every $k>0$ we have $k\ge\ell\,v_p(2k+1)$, with equality precisely when $k=\ell$. For valuation $j\ge1$, this follows from $k\ge(p^j-1)/2$, with $(p^j-1)/2>j\ell$ for $j\ge2$. Expand $\widetilde Q(z,1+Z)$ in powers of $z,Z$, and substitute $Z=F-1$. For $1\le a\le m$ with $a\ell<r$, consider the vanishing coefficient $[z^{a\ell}]E$. Any product of positive-degree coefficients of $F-1$ appearing here has total denominator valuation at most $2a$. To attain $2a$ requires exactly $a$ copies of its coefficient at $k=\ell$ and zero explicit $z$-degree. Every other term has denominator valuation at most $2a-2$. Multiplying the coefficient identity by $p^{2a}$ therefore gives
$$
                 (-1)^{a\ell}[Z^a]B(1+Z)\equiv0\pmod{p^2}.
$$
The constant $B(1)$ is zero since $r>0$. If $m\ell<r$ all coefficients of $B(1+Z)$ are divisible by $p^2$. Integral translation preserves this property, proving (1). This weight argument extends the [first-pole calculation](https://github.com/alephnan/CatalanTranscendence/pull/53) to the entire fiber and removes the square-cutoff condition for these coefficients.

There is a higher-power conclusion for fixed primes. For any integer $j\ge1$ let $\ell_j=(p^j-1)/2$. Then
$$
          r\ge4(j+1)m\ell_j\quad\Longrightarrow\quad
                         p^{2j}\mid\operatorname{cont}B.                     \tag{2}
$$
Give $\mathbb Q_p(X)$ the Gauss absolute value in $X$ (the maximum coefficient absolute value on polynomials and its multiplicative extension to fractions). For a series $C(z)=\sum C_k z^k$ use $\|C\|_w=\max_k |C_k|_p p^{-wk}$ with $w>0$. The series used below converge for this norm. The norm is multiplicative: take the least index attaining the maximum in each of two factors. At the sum of those indices their product term strictly dominates all others having that same index. This also justifies its use at nonintegral weights.

Put $w'=1/(4\ell_j)$ and $w=3/(4\ell_j)$. The pole of valuation $-2j$ at $z^{\ell_j}$ gives $\|F-X\|_w\ge p^{2j-3/4}$. Also $\|F\|_{w'}\le p^{2j+2}$. To check the upper bound, a denominator valuation $2(j+t)$ with $t\ge0$ first occurs at $\ell_{j+t}\ge p^t\ell_j$. Its contribution to the logarithm in base $p$ is at most $2j+2t-3^t/4\le2j+2$. Smaller denominators satisfy the same bound.

Let $K(z)=\widetilde Q(z,X)$. Then $\|K\|_w\le1$, and, since $E$ has order at least $r$,
$$
 \|E\|_w\le p^{-(w-w')r}\|E\|_{w'}
             \le p^{-r/(2\ell_j)+m(2j+2)}\le1.
$$
The polynomial difference gives $E-K=(F-X)D$ for a convergent series $D$. Multiplicativity yields $\|D\|_w\le p^{-2j+3/4}$. At zero, $K(0)=(X-1)D(0)$ and $|X-1|_p=1$. The coefficient valuations of $B=K(0)$ are integers, so each is at least $2j$. This proves (2).

## Prescribed endpoint lifts attaining the prime support

The prime 2 has a different valuation. For $k\ge1$,
$$
 [u^k]f(u)=-\frac{(k-1)!}{2\cdot3\cdot5\cdots(2k+1)}
              \sum_{a=1}^k\frac1{2a+1}.
$$
Indeed, in the coefficient formula for the substitution $z=u/(2-u)$, use the negative derivative at $b=3$ of $\sum_{h=0}^{k-1}(-1)^h\binom{k-1}{h}/(b+2h)=2^{k-1}(k-1)!/\prod_{h=0}^{k-1}(b+2h)$, an identity of partial fractions. The coefficient at $k=1$ is $-1/18$. At $k=2$ the harmonic sum has even numerator, and for $k\ge3$ the factorial is even. Thus $2f$ is integral at 2, with all positive-order coefficients of $f$ except the first integral there. Substituting $u=2t$ gives $f(2t)\equiv1+t\pmod2$. If $r>m$, reduction of $Q(2t-1,f(2t))$ shows that $B(1+t)=0\pmod2$, since it has degree at most $m$ and order at least $r$. This proves $2\mid\operatorname{cont}B$.

Let $1\le M\le n$, $L=\lceil M/m\rceil$ and $S\in\mathbb Z[X]$ have degree at most $m$. There is an integral matched polynomial with exact endpoint $S$, no common $1+y$ factor, and first fiber a scalar multiple of $(X-1)^m$ whose full content is exactly
$$
 2^{\mathbf 1_{M>m}}\gcd(D_M,D_L^m),\qquad D_k=\operatorname{lcm}(1,3,\ldots,2k-1)^2.         \tag{3a}
$$
Thus the set of forced prime divisors, the valuation at 2, and the odd prime support in (1) are optimal simultaneously. For every forced $p$ with $p^2>2M-1$ the valuation two is also optimal.

To construct the form, let $F_{<k}$ be the Taylor polynomial through degree $k-1$ and put
$$
 U_k(y,X)=D_k(1-y)^{k-1}\left[X-F_{<k}\left(\frac{1+y}{1-y}\right)\right].
$$
It is integral and has contact $k$, since the first omitted coefficient of $F$ is nonzero and the variable change has nonzero linear term at the origin. For the scalar form truncate in $u$, using $V_1=2D_M\bigl(X-f_{<M}(1+y)\bigr)(X-1)^{m-1}$. Its coefficients are integral. The substitution $z=u/(2-u)$ introduces only powers of two beyond the odd divisors of $D_M$, and the preceding formula proves $2f$ integral at 2. Use $V_1$ and $U_L^m$. Their degrees in $y$ are at most $M-1$ and $m(L-1)<M$. Their contacts are at least $M$ and $mL\ge M$. At $y=-1$ the two fibers are $(X-1)^m$ times $c_1=2D_M$ and $c_m=2^{m(L-1)}D_L^m$, respectively. Choose an integral Bézout combination $V$ of these forms giving the positive gcd of the two scalars. Then
$$
 P=V+(1+y)^M\,[S(X)-V(0,X)]
$$
has the required contact, bidegree, endpoint and first fiber. The odd primes in (3a) are precisely $p\le2L-1$, equivalently $m(p-1)/2<M$. For the trinomial $S_j$ and $m=o(M)$ these explicit forms have at most exponential height $e^{O(M)}$. Indeed $\log D_k=O(k)$, $U_k$ has coefficient length at most $2^{k-1}(k+1)D_k$, $|[u^k]f|\le1$ from the substitution formula, and Bézout coefficients can be chosen of size at most $\max(c_1,c_m)$.

For $M\to\infty$ and $m=o(\sqrt M)$ this determines the minimum logarithm of the full first-fiber content over integral matched forms with $e=0$ and prescribed exact endpoint $S$:
$$
                         (4+o(1))\frac{M}{m}.                               \tag{3b}
$$
Equation (1) supplies the lower bound. In (3a) the extra odd prime powers beyond the forced squares contribute at most $2\sum_{q^b\le2M-1,\ b\ge2}\log q=O(\sqrt M)$, where $q$ runs over primes. This estimate follows from $\vartheta(t)=O(t)$ and summation over $b\ge2$. The prime number theorem gives $2\vartheta(2L-1)=(4+o(1))M/m$, which dominates the extra term and the possible dyadic contribution $\log2$. Thus the prime divisibility cost on this particular fiber is sharp in leading order, even when the endpoint is fixed exactly. No subexponential height estimate for the whole lift follows.

For a fixed odd $p$, (2) gives valuation at least $2\log_p(M/m)-O_p(\log\log(M/m+2))$ when $e=0$ and $M/m\to\infty$. Indeed one may choose $j=\lfloor\log_p(M/m)-\log_p(\log_p(M/m)+1)\rfloor-C_p$ with a sufficiently large fixed $C_p$. Construction (3a) gives at most $2\lfloor\log_p(2M-1)\rfloor$. If $m=M^{o(1)}$, the leading term $2\log_p M$ in the minimum is therefore sharp at each fixed odd prime.

## A height floor for the actual mixed polynomial

For finite parameters with $r>0$, the following two bounds hold simultaneously:
$$
 H\binom{n+1}{e+1}\ \ge\!
   \prod_{\substack{p\ \mathrm{odd\ prime}\\m(p-1)/2<r}}p^2,
 \qquad (n+1)H^2\ge \frac{(n-e)!(n+e)!}{(n!)^2}.                           \tag{3}
$$
For the first inequality take any nonzero raw $X$ coefficient in $B$. Its absolute value is at most $H\sum_{i=e}^n\binom{i}{e}=H\binom{n+1}{e+1}$, and (1) supplies the divisor. For the second apply the [exact Gram minimum](low-contact.md) to $[X^0]P(y,X)$, whose constant is a nonzero integer and whose coefficient norm is at most $\sqrt{n+1}\,H$. The second bound also holds for $e\ge M$.

There is a fixed-degree consequence. Let $M/n\to\lambda>0$ with $m$ fixed, and define the continuous functions on $[0,1]$
$$
 g(a)=\tfrac12\big[(1-a)\log(1-a)+(1+a)\log(1+a)\big],\qquad
 b(a)=-a\log a-(1-a)\log(1-a),
$$
with $0\log0=0$. Every sequence of mixed lifts satisfies
$$
 \liminf \frac{\log H}{n}\ \ge \min_{0\le a\le1}\max\left\{g(a),\frac{4(\lambda-a)_+}{m}-b(a)\right\}>0.   \tag{3c}
$$
Along any subsequence with $e/n\to a$, Stirling's formula on the second inequality of (3) gives $g(a)$. For $a<\lambda$, the prime number theorem on the first inequality and the binomial entropy bound give $4(\lambda-a)/m-b(a)$. For $a\ge\lambda$ this second expression with the positive part is at most zero. Compactness gives (3c), and the minimum is positive because $g(a)>0$ for $a>0$ and the second term is positive at zero.

At $\lambda=19/24$ and $m=2$ or $6$, this bound exceeds $1/100$, while the [real endpoint gain](low-contact.md) is $L_\lambda<1/100$. For the lower bound split at $a_0=29/200$. On $a\ge a_0$, $g(a)\ge a_0^2/2>1/100$ since $g''(a)=1/(1-a^2)\ge1$. On $a\le a_0$, $b$ increases, and
$$
 b(a_0)\le a_0\log(1/a_0)+a_0-a_0^2/2
          < (97/50)a_0+a_0-a_0^2/2.
$$
Here $-(1-a)\log(1-a)\le a-a^2/2$ by its Taylor series, and the exponential series through its seventh power gives $e^{97/50}>200/29$. Subtracting this entropy upper bound from $4(19/24-a_0)/6$ leaves more than $1/100$. Finally $3+\sqrt8<583/100$ and $(583/100)^{19}<(101/25)^{24}$ give $L_\lambda<\log(101/100)<1/100$. Thus these two fixed cyclotomic degrees consume the entire real exponential gain in the displayed centered-height estimate, even before bounding any other conjugate. This exclusion concerns that height test at these degrees.

Suppose $m\to\infty$, $m=o(n)$ and $M/n\to\lambda>0$. Then
$$
 \liminf \frac{m^2\log^2 m}{n}\log\big(\sqrt{n+1}\,H\big)\ge 8\lambda^2.   \tag{4}
$$
In particular if $m^2\log^2m\log(n+1)=o(n)$ the square-root factor can be removed. In this range every mixed lift has $H\ge\exp((8\lambda^2-o(1))n/(m^2\log^2m))$, which rules out polynomial height. These estimates leave possible subexponential heights above this floor.

To prove (4), suppose on a subsequence that $\log(\sqrt{n+1}\,H)\le Cn/(m^2\log^2m)$ for some $0<C<8\lambda^2$. The factorial quotient in (3) is $\prod_{h=1}^e(1+e/(n-e+h))$. Its logarithm is at least $e^2/(n+e)$ by $\log(1+t)\ge t/(1+t)$. Thus $e=o(n)$ first, and then
$$
 e\le (\sqrt{2C}+o(1))\frac{n}{m\log m},\qquad r/n\to\lambda.
$$
The assumed upper bound also implies $m^2\log^2m\log(n+1)=O(n)$, since $H\ge1$. Thus $n/(m\log m)\to\infty$ and $\log(n+1)=o(n/m)$. The bound $\binom Nk\le(\mathrm e N/k)^k$ is increasing on the right in $k\le N$. Substituting the upper bound on $e+1$ gives
$$
 \log\binom{n+1}{e+1}\le(\sqrt{2C}+o(1))\frac{n}{m}.
$$
Meanwhile the logarithm of the prime product in (3) is $(4\lambda+o(1))n/m$ by the prime number theorem, since $r/m\to\infty$ (an endpoint prime affects the logarithm by only $O(\log(r/m+2))$). Also $\log H=o(n/m)$ on this subsequence. Equation (3) now requires $4\lambda\le\sqrt{2C}$, a contradiction. [Prime number theorem](https://dlmf.nist.gov/27.2)

If the common power is absent, (3) directly strengthens the lower bound to $\log((n+1)H)\ge(4\lambda-o(1))n/m$. More generally any proposed subexponential-height diagonal has $e=o(n)$ by (3), so $r/m\to\infty$. Equations (1) and (2) then force every coefficient of its first nonzero fiber to be divisible by $p^a$ eventually for each fixed odd prime $p$ and each fixed positive integer $a$. The prescribed residue lies on the different fiber $y=0$.

At $\lambda=19/24$, the exact finite inequalities (3) give the following height exclusions, covering every common power $e$ and all mixed lifts. For each row, values $e\ge e_0$ are covered by the monotone factorial quotient, and smaller values by the prime product at $e=e_0-1$ and monotonicity of the binomial factor in the range used.

| $n$ | $m$ | $M$ | Split $e_0$ | Proved bound |
|---:|---:|---:|---:|---:|
| 1,000 | 2 | 791 | 391 | $H>2^{108}$ |
| 5,000 | 6 | 3,958 | 706 | $H>2^{65}$ |
| 100,000 | 18 | 79,166 | 3,878 | $H>2^{100}$ |

[Exact finite checks](replay_odd_square_fibers.py)
