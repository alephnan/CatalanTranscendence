# The highest coefficient of the prime-index Catalan determinant

Let $G=\beta(2)=L(2,\chi_{-4})$, where $\chi_{-4}$ is the odd character of conductor four. Use Litsey v7's design $(n,b,q,g,h)=(58,9,3,5,3)N$, $L=n+b+q$, $C=L+g$, $H=C+h$, and $d=n-g$. Write $\Delta_N(X)=\det(A_N^0+XL_N)\in\mathbb Q[X]$. The two uses of $L$ are distinguished by the matrix subscript. At a prime $N=p$ use the integer polynomial $Q_p=d!D_p\Delta_p$ of (3.5), its positive integer content $C_p$, and the positive-leading primitive representative $P_p=\pm Q_p/C_p$. Throughout $v_p(p)=1$ and $v_p(0)=+\infty$. [Litsey v7, §§2–3 and 8](https://hexagonmath.org/pdf/2610.00187v7)

**Theorem.** For every sufficiently large prime $p$,

$$
\deg\Delta_p=53p,\qquad v_p([X^{53p}]\Delta_p)=-10p.
$$

An explicit sufficient condition for these two assertions is $p>78$ and $p$ prime to the three reduced numerators in §3. Under the additional constant-term hypothesis of Litsey's Proposition 3.6, each root of $\Delta_p$ in $\overline{\mathbb Q}_p$ has valuation exactly $-2$. That hypothesis holds at every sufficiently large prime. The degree and local valuations use only the rational moment data.

## 1. The signed mixed minor

Put $A=A_N^0+G L_N$. For any $j$, the coefficient of $Y^j$ in $Q_p(G+Y)$ at $N=p$ is

$$
d!D_p\sum_{\substack{|S|=|I|=j}}
 (-1)^{\sum I+\sum S}\det (L_p)_{I,S}\det A_{I^c,S^c}.
$$

Here $I,S\subseteq\{0,\ldots,n-1\}$ index rows and columns. Multilinearity selects the columns $S$ and Laplace expansion selects $I$. The clearing scalar multiplies the entire sum once. The coefficient at order $d$ is unchanged by translation because the paired-row bound is $\deg\Delta_N\le d$.

There is a simpler matrix for this last coefficient. Put $M=h+q$, $s=2g+M$, and

$$
 f_N(z)=\frac{(1-z)^M}{\sqrt{1-z^2}}\in\mathbb Z[1/2][[z]],
 \qquad S_{i,k}=[z^{s+i-k}]f_N(z)
 \quad(0\le i<d,\ 0\le k<n).
$$

The square root has constant term one. Negative coefficient indices give zero. With $H_a^{(1)}=\sum_{j=1}^a1/j$ and $Z(a,b')=(H_a^{(1)}-H_{b'}^{(1)})/(a-b')$ for $a>b'$, put

$$
 E_{i,k}=\sum_{a=0}^{h}\sum_{v=0}^{q}(-1)^{a+v}
 \binom ha\binom qv Z(L+i+a,b+k+v)
 \qquad(0\le i<g,\ 0\le k<n).
$$

Every first argument is at least $L$ and every second argument is at most $L-1$. Stack the two blocks vertically as $K_N=\binom{S}{E}$ and

$$
 u_N=(-1)^{gd+\binom d2+hd}\,3^g\,2^{2d+\binom{d-1}{2}+\binom g2}.
$$

Then, at every positive integer $N$,

$$
 [X^d]\Delta_N(X)=u_N\det K_N. \tag{1}
$$

To verify (1), order the rows as $g,\ldots,n-1$, followed by $g-1,\ldots,0$. Subtract row $g+j$ from row $g-j$ for $1\le j\le g$. The paired slope and rational first-moment contributions cancel because $T_{-j}=T_j$. Their companion terms leave $+3$ times the row from $U_{j-1}$ since $U_{-j-1}=-U_{j-1}$. At order $d$, every one of the first $d$ rows supplies its slope. Thus the rational first-moment array disappears from the calculation.

The upper row polynomials span $(1-t)^h t^{C-d+i}$ for $0\le i<d$ and the companion polynomials span $(1-t)^h t^{L+i}$ for $0\le i<g$. Reversing each monomial basis makes its Chebyshev change triangular. Their diagonal products are $2^{\binom{d-1}{2}}$ and $2^{\binom g2}$, respectively. In a monomial upper row, (2.3) takes the coefficient at $C-d+i-b-k$ of $(1-z^{-1})^h(1-z)^q(1-z^2)^{-1/2}$, multiplied by 4. This is $4(-1)^h S_{i,k}$. The lower rows are the $E_{i,k}$ above by (2.4). The first reordering contributes $(-1)^{gd+\binom g2}$. The two reversals together contribute $(-1)^{\binom d2+\binom g2}$. These factors give exactly $u_N$, a unit at every prime greater than three. [Litsey v7, (2.1)–(2.4), Lemma 2.1 and §4.1](https://hexagonmath.org/pdf/2610.00187v7)

## 2. Full slope rank at every integer index

In fact every $d+1$ consecutive columns of $S$ have row rank $d$ over $\mathbb Q$. This also proves $\operatorname{rank}_{\mathbb Q}L_N=d$ at composite indices. The lower rational rows in (1) require a separate nonsingularity argument.

Suppose a linear combination with coefficients $w_i$ vanishes in columns $k_0,\ldots,k_0+d$ and put $T(z)=\sum_{i=0}^{d-1}w_i z^{d-1-i}$. The entry in column $k$ is $[z^{s+d-1-k}]f_NT$. Consequently $f_NT=B+O(z^{J+d+1})$ with $\deg B<J$, where $J=s-1-k_0\ge 11N$. Since

$$
 (1-z^2)f_N'=\big(-M+(1-M)z\big)f_N,
$$

the polynomial

$$
 (1-z^2)(B'T-BT')+\big(M+(M-1)z\big)BT
$$

vanishes to order at least $J+d$. Its degree is at most $J+d-1$, so it vanishes identically. If $B=0$, the order of $f_NT$ forces $T=0$. Otherwise a nonzero $T$ would make $B/(Tf_N)$ a nonzero constant in $\mathbb Q((z))$ by differentiation. This is impossible because $f_N^2$ has an odd-order pole at $z=-1$, whereas a rational square has even order there. This proves the rank claim.

## 3. Reduction to three fixed determinants

Use subscript zero for the parameters at $N=1$. Thus $n_0=58$, $g_0=5$, $d_0=53$, $s_0=16$. Define $S_0,S_1$ to have entries $[z^{s_0+i-k}]f_1(z)$ and $[z^{s_0+i-k-1}]f_1(z)$, respectively. Here the subscripts on $S_0,S_1$ denote the two offsets. Let $E_0$ be the five paired rows at $N=1$ and write

$$
 M_0=\binom{S_0}{E_0},\qquad B_1=\binom{S_1}{0},\qquad M_\pm=M_0\pm B_1.
$$

**Reduction formula.** For a prime $p>78$, multiply the $g$ lower rows of $K_p$ by $p^2$. Order columns by residue $v$ then coarse index $k$, so that the original index is $pk+v$. For each row residue $u$, list the $d_0$ slope rows and then the $g_0$ lower rows, taking index $pi+u$ within each original block. Call this reordered, integral-at-$p$ matrix $\widehat K_p$. Over $\mathbb F_p$ it is equivalent by invertible row and column operations to one copy of $M_0$ and $(p-1)/2$ copies of **each** of $M_+,M_-$. In the stated ordering its determinant is

$$
 \det\widehat K_p\equiv \det M_0\,(\det M_+\det M_-)^{(p-1)/2}\pmod p. \tag{2}
$$

Its nullity is the corresponding sum of the three nullities with those multiplicities.

For the upper rows put $D(z)=(1-z^2)^{(p-1)/2}=\sum_{r=0}^{p-1}d_r z^r$ over $\mathbb F_p$. Frobenius and the constant-term choice of the square root give $f_p(z)=D(z)f_1(z^p)$ in this field. In residue block $(u,v)$ the entry therefore comes from $d_{u-v}S_0$ when $u\ge v$ and from $d_{p+u-v}S_1$ when $u<v$. The latter offset occurs because subtracting $v$ borrows one unit from the coarse index.

For the lower rows all harmonic indices and positive differences are less than $p^2$. Hence $p^2Z(a,b')$ is integral at $p$. If $a,b'$ have distinct residues it vanishes modulo $p$. If $a=pA+u,\ b'=pB+u$ with $a>b'$, it reduces to $Z(A,B)$ since $pH_{pA+u}^{(1)}\equiv H_A^{(1)}\pmod p$ and $0<A-B<p$. Reducing the two finite-difference filters modulo $p$ leaves only shifts divisible by $p$, by $(1-z)^{tp}\equiv(1-z^p)^t$. This gives the lower block $\delta_{uv}E_0$.

Let $D_0$ be the lower triangular matrix with entries $d_{u-v}$ for $u\ge v$, and $D_1$ the strictly upper matrix with entries $d_{p+u-v}$ for $u<v$. The diagonal of $D_0$ is one. Applying $D_0^{-1}$ in the residue coordinate of the slope rows preserves the determinant and gives

$$
 I_p\otimes M_0+T\otimes B_1,\qquad T=D_0^{-1}D_1.
$$

In the basis $1,z,\ldots,z^{p-1}$, $D_0+wD_1$ represents multiplication by $D(z)$ modulo $z^p-w$. Over an algebraic closure of $\mathbb F_p(w)$, write $\alpha^p=w$. The quotient is the truncated ring at $z=\alpha$, so multiplication has $D(\alpha)$ on all $p$ diagonal entries in the basis $(z-\alpha)^j$. Its determinant is $D(\alpha)^p=D(w)$. Thus $\det(I+wT)=(1-w^2)^{(p-1)/2}$, and the characteristic polynomial of $T$ is $t(t^2-1)^{(p-1)/2}$.

At $w=1$ or $-1$, $z^p-w=(z-w)^p$. Multiplication by $D(z)$ then has kernel dimension $(p-1)/2$ because $D$ vanishes to that order at $w$. Hence both eigenspaces of $T$ at $\pm1$ have their full algebraic multiplicity, and zero is a simple eigenvalue. Diagonalizing $T$ gives (2) and the nullity formula.

The three base determinants in order $0,+,-$ reduce to **628, 885, 894** modulo 1009. All denominators are units there. In particular all three rational determinants are nonzero. For $p>78$ outside the prime factors of their reduced numerators, (2) is a unit. Row permutations change only sign, so (1) gives $v_p([X^d]\Delta_p)=-2g$ and degree $d$. This proves the theorem's first two assertions. [Exact rational determinants and modular checks](certificate.json) · [Block construction](blocks.py)

The exception set is real. Among primes $79\le p\le5000$, only $1097$ divides a base numerator. Its three base nullities are $0,0,1$, so $\widehat K_{1097}$ has nullity 548 modulo 1097. A square integral-at-$p$ matrix of residue nullity $k$ has determinant divisible by $p^k$ in $\mathbb Z_{(p)}$, by elimination with unit pivots and factoring $p$ from each remaining row. At this index the valuation in (1) is therefore at least $-2g+548$. The degree at this exceptional prime is unresolved by (2).

## 4. Exact root valuations and content at the index prime

Litsey's Proposition 3.6 gives $p$-integrality of $p^2A_p^0$ and $L_p$ and a unit $\det(p^2A_p^0)$ at all sufficiently large primes. The earlier project package checked the three rational constant-term blocks and gave conditions for that reduction; they differ from the three blocks in §3. Assume both sets of unit conditions for the rest of this section. [Litsey v7, Proposition 3.6](https://hexagonmath.org/pdf/2610.00187v7) · [Earlier nonvanishing proof, §§1–2](../DET-proposal-alephnan-20261122-prime-factors/proof.md)

The polynomial

$$
 F_p(Y)=p^{2n}\Delta_p(Y/p^2)=\det(p^2A_p^0+Y L_p)
$$

is integral at $p$, with unit constant. Its degree-$d$ coefficient also has valuation zero by (1)–(2), since $2n-2d-2g=0$. At negative valuation the leading term strictly dominates, and at positive valuation the constant term does. Every root of $F_p$ is therefore a unit. Thus every root of $\Delta_p$ has valuation exactly $-2$, counted with multiplicity. The constant term has the lowest coefficient valuation $-2n$ in $\Delta_p$, while the coefficient of $X^j$ has valuation at least $2j-2n$. It follows that $P_p(0)$ is a unit and $v_p(\operatorname{lc}P_p)=2d=106p$. By Gauss's lemma every primitive factor also has unit constant term. The product of its roots gives $v_p(\operatorname{lc}F)=2\deg F$ for each primitive factor $F$.

For the specific $D_p$ constructed in the proof of Proposition 3.4, its exponent at the index prime is at most $2n$ by the defining minimum there. Its exponent is at least $2n$ because $D_p\Delta_p(0)$ is integral and $v_p(\Delta_p(0))=-2n$. Hence

$$
 v_p(C_p)=v_p(d!D_p)-2n=v_p((53p)!)=53\qquad(p>78).
$$

This last formula uses both unit conditions and the indicated denominator choice. Replacing the clearing scalar by an integer multiple changes the content accordingly. [Litsey v7, proof of Proposition 3.4 and (3.5)](https://hexagonmath.org/pdf/2610.00187v7)

## 5. The conjugate estimate now has a necessary content bound

Let $b_{p,j}=[Y^j]Q_p(G+Y)$. By Lemma 3.5 each prime $\ell$ in $(p,2p]$ contributes $\ell^{2d}$ to the nonzero integer $b_{p,d}=\operatorname{lc}Q_p$. The prime number theorem gives $\sum_{p<\ell\le2p}\log\ell=p+o(p)$. Thus for every fixed $R>0$,

$$
 \log(|b_{p,d}|R^d)\ \ge\ (106+o(1))p^2. \tag{3}
$$

In particular (3) holds for the single top term of the high-order absolute sum in the roadmap. Under the hypothesis of exact degree two with trace $r$, the actual distance $|r-2G|$ is fixed and positive. Its $d$th power changes the logarithm by only $O_r(p)$.

With $\eta=54.68745$, the published interval estimate gives $|Q_p(G)|\le e^{-\eta p^2}$ eventually. The resultant of the primitive $P_p$ with a hypothetical quadratic minimal polynomial of leading coefficient $a$ has absolute value $a^d|Q_p(G)Q_p(r-G)|/C_p^2$. The previous nonvanishing result makes this a positive integer eventually. If a coefficientwise argument bounds the high-order sum divided by $C_p^2$ by $e^{(\eta-\epsilon)p^2}$ along a subsequence, with fixed $\epsilon>0$, (3) forces on that same subsequence

$$
 \frac{\log C_p}{p^2}\ \ge\ \frac{106-\eta+\epsilon}{2}+o(1)
 =25.656275+\epsilon/2+o(1). \tag{4}
$$

Only $53\log p$ of $\log C_p$ comes from the index prime under §4. This identifies the scale of content that must come from other primes for the proposed absolute bound. Signed cancellation between Taylor terms, or a stronger bound for the value at $G$, can change the argument. Equation (4) is a necessary condition on that method. It gives no lower bound on the signed value at the conjugate and leaves exact degree two open. [Litsey v7, Lemma 3.5, (3.4) and §8(d)](https://hexagonmath.org/pdf/2610.00187v7) · [Roadmap target](../../../../docs/research-paths/conjugate.md)

## 6. How many rational traces can pass at one prime?

For every sufficiently large prime $p$, **at most $53p$ distinct reduced rationals $r$ of positive denominator at most $e^{0.48p}$** satisfy

$$
 |Q_p(r-G)|\le e^{54.68745p^2}. \tag{5}
$$

This signed-value assertion uses the raw integer polynomial of (3.5). It holds over the whole real line, without a numerator bound.

Indeed, factor $Q_p(X)=b_{p,d}\prod_{i=1}^{d}(X-\beta_i)$ over $\mathbb C$. By (3) at $R=1$, a trace satisfying (5) lies within distance

$$
 \left(e^{\eta p^2}/|b_{p,d}|\right)^{1/d}
 \le \exp\!\left(-\left(\frac{106-\eta}{53}+o(1)\right)p\right)
$$

of at least one $G+\beta_i$. Take real parts of the centers. There are at most $53p$ resulting intervals. Since $(106-\eta)/53>0.96$, their diameters are strictly less than $e^{-0.96p}$ eventually. Two different reduced rationals with denominators at most $e^{0.48p}$ differ by at least $e^{-0.96p}$ by cross multiplication. Each interval thus contains at most one such trace.

The same covers give a metric statement. The set of real traces passing (5) at infinitely many primes has Hausdorff dimension zero. For any $t>0$ the sum of the $t$th powers of the diameters after prime $P$ is bounded by $\sum_{k\ge P}53k e^{-0.96tk}$, which tends to zero. The specific real trace $2G$ passes (5) eventually by the source estimate at $G$.

For the **content-normalized** test $|Q_p(r-G)|/C_p^2\le e^{\eta p^2}$, restrict to any subsequence on which $\log C_p\le(\gamma+o(1))p^2$ with $2\gamma+\eta<106$. The same argument allows denominators at most $e^{\delta p}$ for every $0<2\delta<(106-\eta-2\gamma)/53$. Equation (5) itself needs no content assumption. All these counting bounds allow the successful rationals to change with $p$. A zero-dimensional set can contain every rational trace. The status of a fixed hypothetical trace remains open.
