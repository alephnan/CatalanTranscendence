# Local estimates for the normalized rows

This supplies the marked-disk argument of [the compactness proof](compact.md).
Notation, including the choice of lens and the actual offset parameters,
is as in (9) and (12). We use the simple and hard edge models of
[Litsey, G239 §7][lit]. Only bounds on **fixed annuli** are needed.
The holomorphic row inside each disk will be bounded by the maximum
principle from those annuli.

Throughout we can subtract imaginary constants from the local phases
separately above and below. The changes are constant scalars of modulus
one after exponentiation. Logarithms of nonzero analytic factors are
taken on each local disk. The following operations have uniform bounded
norm and inverse on closed annuli within a sufficiently small disk.

* Use analytic nonvanishing factors from the finitely many offsets,
  including the powers $Z^{\pm(G_0-g)}$ on the relevant sides and
  unit factors $\alpha$.
* Use the switches in [§1 of the compactness proof](compact.md)
  wherever the exponent inequality is strict. Use the ordinary gap
  or interchange charts of its §3 on disjoint pairs of indices.

We may therefore prove annular comparability in any of the equivalent
coordinates below. For the pointwise order bounds on limits we track
the behavior of these factors as the annulus shrinks. All ordinary
nonzero analytic factors used near the special point tend to finite
nonzero values on each side. Any exponentially small shear is first
sent to zero at a fixed point before approaching the endpoint.

## 1. A simple edge

Here is the local calculation used at each of the six simple edges.
Use a pair of entries $X=(X_1,X_2)$ with jump
$$
             X_{1,+}=X_{1,-},\qquad X_{2,+}=X_{2,-}+X_{1,-}.
$$
The original entries are bounded locally for each fixed size.
Let $E_1,E_2$ be the phases for this pair. After the rephasing
above, their mean $M$ is analytic and
$$
        (E_1-E_2)/2=-\tfrac23 f^{3/2}.
$$
Here $f$ is a real conformal coordinate vanishing at the edge,
positive in the gap and negative on the band, with the principal
power on the slit plane. Indeed the derivatives are two sheets
with a common analytic addition, conjugate on the band and real
in the gap. Their half-difference integrates to a nonzero analytic
unit times the $3/2$ power in a coordinate increasing into the gap,
with the indicated negative sign from the gap inequality. Taking
the analytic $2/3$ power of the positive unit gives $f$. If $f$
reverses orientation on the real line, multiply $X_1$ by $-1$
and use upper and lower in the $f$ coordinate for the jump.
This restores the displayed jump.

Write $\omega=e^{2\pi i/3}$, $A(v)=\operatorname{Ai}(v)$,
$B_+(v)=-\omega^2 A(\omega^2 v)$ and $B_-(v)=\omega A(\omega v)$.
Then $B_+-B_-=A$ by [DLMF 9.2.12](https://dlmf.nist.gov/9.2.E12).
Use
$$
 \Psi_\pm=\operatorname{diag}(n^{1/6},n^{-1/6})
 \begin{pmatrix} A(v)&B_\pm(v)\\ A'(v)&B_\pm'(v)\end{pmatrix},
 \qquad v=n^{2/3}f .
$$
The primes differentiate in $v$. The determinant is the same
nonzero constant on both sides. It is constant by the Airy equation
and nonzero by the decreasing and increasing solutions on the
positive ray. The row
$$
                       \widehat X=e^{-nM} X\Psi_\pm^{-1}
$$
is holomorphic on the disk. The jump cancels, and at the center
boundedness for fixed size removes the possible singularity.

We give the annular bounds explicitly. Normalize the two columns of
$\Psi_\pm$ by $e^{2v^{3/2}/3},e^{-2v^{3/2}/3}$ respectively. In
the sector $|\arg v|\le 2\pi/3$ the entries in the two rows are
$O(|f|^{-1/4})$ and $O(|f|^{1/4})$, uniformly on fixed annuli for
large $n$. This uses the leading asymptotics of
[the Airy function](https://dlmf.nist.gov/9.7.E5) and
[its derivative](https://dlmf.nist.gov/9.7.E6) on closed subsectors
of $|\arg v|<\pi$, including the arguments rotated by $\mp2\pi/3$.
For $|\arg v|\ge2\pi/3$, replace the first column before normalization
by the first minus the second above, the first plus the second below.
Thus it uses $B_-$ above and $B_+$ below, on sectors strictly inside
the Airy asymptotic range after rotation. The same two bounds follow.
Undoing this last shear on the normalized columns costs at most a
bounded factor there, since $\Re v^{3/2}\le0$. These estimates also
hold on closed subsectors overlapping the dividing rays by a small
fixed angle. The fixed determinant gives bounded inverse on each
fixed annulus. Consequently $X_j e^{-nE_j}$ and the holomorphic
row are comparable there, and if the latter stays bounded in the
disk then each ordinary limit has growth $O(|f|^{-1/4})$ at the edge.
The bounds use only fixed-angle sectors, so the constants for the
limiting powers are independent of the annulus as it shrinks.

### Row and column edges

At $u_L,m_1,m_2$ and $s_1,s_2$ take the shearing pair $i,j$ of
[the ordinary calculation](compact.md), and put
$$
 X=(a_0 e^{nD}\widetilde Y_i,\widetilde Y_j),\qquad
 E_1=g_i+D,\qquad E_2=g_j .
$$
The nominal exponents in $D$ cancel the extra terms of the derivative
difference, so $E_1'-E_2'=y_i-y_j$. The required gap sign is $R<0$
or $S<0$. The unused entries are ordinary. In particular on the column
band they constitute the pure interchange of the first two indices
after the switch from $\beta$ to zero. This proves the listed bounds
at the five edges.

### The edge $c_b$

With $A_1=Z^{-G_0}Y_1$, $A_2=Z^{G_0}Y_2$ take
$$
 X=(A_1+A_2,\ \pm A_2),\qquad
 E_1=g_1-\gamma\log Z,\qquad E_2=g_2+\gamma\log Z
$$
using $+$ above and $-$ below in the original variable. Interchange of
$A_1,A_2$ gives the required jump. The derivative difference is
$y_1-y_2$ and the gap sign is $-V<0$ on the left. Where the
left lens is used, the first entry is precisely the sum needed in
(12) after removing $Z^{G_0}$. On the other side of the lens the
first entry required there is $A_1$, up to the exponentially small
$\beta$ correction. The change from $A_1+A_2$ to $A_1$ is bounded
with bounded inverse after normalization because $V\le0$ in that
sector. This follows from the local $3/2$ power above, since the
lens leaves to the upper right at angle $\pi/3$ and by reflection
below. More explicitly, the outside sector abuts the band, and
$\Re f^{3/2}\le0$ there after shrinking the disk. Its interior edge
in the $f$ coordinate is close to angle $\pm2\pi/3$. At the band
boundary the real part is zero. The remaining entries use ordinary
continuation. This supplies the sixth edge.

## 2. The hard edge $-1$

Continue to use $A_1,A_2$ as at $c_b$. The sum $A_1+A_2$ and the
quotient $(A_2-A_1)/d$ are regular across this point, since $Z$
and $1/Z$ exchange and their difference is $2d$. Use
$$
 D_*=(h/n)\log(1-1/z)-(C/n)\log(-z),\quad
 E_1=g_1-\gamma\log Z+D_*,\quad E_3=g_3,\quad E_2=g_2+\gamma\log Z .
$$
The first and third derivatives are $y_1,y_3$. Their phases can be
rephased so that
$$
 M=(E_1+E_3)/2\text{ is regular},\qquad
 b_*=(E_1-E_3)/2=(z+1)^{1/2}u_*(z),\quad u_*(-1)>0 .
$$
Indeed the row phase vanishes at $-1$ and the coefficient of the
inverse square root of $y_1$ is positive on the right by
[the sheet verification](curve.md). Here $u_*$ is analytic, with
the square root cut to the left. Also $E_2$ and $g_4$ are regular
up to rephasing.

Choose an analytic unit $a_*$ so
$X=(a_* e^{nD_*}(A_1+A_2),Y_3)$ has jump
$X_{2,+}-X_{2,-}=2X_1/b_{*,+}$ on the left.
Explicitly the unit there is the continuation of
$-\pi i b_{*,+}\lambda e^{-nD_*}/2$ using (9).
The square-root factors cancel, and the remaining powers differ
only by fixed offsets and signs. On the right there is no jump.
Use the matrix
$$
 \mathcal B=
 \begin{pmatrix}
 \cosh(n b_*)& e^{-nb_*}/b_*\\
 b_*\sinh(n b_*)&-e^{-nb_*}
 \end{pmatrix}.
$$
Direct multiplication gives determinant $-1$ and the same jump,
since $b_{*,-}=-b_{*,+}$. Thus $e^{-nM}X\mathcal B^{-1}$ is
holomorphic on the disk. At the center, $X_1$ is bounded and $X_2$
grows at most like $1/|b_*|$ for each size. In the inverse the
only $1/b_*$ occurs in the first row, so the combined row also
has order of growth strictly below one and the singularity is
removable. Since $\Re b_*\ge0$ on a small slit disk (use the real
coordinate $b_*^2$), normalizing the two columns by $e^{-nb_*}$
and $e^{nb_*}$ gives bounds $O(1)$ and $O(|b_*|^{-1})$ respectively.
The inverse is bounded on fixed annuli.

Use the holomorphic row coordinate
$e^{-nE_2}(A_2-A_1)/(2d)$ for the second entry of (12). Indeed
$A_2=(A_1+A_2)/2+(A_2-A_1)/2$. The contribution of the sum in
$e^{-nE_2}A_2$ is exponentially small relative to its first
normalized coordinate, since $V$ is strictly positive here.
The remaining term has a factor $d$. The fourth entry is regular.
This proves the bounds $(0,1/2,-1/2,0)$ and annular comparability.

[lit]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex

## 3. Zero, one and infinity

For a local variable $w$ use
$$
 L(w)=\log w/(2\pi i),\qquad R(w)=-\log(-w)/(2\pi i)
$$
with principal logs. These have upper-minus-lower jump one on
the negative and positive rays, respectively. They have no jump
on the opposite rays. In the following three disks switch $a$
from $\beta$ to zero. This is allowed by strict room in the switch
estimate, taking the disks small enough for the given $\sigma$.

### Zero

The rephased $g_1,g_2$ interchange across the slit and extend
analytically after the interchange, including the center by
residue cancellation. For example subtract the imaginary part
times $i$ of each limiting value at zero. The derivatives match
after interchange and the real parts agree there. Use the first
two normalized entries in their given order above and interchanged
below. The rephased $g_3,g_4$ are analytic separately. Keep $u$
and use $v-R(z)W(z)u$ for the last entry before normalization.
Its jump cancels. The correction vanishes at zero and the
bounded singularity is removable. After normalization the multiplier
of the third entry in the correction is exponentially small on
each fixed sufficiently small annulus. Indeed the phases are
bounded up to zero, and the factor $|z|^B$ with $B/n$ bounded
below by a positive constant dominates any such fixed exponential
on a sufficiently small disk. The other factor $|1-z|^Q$ is at
most $e^{O(n)}$ there. This gives the bounded ordinary limits
and annular comparison.

### One

Put $w=z-1$. After rephasing to real values at the center, the
first two phases are one analytic function of $\sqrt w$ on the
two sheets, with equal center values, by their derivatives and
the simple splitting verified in [§2 of the curve note](curve.md).
The remaining two phases are ordinary analytic functions after
rephasing. For the first two coordinates use the sum and the
difference divided by $d$ of the two normalized entries. Both
are holomorphic since the entries exchange across the cut.
The inverse transformation has bounded coefficients at the center.

Continue the right jump $j=2\pi i\mathcal R_z(p)$ of (9) to this
disk as a function of $\sqrt w$, taking positive root on the right.
Write $j=j_e+j_o$ for its even and odd parts in that root.
Use upper and lower signs respectively in
$$
 \begin{aligned}
 C_*&=R(w)j_e\ \pm j_o/2,\qquad
 D_*=-L(w)^2 j_e/2+j_o/4,\\
 u_*&=u-C_*,\qquad
 v_*=v-W(z)\big(L(w)u_*+D_*\big).
 \end{aligned}
$$
Indeed $C_*$ has jump $j$ on the right and none on the left.
The jump of $D_*$ on the left is $C_*$ since there
$R=-(L_++L_-)/2$ and $j_{o,-}=-j_{o,+}$. It has no jump on
the right. Thus $u_*,v_*$ are single-valued and analytic at the
center by boundedness. They are the third and fourth coordinates
before multiplication by the respective phase factors.

On each fixed small annulus the corrections in these two normalized
coordinates tend to zero exponentially as linear functions of the
normalized input. To check this also for $j_e,j_o$, changing the
sign of the square root only exchanges $Z$ and $1/Z$, changes
the sign of $d$ and uses the same two values of $p$. The normalized
coefficients of those terms are bounded by
$e^{O(n)}|w|^{H_0-1/2}$ before the log factors, and those of
the terms containing $W$ gain $|w|^Q$ up to $e^{O(n)}$.
The constants in these exponentials can be taken independent of
the small radius by boundedness of the phases and of $Z^{\pm1}$
near one. Both $H_0/n$ and $Q/n$ stay bounded below by positive
constants. This gives comparison in both directions by triangularity.
Passing first to ordinary limits leaves bounded entries, as desired.

### Infinity

Write $g_i=\kappa_i\log z+l_i+\widetilde g_i(1/z)$ with
$\kappa=(1,0,0,-1)$ and the last functions analytic and zero at
the origin. The exponential phases are single-valued near infinity
because $n$ is an integer. Let $j_R,j_L$ be $2\pi i\mathcal R_z(p)$
with the right and left weights respectively. Each is single-valued
near infinity. Before normalization replace $u$ by
$$
                  u_*=u-R(z)j_R-L(z)j_L.
$$
The jumps cancel. Each density, at fixed size, is
$O(|z|^{m-G_0-C_0-1}+|z|^{G_0-C_0})$ by the support of $p$.
Both exponents are less than $-c n$ for some $c>0$ at large size.
The original integral in $u$ is $O(1/z)$ even up to its rays.
For $z$ close to a ray deform the remote part of that ray by
a fixed small angle away from $z$, using the analytic continued
density with this decay. The denominator on the remote part is
then bounded below by a positive multiple of $|t|+|z|$, with
any residue bounded by a constant times the density at $z$.
Thus $u_*$ is regular at infinity with value $c_0$.

After normalization of this modified row multiply by
$$
                     \operatorname{diag}(z^{-\nu},z^{-1},1,z^\nu),
                     \qquad \nu=m-n .
$$
The result is holomorphic in $1/z$ at zero. Its value is
$(v_{\infty,i}e^{-nl_i})_{i=1}^4$ by (9). On each fixed annulus
sufficiently near infinity, the normalized density corrections
are exponentially small. In fact, apart from logarithms, bounded
offset powers and $e^{O(n)}$, the coefficients have powers
$|z|^{n-g-C-1}$ and $|z|^{g-C-1}$, by the leading logs of the
phases. This proves the comparison assertion. If $h_\infty\to0$
with bounded holomorphic rows on a fixed smaller disk, the
limiting holomorphic rows vanish at its center. Undoing the
diagonal powers gives the four orders
$(\nu-1,0,-1,-\nu-1)$ in [the compactness proof](compact.md).

## 4. Coefficients for the ratios

Apply the preceding estimates to the matrix rows scaled individually
by $e^{nl_j}$ on row $j$, with uniform boundedness in the local
charts as obtained in [§5 of the compactness proof](compact.md).
At infinity, for $j=1,2$ the fourth chart entry has constant term
zero. The coefficient of $1/z$ is
$$
       e^{n(l_j-l_4)}\lim_{z\to\infty} z^{m+1} Y_{j4}(z).
$$
It is bounded by Cauchy's estimate at a fixed radius. At zero the
third and fourth corrections vanish at the center, giving the
two middle bounds of (13) by evaluation.

At one the last two correction terms likewise vanish at the center.
For the first two columns replace the second by the difference of
the second and first divided by $d$. After row scaling, the first
column at the center is $O(e^{n\Re g_1(1)})$ and the divided
difference is $O((1+n)e^{n\Re g_1(1)})$. Indeed undo the bounded
sum and divided difference coordinates and differentiate once in
$\sqrt w$. The derivatives of the exponential factors introduce
at most the additional factor $O(n)$, with the phases independent
of size. The other two scaled columns at the center are bounded by
constants times $e^{n\Re g_i(1)}$ for $i=3,4$. The determinant
after the column operation is one since $\det Y=d$. For either
of the last two diagonal inverse entries this operation leaves
the entry unchanged. Its cofactor uses both of the first columns
and the other one of the last two. Since $\sum g_i=\sum l_i=0$,
undoing the row scaling gives the last bounds of (13). This
completes the local argument.
