# A filter with two adjacent frequencies

Keep the notation of the [moment calculation](arithmetic.md).
Write $x=4t-2$ and use $R_m(2\cos z)=2\cos(mz)$.
Thus $R_0=2,R_1=x$ and $R_{m+1}=xR_m-R_{m-1}$. For $j\ge1$
put
$$
 h=\lfloor j/8\rfloor,\qquad m=j-2h,\qquad
 k_j=\lfloor j^{1/4}\rfloor,\qquad
 P_j=(4-x^2)^h(R_m(x)+k_j R_{m-1}(x)).                              \tag{6}
$$
Set $P_0=1$. The leading coefficient in $4t$ is $(-1)^h$.
In particular [the prefix theorem](arithmetic.md#2-prefix-theorem)
applies without changing the denominators.

**Real estimates.** For every fixed reduced $r=u/v$,
$$
 \begin{aligned}
  \log |E(P_j)|&=-\gamma j+O_r(\log j),
     &\gamma&=\tfrac12\log2,\\
  \log |A(P_j)|&=\sigma j+O_r(\log j),
     &\sigma&=\tfrac34\log(3+2\sqrt2)+\tfrac18\log32 .
 \end{aligned}                                                       \tag{7}
$$
In particular both quantities are nonzero for all sufficiently
large $j$. The adjacent frequency lets us obtain the first
estimate without any arithmetic assertion about ratios of
elliptic integrals.

## 1. Growth of the homogeneous coefficient

The integral for the moments of $C$ in §1 of the moment
calculation gives
$$
 a(P)=\frac{2}{\pi^2}\int_0^{\pi/2}\!\int_0^{\pi/2}
       (P(z)+P(-z))\,d\phi\,d\psi,\qquad z=\sin\phi\sin\psi.
$$
For $0\le z\le1$, $|P_j(z)|\le2(1+k_j)4^h$. At $-z$ set
$w=1+2z+\sqrt{(1+2z)^2-1}$. Then
$$
 R_l(-2-4z)=(-1)^l(w^l+w^{-l}),\qquad
 |4-(-2-4z)^2|=16z(1+z).
$$
Here $1\le w\le W=3+2\sqrt2$. The ratio
$(w^m+w^{-m})/(w^{m-1}+w^{1-m})$ is at most $W$.
Thus for large $j$, $P_j(-z)$ has constant sign apart from
zeros, and magnitude between $(k_j-W)(16z(1+z))^h w^{m-1}$
and $2(k_j+W)32^h W^{m-1}$. For a lower bound restrict both
angles to $[\pi/2-1/\sqrt j,\pi/2]$, of product area $1/j$.
There $z\ge1-1/j$ and the log of the exponential factor is
$h\log32+(m-1)\log W+O(1)$ by smoothness. This contribution
dominates the entire positive-$t$ estimate and proves the
second part of (7). In fact
$$
       |A(P_j)|\asymp k_j 32^h W^{m-1}/j\asymp j^{-3/4}e^{\sigma j}.
                                                                      \tag{7a}
$$
For the matching upper bound use $16z(1+z)\le32z$ in the
pointwise estimate before integration. The integral of $z^h$
over the two angles is $O(1/h)$ since $\cos y\le e^{-y^2/2}$
for $0\le y\le\pi/2$, by integrating $-\tan y\le-y$.
In particular the consecutive ratios of the absolute
homogeneous coefficients are bounded for large indices.

## 2. Boundary values for contour integration

Write $t(z)=(1+\cos z)/2$. On $0<\Re z<\pi$ and
$0<\Im z\le1$, $\Im t(z)<0$. Use the continuation of $K$
given by its defining integral with the principal square root.
For $C$ start with the integral with denominator
$\sqrt{\cos^2\phi+t^2\sin^2\phi}$ in the right half-plane.
When $\Re t(z)\le0$,
$$
 |t(z)|=\tfrac12(\cosh(\Im z)+\cos(\Re z))
          \le\tfrac12(\cosh 1-1/\cosh 1)<1 .
$$
On the punctured unit disk the continuation needed there has
the form
$$
             C(t)=K(t)\big(c\log t+g(t^2)\big)
$$
with $c$ real and $g$ analytic on the unit disk, real on
the real diameter. Indeed $C$ satisfies the same differential
equation as $K$ by substitution of $\sqrt{1-t^2}$.
The derivative of $C/K$ is a real constant times
$1/(t(1-t^2)K^2)$ by that equation. The factor $K$ has no
zero in the unit disk by the positive real part of its integral,
so integration of the even analytic factor times $1/t$ gives
the assertion. Use $-\pi<\arg t<0$ below the axis. This also
gives the logarithmic bound for $K$ near one by composition
with the complementary argument.

For $0<s\le1$ put $b=(\cosh s-1)/2$, $a=1/(1+b)$.
The real boundary values from the rectangle are
$$
 \begin{aligned}
    U(s)&=\Re F_r(t(is))=a(K(a)+r C(a)/2)/4,\\
    V(s)&=\Re F_r(t(\pi+is))=(K(b)+r C(b)/2)/4 .
 \end{aligned}                                                       \tag{8}
$$
In the first line, for $t=1+b$ only $\sin\phi<1/t$ contributes
to the real part of $K$. Put $\sin\phi=a\sin\psi$ there.
The identity for $C$ follows by reflecting $\phi$ in the
integral and extracting $t$. These boundary limits are continuous
away from $s=0$. For example near the interior square-root zero
one may use the variable $y=\sin^2\phi$ and bound the integral
on an interval of length $\epsilon$ by $O(\sqrt\epsilon)$
uniformly using $|y-1/t^2|\ge |y-\Re(1/t^2)|$.
At $-b$ the logarithm changes by a purely imaginary amount
from its value at $b$, giving the second line. All corner
singularities are at most logarithmic.

## 3. The two endpoint integrals

For $l=m,m-1$ the integral of $(4-x^2)^h R_l F_r$ in $t$ equals
the real part of
$$
       4^h\int_0^\pi \sin^{2h+1} z\,e^{ilz} F_r(t(z))\,dz .
$$
Shift up by $i$. Cauchy's theorem applies first on inner
rectangles, then by the boundary limits and integrable
logarithms just proved. The vertical contribution to the real
part is
$$
 (-1)^{h+1}\int_0^1
       4^h\sinh^{2h+1}s\,e^{-ls}\big[U(s)+(-1)^l V(s)\big]\,ds .
                                                                         \tag{9}
$$
The top segment has size $O_r(4^h\cosh^{2h+1}(1)e^{-l})$,
of rate $\frac18\log(4\cosh^2 1)-3/4<-\gamma$.
For instance $\cosh 1<2$ and $\log2<3/4$ suffice.

The exponent in (9) divided by $j$ has limiting function
$$
       f(s)=\tfrac18\log(4\sinh^2 s)-\tfrac34 s .
$$
Its unique maximum is $-\gamma$ at $s_0=\frac12\log2$,
where $\coth s_0=3$ and $f''(s_0)<0$.
Near $s_0$ the ratio of the positive kernel in (9) to
$e^{jf(s)}$ is a smooth positive factor with upper and lower
bounds and bounded first derivative independent of $j$ and $l$,
since the rounding exponents are bounded. Off any fixed
neighborhood of $s_0$ the integral is exponentially smaller.
At zero this follows by first taking $s\le\epsilon$ small
and bounding the positive power of $\sinh s$ by its value
at $\epsilon$, using integrability of $1+|\log s|$.

It follows that (9) has magnitude comparable to
$e^{-\gamma j}/\sqrt j$ if the bracket is nonzero at $s_0$,
and is $O_r(e^{-\gamma j}/j)$ otherwise. Indeed near the
maximum $-\gamma-f(s)$ is bounded above and below by positive
multiples of $(s-s_0)^2$. A nonzero bracket has constant sign
and is bounded away from zero on a smaller neighborhood. For
a vanishing bracket insert the bound $O_r(|s-s_0|)$.

The two brackets cannot both vanish. At $s_0$ one has
$b<1/2$ and $a>1/\sqrt2$. Thus $K(b)/C(b)<1<K(a)/C(a)$
by strict increase of $K$. Simultaneous vanishing would give
both ratios equal to $-r/2$. When the second frequency has
a nonzero bracket it dominates after multiplication by $k_j$.
When its bracket vanishes, $k_j/\sqrt j\to0$ makes the first
frequency dominate. This proves the first part of (7).
