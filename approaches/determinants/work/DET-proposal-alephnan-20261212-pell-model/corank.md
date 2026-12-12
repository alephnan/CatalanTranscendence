# Every complex specialization has corank at most two

For the [quadratic model](model.md), every $B+\xi A$,
$\xi\in\mathbb C$, has corank at most two, at every index of
the construction. The comparison is with [the earlier corank
proof, §§3–5][prior], unreviewed. Here the coefficient equation,
differential system and order count come from the new top
block and the retained pure rows. We give the argument directly.

## 1. Four simultaneous conditions

Write
$$
 b=9N,\quad h=3N,\quad L_0=70N,\quad d=L_0+h=73N,\qquad
 m=53N,\quad g=5N,\quad n=58N.
$$
The letter $b$ here denotes the exponent, with $F$ in (3) used
only through its invertibility. The upper equation at a scalar
specialization has form $P(\lambda H+\mu I)f=0$, with
$(\lambda,\mu)\ne(0,0)$. If $\lambda=0$ the lower equation
$Cf=0$ forces $f=0$ by invertibility of the last $g$ columns
of $C$. Otherwise write the upper equation $P(H/N-xI)f=0$
for a complex $x$.

Use the polynomial $f(z)$ of degree $<n$ on the given coefficient
vector. Put
$$
 T_0(z)=\operatorname{arctanh}z=\sum_{k>0,\ k\ {\rm odd}}z^k/k,
 \qquad t_\infty(z)=T_0(1/z)+x,\qquad
 l_\infty(z)=\log\frac z{z-1} .
$$
A subscript $+$ takes the polynomial part at infinity. By (2)
the upper equation is precisely
$$
       f T_0-q=O(z^m)\ \text{at zero},\qquad q=(f t_\infty)_+ .
$$
Indeed the part of the matrix strictly below the diagonal
convolves with $T_0$ and that strictly above contributes
$-(f T_0(1/z))_+$. Define
$$
 w=z^b(1-z)^h,\quad D=(z-1)^h w f,\quad
 J=(z-1)^h w q,\quad V=(z-1)^h(w f l_\infty)_+ .
$$
They have degree $<d$. On the real interval $t>1$,
$$
 D(t)l_\infty(t)-V(t)=(t-1)^h
                   \int_0^1\frac{w(s)f(s)}{t-s}\,ds .
$$
This follows by subtracting the polynomial part of the product
with $\int_0^1(t-s)^{-1}ds$.

Take
$$
 D_1(z)=-\log(1-z),\qquad
 D_2(z)=\int_1^\infty\frac{l_\infty(t)}{t-z}\,dt
                       \qquad (|z|<1).
$$
Then $D_2'=D_1/(z(1-z))$. Indeed after $s=1/t$ the coefficient
of $z^k$ for $k\ge1$ is
$\int_0^1s^{k-1}(-\log(1-s))ds=\mathcal H_k/k$ by geometric
expansion. Also $D_1(z)=\int_1^\infty((t-z)^{-1}-t^{-1})\,dt$.
Let $T$ be the Taylor polynomial of $D D_2-V D_1$ through
degree $d-1$. For each $i\ge0$,
$$
 [z^{d+i}](D D_2-V D_1)=\int_1^\infty
          (D(t)l_\infty(t)-V(t))\,t^{-d-i-1}dt
                     =-\tfrac23 C_i(f).
$$
The first equality uses the degree bounds so that only positive
indices of $D_1$ are needed. The second is the change of variable
$t\mapsto 1/t$ in the pure-row integral, using $d=L_0+h$.

We now have polynomial rows $E=(D,V,T,J)$ depending linearly and
injectively on the null vectors. They satisfy
$$
 \begin{array}{ll}
 D D_2-V D_1-T=O(z^{d+g}),&
        D T_0-J=O(z^{m+b})\qquad (z\to0),\\[2pt]
 D l_\infty-V=O(z^{h-1}),&
        D t_\infty-J=O(z^{b+2h-1})\qquad (z\to\infty).
 \end{array}                                                       \tag{14}
$$

## 2. The cyclic rows

Let $K=z(1-z^2)$ and set
$$
 U_*=\begin{pmatrix}
    0&-(1+z)&0&-z\\
    0&0&z(1+z)&0\\
    0&0&0&0\\
    0&0&0&0
 \end{pmatrix},\qquad
                 \nabla E=K E'+E U_* .
$$
The columns
$$
 F_1=(D_2,-D_1,-1,0)^t,\quad F_2=(T_0,0,0,-1)^t,\quad
 I_1=(l_\infty,-1,0,0)^t,\quad I_2=(t_\infty,0,0,-1)^t
$$
all solve $K Y'=U_*Y$ on their respective domains by the
derivative formulas. This holds also for $e_1$, numbering
coordinates from 1.

For every nonzero row $E$, the successive four rows
$E,\nabla E,\nabla^2 E,\nabla^3 E$ have determinant
$\mathcal W(E)$ not identically zero. To see this, use the
invertible solution matrix with columns $e_1,I_1,F_1,F_2$
after continuation to a common ordinary point. The four
products with $E$ are independent over constants. At zero the
logarithmic term of $EI_1$ has coefficient $D\ne0$ and the
other three products are analytic, so that term is excluded
from any dependence. At $-1$, $EF_2$ has a logarithmic term
with nonzero coefficient $D/2$ and the two remaining products
are analytic there. At $1$, $D_2$ has a term
$\tfrac12\log^2(1-z)$ plus terms with at most one logarithm
and analytic coefficients by its derivative. The nonzero
coefficient $D/2$ in $EF_1$ excludes it too. These local
tests apply even if a polynomial coefficient has a zero,
since continuation about the point repeatedly translates
a logarithm by $2\pi i$. The remaining product is $D\ne0$.

The successive rows times this solution matrix form the
Wronskian of these products for $K\,d/dz$, equal to the
ordinary Wronskian times $K^6$. Independent analytic germs
have nonzero Wronskian. A constant basis change makes their
orders at an ordinary point distinct, giving a nonzero leading
Vandermonde factor. This proves the assertion.

## 3. The order count

For any determinant of four rows obtained by applying $\nabla$
to possibly different initial rows, let $s$ be the sum of
the four derivative orders. At zero use columns
$F_1,F_2,e_1,e_2$, of determinant a unit. The orders of
the first two columns in (14) persist by $K(0)=0$, and
the order $b$ of the first component persists as a lower
bound too. At one the orders of the first, second and last
components remain at least $2h,h,2h$ respectively by the
recurrence and $K(1)=0$. Thus the two forced orders sum to
at least
$$
        B_0=(d+g)+(m+b)+b+5h=164N .
$$
At infinity use columns $I_1,I_2,e_1,e_3$, again of constant
nonzero determinant. The four growth exponents are initially
bounded by
$$
        h-1,\qquad b+2h-1,\qquad d-1,\qquad d-1.                    \tag{15}
$$
Each increases by at most two at each step. For the first
three columns this follows from the differential equations,
and for the fourth use $(\nabla E)_3=K T'+z(1+z)V$ and
$V=D l_\infty-E I_1$. In particular the bound on $V$ is
one degree below the bound on $D$, since $l_\infty=O(1/z)$
at infinity. This argument preserves a simultaneous improvement
by one in (15) whenever the initial row has it. The determinant
has degree at most
$$
               B_0-4+2s
$$
before any improvement, since the exponents in (15) sum to
$B_0-4$.

Let $\mathscr V$ be the complex space of initial rows. Its
rational span over $\mathbb C(z)$ has dimension at most two.
Four independent rows are impossible by the degree bound with
$s=0$. With three independent rows, adjoining any first
derivative gives zero determinant by $s=1$. Their rational
span would then be stable under $\nabla$ by the product rule,
contradicting the cyclic property.

If $\dim_{\mathbb C}\mathscr V\ge3$, there is a nonzero $E$
improving all four bounds (15) by one. Indeed divide each
of its four products by the indicated power of $z$ and take
limits. This linear map has rank at most two since every
three-row minor is identically zero before taking limits.
For this $E$ the degree of $\mathcal W(E)$ is at most
$B_0-4+12-4-1=B_0+3$. The final reduction by one uses that
the third and fourth columns at infinity have the same
growth bounds. Their two leading coefficients in each
successive row come from the preceding pair with the same
scalar derivative multiplier. The added $z(1+z)V$ is one
degree too low to contribute. Hence the leading determinant
coefficient is zero.

At $-1$ there are at least three further orders in
$\mathcal W(E)$. Write $E_i=\nabla^i E$. The second row
$E_1$ at $-1$ belongs to the row line of $U_*(-1)$.
Since $U_*(-1)^2=0$, $E_2(-1)=0$. Replace the last row
by $E_3+2E_2$ and divide each of the last two rows by $z+1$.
The new last row evaluates to $E_2'(-1)U_*(-1)$ by
$K'(-1)=-2$, in the same line as $E_1(-1)$. This proves
the three orders. The degree bound and nonvanishing force
**exactly three** at $-1$.

The rational span cannot have dimension one in this situation.
Otherwise the leading-coefficient map just used has rank at
most one, also on the space with a simultaneous improvement
by one when applied at the next lower exponents. A nonzero
row would improve (15) by two. Its Wronskian would have
degree at most $B_0-4+12-8=B_0$, impossible with the three
further orders. Take an initial row $F$ independent of $E$
over $\mathbb C(z)$.

Now $\det(E,F,\nabla E,\nabla F)=0$ and
$\det(E,F,\nabla E,\nabla^2 E)=0$ by the degree bounds,
using respectively two and three rows with the improved
estimates. If $\nabla E$ were outside the span of $E,F$,
the three-row span of $E,F,\nabla E$ would be stable under
$\nabla$, impossible. Therefore $\nabla E=a_0 E+b_0 F$
over $\mathbb C(z)$, with $b_0\ne0$. The product rule gives
$$
  \mathcal W(E)=b_0^3\det(E,F,\nabla F,\nabla^2 F).
$$
The determinant on the right has degree at most
$B_0-4+6-1=B_0+1$ and at least one order at $-1$, since
$(\nabla^2 F)(-1)=0$. Its nonvanishing forces exactly one.
The two exact orders differ by two, which cannot be three
times the integer order of $b_0$. This contradiction proves
the stated corank.

[prior]: https://github.com/alephnan/CatalanTranscendence/blob/7e63b7083bf0874eaf30bb4ec7df9aacb652abe0/approaches/determinants/work/DET-proposal-alephnan-20261211-pencil-corank/proof.md
