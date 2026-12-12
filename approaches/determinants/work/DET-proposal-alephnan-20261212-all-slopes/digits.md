# Local formulas for the moment and contact columns

**Proved here.** We give the physical identity (3), the dyadic estimate (5), and the two odd-prime reductions (10) and (12) used in [arithmetic.md](arithmetic.md). For polynomial inputs the moment evaluation and prime reductions are due to OpenAI, [§2][moments] and [§3][odd]. The two-group calculation develops the [earlier polynomial construction][previous]. The related four-component investigation uses a similar pole at $-1$. Neither manuscript is used as a premise. All needed arguments are given here. We normalize $v_p(p)=1$ and $v_p(0)=+\infty$.

## 1. Rational arrays and the pencil

Use the full matrix [(R1)](rank.md) with fixed $\kappa\in\mathbb Q\setminus\{0\}$, $N$ a positive integer and
$$
 \begin{aligned}
 (n,b,q,g,h,r,k,\ell)&=(63,9,2,7,2,7,-4,8)N,\\
 (A,B,L,H,h_P,h_D)&=(18,18,74,83,-2,6)N .
 \end{aligned}
$$
The two types of rows have respectively only $P$ or only $D$ nonzero. The inputs are
$$
 \begin{aligned}
 P_i&=t^i(1-t)^{h_P+\ell}(1+t)^{-\ell}
                   &&(A\le i<H-h_P),\\
 D_i&=t^i(1-t)^{h_D}
                   &&(B\le i<H-h_D).
 \end{aligned}
$$
These ranges contain $67N,59N$ indices respectively. Each input grows at most as $t^{H-1}$ at infinity. In particular the negative value of $h_P$ is allowed. The only possible finite pole is at $-1$ in $P$, of order at most $\ell$.

For a row $(P,D)$ and $j\ge0$ define
$$
 \begin{aligned}
 M(P,j)&=\int_{-1}^1\int_0^1 \frac{|t| P(t)s^j}{\sqrt{1-t^2}\,(1-ts)}\,ds\,dt,\\
 Z(D,j)&=\int_0^1\int_0^1\frac{D(t)s^j}{1-ts}\,ds\,dt.
 \end{aligned}
$$
Write $M(i,j)$ and $Z(i,j)$ for the monomial inputs $t^i$. On monomials the geometric expansion of $(1-ts)^{-1}$ integrates absolutely since the majorant after integration in $s$ has at worst a logarithm times $(1-|t|)^{-1/2}$ at either endpoint.

For the rational first argument of $M$ we use the finite part at $t=-1$. Integrate on $[-1+\delta,1]$ and keep the constant term as $\delta\downarrow0$. Near $-1$ the density has a convergent Laurent expansion in $1+t$ times $(1+t)^{-1/2}$, so all divergent terms are negative half-integral powers. Subtracting finitely many terms leaves an integrable function. On the negative endpoint neighborhood the kernel $1/(1-ts)$ is holomorphic in $t$ uniformly for $0\le s\le1$. The subtraction there can therefore be performed before or after integrating in $s$. At the other endpoints the preceding absolute integrability estimate suffices. We shall use the same finite part in single integrals.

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
### Polar terms

Put $W^{[d]}(t)=(1+t)^{-d}$ for $d\ge0$, $L_0(t)=-\log(1-t)$, and
$$
 \mathcal B(f)=\int_{-1}^1\frac{\operatorname{sgn}(t)f(t)}{\sqrt{1-t^2}}\,dt,\qquad
 \beta_d=\mathcal B(W^{[d]}),\qquad \gamma_d=\mathcal B(L_0 W^{[d]})=M(W^{[d]},0).
$$
The last identity follows by integrating first in $s$. We have $\beta_0=0$, $\gamma_0=4G$, and writing $m(W^{[d]})=\mathcal B(t W^{[d]})$ gives $m(W^{[d]})=\beta_{d-1}-\beta_d$ for $d\ge1$. Integration by parts on the two intervals gives
$\mathcal B((1-t^2)f'-tf)=-2 f(0)$ for $f=W^{[d]},L_0W^{[d]}$. Indeed at $-1$ the boundary term has zero finite part by its half-integral exponents, and at $1$ even the logarithm times $\sqrt{1-t^2}$ tends to zero. It follows that
$$
 \begin{aligned}
 (2d-1)\beta_d&=(d-1)\beta_{d-1}+2,\\
 (2d-1)\gamma_d&=(d-1)\gamma_{d-1}+\beta_{d-1} \qquad(d\ge1).
 \end{aligned} \tag{P1}
$$
In particular each $\gamma_d$ with $d\ge1$ is rational and independent of the initial $\gamma_0$. Also $tW^{[d]}=W^{[d-1]}-W^{[d]}$ gives
$$
 M(W^{[d]},j)+M(W^{[d]},j-1)=M(W^{[d-1]},j)+m(W^{[d]})/j
 \qquad(d,j\ge1).                                                  \tag{P2}
$$
These equations express each polar moment without a $G$ term. Indeed $M(W^{[0]},j)$ has none when $j\ge1$. The coefficient of $\tfrac32\zeta(2)$ is $[t^j]_0\,tW^{[d]}/\sqrt{1-t^2}$, since these coefficients satisfy (P2) without its last summand, vanish at $j=0$ and agree at $d=0$.

Let $M^0(W^{[d]},j)$ denote the rational array obtained with $\gamma_0$ and the $\zeta(2)$ term set to zero. Extend $M^0$ by linearity using polynomial division and the principal part in the basis $W^{[d]}$, $d\ge1$. Put
$$
 y(t)=t/\sqrt{1-t^2},\qquad a(t)=1/\sqrt{1-t^{-2}},\qquad
 W_j(P)=[t^j]_\infty\,aP,
$$
where $y$ uses the expansion at zero and $a$ that at infinity, with both square roots having constant term one in the corresponding local variable. Polar terms $W^{[d]}$, $d\ge1$, contribute nothing to $W_j$ for $j\ge0$. Thus for the raw columns $b\le j<L$ of (R1), with
$$
 \begin{aligned}
 F_j(x)&=M^0(P,j)+4x W_j(P)-\tfrac32 Z^0(D,j),\\
 C_j&=[t^j]_0(yP-D)+\kappa W_j(P),
 \end{aligned}\tag{3}
$$
we have at $X=G-\kappa\pi^2/16$
$$
              F_j(X)+(\pi^2/4) C_j=M(P,j)-\tfrac32 Z(D,j).
$$
Indeed the $W_j(P)$ terms add to $4G W_j(P)$ and the remaining correction uses $\tfrac32\zeta(2)=\pi^2/4$. The same identity holds after applying the signed forward differences $\sum_{v=0}^q(-1)^v\binom qv f(b+j+v)$, $0\le j<n$, separately to both groups. Hence the column addition preserves every minor retaining all the contact columns. In the valuation estimates $x$ is any integer.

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
For example the successive even increments in the first formula are $m_{z-2}/(zH_z^*)$ and $m_{z-2}=2/(zH_z^*)$. At each odd prime, factorial valuations show that for $z\le H$ the valuations of $c_{z/2}$ at even $z$ and of $H_z^*$ have absolute value $O(1+\log_p H)$, since each power of $p$ contributes at most one to a central binomial valuation. For the monomial entries in (2)–(4), apart from the fixed factor $\kappa$ in (3), we therefore lose $O(1+\log_p H)$ powers per entry, uniformly in $x$. The monomial arrays excluding this fixed factor are integral at odd primes $p>H$.

For $d\ge1$ the useful explicit denominators are
$$
 \begin{aligned}
 \beta_d&=2^{2-d}\sum_{k=0}^{d-1}\binom{d-1}{k}\frac1{2k+1},\\
 \gamma_d&=2^{3-d}\sum_{k=0}^{d-1}\binom{d-1}{k}\frac1{2k+1}
                      \sum_{j=1}^k\frac{(-1)^{k-j}}{2j-1}.
 \end{aligned} \tag{P3}
$$
To see this set $t=(1-u^2)/(1+u^2)$. The transformed measure for $\beta_d$ is $2^{1-d}(1+u^2)^{d-1}\,du$ on $[0,1]$ and its negative on $[1,\infty)$. The constant term at infinity agrees with our finite part. Indeed the growing primitives are odd powers of $u$ at $u=\sqrt{2/\delta-1}$ and have no constant in $\delta$. For $\gamma_d$ insert $-\log(2u^2/(1+u^2))$. Integration by parts against $u^{2k}$ gives $2/(2k+1)$ times the same signed integral of $u^{2k}/(1+u^2)$. The boundary term vanishes at zero and one and has zero finite part at infinity, by expansion in even powers of $1/u$ times an odd power of $u$. Polynomial division gives the inner sum with a factor two, since the remaining arctangent contributes $2\arctan(1)-\arctan(\infty)=0$.

Since $2\ell<H$, at an odd prime $p$ the losses in $\beta_d,\gamma_d$ for $d\le\ell$ are at most $\lfloor\log_p H\rfloor,2\lfloor\log_p H\rfloor$ respectively. Thus (P2) preserves the preceding small-prime estimate and integrality for $p>H$. Polynomial division of $P_i=t^i(1-t)^{h_P+\ell}/(1+t)^\ell$ and its expansion into $W^{[d]}$ use integer coefficients since the denominator is monic. Both the expansion at zero and the expansion at infinity before multiplication by $y$ or $a(t)$ have integral coefficients. Thus the contact entries have no odd-prime denominators except for those of $\kappa$. At the finitely many primes in this denominator the extra loss per entry is bounded by a constant depending on $\kappa$, absorbed in $O_\kappa(1+\log_p H)$. For sufficiently large $N$ all these primes are below $2\sqrt H$.

At two use the sum $S(i,j)=\sum_{k\ge0}m_{i+k}/(j+1+k)$ in $\mathbb Q_2$. The same factorial count gives $v_2(m_u)\ge u+1-\log_2(u+1)$ for $u\ge0$. For $j<H$ the valuation of the $k$th summand is at least
$i+k+1-2\log_2(H+i+k+1)$, tending to infinity. Thus for $P(t)=\sum_{i\ge0}p_i t^i$ with integral Taylor coefficients and order at least $a=O(H)$, the sum $S(P,j)=\sum_i p_i S(i,j)$ converges and has valuation at least $a-O(\log(H+2))$, uniformly. The diagonal and telescoping identities (1) hold again by this convergence. Consequently on monomials
$$
 M^0(i,j)+4x c_{(i-j)/2}
 =S(i,j)+(4x-S(0,0))c_{(i-j)/2}-S(0,1)c_{(j-i-1)/2}.
$$
The two discrepancy factors have valuations bounded below independently of $x\in\mathbb Z$.

The polar terms require an exact cancellation. Define $\mathcal B_2(t^i)=m_{i-1}$ for $i\ge0$, including $m_{-1}=0$, and extend by summation to series with coefficient valuations bounded below by $-O(\log(i+2))$. The bound on $m_i$ justifies the extension and all rearrangements below. By the recurrence of $m_i$, on monomials and hence on these series
$$
              \mathcal B_2((1-t^2)f'-tf)=-2 f(0).
$$
Both $W^{[d]}$ and $L_0W^{[d]}$ are in this class of series. The same proof of (P1) applies, with $\beta_0=0$ and possibly changed $\gamma_0$. Thus $\mathcal B_2(W^{[d]})=\beta_d$ and $\mathcal B_2(L_0W^{[d]})=\gamma_d$ for $d\ge1$. In particular
$S(W^{[d]},0)=\mathcal B_2(L_0W^{[d]})=\gamma_d$.
The diagonal recurrence for $S$ now gives exactly (P2) with $S$ in place of $M$, using $\mathcal B_2(t W^{[d]})=m(W^{[d]})$. By induction in $d,j$ and then linearity, the monomial discrepancy formula extends to
$$
 \begin{aligned}
 M^0(P,j)+4x[t^j]_\infty\frac{P}{\sqrt{1-t^{-2}}}
  =S(P,j)&+(4x-S(0,0))[t^j]_\infty\frac{P}{\sqrt{1-t^{-2}}}\\
          &-S(0,1)[t^j]_0\frac{tP}{\sqrt{1-t^2}}
 \end{aligned} \tag{P4}
$$
for every $P$ under consideration. In fact the first discrepancy is zero on $W^{[d]}$ for $d\ge1$, and the last coefficient obeys precisely the homogeneous recurrence used in §1.

Consider a full-matrix minor deleting $e\le6$ first-component rows and $e$ moment columns. Put $d_0=67N-e$. By (P4) the raw entries of a remaining first-component row decompose as
$$
  (S(P_i,j),0)_{b\le j<L}
  +\sum_{j=b}^{L-1} W_j(P_i) u_j
  +\sum_{j=b}^{L-1} ([t^j]_0 yP_i) v_j .
$$
Here the coordinates are indexed by pairs, each consisting of one moment and one contact. The fixed vectors $u_j,v_j$ are supported on pair $j$ and have entries $(4x-S(0,0),\kappa)$ and $(-S(0,1),1)$ there. Apply to this decomposition the signed forward differences on each group and restrict to the retained columns. These integral linear maps preserve the entry bounds and send each fixed vector to the same vector for every row index $i$.

The $S$ term has entries of valuation at least $i-O(\log(H+2))$. The entries of the fixed vectors have valuation bounded below independently of $N,x$, since $\kappa$ is fixed. As $v_2(c_k)\ge-2k$ for integers $k\ge0$, the valuations of the multipliers of $u_j,v_j$ are respectively at least $j-i-h_P$ and $i-j$. Indeed the polynomial part of $P_i$ has integral coefficients and degree at most $i+h_P$, and the Taylor expansion at zero is integral with order $i$. The second-component rows cost $O(\log(H+2))$ powers each by (3) and the harmonic sums.

Expand multilinearly. Within each vector family a repeated label makes the determinant vanish. If $a_0$ rows use $u_j$, the total valuation of their multipliers is at least
$$
 a_0 b+\binom{a_0}2-a_0(H-h_P)+\binom{a_0+1}2-a_0h_P
       =a_0^2+(b-H)a_0 .
$$
This uses the smallest $j$ and largest row indices available. For the remaining $c=d_0-a_0$ first-component rows, use the smallest row indices and subtract the sum of the largest $c$ integers below $L$ to cover the $v_j$ multipliers. There are at most $c$ such labels, each distinct within that family, and $c\le67N<L$. Up to $O(n\log(H+2))$ the contribution is therefore at least
$$
 c A+\binom c2-cL+\binom{c+1}2=c^2+(A-L)c .
$$
Replacing $c$ by $67N-a_0$ costs $O(N)$ uniformly in $a_0$. Consequently the valuation of each surviving summand is at least
$$
 \begin{aligned}
  2a_0^2-152Na_0+737N^2-O(n\log(H+2))
     &\ge -2151N^2-O(n\log(H+2)) .
 \end{aligned} \tag{5}
$$
Thus the same right-hand bound holds for every permitted minor. The left side is minimized over real $a_0$, with minimum of its quadratic part attained at $38N$.

## 3. First digit for odd primes

Fix $2\sqrt H<p\le H$, $p$ an odd prime not dividing the denominator of $\kappa$, and set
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
In the even row, $z/2$ has low digit $r/2$ or $(p+r)/2$ according to the parity of $r$. The first case uses $(1+X)^z\equiv(1+X^p)^P(1+X)^r$ and $4^p\equiv4\bmod p$, and the second has one carry in the central binomial valuation. For odd $z$ and odd $r$, both $z$ and $c_{(z-1)/2}$ are units. If $z=Pp$ is odd then $c_{(z-1)/2}\equiv\varepsilon c_{(P-1)/2}$ by the same binomial expansion. The ratio $H^*_{z+2}/H_z^*$ propagates that result to even $r>0$ with all step denominators units. Every reduced positive index here is below $p$ since $H<p^2/4$. Since $m_{z-1}=2H_z^*$ for odd $z$ and zero for even $z$, including $z=0$, this proves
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
 j=pJ+a,\quad d=(j-i-1)\bmod p,\quad I=(i+1+d-a)/p-1=\lfloor(i-a)/p\rfloor ,
 \qquad 0\le d,a<p .
$$
Then
$$
 \begin{aligned}
 p^2 M^0(i,j)&\equiv E_d M^0(I,J),\\
 p^2 Z^0(i,j)&\equiv{\bf1}_{i\equiv j\bmod p}\, Z^0(\lfloor i/p\rfloor,J).
 \end{aligned}
 \tag{9}
$$
Indeed in (2) set $k=j-l$. By (7) only $k=mp$ can contribute to the scaled sum. If $i\ge j$, write $i-j=Pp+r$ so $d=p-1-r$, $I=P+J$. The reduced sum is $E_d\sum_{m=1}^J m_{P+m-1}/m$. If $i<j$, write $j-i-1=Pp+r$ so $d=r$, $I=J-P-1$. Now $u=j-i-1$ gives $k-u-1=(m-P-1)p+(p-1-r)$. Thus summands become $E_d m_{m-P-2}/m$ for $P+2\le m\le J$. A possible earlier multiple $m=P+1$ contributes zero by $m_{-1}=0$. Combining with (8) gives (9) including $I=-1$, where $J=P$ and the sum is empty. The second identity follows from $p^m B_i^{(m)}\equiv B_{\lfloor i/p\rfloor}^{(m)}$ for $m=1,2$, since off the diagonal only $p\mid i-j$ can supply a second power in the denominator.

For the primes under consideration, (P3) gives $v_p(\beta_d)\ge-1$ and $v_p(\gamma_d)\ge-2$ for $1\le d\le\ell$. Thus (P2) and (9) show $p^2F_j(x)$ is integral at $p$ for all raw columns. Every contact column is integral at these primes by §2. In what follows, including §4, assume also $p>2\ell$. Then $s_p\ge\ell$ and $\beta_d,\gamma_d$ in this range are integral at $p$.

For $0\le d\le\ell$ put $q_d(t)=t E(t)W^{[d]}(t)$ over $\mathbb F_p$. This is a polynomial of degree $p-d$. For $1\le d\le\ell$ and $0\le j=pJ+a<H$, $0\le a<p$, we have
$$
 p^2 M^0(W^{[d]},j)\equiv [t^a]q_d(t)\, k^+_{J+1}. \tag{P5}
$$
At $j=0$ both sides vanish modulo $p$. At $j\ge1$ the last summand of (P2) disappears after scaling. If $a>0$, the asserted reductions at $j$ and $j-1$ sum to $[t^a]q_{d-1}(t)k^+_{J+1}$ since $(1+t)q_d=q_{d-1}$. At $d=1$ this sum agrees with (9) at $i=0$. If $a=0$, the sum is $[t^{p-1}]q_d(t)k^+_J$. This vanishes for $d>1$, and at $d=1$ equals $\varepsilon k^+_J$, again the value from (9) at $i=0$. This proves (P5) by induction on $d$ and then $j$.

For a row or linear combination of rows over the local integers, abbreviate the inputs by $P,D$. Put $Q=tPE$ over $\mathbb F_p$, a polynomial since $s_p\ge\ell$. For $0\le a<p$ define
$$
 Q_a(w)=\sum_{u\ge0}([t^{up+a}]Q)w^u,\qquad
 D_a(w)=\sum_{u\ge0}([t^{up+a}]D)w^u .
$$
Write $X_j=p^2F_j(x)\bmod p$, $Y_j=C_j\bmod p$ and $\lambda=\varepsilon\kappa$. The residue variable $a$ here and below is an integer, distinct from the Laurent series $a(t)$ of §1. Then
$$
 \begin{aligned}
 X_{pJ+a}&=\sum_{u\ge0}
 \left(M^0(u-1,J)[w^u]Q_a-\tfrac32 Z^0(u,J)[w^u]D_a\right),\\
 Y_{pJ+a}&=\sum_{u\ge0}
 \left(c_{(J-u)/2}+\lambda c_{(u-J-1)/2}\right)[w^u]Q_a-[w^J]D_a .
 \end{aligned}\tag{10}
$$
Indeed (3), (9) and (P5) give the first equation. For a polynomial monomial $t^i$ in $P$ precisely one exponent $i+1+d$ with $0\le d<p$ lies in residue $a$, so its contribution from $t^{i+1}E$ is at a single $u$. A polar term $W^{[d]}$, $d\ge1$, contributes only at $u=0$, where $M^0(-1,J)=k^+_{J+1}$. The $x$ term disappears by odd-prime integrality. For the second equation the two expansions modulo $p$ are
$$
 yP=Q/\sqrt{1-t^{2p}},\qquad
 a(t)P=\varepsilon t^{-p}Q/\sqrt{1-t^{-2p}} .
$$
The first follows from $(1-t^2)^p=1-t^{2p}$ with constant terms fixed. Apply the same identity at infinity with $t^{-1}$ and use $(1-t^{-2})^{s_p}=\varepsilon t^{1-p}E$ for the second.

## 4. Paired columns and the next digit

Use the vector form of (10) with $Q,D$ now denoting the columns of row polynomials. If $a\ge H-2p$, both $Q_a$ and $D_a$ have degree at most two and one respectively, since $\deg Q\le H+p-1$ and $\deg D\le H-1$. Directly from (1)–(2), the first three values of $M^0(u-1,J)$ are $(0,0,2)$ at $J=0$ and $(2,0,-2)$ at $J=1$. The first two of $Z^0(u,J)$ are $(0,1)$ and $(1,-1)$ respectively. Hence
$$
 \begin{aligned}
 V_a&=2[t^{2p+a}]Q-\tfrac32[t^{p+a}]D,\qquad
 U_a=2[t^a]Q-\tfrac32[t^a]D,\\
 X_a&=V_a,\qquad X_{p+a}=U_a-V_a
 \end{aligned}
 \tag{11}
$$
where the corresponding columns exist. The support bounds imply $U_a=0$ for $a<A=B$. The inequality is strict because $D$ can start at $A$.

Assume $p>H/2$ and write $J_*=H-p$. For $\max(b,J_*)\le j<\min(p,L)$ we have
$$
 p F_j(x)\equiv -\sum_{0\le a<J_*}\frac{V_a}{j-a}.
 \tag{12}
$$
To prove this, $|i-j|<p$ for $0\le i<H$, so the initial value in (2) is integral by (4). In the sum in (2), $j-l$ is a unit. By (7) we need $i-l\ge p$ for a nonzero contribution to the reduction after multiplication by $p$. Such $l$ satisfy $l<J_*$ and
$p m_{i-l-1}\equiv2 E_{2p+l-1-i}$.
Conversely for $l<J_*$ every contributing $i$ with $p+l\le i<H$ occurs since $l<j$. Thus the polynomial part of the first term in $V_a$ is accounted for. For each polar term $W^{[d]}$ we have $p M^0(W^{[d]},j)\equiv0$ for $j<p$, by (P2), integrality at $j=0$ and (4) applied to $M^0(0,j)$. Its $q_d$ also has no term of degree $2p+a$. The nonintegral $Z^0(i,j)$ terms require $i=p+a$ with $a<J_*$, where $p Z^0(i,j)\equiv1/(a-j)$ by the harmonic formula. This gives the second term with the displayed sign. Every denominator in (12) is a unit and $pF_j(x)$ is integral at $p$.

## 5. Finite checks

Run `python3 -B digits_check.py | diff -u digits.txt -` with assertions enabled in this directory. The [script](digits_check.py) builds rational arrays by the recurrences, compares the two finite sums (P3), and checks $\mathcal B_2(W^{[d]})$ and (P4) on the individual polar terms through $d=48$. The checks modulo $2^{100}$ use a cut at total degree $128$ in $S$ and the first $128$ nonconstant positions for $\mathcal B_2$. For (P4) the omitted terms have valuations at least $u+1-2\log_2(u+32)$ for $u\ge128$ by the estimate in §2, since the tested labels are at most $31$.

The [transcript](digits.txt) records the odd-prime tests separately by $N$. They use all monomial inputs $0\le i<H$ and polar terms $1\le d\le\ell$ at labels $0\le j<L$, with the finite prime lists in the script. For $p>2\ell$ the tests include the two contact coefficients separately and the unfiltered paired and central identities wherever their labels occur. At $N=6,p=97$ we have the boundary case $s_p=\ell$. At $p\le2\ell$ the polar tests check just the scaled integrality. These are checks of the formulas and supply no asymptotic input.

[moments]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex
[odd]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/odd-primes.tex
[previous]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/digits.md
