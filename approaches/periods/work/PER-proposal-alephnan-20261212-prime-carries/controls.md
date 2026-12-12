# Exact controls and their limits

Using Python 3.10 or later and only its standard library in this
directory, run

~~~sh
python3 -B replay.py | diff -u output.txt -
python3 -B replay.py --details
~~~

The first command checks the [saved output](output.txt).
The second adds JSON records. Each scalar record gives all
nonzero signed digits, the rational slope, content, primitive
integer coefficients in ascending powers of the normalized
variable $\xi$, positive leading coefficient, degree, height,
length and rational interval (divide both endpoints by
`divisor`). Each joint record gives a unimodular basis, the
target triple, all signed digits and both error intervals with
the indicated common divisor. Displayed logs are diagnostics.
The comparisons certifying the statements below use integers.

## 1. Normalized rows and jumps

Compute through $N=256$. Let $L$ be the square of the odd
lcm through $N$. Store $(A_j, L B^0_j,L B^1_j)$ for the joint
rows of [§1](joint.md). On $(4t)^j$ the recurrence in
[§1 of the arithmetic proof](arithmetic.md) multiplies the
second earlier entry by $16(j-1)^2$, adds $4^{j-1}L$ only
in the $B^0$ column, and divides by $j^2$. Each division is
checked. To apply $R_m$ as polynomials in $4t-2$, carry along
the moments with extra powers of $4t$. Each multiplication by
$4-x^2$ on the resulting list sends entry $i$ to
$2R_i-R_{|i-2|}-R_{i+2}$ inside the functional, including
$i=0,1$. This follows from the cosine identity.

The script checks (2) at every prefix and all eight slopes
$1,-2,2,-7,0,1/3,1/2,5/2$ by gcd on the projected column.
These include $p\mid v$ and single-power savings. It checks
the joint local conditions at every row and every odd prime
through 256. At $p^e$, the quotient digit uses the last
coordinate. At $2p^e$ it uses the second coordinate minus
$\chi^e$ times the last. After removing the old scaling
$p^{\nu_p(L)-2e}$ the corresponding integer must be invertible
modulo $p^2$. The inverse is checked in the replay and used
in `encode`. No assumption of independence enters the calculation.

## 2. Error enclosures

For $X=G/2$ expand the geometric series in
$(1-t^2)/2$ under the integral for $G$. With
$$
   c_j^*=\int_0^1(1-t^2)^j\,dt,\qquad
   d_j^*=\int_0^1(1-t^2)^j(-\log t)\,dt
$$
one has $X=\sum_{j\ge0} d_j^*/2^{j+2}$, $c_0^*=d_0^*=1$.
Integration by parts gives
$(2j+1)c_j^*=2j c_{j-1}^*$ and
$(2j+1)d_j^*=2j d_{j-1}^*+c_j^*$.
Use directed rounding in units $2^{-1430}$. After 1430
terms the tail is at most one such unit since $d_j^*\le1$.
For $Y=\pi^2/16$ use
$\pi=16\arctan(1/5)-4\arctan(1/239)$, obtained by tangent
addition and $0<4\arctan(1/5)-\arctan(1/239)<\pi/2$.
Bound the two alternating remainders by their first omitted
terms. Squaring uses the positive interval. These derivations
are included so the replay needs no imported enclosure.

The bounds check the sign of every used scalar row and the
positive corrected value in (12) for the three displayed
slopes at all three sizes. The first row at $r=-2$ has
value exactly zero. It needs no digit. The same enclosures
give the joint low-degree bounds of [the explicit box
proof](uniform.md#3-low-degrees), checked by `uniform_limit`.

## 3. Certifying coverage without enumerating the residues

Take $K_0=65536$, $H=|A_N|$ and compute an integer basis
$U_i=(a_i,b_i,c_i)$ of $\mathbb Z^3$. A short-vector search
using a rounded quadratic form only proposes the basis.
The subsequent test checks the determinant $\pm1$ and uses
the full rational enclosures. Every modulus through
$$
   \min\left\{\left\lfloor\frac{2H}{\sum_i|a_i|}\right\rfloor,
       \left\lfloor\frac{2}{\sum_i|a_i X+b_i|}\right\rfloor,
       \left\lfloor\frac{2}{\sum_i|a_i Y+c_i|}\right\rfloor\right\}
$$
with error sums bounded upwards is covered. Indeed center
each coefficient modulo the desired modulus in this basis.
The result lies in the joint strip with height $H$ and both
errors at most one. The routine `digit_limit` checks the
needed digit bounds separately at each finite size. In addition
`encode` actually constructs and verifies the target in (20)
using the indicated power of two for $k$.

For the upper bound take the cross products of pairs of basis
vectors. Each gives a primitive functional $(p,u,v)$. Put
$$
 H_*=K_0\sum_{j=0}^N(j+1)^2|A_j|,\qquad
 T_*=K_0\sum_{j=0}^N(j+1)^2
          \max\{|A_j X+B_j^0|,|A_j Y+B_j^1|\}.
$$
On the whole box the functional has absolute value at most
$H_* |p-uX-vY|+(|u|+|v|)T_*$. At most twice the floor of
this bound plus one residues can be taken. Use the smallest
of the three resulting integer upper bounds on (19).

This is a finite certificate for the mechanism of the
reduction. It does not replace the required unbounded sequence.
