# Arithmetic of the mixed moments

This note proves the local formulas used in [arithmetic.md](arithmetic.md) and [corank.md](corank.md). The moment evaluation, smoothing at two and the two odd-prime reductions are due to OpenAI, [§2][moments] and [§3][odd]. We give the arguments for our polynomial family, including valuations uniform in the integer substituted for $X$. Throughout, $v_p(p)=1$, $v_p(0)=+\infty$.

## 1. Rational arrays and the pencil

Use $n,b,q,g,h,\kappa,L,C,H,A_0,h_P,h_D$ from [the proof, §2](proof.md), with $n\ge1$, $b,q,g,h\ge0$ integral, $2g<n$ and $0\le\kappa\le\min(g,h)$ integral. In this note $(P_i,D_i)$ denotes the **split** row pair at label $i$, including its range, unless otherwise specified. Each $P_i$ has support in $[A_0,H-1]$ and each $D_i$ in $[A_0+1,H-1]$. Let $M(i,j)$ and $Z(i,j)$ denote the two double integrals in §2 with the polynomials replaced by $t^i,s^j$, omitting the factor $-3/2$ from $Z$. We extend each bilinearly to polynomial arguments. The geometric expansion of $(1-ts)^{-1}$ integrates absolutely since the majorant after integration in $s$ has at worst a logarithm times $(1-|t|)^{-1/2}$ at either endpoint.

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
At $j<L$ the $\zeta(2)$ terms cancel by
$tP_i/\sqrt{1-t^2}\equiv D_i\bmod t^L$ from §2. Hence the raw columns with parameter $x$ are
$$
 F_j(x)_i=\sum_a[t^a]P_i\left(M^0(a,j)+4x c_{(a-j)/2}\right)
 -\tfrac32\sum_a[t^a]D_i Z^0(a,j).
 \tag{3}
$$
Taking $q$ forward differences with signs $(-1)^v\binom qv$ at $j=b,\ldots,b+n-1$ recovers exactly $\widehat{\mathcal A}(x)$ on the split rows, or $\mathcal A(x)$ on the base rows, with rational coefficients and the slope in the main proof. In what follows $x$ is any integer.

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

Write $d_0=n-g-\kappa$ for the number of first-range rows. There $P_i=t^i(1-t)^{h_P}$ for $A_0\le i<A_0+d_0=C-\kappa$.
Expand each such raw row into terms of three types.

* The $S$ term has entries of valuation at least $i-O(\log(H+2))$.
* The discrepancy multiplied by $4x-S(0,0)$ has valuation at least $j-i-h_P-O(1)$ in column $j$, using $v_2(c_{(a-j)/2})\ge j-a$ for $a\ge j$.
* The other terms are linear combinations of fixed row vectors $V_r$,
  $0\le r<L$, with multipliers $[t^r]D_i$. Indeed contact changes
  the $S(0,1)$ term to $-S(0,1)[t^j]D_i$. The map extending the
  coefficients of $D_i$ at $L$ uses the same integer matrix for all
  these rows. Thus $V_r$ consists of the row supported at $j=r$
  with entry $-S(0,1)$ and a combination of $Z^0$ rows with
  coefficients in $\tfrac12\mathbb Z$. Each entry has valuation
  at least $-O(\log(H+2))$. The scalar $[t^r]D_i$ has valuation
  at least $i-r$ by contact and the same bound on $c$.

Second-range rows use only $Z^0$ with half-integral coefficients
and cost $O(\log(H+2))$ per row. In a raw minor with at most two
deletions let $a$ rows use the second type in the expansion. When
expanding by these rows the $a$ selected columns have distinct
indices $j\ge b$. The $a$ row indices are bounded in sum by the
sum of the $a$ largest indices below $C-\kappa$. Hence the second
type gives at least
$$
 ab+\binom a2-a(C-\kappa)+\binom{a+1}2-a h_P-O(n)
  =a^2+(b-H)a-O(n).
$$
The remaining first-range rows contribute the sum of their indices
$i$ minus the sum of the indices $r$ selected in the third type,
up to $O(n\log(H+2))$. Repeated $r$ makes the determinant zero.
There are $d_0-a$ remaining first-range rows up to two omissions,
and at most $d_0-a$ distinct indices $0\le r<L$. Using the lowest
$i$ and highest $r$, the contribution is therefore at least
$$
 (d_0-a)A_0+\binom{d_0-a}2-(d_0-a)L+\binom{d_0-a+1}2
       -O(n\log(H+2))
$$
on the fixed design of the proof, where $H=O(n)$. For the full
minor bound we minimize the resulting quadratic over real $a$.
The valuation is at least
$$
 \begin{aligned}
 &a^2+(b-H)a+(d_0-a)^2+(A_0-L)(d_0-a)-O(n\log(H+2))\\
 &\qquad\ge d_0(g-\kappa)-\frac{(n+H-b-2\kappa)^2}{8}
                      -O(n\log(H+2)).
 \end{aligned} \tag{5}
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

For each row, or linear combination of rows, abbreviate $P=P_i$, $D=D_i$, and put $Q=tPE$ over $\mathbb F_p$. For $0\le\ell<p$ define
$$
 Q_\ell(y)=\sum_{u\ge0}([t^{up+\ell}]Q)y^u,\qquad
 D_\ell(y)=\sum_{u\ge0}([t^{up+\ell}]D)y^u .
$$
Writing $X_j=p^2F_j(x)\bmod p$ and suppressing row indices, (3) and (9) now give
$$
 X_{pJ+\ell}=\sum_{u\ge0}
 \left( M^0(u-1,J)[y^u]Q_\ell-\tfrac32 Z^0(u,J)[y^u]D_\ell\right).
 \tag{10}
$$
Each coefficient of $P$ contributes to just one $u$ since $E$ has degree $p-1$. The $x$ term disappears modulo $p$ by odd-prime integrality. Only the indicated finite polynomial supports contribute.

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
where the corresponding columns exist. The support bounds imply $U_\ell=0$ for $\ell\le A_0$.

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
