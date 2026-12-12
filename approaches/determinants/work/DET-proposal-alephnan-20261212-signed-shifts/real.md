# Varying the real size bound

Set
$$
 D=2\log3,\qquad C=5.268,\qquad
 D(r)=D(2t-t^2),\quad t=r/C,\quad 0\le r\le C.
$$
In the notation of [the local calculation](local.md), we prove
$$
 \log\|W([H(G)\ \ e^{-rn}H_1])\|_{\mathrm{Eucl}}
                 \le -D(r)n^2+o(n^2).                              \tag{A1}
$$
The factor $2t-t^2$ matters for the smaller real cap in the
[product test](proof.md). We obtain it by scaling a signed
comparison measure before bounding the contribution of missing
labels.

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

Put $b=1/3$, $\sigma=\mathbf1_{[0,b]}\,dx-\mu$ and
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
 J(b-x,4/3)-2J(b-x,1/3),&x<b,\\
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

For $s=\sqrt{3(b-x)}$, the derivative of the combination of
$J$'s in (A4) with respect to $u=b-x$ is
$$
          2\log\frac{1+s}{|1-s|}
                -\log\frac{2+s}{|2-s|}.
$$
On $0<s<2$ its sign is that of $2s(3-s^2)$ by
cross multiplication, with the continuous potential at
$s=1$. Therefore $U\ge0$ on $[0,b]$ and its maximum on
$[-1,0]$ is attained at $u=1$. This maximum is
$2\log(2+\sqrt3)<C/2$.
Furthermore $E(\xi)=\int U\,d\sigma=-2\log3=-D$.
For the last equality use
$$
 \int_0^y J(u,z)\,du
       =(y+z)\sqrt{yz}-\tfrac12(y-z)^2
                \log\frac{\sqrt y+\sqrt z}{|\sqrt y-\sqrt z|}
$$
by differentiation. In the double integral the first terms
cancel since $2\sqrt{1/3}=\sqrt{4/3}$.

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

Set $\alpha=\rho-\mu+\zeta$. The measure $\alpha-\xi$ on
$(-\infty,b)$ is $\rho-\mathbf1_{[0,b]}\,dx+\zeta$ there.
Thus $\int U\,d(\alpha-\xi)\le\lambda C/2$ by the particle
cap and (A4). Apply the preceding inequality to $\alpha-t\xi$,
where $t=r/C$. We obtain
$$
 E(\alpha)\le 2t E(\alpha,\xi)-t^2 E(\xi)
       \le -D(2t-t^2)+t\lambda C .
$$
The $n-m$ slope columns in (A1) have only polynomial-size
diagonal factors before the weight, which pays $r\lambda$
at scale $n^2$. This cancels the last term. The bound holds
uniformly by subsequence selection. The number of minors is
at most $4^n$, proving (A1).
