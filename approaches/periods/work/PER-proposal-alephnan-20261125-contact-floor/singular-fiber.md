# A singular root exponentially close to the real Catalan value

Use the true $f$, $G=f(1)$ and centered integer form $P$ of [the mixed multiplicity theorem](algebraic-multiplicity.md), but assume nothing about the algebraic nature of $G$. Put $m=\max(1,\deg_X P)$, $H=H(P)\ge1$, $L=1+\log(m+1)$, $b=1+\log H$. Let $n\ge\deg_y P$, $M\le\operatorname{ord}_{u=0}P(u-1,f(u))$, $M=o(n)$ and $R=M^2/n\to\infty$. Suppose throughout that the integer endpoint $W(X)=P(0,X)$ is nonzero. Its primitive part and any gcd below are normalized to positive leading coefficient.

**Theorem.** Let $D\in\mathbb Z[X]$ be the primitive gcd of $W$, $W'$ and $P_y(0,X)$. Along every sequence as above,
$$
 \log |D(G)|\le -R/3 + C m^2 L(b+L)                                      \tag{1}
$$
eventually, with an absolute $C$ and $\log 0=-\infty$. If $m^2L(b+L)=o(R)$, the stronger bound is $|D(G)|\le\exp[-(1/2-o(1))R]$. In that case $D$ has a root $\alpha$ with
$$
 |G-\alpha|\le \exp[-(1/2-o(1))R/\deg D].                                \tag{2}
$$
It is real and is the unique distinct root of $W$ within $e^{-R/(5m)}$ of $G$. At $(0,\alpha)$ the displayed equation satisfies $P=P_y=P_X=0$. This is singularity for the given hypersurface equation with its multiplicities; a repeated factor may have a smooth reduced curve. In particular a squarefree endpoint, or any form without such simultaneous vanishing anywhere on the endpoint fiber, requires $R\ll m^2 L(b+L)$. No assumption that $W(G)$ is nonzero enters this statement.

## The center jets and an integer polynomial in the tangent

Let $E(y)=P(y,f(1+y))$. For all $j\ge0$ the estimates in [the neighborhood argument](algebraic-multiplicity.md) also give
$$
 |[y^j]E(y)|\le H\exp[-R/3+C_0(m+j+1)],                                  \tag{3}
$$
eventually with absolute $C_0$. Indeed take $c=1/16$ in the normalized boundary estimate of [PR 59, (3)–(4)](https://github.com/alephnan/CatalanTranscendence/blob/18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29/approaches/periods/work/PER-proposal-alephnan-20261125-short-lifts/transfer.md). On $|y|\le1/32$, $w=(y+c)/(1-c)$ satisfies $|w|\le1/10$. Thus $T_0=(1+w)/(1-w)$ has $|T_0-1|\le2/9$, $\Re(1/T_0)\ge9/11$. With $\rho=M/n$, the uniform holomorphic expansions in that neighborhood give combined exponent $-(R/2)\Re(1/T_0)+O(R\rho^2+\rho^2)\le-R/3$ for all sufficiently small $\rho$. Cauchy's inequality costs $32^j$. The factors $(m+1)(4/3)^m$ and the absolute normalization constants fit (3). For $j=0,1$ and $m+b=o(R)$, the shrinking-disk estimate (3) of the mixed multiplicity theorem gives the stronger exponent $-(1/2-o(1))R$ for the actual jets.

The exact tangent is $f'(1)=\pi/4-G$. Define
$$
 V(X,T)=4P_y(0,X)+(T-4X)W'(X).
$$
Then $W(G)=E(0)$ and $V(G,\pi)=4E'(0)$. Over $\mathbb Q(T)[X]$ the gcd of $W,V$ equals $D$ up to a scalar. In fact each irreducible factor $A^e\Vert W$ remains irreducible after adjoining the indeterminate $T$ (by Gauss's lemma, or because $\mathbb Q[T,X]/(A)$ is a domain). Divisibility $A^h\mid V$ for $h\le e$ is equivalent to $A^h\mid W'$ and $A^h\mid P_y(0,X)$ by comparing the coefficients of $T$. This includes the exact multiplicity of each factor.

For a nonconstant $W$ the derivative $W'$ is nonzero, so $V\ne0$. Write $w=\deg W$, $v=\deg_X V$ and $s=\deg D$. In the space of polynomials in $X$ of degree $<w+v$ over $\mathbb Q(T)$, take the coefficient rows of $X^iW$ for $0\le i<v$ and $X^jV$ for $0\le j<w$. Their span is precisely the space of multiples of $D$ there. Indeed their relation $UW+BV=0$, with $\deg U<v$, $\deg B<w$, forces $U=(V/D)C$, $B=-(W/D)C$, $\deg C<s$. Thus the rank is $r=w+v-s$, the dimension of that space. The proof permits $v=0$. The projection to degrees $s,\ldots,w+v-1$ is an isomorphism there by division by the leading monomial of $D$.

Select $r$ independent rows. Their projections form an invertible square matrix. Expanding its determinant $\gamma(T)$ along the degree-$s$ column gives a linear combination of the original rows, with signed cofactors, having coefficient $\gamma$ at degree $s$ and zero above $s$. The polynomial obtained is $B_0(T)D(X)$ with $B_0=\gamma/\operatorname{lc}D\ne0$. The coefficients of the combination are integral polynomials in $T$. Since the coefficients of $D$ generate the unit ideal of $\mathbb Z$, Bézout's identity shows $B_0\in\mathbb Z[T]$. Its degree is at most $m$: only the $V$-rows involve $T$, each linearly, and there are at most $w$ of them.

Every matrix entry has coefficient length $O((m+1)H)$ in $T$. A determinant or cofactor of size at most $2m$ consequently has coefficient length at most $\exp(C_1m(b+L))$ by its permutation expansion. This bounds $H(B_0)$ since $|\operatorname{lc}D|\ge1$. The same estimate, with an absolute change in $C_1$, bounds all the cofactors at $T=\pi$ since $|\pi|<4$. At $X=G$, every selected row gives either $G^i W(G)$ or $G^jV(G,\pi)$, with $0<G<1$. By (3),
$$
 |B_0(\pi)D(G)|\le\exp[-R/3+C_2m(b+L)].                                 \tag{4}
$$

For a nonzero integer polynomial $B$ of degree at most $h\ge2$ and coefficient bound $K\ge\max(16,H(B))$, Waldschmidt's Corollary 3.2 gives
$$
 \log |B(\pi)|>-2^{40} h(\log K+h\log h)(1+\log h).
$$
Apply it with $h=\max(2,m)$ to $B_0$. This gives (1), and using the sharper two center jets in (4) gives the corresponding sharper conclusion. If $W$ is constant its nonzero integer value and (3) already force $R/3\le b+C_0(m+1)$, so increasing $C$ covers that case too. The theorem is checked with its polynomial degree convention in [Waldschmidt, *Transcendence measures for exponentials and logarithms*, 1978, pp. 445 and 452, Corollary 3.2](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/JAustralMS25-1978-445-465.pdf).

## Identifying the real root

When the cost is $o(R)$, $D$ cannot be constant. Its leading coefficient has absolute value at least one. The product formula for its roots gives (2) by taking its closest root, including if $D(G)=0$.

For uniqueness let $U$ be the primitive squarefree part of $W$, $r=\deg U$. The Mahler measures satisfy $\mathcal M(U)\le\mathcal M(W)\le\sqrt{m+1}H$. Indeed each complementary integral factor has Mahler measure at least one; the upper bound follows from Jensen's formula for the polynomial on the unit circle, concavity of the logarithm and Parseval. If two distinct roots $z_1,z_2$ of $U$ lie in the specified small disk, their moduli are less than one eventually because $G<15/16$. In the Vandermonde determinant subtract the corresponding two rows. The new row has entries bounded by $k|z_1-z_2|$ in column $k$; the other rows have Euclidean norm at most $\sqrt r\max(1,|z_i|)^{r-1}$. Hadamard's inequality and the nonzero integer discriminant then give
$$
 1\le |\operatorname{disc}U|^{1/2}\le r^{r/2+1}\mathcal M(U)^{r-1}|z_1-z_2|.
$$
The right side tends to zero when $|z_1-z_2|\le2e^{-R/(5m)}$ and the cost is $o(R)$. Thus the root from (2), which is eventually in that disk, is unique even among all distinct roots of $W$. Complex conjugation preserves the disk and the polynomial, so this root is real.
