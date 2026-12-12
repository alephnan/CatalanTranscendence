# Application to the four mixed-moment components

## 1. The two continuations and the scalar input

This section identifies the local operations for the question
posed in [the rate check](proof.md). We use the variable $z$ in
[the four-component calculation, (M2)–(M4)][four], with $t=1/z$.
It is unrelated to the formal indeterminate in the block proof.
Write
$$
 d(z)=\sqrt{z-1}\sqrt{z+1}\sim z,\qquad
 \rho(x)=|x|/\sqrt{1-x^2},\qquad
 (\phi,\psi)(z)=z\int_{-1}^1
        \frac{(\rho(x),-\tfrac32{\bf1}_{x>0})}{1-xz}\,dx,
$$
$$
 (T,S,J)(z)=\int_0^1\frac{(1,\phi(s),\psi(s))}{s-z}\,ds .
$$
For component functionals on a four-vector $(P,D_*,U,V)$ use
$$
 p=P/d,\quad c=p-D_*,\quad
 u=U+\phi P+\psi D_*,\quad v=V+T U+S P+J D_* .
$$
Thus the last two flat components are in units $\pi,\pi^2$ times
those of (M2), with the polynomial inputs $U,V$ rescaled accordingly.
The four letters $p,c,u,v$ are a basis over the open upper half-plane.
All integrals converge. The first density gives $\phi(s)$ at most
of order $(1-s)^{-1/2}$ near 1 by integration against
$x^{-1/2}/(1-s+x)$ in the distance from the endpoint. The second
gives at most logarithmic growth.

Near $z=0$ crossing the interval $(-1,0)$ changes the sign of $p$,
and crossing $(0,1)$ also adds a nonzero multiple of $u$ to $v$.
Indeed the upper value of the outer Cauchy integral minus the lower
is $2\pi i$ times its density. Subtract the analytic density at
the moving point to see that the remaining difference quotient
extends across the interval, leaving just the jump of the constant
density integral. The same calculation for the first integrals
uses $z/(1-xz)=1/(1/z-x)$. On $(-\infty,-1)$ the jump of $u$ is
$-2\pi i p$, and on $(1,\infty)$ it is $2\pi i(p-3D_*/2)$, since
$d$ is negative on the former and positive on the latter.
The outer integrals have no jump on these two intervals. Thus a
circuit at zero and one at infinity, up to orientation, give
$$
             v\longmapsto v+2\pi i u,\qquad
             u\longmapsto u+\pi i(p+3c) .                          \tag{10}
$$
Each operation leaves the other three basis elements fixed. These
are also the two unipotent operations from [the continuation
calculation, §2][shear]. In particular the coefficient of $p$
modulo $c$ in the second change is nonzero.

To locate the period, the regular combination at $z=0$ is
$v-Tu=V+(S-T\phi)P+(J-T\psi)D_*$. In the coefficient of $P$,
subtraction gives
$$
 S-T\phi=\int_{-1}^1\int_0^1
          \frac{\rho(x)}{(1-xs)(1-xz)}\,ds\,dx.
$$
It is holomorphic near zero. Its coefficient of $z^a$ is
$K_a=\int_{-1}^1\int_0^1 x^a\rho(x)/(1-xs)\,ds\,dx$.
At $a=0$ integrate in $s$, combine the signs of $x$ and set
$x=\sin\theta$ on the positive half. The substitutions give
$$
 K_0=\int_0^{\pi/2}\log\frac{1+\sin\theta}{1-\sin\theta}\,d\theta
       =-4\int_0^1\frac{\log r}{1+r^2}\,dr=4G,\quad
 r=\tan(\pi/4-\theta/2).
$$
The last integration is termwise by absolute summability of the
integrals. Put $m_a=\int_{-1}^1 x^a\rho(x)\,dx$ for $a\ge0$ and
$m_{-1}=0$. The odd moments vanish, $m_0=2$, and
$(a+1)m_a=a m_{a-2}$ for $a\ge1$ by integration by parts.
All are rational. Expand $K_a=\sum_{j\ge0}m_{a+j}/(j+1)$.
For $a\ge1$ the moment recursion yields
$$
         a K_a-(a-1)K_{a-2}=m_{a-2}+m_{a-1}
$$
with the zero multiple omitted. Indeed the summand on the left
is $m_{a+j-2}-m_{a+j}$ and the tail tends to zero.
The coefficient of $4G$ therefore generates $(1-z^2)^{-1/2}$.
Here this means an explicit decomposition as a rational series
plus $4G(1-z^2)^{-1/2}$, without assuming independence.
In the upper chart $P/\sqrt{1-z^2}=ip$ near zero. Replacing
$G$ by $X$ in this series changes the regular row by
$$
                          4i(X-G)p .                              \tag{11}
$$
The coefficient of $U$ in $u$ is one. Thus adding $Tu$ back
to this row does not change the shear (11). At the other end
the basic moment conditions are on $v,c$, with no offset in $p$.
We examine how such a relative offset acts on the two flags.
We do not need a bound or a nonvanishing theorem from the
four-component proposal.

## 2. Which symmetric-power flags are covered?

Work in the vector space of homogeneous degree $m$ polynomials
in the component functionals $p,c,u,v$ over $\mathbb C$. A flag
with weights means nested subspaces, spanned successively by vectors
of **decreasing jet order**. Its type records the orders with
multiplicities. The orders in [the four-component chart (M4)][four]
at $z=0,\infty$, respectively, are
$$
 \begin{array}{c|rrrr}
    & u & v & p & c\\ \hline
   A &78&69&0&0\\
   B &0&70&22&70
 \end{array}                                                       \tag{12}
$$
At $A$ the strict subspaces are spanned first by $u$, then by
$u,v$, since one may replace $v-Tu$ by $v$ once $u$ is included.
At $B$ they use $v,c$ and then add $p$. Here $p=tP/\sqrt{1-t^2}$,
a nonzero multiple of $P$ on the punctured neighborhood. This
identifies the flags on the two ends of the flat chart. A common
shift in all four weights at a mark has no effect on the argument.

Consider **any** pair of weighted flags on the symmetric power
obeying the following two hypotheses.

1. The first flag is invariant under the first continuation in
   (10) and the second under the second continuation. This is
   necessary for a constant flag in the flat basis on each punctured
   end to be single valued. It holds also if only invariance under
   nonzero integer powers is required.
2. First take the associated spaces for decreasing divisibility
   by $c$, then within each for decreasing divisibility by $u$.
   For each fixed power $c^e u^j$, the two induced flags have the
   **same respective lists of weights** as the monomials
   $c^e u^j v^{d-i}p^i$, $i=0,\ldots,d$ with
   $d=m-e-j$, adding the orders in (12). This specifies the
   weights only. Their vectors may be arbitrary, and the two
   bases need not agree.

More explicitly, on a subspace first intersect with the space
divisible by $c^e$ and project onto its coefficient of $c^e$.
In the resulting subspace repeat for $u^j$. This prescription allows
mixing with higher powers in both steps. It includes replacing the
ordered binary monomials on every piece by any basis of translates
or derivatives giving invariant flags as in hypothesis 1. Neither
a common change of basis nor a bound on the heights is imposed.

To see the induced relations, the first and second flags at every
level are stable under $u\partial_v$ and $(p+3c)\partial_u$,
respectively. Indeed each unipotent transformation and its
integer powers act polynomially in the shift on the symmetric power.
A polynomial identity on infinitely many shifts holds identically.
Take the linear coefficient. After the two projections the actions
are given by differentiation in $v$ from $j$ to $j+1$, and by
multiplication by $p$ times $j$ from $j>0$ to $j-1$. This follows
by first taking the coefficient of $c^e$, which kills the extra
$c$ term in (10), and then taking the indicated coefficient in $u$.
A component with higher $u$-degree cannot contribute to that coefficient.

Fix $e$ and put $D=m-e$. Identify the binary space in slot $j$
with $L_j$ of [the proof, §2](proof.md), by
$$
             \frac{v^{d-i}}{(d-i)!}\,p^i\ \longleftrightarrow\ z^i .
$$
Here $z$ is now a formal variable. The maps just described are
truncation and multiplication by $z$ up to a nonzero scalar.
The projected flags have successive weights
$78j+69d-69i$ and $70(e+d)-48i$. Moving from $j$ to $j+1$
in the first increases the initial weight by 9, which is less
than one gap of 69. Moving down one slot in the second increases
it by 70, which is at least 48 but less than 96. Stability at the
original weight thresholds therefore gives precisely the two
inclusions used in (2). The argument applies to any lists giving
these same one-step index bounds. The shift $v\mapsto v+\tau p$
acts on these spaces by multiplication by $e^{\tau z}$, directly
by the binomial theorem.

## 3. Metrics and conjugate shifts

For two flags with numerical weights the squared distance is
the sum of the squared differences on an adapted common basis,
as in [the trial calculation, §1][surface]. Refining ties does not
matter since the sums depend only on intersection dimensions of
the strict steps. Simultaneous passage to the associated spaces
can only **decrease** this distance. Indeed the image of every
intersection in the associated spaces lies in the intersection
of the images, and the sum of its dimensions over the pieces is
the original dimension. Thus every intersection count can only
increase in total. Write each weight list as its minimum plus
nonnegative multiples of indicators of prefixes of higher weights.
The sum of products in a common basis then involves the intersection
counts with nonnegative multipliers, so can only increase.
The sums of the squares do not change. This proves the assertion
for the two successive projections as well.

Let $d_m^2(\tau)$ be the full squared distance between the first
flag and the second after the shear $\tau$. Let $d_{m,*}^2$ be
that for the two unmodified additive monomial flags in (12).
For the induced flags the excess on piece $e,j$ is
$$
  \sum_{i=0}^d\big((a-69i)-(b-48\rho(i))\big)^2
   -\sum_{i=0}^d\big((a-69i)-(b-48i)\big)^2=69\cdot48\,B_j^\tau
$$
where $a,b$ are the two initial weights and $\rho$ is the relative
permutation on this piece. The unmodified monomial flags already
split on the pieces. Hence
$$
         d_m^2(\tau)-d_{m,*}^2\ \ge\
                         69\cdot48\sum_{e,j}B_j^\tau .                \tag{13}
$$
The same difference is obtained after centering each list by
subtracting its own mean.

For scale, the centered sum of squares of an additive weight
list in four variables is the original centered sum of squares
times $I_m=\binom{m+4}{5}$. To see this write the original
centered list as $x_i$ with $\sum x_i=0$. Expand
$\sum_{|\alpha|=m}(\sum\alpha_i x_i)^2$ over nonnegative
multi-indices. By permutation symmetry it is a multiple of
$\sum x_i^2$ since $\sum_{i\ne j}x_i x_j=-\sum x_i^2$.
The test list $(1,-1,0,0)$ has sum of squares 2. Its induced sum
is $\sum_{e,j}\sum_{i=0}^{m-e-j}(m-e-j-2i)^2=R_m$ by (1).
This proves the formula, also for differences of additive lists.
For (12) the centered baseline distance is
$(45651/4)\,I_m$ since the four original differences are $78,-1,-22,-70$
before centering. The argument below only uses the scale $I_m$.

Now suppose that $G$ is algebraic with at least two conjugates
and take a finite normal number field containing $G,i$ and the
flag data. Here is one precise form of the translation proposal.
Use algebraic flags as in §2 in the common normalized component
coordinates. At embedding $\sigma$ use their embedded coefficients
with an additional **relative** shear $4i(\sigma G-G)$ on one
side, as in (11). A shear on the first flag can equivalently be
put with opposite sign on the second because applying a common
invertible map preserves distances. We use the sign on the second
flag for definiteness. This test allows arbitrary algebraic offsets
in the two flags. It concerns that model only. It does not assert
that every system of algebraic germ conditions takes this form.

Intersection dimensions and the two projections are computed by
ranks over the field. Applying $\sigma^{-1}$ to that calculation
gives the original flags with relative shear
$$
                      4\sigma^{-1}(i)(G-\sigma^{-1}G) .
$$
The comparison at the identity uses zero shift. Choosing $\sigma$
that moves $G$ gives a nonzero shift. The defect $A_j$ of the
first flag uses only a rational polynomial flag on each piece
and is the same at every embedding. Combining (13) and
[the block theorem](proof.md) shows that the following two
requirements are incompatible.

* Both full squared distances agree with $d_{m,*}^2$ up to $o(I_m)$.
* The total loss of opposition on the first projected flags is
  $o(I_m)$ in the index units of (4).

For exactly transverse flags the first requirement alone fails.
If the first distance attains its baseline exactly, (13) forces
alignment on every piece. With transversality, the second distance
then has excess at least $69\cdot48 R_m$.

**Boundary.** Reversing every binary basis can make the shift
preserve both flags on the pieces, at the price of losing all
opposition. For instance in the abstract flag model list $z^d$
first down to $1$ in both flags. These obey (2), give zero
$B_j^\tau$ for every shift, and $A_j=R(d)$. This illustrates
why an approximate claim for completely arbitrary flags needs
the additional test. More generally, a positive lower bound on
endpoint distances is not by itself a positive lower bound on
the change in the optimized Dirichlet integral. This package
does not address a different weight design, different graded
multiplicities or more general vector bundles.

[four]: https://github.com/alephnan/CatalanTranscendence/blob/caac4ed7867edf26f0407ce74e529fd7b5f8e1aa/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/analytic.md
[surface]: https://github.com/alephnan/CatalanTranscendence/blob/caac4ed7867edf26f0407ce74e529fd7b5f8e1aa/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/surface.md
[shear]: https://github.com/alephnan/CatalanTranscendence/blob/aed896787ca0e7009e19f0d5b129fc7172e46b26/approaches/determinants/work/DET-proposal-alephnan-20261212-shear/proof.md
