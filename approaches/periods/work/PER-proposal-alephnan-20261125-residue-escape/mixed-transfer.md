# A contact bound uniform in the auxiliary degree

Let $F(z)=\sum_{j\ge0}(-z)^j/(2j+1)^2$, with its principal continuation through $z=1$ on $\mathbb C\setminus(-\infty,-1]$. Put $f(u)=F(u/(2-u))$, $y=u-1$, and $G=f(1)$. Let $P\in\mathbb C[y,X]$ have bidegree at most $(n,m)$, coefficient maximum $H$, endpoint $W(X)=P(0,X)$ and $P(u-1,f(u))=O(u^M)$. Write $N_*=n+2m$.

**Theorem.** For $0<M/N_*\le\sqrt 2$ one has
$$
 |W(G)|\le(n+1)(m+1)H\exp[-M^2/(2N_*)].                                      \tag{1}
$$
If $M/N_*\to0$ and $R_*=M^2/N_*\to\infty$, there is an absolute constant $K$ such that
$$
 |W(G)|\le K(1+R_*)^2 H\exp\{-R_*/2+O(R_*(M/N_*)^2)\}.                     \tag{2}
$$
In particular the leading gain is $M^2/(2n)$ when $m=o(n)$, even for $m\gg M^2/n$ and $M^2/n=o(\log n)$. The leading $1/2$ in this general statement is attained in the scalar homogeneous comparison in [PR 59, transfer theorem and scalar comparison, at submitted head 18a70ba](https://github.com/alephnan/CatalanTranscendence/blob/18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29/approaches/periods/work/PER-proposal-alephnan-20261125-short-lifts/transfer.md).

## Bounds on the two boundary pieces

For $\Re z\ge0$ the integral
$$
 F(z)=\int_0^1\!\int_0^1 \frac{ds\,dt}{1+z s^2t^2}
$$
follows first by summing the Taylor series and then by continuation. In particular $|F(z)|\le1$. With $x=\Re z$, restricting the integral to $1/2\le s,t\le1$ gives
$$
 1-|F(z)|\ \ge\ \frac{x}{4(16+x)}\ \ge\ \frac1{68}\min(x,1).                 \tag{3}
$$

Use $y=-c+(1-c)w$, with $0\le c\le1/8$. There is an absolute $q<1$ such that on both banks of $w\in[1,\infty)$,
$$
 |f(1+y)|\le q w^2 .                                                         \tag{4}
$$
Indeed, if $y<1$ then $y\ge1-2c\ge3/4$ and $z=(1+y)/(1-y)\ge7$, so (3) gives the strict uniform gap. For $1<y\le6/5$ write $z=-r^2$, so $r\ge\sqrt{11}$. At either bank the boundary formula in [PR 55 at 33d24ee, uniform bound](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/cyclotomic.md) gives $0\le\Re F(-r^2\pm i0)\le\pi^2/(4r)$ and $|\Im F(-r^2\pm i0)|\le\pi/(2e)$. Using $\pi^2/4<5/2$, $\pi/(2e)<3/5$ gives squared modulus at most $25/44+9/25<1$. At $y=1$ the limit is zero. In the remaining range $w\ge y\ge6/5$, the same source's global bound $|F|\le4/3$ gives $|F|/w^2\le25/27$. These bounds prove (4).

## Transferring the zero

Use the conformal chart in PR 59, with auxiliary $z_0=(1+w)/(1-w)$, disk coordinate $\zeta$, and $h=\zeta/w$ extended across its removable singularity. The cuts in $z_0$ are the two imaginary rays from $\pm i\rho$ and the ray $(-\infty,-1]$. The inverse coordinate $w$ is holomorphic and univalent in the open $\zeta$ disk, satisfies $w(0)=0$, and has boundary values on $|w|=1$ or $[1,\infty]$. The Taylor point $w=-1$ lies inside. These statements follow from the source's explicit chart $q_0=z_0+\sqrt{z_0^2+\rho^2}$, $b=\sqrt{q_0^2-(\sqrt{1+\rho^2}-1)^2}$, $\zeta=(b-b(1))/(b+b(1))$. The actual germ is $F((1+y)/(1-y))$.

For (1) set $c=0$. On $|w|=1$ one has $|h|=1$ and $|F|\le1$. On $w\ge1$ one has $|h|=1/w$ and (4), so $|h|^{N_*}|w|^i|F|^a\le1$ for $i\le n$, $a\le m$. The product $h^{N_*}P(w,f(1+w))$ is therefore bounded by $(n+1)(m+1)H$ throughout the disk by the maximum principle. All factors have finite boundary limits, using the compensating powers at boundary poles. Dividing off the disk zero as in PR 59, with $N_*$ in place of $n$, gives its exponent $-N_* A(M/N_*)$. For $0\le\lambda\le\sqrt2$, $A(0)=A'(0)=0$ and $A''(\lambda)=1/(1-\lambda^2/4)\ge1$, proving (1), including the endpoint by a limit.

For (2) take $c>0$. On $|w|=1$ one has $1-|y|^2=c(1-c)|1+w|^2$. Thus $|1+w|^2\sum_{i=0}^n|y|^i\le 4/c$. Also $\Re ((1+y)/(1-y))=(1-|y|^2)/|1-y|^2\ge c(1-c)|1+w|^2/4$. The right side is at most one. By (3), $|1+w|^2\sum_{a=0}^m |F|^a\le 272/[c(1-c)]$. At the possible equality $w=-1$ the product bound follows by a limit. On $w\ge1$ one has $0\le y/w\le1-c$. Consequently $\sum_{i=0}^n|y|^i/w^n\le1/c$ and, by (4), $\sum_{a=0}^m |F|^a/w^{2m}\le1/(1-q)$. The last four powers of $h$ handle $(1+w)^4$ at infinity. The maximum principle consequently gives an absolute $K_0$ such that
$$
 |(1+w)^4h^{N_*+4}P(y,f(1+y))|\le K_0 H/c^2.
$$
Divide by the $M$th power of the disk automorphism vanishing at the Taylor point and evaluate at $y=0$. Then $w_*=c/(1-c)$, $T=z_0(w_*)=1/(1-2c)$. PR 59's explicit uniform expansions for $1<T\le4/3$ give
$$
 \log(h(w_*)^{-1})=\rho^2/(2T)+O(\rho^4),\qquad
 \log((b(T)+b(0))/(b(T)-b(0)))=\rho/T+O(\rho^3).
$$
Here $h(w_*)$ means $h$ evaluated at the disk point above $w_*$. Choose $\rho=M/N_*$ and $c=1/[8(1+R_*)]$. The exponent from the normalized function is $-R_*/(2T)+O(R_*\rho^2+\rho^2)=-R_*/2+O(1+R_*\rho^2)$. The factor $(1+w_*)^{-4}\le1$ and $c^{-2}=64(1+R_*)^2$ complete (2). The bounds on both series of monomials removed every explicit prefactor depending on $m$ or $n$.
