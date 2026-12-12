# Local formulas for the two groups

This note proves the formulas used for [common clearing](arithmetic.md).
The moment evaluation, smoothing at two and odd-prime reductions
for the moments are due to OpenAI, [§2][moments] and [§3][odd].
Parts of §§1–4 adapt the [split-row calculation][split]. We give
the proofs, including the additional contact columns. Throughout
$v_p(p)=1$ and $v_p(0)=+\infty$.

## 1. Rational arrays and physical moments

Take positive integers $N$ and use [the rows and columns (R1)](rank.md)
with
$$
 \begin{aligned}
 (n,b,q,g,h,r,k)&=(40,6,0,6,3,6,1)N,\qquad \kappa=\pm4/3,\\
 A=B&=12N,\quad L=46N,\quad H=55N,\quad h_P=4N,\quad h_D=2N .
 \end{aligned}
$$
Each row $(P,D)$ has one component zero. The others run through
$t^i(1-t)^{h_P}$ for $A\le i<H-h_P$ on the first component and
$t^i(1-t)^{h_D}$ for $A\le i<H-h_D$ on the second.
Define
$$
 \begin{aligned}
 M(i,j)&=\int_{-1}^1\int_0^1
     \frac{t^i s^j}{1-ts}\,ds\,\frac{|t|\,dt}{\sqrt{1-t^2}},\\
 Z(i,j)&=\int_0^1\int_0^1\frac{t^i s^j}{1-ts}\,ds\,dt .
 \end{aligned}
$$
Extend these expressions bilinearly to polynomials. For nonnegative
$i,j$ the geometric expansion integrates absolutely since the
majorant after integration in $s$ has at worst a logarithm times
$(1-|t|)^{-1/2}$ at either endpoint.

Write $c_k=4^{-k}\binom{2k}{k}$ for $k$ a nonnegative integer and $c_k=0$ otherwise. Set
$$
 m_i=\int_{-1}^1 t^i |t| (1-t^2)^{-1/2}\,dt,\qquad m_{-1}=0.
$$
For nonnegative $i$, odd moments vanish and $m_{2j}=2/((2j+1)c_j)$ by integration by parts, which gives $(i+1)m_i=i m_{i-2}$ for $i\ge1$. Consequently
$$
 M(i,j)=\sum_{u\ge0}\frac{m_{i+u}}{j+1+u},\qquad
 M(i,j)-M(i+1,j+1)=\frac{m_i}{j+1}.
$$
The boundaries $K_d^-=M(d,0)$ and $K_d^+=M(0,d)$ satisfy
$$
 \begin{aligned}
 dK_d^-&=(d-1)K_{d-2}^-+m_{d-2}+m_{d-1} &&(d\ge1),\\
 (d-1)K_d^+&=(d-2)K_{d-2}^++2/(d-1) &&(d\ge2),
 \end{aligned}
 \tag{1}
$$
where a term with zero multiplier is dropped. In the first equation the difference of the two summands at $u$ equals $m_{d+u-2}-m_{d+u}$. In the second, pairing summand $u-2$ of $K_d^+$ with summand $u$ of $K_{d-2}^+$ for $u\ge2$ gives $m_{u-2}-m_u$. The two omitted terms contribute $-2(d-2)/(d-1)$. In both cases the tail moments go to zero.

Integrating first in $s$, pairing the two signs of $t$ and setting $t=\sin\theta$ gives
$$
 K_0^-=K_0^+=\int_0^{\pi/2}\log\frac{1+\sin\theta}{1-\sin\theta}\,d\theta
 =-4\int_0^1\frac{\log u}{1+u^2}\,du=4G.
$$
Here $u=\tan(\pi/4-\theta/2)$, and the last series is absolutely summable after integration. The other initial value is
$$
 K_1^+=\sum_{k\ge1}\frac1{2k^2c_k}=\frac{\pi^2}{4}=\frac32\zeta(2).
$$
Indeed the power series with these coefficients on $x^{2k}$ solves $(1-x^2)y''-xy'=2$ with zero initial data, so equals $(\arcsin x)^2$ for $0\le x<1$. Pass to $x=1$ by monotone convergence. The last equality is Euler's Basel identity, also immediate by Parseval for $x$ on $(-\pi,\pi)$ with sine coefficients $2(-1)^{k+1}/k$.

Define $k_d^\pm$ using (1) with $k_0^\pm=k_1^+=0$, and let $M^0(i,j)$ be the rational array from these boundary values and the diagonal recurrence. More explicitly,
$$
 M^0(i,j)=
 \begin{cases}
 k_{i-j}^-&i\ge j,\\
 k_{j-i}^+&i<j
 \end{cases}
 \ \ -\sum_{0\le l<\min(i,j)}\frac{m_{i-l-1}}{j-l}.
 \tag{2}
$$
We use $M^0(-1,j)=k^+_{j+1}$ by convention. With $B_i^{(d)}=\sum_{l=1}^i l^{-d}$ put
$$
 Z^0(i,j)=
 \begin{cases}
  -B_i^{(2)}&i=j,\\
  (B_i^{(1)}-B_j^{(1)})/(i-j)&i\ne j .
 \end{cases}
$$
The homogeneous solutions of (1) propagate the two independent initial values along the diagonals. Partial fractions give the $Z$ identity from the sum of $1/((i+u+1)(j+u+1))$ over $u\ge0$. Thus
$$
 \begin{aligned}
 M(i,j)&=M^0(i,j)+4G c_{(i-j)/2}+\tfrac32\zeta(2)c_{(j-i-1)/2},\\
 Z(i,j)&=Z^0(i,j)+{\bf1}_{i=j}\zeta(2).
 \end{aligned}
$$
Write $y(t)=t/\sqrt{1-t^2}$ at zero,
$a(t)=1/\sqrt{1-t^{-2}}$ at infinity, with each root having
constant term one, and $W_j(P)=[t^j]aP$. For $b\le j<L$ the
moment and contact entries on a row are
$$
 \begin{aligned}
 F_j(x)&=M^0(P,j)+4x W_j(P)-\tfrac32 Z^0(D,j),\\
 C_j&=[t^j]\bigl(yP-D\bigr)+\kappa W_j(P).
 \end{aligned}\tag{3}
$$
At $X=G-\kappa\pi^2/16$ the equations above yield
$$
 F_j(X)+(\pi^2/4) C_j=M(P,j)-\tfrac32 Z(D,j).
$$
This column addition preserves every minor retaining all the
contact columns. In the valuation estimates $x$ is any integer.

## 2. Small primes and the dyadic estimate

For $z\ge0$ define
$$
 H_z^*=\begin{cases}c_{z/2}&z\text{ even},\\ 1/(z c_{(z-1)/2})&z\text{ odd}.\end{cases}
$$
In each parity $H^*_{z+2}/H^*_z=(z+1)/(z+2)$. Dividing (1) by the homogeneous factors gives
$$
 \frac{k^-_u}{H^*_u}=
 \begin{cases}
 \displaystyle\sum_{0<z\le u,\ z\text{ even}}\frac{2}{(zH^*_z)^2}&u\text{ even},\\
 \displaystyle\sum_{0<z\le u,\ z\text{ odd}}\frac2z&u\text{ odd},
 \end{cases}\qquad
 \frac{k^+_{u+1}}{H^*_u}=\sum_{\substack{0<z\le u\\z\equiv u\bmod 2}}\frac2{z^2H_z^*}.
 \tag{4}
$$
For example the successive even increments in the first formula are $m_{z-2}/(zH_z^*)$ and $m_{z-2}=2/(zH_z^*)$. At each odd prime, factorial valuations show that for $z\le H$ the valuations of $c_{z/2}$ at even $z$ and of $H_z^*$ have absolute value $O(1+\log_p H)$, since each power of $p$ contributes at most one to a central binomial valuation. Equations (2)–(4) therefore lose $O(1+\log_p H)$ powers per entry, uniformly in $x$. At odd primes $p>H$ all entries are integral.

At two use the sum $S(i,j)=\sum_{k\ge0}m_{i+k}/(j+1+k)$ in $\mathbb Q_2$. The same factorial count gives $v_2(m_u)\ge u+1-\log_2(u+1)$ for $u\ge0$. For $i,j<H$, the valuation of the $k$th summand is at least
$i+k+1-2\log_2(H+k)$, tending to infinity and bounded below by $i-O(\log(H+2))$ uniformly. The diagonal and telescoping identities (1) hold again by this convergence. Therefore
$$
 M^0(i,j)+4x c_{(i-j)/2}
 =S(i,j)+(4x-S(0,0))c_{(i-j)/2}-S(0,1)c_{(j-i-1)/2}.
$$
The two discrepancy factors have valuations bounded below independently of $x\in\mathbb Z$.

Consider a full-matrix minor with $e\le6$ first-component rows
and $e$ moment columns deleted, and put $d_0=39N-e$.
For a remaining first-component row with
$P_i=t^i(1-t)^{h_P}$ decompose the row as
$$
 (S(P_i,j),0)_{b\le j<L}
   +\sum_{j=b}^{L-1} W_j(P_i) u_j
   +\sum_{j=b}^{L-1} ([t^j]yP_i) v_j .
$$
Here the first term lists entries by pairs of a moment and a contact.
The fixed vectors $u_j,v_j$ are supported on that same pair $j$
and have entries $(4x-S(0,0),\kappa)$ and $(-S(0,1),1)$,
respectively. Restrict the vectors to the retained columns.
The $S$ term has entries of valuation at least $i-O(\log(H+2))$.
Since $v_2(c_k)\ge-2k$ for integers $k\ge0$, the two multipliers
have valuations at least $j-i-h_P$ and $i-j$, respectively.
Every second-component row costs $O(\log(H+2))$ powers by (3) and
the harmonic sums.

Expand multilinearly. Within each of the two families $u_j,v_j$
a repeated label makes the determinant vanish. If $a_0$ rows
use $u_j$, their multipliers have total valuation at least
$$
 a_0 b+\binom{a_0}2-a_0(H-h_P)+\binom{a_0+1}2-a_0h_P
       =a_0^2+(b-H)a_0 .
$$
This uses the smallest available $j$ and largest available row
indices. Write $c=d_0-a_0$. For the remaining $c$ rows of the
first component use the smallest available row indices and
subtract the sum of the largest $c$ labels below $L$ to cover
all the $v_j$ multipliers. Up to $O(n\log(H+2))$, this gives
$$
 c A+\binom c2-cL+\binom{c+1}2=c^2+(A-L)c .
$$
Replacing $c$ by $39N-a_0$ costs $O(N)$, uniformly since $e\le6$.
The resulting valuation bound is
$$
 \begin{aligned}
 2a_0^2-93Na_0+195N^2-O(n\log(H+2))
 \ \ge\ -\frac{7089}{8}N^2-O(n\log(H+2)).
 \end{aligned}\tag{5}
$$

## 3. First digit for odd primes

Fix $2\sqrt H<p\le H$, $p$ an odd prime, and set
$$
 s_p=(p-1)/2,\quad \varepsilon=(-1)^{s_p},\quad
 E(t)=(1-t^2)^{s_p}=\sum_{r=0}^{p-1} E_rt^r \quad\text{over }\mathbb F_p.
$$
On this index range $E_r\equiv c_{r/2}$ since $s_p\equiv-1/2\bmod p$, and $E_{p-1-r}=\varepsilon E_r$ by reversal. All congruences in this section include integrality of the displayed sides at $p$.

For $0\le z<H$ write $z=Pp+r$ with $0\le r<p$. The next table follows from base-$p$ digits.
$$
\begin{array}{c|cc}
 &r\text{ even}&r\text{ odd}\\ \hline
 z\text{ even}&H_z^*\equiv E_r H_P^*&v_p(H_z^*)=1\\
 z\text{ odd}&pH_z^*\equiv\varepsilon E_r H_P^*&v_p(H_z^*)=0
\end{array}
\tag{6}
$$
In the even row, $z/2$ has low digit $r/2$ or $(p+r)/2$ according to the parity of $r$. The first case uses $(1+X)^z\equiv(1+X^p)^P(1+X)^r$, and the second has one carry in the central binomial valuation. For odd $z$ and odd $r$, both $z$ and $c_{(z-1)/2}$ are units. If $z=Pp$ is odd then $c_{(z-1)/2}\equiv\varepsilon c_{(P-1)/2}$ by the same binomial expansion. The ratio $H^*_{z+2}/H_z^*$ propagates that result to even $r>0$ with all step denominators units. Every reduced positive index here is below $p$ since $H<p^2/4$. Since $m_{z-1}=2H_z^*$ for odd $z$ and zero for even $z$, including $z=0$, this proves
$$
 p m_{z-1}\equiv E_{p-1-r}m_{P-1}.
 \tag{7}
$$

With the same decomposition $u=Pp+r$ we claim
$$
 p^2 k^-_u\equiv E_{p-1-r} k^-_P,\qquad
 p^2 k^+_{u+1}\equiv E_r k^+_{P+1}.
 \tag{8}
$$
For odd $u$ multiply the prefactors $H_u^*$ in (4) by $p$ and the inner sums by $p$. In the odd sums only $z=mp$ can survive, where $m$ is odd. The respective summands reduce to $2/m$ and $2/(m^2\varepsilon H_m^*)$ by (6). Using (6) for the prefactor yields (8), since its reduction vanishes at odd $r$. For even $u$ multiply only the sums by $p^2$. In the $k^+$ sum, (6) leaves just the multiples $mp$ with $m$ even, contributing $2/(m^2H_m^*)$.

In the remaining $k^-$ sum the numbers $p/(zH_z^*)$ are integral for positive even $z$. When $r$ is odd the prefactor kills the reduction. Otherwise $P$ is even and (6) leaves precisely the complete blocks
$$
 z=mp-\lambda,\quad m=2,4,\ldots,P,\quad \lambda=0,2,\ldots,p-1.
$$
Indeed each block includes its terminal multiple $mp$ and every even $z$ with odd residue just below that multiple. The next block starts at $(P+1)p+1$. Starting at $mp$ and stepping down by two multiplies $p/(zH_z^*)$ by $(z-1)/(z-2)$ per step, giving
$$
 \frac p{(mp-\lambda)H^*_{mp-\lambda}}\equiv\frac{c_{\lambda/2}}{m H_m^*}.
$$
The sum of the squared numerators over one block is
$\sum_{j=0}^{s_p}c_j^2\equiv\binom{2s_p}{s_p}\equiv\varepsilon$ by the binomial convolution. Multiplying by $H_u^*\equiv E_r H_P^*$ proves the remaining case of (8).

For $0\le i,j<H$ put
$$
 j=pJ+\ell,\quad d=(j-i-1)\bmod p,\quad I=(i+1+d-\ell)/p-1=\lfloor(i-\ell)/p\rfloor ,
 \qquad 0\le d,\ell<p .
$$
Then
$$
 \begin{aligned}
 p^2 M^0(i,j)&\equiv E_d M^0(I,J),\\
 p^2 Z^0(i,j)&\equiv{\bf1}_{i\equiv j\bmod p}\, Z^0(\lfloor i/p\rfloor,J).
 \end{aligned}
 \tag{9}
$$
Indeed in (2) set $k=j-l$. By (7) only $k=mp$ can contribute to the scaled sum. If $i\ge j$, write $i-j=Pp+r$ so $d=p-1-r$, $I=P+J$. The reduced sum is $E_d\sum_{m=1}^J m_{P+m-1}/m$. If $i<j$, write $j-i-1=Pp+r$ so $d=r$, $I=J-P-1$. Now $u=j-i-1$ gives $k-u-1=(m-P-1)p+(p-1-r)$. Thus summands become $E_d m_{m-P-2}/m$ for $P+2\le m\le J$. A possible earlier multiple $m=P+1$ contributes zero by $m_{-1}=0$. Combining with (8) gives (9) including $I=-1$, where $J=P$ and the sum is empty. The second identity follows from $p^a B_i^{(a)}\equiv B_{\lfloor i/p\rfloor}^{(a)}$ for $a=1,2$, since off the diagonal only $p\mid i-j$ can supply a second power in the denominator.

For any row or linear combination of rows over $\mathbb F_p$ put
$Q=tPE$. In this local calculation $Q$ denotes that polynomial,
and $w$ is a new variable. Define for $0\le\ell<p$
$$
 Q_\ell(w)=\sum_{u\ge0}([t^{up+\ell}]Q)w^u,\qquad
 D_\ell(w)=\sum_{u\ge0}([t^{up+\ell}]D)w^u .
$$
Write $X_j=p^2F_j(x)\bmod p$, $Y_j=C_j\bmod p$ and
$\lambda=\varepsilon\kappa$. Then
$$
 \begin{aligned}
 X_{pJ+\ell}&=\sum_{u\ge0}
 \left( M^0(u-1,J)[w^u]Q_\ell-\tfrac32 Z^0(u,J)[w^u]D_\ell\right),\\
 Y_{pJ+\ell}&=\sum_{u\ge0}
 (c_{(J-u)/2}+\lambda c_{(u-J-1)/2})[w^u]Q_\ell-[w^J]D_\ell .
 \end{aligned}\tag{10}
$$
Indeed (3) and (9) give the first equation. Each coefficient of $P$
contributes to just one index $u$ for that $\ell$ since $E$ has
degree $p-1$, and the $x$ term disappears modulo $p$. For the second
equation the two expansions modulo $p$ are
$$
 yP=Q/\sqrt{1-t^{2p}},\qquad
 aP=\varepsilon t^{-p}Q/\sqrt{1-t^{-2p}} .
$$
The first identity follows from $(1-t^2)^p=1-t^{2p}$ with the
constant terms fixed. Apply the same identity at infinity with
$t^{-1}$ and use $(1-t^{-2})^{s_p}=\varepsilon t^{1-p}E$.

## 4. Paired columns and the next digit

Use the vector form of (10) with $Q,D$ now denoting the columns of row polynomials. If $\ell\ge H-2p$, both $Q_\ell$ and $D_\ell$ have degree at most two and one respectively, since $\deg Q\le H+p-1$ and $\deg D\le H-1$. Directly from (1)–(2), the first three values of $M^0(u-1,J)$ are $(0,0,2)$ at $J=0$ and $(2,0,-2)$ at $J=1$. The first two of $Z^0(u,J)$ are $(0,1)$ and $(1,-1)$ respectively. Hence
$$
 \begin{aligned}
 V_\ell&=2[t^{2p+\ell}]Q-\tfrac32[t^{p+\ell}]D,\qquad
 U_\ell=2[t^\ell]Q-\tfrac32[t^\ell]D,\\
 X_\ell&=V_\ell,\qquad X_{p+\ell}=U_\ell-V_\ell
 \end{aligned}
 \tag{11}
$$
where the corresponding columns exist. For $\ell<A$ we have
$U_\ell=0$. This strict inequality matters because $D$ may start
at $A$. For such $\ell$ with $\ell\ge H-2p$,
$$
 Y_\ell=\lambda[w]Q_\ell,\qquad
 Y_{p+\ell}=[w]Q_\ell+\lambda[w^2]Q_\ell-[w]D_\ell .
$$
Thus when $\lambda=4/3$ and both indices occur,
$$
 X_\ell=-X_{p+\ell}=\tfrac32\left(Y_{p+\ell}-Y_\ell/\lambda\right).
 \tag{11a}
$$

Assume $p>H/2$ and write $J_*=H-p$. For $\max(b,J_*)\le j<\min(p,L)$ we have
$$
 p F_j(x)\equiv -\sum_{0\le\ell<J_*}\frac{V_\ell}{j-\ell}.
 \tag{12}
$$
To prove this, $|i-j|<p$ for $0\le i<H$, so the initial value in (2) is integral by (4). In the sum in (2), $j-l$ is a unit. By (7) we need $i-l\ge p$ for a nonzero contribution to the reduction after multiplication by $p$. Such $l$ satisfy $l<J_*$ and
$p m_{i-l-1}\equiv2 E_{2p+l-1-i}$.
Conversely for $l<J_*$ every contributing $i$ with $p+l\le i<H$ occurs since $l<j$. Thus the first term of $V_\ell$ is accounted for. The nonintegral $Z^0(i,j)$ terms require $i=p+\ell$ with $\ell<J_*$, where $p Z^0(i,j)\equiv1/(\ell-j)$ by the harmonic formula. This gives the second term with the displayed sign. Every denominator in (12) is a unit and $pF_j(x)$ is integral at $p$.

[moments]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex
[odd]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/odd-primes.tex
[split]: https://github.com/alephnan/CatalanTranscendence/blob/bf47867f7d1c5a27619ccf979d7375ac71213bed/approaches/determinants/work/DET-proposal-alephnan-20261212-joint/digits.md
