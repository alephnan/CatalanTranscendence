## A degree-460 coefficient bound

Let $G$ denote Catalan’s constant and $L=2^{30}-1=1{,}073{,}741{,}823$. Every integer polynomial $P$ of degree at most $460$, with $P(0)\ne0$ and $\sum_e|a_e|\le L$, satisfies $|P(G)|\ge2^{-32768}$. For every nonzero polynomial in the same degree and length ranges, $|P(G)|\ge2^{-32827}$. The latter bound covers the coefficient box $\max_e|a_e|\le2{,}329{,}157$, because such a polynomial has at most $461$ coefficients. The thirty integer witnesses are in [dyadic460.json](dyadic460.json). Run `python -B dyadic_box.py dyadic460.json` to check them. [Integer verifier](dyadic_box.py)

For $1\le k\le30$, the certificate gives $t_k=A_k/2^k$ with $A_k\equiv1\pmod{2^k}$. Write $\|x\|=\operatorname{dist}(x,\mathbb Z)$. Directed rational enclosures for $G^e$ give upper bounds $\varepsilon_k\ge\max_{1\le e\le460}\|t_kG^e\|$. For each $k$ the verifier checks the strict inequality

$$ |t_k|2^{-32768}+(L-2^{k-1})\varepsilon_k<\tfrac12.$$

Choose $k=1+v_2(a_0)$. Since $1\le|a_0|\le L<2^{30}$, this selects one of the thirty witnesses. Now $a_0t_k$ is a half-integer and $\sum_{e\ge1}|a_e|\le L-2^{k-1}$. The distance of $a_0t_k$ to the integers is at most $|t_kP(G)|+\sum_{e\ge1}|a_e|\|t_kG^e\|$. The displayed bound rules out $|P(G)|<2^{-32768}$. If $P=X^jQ$ with $Q(0)\ne0$, apply this result to $Q$ and use $G^j\ge G^{460}>2^{-59}$, which the verifier certifies on the same power intervals.
