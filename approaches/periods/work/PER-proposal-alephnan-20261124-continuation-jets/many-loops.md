# Polynomial loss in the number of continued branches

The polygonal continuation estimate gives an explicit exponential loss in the number of loop pairs. Grouping the windings about each singularity and using a logarithmic coordinate gives a loss polynomial in that number. The following constants are absolute; $k,s,\lambda,h$ remain fixed before the limit in $n$.

**Theorem.** Put
$$
 c_*={2\log4\over 2^{1152}(108\log1280)^2}.
$$
For every polynomial satisfying the single Taylor matching hypothesis of [Theorem 1](continuation.md), one has
$$
 \max_{a+b\le k}|\partial_y^a\partial_X^b P(0,G)|
 \le \exp\!\left[\left(h+\log5-
                  {c_*\lambda\over(1+k^2)^2}\right)n+
                       O_{s,k,\lambda}(\log(n+2))\right].                 \tag{10}
$$
In particular, for any fixed $T>0$, $h=1$ and every integer $k\ge1$, one can take $s=O_T(k^8\log(k+2))$ and $\lambda=O_T(k^4)$ so that all those derivatives are $\le e^{-Tn}$ for every allowed form at every sufficiently large $n$, with a nonzero endpoint form available at every such index. The implicit constants in these parameter statements are large. Equivalently, for every sufficiently large fixed $s$ the method permits $k=\lfloor c_T(s/\log(s+2))^{1/8}\rfloor$ for some $c_T>0$. Each assertion first fixes all parameters for that $s$ or $k$.

### A uniform bound on the logarithmic half-plane

Retain $r,J,T(r)$ and $g=T(r)/r$ from the [residue calculation](continuation.md). Use the following analytic function on any chosen sheet:
$$
 H(r)=(1+r^2)^nP(y(r),g(r))
     =\sum_{i,a} c_{ia}(r^2-1)^i(1+r^2)^{n-i}g(r)^a .
$$
For $|r|<2$, the contribution of the degree in $r$ is bounded by $5^n$, even arbitrarily close to either pole of $y$. On any fixed continuation disk with bounded $g$, the supremum of $H$ is at most $\exp((h+\log5)n+O_{s,k}(\log(n+2)))$. This common rate will be denoted by $B=h+\log5$.

For $\sigma=\pm1$, use
$$
 r=\sigma i+\tfrac14 e^{-z},\qquad \Re z>0,\qquad
 r_\sigma=\sigma i+\tfrac1{4e}\quad (z=1).
$$
On this logarithmic covering of the punctured disk the branch of $g$ is determined by its arrival at $r_\sigma$. Uniformly on the entire half-plane it satisfies
$$
 |g(r(z))|\le C(1+m+|z|)
$$
when the starting sheet is either the original one or the sheet after $m$ windings about the upper singularity along the fixed stem described below. To verify this, write $w=r-\sigma i$. The logarithmic expression for $J$ on $|w|\le1/4$ is $J=A\log w+B_0(w)$, with $B_0$ holomorphic on a larger closed disk and $A$ constant. The choices of sheet shift $B_0$ by an additive constant of size $O(1+m)$. A primitive of $\log w\,dr/r$ on the covering is
$$
 \log w\,D_\sigma(w)-\int_0^w D_\sigma(v)\,{dv\over v},
 \qquad D_\sigma(w)=\log(1+w/(\sigma i)).
$$
Here $D_\sigma(0)=0$ and both holomorphic terms are bounded. The primitive of $B_0(w)\,dr/r$ on the small disk has size $O(1+m)$ after normalizing at $r_\sigma$. The initial $T(r_\sigma)$ is $O(1+m)$, since (2) of the residue calculation gives $T$ at 1 after the upper windings and the change in $J$ there is $m\pi$ along the next fixed stem. Finally $|\log w|\le |z|+O(1)$ on the specified cover and $|r|\ge3/4$. This proves the bound. In particular $H(r(z))/(1+z)^s$ is holomorphic and bounded on the whole half-plane with upper exponent $B$, since $(1+|z|)/|1+z|\le\sqrt2$ there. Dependence on $s,m$ is confined to a multiplicative constant and never multiplies $n$.

### Transport around one puncture

Set $d_0=1/128$ and let $D_\sigma$ in this paragraph denote the disk $|r-r_\sigma|\le d_0$. Suppose $H$ has an improvement $b\ge0$ on its arriving sheet there, meaning an upper bound $\exp((B-b)n+O_{s,k,\lambda}(\log(n+2)))$. On the half-plane put $\phi(z)=(z-1)/(z+1)$ and $\varepsilon=1/1280$. The pseudodisk $|\phi(z)|\le\varepsilon$ lies in $|z-1|<3\varepsilon<d_0$, and thus maps inside $D_\sigma$ because $(e^{d_0}-1)/(4e)<d_0$. The bounded function $H(r(z))/(1+z)^s$ has the same improvement $b$ on that pseudodisk.

On the unit $\phi$-disk the three-circle inequality transfers an improvement of $b$ on $|\phi|\le\varepsilon$ to an improvement of at least
$$
 b\min(1,\,-\log|\phi|/\log1280)
$$
at every interior point. For $\varepsilon<|\phi|<1$, apply the inequality out to radius $R<1$, then let $R$ increase to 1 using the global supremum bound. For either winding direction the outgoing $r$-disk $D_\sigma$ lifts near $z=1\pm2\pi i m$. Its lift satisfies $|z-(1\pm2\pi i m)|<1/4$, since the shift from the center is $-\log(1+(r-r_\sigma)4e)$ and $4e/128<3/32$. There $\Re z\ge3/4$ and $|z+1|\le9(1+m)$ using $\pi<22/7$. It follows that
$$
 1-|\phi|^2={4\Re z\over|z+1|^2}
 \ge {1\over54(1+m^2)},\qquad
 -\log|\phi|\ge {1\over108(1+m^2)}.
$$
The function $|1+z|^s$ is bounded on this outgoing disk by a constant depending on $s,m$. Consequently the original $H$ exits the puncture with an improvement of at least
$$
 {b\over108\log1280\,(1+m^2)}.                                          \tag{11}
$$
This argument uses all windings in one half-plane step.

### Connecting the half-planes

Follow $[0,1]$ and then the upper stem $1\to1+i\to r_+$. Wind $m$ times positively about $i$, return along the upper stem, follow its reflection to $r_-$, wind $m$ times negatively about $-i$, and return to 1. Since the loops have zero winding about 0 and lie on the cut plane of $\log r$, the additive residue formula gives the same endpoint and slope as $m$ repetitions of the paired loop. In the local coordinate a vertical segment realizes the corresponding windings. Each stem has length less than 2 and consists of two straight segments, each of length at most 1. Divide the real interval and the four stems into steps of length at most $d_0$ along each straight segment, requiring at most $128+4\cdot256=1152$ steps in total. All stem centers have distance at least $1/(4e)>1/12$ from both singularities. Their radius-$4d_0$ disks avoid $i,-i,0$, and satisfy $|r|<2$. Disks on $[0,1]$ use the original branch, which is regular at 0. On the stems $g$ is bounded by a constant depending at most on $k$ as $0\le m\le k$; this follows as well by integrating the changes of $J,T$ along their four fixed segments.

On the first disk the order $2M$ at zero yields an improvement $2\lambda\log4$ on radius $d_0$, up to a bounded factor for the floor in $M$. Each stem or real-interval step halves the improvement via three circles at $d_0,2d_0,4d_0$. Each of the two half-plane steps retains the fraction in (11). This gives on the final radius-$d_0$ disk an improvement of at least $c_*\lambda/(1+m^2)^2$. On this disk $|1+r^2|>1$ by the triangle inequality around $r=1$. Thus division by $(1+r^2)^n$ preserves the same upper bound. Cauchy estimates and [the Vandermonde induction](continuation.md) now give (10) simultaneously for $m=0,\ldots,k$.

First fix $T$ and take $\lambda=(\log5+T+2)(1+k^2)^2/c_*$. This leaves a strict decay margin at $h=1$. A sufficiently large constant multiple $s$ of $k^8\log(k+2)$ gives $s+1>\lambda$ and $(2H_s\lambda^2+\lambda\log2)/(s+1-\lambda)<1$ for large $k$, using $H_s\le1+\log s$. Increase that constant to cover the finitely many smaller $k$. The same inequalities hold for sufficiently small fixed $c_T$ in the inverse choice stated in the theorem. The predecessor's existence theorem therefore supplies the nonzero endpoints. The finite powers measured here still fall below $k=\lfloor s/2\rfloor$ required by the automatic quadratic degree contradiction.
