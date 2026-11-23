# Delaying prime factors in the square of the beta series

Write $G=L(2,\chi_{-4})$, where $\chi_{-4}(2j)=0$ and $\chi_{-4}(2j+1)=(-1)^j$. Use the following series with rational coefficients for $|x|<1$.

$$
 F(x)=\sum_{j\ge0}\frac{x^j}{(2j+1)^2},\qquad
 A(x)=\sum_{j\ge0}\frac{x^j}{2j+1},\qquad
 D(x)=\sum_{j\ge0}\frac{x^{2j}}{(2j+1)^4}.
$$

Write $v_p(p)=1$, $v_p(0)=+\infty$. An index with $v_p=-4$ has exactly four factors of $p$ in the reduced denominator. We take radial limits at $x=-1$. Absolute convergence gives $F(-1)=G$ and $D(\pm1)=(1-2^{-4})\zeta(4)=\pi^4/96$. Integrating the geometric series gives $A(-s)=\arctan(\sqrt s)/\sqrt s$ for $0<s<1$, hence $A(-1)=\pi/4$. [DLMF 4.24.3](https://dlmf.nist.gov/4.24.E3) and [25.6.1](https://dlmf.nist.gov/25.6.E1)

## 1. Optimal degree-two correction in the proposed family

Let
$$
 V=F^2-D+W(x)A(x)^4+Z(x)A(x)^3A(x^3),
 \qquad W,Z\in\mathbb Q[x],\quad \deg W,\deg Z\le2 .
$$
The equality $V(-1)=G^2$ is equivalent to $W(-1)+Z(-1)=8/3$. The unique endpoint-preserving pair with $v_p([x^n]V)\ge-3$ for every $0\le n\le3p-2$ and every sufficiently large prime $p$ is
$$W=-2x/9,\qquad Z=22x^2/9.$$
For this pair the first valuation $-4$ occurs at $3p-1$ for every sufficiently large $p$. In particular the proposed bound through $3p+2$ is impossible in this degree box.

**Proof.** Fix a prime $p\ge7$ away from the fixed coefficient denominators. For $0\le n\le3p+2$ one has $2n+1<p^2$. Thus each odd denominator in an individual factor contains at most one copy of $p$ before taking its power. After multiplying the coefficient by $p^4$ and reducing modulo $p$, only terms with four copies survive. The table gives their entire support in this range before polynomial shifts. It lists rational numbers to reduce modulo $p$.

| Series | Index | Scaled residue | Ordered odd multiples of $p$, divided by $p$ |
| --- | --- | --- | --- |
| $F^2-D$ | $2p-1$ | $2/9$ | $(1,3)$ and its reverse |
| $F^2-D$ | $3p-1$ | $2/25$ | $(1,5)$ and its reverse |
| $A^4$ | $2p-2$ | $1$ | $(1,1,1,1)$ |
| $A^4$ | $3p-2$ | $4/3$ | one $3$ and three $1$'s |
| $A^3 A(x^3)$ | $3p-3$ | $1$ | $(1,1,1,1)$ |

For $F^2-D$ the indices for odd multipliers $a,b$ are $(a+b)p/2-1$ with $a\ne b$. For $A^4$ the index is $(a+b+c+d)p/2-2$. For the mixed product it is $(a+b+c+3d)p/2-3$. These counts exhaust the window, including its upper endpoint. Negative offsets from a polynomial shift give zero.

Write $W=\sum w_jx^j$, $Z=\sum z_jx^j$ in ascending powers. The three equations at $2p-2,2p-1,2p$ force $w_0=0,w_1=-2/9,w_2=0$. An equality modulo every sufficiently large prime for a fixed rational implies the equality in $\mathbb Q$. With this $W$, the residues at $3p-3,3p-2,3p-1$ are respectively
$$
 z_0,\qquad z_1,\qquad 2/25-8/27+z_2.
$$
Cancelling the first two and imposing the endpoint gives $z_2=22/9$. Cancelling all three instead forces $z_2=146/675$, which makes the endpoint sum $296/675$. The discrepancy $8/3-296/675=1504/675$ is the residue at $3p-1$ for the endpoint-preserving optimum. Its numerator is $32\cdot47$. Consequently $p=47$ is a genuine exception to this boundary. The original seed $W=-2x/9,\ Z=22/9$ instead has residue $22/9$ at $3p-3$.

## 2. A correction with an arbitrarily late first fourth power

For $h\ge1$ let
$$
 E_h(x)=x^{h-1}D(x^h)=\sum_{d\ge1,\ d\ {\rm odd}}\frac{x^{hd-1}}{d^4},\qquad
 c_h=\sum_{\substack{a+b=2h\\a,b\ {\rm positive\ odd}\\\gcd(a,b)=1}}\frac1{a^2b^2}.
$$
The sum is over ordered pairs. Every $c_h>0$ since $(1,2h-1)$ occurs. Each ordered pair of odd denominators $(u,v)$ in $F^2$ has the unique representation $(da,db)$ with $d=\gcd(u,v)$ and $\gcd(a,b)=1$. This gives the coefficientwise identity
$$F(x)^2=\sum_{h\ge1}c_h E_h(x).$$
At any index the sum is finite, and on $|x|\le1$ regrouping is justified by $\sum_{u,v\ {\rm odd}}u^{-2}v^{-2}<\infty$.

**Theorem.** For each fixed integer $K\ge1$, put
$$
 s_K=(-1)^{K+1}\sum_{h=1}^K(-1)^{h-1}c_h,\qquad
 V_K=F^2-\sum_{h=1}^K c_h E_h+s_K E_{K+2}.
$$
Then $V_K(-1)=G^2$. For every sufficiently large prime $p$,
$$
 \begin{aligned}
 v_p([x^n]V_K)&\ge-2 &&(0\le n<(K+1)p-1),\\
 v_p([x^{(K+1)p-1}]V_K)&=-4.
 \end{aligned}
$$
It suffices that $p>2(K+2)$ and $p$ does not divide the numerator of $c_{K+1}$ for the equality. Under the size condition alone the endpoint residue is $c_{K+1}\pmod p$.

**Proof.** Each $E_h(-1)=(-1)^{h-1}\pi^4/96$, giving the endpoint claim with the indicated sign. Subtraction deletes exactly the ordered pairs with $(u+v)/(2\gcd(u,v))\le K$. Up to and including $n=(K+1)p-1$ the largest individual odd denominator is $2n+1<p^2$. Thus a remaining pair can have valuation below $-2$ only if $p\mid u$ and $p\mid v$. In that case $p\mid d$ and $n+1=hd\ge(K+1)p$. At equality we must have $h=K+1$ and $d=p$. The total contribution of these terms is exactly $c_{K+1}/p^4$. All other pairs have valuation at least $-2$. The compensating term can contribute a factor of $p$ to a denominator only from $n=(K+2)p-1$ onward. The rational weights used in the correction are $p$-integral because the odd integers occurring in them are at most $2K+1$. This proves both assertions. It also shows that at the boundary $p^4[x^n]V_K\equiv c_{K+1}\pmod{p^2}$ under the size condition.

For $K=3$ this gives
$$
 V_3=F^2-D-\frac{2}{9}xD(x^2)-\frac{2}{25}x^2D(x^3)
       +\frac{193}{225}x^4D(x^5).
$$
It improves the suggested window through $3p+2$ to a bound of $-2$ all the way through $4p-2$. The next residue is $c_4=2/49+2/225=548/11025$. At $p=137$ the boundary denominator therefore has exactly three copies of $p$. The order of quantifiers in the theorem matters. A different fixed series is built for every $K$.

## 3. Why a single finite correction always fails

Let $H$ be any finite set of positive integers and allow all multipliers below to be arbitrary fixed polynomials in $\mathbb Q[x]$. Write
$$
 T=R+SF+CF^2+WA^4+ZA^3 A(x^3)+\sum_{h\in H} B_h(x)D(x^h),
 \qquad C\ne0.
$$
**Theorem.** For each such $T$ there are fixed integers $k\ge1$ and $r$ such that for every sufficiently large prime $p$,
$$v_p([x^{kp+r}]T)=-4.$$
In particular, with $L_n=\operatorname{lcm}(1,\ldots,n)$ and $L_0=1$, no nonzero integer $M$ clears all coefficients in the form $M L_n L_{\lfloor n/2\rfloor}[x^n]T\in\mathbb Z$. This covers a hypothetical quadratic combination $a+bF+cV_K$ with $c\ne0$ even if its value at $-1$ vanishes.

**Proof.** For any polynomial $U$ put $U_j=[x^j]U$, taking $U_j=0$ outside its support. For a fixed integer $r$ define the power series $J_r$ by
$$
 \begin{aligned}
 J_r(t)={}& C_{r+1}\,tF(t)^2+W_{r+2}\,t^2 A(t)^4
       +Z_{r+3}\,t^3 A(t)^3 A(t^3)\\
       &+\sum_{h\in H}(B_h)_{r+h}\,t^h D(t^h).
 \end{aligned}
$$
For each fixed $k\ge1$, taking $p$ large enough gives
$$p^4[x^{kp+r}]T\equiv[t^k]J_r(t)\pmod p.$$
Indeed $2(kp+r)+1<p^2$ eventually. Only four copies of $p$ contribute. The index counts in section 1 apply without a cutoff when all odd multipliers are included. For instance, an $F^2$ term indexed by odd multipliers $a,b$ and a monomial $x^j$ sits at $((a+b)/2)p-1+j$. For fixed supports and large $p$ a match requires $j=r+1$ and $(a+b)/2=k$, with weight $1/(a^2b^2)$. For the two four-factor products the index shifts are $-2$ and $-3$, giving the next two summands. In $x^jD(x^h)$ the index is $h d p-h+j$ for an odd multiplier $d$, of weight $d^{-4}$. Matching forces $j=r+h$ and $hd=k$. The term $SF$ loses at most two factors and $R$ eventually contributes zero. This proves the congruence over the rationals localized at $p$. All possible denominators have valuation at least $-4$ in this range.

Choose $r$ with $C_{r+1}\ne0$. Suppose $J_r=0$ as a series. On $0<t<1$ the $F,D$ terms stay bounded as $t\uparrow1$. In the two remaining terms write $w=W_{r+2},\ z=Z_{r+3}$. Integrating $1/(1-tu^2)$ for $0<u<1$ gives
$$A(t)=\frac1{2\sqrt t}\log\frac{1+\sqrt t}{1-\sqrt t}.$$
In particular $A(t)\to+\infty$, $A(t^3)/A(t)\to1$, and
$$A(t)-tA(t^3)\longrightarrow \tfrac12\log 3.$$
For the last limit, both terms have prefactor $1/(2\sqrt t)$ and the ratio inside the difference of logarithms tends to $3$, since $(1-t^{3/2})/(1-\sqrt t)=1+\sqrt t+t$. Dividing $J_r$ by $A(t)^4$ now gives $w+z=0$. The remaining product is $wt^2A(t)^3(A(t)-tA(t^3))$, which is unbounded unless $w=z=0$.

Choose $k=2^e>\max(H\cup\{0\})$. The support of $t^h D(t^h)$ consists of $h$ times a positive odd integer. Such an index can equal $2^e$ only for $h=2^e$. Thus the diagonals all miss $k$, whereas $[t^k]tF(t)^2>0$. This contradicts $J_r=0$. Hence $J_r$ has a nonzero rational coefficient at some fixed $k\ge1$ (all constant terms are zero). Excluding the finitely many numerator and denominator primes of this coefficient and the fixed multipliers proves the valuation claim. The dyadic choice gives an explicit witness when $w=z=0$. In the other cases the proof gives existence, and exact coefficient enumeration terminates.

Finally, $0\le n=kp+r<p^2$ for all sufficiently large $p$, so each lcm contains at most one factor of $p$. For $p\nmid M$ at least two factors survive in the denominator. This proves failure of the arithmetic hypothesis of Calegari-Dimitrov-Tang, Theorem 2.8.4, in this coordinate. That theorem also requires holomorphy on the slit plane and meromorphic continuation on its prescribed punctured sphere. Only its arithmetic hypothesis is being tested here. [Theorem 2.8.4, arXiv:2408.15403v2](https://arxiv.org/pdf/2408.15403v2#page=25)

The failure of the lcm condition extends to rational-function multipliers whenever the combined expression has a Taylor series at zero and $C\ne0$. Clear the finitely many rational-function denominators by one nonzero polynomial $Q\in\mathbb Z[x]$. If the lcm condition held up to a fixed multiplier for the original series, it would hold with the same multiplier for $QT$, because $L_{n-j}L_{\lfloor(n-j)/2\rfloor}$ divides $L_nL_{\lfloor n/2\rfloor}$ for $0\le j\le n$. The polynomial case just proved rules this out. The exact $-4$ conclusion above is asserted for polynomial multipliers.

**Remaining question.** The [change-of-variable theorem](changes-of-variable.md) also rules out repairing this family by a single algebraic substitution at zero. A next candidate is the mixed product $F(x)F(x^3)$, whose endpoint is again $G^2$. Its four-factor residue comes from the two squared denominators at index $((a+3b)/2)p-2$ and gives $t^2F(t)F(t^3)$ in the matching offset. Test whether that coefficient sequence can cancel the old one on every dyadic $k$. Two incompatible required ratios would disqualify such a two-term cancellation in an offset where the arctangent terms vanish and the finite diagonals miss the tested indices. Even successful fourth-order cancellation would leave lower valuations and the analytic hypotheses to establish. The existence of a polynomial relation for $G$ remains open here.
