# A uniform rank bound for polynomial differential operators

Take a prime $N=p$ from [the residual calculation](prime.md).
Work over a number field $K$ of degree at most $52$, including
$\mathbb Q$. Use the [operators](operators.md) on the $n=58p$
coefficients with truncation. The graph matrix is
$$
                   R=-(p^2B)^{-1}A .
$$
We treat the following two choices in parallel. The symbol $\rho$
is the action on column arrays. In the second line it reverses the
order of products.

| Ambient space | Free coordinate $v_0$ | $R_0$ | $\rho(O)$ | Other coordinate |
| --- | --- | --- | --- | --- |
| $\mathcal K_K$ | $v$ | $R$ | $O$ | $u=p^2 Rv$ |
| $\mathcal L_K$ | $b'$ | $R^t$ | $O^t$ | $a=-p^2 R^t b'$ |

Indeed $B$ is invertible, so the first equality follows from the
kernel equations and the second from $a=A^t B^{-t}b'$.

**Rank theorem (proved here).** Fix $1\le d$ with $m=400d<p$,
$1\le h_0\le52$ and any subspace $V\subset K^n$ on which $R_0$
is injective. For every tuple of operators $F_0,\ldots,F_{h_0}$
in $\mathcal D_d$ over $K$, not all zero, the kernel on $V$ of
$$
                v_0\longmapsto
           \sum_{j=0}^{h_0}\rho(F_j)R_0^j v_0                       \tag{R1}
$$
has dimension at most
$$
                5h_0m+30m+30d .
$$
There is no height restriction. The injectivity requirement matters
even for $F_1=1$ alone, since $R_0$ has nullity $5p$.

## 1. Two facts about operators in residue characteristic

In this section the coefficient field may be any extension of
$\mathbb F_p$. In the formal differential operator algebra in $s$,
multiplication uses $\partial f=f\partial+f'$ for polynomial $f$,
with $\partial=d/ds$. Products have nonzero leading derivative
coefficient when both factors are nonzero, since the top coefficients
multiply. The monomials in $\mathcal D_j$ are independent there,
by grouping the leading terms $s^i(s(1-s^2))^l\partial^l$ at each
order $l$. Thus
$$
              \nu_j=\dim\mathcal D_j
                    =\left\lfloor(j+2)^2/4\right\rfloor .            \tag{R2}
$$
This count holds in characteristic zero too.

First, any nonzero $H_1\in\mathcal D_j$, $j\le m$, has truncated
matrix of nullity at most $30j$, in either orientation. To see this
take its differential order $l\le j/2<p$ and translate the origin
over an algebraic closure to where the leading coefficient is nonzero.
For the **untruncated** equation on polynomials of degree $<58p$,
the coefficients with translated index $k$ are determined successively
by earlier ones whenever
$k(k-1)\cdots(k-l+1)\ne0$ in the field. Use the coefficient of
degree $k-l$. At most $58l$ coefficients are free, since each
block of $p$ consecutive indices has $l$ exceptions. For $l=0$
there are none. In the original variable the output has degree
$<58p+j$, so truncation loses at most $j$ more equations. The
transpose has the same rank.

Second, any family of at most $160$ nonzero operators $G_\lambda$
in $\mathcal D_d$ has a common nonzero multiple $H_1\in\mathcal D_m$
of the form
$$
                   \rho(H_1)=\rho(U_\lambda)\rho(G_\lambda),
                    \qquad U_\lambda\in\mathcal D_{m-d}.             \tag{R3}
$$
In the formal algebra intersect the spaces
$\mathcal D_{m-d} G_\lambda$ for the first orientation, or
$G_\lambda\mathcal D_{m-d}$ for the second. Each has dimension
$\nu_{m-d}$ by the leading coefficient argument. Their intersection
in $\mathcal D_m$ has dimension at least
$\nu_m-160(\nu_m-\nu_{m-d})>0$. Indeed $\nu_m\ge m^2/4$ and
$\nu_m-\nu_{m-d}\le d(m/2+1)$ by counting the added monomials.
The identity descends to the truncated matrices by (O1).
The first fact applies to the common multiple independently of the
coefficient field. This argument uses only formal products of order
less than $p$, and no inverse of a differential operator.

## 2. Subspaces stable for the required operations

Restrict the kernel in (R1) by imposing that for each
$0\le j<h_0$ the graph pair with free coordinate $R_0^j v_0$
belongs to the corresponding boundary space of (O2), extended to $K$.
Each restriction costs at most $5m$. For a vector in the restricted
kernel, applying $O\in\mathcal D_m$ in this orientation preserves
membership of each graph pair in the full ambient space. In free
coordinates this gives
$$
       \rho(O) R_0^j v_0=R_0^j\rho(O)v_0,
                       \qquad 0\le j\le h_0.                      \tag{R4}
$$
This commutation holds on the specified subspace. It need not hold
on all arrays.

Take a completion of $K$ above $p$, with valuation ring $\mathcal O$,
uniformizer $\pi$ and residue field $k$. A nonzero eigenvalue of
$\bar R_0$ has degree $53$ also over $k$. Indeed its degree over
$\mathbb F_p$ is $53$, while $[k:\mathbb F_p]\le52$ is coprime to
$53$, so the $k$-Frobenius still acts on those roots by a $53$-cycle.
A bar denotes reduction. All the dimension and injectivity assertions
upstairs persist after scalar extension to the completion.

Let $V_*$ denote the restricted kernel there. Intersect $V_*$ and
$R_0V_*$ separately with $\mathcal O^n$. These are free lattices of
rank $\dim V_*$, each a direct summand because it is saturated.
As $R_0$ is integral and injective on $V_*$, diagonal reduction
over the valuation ring gives respective bases $v_i,x_i$ such that
$$
                 R_0 v_i=\pi^{e_i} x_i,\qquad e_i\ge0.              \tag{R5}
$$
One can obtain the bases by clearing rows and columns at a nonzero
entry of smallest valuation at each step. Each of the two lists
of reductions is independent. In particular we do not require a
single choice of scaling to make both coordinates primitive.

For every integral $O\in\mathcal D_m$ the vector $\rho(O)x_i$
lies in the image of $R_0$ over the valuation ring. In fact it is
integral and in the image over the field by (R4)–(R5). The image on
the full integral module is saturated by [the unit minor](prime.md).
In reduction all these vectors therefore lie in the sum of the
nonzero eigenspaces. Moreover
$$
 \rho(O)R_0^j x_i=R_0^j\rho(O)x_i\quad (0\le j<h_0)
$$
by (R4) and cancellation of $\pi^{e_i}$ before reducing.
When $e_i>0$, the reduction of $\rho(O)v_i$ lies in $\ker\bar R_0$.
These facts hold for each monomial and hence over the algebraic
closure of $k$ by linearity.

## 3. The valuation cases

If only $F_0$ is present, scale its coefficients to be integral
with at least one unit. Its reduction kills all $\bar v_i$, so
§1 gives at most $30d$ indices. Otherwise write
$F_j=\pi^\alpha G_j$ for $j\ge1$ with the $G_j$ integral and at
least one coefficient among them a unit. If $F_0\ne0$ put
$F_0=\pi^\beta G_0$ with $G_0$ integral and primitive. Use
$\beta=+\infty$ and omit this term if $F_0=0$. The equation on
each chosen basis vector is
$$
       \pi^\beta\rho(G_0)v_i+
       \pi^{\alpha+e_i}\sum_{j=1}^{h_0}
                 \rho(G_j)R_0^{j-1} x_i=0 .                         \tag{R6}
$$
The following cases cover even arbitrarily large differences of valuations.

* If $\beta<\alpha+e_i$, reduction after dividing by the first
  power kills $\bar v_i$ by $\rho(\bar G_0)$. The same is true
  for equality when $e_i>0$. In that case the two reductions in
  (R6) belong respectively to the zero and nonzero spectral subspaces,
  by §2, so both vanish separately. Together these cases give at
  most $30d$ indices.
* If $\beta>\alpha+e_i$, the reduction is the second sum alone.
  For each nonzero eigenvalue $\lambda$ let
  $G(\lambda)=\sum_{j=1}^{h_0}\lambda^{j-1}\bar G_j$. It is a
  nonzero formal operator. At least one of its monomial coefficients
  is the evaluation of a nonzero polynomial over $k$ of degree
  $\le h_0-1<53$. Apply (R3) to this family. After multiplying the
  reduced equation by $\rho(U_\lambda)$, project onto the
  $\lambda$-eigenspace by $P_\lambda$. Using §2 with the products
  $U_\lambda\bar G_j$ (or $\bar G_j U_\lambda$ in the transpose
  orientation) of weight $\le m$ gives
  $$
    0=P_\lambda\rho(U_\lambda)\rho(G(\lambda))\bar x_i
       =P_\lambda\rho(H_1)\bar x_i .
  $$
  The zero-eigenspace component already vanishes since
  $\rho(H_1)\bar x_i\in\operatorname{im}\bar R_0$. Therefore this
  **same** $H_1$ kills all these $\bar x_i$, giving at most $30m$
  indices.
* For $\beta=\alpha+e_i$ with $e_i=0$, use the reduction on
  $\bar v_i$ itself. Use all eigenvalues and
  $G(\lambda)=\sum_{j=0}^{h_0}\lambda^j\bar G_j$. At zero this is
  the nonzero $\bar G_0$, and at other eigenvalues use $h_0<53$.
  Apply (R3) and (R4) to the products as before. This time
  $P_\lambda\rho(H_1)\bar v_i=0$ for every eigenvalue, hence there
  are at most $30m$ indices.

The last two cases are mutually exclusive for the entire list since
the last requires $\beta=\alpha$ and all $e_i\ge0$. The projectors
used here are for the distinct eigenvalues, allowing repetitions in
different direct summands. The dimension after the restrictions is
at most $30d+30m$. Restoring the $5h_0m$ allowance proves (R1).

## 4. Three independent tests per operator

For the choice $h_0=2$ the bound is $16030d$. On the kernel side
consider any rational subspace with injective projection onto $u$,
and on the row side any rational subspace with injective projection
onto $a$. For a vector on one side consider, as functionals of
the **full opposite space**, the three tests
$$
       a\cdot Ou,\qquad a\cdot Ov,\qquad b'\cdot Ov                 \tag{R7}
$$
for each of the $\nu_d$ monomials $O$ in $\mathcal D_d$.
Every nonzero rational combination has nullity at most $16030d$
on the specified starting subspace.

Indeed use operators $F,G,H_1$ as multipliers in the three positions.
For a kernel vector the combination vanishes on the opposite space
precisely when $(H_1v,Fu+Gv)$ lies in the kernel. For a row vector
the condition is that $(F^t a,G^t a+H_1^t b')$ belongs to the row
space. These are the two consequences of orthogonality. Impose on
the starting subspace the same $5h_0m$ restrictions as in §2. Then
in both cases the graph equation becomes
$$
       \rho(H_1)v_0-p^2\rho(G)R_0 v_0-p^4\rho(F)R_0^2v_0=0
$$
by (R4). The three operator coefficients are not all zero. The
argument of §§2–3 on the restricted space costs only $30m+30d$.
The injective projection ensures $R_0$ is injective on its free
coordinates. Restoring the restrictions proves the assertion.

## 5. Choosing a vector

If the starting rational space $W$ has dimension
$t\ge3\nu_d+16030d$, and a rational basis is given, some combination
with coefficients in $\{0,\ldots,3\nu_d\}$ has all the tests (R7)
independent on the full opposite space.

To prove this write the $3\nu_d$ tests in an opposite basis. A bad
rational input in $W$ admits a nonzero rational dependence.
Normalize one coefficient to one, leaving $3\nu_d-1$ parameters. By
§4 the linear equations for the $t$ input coordinates have rank
at least $t-16030d$. On any chart with a fixed nonzero minor of
this size, solve for that many coordinates. This parametrizes the
bad inputs in the chart by rational functions of at most
$3\nu_d-1+16030d<t$ variables. Those functions are algebraically
dependent over $\mathbb Q$, so the inputs in the chart lie on a
proper polynomial zero set. There are finitely many normalizations
and charts. Their union cannot cover $\mathbb Q^t$ since the product
of the nonzero equations is a nonzero polynomial. It follows that
some maximal minor of the tests is a nonzero polynomial in the
input coordinates, of degree at most $3\nu_d$. Interpolation in
each variable supplies the stated grid point. The surviving minor
also gives independence over $\mathbb C$.
