# Transfer at the endpoint for a growing set of Taylor coefficients

## 1. The enlarged row space

Equations (J1)–(J2) give the algebraic change of basis used in [§4 of the proof](proof.md). The analytic transfer in §§2–5 requires the common arc and disk of [the base matrix estimate](rh.md) and uniform bounds on the normalized direct and inverse matrices there, including the inverse row up to the positive slit in §4. These bounds remain open for this design. The main conditional claim takes the four block bounds of §5 as an explicit hypothesis on that same arc for each fixed $\sigma>0$. Write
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

Consequently, after a unit triangular row change up to signs,
$-G_0 A^{-1}t_*(z)$ has entries
$$
 H_i^*(z)=\sum_{\ell=0}^{i-1}
           \frac{B_\ell U(z)}{(z-1)^{i-\ell}},
 \qquad 1\le i\le\kappa .
 \tag{J4}
$$
Here $A$ is the base matrix and $t_*$ is the Chebyshev column of
the proof. In fact the polynomial difference just found has
moment row equal to the negative of the appended combination,
and the latter has zero even coordinate. Likewise $E$ can be replaced
in determinants by the first $\kappa$ Taylor coefficients of
$t_*(z)$ at $z=1$. This is another triangular change with diagonal
of modulus one, by substituting $z=1/t$ and multiplying by
$t^{C-1}(1-t)^h$. Both changes are made on whole rows and columns
before taking any estimates.

## 3. A fixed circle about one

Use
$$
 r_0=.0017,\qquad R=r_0^2,\qquad \tau=5.72r_0,\qquad
 a=h/n,\quad a_3=H/n,\quad \gamma=g/n,\quad c_0=\Re g_1(1)=\Re g_2(1).
$$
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
at $a$ in the scaled polynomial at one. Indeed the expression
$u^2\mathcal P(1+u^2,\xi/u^2)$ is polynomial in $u^2,\xi$ with
constant term in $u$ equal to $2\xi(\xi-a)^2(\xi+q/n)$.
Substituting $\xi=a+u v$ thus gives exact divisibility by $u^2$.
The
terms indexed by $j,i$ above contribute powers $2(i-j)+m$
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

## 4. Coefficients of the inverse row

Write $D_l=\operatorname{diag}(e^{nl_1},\ldots,e^{nl_4})$.
With the rephased uniform bounds in
[§2 of the compactness proof](compact.md), on the circle in §3
we have
$$
 \|B(z)D_l^{-1}\|\le C e^{n(-c_0+\tau)},\qquad
 \|D_l U(z)\|\le C e^{n(c_0+\tau)} .
 \tag{J6}
$$
Here and below $C$ in inequalities denotes a constant independent
of $N$, allowed to depend on $\sigma$. Indeed undoing the shear
in (12) of that proof introduces factors bounded by $1+|a(z)|$
in the two combinations, since its off-diagonal coefficient
is $a(z)Z^{2g}$. In the inverse row the coefficients before the
diagonal exponentials are $d((1-a(z))Z^g,-Z^{-g},0,0)$.
For the direct column they are $(Z^{-g},(1-a(z))Z^g,0,0)^t/2$.
The same calculation gives
$\|D_l U(z)\|\le C e^{Nc(z)}$
on fixed compact sets off the marked points using $c(z)$ of
[§3 of the proof](proof.md). Equation (J6) only needs estimates
on the fixed circle, regardless of the sizes of the local
charts involved in compactness.

The inverse row $B$ has no jump on $1-R<z<1$. The exchange
of the first two coordinates is canceled by the changes in $d,Z$,
and the column shear involving the last two entries leaves the
first two inverse rows unchanged. On $z=1+x$ with $0<x\le R$
the jump is
$$
 B_+-B_-=-2\pi i\,d(z)\lambda(z)(w_o-w_i)\,e_3^t Y_-^{-1}(z)
$$
by (9) of the matrix estimate. There we have
$$
 \|e_3^tY_-^{-1}D_l^{-1}\|\le
           C x^{-1/2}e^{-n\Re g_3(1+x)}.
$$
For any fixed subinterval away from zero this is the ordinary
inverse estimate. Near zero in the $x$ coordinate the bounded
holomorphic chart at one in [the local proof](local.md) gives
the same estimate by cofactors. In detail, the first two normalized
columns are bounded by undoing their sum and divided difference.
The remaining normalized columns are bounded on that ray by
undoing the small corrections of the chart. Their coefficients
are exponentially small uniformly up to the center, by bounding
the factors $x^{h-1/2}$ and $x^q$ times powers of $\log x$ as in
the chart proof, shrinking this last neighborhood for fixed
$\sigma$ if needed. The determinant of the normalized matrix
is $d(z)$. This proves the bound including the indicated
$x^{-1/2}$ loss. These two arguments overlap on a fixed closed
subinterval for each $\sigma$.

The exponential rate in the jump estimate after division by $n$
is therefore
$$
 j(x)=-\Re g_3(1+x)+a\log x-a_3\log(1+x).
$$
At $x=R$ negativity of the row phase on $I_6$ gives
$j(R)\le-\Re g_1(1+R)+\gamma\log|Z(1+R)|\le-c_0+\tau$.
Also $xj'(x)\ge a-(1000+a_3)R>.06$ by §3. We obtain
$$
 \|(B_+-B_-)D_l^{-1}\|
 \le C x^{-1/2} e^{n(-c_0+\tau)}(x/R)^{.06n}.
 \tag{J7}
$$

For fixed $n$ the row $B$ is bounded at $1$ since the entries
of $Y$ are bounded there and the factor $d$ cancels its determinant.
Apply Cauchy's formula in the slit disk about one. The outer circle
and the jump on the positive slit yield the expansion at one to
degree $\kappa-1$ along the imaginary direction used in §2.
In fact expand $1/(x-(\xi-1))$ in the jump term as in §2. The
remainder is $O_n(|\xi-1|^\kappa)$ by (J7), using
$\kappa+1/2<.06n$. For each $0\le i<\kappa$ the coefficient
from the circle is bounded after normalization by (J6)
times $R^{-i}$. The slit term uses
$$
 \int_0^R x^{-i-3/2}(x/R)^{.06n}\,dx
 =\frac{R^{-i-1/2}}{.06n-i-1/2}.
$$
In particular
$$
      \|B_i D_l^{-1}\|\le C R^{-i} e^{n(-c_0+\tau)}
      \quad(0\le i<\kappa)
 \tag{J8}
$$
uniformly. This argument avoids assuming holomorphy of the
unmodified inverse matrix across a whole endpoint disk.

## 5. Costs in a bordered determinant

Consider the block of pairings
$$
 \begin{pmatrix}
 v(\xi)^t A^{-1}t_*(\zeta)& v(\xi)^t A^{-1}E\\
 G_0 A^{-1}t_*(\zeta)& G_0 A^{-1}E
 \end{pmatrix},
$$
with any number of ordinary row and column variables in the upper
left. Make the unit triangular operations from §2 on the last
$\kappa$ rows and columns, including their signs. On any fixed
compact set of $\xi$ and any fixed compact set of $\zeta$ avoiding
the marked points and satisfying $|\zeta-1|>R$, the entries now
have bounds given by the product of the following row and column
factors, up to uniform factors $e^{o(N)}$.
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
The first block follows from (3) of the main proof and the second
by the same bound with Cauchy extraction on $|z-1|=R$ using (J5).
For the third use (J4), (J8) and the direct bound in §4. The
$\kappa$ terms each cost at most the claimed bound times a
constant depending on $R$. For the fourth apply the same estimate
on $|z-1|=R$ and take the Taylor coefficients of the polynomial
(J4), using (J6) and Cauchy's inequality. The inequality on this
circle is valid termwise even with the same radius as in (J8),
since the sum is finite and its length contributes $e^{o(N)}$.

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
