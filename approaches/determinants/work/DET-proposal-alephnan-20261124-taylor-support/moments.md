# A common denominator for every rational moment entry

Let $H\ge2$, $L_H=\operatorname{lcm}(1,\ldots,H)$, and $b_H=\lceil\log_2(2H)\rceil$. For all $0\le i,j<H$, the two rational arrays $M(i,j),Z(i,j)$ in Litsey v7 (2.4) have denominators dividing
$$
 U_H=2^{H+6b_H}L_H^2.                                                 \tag{1}
$$
Consequently $\log U_H\le H(\log 2+2)+o(H)$. The coefficient of $H$ is an upper bound. The joint denominator is important because many different rational rows will occur in a single determinant term.

Here is a proof from the rational boundary sums, reproduced independently by the predecessor's finite checker. For even $i$ put $c_i=2^{-i}\binom{i}{i/2}$ and for odd $i$ put $c_i=2^{i-1}/(i\binom{i-1}{(i-1)/2})$. For $d\ge0$, take the sums over $1\le j\le d$ of the same parity as $d$. The two boundary formulas are
$$
 M(d,0)=
 \begin{cases}c_d\sum_j2/(jc_j)^2,&d\text{ even},\\
 c_d\sum_j2/j,&d\text{ odd},\end{cases}
 \qquad M(0,d+1)=c_d\sum_j 2/(j^2c_j).
$$
Also $M(i,j)=M(i-1,j-1)-m_{i-1}/j$ for $i,j\ge1$, where $m_i=0$ for odd $i$, $m_i=2/((i+1)c_i)$ for even $i$. These formulas follow either from the published expressions or by substitution in their first-order recurrences with the two initial values. The array $Z$ is a divided difference of ordinary harmonic sums off the diagonal and a negative harmonic square sum on the diagonal. Its denominator thus divides $L_H^2$. [OpenAI's pinned mixed-moment identities in the foundations section](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex) · [PR #10, exact base reconstruction and explicit boundary sums](../DET-proposal-alephnan-20261122-prime-factors/base_matrices.py)

For any odd prime $q$ and even $h\ge0$ with $h+1\le H$, the $q$-parts of
$h\binom h{h/2}$ (when $h>0$) and $(h+1)\binom h{h/2}$ divide $L_H$.
Indeed $v_q\binom h{h/2}$ is the sum of the terms
$\lfloor h/q^a\rfloor-2\lfloor h/(2q^a)\rfloor$, each zero or one, with $q^a\le h$. For each power $q^a$ dividing $h$, the least residue of $h/2$ is zero. For each power $q^a$ dividing $h+1$, the least residue of $h/2$ is $(q^a-1)/2$. In either case the corresponding term is zero. Adding $v_q(h)$ or $v_q(h+1)$ accordingly gives a bound by $\lfloor\log_q H\rfloor$.

It follows that $c_d$ has no odd denominator for even $d$; its odd denominator divides $L_H$ for odd $d$. At even $j$, the odd denominators of $1/(jc_j)$ and $1/(j^2c_j)$ divide $L_H$ and $L_H^2$, respectively. At odd $j$, $1/(j^2c_j)=\binom{j-1}{(j-1)/2}/(j2^{j-1})$ has odd denominator dividing $L_H$. Hence each boundary summand including its outer factor has odd denominator dividing $L_H^2$. The correction $m_{i-1}/j$ has the same property by the estimate with $h+1$.

For dyadic bookkeeping, $v_2\binom h{h/2}\le b_H$ by the same floor formula, and $v_2(j)\le b_H$ for all the indices. For even $d$, $c_d$ costs at most $d$ denominator bits, while the even inner factors in either boundary sum cost at most $4b_H$ bits since $1/c_j=2^j/\binom j{j/2}$. For odd $d$, $c_d$ costs at most $b_H$ bits, the odd inner minus terms cost at most $b_H$, and the odd inner plus terms cost at most $j+b_H$. The moment correction costs at most $3b_H$. This proves (1). The asymptotic uses $\log L_H=H+o(H)$.

The same formulas give $|M(i,j)|+|Z(i,j)|=O(H^3)$ uniformly. Indeed averaging the $i+1$ binomial coefficients in the $i$th row gives $1/(i+1)\le c_i\le1$ for even $i$, and the reciprocal formula then gives $1/i\le c_i\le1$ for odd $i$. The inner summands, the outer factors and the at most $H$ diagonal corrections are polynomially bounded with the stated estimate. This deliberately coarse Archimedean estimate suffices for every occurrence below.
