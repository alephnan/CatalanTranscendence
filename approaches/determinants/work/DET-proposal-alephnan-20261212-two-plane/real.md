# Variable real caps from piecewise constant charges

Use [the local notation](local.md) and let $D(r)$ denote the
following certified lower bounds at the specified $r$.

| $r$ | $D(r)$ | $b$ |
|---:|---:|---:|
| 1.6 | 1.233 | .1194 |
| 2.11 | 1.505 | .1546 |
| 3.67 | 2.039 | .2528 |
| 5.268 | $2\log 3$ | $1/3$ |

We prove
$$
 \log\|W([H(G)\ \ e^{-rn}H_1])\|_{\mathrm{Eucl}}
                 \le -D(r)n^2+o(n^2).                               \tag{A1}
$$
The point is to keep the individual node positions when
estimating the loss from missing labels.

## 1. From minors to energy

The matrix $H(G)$ is a positive Gram matrix by (L2). The modulus
of any minor of size $m$ is bounded by the geometric mean of the
two corresponding principal minors by Cauchy–Schwarz on exterior
powers. For a principal minor on $I$ use the scaled nodes
$p_i=-i/n$ and particles $x_k=(k+1/2)/n$. Cauchy–Binet in
(L2), first for finite sums and then by convergence, gives
$$
 \det H(G)_{I,I}
   =n^{-2m}\sum_{|K|=m}
     \frac{V(p)^2 V(x)^2}
          {\prod_{i\in I,k\in K}(x_k-p_i)^2}
          \prod_{k\in K}\frac1{2c_k} .                              \tag{A2}
$$
Write $w(x)=\sqrt{1+x^2}$ and use the chordal distance
$d(x,y)=|x-y|/(w(x)w(y))$, extended at infinity.
Replacing ordinary distances by $d$ in the fraction leaves
an outside factor $w(z)^{-2}$ for each node and each particle.
The node factors are at most one. Since
$\sum_{k\ge0}c_k^{-1}w(x_k)^{-2}=O(n^{3/2})$ by (L2)'s
coefficient bound, the log cost of replacing the chordal
fraction by its supremum is at most $O(n\log(n+2))$.

For finite measures on the compactified real line let
$E(\alpha,\beta)=\iint\log d(x,y)\,d\alpha(x)d\beta(y)$ and
$E(\alpha)=E(\alpha,\alpha)$. Write
$\mu=\mathbf1_{[-1,0]}\,dx$. Pass to a subsequence with
$(n-m)/n\to\lambda$ and with weakly convergent empirical
measures of the nodes and of particles in near-maximizing
configurations, each atom assigned mass $1/n$. Compactness
ensures such subsequences exist. The node limit is
$\mu-\zeta$, $0\le\zeta\le\mu$, $\zeta(\mathbb R)=\lambda$.
The particle limit $\rho$ has mass $1-\lambda$ and is supported
on $[0,\infty]$, with density at most one on the finite line.
Indeed a bounded open interval of length $l$ holds at most
$nl+1$ particles, which gives the assertion by the open-set
inequality for weak convergence.

Truncate $\log d$ from below at $-A$ for fixed $A>0$.
For self-interactions this only increases the bound up to
the missing diagonal terms $O(A/n)$ at scale $n^2$.
For a fixed particle the number of nodes within chordal
distance $e^{-u}$ is $O(ne^{-u}+1)$ for sufficiently large
$u$ and zero for $u>\log n+O(1)$. In fact a close pair is
in a fixed bounded interval, with ordinary distance at least
$1/(2n)$. Integrating the count for $u\ge A$ shows that
the mixed truncation error at scale $n^2$ is
$O(e^{-A}+\log(n+2)/n)$. Passing to the limit and letting
$A\to\infty$ bounds the subsequential log rate by
$$
                    E(\rho-\mu+\zeta).                             \tag{A3}
$$
If $E(\rho)=-\infty$, in particular for an atom at infinity,
the upper bound is $-\infty$. Otherwise the pairings in (A3)
are absolutely integrable.

## 2. The comparison measure

Use $b$ from the table. Let $w(x)=w_j\ge0$ on each interval
$(j/24,(j+1)/24)$ for $0\le j<24$, extending by zero outside
$[0,1]$. This new $w$ is unrelated to the chordal weights.
Set
$$
 y_j=b+j/24,\qquad c^*_j=w_{j-1}-w_j-\mathbf1_{j=0}
                   \quad(0\le j\le24),\qquad w_{-1}=w_{24}=0 .
$$
With $\sigma=\mathbf1_{[0,b]}\,dx-w(-x)\,dx$, put
$$
 d\omega_y(v)=\frac{\sqrt{b-y}}{\pi\sqrt{v-b}\,(v-y)}\,dv
      \quad (v>b,\ y<b),\qquad
 \xi=\sigma-\int\omega_y\,d\sigma(y).
$$
Each $\omega_y$ is a probability measure, the image of the
density $h/(\pi(h^2+z^2))$ on the real line under $v=b+z^2$,
where $h=\sqrt{b-y}$. Thus $\xi$ has mass zero.
Its ordinary logarithmic potential is
$$
 U(x)=
 \begin{cases}
 \sum_{j=0}^{24} c^*_j J(b-x,y_j),&x<b,\\
 0,&x\ge b,
 \end{cases}\qquad
 J(u,y)=2\sqrt{uy}+(y-u)\log
                 \frac{\sqrt u+\sqrt y}{|\sqrt u-\sqrt y|}.       \tag{A4}
$$
Values at coincidences are by continuity. Indeed, writing
$d\gamma_h=h\,dz/(\pi(h^2+z^2))$,
$$
 \int\log|z-c|\,d\gamma_h=\tfrac12\log(c^2+h^2),\qquad
 \int\log(z^2+a^2)\,d\gamma_h=2\log(a+h)\quad(a\ge0).
$$
For the first substitute $z=h\tan\theta,\ c=h\tan\phi$,
so the two log-sine integrals over intervals of length $\pi$
cancel. For the second differentiate in $a>0$, use partial
fractions and take the initial value at zero from the first
identity. Apply these formulas to $x-v=x-b-z^2$ on either
side of $b$. For $x<b$ this leaves the kernel
$-\log((\sqrt{b-x}+\sqrt{b-y})/|\sqrt{b-x}-\sqrt{b-y}|)$
against $\sigma(y)$. Integrating the positive logarithm in
the second distance from zero to $y$ gives $J(u,y)$ by
differentiation, proving (A4).

These comparisons are valid for the chordal energy.
Replacing the ordinary kernel by $\log d$ in the potential
of $\xi$ adds only a constant, which integrates to zero against
measures of mass zero. Mixing $\omega_y$ against $|\sigma|$
gives density $O((v-b)^{-1/2})$ at $b$ and $O(v^{-3/2})$
at infinity by its displayed formula. In the compact angular
coordinate $\arctan v$ this has at worst inverse square-root
singularities. Thus its absolute logarithmic potential is
bounded by Hölder's inequality, and the absolute pairings
with $\xi$ are finite.

## 3. The cap tradeoff

For every mass-zero signed measure $\gamma$ of finite absolute
energy, $E(\gamma)\le0$. To see this map the compactified line
to the unit circle by stereographic projection. Then
$d(x,y)^2=(1-v(x)\cdot v(y))/2$. Replace the dot product by
$r'v(x)\cdot v(y)$ with $0<r'<1$. The log series integrates
to a negative sum of squares, since powers of the dot product
are inner products of tensor powers, and the constant cancels.
Dominated convergence as $r'\uparrow1$ follows from absolute
energy and the bounded kernel on nonpositive dot products.


Write $\alpha=\rho-\mu+\zeta$. Applying the preceding bound to
$\alpha-\xi$ gives $E(\alpha)\le 2\int U\,d\alpha-E(\xi)$.
The $n-m$ slope columns in (A1) cost $-r\lambda$ on this scale
since their unweighted entries have polynomial growth.
If $U\ge0$ on $[0,b]$, then by the particle cap,
$$
 E(\alpha)-r\lambda
 \le 2\int_0^b U(x)\,dx -E(\xi)-r
              +\int_0^1(r-2U(-x))_+\,dx .                          \tag{A5}
$$
Indeed the last term allows every node element of $\mu-\zeta$
to occur at its optimal density between zero and one. We use
$$
 I(s,y)=\int_0^s J(t,y)\,dt
        =(s+y)\sqrt{sy}-\tfrac12(y-s)^2
                  \log\frac{\sqrt s+\sqrt y}{|\sqrt s-\sqrt y|}
$$
by differentiation. Accordingly the first integral in (A5) is
$\sum c^*_j I(b,y_j)$ and
$E(\xi)=\int U\,d\sigma=-\sum_{i,j}c^*_i c^*_j I(y_i,y_j)$.
It suffices to bound (A5) above by $-D(r)$. Indeed (A3)
applies uniformly by subsequence selection and there are at
most $4^n$ maximal minors.

For the last row of the table take $w_j=1$ throughout.
Here $U=J(b-x,4/3)-2J(b-x,1/3)$ for $x<b$. With
$s=\sqrt{3(b-x)}$ the derivative in $b-x$ is
$$
 2\log\frac{1+s}{|1-s|}-\log\frac{2+s}{|2-s|}.
$$
On $0<s<2$ its sign is that of $2s(3-s^2)$ by cross
multiplication, with continuous potential at $s=1$. Thus
$U\ge0$ on $[0,b]$ and $2\max_{[-1,0]}U=4\log(2+\sqrt3)<5.268$.
The last integrand in (A5) is then $r-2U(-x)$. This gives
$E(\xi)=-2\log3$ for the entire right side, using $I$ above.

## 4. Finite certificate for the three smaller caps

Use the first three rows of the table and the three lists in
[the checker](caps.py), `TRIALS`, respectively, with each
integer weight divided by 1000. The checker verifies
$\sum c^*_j\sqrt{y_j}\ge0$. For $0\le s\le b$,
$$
 J(s,b)\le4\sqrt{sb},\qquad
 J(s,y_{j+1})-J(s,y_j)\ge4\sqrt s(\sqrt{y_{j+1}}-\sqrt{y_j}) .
$$
The first follows from $\operatorname{atanh}z\le z/(1-z^2)$
at $z=\sqrt{s/b}$, by continuity at one. The second follows
by integrating $\partial_y J(s,y)=2\operatorname{atanh}\sqrt{s/y}$
and using $\operatorname{atanh}z\ge z$. Now
$\sum c^*_j J(s,y_j)=-J(s,b)+\sum w_j(J(s,y_{j+1})-J(s,y_j))$,
so $U\ge0$ on $[0,b]$.

Approximate the last integral of (A5) by the trapezoidal sum
on $M=1536$ equal cells, $h=1/M$. All singular abscissae
$j/24$ are mesh points. The positive part of a secant line
is convex, so its integral is at most its trapezoidal sum.
As the positive part is 1-Lipschitz, we can add the sum of
the integrated errors in the individual $J$ secants times
$2|c^*_j|$. For any fixed $y=y_j$ and $b\le s\le b+1$ we have
$$
 |\partial_s J(s,y)|=
 \left|2\sqrt{y/s}-\log\frac{(\sqrt s+\sqrt y)^2}{|s-y|}\right|
 \le 8+\log(6/|s-y|),\qquad
 |\partial_s^2 J(s,y)|\le4(9+1/|s-y|)
$$
away from $s=y$. These follow directly using the three
specified $b$'s and $b\le y\le b+1$. On each of at most two
cells adjoining $y$, bound the secant error by the total
variation there. The integrated error is at most
$h^2(9+\log(6M))$ per such cell. Elsewhere use
$h^2\sup|\partial_s^2J|/8$ for the pointwise error by
linear interpolation. The cells at distance $d h$, $d\ge1$,
from $y$ occur at most twice per $d$. Thus the total
integrated error per $J$ is bounded above by
$$
 h^2\big[2(9+\log(6M))+(11+2\log M)/2\big] .
$$

The checker uses integer bounds with common scale $2^{72}$,
integer square root and outward rounding. Positive log arguments
are reduced by powers of two to $1\le x\le2$. For
$z=(x-1)/(x+1)$ the sum of $2z^j/j$ over the first 22 odd
indices has remainder at most $18/(8\cdot45\cdot3^{45})$.
The exact inequalities at $M=1536$ are the proof checks.
[The output](caps_output.txt) also shows two coarser meshes.
