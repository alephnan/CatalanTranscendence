# Prime digits and two families of row relations

Use the rational arrays of [the main proof](proof.md). This note proves the reduction needed for the [shift theorem](algebra.md) and gives a direct joint minor saving on two ranges of primes. The digit calculation follows [OpenAI §3][oai] and [Litsey v7 §3][lit]. The corank argument uses the split row description of [the joint kernel proposal][prev]. Litsey v7 §4 already has scalar corank estimates on these intervals and on further intervals. Here one construction gives the two savings for the full two-block pool.

## 1. A common digit map

Let $2\sqrt H<p\le H$ be an odd prime. All reductions in this section are at $p$. Write
$$
 d=(p-1)/2,\qquad \epsilon=(-1)^d,\qquad
 E(t)=(1-t^2)^d,\quad E_\rho=[t^\rho]E .
$$
Take $c_i=0$ unless $i$ is nonnegative and even. For $0\le\rho<p$, $E_\rho=c_\rho$ modulo $p$, by the binomial theorem, and $E_{p-1-\rho}=\epsilon E_\rho$. For a row pair $(P,D)$ set $Q=tE P$. In the raw column $j=pJ+l$, $0\le l<p$, the entries $p^2 B^0_j,A^0_j$ are integral at $p$, with
$$
 \begin{aligned}
 p^2 B^0_j &\equiv \sum_{u\ge0}\left(
      M^0(u-1,J)[t^{pu+l}]Q-\tfrac32 Z^0(u,J)[t^{pu+l}]D\right),\\
 A^0_j &\equiv 4\epsilon\sum_{u\ge0} c_{u-1-J}[t^{pu+l}]Q .
 \end{aligned}\tag{D1}
$$
Use $M^0(-1,J)=k^+_{J+1}$. For the second formula use
$(1-t^2)^{-1/2}=E(t)(1-t^{2p})^{-1/2}$
and reflect $E_\rho$. We give the details for the first formula so the algebraic conclusions need no hypothesis on the earlier packages.

For $z\ge0$ set $h_z=c_z$ at even $z$ and $h_z=1/(z c_{z-1})$ at odd $z$. The step ratio $h_{z+2}/h_z=(z+1)/(z+2)$ holds in both parities. From the recursions of the main proof,
$$
 \frac{k^-_u}{h_u}=
 \begin{cases}
 \sum_z 2/(z h_z)^2 & u\ {\rm even},\\
 \sum_z 2/z & u\ {\rm odd},
 \end{cases}
 \qquad
 \frac{k^+_{u+1}}{h_u}=\sum_z 2/(z^2 h_z).
 \tag{D2}
$$
All sums use $0<z\le u$ of the parity of $u$. For $z=ap+\rho<H$ the even $z$ case gives
$h_z\equiv E_\rho h_a$ at even $\rho$, and $v_p(h_z)=1$ at odd $\rho$, by the binomial theorem modulo $p$ and the single carry in the factorial quotient. For odd $z$ and odd $\rho$, $h_z$ is a unit by its definition. At odd $z$ and even $\rho$ we have $p h_z\equiv\epsilon E_\rho h_a$. Start at $ap$ using $c_{ap-1}\equiv\epsilon c_{a-1}$ and step by two.

For $u=ap+\rho$ these rules give integral left sides in
$$
 p m_{u-1}\equiv E_{p-1-\rho}m_{a-1},\quad
 p^2 k^-_u\equiv E_{p-1-\rho}k^-_a,\quad
 p^2 k^+_{u+1}\equiv E_\rho k^+_{a+1}.
 \tag{D3}
$$
Indeed $m_{u-1}=2 h_u$ for odd $u$ and is zero otherwise. At odd $u$ use one $p$ on $h_u$ and one in the sums. Only $z=jp$ contributes there, giving $2/j$ and $2/(j^2\epsilon h_j)$ respectively. At even $u$ use both powers in the sums. For the plus sum only $jp$ contributes, by $2/(j^2 h_j)$. In the minus sum $p/(z h_z)$ is integral, so odd $\rho$ kills the result through $h_u$. At even $\rho$ the contributing blocks are $z=jp-i$ with $j=2,4,\ldots,a$ and $i=0,2,\ldots,p-1$. At $jp$ the factor $p/(z h_z)$ reduces to $1/(j h_j)$ and decrementing $z$ by two multiplies it by $(z-1)/(z-2)$. Thus the block contributes $2\sum_{i=0}^{p-1} E_i^2/(j h_j)^2$. The numerator sum without the factor two is $\binom{2d}d\equiv\epsilon$.

For a monomial $t^i$, write $I=\lfloor(i-l)/p\rfloor$ and $r=(j-i-1)\bmod p$ in $[0,p)$. Then
$$
 p^2 M^0(i,j)\equiv E_r M^0(I,J),\qquad
 p^2 Z^0(i,j)\equiv{\bf1}_{i\equiv j\bmod p}Z^0(\lfloor i/p\rfloor,J).
$$
For the first assertion use (D3). In the subtracted sum in $M^0$, only denominators $j-a=kp$ can contribute. At $i\ge j$ write $i-j=bp+\rho$ locally. This sum reduces to $E_r\sum_{k=1}^J m_{b+k-1}/k$. At $i<j$ write $j-i-1=bp+\rho$. It reduces to $E_r\sum_{k=b+2}^J m_{k-b-2}/k$, since the possible term $k=b+1$ has zero reduction. This covers $I=-1$. For the second assertion use $p^v H_i^{(v)}\equiv H_{\lfloor i/p\rfloor}^{(v)}$ for $v=1,2$ in the harmonic formulas. Finally $i+1+r=p(I+1)+l$, which gives (D1).

## 2. A split construction on two prime intervals

Let $k=2$ on $64/3<p/N\le53/2$, and $k=3$ on $16<p/N\le53/3$. Take $N$ large enough for §1. For each integer
$$
  \max(L,A_0+kp+1)\le r<\min(H,b+(k+1)p)
  \tag{D4}
$$
use the following $k+1$ row pairs over $\mathbb F_p$. The first is $(0,t^r)$. For $1\le j\le k$ take
$$
 P=t^{r-jp-1}(1-t^2)^{(p+1)/2},\qquad
 D=t^{r-jp}\left[\sqrt{1-t^{2p}}\right]_{\le jp}.
$$
They satisfy the support and contact conditions of the main proof. In detail the degree of $P$ is $r-(j-1)p<H$, the order at zero is at least $A_0$, and it has the required factor $(1-t)^h$. Also $tP/\sqrt{1-t^2}=t^{r-jp}\sqrt{1-t^{2p}}$ in this field. The truncation removes only degrees above $r\ge L$. We will impose the missing factor $(1-t)^h$ in $D$ after taking linear combinations.

Here $Q=t^{r-jp}(1-t^{2p})$ for $j>0$. Both $Q$ and $D$ use only the residue $r\bmod p$. In (D1) at most $k$ raw columns meet that residue. In fact $r\ge L$ and $r-(k+1)p<b$. Therefore for each $r$ we can choose a nonzero combination killing every raw constant column. We use the right side of (D1) as a linear functional on these candidate pairs before imposing the endpoint condition. The pairs within one $r$ are independent by the lowest degrees in $Q$ and the first pure $D$ term. Distinct $r$ have distinct residues because $H-L=8N<p$. Thus these chosen combinations are independent.

Imposing the factor $(1-t)^h$ on $D$ costs at most $h$ dimensions in total. By the split row description the resulting pairs are actual row combinations. The filtered constant columns are killed as well. All slope columns vanish modulo $p$ after scaling by $p^2$. Hence the left kernel of $p^2[B\ A]$ modulo $p$ has dimension at least
$$
 c_{N,p}=\left(\min(H,b+(k+1)p)-\max(L,A_0+kp+1)-h\right)_+ .
 \tag{D5}
$$
Every joint maximal minor has valuation at least $-2n+c_{N,p}$, by lifting a basis change on rows that sets this many rows to zero modulo $p$.

For $\theta=p/N$ the bound is $N$ times the following linear interpolation up to a bounded error. Set it to zero off the two ranges.

| $k$ | Breakpoints | Values | Area |
| --- | --- | --- | --- |
| 2 | $64/3,23,24,53/2$ | $0,5,5,0$ | $185/12$ |
| 3 | $16,69/4,53/3$ | $0,5/4,0$ | $25/24$ |

The total area is $395/24$. The prime number theorem $\sum_{p\le x}\log p\sim x$ and step-function approximation give $\sum_p c_{N,p}\log p=(395/24+o(1))N^2$. This is a gain against charging $2n$ on the two ranges, as in [the joint kernel proof][prev]. It cannot be added to a separate corank saving on the same primes.

[oai]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf
[lit]: https://hexagonmath.org/pdf/2610.00187v7#page=11
[prev]: https://github.com/alephnan/CatalanTranscendence/blob/2f58bf74326546b7a1613616328ebd399a87bd6f/approaches/determinants/work/DET-proposal-alephnan-20261212-companion/arithmetic.md
