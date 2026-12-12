# Two short differential orbits in the Catalan pencil

## 1. Rate check and theorem

For Catalan's constant $G=L(2,\chi_{-4})$ with the odd primitive
character modulo four, set $\theta_r=G^2-rG$ for a fixed rational
$r$. Irrationality of every $\theta_r$ would exclude degree two.
The result here gives many simultaneous small expressions for
$\theta_r$ generated from just one pair on either side of a rational
matrix. The coefficients may vanish, and even with nonzero
coefficients the value may be zero. The target is M3 and the
rung attained is **none**.

Use a prime index $N=p$, $n=58N$, and the design of §2. Our criterion
needs positive decay after primitive normalization of two weighted
lattice volumes. On one side we must also pay for a system of
bilinear constraints before selecting an independent orbit.
With natural logarithms put
$$
 \begin{aligned}
 D&=2.20330\cdot58^2=7411.9012,&
 \Lambda&=24733/4+(14009/8)\log2-395/24<7380.580,\\
 \eta&=31.3<D-\Lambda,&
 \rho&=418>7.2\cdot58,\quad \delta_0=1/15,\quad \delta=1/16,\\
 d&=\lfloor\sqrt{N/50}\rfloor,\quad m=800d,&
 \nu_j&=\lfloor(j+2)^2/4\rfloor .
 \end{aligned}                                                       \tag{1}
$$
The number of operators through weight $j$ is $\nu_j$. The real decay
$D$ and arithmetic log cost $\Lambda$ are per $N^2$. The charge
for each of $\nu_{2d}$ trace constraints is $(2\rho+o(1))N$.
The conditions we use are
$$
 \frac{\eta-58\delta_0}{\rho-\delta_0}>\frac3{50},\qquad
 \frac{\eta-58\delta_0-2\rho/50}{\rho-\delta_0}>\frac3{200},
 \qquad \delta_0>\delta .
$$
The right sides in the first two inequalities are the limiting
values of $3\nu_{2d}/N$ and $3\nu_d/N$. We can afford three independent
tests per operator and a further rank loss $O(d)$. This positive
margin warrants the proof.

**Three controls.** The table reports the first two margins using
the actual $\nu_{2d}/N$ in place of $1/50$ in the charge, and subtracting
$(3\nu_j+16030j)/N$ for $j=2d,d$, respectively. The last column is
$\delta_0-\delta-N^{-1}\log(6n\nu_{2d}(4n)^{2d})$. These computations
use the leading primitive rate, omitting the $o(N^2)$ terms in the
determinant and counting arguments. They illustrate the size of the
fixed rank allowance. They are not tests of primality or an
effective starting index.

| $N$ | $d$ | Kernel margin | Row margin | Log slack per $N$ |
| ---: | ---: | ---: | ---: | ---: |
| $10^{14}$ | 1414213 | .00518702 | .01040732 | .00416560 |
| $10^{15}$ | 4472135 | .00549708 | .01056238 | .00416631 |
| $10^{16}$ | 14142135 | .00559511 | .01061140 | .00416655 |

**Theorem (proved here).** Let $B+\xi A$ be the rational pencil of
§2, and write
$$
 \mathcal K=\{(u,v)\in\mathbb Z^{2n}:Bu+Av=0\},\qquad
 \mathcal L=\mathrm{rowspan}_{\mathbb Q}[B\ A]\cap\mathbb Z^{2n}.
$$
Subscripts denoting fields indicate scalar extension. Use column
arrays for all coordinates and write $w=(u,v)$, $z=(b',a)$.
For a column variable $s$ let $X$ mean multiplication by $s$, and set
$$
 \mathcal T=s(1-s^2)\frac d{ds}+b-qs-(b+q+1)s^2,\qquad
 \mathcal B_j=\{X^i\mathcal T^l:i,l\ge0,\ i+2l\le j\}.
$$
Use the matrices on polynomials in increasing powers, truncated at
degree $n-1$. Write $Ow=(Ou,Ov)$ and $O^t z=(O^t b',O^t a)$.

There is a set of primes of natural density at least $53^{-3}$
among primes such that, for every fixed $r\in\mathbb Q$ and all
sufficiently large $N=p$ on that set, one can choose **one**
$w\in\mathcal K$ and **one** $z\in\mathcal L$ with these properties.

1. Every $Ow$ for $O\in\mathcal B_{2d}$ belongs to $\mathcal K$,
   and every $O^t z$ for $O\in\mathcal B_d$ belongs to $\mathcal L$.
   Each resulting pair, denoted temporarily by $(u',v')$ or $(b'',a')$,
   satisfies the respective Euclidean bounds
   $$
   \begin{aligned}
    \|u'\|&\le e^{(\rho-\delta)N},& \|v'-Gu'\|&\le e^{-\delta N},\\
    \|a'\|&\le e^{(\rho-\delta)N},& \|b''+Ga'\|&\le e^{-\delta N}.
   \end{aligned}
   $$
2. For fixed $w$, all $3\nu_{2d}$ functionals on $\mathcal L_{\mathbb C}$
   of the following three types are jointly independent,
   $$
           a\cdot Ou,\qquad a\cdot Ov,\qquad b'\cdot Ov,
                    \quad O\in\mathcal B_{2d}.                     \tag{2}
   $$
   For fixed $z$, the corresponding $3\nu_d$ functionals on
   $\mathcal K_{\mathbb C}$ with $O\in\mathcal B_d$ are jointly
   independent. In particular all $Ou,Ov$ in the first list are
   independent as vectors in $\mathbb C^n$, and likewise all
   $O^t b',O^t a$ in the second list.
3. For the chosen $z,w$ and **every** $O\in\mathcal B_{2d}$,
   $$
                 2a\cdot Ov-r a\cdot Ou=0 .                         \tag{3}
   $$
   Consequently, for every $P,Q\in\mathcal B_d$, put
   $(u',v')=Qw$, $(b'',a')=P^t z$. These obey the same equation
   with no operator on the primed vectors. They supply the integers
   $p_{P,Q}=b''\cdot v'$ and $q_{P,Q}=a'\cdot u'$ of sizes at most
   $O(e^{(2\rho-2\delta)N})$ with
   $$
      p_{P,Q}-\theta_r q_{P,Q}=(b''+Ga')\cdot(v'-Gu'),
          \qquad |p_{P,Q}-\theta_r q_{P,Q}|\le e^{-N/8}.
   $$
   The same product assertion holds with $P=1$, $Q\in\mathcal B_{2d}$.

If $G^2-rG+\sigma=0$ for fixed rationals $r,\sigma$, all these
products vanish eventually since they then lie in
$(\operatorname{den}\sigma)^{-1}\mathbb Z$. Thus the additional
equations $b'\cdot Ov+\sigma a\cdot Ou=0$ must hold through
weight $2d$. By (2) each additional equation is independent of
the others and of (3) on the full opposite space, even for
complex $\sigma$. This leaves open their behavior on the
selected short pairs. The [rank theorem](rank.md) is a separate
uniform statement for differential operators of unbounded height
and powers through degree 52 in the graph matrix.

The [scope and source record](scope.md) identifies the comparisons
and reused proofs. All arguments required for the bounds are
included. No unreviewed estimate is assumed.

## 2. The mixed moments

Use Litsey's v7 design
$$
 (b,q,g,h)=(9,3,5,3)N,\quad
 L=n+b+q,\quad C=L+g,\quad H=C+h,\quad A_0=b+q+2g .
$$
Here $L,C,H,A_0$ are $70,75,78,22$ times $N$ respectively.
Let $c_k=[t^k]\,(1-t^2)^{-1/2}$, zero also at negative indices.
In the row variable $t$, take polynomials $(P,D_*)$ of degrees
$<H$, divisible by $(1-t)^h$, of orders at zero at least $A_0,A_0+1$,
respectively, such that
$$
     D_*\equiv tP/\sqrt{1-t^2}\pmod {t^L}.                            \tag{4}
$$
Use the following split basis.
* For $A_0\le i<C$, take $P=t^i(1-t)^h$,
  $D_*=(1-t)^h[t^{i+1}/\sqrt{1-t^2}]_{<L}$.
* For $L\le i<C$, take $P=0$, $D_*=t^i(1-t)^h$.

Here brackets with subscript $<L$ mean truncation below degree $L$.
Divide by $(1-t)^h$ to see that the first polynomial is free with
$53N$ coefficients, that (4) fixes the low second coefficients and
that the remaining $5N$ are free. This works over characteristic
zero and at every odd prime.

Use $\phi_j(x)=x^{b+j}(1-x)^q$, $0\le j<n$. On each row define
$$
 \begin{aligned}
  M_j&=\int_{-1}^1\int_0^1
       \left(\frac{|t|P(t)}{\sqrt{1-t^2}}-\frac32{\bf1}_{t>0}D_*(t)\right)
       \frac{\phi_j(x)}{1-tx}\,dx\,dt,\\
  A_j&=4[t^0]\frac{P(1/t)\phi_j(t)}{\sqrt{1-t^2}},\qquad
  B_j=M_j-GA_j .
 \end{aligned}                                                       \tag{5}
$$
These are row entries of $n$ by $n$ matrices. Both $B,A$ are rational
by the [arithmetic calculation](arithmetic.md). That proof uses raw
columns $x^j$ for $b\le j<L$ and the integral column filter given by
the coefficients of $(1-x)^q$.

Use the set of primes in [the residual calculation](prime.md).
For these $N=p$, $B$ is invertible over $\mathbb Q$. Thus $[B\ A]$
has row rank $n$ and both lattices have rank $n$. Our [boundary
lemma](operators.md) supplies subspaces $\mathcal K_m$ and
$\mathcal L_m$ of the corresponding rational spaces, with
codimensions at most $5m=o(N)$, preserved into their ambient spaces
by the actions in item 1. We use the larger cutoff $m=800d$ so
the [rank argument](rank.md) also has room for the higher operator
weights in its proof. All subsequent assertions concern sufficiently
large primes in this set, so $d\ge1$ and $m<p$.

## 3. The weighted volumes with row conditions

Put $\varepsilon=e^{-\rho N}$. Give the column and row lattices
their Euclidean volumes after the respective transformations
$$
       Q(u,v)=(\varepsilon u,v-Gu),\qquad
       Q_*(b',a)=(b'+Ga,\varepsilon a)=\varepsilon Q^{-t}(b',a).
$$
Here $Q$ denotes a real linear map on $2n$ coordinates.
We prove that the weighted volumes of the full $\mathcal K$ and
of $\mathcal L_m\cap\mathbb Z^{2n}$ are at most $e^{-\eta N^2}$.
The elementary lattice volume arguments are given explicitly since
the row conditions are imposed on the row parameters.

First impose any $k=o(N)$ independent integral linear conditions
of height $\exp(O(N))$ on the split row parameters. These include
a maximal independent subset of the defining conditions of
$\mathcal L_m$ by the boundary lemma. Let $C_0$ be the resulting
$k$ by $n$ integer matrix. Take an integral basis of the saturated
kernel in the parameter space as rows of a matrix $T$ of size
$(n-k)$ by $n$. Every maximal minor of $T$ has modulus at most
$\exp(o(N^2))$. Indeed an integer basis of a saturated subspace
extends to a unimodular basis by integer elimination, so its
exterior vector has primitive integer coefficients. The Hodge star
of the exterior row vector of $C_0$ is an integral multiple of this
primitive vector since they span the same line. The length of the
former is at most the product of $k$ row norms, giving the assertion.
For $k=0$ take $T=I$.

Let $d_T$ be the positive rational gcd of the maximal minors of
$T[B\ A]$. The primitive exterior vector of its saturated row
lattice is the exterior row vector divided by $d_T$, up to sign.
By Cauchy–Binet and integrality of $T$, the gcd of the minors of
$[B\ A]$ of size $n-k$ divides $d_T$ with integer quotient.
Thus [the arithmetic estimate (P)](arithmetic.md) gives
$-\log d_T\le(\Lambda+o(1))N^2$.

The transformed numerator is the exterior row vector of
$T[M\ \varepsilon A]$. By [the real estimate (M1)](analytic.md),
every minor of size $n-k$ of the matrix before multiplication by
$T$, with $j$ slope columns, has log absolute value at most
$$
             -2.203328\,n^2+(7.2\,n-\rho N)j+o(N^2)
                       \le -DN^2+o(N^2).
$$
This allows arbitrary deleted rows and independently chosen column
labels in the two pools. Cauchy–Binet gives the same bound on
each coordinate after multiplication by $T$, since the additional
coefficients have log size at most $o(N^2)$ and the numbers of
terms and coordinates are at most $2^{2n}$ each. The bound also
holds for the log Euclidean length. Division by $d_T$ and (1) give
the desired row volume, covering both $\mathcal L_m$ and the full
row space.

The full column volume equals the full row volume. Their two
primitive exterior vectors are Hodge stars of each other up to sign
by orthogonality and saturation. Acting by $Q$ on one multiplies
its length relative to the action of $Q^{-t}$ on the other by
$\det Q=\varepsilon^n$. This follows by pairing complementary
exterior vectors to degree $2n$ on which $Q$ acts by the
determinant. The factor is exactly absorbed by $Q_*$ in dimension
$n$. This proves the volume bounds.

## 4. Counting and imposing the boundary equations

In each of these two transformed lattices take a ball of radius
$e^{-\delta_0 N}/2$ in its span. Its log volume is
$-58\delta_0 N^2+o(N^2)$ by inscribed and circumscribed cubes,
since the dimension is $58N-o(N)$. The average number of lattice
points in a translate over a fundamental cell is the ball volume
divided by the lattice volume, by integration. Thus some translate
contains at least
$$
           \exp\big((\eta-58\delta_0+o(1))N^2\big)                  \tag{6}
$$
lattice points on each side. In the original integer coordinates
take differences from a fixed member of each corresponding set.
The points are distinct, and their transformed norms are at most
$e^{-\delta_0N}$. The original coordinate norms are
$O(e^{(\rho-\delta_0)N})$.

On the column side impose the extra conditions of $\mathcal K_m$.
Each has integer coefficients of height $e^{O(N)}$. There are at
most $5m$ of them and each value on the current set has at most
$e^{O(N)}$ possibilities. Retain the largest joint fiber and take
differences from one of its points. The log count loses $O(mN)$,
leaving the lower bound (6) with an adjusted remainder. Transformed
norms are at most $2e^{-\delta_0N}$. The row side already satisfies
its boundary conditions by §3.

On the column side the projection onto $u$ is injective on this
finite set for large $N$. Indeed, two points with the same $u$
would have integral $v$ components differing in norm by less than
one. The analogous assertion holds for $a$ on the row side, also
after one more differencing step. If such a projected set has
at least $\exp((J+o(1))N^2)$ distinct points, all of norms at most
$2e^{(\rho-\delta_0)N}$, its rational rank is at least
$$
                   (J/(\rho-\delta_0)-o(1))N .                     \tag{7}
$$
Compare the disjoint open balls of radius $1/2$ in the real span
centered at these integer points with their enclosing ball.
The real rank of rational arrays equals their rational rank.
Select a basis of the projected span from among the points and
lift each basis vector by its pair. The rational span of these
lifts has the same dimension and injective projection.

## 5. The two selections

Use (7) first for $\mathcal K_m$, with $J=\eta-58\delta_0$. The
dimension is at least $3\nu_{2d}+16030(2d)$ for large $N$ by (1).
Apply [the selection lemma, §5](rank.md) at weight $2d$. It gives
an integral combination $w$ of the lifted basis, with each coefficient
in $[0,3\nu_{2d}]$, having all $3\nu_{2d}$ independent tests in (2).

Each word of weight at most $2d$ multiplies the Euclidean norm of
either component by at most $(4n)^{2d}$. Indeed $X$ is a partial
shift and (O1) has three diagonals of maximum absolute entries
summing to less than $4n$. The transpose bound is identical.
They act in the same way on the errors $v-Gu$ and $b'+Ga$.
The log of the whole multiplier $6n\nu_{2d}(4n)^{2d}$, allowing the
initial factor two and the grid, is $o(N)$, absorbed by
$(\delta_0-\delta)N$. This proves item 1 for $w$ by (O2).

Use the row set from §4. On this set the values
$2a\cdot Ov-r a\cdot Ou$ have a fixed common denominator dividing
that of $r$ and sizes $O_r(e^{2\rho N})$ for each $O\in\mathcal B_{2d}$.
Keeping a largest common fiber and taking differences from one
member gives (3) for all remaining row pairs. This costs at most
$(2\rho N+O_r(1))\nu_{2d}$ in the log count. Thus (7) applies with
$J=\eta-58\delta_0-2\rho/50$. Its dimension lower bound exceeds
$3\nu_d+16030d$ by (1). Apply the same selection lemma on this row
span at weight $d$. It gives a pair $z$ with the independent tests
of item 2 and the size bounds of item 1 by the same norm estimate.
The boundary and trace equations are linear and persist under the
grid combinations.

## 6. Products and limit of the conclusion

For $P,Q\in\mathcal B_d$, the product $PQ$ belongs to
$\mathcal D_{2d}$ by (O1). Hence (3) gives the trace constraint
for $(P^t z,Qw)$. These pairs are on opposite sides by (O2), so
$b''\cdot u'=-a'\cdot v'$. Expanding their error product gives
$$
 (b''+Ga')\cdot(v'-Gu')=b''\cdot v'
     +G(2a'\cdot v'-r a'\cdot u')-(G^2-rG)a'\cdot u'.
$$
The middle term vanishes. Apply Cauchy–Schwarz and item 1, giving
item 3 and the theorem. Orthogonality and the same calculation hold
also with $P=1$, $Q\in\mathcal B_{2d}$.

These products have many dependencies. All can be expressed as
linear combinations of the $\nu_{2d}$ products using $z$ and
$\mathcal B_{2d} w$. Their number does not give $\nu_d^2$ independent
conditions. For a proposed quadratic, the new test is to force
one nonzero $b'\cdot Ov+\sigma a\cdot Ou$ on a short pair satisfying
(3), at unbounded indices. The rank result controls the full ambient
spaces. Even after imposing (3) and all $\nu_{2d}$ additional equations,
their common kernel on the full row space has dimension $n-2\nu_{2d}$.
There is no upper bound here on the number of short vectors in that
kernel. Excluding this possibility remains **open**.
