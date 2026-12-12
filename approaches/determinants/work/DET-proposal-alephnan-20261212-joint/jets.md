# Transfer at the endpoint for a growing set of Taylor coefficients

## 1. The enlarged row space

Equations (J1)–(J2) give the algebraic change of basis used in
[§4 of the proof](proof.md). Sections 2–5 derive all four
block estimates from the matrix estimates on fixed compact sets stated at
the beginning of §4. The inverse-row argument there uses a
holomorphic correction at the endpoint. It gives a bound on
the closed inner disk, with a constant uniform in the size and
the auxiliary parameters. The common-arc input and this
derivation await independent review. The main conditional
claim continues to assume the four block estimates. Write
$$
 h_P=h+\kappa,\qquad h_D=h-\kappa,\qquad
 \kappa=74N/128,\qquad f(t)=(1-t)^h t^{C-1}.
$$
The letter $D$ in a row pair $(P,D)$ denotes a polynomial. In this
note $X$ is the Laurent variable of (9) in [the base problem](rh.md). Take the
$n$ base Chebyshev pairs of §2 of the proof, with common order $h$,
and append the following $\kappa$ pairs, indexed by $1\le i\le\kappa$,
$$
 (0,t^L(t-1)^{h-i}).
$$
They have moment rows forming a matrix $G_0$ and have zero slope.
This local $G_0$ is unrelated to the offset row index in (9).
For the moment operation on these or any other rows, put $z=J(X)$,
$d(z)=(X-X^{-1})/2$ on the exterior sheet, and use the amplitude
$$
 p(X)=X^g\frac{P(1/z)+d(z)D(1/z)}{f(1/z)}.
 \tag{J1}
$$
Thus $p=X^i$ for base row $i$, since $T_j(z)+d(z)U_{j-1}(z)=Z^j$ on this sheet.
Use the two values $p(Z(z))$,
$p(1/Z(z))$ in (9) of the matrix estimate. The same change of
variables gives the moment operation of the main proof. In
particular $D$ multiplies opposite signs on the two branches.
At $\alpha=1,\beta=-5$ the two negative weights cancel its
contribution on the negative interval, while the positive weights
give $-3D/2$ in the single integral over the positive interval.

Form the $n$ by $\kappa$ matrix $E$ with entries
$$
 E_{ij}=[(t-1)^{h+j}]P_i(t),\qquad 0\le j<\kappa,
$$
using Taylor coefficients at $t=1$ of each base polynomial. The
appended rows give zero for all these functionals. Their joint
kernel on the enlarged row space is precisely the new row space.
Indeed the first components of the base span $t^{A_0}(1-t)^h$
times all polynomials of degree $<n-g$, and their zero-first-component
pairs have second components $t^L(1-t)^h$ times polynomials of degree
$<g$. This follows by subtracting reflected rows, as the leading
coefficients of the first-kind polynomials in degrees $1,\ldots,n-g-1$
are $2^{j-1}$ and those of the doubled second-kind polynomials in
degrees $0,\ldots,g-1$ have moduli $2^{j+1}$. Together with the
appended rows the second components now range over the full tail
$t^L(1-t)^{h_D}$ times polynomials of degree $<g+\kappa$. The contact
through degree $L-1$ is unchanged.

As a basis of the enlarged space one may therefore take the new
monomial rows of the proof together with $\kappa$ additional rows
whose first components are $t^{A_0}(t-1)^{h+j}$, $0\le j<\kappa$,
and whose second components use the same contact and extension as the
monomial rows. The absolute determinant of the original enlarged rows
in this basis is
$$
 M_N=2^{((n-g-1)(n-g-2)+g(g+1))/2}.
 \tag{J2}
$$
To see that no further factor occurs, divide the first components
by $t^{A_0}(1-t)^h$. Changing between ordinary powers and powers
of $t-1$ costs determinant of modulus one. The basis consisting of
powers $(t-1)^j$ below degree $\kappa$ and $(t-1)^\kappa t^j$
in the remaining degrees likewise has unit determinant by
triangularity. The same argument on the tail with common factor
$t^L(1-t)^{h_D}$ applies to the appended powers and the old tail.
The change of second components of any lifts does not affect
the determinant. Finally $E$ on the $\kappa$ additional rows is
unit triangular. Thus adjoining $E$ as the last columns and taking
a determinant multiplies the new determinant by $\pm M_N$.

## 2. A Cauchy kernel giving the correction rows

Let $Y$ be the matrix of [the base problem](rh.md), $Z=z+d(z)$.
Define the two columns
$$
 U(z)=\tfrac12Y(z)(Z^{-g},Z^g,0,0)^t,\qquad
 V(z)=\tfrac1{2d(z)}Y(z)(Z^{-g},-Z^g,0,0)^t .
$$
Both are polynomials, since the symmetric Laurent polynomials in
$Z$ are polynomials in $z$ and the antisymmetric ones are $d$ times
such polynomials. Use the row
$$
 B(\xi)=d(\xi)(Z(\xi)^g,-Z(\xi)^{-g},0,0)Y(\xi)^{-1}.
$$
Then $BU=0$, $BV=1$ at coincident nonreal arguments. The combination
of the four rows of $Y$ with coefficients $B(\xi)$ has its last two
entries $u(\xi)=v(\xi)=0$ at $\xi$. Write its first two entries as
$P^*(Z),P^*(1/Z)$ for a Laurent polynomial $P^*(X)$. Thus
$$
 p_\xi(X)=P^*(X)/(J(X)-\xi)
$$
is orthogonal to all $n$ columns. In detail, for nonreal $\xi$
the subtraction in (9) gives $u(z)=(z-\xi)u_{p_\xi}(z)$.
From $v(\xi)=0$ the zeroth moment of $p_\xi$ vanishes. The
vanishing moments of $u$ through degree $n-2$ then give all
moments of $p_\xi$ through degree $n-1$ by induction.

For an amplitude define its even and odd coordinates as
$$
 \left(\frac{Z^{-g}p(Z)+Z^gp(1/Z)}{2},
       \frac{Z^{-g}p(Z)-Z^gp(1/Z)}{2d}\right).
$$
For (J1) these equal $(P/f,D/f)$ evaluated at $1/z$.
For $p_\xi$ they equal
$$
 \left(\frac{B(\xi)U(z)}{z-\xi},\frac{B(\xi)V(z)}{z-\xi}\right).
 \tag{J3}
$$
Write $B_i$ for the Taylor coefficients in the expansion at
$\xi=1$, through degree $\kappa-1$, justified in §4 below.
Take the coefficient of $(\xi-1)^{i-1}$ in (J3) for $1\le i\le\kappa$.
The resulting amplitude is still orthogonal. For fixed $n$ take
$\xi=1+i_{\mathbb C}y$, $y\downarrow0$, with $i_{\mathbb C}^2=-1$.
In the integrals expand $1/(t-\xi)$ at $1$. The remainder after
$\kappa$ terms is at most $|y|^\kappa |t-1|^{-\kappa-1}$ for real
$t$. This is integrable against the row density and the second
kernel, since $h-\kappa\ge2$ and $1/(t-s)\le1/(t-1)$ on the right.
Away from one the original endpoint and infinity bounds suffice.
The expansion of the coefficient row $B$ can therefore be used
term by term to this finite order.

In the even coordinate the resulting coefficient has no pole at
$z=1$, by expanding $BU=0$ to degree $i-1$. In the odd coordinate
the principal part is exactly $(z-1)^{-i}$ by $BV=1$. These
correspond to unit triangular combinations of the appended rows,
whose odd coordinates are
$$
 (-1)^{h-i} z^{g-1+i}(z-1)^{-i}.
$$
Subtract these combinations from the orthogonal amplitudes. The
differences are ordinary polynomials in $X$ of degree $<n$. Indeed
the coefficients extracted from $p_\xi$ have possible finite poles
only at $1$ and $0$, are bounded at $0$ and are $O(X^{n-1})$
at infinity since $P^*$ is supported on $[-1,n]$. The appended
amplitudes have these same pole bounds, with growth $O(X^{2g})$
at infinity and no poles over $z=0$. The principal parts at one
cancel in the two coordinates, so the singularity there is removable.

Write $A$ for the base moment matrix of (9) and
$t_*(z)=(T_{|j-g|}(z))_{0\le j<n}$ for its Chebyshev column.
To specify the two triangular changes, put
$$
 \begin{aligned}
 (T_D)_{ir}&=(-1)^{h-i}\binom{g-1+i}{i-r}
       &&(1\le r\le i\le\kappa),\\
 (T_E)_{jr}&=(-1)^{h+r}\binom{C-1-r}{j-r}
       &&(0\le r\le j<\kappa).
 \end{aligned}
$$
Set the other entries to zero. The first matrix lists the
coefficients of $(z-1)^{-r}$ in the appended odd coordinates.
Thus subtracting row $i$ of $T_D$ times the orthogonal amplitudes
from appended row $i$ gives a polynomial with moment row
$(G_0)_{i,:}$. Its even coordinate is the negative of that
combination of the even coordinates in (J3). Consequently
$$
 \big(-T_D^{-1}G_0 A^{-1}t_*(z)\big)_i
    =H_i^*(z)=\sum_{\ell=0}^{i-1}
           \frac{B_\ell U(z)}{(z-1)^{i-\ell}},
 \qquad 1\le i\le\kappa .
 \tag{J4}
$$
In particular $H_i^*$ is a polynomial. For the column change
write $T_{:,r}=[u^r]t_*(1+u)$ for $0\le r<\kappa$.
Substituting $t=1+x$ into $P_i(t)$ sends the power $u^r$
to $(-1)^{h+r}x^{h+r}(1+x)^{C-1-r}$ including the prefactor.
This gives $E=T T_E^t$. Both triangular matrices have diagonal
entries of modulus one. We apply their inverses to whole rows
and columns before estimating any entry. Thus no norm of these
growing changes of basis enters the determinant bound.

## 3. A fixed circle about one

Use
$$
 r_0=.0017,\qquad R=r_0^2,\qquad \tau=5.72r_0,\qquad
 a=h/n,\quad a_3=H/n,\quad \gamma=g/n,\quad c_0=\Re g_1(1)=\Re g_2(1).
$$
Here $\tau$ is the real phase tolerance. We write $2\pi i$
explicitly for the constant called $\tau$ in [the ratio table](rh.md#4-ratios).
The necessary bound on the whole circle $|z-1|=R$ is
$$
 \left|\Re g_j(z)\mp\gamma\log|Z(z)|-c_0\right|\le\tau
 \quad (j=1,2\text{ respectively}).
 \tag{J5}
$$
We also need $|y_3(1+x)|\le1000$ for $0\le x\le R$.

Here is the verification in [endpoint.py](endpoint.py). In the
quartic $\mathcal P(z,y)$ of [the curve](curve.md), expand
$\mathcal P(1+w,y)=\sum A_{ji}w^i y^j$. At $|y|=1000$,
$|w|\le R$, the term $A_{10}y$ dominates the sum of all other
moduli by the bounds $.4752>.2128$. Hence exactly one root
is inside. This gives the assertion for sheet $3$, the finite
root at $1$.

Set $w=u^2$ and $y=a/u^2+v/u$. The substituted quartic has
the form
$$
 c v^2-b_*+\sum_{i>0,j\ge0} a_{ij}u^i v^j .
$$
Indeed the apparent negative powers vanish by the double root
at $a$ in the scaled polynomial at one. The expression
$u^2\mathcal P(1+u^2,\xi/u^2)$ is polynomial in $u^2,\xi$ with
constant term in $u$ equal to $2\xi(\xi-a)^2(\xi+q/n)$.
Substituting $\xi=a+u v$ thus gives exact divisibility by $u^2$.
The terms indexed by $j,i$ above contribute powers $2(i-j)+m$
of $u$ and $m$ of $v$ for $0\le m\le j$, with coefficients
$A_{ji}\binom jm a^{j-m}$. The least possible power before
cancellation is $-2$. Even powers of $u$ have only even powers
of $v$. The code checks $c>.01591$, $2.703<\sqrt{b_*/c}<2.704$
and
$$
 \sum_{i>0,j\ge0}|a_{ij}|r_0^{i-1}(2.704+180r_0)^j
       <13.947<14.608<c\cdot180(2\cdot2.703-180r_0).
$$
Thus Rouché on circles of radius $180|u|$ centered at
$\pm\sqrt{b_*/c}$ places one root in each disk for
$0<|u|\le r_0$. These are sheets $1,2$, by their limiting
behavior and the absence of further branch points there. By the
derivative identities in [the compactness proof](compact.md),
after subtracting the signed $\gamma\log Z$, the derivatives
of the two phases with respect to $u$ are
$2v+2a_3 u/(1+u^2)$. Integrating radially proves (J5)
since $2\cdot2.704+r_0(180+a_3/(1-R))<5.72$.

## 4. From a fixed circle to both faces of the slit

**Uniformity and input.** Fix $\sigma>0$. Suppose the matrix solution
of [the row problem (9)](rh.md) exists on a closed arc
$\mathcal A_\sigma\subset\{|\alpha|=1\}$ of positive length
and on $|\beta|\le e^{-\sigma N}$ for all sufficiently large
$N/128$. The shared input is conclusion 2 of
[the compactness argument](compact.md#2-bounds-to-prove)
at the nominal size on that same parameter set. It remains an
**explicit hypothesis**. Its earlier formulation is in
[#138 at 0953500](https://github.com/alephnan/CatalanTranscendence/blob/0953500476b09eb39a833b51a430cea2459e5f81/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional/compact.md#2-bounds-to-prove).
The [revised reflection calculation](compact.md#reflection-fixes-the-offset-and-parity)
uses the arc $\pi/4\le\arg\alpha\le3\pi/4$ under the curve and
marked-chart hypotheses. This implication works on any arc
satisfying the stated input.
For the measure application take the empty prefix of
[the word in §5](rh.md#5-using-the-compactness-bound) on the same
arc and disk used for every step of the determinant telescope.
The growing order $\kappa$ is never a prefix offset. This hypothesis
still awaits independent review. The equal-order irrationality bound
plays no role. More explicitly, put
$$
 D_l=\operatorname{diag}(e^{nl_1},\ldots,e^{nl_4}),\qquad
 \mathcal S=D_lY(I+a(z) Z^{2g} E_{21})
                    \operatorname{diag}(e^{-n g_j(z)}).
$$
Our $D_l$ is the exponential $e^{nD_l^{\rm rh}}$, where
$D_l^{\rm rh}=\operatorname{diag}(l_i)$ is denoted by $D_l$ in
[the kernel normalization](rh.md#5-using-the-compactness-bound).
Here $a(z)$ is the lens coefficient in (12), distinct from the
number $a=h/n$ in §3. On each fixed compact set avoiding the
marked points, up to both faces of the cuts, assume
$\|\mathcal S\|+\|\mathcal S^{-1}\|\le C_{\rm set}$ for all
sufficiently large scales. The inverse bound there also follows
from the direct bound and $\det\mathcal S=d$. Constants and
starting indices may depend on $\sigma$ and the fixed sets.
They are independent of $\alpha,\beta$ in these ranges. This
matrix input is stronger than a scalar determinant bound.

**Endpoint reduction.** Under this input the inverse row on
$z=1+x$ satisfies
$$
 \|e_3^tY_\pm(1+x)^{-1}D_l^{-1}\|\le C e^{-n\Re g_3(1+x)}
                         \qquad (0<x\le R) .                     \tag{J6a}
$$
The two rows agree there and have a common finite limit at
$x=0$ with the same bound. We use the exact inverse jumps
and compact bounds on a fixed annulus. Its inner radius is
independent of all indices.

First the estimate on the fixed circle gives
$$
 \|B(z)D_l^{-1}\|\le C e^{n(-c_0+\tau)},\qquad
 \|D_l U(z)\|\le C e^{n(c_0+\tau)}
                             \qquad (|z-1|=R).                   \tag{J6}
$$
Indeed in the inverse row before the diagonal phases one obtains
$d((1-a(z))Z^g,-Z^{-g},0,0)$. In the direct column the
coefficients are $(Z^{-g},(1-a(z))Z^g,0,0)^t/2$.
Use $|1-a(z)|\le2$ and (J5). The same computation gives
$\|D_l U(z)\|\le C e^{Nc(z)}$ on any fixed compact set off the
marks with $c$ of [§3 of the main proof](proof.md). The radius
$R=.0017^2$ is smaller than the distances from 1 to the nearest
other marks, by the brackets for $s_2,m_1$ in
[the curve certificate](curve.md#2-all-branch-points).

### Two inverse rows

Set $w=z-1$, $W(z)=z^b(1-z)^q$ and
$R_j=e_j^tY^{-1}D_l^{-1}$ for $j=3,4$. The shear in $\mathcal S$
does not affect these rows in $Y^{-1}D_l^{-1}$, so on the
circle we have $\|R_j\|\le C e^{-n\Re g_j}$ on both faces.
On the right slit the jump from $Y_-$ to $Y_+$ is right
multiplication by
$$
 I+2\pi i\,\lambda(z)
      (w_o Z^{-g} E_{13}+w_i Z^g E_{23}) .
$$
The increment squares to zero, with zero last two rows. On the
left slit it is right multiplication by $P_{12}(I+W E_{34})$,
where $P_{12}$ interchanges coordinates one and two. Inverting
these two matrices gives
$$
 \begin{array}{c|cc}
       & R_{3,+}-R_{3,-} & R_{4,+}-R_{4,-}\\ \hline
 0<w<R  &0&0\\
 -R<w<0 &-W R_{4,-}&0 .
 \end{array}                                                     \tag{J6b}
$$
With $L(w)=\log w/(2\pi i)$ for $-\pi<\arg w<\pi$, both
$$
               R_4,\qquad J_3=R_3+L(w)W(z)R_4                     \tag{J6c}
$$
are therefore holomorphic on the punctured disk. The continuation
across the open rays follows from the analytic jumps, or by gluing
continuous boundary values on compact subintervals. For fixed
$n,\alpha,\beta$, [the endpoint contour in §2](rh.md) gives
bounded entries of $Y$ near 1 up to both faces. Since $\det Y=d$,
cofactors give $R_j=O_{n,\alpha,\beta}(|w|^{-1/2})$.
As $q\ge1$, (J6c) has the same order. Both single-valued
singularities are removable. This step needs no uniform
cofactor constant.

Here a fixed-circle estimate can even use the original radius
$R$ for $R_4$. Put
$$
              M_4=\max_{|z-1|=R}(-\Re g_4(z)),
$$
including either boundary value. By the maximum modulus principle
applied to the scalar entries,
$\|R_4\|\le C e^{n M_4}$ throughout the closed disk. Sheet 3 has a
single holomorphic phase $G_3$ there after adding imaginary
constants on the two sides. Indeed its derivative is $y_3$,
the unique root inside $|y|<1000$ from §3, hence analytic and
real on the real diameter. Integrate from $1$ with value
$\Re g_3(1)$ and use reflection to get
$\Re G_3=\Re g_3$ on each face. Put
$M_3=\max_{|z-1|\le R}\Re G_3(z)$.

Choose **one fixed** radius $0<r_*<R$ so small that
$$
       M_3+M_4+(b/n)\log(1+R)+(q/(2n))\log r_*<-1 .              \tag{J6d}
$$
All terms except $\log r_*$ are determined by the fixed design,
with $q/n=405/7424>0$. For $0<|w|\le r_*$, $q\ge2$, on both sides,
$$
 \begin{aligned}
 \|e^{n G_3} L(w) W R_4\|
 &\le C |L(w)|\, |w|^{q/2}
         \exp(n(M_3+M_4))(1+R)^b r_*^{q/2}\\
 &\le C' e^{-n},
 \end{aligned}
$$
since $t(1+|\log t|)$ is bounded for $0<t\le1$.
On the circle $|w|=r_*$ the compact input bounds
$e^{nG_3}R_3$ on both faces by a constant independent of
$n,\alpha,\beta$. The product $e^{nG_3}J_3$ is holomorphic
through the center, so its bound on this circle holds in the
whole smaller disk. Undo (J6c) with the exponentially small
term just estimated. For each fixed $n$ that term tends to zero
at the center. The fixed closed annulus $r_*\le|w|\le R$ is
covered by the original compact input. This proves (J6a)
without changing the parameter set or taking any limit of the
compactness constants.

### Jump and all Taylor coefficients

The row $B$ has no jump on $1-R<z<1$. The exchange of the first
two coordinates is canceled by changing $d$ to $-d$ and $Z$ to
$1/Z$. The last-column shear has no effect there. On $z=1+x$
with $0<x\le R$, inverting the right jump preceding (J6b) gives
$$
             (B_+-B_-)D_l^{-1}
        =-2\pi i\,d(z)\lambda(z)(w_o-w_i)R_{3,-}(z).
$$
Here $|d\lambda|=x^h(1+x)^{-H}$ and the weights are bounded.
By (J6a) the jump is at most $C e^{n j(x)}$, where
$$
     j(x)=-\Re g_3(1+x)+a\log x-a_3\log(1+x).
$$
The row phase is negative on $I_6$ by the
[phase comparison](compact.md#1-curve-and-normalization).
At $x=R$ this yields
$j(R)\le-\Re g_1(1+R)+\gamma\log|Z(1+R)|\le-c_0+\tau$.
Also $xj'(x)\ge a-(1000+a_3)R>.06$ by §3. Integration gives
$$
 \|(B_+-B_-)D_l^{-1}\|
       \le C e^{n(-c_0+\tau)}(x/R)^{.06n}.                      \tag{J7}
$$
In particular there is no negative power of $x$ in this bound.

### Estimates up to and along either face

Put $\widehat B(w)=B(1+w)D_l^{-1}$, $M=e^{n(-c_0+\tau)}$
and $\nu=.06n$. We need a finite Taylor expansion at the tip.
In particular a vertical approach in (J3) must give the same
coefficients as either boundary value. We prove this with a
remainder uniform in $\kappa$.

The proof of (J6a) bounded $e^{nG_3}R_3$ on the entire punctured
disk off the left slit. By (J6b), $R_3$ continues across the open
right slit. Hence the jump $\widehat B_+(x)-\widehat B_-(x)$
continues into $0<|u|\le R/4$, $|\arg u|\le\pi/4$ as
$$
 \Delta(u)=-2\pi i\,(w_o-w_i)u^h(1+u)^{-H}R_3(1+u).
$$
For $t=|u|$ put $j(u)=-\Re G_3(1+u)+a\log t-a_3\log|1+u|$.
Since $|G'_3|\le1000$ on the disk, integration along the
segment from $R$ to $u$ gives
$$
 j(u)-j(R)\le a\log(t/R)+2R\left(1000+\frac{a_3}{1-R}\right)
                 \le .06\log(t/R).
 \tag{J7a}
$$
Indeed the constant term is less than $a-.06$ by
[the rational check](endpoint.py), and $\log(R/t)\ge\log4>1$.
Thus $\|\Delta(u)\|\le C M(t/R)^\nu$ throughout the sector.
On $R/4\le u\le R$ the same bound follows from (J7).

For each fixed size $B$ is bounded near $1$ since $d$ cancels
$\det Y$. The inner circle in the slit-disk Cauchy formula
therefore disappears for fixed $w\ne0$ off the slit. The upper
lip runs from $0$ to $R$, so the formula is
$$
 2\pi i\,\widehat B(w)
   =\int_{|u|=R}\frac{\widehat B(u)}{u-w}\,du
     +\int_0^R\frac{\Delta(u)}{u-w}\,du .
$$
Take $0<|w|\le R/8$. For $\Im w>0$ deform the first quarter
of the slit to the ray of angle $-\pi/4$ followed by the circular
arc back to $R/4$. For $\Im w<0$ use $+\pi/4$. The pole stays
outside the swept sector. By (J7a) the inner arc contributes
zero in the limit.
The deformed integrals give the respective boundary values by
continuity, even for $w$ on the positive ray. On the new ray
the angular separation is at least $\pi/4$, and on the other
pieces $|u|\ge R/4$. Hence $|u-w|\ge |u|/2$ everywhere.

Expand the Cauchy kernel through degree $\kappa-1$ with remainder
$w^\kappa/(u^\kappa(u-w))$. For the coefficient of degree $j$
the two deformations can both be returned to the original slit,
since $\nu-j>0$ and the kernel is then $u^{-j-1}$. The circle
uses (J6) and the straight slit costs at most $C M$ times
$$
 \int_0^R t^{-j-1}(t/R)^\nu\,dt=\frac{R^{-j}}{\nu-j}.
$$
For the remainder divided by $w^\kappa$, the ray and straight
part cost at most twice this bound with $j=\kappa$. The connector
costs at most $C M R^{-\kappa}4^{\kappa-\nu}$ by its length.
The outer circle costs at most $C M R^{-\kappa}$. Since
$\nu-\kappa=(9286/25)N/128$, we have on **both** closed sides
$$
 \begin{aligned}
 \|B_j D_l^{-1}\|&\le C M R^{-j} &&(0\le j<\kappa),\\
 \left\|\widehat B(w)-\sum_{j<\kappa}B_j D_l^{-1}w^j\right\|
        &\le C M (|w|/R)^\kappa &&(0<|w|\le R/8).
 \end{aligned}                                                     \tag{J8}
$$
In particular the two limits agree at zero. Summing the geometric
majorant gives $\|\widehat B_\pm(x)\|\le C M$ for $0\le x\le R/8$.
For $R/8\le x\le R$ use the shear calculation of (J6) on this
fixed annulus and the radial proof of (J5), which works at every
smaller radius with the same $\tau$.

One can also recover the coefficients as limits of the derivatives
on either face. Differentiate the deformed integrals $j$ times
and divide by $j!$. For $|w|\le R/(8\kappa)$ and $0\le j\le\kappa$,
on $|u|\ge R/4$ the kernel is bounded by
$|u|^{-j-1}(1-1/(2\kappa))^{-j-1}\le4|u|^{-j-1}$ by Bernoulli's
inequality. On the ray the cost relative to $C M R^{-j}$ is
at most $2^{j+1}4^{j-\nu}/(\nu-j)$, bounded since $\nu>2\kappa$.
Dominated convergence for each fixed size gives the same derivatives
at zero from both sides. More precisely, put
$D_{j,\pm}(x)=\widehat B_\pm^{(j)}(x)/j!$. For either face and
$0\le x\le R/(8\kappa)$ we have
$$
 \begin{aligned}
 \max_{0\le j\le\kappa}R^j\|D_{j,\pm}(x)\|&\le C M,\\
 \max_{0\le j<\kappa}R^j\|D_{j,\pm}(x)-B_jD_l^{-1}\|
                  &\le C M\kappa x/R .
 \end{aligned}                                                     \tag{J8a}
$$
The second line follows by integrating
$D_{j,\pm}'=(j+1)D_{j+1,\pm}$. Only the evaluation range
shrinks here. The contours and all compact sets used to obtain
the constant were fixed before choosing $j$ or $N$.

The [fixed-disk supplement](uniform.md) retains the strict J5 margin
and proves the derivative estimate on $|w|\le R/16384$ through
every order below $h$ for the nominal Taylor row. At the nominal
third inverse row the first logarithmic obstruction occurs at $q$.
Both exceed $\kappa=74k$. The extension to a nonempty prefix
requires the normalized matrix bounds there as well. The four
blocks below use only the nominal hypothesis.

## 5. Costs in a bordered determinant

Consider the block of pairings
$$
 \begin{pmatrix}
 v(\xi)^t A^{-1}t_*(\zeta)& v(\xi)^t A^{-1}E\\
 G_0 A^{-1}t_*(\zeta)& G_0 A^{-1}E
 \end{pmatrix},
$$
with any number of ordinary rows and columns. Apply $-T_D^{-1}$
to the bottom rows and $(T_E^t)^{-1}$ to the right columns. By (J4)
and $E=T T_E^t$ the transformed array is exactly
$$
 \begin{pmatrix}
 K_N(\xi,\zeta)&[u^j]K_N(\xi,1+u)\\
 H_i^*(\zeta)&[u^j]H_i^*(1+u)
 \end{pmatrix}.
 \tag{J9}
$$
The same two changes work for every choice of ordinary variables,
including repeated points and every allowed deletion. In §4 of
[the main proof](proof.md) the deleted coordinates are extracted
only in ordinary variables, so these changes commute with extraction.
The determinant of a square array changes at most by a sign.

Take a fixed compact $K_\xi\subset\mathbb C$, possibly meeting
the marks. Let $K_\zeta$ be compact, avoiding the marks, with
$|\zeta-1|>R$. We will also use the fixed circle $|\zeta-1|=R$.
Each entry in (J9) is bounded by the product of its row and column
factors below, up to uniform $e^{o(N)}$.
$$
\begin{array}{c|c}
 \text{row or column}&\text{factor}\\\hline
 \xi & e^{Nr(\xi)}\\
 \zeta & e^{Nc(\zeta)}\\
 i=1,\ldots,\kappa\text{ appended row}
    & R^{-(i-1)}e^{n(-c_0+\tau)}\\
 j=0,\ldots,\kappa-1\text{ endpoint column}
    & R^{-j}e^{n(c_0+\tau)}
\end{array}
$$
### The four entries on one parameter set

Keep the $\sigma$, arc and $\beta$-disk of §4. To apply this
to the determinant, require the determinant estimate of (2)
on **this very arc**. Two separate existence assertions for
arcs would allow disjoint arcs. For any fixed tolerance
$\epsilon>0$ use the union of $K_\xi,K_\zeta$, the endpoint
circle, the fixed annuli of §4 and the auxiliary boundaries in
the proof of (3). Only the compact pieces off the marks use
the matrix bound. Take the largest of their finitely many
starting indices before letting $N$ grow.

1. **Ordinary row and column.** Substitute the normalized matrix
   and its inverse in [the numerator identity (10)](rh.md).
   The fourth inverse row contributes $e^{Nr(\xi)}$, the direct
   column $e^{Nc(\zeta)}$, by the shear calculation in §4.
   This proves the numerator estimate of (2) on this parameter
   set. Use the maximum-modulus argument of
   [the main proof, (3)](proof.md) to fill marked points and
   divide by $\zeta-\xi$ including the diagonal, with loss
   $e^{o(N)}$ on each fixed product of compact sets. This
   gives $e^{Nr(\xi)+Nc(\zeta)+o(N)}$ for $K_N$ itself.

2. **Ordinary row and endpoint column.** The entry is the
   coefficient of $(\zeta-1)^j$ in $K_N(\xi,\zeta)$.
   Apply part 1 with the circle $|\zeta-1|=R$ included in the
   second compact set. By (J5), $Nc(\zeta)\le n(c_0+\tau)$
   there. The Cauchy bound is $R^{-j}$ times
   the supremum, giving $R^{-j}e^{Nr(\xi)+n(c_0+\tau)+o(N)}$.

3. **Appended row and ordinary column.** The entry
   is $H_i^*(\zeta)$ of (J4). As $|\zeta-1|\ge R$, (J8) and
   the direct-column estimate give the bound
   $$
   \begin{aligned}
       |H_i^*(\zeta)|
       &\le C e^{n(-c_0+\tau)+Nc(\zeta)}
           \sum_{\ell=0}^{i-1} R^{-\ell}|\zeta-1|^{-(i-\ell)}\\
       &\le (C\kappa/R) R^{-(i-1)}
                       e^{n(-c_0+\tau)+Nc(\zeta)} .
   \end{aligned}
   $$
   The same inequality holds on the circle $|\zeta-1|=R$
   by (J6), with $Nc(\zeta)$ replaced by $n(c_0+\tau)$.

4. **Appended row and endpoint column.** The entry
   is the coefficient of $(\zeta-1)^j$ in the **polynomial**
   $H_i^*(\zeta)$. By part 3 on the circle this is at most
   $$
                 (C\kappa/R)R^{-(i-1)-j}e^{2n\tau}.
   $$
   Only finitely many Laurent terms were estimated on that
   circle. Their negative powers cancel by (J3)–(J4). Cauchy
   extraction applies to the resulting polynomial, so it
   requires no larger radius of convergence of the inverse row.

In particular, after dividing each entry of (J9) by its row and
column factors, the maximum over **all four blocks** is at most
$$
 C_\epsilon (1+\kappa/R)e^{\epsilon N}
$$
for all sufficiently large $N/128$, uniformly on the original arc
and disk. For a fixed $\epsilon>0$, take (3) with loss $\epsilon$
for the first two blocks. The last two use (J8) with a single
constant for all $i,j$.
Take the limsup of the log divided by $N$, then let
$\epsilon\downarrow0$. This gives the claimed $e^{o(N)}$
per entry. The determinant has $O(N)$ rows in the application.
Each term in its expansion uses every endpoint factor exactly once. The sum over permutations costs
at most $e^{O(N\log N)}$. The uniform entry losses together
cost $e^{o(N^2)}$.

The product of all endpoint factors is
$$
 R^{-\kappa(\kappa-1)}e^{2n\kappa\tau}
 \le e^{F_1 N^2},\qquad F_1=4.91496 .
$$
The [replay](replay.py) verifies the inequality by bounding the
logarithm, even with $\kappa^2$ in place of $\kappa(\kappa-1)$. At large $\kappa$ this is a calculation of the displayed product. Direct numerical values of the endpoint block at those sizes are unavailable.
The new entries are polynomials in the ordinary variables, of
degree at most $n-1$ in each $\xi$ just as before. Alternation of
those variables in ordinary rows, and separately of the $\zeta$
variables in ordinary columns, is preserved.
