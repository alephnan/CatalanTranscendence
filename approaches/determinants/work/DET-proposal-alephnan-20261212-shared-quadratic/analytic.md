# Real estimates from two representations of the divided differences

Let $4\mid n$, $a=n/4$ and use the integer intervals
$$
 I=[-a,3a-1],\qquad J=[-2a,-a-1]\ \cup\ [0,3a-1].
$$
Write $\Delta_n(X)=\det(H_{ij}(X))_{i\in I,j\in J}$ for the raw
determinant, before any common multiplication. Its entries are
$(T_j-T_i)/(j-i)$ off the diagonal and $T_i'$ on the diagonal.
The following are upper bounds, with no assumption of a nonzero
real value.
$$
 \begin{split}
 \limsup n^{-2}\log|\Delta_n(G)|&\le-D,\\
 \limsup n^{-2}\log\|\Delta_n\|_1&\le U,\\
 D&=\frac{\log2}{16}
   +\frac{27}{32}\log\frac92+\frac{25}{32}\log\frac65
                      -\frac3{16}\log\frac43,\\
 U&=-\frac14\log2 .                                                \tag{R1}
 \end{split}
$$
Here $\|\cdot\|_1$ sums the absolute values of the coefficients.
In particular $D>1.40088$, $U<-.17328$ and $D-U>1.57417$.
The improvement for the coefficient bound uses a continuation
with double poles on the opposite side of the integer grid.

## 1. Kernels

Put $c_k=4^{-k}\binom{2k}{k}$. We use the defining data
$T_0=0$, $T'_0=4X$, $T_{-1}=1-2X$ and the recurrence
$$
 T_{z+1}=\frac{2(z+1)}{2z+1}T_z+\frac{2(z+1)}{(2z+1)^2}
$$
at integer points, differentiated for positive-index derivatives.
The common indices are nonnegative. At $X=G$ the series
$$
 T_j=\sum_{k\ge0}c_k^{-1}
       \left(\frac1{2k+1}-\frac1{2k+1+2j}\right)
$$
and its derivative give
$$
 H_{ij}(G)=\frac12\sum_{k\ge0}
       \frac{c_k^{-1}}{(k+1/2+i)(k+1/2+j)} .                        \tag{R2}
$$
In particular $2\sum_{k\ge0}c_k^{-1}/(2k+1)^2=4G$.

We construct a second representation for all complex $X$.
Use
$$
 C(z)=\frac1\pi\sum_{m\ge0}\frac{c_m}{z+m+1/2}
     =\frac1\pi\int_0^1 t^{z-1/2}(1-t)^{-1/2}\,dt
       \quad(\Re z>-1/2).
$$
The integral equality follows from the binomial series.
We have $c_m\le(m+1)^{-1/2}$ by induction with the consecutive
ratio, so the series continues $C$ meromorphically with simple
poles at $-1/2,-3/2,\ldots$.
By integration by parts $C(z+1)=(z+1/2)C(z)/(z+1)$,
and $C(0)=1$, giving $C(m)=c_m$.
Also
$$
           C(z)^{-1}=\pi z C(z-1/2).
$$
Indeed the product of $C(z)$ and the right side is periodic
of period one, equal to one at zero by the residue.
For $0<x<1$, both $C(m+x)/C(m)$ and
$C(m+x-1/2)/C(m-1/2)$ tend to one by monotonicity on
the real integral and the consecutive ratio. Comparing the
periodic product at $m+x$ and $m$ proves the identity first
on this interval and then meromorphically. In particular
$C$ has simple zeros at the strictly negative integers.

Set
$$
 S_X(z)=z C(z)\left(4(X-G)+
             \sum_{k\ge0}\frac{2}{(2(z+k)+1)^2 C(z+k)}\right).
                                                                        \tag{R3}
$$
This has poles of order at most two at the negative half-integers
$-k-1/2$ and no others. Indeed the reciprocal removes one
power at $z+k=-1/2$, and at negative integers the factor $C(z)$
cancels all simple poles from the reciprocals.
For normal convergence and growth we give bounds away from
the half-integer lattice $\tfrac12\mathbb Z$, say at distance
at least $1/8$. With $R=|z|$,
$$
 |C(z)|\ll\frac{\log(2+R)}{\sqrt{1+R}},\qquad
 |1/C(z)|\ll\sqrt{1+R}\log(2+R).
$$
For $R\ge4$ split the series for $C$ at $R/2$ and $2R$.
The outside parts are $O(R^{-1/2})$ and the middle part is
bounded by $O(R^{-1/2})$ times a harmonic sum, using
$|z+m+1/2|\ge\max(1/8,|R-m-1/2|)$. Apply the reciprocal
identity for the other bound. Thus the sum in (R3) is bounded
uniformly there by a constant times
$\sum_{k\ge0}(1+|z+k|)^{-3/2}\log(2+|z+k|)$,
which is uniformly bounded. The summand as a function of the
distance is decreasing, so replace $|z+k|$ by $|\Re z+k|$ and
group these real distances in unit intervals. For normal convergence of tails on compact sets
one may also bound $C(z+k-1/2)$ for large $k$ by the integral
at $\Re z+k-1/2$, using monotonicity and the bound for $c_m$.
In particular
$$
       |S_X(z)|\ll \sqrt{1+R}\log(2+R)\quad (|X|\le1)
$$
on the indicated contours. The same reciprocal bound at
positive integers follows directly from the integral there,
so $c_k^{-1}\ll\sqrt{k+1}$.

Shifting the sum in (R3) gives
$$
 S_X(z+1)=\frac{2z+1}{2z}S_X(z)-\frac1{2z+1}.
$$
The regular values satisfy $S_X(0)=0,\ S_X'(0)=4X$ and
$S_X(1)=2X-1$. Hence $-S_X(-z)$ obeys the original
recurrence, agrees with $T$ at $0,-1$ and has derivative
$4X$ at zero. Recursing forwards on the nonnegative and
backwards on the negative integers gives the required values,
and differentiation gives all required derivatives.

Consequently the residues at $-i,-j$ of
$S_X(z)/((z+i)(z+j))$ sum to $H_{ij}(X)$, with the
double-pole convention when $i=j$.
The integral on $|z|=N+1/4$ for integral $N$ tends to zero.
Writing $\Gamma_k$ for the positively oriented circle of
radius $1/8$ about $-k-1/2$, we get
$$
 H_{ij}(X)=-\sum_{k\ge0}\frac1{2\pi i}
                 \int_{\Gamma_k}\frac{S_X(z)}{(z+i)(z+j)}\,dz .
                                                                        \tag{R4}
$$
All these integrals are absolutely summable. This derivation
only matches values and derivatives at the indicated integers.
It does not assert that the two interpolating functions coincide
away from the grid.

## 2. The determinant and its continuum bound

Use sign $\epsilon=1$ in (R2), $-1$ in (R4).
Let $p_i=-\epsilon i/n$, $q_j=-\epsilon j/n$, and change
the integration variable to $x=\epsilon z/n$.
The real case has an atom at $x_k=(k+1/2)/n$ with mass
$c_k^{-1}/2$. In the other case the measure on the circle
about $x_k$ is the image of $-S_X(z)\,dz/(2\pi i)$.
In either case the total variation at label $k$ is at most
$C\sqrt{k+1}\log(k+2)$, uniformly for $|X|\le1$.
Each matrix entry is
$n^{-2}\int (x-p_i)^{-1}(x-q_j)^{-1}\,d\omega(x)$.

Expand the determinant, symmetrize the $n$ variables, and
apply the Cauchy determinant formula twice. Up to sign the
result is
$$
 \frac{n^{-2n}}{n!}\int
 \frac{V(p)V(q)V(x)^2}
      {\prod_{\ell=1}^n\prod_i(x_\ell-p_i)
       \prod_{\ell=1}^n\prod_j(x_\ell-q_j)}
       \prod_{\ell=1}^n d\omega(x_\ell) .                            \tag{R5}
$$
Here $V$ is the Vandermonde product.
Expansion into products of entries justifies the integration
and symmetrization by absolute convergence.

In (R2) one may discard repeated labels. In (R4) discard
every assignment in which any label occurs $m\ge3$ times,
**before** applying the absolute value bound.
In those $m$ variables the local Vandermonde square vanishes
to order $m(m-1)$ at their common center. The rest of the
rational factor is analytic there, as the grid denominators
have integer labels. A residue from every variable can use
at most one derivative per variable because the poles in
(R3) are at most double. Thus the entire multiple contour
integral at that assignment is zero.

For real or complex points put
$$
 d(x,y)=\frac{|x-y|}{w(x)w(y)},\qquad w(x)=\sqrt{1+|x|^2}.
$$
This is the chordal distance, extended at infinity by
$d(x,\infty)=1/w(x)$. In the absolute value of (R5) replace
all pairwise distances by $d$. The additional factors are
$w(p_i)^{-1},w(q_j)^{-1}$ and $w(x_\ell)^{-2}$.
The node factors are at most one. The integrated factor
per variable has polynomial total cost since
$$
 \int w(x)^{-2}\,d|\omega|(x)
 \ll\sum_{k\ge0}\frac{\sqrt{k+1}\log(k+2)}{1+(k/n)^2}
 \ll n^{3/2}\log(n+2).
$$
We may therefore take the supremum of the remaining chordal
product over the permitted assignments at a multiplicative
cost $\exp(o(n^2))$.

Write $\mu,\mu'$ for the limiting probability measures of
$p,q$, respectively, with density one on their indicated
intervals, and $\nu=(\mu+\mu')/2$. Use
$E(\xi,\zeta)=\iint\log d(x,y)\,d\xi(x)d\zeta(y)$ and
$E(\xi)=E(\xi,\xi)$.
The log supremum divided by $n^2$ has limsup bounded above by
$$
       -F+E(\rho-\nu),\qquad F=-\tfrac14 E(\mu-\mu'),              \tag{R6}
$$
for some probability measure $\rho$ on $[0,\infty)$ of density
at most one in (R2) and at most two in (R4), unless the limsup
is $-\infty$.

Here are details of the limiting argument.
Take near-maximizing configurations along a subsequence realizing
the limsup and a weakly convergent subsequence of empirical
particle measures on the compact sphere. Each particle is within
$1/(8n)$ of a nonnegative real grid point. For a bounded open real
interval $(s,t)$ count particles in a bounded open strip with
$s<\Re x<t$ containing that interval. Their grid centers belong
to $[s-1/(8n),t+1/(8n)]$, so at most $m(n(t-s)+O(1))$
particles occur there for the stated cap $m$. The open-set
inequality for weak convergence gives the cap in the limit. For the self-interactions use the continuous truncation
$\max(\log d,-B)$ for fixed $B$ and then let $B\to\infty$.
Omitting diagonals costs $O(B/n)$ after division by $n^2$.
An atom at infinity gives self-energy $-\infty$ in the limit.

For the mixed particle-node terms the truncation error tends
to zero uniformly in the limit. Indeed the nodes are bounded,
so near collisions are in a fixed bounded disk, and
$|x-p_i|,|x-q_j|\ge3/(8n)$. For either node grid the number
with chordal distance less than $e^{-t}$ from any given particle
is $O(ne^{-t}+1)$ for large $t$, and zero for $t>\log n+O(1)$.
Integrate the count from $B$ to infinity and divide by $n$
to obtain $O(e^{-B})+O((\log n)/n)$.
The resulting energy expression is
$$
 \tfrac12 E(\mu)+\tfrac12 E(\mu')+E(\rho)-2E(\rho,\nu),
$$
which gives (R6). All these bounds also apply to a varying choice
of $X$ on the unit circle in (R4).

## 3. A direct energy inequality

For a measure $\rho$ as in (R6) write $m$ for its density cap.
Fix $b>0$ and put
$$
 \sigma=m\,1_{[0,b]}dx-\nu|_{(-\infty,b]}.
$$
For $y<b$ let $\omega_y$ be the probability measure on $(b,\infty)$
with density
$$
           \frac{\sqrt{b-y}}{\pi\sqrt{t-b}\,(t-y)} .
$$
The substitution $t=b+v^2$ identifies this with the image of
$h\,dv/(\pi(h^2+v^2))$ on the full real line, $h=\sqrt{b-y}$.
Define a signed measure of mass zero by
$$
       \xi=\sigma-\int\omega_y\,d\sigma(y).
$$
For the ordinary logarithmic kernel the potential of $\xi$ is
$$
 \mathcal U(x)=
 \begin{cases}
 -\displaystyle\int
 \log\frac{\sqrt{b-x}+\sqrt{b-y}}{|\sqrt{b-x}-\sqrt{b-y}|}
       \,d\sigma(y),&x<b,\\[4pt]
 0,&x\ge b .
 \end{cases}                                                       \tag{R7}
$$
To see this, for $x\ge b$ factor $v^2-(x-b)$ and use
$$
 \int_{\mathbb R}\log|v-a|\,\frac{h\,dv}{\pi(h^2+v^2)}
      =\tfrac12\log(a^2+h^2) .
$$
Indeed $v=h\tan\theta$ and $a=h\tan\phi$ leave two log-sine
integrals over intervals of length $\pi$ which cancel.
For $x<b$ use
$$
 \int_{\mathbb R}\log(v^2+u^2)\,\frac{h\,dv}{\pi(h^2+v^2)}
      =2\log(u+h),\qquad u=\sqrt{b-x}.
$$
This follows by differentiation in $u>0$ and partial fractions,
with the value at $u=0$ from the previous formula.
Subtracting the resulting expressions from $\log|x-y|$ gives (R7).

These potentials and energy comparisons are integrable.
In fact the absolute density obtained by mixing with $|\sigma|$
is $O((t-b)^{-1/2})$ near $b$ and $O(t^{-3/2})$ at infinity,
by the displayed density and bounded compactly supported
density of $\sigma$. On the compactified line it thus has at
worst inverse square root singularities, using $1/t$ near
infinity. Its potential for $\log d$ is bounded, as follows
also by Hölder with any density exponent strictly between one
and two. The same is true of $\sigma,\nu$ in absolute value.
Since $\xi$ has mass zero, replacing the ordinary logarithm
by $\log d$ in its potential only adds a constant. This
constant disappears in all pairings with zero-mass measures.

For a signed measure $\delta$ of mass zero and finite absolute
log energy one has $E(\delta)\le0$. Map to unit vectors $v$
on the sphere by stereographic projection so that
$d^2=(1-v\cdot v')/2$. In the log kernel first replace
$v\cdot v'$ by $r\,v\cdot v'$ with $0<r<1$. The constant
integrates to zero and the log series is a negative sum of
squared norms, since the integral of $(v\cdot v')^k$ is the
squared norm of $\int v^{\otimes k}d\delta$. Dominated
convergence as $r\uparrow1$ follows from the bounded contribution
on $v\cdot v'\le0$ and absolute log integrability elsewhere.

Suppose $\mathcal U(x)\ge0$ on $[0,b]$. We may assume that
$E(\rho)>-\infty$. Apply the last inequality to
$\delta=\rho-\nu-\xi$, whose absolute log integrability
follows from the preceding bounds. On $x<b$ the measure
$\delta$ equals $\rho-m\,1_{[0,b]}dx$, which is nonpositive,
and $\mathcal U$ vanishes elsewhere. Thus
$$
 E(\rho-\nu)\le E(\xi)+2\int\mathcal U\,d\delta\le E(\xi).
$$
This argument needs no lower bound on the determinant or
existence assertion for an optimizing density.

## 4. Evaluating the bound

Write $\sigma$ as a sum of interval densities
$\sum_i w_i 1_{[b-y_i,b]}dx$, $y_i>0$.
In both applications there is just one negative $w_i$, at the
largest $y_i$, and $\sum w_i\sqrt{y_i}=0$.
These properties imply the required $\mathcal U\ge0$.
Indeed for $u=b-x>0$,
$$
 J(u,y)=\int_0^y\log\frac{\sqrt u+\sqrt v}{|\sqrt u-\sqrt v|}\,dv
   =2\sqrt{uy}+(y-u)\log\frac{\sqrt y+\sqrt u}{|\sqrt y-\sqrt u|}.
$$
The identity follows by differentiation with continuous
interpretation at $u=y$. To bound $\sum w_iJ(u,y_i)$,
cancel the first terms. Divide the second terms by $2\sqrt{uy_i}$.
The resulting function of $t=\sqrt{u/y_i}$ is
$(1-t^2)\operatorname{atanh}(t)/t$ for $0<t<1$, decreasing
there by its power series. It is zero at one and negative for
$t>1$ by the displayed logarithm. For $0<u\le b$ the largest
$y_i$ exceeds $u$. Thus the largest normalized term has the
negative weight, and the balance gives $\sum w_iJ(u,y_i)\le0$.

A second integration, or homogeneity of degree two and the
formula for $J$, gives
$$
 \int_0^y J(u,z)\,du
    =(y+z)\sqrt{yz}
       -\frac{(y-z)^2}2\log\frac{\sqrt y+\sqrt z}{|\sqrt y-\sqrt z|}.
$$
In $-E(\xi)=-\int\mathcal U\,d\sigma$ the first terms cancel
by the same balance. Therefore
$$
        -E(\xi)=-\sum_{i<j} w_iw_j(y_i-y_j)^2
                  \log\frac{\sqrt{y_i}+\sqrt{y_j}}
                             {|\sqrt{y_i}-\sqrt{y_j}|}.               \tag{R8}
$$

* For (R2), $\mu=1_{[-3/4,1/4]}dx$,
  $\mu'=(1_{[-3/4,0]}+1_{[1/4,1/2]})dx$.
  Thus $\nu$ has density one on $[-3/4,0]$ and $1/2$ on
  $[0,1/2]$. Take $m=1$, $b=49/96$ and the pairs
  $(y_i,w_i)=(49/96,3/2),(121/96,-1),(1/96,1/2)$.
  They meet the balance since $3\cdot7-2\cdot11+1=0$.
  Formula (R8) gives the three terms following $\log(2)/16$
  in $D$.
* For (R4) reflect both node distributions about zero.
  Now $\nu$ has density one on $[0,3/4]$ and $1/2$ on
  $[-1/2,0]$. Take $m=2$, $b=1/16$ and
  $(y_i,w_i)=(1/16,3/2),(9/16,-1/2)$.
  The balance is immediate and (R8) gives $3\log(2)/16$.

In either case $\mu-\mu'$ is, up to reflection, the difference
of the adjacent unit-density intervals $[0,1/4]$ and $[1/4,1/2]$.
For its energy we can use $\log|x-y|$ since its mass is zero.
An interval of length $l$ has self-integral
$l^2(\log l-3/2)$, so combining lengths $1/4$ and $1/2$
gives $F=\log(2)/16$. Now (R6) proves (R1) for the value
and for the maximum modulus of $\Delta_n(X)$ on $|X|=1$.
Cauchy's coefficient bound loses at most a factor $n+1$ in
passing from that maximum to $\|\Delta_n\|_1$, completing (R1).
