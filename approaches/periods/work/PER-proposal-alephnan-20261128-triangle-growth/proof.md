# A quadratic norm obstruction for triangle pencils of higher order

Let $m=h+k$ for integers $h,k\ge0$, and let $n\ge1$ be the matrix order. The triangle pencil of #12 has positive-leading primitive determinant $P(X)=\sum_{i=0}^n C_iX^i$, with $A=C_n$. Its coefficient of $X$ in the affine moment of degree $j$ is the $j$th arcsine moment. Put
\[
 L=\max\{\max(h,k)+n,\ 2(\min(h,k)+n)\}.
\]
Consider any sequence with $m\to\infty$ and $\limsup L/m<1$. This hypothesis permits some linearly growing orders. For example, if $h/m\to x$, $u=\min(x,1-x)$, and $n/m\to r$, the condition is $r<\min(u,1/2-u)$. In particular it holds at every exceptional slope $0<x<1/4$ when $n=o(m)$.

Fix a primitive irreducible $T(X)=aX^2+bX+c\in\mathbb Z[X]$, $a>0$, with real roots $\alpha,\beta$ and discriminant $\Delta>0$. Write $K=\mathbb Q(\alpha)$ and $\mathfrak d=\{z\in\mathcal O_K:z\alpha\in\mathcal O_K\}$. A bar denotes the nontrivial automorphism of $K$.

**Theorem 1.** We have $|\operatorname{Res}(T,P)|\to\infty$ on the sequence whenever the orders $n$ are bounded or $\mathfrak d=\bar{\mathfrak d}$. The second alternative includes every monic $T$ and every $T$ for which the trace $-b/a$ is an integer. This is a statement about the specified triangle polynomials and every such real quadratic. It does not assume that $T(G)=0$.

**Theorem 2 (conditional).** Assume the rational $abc$ conjecture. For bounded $n$ on the same sequence,
\[
 \liminf_{m\to\infty}\frac{\log|\operatorname{Res}(T,P)|}{m}
 \ \ge\ 1-\limsup_{m\to\infty}L/m .
 \tag{1}
\]
At an interior slope $h/m\to x\in(0,1/4)$ the right side is $x$. Thus the zero exponential rate left open in #90 is impossible under the stated conjecture, including at a transcendental slope. Theorem 1 is independent of $abc$.

## 1. The remainder at every prime in an interval

Choose constants $\limsup L/m<c_0<c_1<1$. Eventually every rational prime $c_0m<p<c_1m$ exceeds $11$, $a$, $|\Delta|$, and $n$, and satisfies the prime interval of #89. That lemma gives $v_p(A)=2n$ and
\[
 p^{2n}(P/A)(Y/p^2)=(Y-s_p)^n\pmod p,\qquad
 s_p=\pm5\chi_{-4}(p)/6\ne0\pmod p.
\]
Here congruence of a polynomial with rational coefficients is in $\mathbb Z_{(p)}[Y]$. Consequently $p^{2i}\mid C_i$ for every $i$, $p\nmid C_0$, and $v_p(C_1)=2$ exactly. Indeed after scaling the linear coefficient is $n(-s_p)^{n-1}$ times the unit $A/p^{2n}$. [#89, primitive lemma (8)-(9), submitted head](https://github.com/alephnan/CatalanTranscendence/blob/b441884d4bcfa520e344fdad63728950203e37c5/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/primitive.md)

The algebraic integer $t=a\alpha$ satisfies $t^2+bt+ac=0$. Write
\[
 Z=a^nP(t/a)=U+Vt,\qquad
 U^2-bUV+acV^2=a^n S,\qquad S=\operatorname{Res}(T,P).
 \tag{2}
\]
Reducing in the free integer basis $1,t$ gives
\[
 U\equiv a^n C_0\pmod {p^2},\qquad
 V\equiv a^{n-1}C_1\pmod {p^4}.
 \tag{3}
\]
Terms of degree at least two contribute multiples of $p^4$. Hence $p\nmid U$ and $v_p(V)=2$. In particular $S\ne0$. The quotient
\[
 w=P(\alpha)/P(\beta)=Z/\bar Z
\]
reduces to $1$ at every prime ideal over $p$. It differs from both $1$ and $-1$ in $K$ because $V\ne0$ and $2U-bV$ is a unit at $p$. Formula (2) follows by taking the norm and using $S=a^nP(\alpha)P(\beta)$. It retains the leading coefficient for nonmonic $T$.

## 2. A common denominator with linear logarithmic growth

Let $d=m+2n-2\ge1$ be the highest moment index and $B_d=\operatorname{lcm}(1,\ldots,4d)$. With $L_j(X)=a_j+b_jX$ and $b_j=4^{-j}\binom{2j}{j}$, the triangle recurrence gives
\[
 -a_j/b_j=\sum_{i=1}^j q_i/b_i,\qquad
 \frac{q_i}{b_i}
 =\frac{2^{4i-2}(6i-1)}
 {(4i-3)(4i)(4i-1)\binom{4i-4}{2i-2}\binom{2i}{i}} .
 \tag{4}
\]
For $0\le k\le r\le4d$, $\binom rk$ divides $B_d$. Each factorial-floor difference in its $p$-valuation is either zero or one, and can be nonzero only for $p^j\le r$. Thus $D=4^d B_d^5$ clears every raw affine coefficient through $d$. It also clears every entry of the weighted matrix. The exceptional index $d=0$ does not arise eventually. [#12, affine recurrence (4) and moment identities](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md)

Both the weighted arcsine moment and the weighted triangle moment have absolute value at most one: $0\le t^j t^h(1-t)^k\le1$, and the total masses are $1$ and $0<G<1$. The rational part of a weighted affine entry subtracts $G$ times its slope from its value at $G$, so the coefficient length of each entry is at most three. Expansion of the determinant of the cleared matrix gives
\[
 \|P\|_1\le n!(3D)^n,\qquad
 \log(2\|P\|_1)=O(n(m+n)+n\log(n+1)).
 \tag{5}
\]
Removing the content only decreases the bound. The prime number theorem gives $\log B_d=O(d)$. For fixed $T$, reducing $t^j$ modulo $t^2+bt+ac$ costs a factor at most $C_T^n$ in the size of $U,V$ from (2). Formula (5) bounds $\log(2+|U|+|V|)$ by $O_T(n(m+n)+n\log(n+1))$. [Prime number theorem and Chebyshev functions](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/)

## 3. A fixed fractional ideal prevents bounded resultants

Suppose on a subsequence $S$ has one fixed signed nonzero integer value. We can fix $n$ on a further subsequence if the orders were bounded. As ideals of $\mathcal O_K$,
\[
 \mathfrak d\bar{\mathfrak d}=(a),\qquad
 I=\mathfrak d^n(P(\alpha))\subseteq\mathcal O_K,\qquad I\bar I=(S).
 \tag{6}
\]
For the first identity, at each prime ideal use its normalized valuation $v$. For $s=\alpha$, $t=\beta$,
$\min(0,v(s+t),v(st))=\min(0,v(s))+\min(0,v(t))$.
If both valuations are negative their sum is the minimum, if just one is negative then $v(s+t)$ is that valuation, and if both are nonnegative the minimum is zero. Primitivity gives $\min(v(a),v(b),v(c))=0$, so the exponents in $\mathfrak d\bar{\mathfrak d}$ and $(a)$ coincide. The definition of $\mathfrak d$ makes $\mathfrak d^n P(\alpha)$ integral term by term. Taking the product with the conjugate gives the last identity.

There are finitely many integral ideal divisors of $(S)$, so we can take $I$ fixed. Now
\[
 (w)=(I/\bar I)(\bar{\mathfrak d}/\mathfrak d)^n .
 \tag{7}
\]
This is fixed if $n$ is fixed or $\bar{\mathfrak d}=\mathfrak d$. If $\alpha+\beta$ is an integer, every negative valuation of $\alpha$ also occurs with the same value for $\beta=(\alpha+\beta)-\alpha$. The same argument with $\alpha,\beta$ reversed proves the denominator-ideal condition. This includes such nonmonic examples as $3X^2-1$.

For clarity, the interval argument used at this point is recorded below. It is the rank-one argument of #90, §§2a-2b. Its inputs here are the fixed principal fractional ideal $(w)$, $w\bar w=1$, the congruence at every prime above every $p\in(c_0m,c_1m)$, $w\ne\pm1$, and the polynomial bound on $\log\max(|w|,|w|^{-1})$. For the last bound use $|P(\alpha)P(\beta)|=|S|a^{-n}$ and (5) on each embedding. [#90, fixed-level proof, submitted head](https://github.com/alephnan/CatalanTranscendence/blob/b37bf00c268ed0632f40b730d34f0919257468bf/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/quadratic.md)

* If $(w)$ has a nonzero valuation $e$, choose an odd prime $\ell\nmid e$. Choose a fixed $w_0$ on the subsequence. Since $w/w_0$ is a norm-one unit in a real quadratic field, after fixing the sign one can write $w=\rho\eta^j$ with $\rho$ fixed of norm one and $\eta$ a fixed generator of the positive norm-one units. Fix $j\bmod\ell$ and absorb the residue into $\rho$. Thus $w=u\eta^{\ell k}$ and $v(u)=e$. The fixed fields $L_0=K(\zeta_\ell)$ and $E=L_0(u^{1/\ell})$ are Galois over $\mathbb Q$. Indeed a conjugate of $u$ is $u$ or $u^{-1}$, and $E$ contains all roots of both binomials. Ramification indices in $L_0/K$ divide $\ell-1$, hence $u$ is not an $\ell$th power in $L_0$ and $[E:L_0]>1$. Chebotarev gives positive natural prime density to primes splitting completely in $L_0$ and not in $E$. Every sufficiently large interval $(c_0m,c_1m)$ contains one away from the finite bad primes. For such a prime the congruence $w\equiv1$ makes $u$ an $\ell$th power in the residue field. The binomial then splits there with distinct roots, contradicting its Frobenius in $E$.
* If $(w)$ is the unit ideal, write $w=\pm\epsilon^j$ for a fixed real fundamental unit $\epsilon>1$. The exclusions $w\ne\pm1$ give $N=2|j|>0$, with $N=O(m^C)$ for some fixed $C$ by (5). At each of the $\asymp m/\log m$ split primes of our interval the order $d_p$ of $\epsilon$ in one residue field divides both $N$ and $p-1$. For a divisor $d_p=d\le\sqrt m$, each such prime divides the nonzero integer $|\operatorname{Norm}(\epsilon^d-1)|$, of logarithm $O(d+1)$. For $d>\sqrt m$ there are at most $1+c_1m/d$ integers in the congruence class $1\bmod d$ in the interval. Summing over divisors gives $O(\tau(N)\sqrt m)=m^{1/2+o(1)}$ possible primes, a contradiction. Here $\tau(N)=N^{o(1)}$ in the usual upper-bound sense.

The unit theorem and prime-density input concern fixed fields, after taking subsequences. No discriminant-uniform prime estimate is used. This proves Theorem 1. [Milne, *Algebraic Number Theory*, v3.08, Theorems 5.1 and 8.31](https://www.jmilne.org/math/CourseNotes/ANT.pdf)

## 4. A conditional exponential rate from squared divisibility

Fix a bound on $n$, let $g=\gcd(U,V)>0$ and put $u=U/g$, $v=V/g$, $s_0=a^n S/g^2\in\mathbb Z\setminus\{0\}$. Each forced prime has $p\nmid g$ and $v_p(v)=2$ by (3). With $\Pi=\prod_{c_0m<p<c_1m}p$, we have $\operatorname{rad}(|v|)\le |v|/\Pi$. For $l=2u-bv$,
\[
 l^2-\Delta v^2=4s_0,\qquad \gcd(l,v)\mid2 .
\]
Here $v$ and $l$ are nonzero by (3). Dividing the displayed identity by $\gcd(l^2,\Delta v^2)\le4\Delta$ gives a coprime integer $abc$ triple up to signs. Put $H=\max(|l|,|v|)$. Its largest entry is at least $H^2/(4\Delta)$, and the radical of its product is at most $C_\Delta H^2|s_0|/\Pi$. Under the conjecture, for every fixed $\epsilon>0$,
\[
 |s_0|\gg_{\epsilon,\Delta}\Pi\,H^{-2\epsilon/(1+\epsilon)} .
\]
For bounded $n$, (5) gives $\log H=O_T(m)$, with a constant allowed to depend on the order bound. Also $|S|=g^2|s_0|/a^n$. By the prime number theorem $\log\Pi/m\to c_1-c_0$. First let $\epsilon\downarrow0$, then widen the fixed interval up to $(\limsup L/m,1)$ to obtain (1). [Rudnick, *The ABC conjecture*, Conjecture 1 (Masser–Oesterlé)](https://www.math.tau.ac.il/~rudnick/courses/open%20problems%202018/abc.pdf)

## Exact scope for retirement

If $T$ were the quadratic minimal polynomial of $G=L(2,\chi_{-4})$, #89 handles all limiting slopes in $[0,1]$ other than the possible exceptional slope in $(0,1/4)$ when $n=o(m)$. Theorem 1 handles that slope for every bounded order, and also for growing orders with $\mathfrak d=\bar{\mathfrak d}$. Compactness of $[0,1]$ combines these statements even if $h/m$ oscillates. The minimum over $0\le h\le m$ of the absolute integer resultant therefore tends to infinity in those stated regimes. Retire bounded-resultant searches there, preserving the triangle pencils, their proofs and their other uses. [#89, actual conjugates, §3](https://github.com/alephnan/CatalanTranscendence/blob/b441884d4bcfa520e344fdad63728950203e37c5/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/primitive.md)

For unrestricted nonmonic $T$ and unbounded $n$, the factor $(\bar{\mathfrak d}/\mathfrak d)^n$ in (7) can vary at split primes dividing $a$. For example $2X^2-X-2$ has split $2$ in $\mathbb Q(\sqrt{17})$ and the two roots have $2$-adic valuations $-1$ and $1$ at the two embeddings. This is the first obstruction to applying the fixed-ideal proof unchanged. A next question is to control the powers of this extra ideal along the actual matrix orders. An unconditional exponential bound at the exceptional quadratic slope also remains open.
