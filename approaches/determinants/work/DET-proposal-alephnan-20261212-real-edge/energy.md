# The maximizing density and the strict gap at the last sign change

This note supplies the energy calculation for the
[minor estimates](minors.md). It starts from the interval
potential in [#163, (R6)–(R8)](https://github.com/alephnan/CatalanTranscendence/blob/367daea6635e5a5f8a515489177fc821bbc53aeb/approaches/determinants/work/DET-proposal-alephnan-20261212-shared-quadratic/analytic.md)
and proves feasibility, uniqueness and the strict inequalities
needed here. We give the derivation in full.

## 1. The variational problem

Use the compactified real line with chordal distance
$$
 d(x,y)=\frac{|x-y|}{w(x)w(y)},\qquad
 w(x)=\sqrt{1+x^2},\qquad d(x,\infty)=1/w(x).
$$
Write $E(\alpha,\beta)=\iint\log d(x,y)\,d\alpha(x)d\beta(y)$
and $E(\alpha)=E(\alpha,\alpha)$. When both measures have mass
zero and finite log moments we can replace $\log d$ by
$\log|x-y|$. Define probability measures by their densities
$$
 \mu=1_{[-3/4,1/4]},\qquad
 \mu'=1_{[-3/4,0]}+1_{[1/4,1/2]},\qquad
 \nu=(\mu+\mu')/2 .
$$
For probability measures $\rho$ on $[0,\infty]$ whose finite
part has density at most one, consider
$$
 B(\rho)=\tfrac12E(\mu)+\tfrac12E(\mu')+E(\rho)-2E(\rho,\nu)
       =\tfrac14 E(\mu-\mu')+E(\rho-\nu).                           \tag{E1}
$$
The potential of $\nu$ is bounded for the chordal kernel. An atom
at infinity gives $B=-\infty$. We show that the maximum is $-D$
of [(1)](proof.md) and is attained uniquely at $\rho_*$ below.

Put $b=49/96$ and use the following lengths and weights,
$$
 (y_i,w_i)=(49/96,3/2),\quad(121/96,-1),\quad(1/96,1/2).
$$
Then $\sum w_i=1$, $\sum w_i\sqrt{y_i}=0$, and
$\sigma=1_{[0,b]}dx-\nu=\sum_i w_i1_{[b-y_i,b]}dx$.
For $s<b$ let $\omega_s$ be the probability measure on
$(b,\infty)$ with density
$$
      \frac{\sqrt{b-s}}{\pi\sqrt{x-b}\,(x-s)} .
$$
Indeed it is the image under $v\mapsto b+v^2$ of
$h\,dv/(\pi(h^2+v^2))$ on the line, with $h=\sqrt{b-s}$.
Set
$$
 \xi=\sigma-\int\omega_s\,d\sigma(s),\qquad \rho_*=\nu+\xi .
$$
This has mass one and density one on $[0,b]$. The density at
$b+t$, $t>0$, is
$$
 f(t)=\frac2\pi\sum_i w_i\arctan\sqrt{y_i/t}.                        \tag{E2}
$$
In fact integration of the density of $\omega_s$ over
$b-y_i<s<b$ gives $2(\sqrt{y_i/t}-\arctan\sqrt{y_i/t})/\pi$,
and the square-root terms cancel. The negative weight occurs
at the largest $y_i$. As $\arctan v/v$ decreases strictly on
$v>0$, the square-root balance gives $f(t)>0$. Also
$\sum_i w_i\arctan\sqrt{t/y_i}>0$, since the negative term
has the smallest angle and the weights sum to one. Thus
$f(t)<1$. The same balance in the expansion at infinity gives
$f(t)=O(t^{-3/2})$. These estimates imply finite log moments
and finite energy. The density bound controls the logarithmic
singularity locally. Near infinity the density in the coordinate
$1/x$ is $O(|1/x|^{-1/2})$, so the chordal potential is
bounded there as well, by Hölder's inequality.

## 2. Potential and signs

Write $U(x)=\int\log|x-s|\,d\xi(s)$ for the ordinary potential.
It vanishes on $[b,\infty)$, and for $x<b$ it is
$$
 \begin{aligned}
 U(x)&=-\int\log\frac{\sqrt{b-x}+\sqrt{b-s}}
                         {|\sqrt{b-x}-\sqrt{b-s}|}\,d\sigma(s)
       =-\sum_i w_i J(b-x,y_i),\\
 J(u,y)&=\int_0^y\log\frac{\sqrt u+\sqrt v}{|\sqrt u-\sqrt v|}\,dv\\
       &=2\sqrt{uy}+(y-u)\log\frac{\sqrt y+\sqrt u}{|\sqrt y-\sqrt u|}.
 \end{aligned}                                                      \tag{E3}
$$
All endpoint products use continuous values. To see this,
the Cauchy density $h/(\pi(h^2+v^2))$ integrates $\log|v-a|$
to $\tfrac12\log(a^2+h^2)$ by $v=h\tan\theta$,
$a=h\tan\phi$ and periodicity of $\log|\sin\theta|$. It
integrates $\log(v^2+u^2)$ to $2\log(h+u)$ for $u>0$,
by differentiation in $u$, partial fractions and the limit
at zero. Applying these two formulas to the image measure
gives (E3) and the zero potential to the right. The last
integral is checked by differentiation. Interchange of
integrals is valid also with $|\sigma|$, since the mixed
density then grows at most as $t^{-1/2}$ near zero and
decays as $t^{-3/2}$ at infinity. Since $\xi$ has mass
zero, the chordal potential differs from $U$ by a constant.

For $v=\sqrt{96(b-x)}$ let
$\ell_j(v)=\log((j+v)/|j-v|)$. By (E3) and the square-root balance,
$$
  \frac{d}{du} U(b-u)
       =-\ell_{11}(v)+\tfrac32\ell_7(v)+\tfrac12\ell_1(v),
       \qquad u=v^2/96.                                             \tag{E4}
$$
For $0<v<7$ this is strictly positive wherever finite, since
$\ell_7(v)>\ell_{11}(v)$. The potential is continuous at
$v=1,7$. In particular it is nonnegative on $[0,b]$, with
$$
 \begin{aligned}
 \max_{[0,b]}U &= U(0)=\tfrac34\log(9/2)+\tfrac14\log(4/3)<1.2,\\
 \min_{[0,1/2]}U &= U(1/2)=\tfrac54\log(6/5)-\tfrac34\log(4/3)>0.012 .
 \end{aligned}                                                      \tag{E5}
$$
On $7<v<11$ the expression in (E4) decreases strictly from
positive to negative infinity. Its only zero satisfies
$$
 (v+7)^3(v+1)(11-v)^2=(v-7)^3(v-1)(11+v)^2
$$
and hence $v=r=\sqrt{1617/17}$ by expansion. Substitution
in (E3), using $2\ell_{11}(r)=3\ell_7(r)+\ell_1(r)$, gives
$$
 \max_{[-3/4,0]} U = U(-49/102)
       =\tfrac98\ell_7(r)+\tfrac58\ell_1(r)=\gamma/2.                \tag{E6}
$$
We also use $V(x)=\int\log|x-s|\,d(\mu-\mu')(s)$.
For $x\in[-3/4,1/2]$ one has $|V(x)|<0.6$. Indeed for
$x\le0$ the magnitude is at most $|V(0)|=(\log2)/2$ by
comparing corresponding points in the two adjacent intervals.
For $0\le x\le1/2$ each of their length-$1/4$ integrals
lies between $-(1+\log8)/4$ and $-(\log2)/4$, using the
minimum at the midpoint and the maximum possible distance.
The [rational checks](constants.py) certify the numerical
inequalities in this note.

## 3. Maximum and evaluation

For a signed measure $\delta$ of mass zero with finite absolute
energy, $E(\delta)\le0$, with equality only for the zero measure.
In fact stereographic projection gives unit vectors $v$ for which
$d^2=(1-v\cdot v')/2$. First use $1-t\,v\cdot v'$ for
$0<t<1$. In the log series the constant integrates to zero
and every other term is a negative multiple of the sum of
squares of the corresponding tensor moments. As $t\uparrow1$
dominated convergence holds by finite absolute energy, using a
constant majorant where $v\cdot v'<0$. Equality forces every
moment to vanish, which implies $\delta=0$ by polynomial density
on the compact circle.

Take any admissible $\rho$ of finite energy and put
$\delta=\rho-\rho_*$. The absolute energy condition follows
from the bounded chordal potential of $\rho_*$. On $[0,b]$
one has $\delta\le0$, so (E3)–(E5) give
$$
 B(\rho)-B(\rho_*)=2\int U\,d\delta+E(\delta)\le0.
$$
The equality case proves uniqueness.

To evaluate the maximum, the signed difference $\mu-\mu'$
comes from adjacent intervals of length $1/4$. The ordinary
log self-energy of a unit-density interval of length $l$ is
$l^2(\log l-3/2)$. Applying this to each interval and their
union gives $\tfrac14E(\mu-\mu')=-(\log2)/16$.
Since $U$ vanishes on the free region $x\ge b$,
$E(\xi)=\int U\,d\sigma$. Integrating (E3), use
$$
 \int_0^y J(u,z)\,du
  =(y+z)\sqrt{yz}
     -\frac{(y-z)^2}2\log\frac{\sqrt y+\sqrt z}{|\sqrt y-\sqrt z|},
$$
which follows by differentiation. Again $\sum w_i\sqrt{y_i}=0$
eliminates the first term. Hence
$$
 -E(\xi)=-\sum_{i<j}w_iw_j(y_i-y_j)^2
                  \log\frac{\sqrt{y_i}+\sqrt{y_j}}
                           {|\sqrt{y_i}-\sqrt{y_j}|}
   =\frac{27}{32}\log\frac92+\frac{25}{32}\log\frac65
                    -\frac3{16}\log\frac43 .
$$
This proves $B(\rho_*)=-D$.
