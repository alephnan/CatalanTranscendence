# A short displacement has small arithmetic height

Let $R(n,k)$ be the primitive WZ endpoint and $F(n,k)$ its nonzero signed horizontal increment in PR #100. Write $H(a/b)=\max(|a|,b)$ in lowest terms, $b>0$. Fix $t\ge0$, set $k=\lfloor tn\rfloor$, and for $h\ge1$ put $d=\lfloor t(n+h)\rfloor-k$. Then
$$
 R(n+h,k+d)-R(n,k)=F(n,k)J,\qquad J\in\mathbb Q^\times,\qquad
 \log H(J)\ll_t h\{1+\log(1+n/h)\}+\log(n+2).                       \tag{1}
$$
The implicit constant is uniform over positive integers $n,h$. This estimate concerns the actual displacement divided by a single horizontal increment. At $h=o(n)$ its log height is $o(n)$. For $1\le h\le\rho n$, $0<\rho\le1$, it is at most $\omega_t(\rho)n+O_t(\log(n+2))$, where $\omega_t(\rho)\to0$ as $\rho\downarrow0$.

Use the path of $h$ vertical steps followed by $d$ horizontal steps. The WZ step ratios, including their signs, are
$$
 \frac{F(s+1,k)}{F(s,k)}
  =-\frac{16(s+1)^2(2s+2)(2s+1)}
                  {(2k+4s+3)^2(2k+4s+5)^2},\qquad
 \frac{F(s,j+1)}{F(s,j)}=-\frac{(2j+1)^2}{(2j+4s+3)^2}.
$$
For the vertical increment $W(s,k)$ itself the multiplier $W/F$ is a degree-two integer polynomial in $s,k$ divided by $2(2k+4s+3)^2$. These are direct specializations of the primary WZ pair. Distinct rows have distinct endpoints, since their valuations at the common dyadic limit are strictly increasing, so $J\ne0$. [PR #100, pinned endpoint formulas (1), (2), (6)](https://github.com/alephnan/CatalanTranscendence/blob/243887a4031df7d0dea1a76b7fabd21483e197cb/approaches/enclosures/work/ENC-proposal-alephnan-20261128-alternative/endpoints.md)

The positive integer
$$
 D=2\prod_{j=0}^{h-1}(2k+4(n+j)+3)^2(2k+4(n+j)+5)^2
       \prod_{v=0}^{d-1}(2(k+v)+4(n+h)+3)^2
$$
clears every path summand divided by $F(n,k)$. In the vertical summand at position $j$, the squared denominator of $W/F$ cancels one of the two squared factors of the $j$-th vertical block. After clearing $D$ there remain four length-$j$ progressions from earlier vertical numerator blocks, four length-$(h-j-1)$ progressions from later vertical denominator blocks, and two length-$d$ progressions from the horizontal denominator. There is also the unused squared factor in the $j$-th block and the quadratic numerator. In the horizontal summand at position $v$ all $h$ vertical numerator blocks remain, with two length-$v$ horizontal numerator progressions and two length-$(d-v)$ horizontal denominator progressions. Every progression counted above has difference $1$, $2$ or $4$.

Let
$$
 L_m=\operatorname{lcm}(1,\ldots,m+1),\qquad
 A_m=\operatorname{odd}\!\left(\frac{m!}{\gcd(m!,L_m)}\right),\qquad A_0=1,
$$
where $\operatorname{odd}$ removes all factors of 2. At each odd prime $p$, a length-$j$ progression with one of the indicated differences has valuation at least $v_p(j!)$, by counting multiples of each $p^\ell$. Also $\binom mj\mid L_m$, since its valuation in Legendre's formula is a sum of terms zero or one, with at most $\lfloor\log_p(m+1)\rfloor$ terms. Thus $A_m\mid\operatorname{odd}(j!(m-j)!)$ for every split of $m$. Applying this to the blocks shows that
$$
                   K=A_{h-1}^4 A_d^2
$$
divides $D$ and **every** cleared summand, including when $h=1$ or $d=0$. For the vertical split use $j+(h-j-1)=h-1$. For the horizontal split use $v+(d-v)=d$. Full progressions have at least the divisibility of the corresponding split. Summing preserves divisibility, so $(D/K)J$ is an integer.

Put $P=2+n+k+h+d$. The common denominator and the sum of the absolute cleared summands are at most $C^{h+d+1} P^{4h+2d}$ for an absolute $C$. There are at most $h+d$ summands, which can be absorbed into the leading exponential. The quadratic numerator balances the two cancelled linear factors in the vertical case. The ordinary estimate $\log L_m=O(m+1)$, $v_2(m!)\le m$ and Stirling's formula give $\log A_m\ge m\log(m+1)-O(m+1)$. After subtracting $\log K$, the bound is
$$
 4h\log(P/(h+1))+2d\log(P/(d+1))+O(h+d+\log P).
$$
Here $d=O_t(h)$ and $P=O_t(n+h+2)$. The inequality $u\log(h/u)\le h/e$ for $0<u\le h$ bounds the small-$d$ case. This proves (1). In particular one may take $\omega_t(\rho)=C_t\rho(1+\log(1+1/\rho))$ after enlarging the constant. [Stirling](https://dlmf.nist.gov/5.11) · [Prime number theorem](https://dlmf.nist.gov/27.12)

For later use, fix a base row $N$ and finitely many rows $n_i\in[N,(1+\rho)N]$. Write $R_i=R(n_i,\lfloor t n_i\rfloor)$, $R_*=R(N,\lfloor tN\rfloor)$ and $F_*=F(N,\lfloor tN\rfloor)$. Then $R_i=R_*+F_*J_i$, taking $J_i=0$ if $n_i=N$. Distinct rows have $J_i-J_j\ne0$. By (1) and $H(x-y)\le 2H(x)H(y)$ (with $H(0)=1$), the log heights of all the $J_i$ and $J_i-J_j$ are at most $O_t(\omega_t(\rho)N+\log(N+2))$. This treats a displacement whose endpoints are far apart in the list of sampled rows without assuming that any intermediate endpoint has small denominator.

## Rectangles with independent displacements

The same estimate holds at any base $(N,k)$ with $0\le k\le TN$ when $h,d\ge0$ vary independently. For $m=h+d\ge1$,
$$
 \log H\!\left(\frac{R(N+h,k+d)-R(N,k)}{F(N,k)}\right)
       \ll_T m\{1+\log(1+N/m)\}+\log(N+2).                           \tag{2}
$$
For $h\ge1$ the clearing calculation above already allowed any $d\ge0$. Take $P=2+N+k+h+d$ and use $h\log(m/h)+d\log(m/d)\le m\log2$, with $0\log0=0$, to combine the two log terms. For $h=0$ use the horizontal product alone in $D$ and the divisor $A_d^2$. The cleared summands then have split lengths $v,d-v$ and the same bound follows. The fraction is nonzero at different columns in one row because the absolute real errors decrease strictly in that row. For $h=d=0$ take the normalized increment to be zero.

In a rectangle $N\le n_i\le N+\rho N$, $k\le k_i\le k+\rho N$, (2) gives the same uniform $O_T(\omega_T(\rho)N+\log(N+2))$ bound for the $J_i$ and their nonzero pairwise differences. It applies even when one sampled point is above and to the left of another; both normalizations use the lower-left corner. The constant depends only on the bound for $k/N$, and $\omega_T(\rho)\to0$.
