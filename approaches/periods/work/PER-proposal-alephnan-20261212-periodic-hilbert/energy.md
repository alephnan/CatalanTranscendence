# The energy on one half of the interval

**Lemma (proved here).** For
$L(s,t)=2\log|s-t|-\log(1-st)$ off the diagonal on
$[0,1]^2$, with diagonal value $-\infty$,
$$
 \max_{\sigma}\iint L\,d\sigma\,d\sigma=-2\log3,            \tag{E1}
$$
where $\sigma$ ranges over probability measures. A maximizing
measure $\mu$ has strictly positive density on $(0,1)$ belonging
to $L^p$ for some $p>1$. In particular it has finite entropy and
finite logarithmic moments at both endpoints. For the matrix
$L_a(m)$ of [§3 of the main proof](proof.md) and each fixed
$a>0$,
$$
 \limsup_{m\to\infty}m^{-2}\log\det L_a(m)\le-2\log3.      \tag{E2}
$$

## 1. Constant potential

Define
$$
 Z(w)=\frac{w^2(3-w)}{3w-1},\qquad
 W(w)=\frac{w-3}{27(w-1/3)}.
$$
Take the inverse $w(z)$ of $Z$ tending to $1/3$ at infinity.
It is single-valued and analytic on the sphere slit along $[0,1]$.
Indeed $Z'=-6w(w-1)^2/(3w-1)^2$ gives the finite critical
values $0,1$, and the inverse at infinity uses the simple pole
$1/3$. A loop in the plane outside the slit is generated up to
homotopy by a loop around infinity, which fixes this inverse.
On $z<0$ the inverse is in $(0,1/3)$ and on $z>1$ in $(1/3,1)$
by monotonicity. Put
$$
 F(z)=\frac{d}{dz}\log W(w(z))
     =\frac{4w(z)}{3z(w(z)-1)^2}.
$$
Here $W(w(z))\sim-z$ and $F(z)\sim1/z$ at infinity.
At $0$ we have $w(z)\sim\sqrt{-z/3}$ with positive values
on the negative axis. At $1$ the inverse has a cube root
expansion, since $Z(w)-1=-(w-1)^3/(3w-1)$.
Thus $F=O(|z|^{-1/2})$ at $0$ and
$F=O(|1-z|^{-2/3})$ at $1$.

For $0<x<1$ the upper and lower boundary values $w_\pm(x)$
are a conjugate pair, with $\Im w_+(x)<0$ near zero and
therefore everywhere on that interval, since the roots
remain distinct. The third root is $w_r=1/w(1/x)>1$ by
$Z(1/w)=1/Z(w)$. The polynomial
$w^3-3w^2+3xw-x=0$ gives $|w_+|^2=x/w_r<1$.
Now
$$
 \Im\frac{w}{(w-1)^2}
    =\frac{(1-|w|^2)\Im w}{|w-1|^4}.
$$
Consequently $d\mu(x)=-\pi^{-1}\Im F_+(x)\,dx$ has positive
density and lies in every $L^p$ with $1<p<3/2$. Integrating
$F(\zeta)/(\zeta-z)$ around the slit gives
$F(z)=\int(z-x)^{-1}d\mu(x)$, since both endpoint arcs
contribute zero in the limit by the displayed orders.
The coefficient at infinity gives total mass $1$.

The log potential $U(z)=\int\log|z-x|\,d\mu(x)$ is continuous
up to and across the slit. This follows by Hölder's inequality
on a shrinking interval about the possible singularity, using
integrability of every fixed power of the absolute log there.
The same bound gives finite log moments. Entropy is finite by
the $L^p$ bound and boundedness of $t|\log t|$ for $0<t<1$.
Comparing derivatives and normalizations at infinity yields
$U(z)=\log|W(w(z))|$ off the slit and hence by boundary limits.

At the three roots $w_j$ for $x$ we have
$$
 \prod_{j=1}^3 W(w_j)=-x/729,\qquad W(1/w)W(w)=1/81 .
$$
The first identity follows by evaluating the cubic at $3$ and
$1/3$. Taking logs of absolute values and using the third root,
$$
 \int L(x,t)\,d\mu(t)
  =2U(x)-\log x-U(1/x)=-2\log3 .                            \tag{E3}
$$
The identities hold on $(0,1)$ and extend by limits to both
endpoints, using $U(z)-\log|z|\to0$ at infinity.

## 2. Maximality

Because $|s-t|\le1-st$, we have $L(s,t)\le\log|s-t|\le0$.
A competitor of finite energy has no atoms. For such a
competitor $\sigma$ let $\nu=\sigma-\mu$. The nonnegative
kernel
$$
 -L(s,t)=-\log|s-t|-\log\left|\frac{s-t}{1-st}\right|
$$
has finite integral against $(\sigma+\mu)^{\otimes2}$ by
(E3). In the first term write $s=e^{-u}$, $t=e^{-v}$ to get
$$
 \min(u,v)+\sum_{k\ge1}e^{-k|u-v|}/k .
$$
In the second use $s=\tanh u$, $t=\tanh v$ to get
$$
 2\sum_{k\ge0}\frac{e^{-2(2k+1)|u-v|}}{2k+1} .
$$
Each kernel is positive semidefinite. For the minimum use the
integral of products of interval indicators, and for $a>0$ use
$$
 e^{-a|u-v|}=2a\int_{-\infty}^{\min(u,v)}
          e^{-a(u-z)}e^{-a(v-z)}\,dz .
$$
Finite absolute kernel integrals justify summation against the
signed product $\nu^{\otimes2}$. Hence $\iint L\,d\nu\,d\nu\le0$.
Expanding and applying (E3) proves (E1).

## 3. Determinant upper bound

For $u,v\in(0,1)^m$ write $K(u,v)_{ij}=1/(1-u_i v_j)$.
As in the main proof, expansion under the integral gives
$$
 \det L_a(m)=\frac{1}{(m!)^2}
  \int\Delta(u)\Delta(v)\det K(u,v)
          \prod_i(u_i v_i)^{a-1}\,du_i\,dv_i .
$$
Here $1/(a+i+\ell)$ is the moment of $u^{i+\ell}$ against
$u^{a-1}du$. The determinant is positive by the Cauchy formula.
The vectors $(1,u_i,u_i^2,\ldots)$ in $\ell^2$ give
$|\det K(u,v)|^2\le\det K(u,u)\det K(v,v)$ by Cauchy–Schwarz
on their exterior products. Applying the Cauchy formula to
each side bounds the original integral by the square of
$$
 \frac1{m!}\int
 \exp\left(\sum_{i<j}L(u_i,u_j)\right)
 \prod_i\frac{u_i^{a-1}}{\sqrt{1-u_i^2}}\,du_i.
$$
The one-variable weight has finite mass. For any sequence
of configurations with empirical measures converging weakly
to $\sigma$, replace $L$ by the continuous bounded kernel
$\max(L,-M)$ for fixed $M>0$. Continuity at the diagonal
uses $L\le\log|s-t|$. This bounds the limsup of
$2m^{-2}\sum_{i<j}L(u_i,u_j)$ by the truncated energy of
$\sigma$, since the diagonal correction is $M/m$.
Let $M\to\infty$ and use (E1). By weak compactness on the
compact interval the bound applies also to configurations
approaching the supremum. Squaring the integral therefore
gives (E2).
