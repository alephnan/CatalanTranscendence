# Joint minors of the two coefficient matrices

**Joint theorem (proved here).** With the notation and split basis of [the main proof](proof.md), the positive rational gcd $d_N$ of the $n$-minors of $[B\ A]$ satisfies
$$
 -\log d_N\le (L_*+o(1))N^2,\qquad
 L_*=\frac{24733}4+\frac{14009}8\log2.
 \tag{A1}
$$
This bound includes choices taking both the constant and the slope column at the same index. We give the argument since a clearing bound for $\det(B+XA)$ alone would not imply (A1).

We use the mixed moments and prime reductions of [OpenAI, §§2–3](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf), the pole count of [Sean Litsey, v7 §3](https://hexagonmath.org/pdf/2610.00187v7#page=13), and the split basis and smoothing argument of the [unequal endpoint proposal, digits §§1–4](https://github.com/alephnan/CatalanTranscendence/blob/bf47867f7d1c5a27619ccf979d7375ac71213bed/approaches/determinants/work/DET-proposal-alephnan-20261212-joint/digits.md) at zero imbalance. All needed estimates are derived below. In particular we do not assume the extra modular corank saving.

## 1. Rational moments

Use $c_i=[z^i]\,(1-z^2)^{-1/2}$, zero at negative and odd indices. Thus $c_{2i}=\binom{2i}{i}/4^i$. Define
$$
 m_i=\int_{-1}^1\frac{t^i|t|}{\sqrt{1-t^2}}\,dt,
 \qquad M(i,j)=\sum_{u\ge0}\frac{m_{i+u}}{j+1+u},\qquad
 Z(i,j)=\sum_{u\ge0}\frac1{(i+1+u)(j+1+u)}
$$
for $i,j\ge0$, with $m_{-1}=0$. The last two are the moments of the two terms in the main proof without the factor $-3/2$, by geometric expansion. Absolute integration follows by integrating first in $s$, giving at most a logarithmic singularity against the integrable endpoint powers. Odd $m_i$ vanish. For even $i$, $m_i=2/((i+1)c_i)$ by integration by parts. In particular $(i+1)m_i=i m_{i-2}$ for $i\ge1$.

Write $K_d^-=M(d,0)$ and $K_d^+=M(0,d)$. Then
$$
 \begin{aligned}
 d K_d^-&=(d-1)K_{d-2}^-+m_{d-2}+m_{d-1} &&(d\ge1),\\
 (d-1)K_d^+&=(d-2)K_{d-2}^++2/(d-1) &&(d\ge2).
 \end{aligned}
 \tag{A2}
$$
Drop a term with coefficient zero. In the first identity the difference of paired summands on the left after moving the previous $K$ is $m_{d+u-2}-m_{d+u}$. In the second, pair term $u-2$ of $K_d^+$ with term $u$ of $K_{d-2}^+$ for $u\ge2$. Their difference with the same multipliers is $m_{u-2}-m_u$. The omitted terms of $K_{d-2}^+$ give $-2(d-2)/(d-1)$. Both sums telescope.

The initial values are $K_0^-=K_0^+=4G$ and $K_1^+=3\zeta(2)/2$. For the first, integrate in $s$, pair opposite $t$, then put $t=\sin\theta$ and $u=\tan(\pi/4-\theta/2)$. This gives
$$
 \int_0^{\pi/2}\log\frac{1+\sin\theta}{1-\sin\theta}\,d\theta
 =-4\int_0^1\frac{\log u}{1+u^2}\,du=4G.
$$
For the second, the sum $\sum_{k\ge1} x^{2k}/(2k^2c_{2k})$ at one equals $K_1^+$ by the formula for $m_i$. On $(-1,1)$ it equals $(\arcsin x)^2$ by $(1-x^2)y''-xy'=2$ and zero initial data. Take a monotone limit and use $\zeta(2)=\pi^2/6$, for example by Parseval for $x$ on $(-\pi,\pi)$.

Define $k_d^\pm$ by (A2) with zero initial values. Put $H_i^{(v)}=\sum_{k=1}^i k^{-v}$. The rational arrays are
$$
 \begin{aligned}
 M^0(i,j)&=
 \begin{cases} k^-_{i-j} & i\ge j,\\ k^+_{j-i} & i<j\end{cases}
 -\sum_{l=0}^{\min(i,j)-1}\frac{m_{i-l-1}}{j-l},\\
 Z^0(i,i)&=-H_i^{(2)},\qquad
 Z^0(i,j)=\frac{H_i^{(1)}-H_j^{(1)}}{i-j}\quad (i\ne j).
 \end{aligned}
 \tag{A3}
$$
Indeed $M(i,j)-M(i+1,j+1)=m_i/(j+1)$ and (A2) propagates the two initial constants. Partial fractions give the other array. We obtain
$$
 M(i,j)=M^0(i,j)+4G c_{i-j}+\tfrac32\zeta(2)c_{j-i-1},
 \qquad Z(i,j)=Z^0(i,j)+{\bf1}_{i=j}\zeta(2).
$$
Extend these arrays linearly in the first index for polynomial inputs. For each row $(P,D)$ we have $D\equiv tP/\sqrt{1-t^2}\bmod t^L$. The $\zeta(2)$ terms cancel for the raw columns $b\le j<L$. Thus the raw constant and slope columns on this row are
$$
 B_j^0=M^0(P,j)-\tfrac32 Z^0(D,j),\qquad
 A_j^0=4\sum_i [t^i]P\,c_{i-j}.
 \tag{A4}
$$
For both arrays use the filter $\sum_{v=0}^q(-1)^v\binom qv F_{j+v}$ starting at $j=b,\ldots,b+n-1$ to obtain $B,A$. The filter is integral. By multilinearity at each prime it suffices to treat arbitrary $n$-minors of the two raw pools together.

## 2. Small primes and the prime two

Put $h_z=c_z$ for even $z\ge0$, $h_z=1/(z c_{z-1})$ for odd $z\ge1$. In both parities $h_{z+2}/h_z=(z+1)/(z+2)$. Dividing (A2) by the homogeneous factors and summing gives
$$
 \begin{aligned}
 \frac{k_u^-}{h_u}&=
 \begin{cases}
 \sum_{0<z\le u,\ z\ {\rm even}}2/(z h_z)^2 & u\ {\rm even},\\
 \sum_{0<z\le u,\ z\ {\rm odd}}2/z & u\ {\rm odd},
 \end{cases}\\
 \frac{k_{u+1}^+}{h_u}&=
 \sum_{0<z\le u,\ z\equiv u\bmod2}\frac{2}{z^2 h_z}.
 \end{aligned}
 \tag{A5}
$$
For example, at even positive $z$ the first increment is $m_{z-2}/(z h_z)=2/(z h_z)^2$. At odd primes all row coefficients are integral and $v_p(h_z)$ is bounded in absolute value by $O(1+\log_p H)$ for indices below $H$. This follows from the factorial formula, with at most one carry per power of $p$ in the central binomial. Equations (A3)–(A5) give this bound for entry losses too. Thus the odd primes $p\le2\sqrt H$ cost $O(n\sqrt H\log H)=o(N^2)$ in log. There is no loss for $p>H$.

At two, put
$$
 S(i,j)=\sum_{u\ge0}\frac{m_{i+u}}{j+1+u}\quad\text{in }\mathbb Q_2.
$$
For even $k$, $v_2(m_k)=k+1-s_2(k)$ where $s_2$ counts ones in binary, by the factorial formula. The sum converges and has valuation at least $i-O(\log H)$ uniformly for the required indices. For example, term $u$ has valuation at least $i+u+1-2\log_2(H+u+1)$. The same telescopings now hold at two. Hence
$$
 S(i,j)=M^0(i,j)+S(0,0)c_{i-j}+S(0,1)c_{j-i-1}.
$$
Replace $B_j^0$ by $B_j^0+S(0,0)A_j^0/4$ in the joint pool. Undoing this shear in any minor costs $O(n)$ powers of two by expansion, since its parameter is fixed. This step separates the two copies of each index.

On a first-range row indexed by $i$ a slope entry has valuation at least $j-i-h-O(1)$ by $v_2(c_k)\ge-k$. Slopes vanish on the $g$ pure rows. On the other pool the first-range row is the sum of an $S(P,j)$ row of valuation at least $i-O(\log H)$ and
$$
 \sum_{0\le l<L}([t^l]D)\,V_l,
 \qquad v_2([t^l]D)\ge i-l .
$$
Indeed the remaining terms are $-S(0,1)[t^j]D-\tfrac32 Z^0(D,j)$. The coefficients of $D$ at and beyond $L$ are integral combinations of its first $L$ coefficients by division by $(1-t)^h$, truncation, then multiplication back. Thus the fixed rows $V_l$ have valuations at least $-O(\log H)$, as do the pure rows by (A3). No repeated $V_l$ can occur in a nonzero determinant term of this row expansion.

Suppose $a$ columns in a joint minor are slopes. Expand on these $a$ columns. Their indices $j$ are distinct within the slope pool. The lowest possible sum of $j$ and the largest possible sum of their row indices give a valuation of at least $a^2+(b-H)a-O(n)$. The other $m-a$ first-range rows, $m=n-g$, have sum of indices at least $(m-a)A_0+\binom{m-a}2$. Subtract at most the sum of the largest $m-a$ indices below $L$ for the $V_l$ terms. Together the bound is
$$
 \begin{aligned}
 &a^2+(b-H)a+(m-a)^2+(A_0-L)(m-a)-O(n\log H)\\
 &=2a^2-(n+H-b)a+mg-O(n\log H)
 \ \ge\ -\frac{14009}{8}N^2-O(n\log H).
 \end{aligned}
 \tag{A6}
$$
The equality uses $n=58N$, $m=53N$, $g=5N$, $H=78N$, $b=9N$ in the last minimization. Distinctness was never imposed between a slope index and a constant index.

## 3. The two leading digits at large odd primes

Let $2\sqrt H<p\le H$ be prime, $s_p=(p-1)/2$, $\varepsilon=(-1)^{s_p}$, $E=(1-t^2)^{s_p}$ over $\mathbb F_p$, $E_r=[t^r]E$. For $0\le r<p$, $E_r\equiv c_r$, $E_{p-1-r}=\varepsilon E_r$. Write $z=Pp+r$ with $0\le z<H$. The needed digit rules are
$$
 \begin{array}{c|cc}
 &r\ {\rm even}&r\ {\rm odd}\\\hline
 z\ {\rm even}&h_z\equiv E_r h_P&v_p(h_z)=1\\
 z\ {\rm odd}&p h_z\equiv\varepsilon E_r h_P&v_p(h_z)=0.
 \end{array}
 \tag{A7}
$$
For even $z$ expand $(1+X)^z\equiv(1+X^p)^P(1+X)^r$ and use the one carry at odd remainder. For odd $z$ with odd $r$, both denominator factors in $h_z$ are units. For odd $P$ start at $z=Pp$, where $c_{z-1}\equiv\varepsilon c_{P-1}$, then advance by two via the ratio of $h$'s. All reduced positive indices are below $p$ by the choice of range.

For $u=Pp+r$ these rules imply
$$
 \begin{aligned}
 p\,m_{u-1}&\equiv E_{p-1-r}m_{P-1},\\
 p^2 k_u^-&\equiv E_{p-1-r}k_P^-,\qquad
 p^2 k_{u+1}^+\equiv E_r k_{P+1}^+.
 \end{aligned}
 \tag{A8}
$$
The first identity uses $m_{u-1}=2h_u$ for odd $u$. For odd $u$ in (A5) allocate one factor $p$ to $h_u$ and one to the sums. Only multiples $z=jp$ survive in the sums and contribute $2/j$ and $2/(j^2\varepsilon h_j)$ respectively. For even $u$ allocate both factors to the sums. In the $k^+$ sum only multiples $jp$ survive and contribute $2/(j^2 h_j)$. In the $k^-$ sum $p/(z h_z)$ is always integral. Odd remainder of $u$ kills the reduction through $h_u$. At even remainder the contributing even $z$ are precisely the blocks $jp-\ell$ with $j=2,4,\ldots,P$ and $\ell=0,2,\ldots,p-1$. Starting at $jp$ and stepping down by two multiplies $p/(z h_z)$ by $(z-1)/(z-2)$. This gives residue $c_\ell/(j h_j)$ at $jp-\ell$. Finally
$\sum_{\ell=0}^{p-1}c_\ell^2\equiv\binom{2s_p}{s_p}\equiv\varepsilon$
by the binomial convolution. This proves (A8), including integrality on the left.

Put $j=Jp+\ell$, $d=(j-i-1)\bmod p$ in $[0,p)$, $I=\lfloor(i-\ell)/p\rfloor$ and $M^0(-1,J)=k^+_{J+1}$. Then
$$
 \begin{aligned}
 p^2M^0(i,j)&\equiv E_d M^0(I,J),\\
 p^2Z^0(i,j)&\equiv{\bf1}_{i\equiv j\bmod p}Z^0(\lfloor i/p\rfloor,J).
 \end{aligned}
 \tag{A9}
$$
In the sum in (A3) only $j-l=kp$ can contribute. For $i\ge j$ write $i-j=Pp+r$. The reduced sum is $E_d\sum_{k=1}^J m_{P+k-1}/k$ with $d=p-1-r$. For $i<j$ put $j-i-1=Pp+r$. The reduced sum is $E_d\sum_{k=P+2}^J m_{k-P-2}/k$ with $d=r$, since a term $k=P+1$ gives zero. This and (A8) prove the first formula, including $I=-1$. The second uses $p^v H_i^{(v)}\equiv H_{\lfloor i/p\rfloor}^{(v)}$ for $v=1,2$ and partial fractions as in (A3).

Now let $P,D$ denote the vectors of row polynomials, $Q=tPE$, and put $X_j=p^2B_j^0\bmod p$. Formula (A9) gives
$$
 X_{pJ+\ell}=\sum_{u\ge0}
 \left(M^0(u-1,J)[t^{pu+\ell}]Q
 -\tfrac32 Z^0(u,J)[t^{pu+\ell}]D\right).
$$
Indeed $i+1+d=p(I+1)+\ell$ and $\deg E=p-1$. For $\ell\ge H-2p$ only $u\le2$ for $Q$ and $u\le1$ for $D$ can occur. Substitution of (A3) yields, where the columns exist,
$$
 \begin{aligned}
 V_\ell&=2[t^{2p+\ell}]Q-\tfrac32[t^{p+\ell}]D,
 &U_\ell&=2[t^\ell]Q-\tfrac32[t^\ell]D,\\
 X_\ell&=V_\ell,& X_{p+\ell}&=U_\ell-V_\ell.
 \end{aligned}
 \tag{A10}
$$
Here $U_\ell=0$ for $\ell\le A_0$ by the supports.

If $2p>H$ and $\max(b,H-p)\le j<\min(p,L)$, then
$$
 pB_j^0\equiv-\sum_{0\le\ell<H-p}\frac{V_\ell}{j-\ell}.
 \tag{A11}
$$
Indeed $|i-j|<p$ for all row powers $0\le i<H$, so the boundary term in (A3) is integral by (A5). The denominators $j-l$ are units. Multiplying by $p$ leaves possible terms only for $p+l\le i$, hence $l<H-p$. Then $p m_{i-l-1}\equiv2 E_{2p+l-1-i}$ by (A8). All such $l$ occur since $l<j$. These give the first term in $V_l$. For $Z^0$ the only possible losses are at $i=p+l$ with $l<H-p$, where $pZ^0(i,j)\equiv1/(l-j)$. This proves (A11).

## 4. Counting the costs

Every slope column is integral at odd primes. We can perform invertible integral column changes on the full pool of constant columns, since inverse expansion preserves any common bound on minors.

For $2p\le H$, pair columns $j,p+j$ for
$$
 \max(b,H-2p)\le j<\min(p,L-p,A_0).
$$
Let $d_0$ count the pairs, with the count taken as zero for an empty interval. By (A10) replacing the second by the sum reduces its loss from at most two to at most one. Among $n$ columns at most $n+q-d_0$ can lose two powers. Thus the total loss is at most $2n-(d_0-q)_+$, where $x_+=\max(x,0)$.

For $2p>H$ put $j_*=H-p$, $k_*=L-p$ and
$$
 T=(\min(A_0,k_*)-b)_+,\qquad
 R=(k_*)_++(j_*-b)_+-T,\qquad
 F=(\min(b,j_*)-\max(0,k_*))_+ .
$$
Call columns $b\le j<j_*$ low, and $p+j$ for $0\le j<k_*$ high. Pair each low with its high counterpart when $j<\min(A_0,k_*)$, replacing the high by the sum. There are $T$ sums losing at most one power and $R$ uncombined columns losing at most two. The latter represent the vectors $\pm V_\ell$ of (A10) for $0\le\ell<j_*$ except possibly $\max(0,k_*)\le\ell<\min(b,j_*)$. Indeed use the low column when $\ell\ge b$, and the unpaired high column when $\ell<b$ and $\ell<k_*$. For each represented vector, an integral multiple of $p$ times its column removes its contribution to (A11), since the scalar denominator there is a unit. For the remaining central columns the residues after scaling by $p$ therefore have rank at most $F$. A change of basis adapted to their kernel modulo $p$, lifted with unit determinant, leaves at most $F$ such columns losing one power. The total loss is at most
$$
 \min(2n,n+R,2R+T+F).
$$
These are the same counts as for one pool with the extra slope columns available for free.

In units of $N$ the cost at $\theta=p/N$ is linear between the following points, read directly from the minima above. It is zero past $78$.

| $\theta$ | $0$ | $59/2$ | $69/2$ | $39$ | $81/2$ | $48$ | $69$ | $70$ | $78$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| loss divided by $N$ | $116$ | $116$ | $106$ | $106$ | $103$ | $73$ | $10$ | $8$ | $0$ |

The area is $24733/4$. By the prime number theorem $\sum_{p\le x}\log p\sim x$, subdivision into intervals integrates this continuous cost against the weights $(\log p)/N$. Together with (A6) and the small prime bound this proves (A1), since $v_p(d_N)$ is the minimum of the minor valuations.
