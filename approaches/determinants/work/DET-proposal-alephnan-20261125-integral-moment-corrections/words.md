# Producing large content with explicit admissible continued-fraction words

**Theorem 9.** Use the first (mediant) convention of [Theorem 7](critical.md) in rank two and its matrix $B=\left(\begin{smallmatrix}2&1\\1&3\end{smallmatrix}\right)$. For a positive integer digit $k$ put $T(k)=\left(\begin{smallmatrix}k&1\\1&0\end{smallmatrix}\right)$. A chronological word $v=(v_1,\ldots,v_s)$ has transfer $V=T(v_s)\cdots T(v_1)$, with the most recent digit on the left. Fix $w=(3,2,1,2,1)$, $W=T(1)T(2)T(1)T(2)T(3)$. For *every* nonempty even-length positive digit word $v$ define $L=\operatorname{tr}(WV)$.

Suppose that, immediately after an upper convergent of the actual $G$, its digits contain the successive concatenation
$$
                         (2)\ v\ w\ v\ w\ v\ (2).                     \tag{14}
$$
The end is also an upper convergent. The exact determinant built from these two endpoints has content divisible by $L^2+1$, and every root of its primitive part is below $G$. The two denominators $N_1,N_2$ satisfy $N_2/N_1\asymp L^3$. These facts give two sufficient conditions.

- If (14) occurs in $G$ with unbounded $L$, then $G$ has no exact algebraic degree two.
- If it occurs with $N_1\to\infty$, $L\to\infty$ and $N_1\le L^A$ for some fixed real $A>0$, then the real $G$ is transcendental over $\mathbb Q$.

Positive digits from $\{1,2\}$ already give designed words with unbounded $L$. The two sufficient hypotheses concern occurrence in the continued fraction of $G$. Their occurrence there remains unproved. Unlike the irreducible subsequences in Theorem 7, a pair from (14) need not have the same mod-two matrix class. Its conclusions here use its positive value and real root gaps without assuming irreducibility.

**Proof of the divisibility.** Set
$$
 K=\begin{pmatrix}0&1\\1&1\end{pmatrix},\quad
 J_*=\begin{pmatrix}-3&-5\\1&2\end{pmatrix},\quad
 J_0=K^{-1}J_*K=\begin{pmatrix}7&11\\-5&-8\end{pmatrix},\quad T=T(2).
$$
The change from the ordered convergent forms $(QX-P_*,SX-T_*)$ to their mediant pair is exactly $K$. Direct multiplication gives
$$
 T J_0^{-1}T=\begin{pmatrix}37&11\\27&8\end{pmatrix}=W.
$$
The chronological word (14) therefore has transfer $H=TVWVWVT$. With $Z=J_0^{-1}TVT$, one has $\det Z=-1$ (the length of $v$ is even), $\operatorname{tr}Z=\operatorname{tr}(WV)=L$, and $H=J_0Z^3$. Cayley–Hamilton gives $Z^3=(L^2+1)Z+LI$, so $H\equiv L J_0\bmod L^2+1$. The relative matrix of the two actual pairs is $KHK^{-1}\equiv L J_*$ at this modulus. Formula (9), whose integer computation precedes any mod-two irreducibility test, supplies the full factor $L^2+1$. In particular $w_{21}^2\equiv-1\bmod L^2+1$ for the lower-left entry of the relative matrix.

Every entry of $W$ is positive, so $L$ is comparable by absolute constants to the sum of all entries of the nonnegative $V$. Its top-left entry is its largest by the recurrence for a product of positive digit matrices. The same holds for $H$. Bounding products by entry sums and retaining just the product of the three top-left entries for a lower bound give $H_{11}\asymp L^3$. The next denominator is $H_{11}N_1+H_{12}S_1$ with $0<S_1\le N_1$, proving the denominator comparison. The proof of (8) applies with these positive matrices over $\mathbb R$, giving in particular $qP(G)\ll L^{-4}$. A quadratic minimal polynomial would have nonzero resultant with every $P$, since $P(G)>0$. All roots stay in a bounded real interval. Its resultant precludes this limit even if the primitive quadratic happens to be reducible.

**All-degree argument.** For algebraic $G$, consider the three independent linear forms on the coefficient vector of $P$, namely $P(G),P'(G),P''(G)/2$. Their product of absolute values equals $q^3\delta_1\delta_2(\delta_1+\delta_2)$ and hence obeys
$$
 \ll\frac{N_2/N_1}{\operatorname{content}(J)^3}\ll L^{-3} .           \tag{15}
$$
Here $\delta_1\ge\delta_2>0$, and (8) bounds each one by the reciprocal square of its own denominator, even at widely separated indices. For the primitive coefficient height, $H(P)\ll N_1N_2/\operatorname{content}(J)\ll_A L^{2A+1}$. The heights are unbounded because the polynomials have positive evaluations tending to zero and integer coefficients. Thus (15) is strictly below $H(P)^{-\varepsilon}$ for a fixed positive $\varepsilon$ and all sufficiently large chosen indices. The Subspace Theorem puts these integer coefficient vectors in finitely many proper rational linear subspaces. [Schmidt’s Subspace Theorem, stated as Theorem 2.1 by Bugeaud](https://irma.math.unistra.fr/~bugeaud/travaux/AutomFC.pdf)

No fixed real linear hyperplane can contain infinitely many of them. In fact
$$
 P(X)/q=(X-G)^2+(\delta_1+\delta_2)(X-G)+\delta_1\delta_2.
$$
If $N_1\to\infty$, the second coefficient in this translated basis tends to zero, and the third divided by the second is positive and tends to zero. For a fixed nonzero linear functional, its first nonzero value on the three displayed basis vectors dominates all later terms. Its value therefore eventually has fixed nonzero sign. This contradicts containment in finitely many proper subspaces. ∎

**Comparison with stammering continued fractions.** Adamczewski–Bugeaud studied repeated continued-fraction prefixes in 2005. Bugeaud's later Theorem 3.1 assumes an expansion that is not ultimately periodic, prefixes of the form $W_nU_nV_nU_n$ with $|W_n|,|V_n|=O(|U_n|)$, increasing $|U_n|$, and bounded $q_j^{1/j}$. When the full digit alphabet is bounded, $N_1\le L^A$ in (14) implies the required bound on prefix length by Fibonacci growth and $\log L=O(|v|)$. The digit-gap word $w$ is fixed. After observing nonperiodicity (here it follows already from the quadratic exclusion and Lagrange's theorem), the published repetition criterion implies transcendence in this overlap. The calculation above gives the explicit growing content factor and quantitative size of the same pair of positive moment forms, with a bound on the actual starting denominator. No global bound on $q_j^{1/j}$ occurs in (15). [Adamczewski–Bugeaud, *On the complexity of algebraic numbers II*, Theorems 1–2](https://arxiv.org/abs/math/0511677) · [Bugeaud, *Automatic continued fractions are transcendental or quadratic*, Theorem 3.1](https://irma.math.unistra.fr/~bugeaud/travaux/AutomFC.pdf)

**Finite check.** The replay checked the divisibility for every even-length word on $\{1,2\}$ of lengths 2, 4, 6 and 8, a total of 340. Among the 28,843 certified initial digits of $G$, the separator $w$ occurs 13 times. No complete block (14) beginning immediately after an upper convergent lies within that prefix. These counts do not resolve either infinite condition. [Exact word scan](critical_replay.py) · [Saved counts](critical-certificate.json)
