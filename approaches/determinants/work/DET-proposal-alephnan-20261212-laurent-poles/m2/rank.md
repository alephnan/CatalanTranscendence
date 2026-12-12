# A rank bound with poles and contact columns

## 1. Statement and conventions

**Proved here.** Take integers
$$
 \begin{gathered}
 n\ge1,\quad b,q,\ell\ge0,\quad g+h\ge0,\quad 0\le r\le g<n,\quad
 0\le g+k<n-\ell,\\
 h-k\ge0,\quad h+k+\ell\ge0,\quad 2g-r+h+k+q\ge0,\quad n-g+r+h+q\ge1.
 \end{gathered}
$$
Put
$$
 \begin{aligned}
 L&=n+b+q,& H&=L+g+h,& h_P&=h+k,&h_D&=h-k,\\
 A&=b+q+2g-r,& B&=b+q+r,& Q(z)&=(1-z)^q .
 \end{aligned}
$$
For all $x\in\mathbb C$ and all $\kappa\in\mathbb C\setminus\{0\}$
the full $2n$ by $2n$ matrix below has corank at most six.
There is a nonzero minor with at most six deletions on each side,
deleting only first-component rows and only moment columns.
The same holds for the reduced $(n+r)$ by $(n+r)$ matrix of §6.
The choices may depend on $x$ and $\kappa$.
In particular the hypotheses hold for each positive integral multiple of
$$
          (n,b,q,g,h,r,k,\ell)=(126,16,0,19,-4,19,-13,25).
$$
This is the Wronskian argument of [the earlier all-slope proof][base]
with a relaxed hypothesis on $h$. In the exceptional projected
case of §4 we need $n-g+r+h+q\ge1$ and allow $h<0$.
The [normalized argument](uniform.md) separately treats $\kappa=0$.

Take pairs $(P,D)$ of the form
$$
 \begin{aligned}
 P&= z^A (1-z)^{h_P+\ell}(1+z)^{-\ell}\,P_1,
 &\deg P_1&<n-g+r-k,\\
 D&= z^B (1-z)^{h_D}\,D_1,
 &\deg D_1&<n+g-r+k ,
 \end{aligned}
$$
where $P_1,D_1$ are polynomials. Both $P$ and $D$ have degree
at infinity at most $H-1$. The only allowed finite pole is
at $-1$ in $P$, of order at most $\ell$.
Use rows with just one component nonzero given by the indicated
factor times $z^i$, with $i$ running from zero up to one less than
the corresponding width $n-g+r-k$ or $n+g-r+k$. Write
$$
 y(z)=z(1-z^2)^{-1/2}\quad\text{at zero},\qquad
 a(z)=(1-z^{-2})^{-1/2}\quad\text{at infinity},
$$
with both square roots of constant term one. Set
$W_j(P)=[z^j]a(z)P(z)$ and $B_*=-3D/2$. To fix conventions for
the rational moment arrays, put
$$
 c_j=4^{-j}\binom{2j}j\ (j\in\mathbb Z_{\ge0}),\qquad
 c_j=0\ \text{otherwise},\qquad
 m_{2j}=\frac{2}{(2j+1)c_j}\ (j\ge0),\quad m_i=0\ (i\text{ odd}).
$$
For $i,j\ge0$ use
$$
 \mathcal M(i,j)=M^0(i,j)+4x c_{(i-j)/2},\qquad
 \mathcal Z(i,j)=Z^0(i,j),
$$
extended linearly in the first argument. On monomials these arrays
can be defined by
$$
 \begin{aligned}
 a_i&=\mathcal M(i,0),& b_j'&=\mathcal M(0,j),&
 a_0&=b_0'=4x,\quad a_1=2,\quad b_1'=0,\\
 i a_i&=(i-1)a_{i-2}+m_{i-2}+m_{i-1} &&(i\ge2),\\
 (j-1)b_j'&=(j-2)b_{j-2}'+2/(j-1) &&(j\ge2),\\
 \mathcal M(i,j)&=\mathcal M(i-1,j-1)-m_{i-1}/j &&(i,j\ge1),\\
 \mathcal Z(i,i)&=-\sum_{l=1}^i l^{-2},&
 \mathcal Z(i,j)&=(H_i^{(1)}-H_j^{(1)})/(i-j)\quad(i\ne j),
 \end{aligned}
$$
where $H_i^{(1)}=\sum_{l=1}^i 1/l$. For $W^{[j]}=(1+z)^{-j}$,
$j\ge1$, use the following recurrence, with $W^{[0]}=1$.
Put $\beta_0=0$, $\gamma_0=4x$ and for $i\ge1$ set
$$
 \begin{aligned}
 (2i-1)\beta_i&=(i-1)\beta_{i-1}+2,\\
 (2i-1)\gamma_i&=(i-1)\gamma_{i-1}+\beta_{i-1},\\
 \mathcal M(W^{[i]},0)&=\gamma_i,\\
 \mathcal M(W^{[i]},j)+\mathcal M(W^{[i]},j-1)
 &=\mathcal M(W^{[i-1]},j)+(\beta_{i-1}-\beta_i)/j \quad(j\ge1).
 \end{aligned}
$$
In particular the polar entries with $i\ge1$ are independent of $x$.
These definitions specify the array using polynomial division.
Indeed the coefficient of $x$ in $\mathcal M(P,j)$ equals $4W_j(P)$
by the Laurent expansion at infinity, where the polar terms have
no nonnegative powers after multiplication by $a$.
The two groups of $n$ columns are obtained by applying
$$
       f\longmapsto \sum_{v=0}^q(-1)^v\binom qv f(b+j+v),
       \qquad 0\le j<n,
$$
to the following two sequences in $l\ge0$ respectively,
$$
 \mathcal M(P,l)+\mathcal Z(B_*,l),\qquad
 [z^l]\bigl(yP-D\bigr)+\kappa W_l(P).
 \tag{R1}
$$
We call these the moment and contact columns.

We give the proof in full, including the extra local
coordinates at $-1$, the projected cases and the changes in the
residual contact columns.

## 2. Two contacts, one at each end

Fix $x,\kappa$ and take a pair from the left kernel. If $P=0$,
the contact columns give $Q D=O(z^L)$ since $B\ge b+q$.
Thus $D$ lies in the span of
$$
 z^{L+i}(1-z)^{h_D},\qquad 0\le i<g+k ,
$$
with this span zero if $g+k\le0$. These tail rows are independent
in the moment columns. Indeed for $u\ge L>v$,
$$
 \mathcal Z(u,v)=\int_0^1\int_0^1\frac{t^u s^v}{1-ts}\,ds\,dt
$$
by geometric expansion and partial fractions. For $d=g+k>0$,
the first $d\le n$ moment columns give a nonzero determinant on
the tail. Omitting the factor $-3/2$ in each row, expand the
determinant and symmetrize separately in the $t$'s and $s$'s.
The integrand becomes
$$
 \frac{1}{(d!)^2}
 \prod_i t_i^L (1-t_i)^{h_D}s_i^b(1-s_i)^q
 \prod_{i<j}(t_j-t_i)(s_j-s_i)\,
 \det[1/(1-t_i s_j)] .
$$
It is positive almost everywhere by the Cauchy determinant formula.
All expansions are integrable since $1/(1-ts)$ is integrable on
the square. Consequently every nonzero pair in the kernel has
$P\ne0$.

At zero put $l=\log(1-z)$ and define
$$
 Z_*=\sum_{j\ge1}\frac{H_j^{(1)}}{j}z^j,\qquad
 M_*=\sum_{j\ge0} b_j'z^j .
$$
At infinity put
$$
 u=\sum_{i\ge1}z^{-i}/i,\quad
 m=\sum_{i\ge1}m_{i-1}z^{-i},\quad
 v=\sum_{i\ge1}\frac{H_i^{(1)}}i z^{-i},\quad
 A_\infty=\sum_{i\ge1}a_i z^{-i}.
$$
The series converge locally by the displayed recurrences. Write
$(\cdot)_+$ for the polynomial part at infinity including the
constant term. Put
$$
 P=P_++\sum_{r'=1}^{\ell}p_{r'}W^{[r']},\qquad
 \begin{aligned}
 R&=(Pm+B_*u)_++\sum_{r'=1}^{\ell}p_{r'}
           \sum_{j=1}^{r'}(\beta_j-\beta_{j-1}) W^{[r'+1-j]},\\
 S&=(P A_\infty+B_*v)_++\sum_{r'=1}^{\ell}p_{r'}
           \sum_{j=1}^{r'}(\gamma_j-\gamma_{j-1}) W^{[r'+1-j]}.
 \end{aligned}
$$
Here $P_+$ denotes the polynomial part of $P$.
Then
$$
 \sum_{j\ge0}(\mathcal M(P,j)+\mathcal Z(B_*,j))z^j
       =S+Rl+B_* Z_*+P M_* .
 \tag{R2}
$$
In fact increasing the monomial index from $i-1$ to $i$ multiplies
either generating series by $z$ and adds $a_i+m_{i-1}l$ or
$H_i^{(1)}/i+l/i$ respectively. This follows directly from §1
and $\mathcal Z(i,j)-\mathcal Z(i-1,j-1)=-1/(ij)$ for $i,j\ge1$.

For $G_i(z)=\sum_{j\ge0}\mathcal M(W^{[i]},j)z^j$ the polar
recurrence gives
$$
 (1+z)G_i=G_{i-1}+\gamma_i-\gamma_{i-1}
                         +(\beta_i-\beta_{i-1})l \quad (i\ge1).
$$
Iterating from $G_0=M_*$ supplies exactly the stated corrections.

Let $T$ truncate $Q$ times the right side of (R2) to degrees
below $b+q$. Let $U$ consist of the terms of $QPa$ of degree
at least $b+q$ in the Laurent expansion at infinity. Thus $U$
is a polynomial. Define the rational row
$$
 C=(QS-T,\ QR,\ Q B_*,\ QP,\ U).
$$
The map from the left kernel to its space of such rows
$\mathscr V$ is linear and injective. The map $C\mapsto U$
is also injective. For $P\ne0$ the degree of $QP$ at infinity
is at least $A+h_P+q\ge b+q$, and $a(\infty)=1$.

With $\lambda=3\kappa/2\ne0$ put
$$
 \begin{aligned}
 F&=(1,l,Z_*,M_*,0)^t,&
 Y&=(0,0,1,3y/2,\lambda)^t,\\
 I&=(1,0,-v,-A_\infty,0)^t,&
 J&=(0,1,-u,-m,0)^t,&
 E&=(0,0,0,-a,1)^t .
 \end{aligned}
$$
These satisfy
$$
 \begin{array}{lll}
 CF=O(z^L), & CY=O(z^L)&(z\to0),\\
 CI=O(z^{b+q-1}), & CJ=O(z^{q-1}),\qquad CE=O(z^{b+q-1})
       &(z\to\infty).
 \end{array}
 \tag{R3}
$$
Indeed $[z^{b+q+j}]$ after multiplication by $Q$ is $(-1)^q$
times the filter of §1 on either sequence. This applies separately
to the expansion of $aP$ at infinity. In $CY$ all terms below
$b+q$ vanish by support, and the contact columns give the next
$n$ coefficients, up to the factor $3(-1)^q/2$. The infinity
estimates follow by truncation since the polar corrections are $O(1/z)$.

## 3. Differentiation and nonzero determinants

Set
$$
 K=z(1-z^2),\qquad N=
 \begin{pmatrix}
 0&0&0&0&0\\
 -z(1+z)&0&0&0&0\\
 0&-(1+z)&0&0&0\\
 -4x&-2z&0&1&0\\
 0&0&0&0&0
 \end{pmatrix},\qquad
 \nabla C=KC'+CN .
$$
For each of $F,Y,J,E$ one has $KV'=NV$, and
$NI-KI'=-z(1+z)J$. In detail the equations at zero are
$$
 Kl'=-z(1+z),\qquad KZ_*'=-(1+z)l,\qquad
 KM_*'=M_*-4x-2zl,\qquad Ky'=y.
$$
At infinity they are
$$
 Ku'=1+z,\quad Km'=m+2z,\quad Kv'=z(1+z)u,\quad
 KA_\infty'=A_\infty+4x+z(1+z)m,\quad Ka'=a .
$$
These follow by differentiation and coefficient comparison with
§1, including $2a_2=4x+2$. Thus if $KV'=NV$ then
$(\nabla C)V=K(CV)'$.

### Local coordinates at the negative endpoint

Put $s=1+z$ and use formal series
$$
 \mathcal B(s)=\sum_{j\ge1}\beta_j s^{j-1},\qquad
 \mathcal G(s)=\sum_{j\ge1}\gamma_j s^{j-1}.
$$
With $r_1=(1-s)\mathcal G-4x$ and $r_2=(1-s)\mathcal B$, the row
$E_4=(r_1,r_2,0,1,0)$ satisfies
$$
                      K E_4'+E_4N=E_4 .
$$
Indeed §1 gives
$$
 \begin{aligned}
 s(2-s)\mathcal B'+(1-s)\mathcal B&=2/(1-s),\\
 s(2-s)\mathcal G'+(1-s)\mathcal G&=s\mathcal B .
 \end{aligned}
$$
Using $K=(s-1)s(2-s)$ yields $K r_2'=r_2+2z$ and
$K r_1'=r_1+4x+z(1+z)r_2$. Also $C-QP E_4$ is regular at $s=0$
by the polar sums in $R,S$.

Let $\mathcal E$ be the identity matrix with row four replaced
by $s^{-\ell} E_4$. For $C_i=\nabla^i C$ define
$\widetilde C_i$ by $C_i=\widetilde C_i\mathcal E$.
Then $\widetilde C_0$ is regular and
$$
 \widetilde C_{i+1}=\widetilde\nabla\widetilde C_i
   =K\widetilde C_i'+\widetilde C_i\widetilde N,\qquad
 \widetilde N=(K\mathcal E'+\mathcal E N)\mathcal E^{-1}.
$$
All rows of $\widetilde N$ agree with $N$ except row four which
is $(0,0,0,1-\ell K/s,0)$. Thus all the transformed rows are
regular, and $\widetilde N(-1)=\operatorname{diag}(0,0,0,1+2\ell,0)$.
Since $\det\mathcal E=s^{-\ell}$ and there are no other possible
finite poles, any determinant of five rows from these sequences
becomes polynomial after multiplication by $(1+z)^\ell$.
The same holds upon omitting coordinate three from any four rows,
since the gauge change leaves that coordinate separate.

### Nonzero determinants

Let $C\ne0$ in $\mathscr V$.
If $Q B_*$ and $U$ are independent over constants, the determinant
of $C_0,\ldots,C_4$ is a nonzero rational function. To see this, let
$e_i$ denote the standard columns, numbered from one. On $0<z<1$
an invertible system of solutions consists of
$$
 F,\quad e_3,\quad y e_4,\quad e_5,\quad
 V=(0,1,l-\log z,t(z),0)^t,\qquad Kt'=t-2z .
$$
Here $(t/y)'=-2/(z\sqrt{1-z^2})$. Their products with $C$ are
linearly independent over constants, as follows.

* $Q B_*$ and $U$ are independent by assumption. The product
  $yQP$ is independent of both because $P\ne0$ and $y^2$ has a
  simple pole at one.
* The coefficient of $\log z$ in $CV$ at zero is
  $-Q(B_*+2yP)\ne0$. The other four products are analytic there.
* Near one write $s=\sqrt{1-z}$. The equation
  $Z_*'=-l/(z(1-z))$ gives
  $Z_*=l^2/2+A_0(s)+A_1(s)l$ with analytic $A_0,A_1$.
  Also $((M_*-4x)/y)'=-2l/(z\sqrt{1-z^2})$, whose
  differential in $s$ is analytic times $l$. Thus $M_*$ is a sum
  of meromorphic functions of $s$ times $1,l$. The coefficient
  $Q B_*/2$ of $l^2$ distinguishes $CF$ from the three products
  remaining after $CV$ is eliminated. Powers of $l$ are independent
  over meromorphic germs in $s$ by continuation around $s=0$,
  which translates $l$ by $4\pi i$.

The derivative Wronskian of independent analytic germs at an
interior point is a nonzero germ. Indeed constant basis changes
give distinct orders, and the leading coefficient of the
Wronskian then contains a nonzero Vandermonde determinant. Using
$K\,d/dz$ instead of the derivative multiplies this determinant by
a power of $K$. This proves the assertion on rational rows.

**Proportional case.** Otherwise $Q B_*=cU$ for a constant $c$
because $U\ne0$. This relation persists in all $C_i$, since the
third and fifth components both evolve by $K\,d/dz$. Omit the
third coordinate in the rows. For any column $V_*$ use its projection
$$
 ((V_*)_1,(V_*)_2,(V_*)_4,(V_*)_5+c(V_*)_3)^t .
$$
All products are preserved. The determinant of the four shortened
rows $C_0,\ldots,C_3$ is nonzero. Use the projected columns
$F,y e_4,e_5,V$, still an invertible system. The same independence
proof applies when $c\ne0$. If $c=0$, the logarithm at zero still
eliminates $CV$, and $C F$ has nonzero coefficient of $l$ near
one. Indeed let $T_1$ be that coefficient in $M_*$. It obeys
$KT_1'=T_1-2z$ by the differential equation above. No rational
function solves this equation. A leading negative power at zero
would require its exponent to equal one, and a regular expansion
there would give $0=-2$ in degree one. Thus $Q(R+P T_1)$ cannot
vanish identically. This proves independence also in this case.

## 4. Orders at zero and one, and degree at infinity

Put
$$
 \mathcal B_5=2H+2b+5q,\qquad \mathcal B_4=H+2b+4q.
$$
In §§4–5 all determinants are cleared by multiplying by
$(1+z)^\ell$ as proved in §3. This raises each degree bound
by $\ell$ and does not affect the orders at zero and one.
First consider any five-row determinant using starting rows from
$\mathscr V$ and arbitrary nonnegative derivative orders under
$\nabla$. At zero multiply on the right by the five columns
$F,Y,e_2,e_3,e_4$ of determinant $\pm\lambda$. In (R3) the
orders for $F,Y$ persist through all derivatives, since $K$
vanishes at zero. The third and fourth components of the rational
rows keep orders at least $B,A$ under $K\,d/dz$ and $K\,d/dz+1$.
Thus the determinant has order at least $2L+A+B$. At one its
second, third and fourth columns keep orders at least $q,h_D+q,
h_P+\ell+q$ by the triangular equations. The two bounds sum to
$$
            2L+A+B+2h+3q+\ell=\mathcal B_5+\ell .
 \tag{R4}
$$

At infinity multiply on the right by $I,J,E,e_3,e_4$, of
determinant one up to sign. The exponents bounding the growth
of the five products on a starting row are
$$
 (d_1,d_2,d_3,d_4,d_5)=
       (b+q-1,q-1,b+q-1,H+q-1,H+q-1).
 \tag{R5}
$$
For $C_i$ they are bounded by $d_j+2i$. In fact
$(\nabla C)I=K(CI)'-z(1+z)CJ$, where $d_1\ge d_2$.
The other products evolve by $K\,d/dz$ or $K\,d/dz+1$. This
argument works unchanged for negative exponents, and if all
$d_j$ improve by the same amount that improvement persists.
For total derivative order $s$ the degree is therefore at most
$\mathcal B_5+\ell-5+2s$.

**Four-row version.** If all starting rows in the determinant
obey $QB_*=cU$ for the same $c$, shorten them as in §3. At
infinity use the projected $I,J,E,e_4$, still of determinant
$\pm1$. The degree bound is $\mathcal B_4+\ell-4+2s$. At zero and one
the sum of the lower bounds for orders is at least $\mathcal B_4+\ell$,
including the exceptional value of $c$ where the projected
$Y$ has zero last entry.

* For $c+\lambda\ne0$ use the projected $F,Y,e_2,e_4$ at zero.
  Their determinant is $\pm(c+\lambda)$. Counting also at one,
  the sum is at least
  $2L+A+h_P+\ell+2q=\mathcal B_4+\ell+n+g-r+k\ge\mathcal B_4+\ell$.
* For $c+\lambda=0$ we have $c\ne0$. Now (R3) forces
  $QP=O(z^{L-1})$ at zero, while $U=QB_*/c=O(z^B)$. Use
  the projected $F,e_2,e_4,e_5$. Count at one using the
  divisibility of $U$ by $(1-z)^{h_D+q}$ as well. The sum
  is at least
  $2L-1+B+2h+3q+\ell=\mathcal B_4+\ell+n-g+r+h+q-1\ge\mathcal B_4+\ell$.

## 5. The six deletions

We first bound the dimension of the span of $\mathscr V$ over
$\mathbb C(z)$ by three. Indeed five independent starting rows
contradict (R4)–(R5) with $s=0$. If four are independent, adjoining
any $\nabla C$ gives a zero determinant by $s=1$. Their rational
span is stable under $\nabla$ by the product rule. A nonzero
five-row determinant from §3 would contradict stability. Therefore
each nonzero $C\in\mathscr V$ has $Q B_*=cU$ for some constant $c$.
This constant is then the same for all nonzero rows. For two
independent rows over constants, the two $U$'s are independent by
injectivity in §2, and applying the proportionality to the sum
forces the constants to agree. Proportional rows already have the
same constant. The projected count in §4 now excludes four
independent starting rows with $s=0$, as claimed. Indeed omitting the third
component loses no rank on the subspace where that component is
$c$ times the fifth.

For each starting row divide its products with $I,J,E,e_3,e_4$ by
$z^{d_j}$ in their given order. Take the limits at infinity. This
linear map on $\mathscr V$ over constants has rank at most three.
Indeed every four-row minor of the transformed row space vanishes
as a Laurent series by the rational span bound, so it vanishes
upon taking limits. Restrict to the kernel of this map, replace
$d_j$ by $d_j-1$ and take limits again. The same rank bound holds.
If $\dim_{\mathbb C}\mathscr V>6$, there is a nonzero $C$ with
all five exponents improved by two. Use this $C$ in §3.

In the proportional case the nonzero determinant of four
successive shortened rows has degree at most
$$
        \mathcal B_4+\ell-4-8+2(0+1+2+3)=\mathcal B_4+\ell .
$$
But the orders at zero and one already sum to at least
$\mathcal B_4+\ell$, and at $-1$ the three differentiated rows in
the shortened regular coordinates lie in one line because $K(-1)=0$
and $\widetilde N(-1)$ has image only in the original fourth coordinate.
This is impossible.

In the other case the nonzero determinant of five successive rows
has degree at most
$$
        \mathcal B_5+\ell-5-10+2(0+1+2+3+4)=\mathcal B_5+\ell+5 .
$$
We have two improvements on (R4).

1. At zero the leading coefficients in the products with $F$
   and $Y$ at order $L$ are multiples of the same vector
   $(1,L,L^2,L^3,L^4)^t$ since $K=z+O(z^3)$. This holds even
   with zero leading coefficients. The order improves by one.
2. At $-1$ use the regular coordinates of §3, in which the
   determinant equals the cleared determinant. Replace the five
   rows by $\widetilde C_0,\widetilde C_1,D_1,D_2,\widetilde\nabla D_2$
   with $D_1=(\widetilde\nabla-1-2\ell)\widetilde C_1$,
   $D_2=(\widetilde\nabla+2)D_1$. The operation is unit triangular.
   Write $s=1+z$. By the diagonal form of $\widetilde N(-1)$,
   $D_1(-1)=0$. Therefore all three last rows are divisible by
   $s$. Since $K'(-1)=-2$, the value of $D_2/s$ at $-1$
   is $D_1'(-1)\widetilde N(-1)$. Thus $\widetilde C_1$, $D_2/s$
   and $(\widetilde\nabla D_2)/s$ all take values in the fourth
   coordinate line there. Indeed the last value is that of $D_2/s$
   multiplied by $-2I_5+\widetilde N(-1)$, with $I_5$ the identity.
   Multilinearity gives at least two more factors of $s$, for
   order at least five.

The lower bound $\mathcal B_5+\ell+6$ for the sum of the three orders
exceeds the degree upper bound $\mathcal B_5+\ell+5$ by exactly one.
This contradiction proves the corank bound for every $x$.

## 6. Elimination of the determined contact coefficients

In the second-component rows use the $n-r$ monomials $z^i(1-z)^{h_D}$ for $B\le i<L$ as
pivots against contact columns $r\le j<n$. This block is triangular
with diagonal $(-1)^{q+1}$ by (R1). The same rows pair to zero
with the earlier contact columns. The remaining second-component
rows are the $g+k$ independent tail rows of §2.

Eliminate the last $n-r$ contact entries in each first-component
row by the pivot rows. Equivalently keep that $P$ and choose $D$
so that
$$
 [z^u]QD=[z^u]Q(yP)+\kappa[z^u]QPa,\qquad B\le u<L .
$$
The right side again uses the two indicated expansions separately.
The unique such $D$ in the pivot span is obtained by taking these
coefficients as a polynomial supported on $[B,L)$, dividing by
$(1-z)^{q+h_D}$, truncating below degree $L$ and multiplying by
$(1-z)^{h_D}$. Any other admissible extension differs by tail
rows. This gives the reduced matrix with $n+r$ rows, $n$ moment
columns and the first $r$ contact columns. Its corank equals that
of the full matrix by elimination. For the extension in the pivot
span, the reduced minors agree up to sign with those in the full
matrix after adjoining all pivot rows and columns. For other
extensions the same conclusion holds when all tail rows are also
retained, as they will be here.

The $r$ remaining contact columns are independent. For $r>0$
the $yP$ and $D$ terms cannot contribute there, since $A\ge B$.
Take linear combinations of first-component rows using
$P_1=z^i(1+z)^\ell$, $1\le i\le r$. These exist because
$r+\ell<n-g+r-k$. They give polynomials
$P=z^{A+i}(1-z)^{h_P+\ell}$. For such a row and a contact column
$j<r$ the entry is
$$
 (-1)^q\kappa
 \int_{-1}^1 t^{2g-r+i-j}(1-t)^{h_P+\ell+q}
                   \frac{dt}{\pi\sqrt{1-t^2}} .
$$
Indeed the arcsine moments equal $c_{u/2}$ in degree $u\ge0$ by
symmetry and integration by parts, and the exponents in the
coefficient extraction are all nonnegative. Reverse the columns by writing
$j=r-1-v$. The exponent is $2(g-r)+2+(i-1)+v$. Apart from
the common nonzero scalar this is a positive definite Gram matrix
of the first $r$ monomials with a nonnegative weight positive
almost everywhere.

At the chosen $x$ extend the independent tail rows of the reduced
matrix to a basis of its row space using first-component rows.
All column dependencies are unchanged on restricting to this
basis. Extend the independent contact columns there to a column
basis using moment columns. The resulting square minor is nonzero
and deletes only first-component rows and moment columns, at most
six of each. Appending back all pivots gives the stated choice in
the full matrix. For such a minor with $e$ deletions on either side the
degree in $x$ is at most $\min(n-r,n-g-k-e)$. Indeed the $r$ retained contacts in the
reduced matrix use only first-component rows and contain no $x$,
and the $g+k$ tail rows contain no $x$ either. For the other bound,
in the full matrix the slope of moment column $j<r$ is $4/\kappa$
times contact column $j$, since the filtered $yP$ and $D$ terms
vanish there. Every contact column is retained. Subtracting
$4x/\kappa$ times that column removes the parameter from each such
moment column that remains. At most $n-r$ columns can then involve
$x$. This degree bound transfers to the reduced minor by elimination.

[base]: https://github.com/alephnan/CatalanTranscendence/blob/f08cd0420bacaf192b92a1e1f81e7ae52856b3f3/approaches/determinants/work/DET-proposal-alephnan-20261212-all-slopes/rank.md
