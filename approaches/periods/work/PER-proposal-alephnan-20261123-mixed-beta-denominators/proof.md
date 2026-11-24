# The first coefficient requiring four powers of a prime

For positive integers $d,h$, write
$$
 F_d(x)=\sum_{j\ge0}\frac{x^{dj}}{(2j+1)^2},\qquad
 A_d(x)=\sum_{j\ge0}\frac{x^{dj}}{2j+1},\qquad
 D_h(x)=\sum_{j\ge0}\frac{x^{2hj}}{(2j+1)^4}.
$$
Let $\mathcal S$ be a finite set of positive **odd** integers. Take
$$
 T=R+\sum_d S_d F_d+\sum_{a\le b} C_{ab}F_aF_b
    +\sum_{\mathbf d}W_{\mathbf d}\prod_{i=1}^4 A_{d_i}
    +\sum_h V_hD_h=\sum_{n\ge0}t_n x^n. \tag{1}
$$
All weights are fixed polynomials in $\mathbb Q[x]$. Indices $a,b,d,d_i$ belong to $\mathcal S$, the four-tuples are nondecreasing, and the $h$ range over any finite set of positive integers. Combine identical terms before requiring that **some $C_{ab}$ is nonzero**. At $x=-1$ each $F_d$ equals $G=L(2,\chi_{-4})$, for the primitive odd character modulo four, with no shift. The statement allows any endpoint, including zero.

**Theorem.** There are effectively computable integers $K\ge1$ and $r$ and a rational $c\ne0$, all depending only on (1), such that for every sufficiently large prime $p$ and every integer $j\ge1$, the first $n\ge0$ with $v_p(t_n)\le-4j$ is
$$
 n=Kp^j+r,\qquad v_p(t_n)=-4j,\qquad p^{4j}t_n\equiv c\pmod p. \tag{2}
$$
Here $v_p(p)=1$ and $v_p(0)=+\infty$. Congruences are taken in the rationals integral at $p$. The bound on $p$ is uniform in $j$.

## 1. Group terms for which all denominator bases are divisible by the same prime power

Put $B_s(u)=\sum_{v>0,\ v\ {\rm odd}}u^v/v^s$. For a polynomial $P$, let $P_\ell=[x^\ell]P$, taken as zero outside its support. For each integer $r$ form
$$
\begin{aligned}
 J_r(u)={}&\sum_{a\le b}(C_{ab})_{r+(a+b)/2}\,B_2(u^a)B_2(u^b)\\
 &+\sum_{\mathbf d}(W_{\mathbf d})_{r+(\sum_i d_i)/2}\,\prod_{i=1}^4 B_1(u^{d_i})
   +\sum_h(V_h)_{r+h}\,B_4(u^{2h}).
\end{aligned} \tag{3}
$$
Only finitely many offsets $r$ occur. All exponents are positive and even. Section 2 shows that some $J_r$ is nonzero. Enumerate $k=1,2,\ldots$ and, for each $k$, the finite offsets in increasing order. Select the first pair $(K,r)$ with $c=[u^{2K}]J_r\ne0$. This gives a terminating computation with rational numbers.

To verify (2), set $q=p^j$. In a term from $x^\ell F_aF_b$ where both odd bases are multiples $qv,qw$, the two Taylor indices are $(qv-1)/2,(qw-1)/2$. Their contribution to $q^4t_n$ has weight $(C_{ab})_\ell/(v^2w^2)$ at
$$
 n=kq+r,\qquad 2k=av+bw,\qquad r=\ell-(a+b)/2.
$$
The same count for four $A$ factors gives $2k=\sum_i d_i v_i$ and $r=\ell-\sum_i d_i/2$. For $D_h$ it gives $2k=2hv$ and $r=\ell-h$. These are exactly the coefficients in (3), with ordered summation indices also when there are repeated factors.

Take $p$ larger than the spread of the offsets. Then indices from different pairs $(k,r)$ are ordered first by $k$ and then by $r$. For all $n\le Kq+r$ every input base is at most $2n+1<pq$ once $p$ is sufficiently large, uniformly in $j$. Thus each base has valuation at most $j$. Exclude the finitely many primes in the fixed weights' denominators. After multiplication by $q^4$, terms missing a divisible base have valuation at least one, as do the terms from $R$ and $S_dF_d$. When all bases are divisible by $q$, dividing them by $q$ leaves units at $p$, and their contributions sum to the corresponding coefficient of (3). All earlier groups sum to zero over $\mathbb Q$. At the selected group exclude also the primes in the numerator or denominator of $c$. This proves (2), including the assertion about the first index.

## 2. A loop distinguishes each mixed pair from the corrections

Fix an offset in (3). We prove that an identity $J_r=0$ forces **every** coefficient of a $B_2$ pair in that row to vanish. Choose $m$ among the dilations occurring in those pairs and a primitive $m$th root of unity $\zeta$ (use $1$ for $m=1$). From a base point near zero, follow a path to a small positive loop around $\zeta$ and return by the reversed path. Avoid $0$ and all roots of $u^d=\pm1$ for the finitely many dilations in (3), including $2h$ for the diagonals. Write $\Delta$ for the continued branch minus the initial branch. The required continuations exist by the identities
$$
 B_1(v)=\tfrac12\big(\log(1+v)-\log(1-v)\big),\qquad
 u\frac{d}{du} B_s(u^d)=d B_{s-1}(u^d)\quad(s\ge2).
$$
The first follows from the odd Taylor series of the logarithm. The second follows coefficientwise and continues by integration along each path. This is the classical polylogarithm monodromy calculation applied to the odd part. [Hain, *Classical Polylogarithms*, arXiv:alg-geom/9202022v2, Proposition 2.2](https://arxiv.org/pdf/alg-geom/9202022v2#page=5)

Because $m$ is odd, $\zeta^d$ cannot equal $-1$. At $\zeta^d=1$ the factor $1-u^d$ has a simple zero. Hence $\Delta B_1(u^d)=-\pi i$ if $m\mid d$ and zero otherwise. For $b_d=B_2(u^d)$, integration on a sector at zero gives
$$
 \Delta b_d=-\pi i\,v_d^{(m)}\log u+\gamma_d,\qquad
 v_d^{(m)}=d\,\mathbf 1_{m\mid d}. \tag{4}
$$
The path-dependent $\gamma_d$ are constants. Likewise $\Delta B_4(u^{2h})$ is a polynomial of degree at most three in $\log u$ with constant coefficients, by three integrations of the constant jump of $B_1$. Each continued product of $B_1$ factors is holomorphic at zero since it is a product of germs of the form $B_1(u^d)+\text{constant}$.

Write the paired part of $J_r$ as $b^{\mathsf T}Cb$ using a symmetric constant matrix with half the off-diagonal coefficients. If $J_r=0$, subtract the original identity from its continuation. The resulting polynomial in $\log u$ has coefficients holomorphic at zero. They must vanish separately. Indeed, continuation around zero fixes these coefficients and replaces $\log u$ by $\log u+2\pi i$ each time, giving infinitely many roots at each fixed nearby point. In the coefficient of $\log u$, the only nonconstant part is
$$
 -2\pi i\, b^{\mathsf T}C v^{(m)}.
$$
It comes from $2b^{\mathsf T}C\Delta b$. The product $(\Delta b)^{\mathsf T}C\Delta b$ and the diagonal jumps have constant coefficients in $\log u$. Since $b_d(0)=0$, the displayed expression itself vanishes. In any nonzero constant combination of the germs $b_d$, the least dilation with nonzero coefficient contributes its own leading monomial $u^d$. This proves their linear independence over the constants. Thus $Cv^{(m)}=0$.

Use all the distinct dilations indexing $C$ as $m$. In increasing order the matrix with entries $d\,\mathbf 1_{m\mid d}$ (row $d$, column $m$) is lower triangular with diagonal $d$. Its columns span, so $C=0$. In (1), choose a nonzero coefficient $(C_{ab})_\ell$ and use the offset $r=\ell-(a+b)/2$. This row cannot vanish. This completes the part of the proof that ensures the search in §1 terminates even when $T(-1)=0$.

## 3. Consequence for coefficient denominators

Write $L(t)=\operatorname{lcm}(1,\ldots,\lfloor t\rfloor)$ with empty value one. Each base is at most $2n+1$ and each term has total denominator exponent at most four. Hence a fixed positive integer clearing the polynomial weights makes $L(2n+1)^4t_n$ integral for every $n$. For $n\ge1$, four copies of $L(3n)$ also suffice, and the same multiplier clears $t_0$. At $n=Kp+r$, for any three fixed positive scales $\alpha_1,\alpha_2,\alpha_3$, each $L(\alpha_i n)$ contributes at most one factor of $p$ for sufficiently large $p$, because $\alpha_i n<p^2$. Formula (2) requires four. Any fixed nonzero integer multiplier misses all but finitely many primes. Thus four lcm factors suffice and three at any fixed linear scales cannot suffice. In particular, the multiplier $L(n)L(n/2)$ in Calegari–Dimitrov–Tang, Theorem 2.8.4, fails for this family.

If the polynomial weights in (1) are replaced by rational functions and the resulting expression is a Taylor series at zero, the **failure to clear with three factors** still holds. Clear the rational functions by one nonzero $Q(x)\in\mathbb Z[x]$. A bound with three factors and a fixed scalar for the Taylor coefficients of $T$ would also hold for $QT$, since $L(\alpha_i(n-s))$ divides $L(\alpha_i n)$ for $0\le s\le n$. The polynomial result contradicts this. The exact first-index formula (2) is for polynomial weights.
