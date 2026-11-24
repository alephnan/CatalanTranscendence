# What primitive height would have to beat

For either family let $U_n/V_n=R_n$ be reduced with $V_n>0$ and $H_n=\max(|U_n|,V_n)$. The real limit is in $(0,1)$ so $H_n=V_n$ eventually. By the [exact dyadic errors](gram.md), $r_n^{(2)}=v_2(R_n-\eta)=kn+O(\log n)$ with $k=4$ for the original germ and $k=2$ for the quadratic substitution. Since $v_2(\eta)=-1$, we have $v_2(V_n)=1$ eventually.

## Both families have exponentially growing reduced heights

For Calegari's original (untransformed) recurrence write $A_m/B_m=u_m/v_m$ in lowest terms with $B_m>0$ and put $J_m=\max(|A_m|,B_m)$. The initial data in [Calegari 2005, (4.12), (4.15)](https://www.math.uchicago.edu/~fcale/papers/Beukers.pdf) make the quotient in (4.11) exactly our $u_m/v_m$: the source's $a_1,a_2$ are $1,-3$, and its $b_1,b_2$ are $-4,28$, so $2a_m/b_m=u_m/v_m$. Equation (4.11) therefore gives
$$
 \log_2 J_m\le (B+o(1))m,\qquad B=4+2/\log 2<8,
$$
where $\log$ without a subscript is natural. [The preceding Ramanujan proof, §2](https://github.com/alephnan/CatalanTranscendence/blob/85794d006a82a46026dadb5f4fad91928f67ef37/approaches/periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md) gives $v_2(u_m/v_m-\eta)=8m+O(\log m)$. Choose $m=\lceil kn/8+\sqrt n\rceil$. Its precision is strictly greater than $r_n^{(2)}$ eventually. Hence $R_n\ne A_m/B_m$ and $v_2(R_n-A_m/B_m)=r_n^{(2)}$. The nonzero integer $U_nB_m-A_mV_n$ has absolute value at least $2^{r_n^{(2)}}$ and at most $2H_nJ_m$. We obtain
$$
 \liminf_{n\to\infty} \frac{\log_2 H_n}{n}\ge k(1-B/8)>0.              \tag{1}
$$
This step uses the primitive heights of the *different* comparison sequence only as an upper bound in an integer cross product. It gives a lower bound on the actual reduced Padé height.

## Exact criterion for a two-place improvement

At the real place take the two independent forms $X-GY,Y$ and at 2 take $X-\eta Y,Y$. Their product on $(U_n,V_n)$ in the corresponding absolute values is
$$
 W_n=H_n^2 |V_n|_2^2 |R_n-G|_\infty |R_n-\eta|_2
$$
eventually. Write $L_\infty=0$ for the original germ and $L_\infty=2\log_2(3+\sqrt8)$ for the quadratic substitution. The exact [real rates](real.md) and [dyadic rates](gram.md) give
$$
 \log_2 W_n=2\log_2 H_n-(k+L_\infty)n+o(n).
$$
Consequently there is a fixed $\delta>0$ for which $W_n<H_n^{-\delta}$ infinitely often **exactly when**
$$
 \liminf_{n\to\infty}\frac{\log_2 H_n}{n}<\frac{k+L_\infty}{2}.        \tag{2}
$$
Indeed a fixed saving on either side yields a fixed saving on the other by the displayed asymptotic, using (1) to absorb the $o(n)$ terms and to exclude bounded heights. If both targets were algebraic (distinct conjugacy classes are allowed), the two-place subspace theorem would place all such primitive pairs in finitely many rational lines. Their heights tend to infinity, which excludes that possibility. [Schlickewei’s theorem in Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)

For the original germ, (1) and the $1/n$ real error imply $|G-R_n|_\infty=H_n^{-o(1)}$. Define $D_n=H_n^2|V_n|_2^2|R_n-\eta|_2$ by replacing the real forms with $X,Y$ up to the bounded factor $|U_n|/H_n\to G>0$. Then a strict fixed-power saving for $W_n$ along any subsequence gives a strict (possibly smaller) fixed-power saving for $D_n$ on the same subsequence. The converse follows from boundedness of the real error. Such a saving would already prove that **$\eta$ is transcendental** by the same subspace theorem with the rational real forms, regardless of $G$'s arithmetic nature. This rules out obtaining extra power savings from the real endpoint in this family. It does not establish the height threshold 2 in (2).

The quadratic substitution moves the real point outside the moment support and offers a positive exponential contribution. Its threshold in (2) is $1+\log_2(3+\sqrt8)=3.5431\ldots$ bits per index. Even meeting it would show that at least one of the two local targets is transcendental; concluding transcendence of the real $G$ requires further information. No result here bounds the primitive height from above by the required exponent on any infinite subsequence. Numerical rates from finitely many cutoffs are insufficient to decide the liminf.

## Candidate indices for either improved threshold are sparse

Set $A=k+L_\infty>0$. For every fixed $0<\epsilon<A/2$, at most $O_\epsilon(\log X)$ indices $n\le X$ have $\log_2 H_n\le(A/2-\epsilon)n$. To see this, (3) of [the real proof](real.md) makes $R_n$ strictly increasing: the minima decrease in the nested polynomial spaces, and equality would identify normalized monic orthogonal minimizers of different degrees. For all $m>n$ one has $0<R_m-R_n<G-R_n$. Also $v_2(R_m-R_n)\ge kn-O(\log(n+1))$ uniformly since $kj-C\log(j+1)$ eventually increases. Bounding the nonzero integer cross determinant $U_mV_n-U_nV_m$ first dyadically and then by its exact real size gives
$$
 \log_2(H_nH_m)\ge A n-o(n)
$$
uniformly for $m>n$. Two indices meeting the tightened threshold therefore satisfy $m/n\ge(A+2\epsilon)/(A-2\epsilon)-o(1)$. Their eventual geometric separation gives the count. This two-place determinant argument applies the gap principle also used in the project's elliptic-holonomy study to the two rates proved for the present Padé families. It permits infinitely many exceptional indices of density zero.
