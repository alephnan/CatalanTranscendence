# Removing every odd moment denominator with a bounded positive correction

Write $d\mu(t)=-\log(t)\,dt/(4\sqrt t)$, $d\nu=d\mu/(1+t)$ on $(0,1)$. Direct integration gives $\int t^j d\mu=(2j+1)^{-2}$, and the alternating expansion of $1/(1+t)$ gives $\nu((0,1))=G=L(2,\chi_{-4})$. For $h\in\mathbb Z[t]$ define the rational affine form
$$
 L_X(h)=h(-1)X+\int \frac{h(t)-h(-1)}{1+t}\,d\mu(t).
$$
In particular $L_G(h)=\int h\,d\nu$.

**Theorem 1.** Every $h\in\mathbb Z[t]$ of positive degree $m$ has an integer replacement $\widehat h$ of degree at most $m$ such that

1. $\widehat h(-1)=h(-1)$ and $\widehat h\equiv h\pmod2$ coefficientwise.
2. Writing $(\widehat h(t)-h(-1))/(1+t)=\sum_j d_jt^j$, one has $(2j+1)^2\mid d_j$ for every $j$. Thus $L_X(\widehat h)\in\mathbb Z[X]$.
3. $0\le\widehat h(t)-h(t)\le C$ on $[0,1]$, where $C=8\sum_{j\ge0}(2j+1)^22^{-j}=272$ is an absolute admissible constant. If only the layers $j\ge K$ are corrected, their total increase is $O((K+1)^22^{-K})$ in supremum norm.

For degree zero use $\widehat h=h$. If $h\equiv1\bmod2$, its final constant $L_0(\widehat h)$ is even.

**Proof.** Start at $D=(h(t)-h(-1))/(1+t)\in\mathbb Z[t]$. In descending order $j=m-1,\dots,0$, put
$$
 B_j=t^{\lceil j/2\rceil}(1-t)^{\lfloor j/2\rfloor}.
$$
It has degree $j$, leading sign $(-1)^{\lfloor j/2\rfloor}$, and is nonnegative of norm at most $2^{1-j}$. This bound follows from $t(1-t)\le1/4$ and $t\le1$. For the current $t^j$ coefficient $v$, take the unique even integer $0\le e_j<2(2j+1)^2$ satisfying $v+(-1)^{\lfloor j/2\rfloor}e_j\equiv0\bmod(2j+1)^2$. The modulus is odd. Replace $D$ by $D+e_j B_j$. This preserves every higher coefficient. The corresponding change in $h$ is $(1+t)e_jB_j$, which vanishes at $-1$, is coefficientwise even and is nonnegative on the real interval. Summing the bounds gives the assertions (the stated generous constant follows from $\sum2^{-j}=2,\sum j2^{-j}=2,\sum j^22^{-j}=6$). An initially coefficientwise-even $D$ stays even. Its final quotients by odd squares are then even. ∎

The exponential layer cost is sharp among monic integer corrections at the supremum-norm scale. For any integer polynomial $B$ of degree $j$ with leading coefficient $\pm1$, the integer $2^jB(1/2)$ is odd. Thus $\|B\|_{[0,1]}\ge2^{-j}$, with equality for our even layers. This observation concerns a fixed leading unit in a single layer. The monic integer Chebyshev problem is an established subject. [Borwein–Pinner–Pritsker, *Monic integer Chebyshev problem*](https://arxiv.org/abs/1307.5362)

**Corollary 2 (fixed Chebyshev exterior values).** Fix a positive definite integer symmetric $r\times r$ matrix $B$ with irreducible characteristic polynomial over $\mathbb F_2$. For positive $n_1\le\cdots\le n_r$, take $h_i=T_{n_i}(2t-1)^2$, $A_i=h_i(-1)>0$ and apply Theorem 1 separately. Let
$$
 J(X)=\det(\operatorname{diag}(L_X(\widehat h_i))+B),\qquad P=J/c,
 \qquad c=\gcd\{|[X^j]J|:0\le j\le r\},\qquad q=\operatorname{lc}P.
$$
Then $P$ is primitive, irreducible, of exact degree $r$, with only real simple roots below $G$. If $\delta_1\ge\cdots\ge\delta_r$ are their distances, then
$$
 \delta_i\asymp_B A_i^{-1},\qquad q=\prod_i A_i/c,\qquad
 0<P(G)\asymp_B 1/c\ll_B1.                                           \tag{1}
$$
The symbol $\asymp_B$ bounds both positive ratios by constants depending only on the fixed matrix. Every row is integral at all primes, including those arising from the largest odd moments. Its exterior value is exactly the unmodified Chebyshev value. In particular $-\log\delta_i=2\log(3+\sqrt8)n_i+O_B(1)$.

Indeed $T_n(2t-1)\equiv1\bmod2$ by polynomial substitution and $T_n(1)=1$. Modulo 2 the determinant reduces to the stated irreducible characteristic polynomial, with odd leading coefficient. Its primitive content is odd. A rational factorization would give an integer factorization by Gauss's lemma and survive at this prime. At $X=G$ the real matrix in $J$ lies between $\lambda_{\min}(B)I$ and $(\lambda_{\max}(B)+(1+C)G)I$, in the order of real symmetric matrices. Conjugating by $\operatorname{diag}(A_i^{-1/2})$, the eigenvalue min–max principle gives exactly the claimed distance bounds. The determinant at $G$ is between corresponding positive constants, proving (1). Finally $|T_n(-3)|=((3+\sqrt8)^n+(3+\sqrt8)^{-n})/2$.

**Lemma 3 (every odd slope with bounded degree and norm).** There is a fixed $C_0$ such that for each positive odd $A=1+2M$ one can explicitly construct a nonnegative $h_A\in\mathbb Z[t]$ of degree $O(\log(A+2))$ satisfying $h_A(-1)=A$, $h_A\equiv1\bmod2$, $\|h_A\|_{[0,1]}\le C_0$ and $L_0(h_A)\in2\mathbb Z$. Write $M=\sum_k d_k4^k$ in base four and apply Theorem 1 to
$$
 1+2\sum_k d_k[t(1-t)]^{2k}.
$$
This seed assumes value $1+2M$ at $-1$, is at least one throughout the interval, and has supremum at most $1+6\sum_{k\ge0}16^{-k}<8$. One may use $C_0=560$. In particular any even integer $b$ with $C_0\le AG+b\le C_1$, for fixed $C_1\ge C_0$, can be realized by such a positive bounded input with the same exterior value and degree $O(\log(A+2))$. Add $(1+t)(b-L_0(h_A))$, a nonnegative even multiple of $1+t$, using $L_G(h_A)\le C_0G<C_0$. The norm of the added term is at most $2C_1$.

**Lemma 4 (exact unrestricted positive image).** For integer $A$, rational $b$ of odd denominator in reduced form, and $AG+b>0$, there exists nonnegative $h\in\mathbb Z[t]$ with $L_X(h)=AX+b$. Conversely every nonzero integer polynomial nonnegative on $[0,1]$ gives these conditions. The zero polynomial gives the zero form.

For $A\ne0$ start with $h_0=|A|t^k$ where $(-1)^kA>0$. Since $L_G(h_0)\le |A|/(2k+1)^2$, choose a sufficiently large such $k$ that $d=b-L_0(h_0)>0$. For $A=0$, take $h_0=0$ and $d=b$. The rational $d$ has odd denominator. Select any odd $2j+1$ divisible by this denominator. Then $h=h_0+(1+t)d(2j+1)^2t^j$ has integer coefficients, is nonnegative and yields the claimed affine form exactly. Conversely the coefficient formulas give the integrality and denominator restrictions, and integration against the strictly positive interior density gives the strict sign. This realization can require much greater degree than Lemma 3 when $AG+b$ is very small.

**The matrix version and the cost of a small positive value.** Suppose $A,B$ are integral symmetric matrices and $GA+B$ is positive definite. There is one symmetric integer polynomial matrix $H(t)$ positive semidefinite at every $t\in[0,1]$ for which $L_X(H)=AX+B$ entrywise. Choose an integer $k_0$ such that $A+k_0I$ and $k_0I$ are positive semidefinite. The matrix
$$
 H_0(t)=t^{2k}(A+k_0I)+t^{2k+1}k_0I
$$
is positive semidefinite, evaluates to $A$ at $-1$, and has $\|L_G(H_0)\|\to0$ by the moment bounds. Therefore for large $k$, $R=B-L_0(H_0)=GA+B-L_G(H_0)$ is positive definite, rational, with odd entry denominators. Choosing one odd $d=2j+1$ divisible by all those denominators gives the required matrix $H=H_0+(1+t)t^j d^2R$.

In particular, let $P\in\mathbb Z[X]$ be primitive irreducible with positive leading coefficient and all its roots real and strictly below $G$. It is the primitive part of the determinant of a single such positive matrix moment pencil with positive definite exterior matrix. Indeed use $K=\mathbb Q(\xi)$ for any root, its power basis $(e_i)$, and the rational matrices $A_{ij}=\operatorname{Tr}_{K/\mathbb Q}(e_i e_j)$, $B_{ij}=-\operatorname{Tr}_{K/\mathbb Q}(\xi e_i e_j)$. Summing over the real embeddings expresses $A$ and $GA+B$ as positive definite Gram matrices. The invertible matrix of basis embeddings shows $\det(AX+B)=\det(A)\prod_\sigma(X-\sigma\xi)$. Multiplying both matrices by a common positive denominator and applying the preceding construction proves the claim. Arbitrary degrees and coefficient sizes are allowed in this representation.

There is a degree cost even when just a scalar value is prescribed. If $h\in\mathbb Z[t]$ has degree $m\ge1$, is nonnegative on $[0,1]$, and $h(-1)$ is odd, then
$$
 L_G(h)\ge\frac{\|h\|_{[0,1]}}{512m^4}\ge\frac1{512m^4}.              \tag{1a}
$$
In fact $h(1)$ is positive and odd. Markov's inequality on $[0,1]$ gives $\|h'\|\le2m^2\|h\|$. Within distance $1/(4m^2)$ on one side of a maximum there is an interval of this full length with $h\ge\|h\|/2$. The measure satisfies $d\nu\ge(1-t)dt/8$. The integral of $1-t$ over any interval of length $s$ in $[0,1]$ is at least $s^2/2$, proving (1a). [L. A. Harris, *Markov’s inequality for polynomials on normed linear spaces*, Theorem 1, first derivative](https://www.ms.uky.edu/~larry/paper.dir/markov.pdf)
