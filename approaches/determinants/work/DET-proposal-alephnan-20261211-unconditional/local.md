# Local estimates for the normalized rows

**Marked-disk lemma.** Fix $\sigma>0$ and the finite set of offsets
of [the row problem (9)](rh.md). Use $n=7424k$, $|\alpha|=1$,
$|\beta|\le e^{-\sigma n/58}$ and $F$ from [(12)](compact.md).
For every marked point $e$ there is a disk $D_e$ about $w=0$,
where $w=z-e$ at a finite point and $w=1/z$ at infinity. For each
admissible row there is a single holomorphic row $H_e$ on $D_e$.
On each sector of the punctured disk it is an invertible linear
change of $F$. For every $0<r<R$ with $A=\{r\le|w|\le R\}\subset D_e$
there are $C_A\ge1$ and $n_A$ such that for all $n\ge n_A$,
$$
 C_A^{-1}|F|_\infty\le |H_e|_\infty\le C_A|F|_\infty
 \qquad\text{on }A.
$$
This holds on both faces of every real or lens cut, uniformly in
the row, $\alpha,\beta$ and the offsets. Here $|\cdot|_\infty$ is
the largest entry modulus. Bounded $H_e$ on smaller disks give
the entrywise orders in [the table in §4](compact.md) for ordinary
subsequential limits, with the additional hypothesis $h_\infty\to0$
at infinity.

We construct the charts using the simple and hard edge models of
[Litsey, G239 §7][lit]. We use the matrix norm induced by right
multiplication of a row with the indicated norm. Rephasing by
imaginary constants on either face gives unit diagonal factors.
The other diagonal factors below are analytic units, including
$Z^{\pm(G_0-g)}$ and powers from the other offsets. Their moduli
and reciprocal moduli have finite maxima on each closed annulus
on each face. There are finitely many offsets, and the variable
factor $\alpha$ has modulus one. For a shear of coefficient $q$
the forward and inverse norms are both at most $1+|q|$. We track
the exponential parts of these changes below.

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
The primes differentiate in $v$. By the Airy equation the
Wronskian is constant. Evaluation at $v=0$ gives the same value
$W_A=(\omega^2-\omega)A(0)A'(0)\ne0$ on both sides.
The two diagonal powers of $n$ have product one. The row
$$
                       \widehat X=e^{-nM} X\Psi_\pm^{-1}
$$
is holomorphic on the disk. Its jump cancels because $B_+-B_-=A$,
and the entries are bounded at the center for fixed size, so the
singularity is removable. [Airy initial values and connection
formulas](https://dlmf.nist.gov/9.2)

Put $s(v)=2v^{3/2}/3$ with the principal power separately on
each face, and $P_\pm=\Psi_\pm\operatorname{diag}(e^{s(v)},e^{-s(v)})$.
Then $(X_1 e^{-n E_1},X_2 e^{-n E_2})=\widehat X P_\pm$.
There exist $L,C>0$ such that for $|u|\ge L$, $|\arg u|\le 2\pi/3$,
$$
 |e^{s(u)} A(u)|\le C|u|^{-1/4},\qquad
 |e^{s(u)} A'(u)|\le C|u|^{1/4}.
$$
Indeed $u^{1/4}e^{s(u)}A(u)$ and $u^{-1/4}e^{s(u)}A'(u)$ tend
uniformly to $1/(2\sqrt\pi)$ and $-1/(2\sqrt\pi)$ respectively
on this closed sector. One $L$ bounds both remainders there. [DLMF 9.7.5](https://dlmf.nist.gov/9.7.E5)
and [9.7.6](https://dlmf.nist.gov/9.7.E6)

For $0\le\arg v=\theta\le 2\pi/3$ the two Airy arguments have
angles $\theta$ and $\theta-2\pi/3$ and exponents $s(v)$ and
$-s(v)$. For $2\pi/3\le\theta\le\pi$, use $A-B_+=-B_-$ in
the first column. Its argument now has angle $\theta-4\pi/3$
and exponent $s(v)$. The second still has angle $\theta-2\pi/3$
and exponent $-s(v)$. All these angles lie in the closed sector
of the bounds. On the lower side reverse the angles and use
$A+B_-=B_+$ in the outer sector. The rotations and derivative
chain factors have modulus one. Undoing this column shear adds
$\pm e^{2s(v)}$ times the second normalized column to the first.
For $2\pi/3\le|\arg v|\le\pi$ we have $\Re s(v)\le0$, so its
modulus is at most one, including the band faces.

For a fixed annulus $A$ in the lemma, put $m_A=\min_A |f|>0$. For
$n\ge (L/m_A)^{3/2}$ every Airy argument above has modulus at least
$L$. Since $n^{1/6}|v|^{-1/4}=|f|^{-1/4}$ and
$n^{-1/6}|v|^{1/4}=|f|^{1/4}$, both columns of $P_\pm$ satisfy
$$
 |(P_\pm)_{1j}|\le 2C|f|^{-1/4},\qquad
 |(P_\pm)_{2j}|\le 2C|f|^{1/4}.
$$
Its determinant is $W_A$. The adjugate formula bounds both
$\|P_\pm\|$ and $\|P_\pm^{-1}\|$ by
$4C\max(1,|W_A|^{-1})\max_A\{|f|^{1/4},|f|^{-1/4}\}$.
This proves both norm inequalities for the pair uniformly in $n$.
For the limiting growth, fix $z\ne e$ first and take the large-index
limit in the entrywise bounds. Their $C$ is independent of $m_A$,
so a bounded holomorphic row gives $O(|f|^{-1/4})$ for either entry
as $z\to e$.

### Row and column edges

At $u_L,m_1,m_2$ and $s_1,s_2$ take the shearing pair $i,j$ of
[the ordinary calculation](compact.md), and put
$$
 X=(a_0 e^{nD}\widetilde Y_i,\widetilde Y_j),\qquad
 E_1=g_i+D,\qquad E_2=g_j .
$$
The nominal exponents in $D$ cancel the extra terms of the derivative
difference, so $E_1'-E_2'=y_i-y_j$. The required gap sign is $R<0$
or $S<0$. On these disks $a_0$ and its inverse are bounded
uniformly. In fact they use only nonvanishing fixed offset factors
and, on the right row band, a unit factor $\alpha$. Thus the pair
normalized by $(E_1,E_2)$ differs from the corresponding two
entries of $F$ just by this bounded diagonal change after the lens
choice. At a row edge the unused entries $Y_2,Y_4$ have no jump
and their phases extend after rephasing, since $y_2,y_4$ are real
analytic through the edge. At a column edge $V=0$ at the center.
Choose the disk with $V<\sigma/116$ and switch from $\beta$ to
zero. The normalized coefficient is at most
$|Z|^{2(G_0-g)} e^{-\sigma n/116}$ in modulus. The unused first
two entries interchange along the real diameter, as do their phases
up to imaginary constants. Permuting their order below the diameter
and rephasing therefore gives two holomorphic coordinates on the
disk. This completes the comparison at the five edges.

### The edge $c_b$

With $A_1=Z^{-G_0}Y_1$, $A_2=Z^{G_0}Y_2$ take
$$
 X=(A_1+A_2,\ \pm A_2),\qquad
 E_1=g_1-\gamma\log Z,\qquad E_2=g_2+\gamma\log Z
$$
using $+$ above and $-$ below in the original variable. Interchange of
$A_1,A_2$ gives the required jump. The derivative difference is
$y_1-y_2$ and the gap sign is $-V<0$ on the left. Use the exact coordinate $f$ chosen in
[the lens construction](compact.md). Since
$\Re(E_2-E_1)=V=(4/3)\Re f^{3/2}$, it is the Airy coordinate here
after the imaginary constants are removed. Shrink the disk to the
part where the lens is exactly $\arg f=\mp2\pi/3$ above and below
in the original variable. The exterior sector borders the right
real band and has $2\pi/3\le|\arg f|\le\pi$. Hence $V\le0$ on its
closure, including the band where $V=0$.

To see the connection in both directions, take $\epsilon=+1$ above,
$-1$ below in $z$, and put
$$
 U=(A_1+A_2)e^{-nE_1},\qquad T=\epsilon A_2e^{-nE_2}.
$$
Changing from the sum to the exterior choice $A_1+\beta A_2$
sends $(U,T)$ to $(U+qT,T)$ with
$q=\epsilon(\beta-1)e^{n(E_2-E_1)}$. Thus
$|q|=|\beta-1|e^{nV}\le2$. The inverse subtracts $qT$, so both
maps have norm at most $3$. Inside the lens $a=1$ and the map
is the identity. To recover $(F_1,F_2)$ from this pair, multiply
the entries by $Z^{G_0-g}$ and $\epsilon Z^{g-G_0}$ respectively,
up to the unit rephasings and the orientation sign for $X_1$.
More explicitly, let $M_Z$ bound $|Z|^{\pm(G_0-g)}$ on both
closed half-disks for all the finitely many offsets. It is finite
since $Z$ and $1/Z$ are regular up to each face at $c_b$. In the
$F$ coordinates the shear coefficient is
$(\beta-1)Z^{2G_0}e^{n(g_2-g_1)}$, of modulus at most
$2M_Z^2 e^{nV}\le2M_Z^2$ in the exterior sector. The connection
and its inverse thus have norm at most $1+2M_Z^2$. The other two
entries have analytic phases and no jump locally after rephasing.
This gives the four-component comparison and the limiting orders
at $c_b$.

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
removable. The coordinate $b_*^2$ has positive real derivative at the
center. Hence $b_*$ is the principal square root of this coordinate
on a sufficiently small slit disk, with $\Re b_*\ge0$. The matrix
from the holomorphic pair to the normalized columns is exactly
$$
 \mathcal B\operatorname{diag}(e^{-nb_*},e^{nb_*})=
 \begin{pmatrix}
 (1+e^{-2nb_*})/2 & 1/b_*\\
 b_*(1-e^{-2nb_*})/2 & -1
 \end{pmatrix}.
$$
It has determinant $-1$. Since $|e^{-2nb_*}|\le1$, its entries
and its adjugate are bounded on $A$ by
$1+\max_A |b_*|+1/\min_A |b_*|$. Its first column is $O(1)$ as
$z\to-1$ and the second is $O(|z+1|^{-1/2})$.

Write $\widetilde E_1=g_1-\gamma\log Z$ for the first phase before
adding $D_*$, and put $U=e^{-n\widetilde E_1}(A_1+A_2)$. The normalized
first hard-edge column is $a_*U$. The second coordinate outside
this pair uses $H_2=e^{-nE_2}(A_2-A_1)/(2d)$, holomorphic by the
root exchange and the regularity of $E_2$ after rephasing. Directly,
$$
 e^{-nE_2}A_2=dH_2+\tfrac12 e^{n(\widetilde E_1 - E_2)}U .
$$
The exponential has modulus $e^{-nV}\le e^{-cn}$ on a disk with
$V\ge c>0$, available by the strict slit value at $-1$. Solving
for $H_2$ costs at most a further factor $1/\min_A|d|$ on $A$.
The remaining $Z$ powers and $a_*^{\pm1}$ are bounded up to the
center and the fourth entry extends there after rephasing. At each
fixed punctured point the exponential tends to zero, leaving the
factor $d=O(|z+1|^{1/2})$ for entry two. This gives the orders
$(0,1/2,-1/2,0)$ and both annular inequalities.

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
For uniformity up to either ray split its integral at a
fixed radius $T>2$ and take $|z|>2T$. In the ray's coordinate
$t=\eta s$, $\eta=\pm1$, rotate $s\in[T,\infty)$ to
$s=r e^{i\phi}$ with $\phi=\mp\pi/4$ opposite the side of $z/\eta$,
inserting the circular connector at $T$. Both $Z^{\pm1}$ and
$d^{-1}$ continue to that exterior sector, with the same powers
in the decay estimate for the density. The closing arc at infinity
therefore tends to zero. The connector and the finite part contribute
$O(1/|z|)$, and the ray contributes at most a fixed multiple of its
integrable density majorant divided by $|z|$, by the angular bound
in [the endpoint contour proof](rh.md). This gives $u-c_0=O(1/|z|)$
on either face for each fixed row. Thus $u_*$ is regular at infinity with value $c_0$.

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
phases. This proves the comparison assertion. If $|H_\infty|_\infty\le M$ on
$|w|\le R$, Cauchy's coefficient bounds give
$|H_\infty(w)-H_\infty(0)|_\infty\le 2M|w|/R$ for $|w|\le R/2$.
Here $|H_\infty(0)|_\infty=h_\infty$. Along $h_\infty\to0$ the
limiting row thus gains one power of $w$ at its center. Undoing
the diagonal powers gives the four orders
$(\nu-1,0,-1,-\nu-1)$ in [the compactness proof](compact.md).

To finish the lemma at these three points, the estimates above
can be made with one choice of disk per point. Put
$\lambda=\min(b,q,h,C+g-n,C-g)/(2n)>0$, independent of $k$.
Before the annular logarithms and fixed offset factors, the
normalized Cauchy jump corrections are bounded by
$e^{Kn}|w|^{\lambda n}$ for a fixed $K$. At zero $B\ge\lambda n$
for large $n$, at one both $H_0,Q\ge\lambda n$ (absorb
$|w|^{-1/2}$ on $A$), and at infinity the two powers of $|z|$
just computed are at most $-\lambda n$ up to fixed offsets. The bounded parts of the phases,
and the logarithms of all units that occur to powers of order $n$,
have a common upper bound there. Choose a smaller radius $R_e$
with $e^K R_e^\lambda<1$. The remaining logarithms, divided
differences by $d$ at one, and fixed powers of $z$ at infinity
have finite bounds on $A$ and on both of its cut faces.

More explicitly, at zero the nontrivial correction subtracts a
multiple of entry three from entry four. At one, entries three
and four are corrected successively by earlier entries. At infinity
only entry three is corrected from the first two. After the
separate permutations, diagonal factors and the sum/divided
difference at one, each such triangular change is a product of
finitely many shears with bounded coefficients on $A$. Reversing
the order and the signs gives a bounded inverse. The sum/divided
difference map itself and its inverse have coefficients bounded
there by a constant times $1+|d|+|d|^{-1}$. This proves the two
annular inequalities for every mark. For ordinary limits the
exponentially small terms vanish at each fixed punctured point.
At zero and one the inverse permutation or sum/difference has
bounded coefficients up to the center. At infinity the vanishing
of the limiting chart value supplies the additional power of
$1/z$ described above. Together with the Airy and hard-edge
entrywise estimates these give the full table.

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
