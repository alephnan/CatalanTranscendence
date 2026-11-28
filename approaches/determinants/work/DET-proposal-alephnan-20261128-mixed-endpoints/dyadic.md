# Exact dyadic separation and the nearby-row obstruction

The notation $q_i,e_i,T_i,W,Q,P$ is defined in the [mixed-product proof](proof.md). Put $C_n=8n-3s_2(n)$ where $s_2$ is binary digit sum, and $B=8\log2$.

## 1. Two endpoints in one row

For all nonnegative integers $n,k$ and every $d\ge1$,
$$
 v_2(R(n,k+d)-R(n,k))=
 \begin{cases}
 C_n, &d\ \text{odd},\\
 C_n+3+v_2(L)+v_2(k+n+L), &d=2L .
 \end{cases}                                                         \tag{1}
$$
For different positive rows $n_1<n_2$ and arbitrary shifts one instead has $W=C_{n_1}-1$, since the exact error valuations $C_n-1$ at the common target are strictly increasing. [PR #100, endpoint formula (6)](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/endpoints.md)

For (1) remove the scalar $2^{4n}(n!)^2(2n)!$ from the horizontal sum; its valuation is $C_n$. The residual unsigned terms
$$
                   g(j)=\prod_{b=0}^{2n}(2j+2b+1)^{-2}
$$
are odd units. Their alternating sum over an odd number of indices is an odd unit. Over $2L$ indices, pair its consecutive terms. Direct division of $g(j+1)$ by $g(j)$ gives
$$
 g(j)-g(j+1)=8(2n+1)(j+n+1)\prod_{b=0}^{2n+1}(2j+2b+1)^{-2}.
$$
The product at the right is an even power series in $r=j+n+1$. Pairing the factors on opposite sides of $2r$ writes it as
$$
 C\prod_{b=0}^{n}\left(1-\frac{4r^2}{(2b+1)^2}\right)^{-2}
       =C\left(1+\sum_{m\ge1} b_m\,4^m r^{2m}\right),
 \quad C\in\mathbb Z_2^\times,\quad b_m\in\mathbb Z_2.
$$

For any integer $a$, $L\ge1$ and $j\ge0$, the mean $L^{-1}\sum_{h=0}^{L-1}(a+2h)^j$ lies in $\mathbb Z_2$. In the binomial polynomial basis $\binom ht$ the coefficient of order $t$ is the $t$-th finite difference at zero. Expanding in powers of $h$ shows it is divisible by $2^t t!$, since the $t$-th difference of $h^b$ is $t!$ times an integral Stirling number and vanishes for $b<t$. The mean of $\binom ht$ is $\binom{L-1}{t}/(t+1)$, so every contribution is dyadically integral.

For $r_h=k+n+1+2h$, its center is $c=k+n+L>0$. The values $r_h-c$ are symmetric about zero. Expand $r_h^{2m+1}=(c+(r_h-c))^{2m+1}$ and pair this symmetric range. Only even powers of $r_h-c$ have nonzero mean. Each surviving term has a factor $c$ and its remaining mean is integral by the preceding paragraph. Thus every $\sum_h r_h^{2m+1}/(Lc)$ lies in $\mathbb Z_2$. At $m=0$ this quotient is 1. After summing the convergent series above, $\sum_h r_h g(j_h)/(2j_h+4n+3)^2$ divided by $Lc$ is consequently a unit, with $j_h=k+2h$. Restoring $8(2n+1)$ and the horizontal scalar proves (1), including its boundary cases at $n=0$ or $k=0$.

## 2. All row ratios up to four thirds

Put $N=n_1$ and consider any distinct endpoint pairs with $N\to\infty$ and $1\le n_2/N\le4/3$. Arbitrary nonnegative shifts are allowed. Then
$$
                      \liminf \frac{\log P(x)}{N}\ge\frac12 .          \tag{2}
$$
This rules out (1) of the mixed-product proof as a Subspace Theorem saving throughout the indicated range of row ratios, including two different columns of the same row.

Let $E_i=-\log e_i$ and $V=W\log2$. The primitive-height result in PR #100 gives, on subsequences with $k_i/n_i\to t_i<\infty$,
$$
 E_i/n_i\to A(t_i),\qquad
 \liminf(2\log q_i-E_i)/n_i\ge2\Phi(t_i),
$$
where $H(t)=(t+2)\log(t+2)-t\log t$, $A(t)=2(H(t)-\log2)$ and $\Phi(t)=4t+8-3H(t)-3\log2$. Here $0\log0=0$, $\Phi(t)>-3/40$ everywhere, and $\Phi$ is increasing after $t=21/10$. For finite limiting slopes (1) gives $V=BN+O(\log(N+2))$, also when the two indices vary in one row.

As a second inequality, put $D=\operatorname{lcm}(q_1,q_2)$. Then $z=D(R_1-R_2)$ is a nonzero integer with $v_2(z)=1+W$ and $|z|\le2D\exp(-\min_i E_i)$. Thus
$$
                  \log D\ge\min_i E_i+V.
$$
Since $Q=D\gcd(q_1,q_2)\ge D$, formula (1) of the mixed-product proof gives
$$
                   \log P\ge 3V-2|E_1-E_2|-5\log2.                  \tag{3}
$$
Together with the height estimate, these are uniform enough to prove (2). Extract a subsequence with $n_2/N\to s\in[1,4/3]$. If either $t_i\ge21/10$, the height bound yields
$$
 \liminf\frac{\log P}{N}\ge4(\Phi(t_1)+s\Phi(t_2))-B
 \ \ge\ 4\big(\Phi(21/10)-(4/3)(3/40)\big)-B>\tfrac12.
$$
If both slopes are at most $21/10$, (3) and the monotonicity of $A$ yield the lower bound $3B-2((4/3)A(21/10)-A(0))>1/2$. Exact rational enclosures certify both strict comparisons.

Finally, if a slope is unbounded, pass further to convergent extended-real slopes. For each infinite slope PR #100 proves $\log q_i=(4+o(1))k_i$ and $E_i=o(k_i)$. Any finite slope has $2\log q_i-E_i\gg -N$. At distinct rows $V=O(N)$; at equal rows (1) gives $V=O(N+\log(2+k_1+k_2))$. Consequently $\log P/N\to+\infty$ when some $k_i/N\to\infty$. This covers every subsequential case. [PR #100, uniform height, unbounded slopes and rate bounds](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/height.md)

The obstruction in (2) concerns this specific tensor and these eight forms. More widely separated rows can have real errors in different exponential ranges; the fixed ratio five in the mixed-product proof is one such family.
