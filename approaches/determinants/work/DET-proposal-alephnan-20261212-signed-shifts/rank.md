# Uniform ranks for difference operators

Let
$$
 \mathcal O_{d,e}=\{D_0^i U^s:0\le i\le d,\ 0\le s\le e\}
$$
with the matrices in [the basis calculation](basis.md).
Here $d,e,h$ are nonnegative integers with $e<n$.
Use
$$
 w=d+e,\qquad T=4w+e,\qquad
 R_h=w+2(h+1)e+h+2(h+1)\big(1+T(1+\lfloor\log_2 n\rfloor)\big).
$$

**Rank theorem.** Over any number field every nontrivial
combination
$$
                   \sum_{j=0}^h \sum_{O\in\mathcal O_{d,e}}
                                      c_{jO} O M^j                  \tag{R1}
$$
has nullity at most $R_h$. Coefficients, heights and fields
may vary with $n$. In particular for fixed $h$ and
$d,e=O(\sqrt n)$ the loss is $o(n)$.

The problem with reduction modulo two alone is that a nonzero
polynomial weight can vanish on every integer residue. We use a
polynomial in a translation variable, then specialize where the
loss at a prescribed precision is small.

## 1. Rank at finite precision

Use a finite extension of $\mathbb Q_2$ with valuation $\nu$
normalized at two, valuation ring $\mathcal A$ and maximal ideal
$\mathfrak m$. For a nonzero polynomial $F$ write $\nu_G F$ for
the minimum coefficient valuation. This is additive on products
by reduction of normalized polynomials. If $\nu_G F=0$ and
$\deg F\le d'$, then for any positive integers $m,\ell$,
$$
 \min_{0\le x<m,\ x\in\mathbb Z}
       \nu_G F(x+2^\ell Y)\le d'(1+\ell/m).                        \tag{R2}
$$
Indeed extend the field to split $F$. A root $\alpha$ with
$\nu(\alpha)<0$ makes no change to the minimum valuation of
its linear factor. An integral root contributes
$\min(\ell,\nu(x-\alpha))$. Pick $x_0$ in the range maximizing
$\nu(x_0-\alpha)$. For every other $x$, ultrametricity gives
$\nu(x-\alpha)\le\nu(x-x_0)$. These latter valuations sum to
$f(x_0)+f(m-1-x_0)\le f(m-1)\le m$. Averaging proves (R2).

Consider a matrix $C$ of the band form (B5) with integral
coefficient polynomials $q_s$ of degrees at most $w$ and at
least one unit coefficient. Take any contiguous interval $I$
of $m$ indices within $0,\ldots,n-1$. Keep only the interior
input columns $J$ of $I$, omitting the first $e$ and last $w$.
Then $C_{\cdot,J}$ has support in the rows $I$.
For any $\ell\ge2m$, at least
$$
                       m-4w-e                                     \tag{R3}
$$
of the elementary divisors of $C_{I,J}$ have valuation
strictly below $\ell$, with zero columns counted at infinity.
Such divisors can be obtained by invertible integral row and
column operations, pivoting on a nonzero entry of minimum
valuation and iterating on the trailing submatrix.

For the proof we may suppose $m>w+e$. Let $s_*$ be the
largest offset with $\nu_G q_{s_*}=0$, and $L_0=\min I$.
Extend the band formula to **all** integer indices as a
formal polynomial evaluation, without imposing boundary
conditions. For an indeterminate $X$ take a square of size
$2m$ with column indices $L_0-X+j$ and row indices
$L_0-X+i-s_*$, $0\le i,j<2m$. Its determinant $F(X)$ is
integral of degree at most $2mw$. Modulo $\mathfrak m$ it
is triangular, since the offset of entry $(i,j)$ is
$s_*+j-i$. Each diagonal factor is a nonzero polynomial
in $X$ after reduction. Thus $\nu_G F=0$.

At any integer $0\le x<m$ all the original columns in $J$
are among these $2m$ columns. Their entries on the extended
rows are restrictions of the original entries in $I$,
with zeros outside $I$. If $k$ elementary divisors of
$C_{I,J}$ have valuation at least $\ell$, invertible integral
column operations on these columns make $k$ columns divisible
by $2^\ell$ at $x$. The same divisibility holds coefficientwise
after replacing $x$ by $x+2^\ell Y$. Therefore
$\nu_G F(x+2^\ell Y)\ge k\ell$. Applying (R2) gives
$k\le 2mw/\ell+2w\le3w$, proving (R3).

## 2. Separating matrix powers

By [§3 of the basis calculation](basis.md#3-a-polynomial-band-matrix)
it suffices to study (B5) with an additional loss $w+2(h+1)e$.
For each nonzero formal group $C_j$ let $c_j$ be the minimum
valuation of the coefficients of its polynomials. Choose one
coefficient $a_j$ attaining it and put $\widehat C_j=C_j/a_j$.
In the product of (B5) on the right by the eigenbasis $E$
in (B1), column $i$ is
$$
                   \sum_j a_j\tau_i^j \widehat C_j E_{\cdot i}.
$$
The minimum of $c_j+j\lambda_i$ has a tie for at most $h$
indices $i$ by the lower envelope of the affine functions and
strict decrease of $\lambda_i$. Omit these indices. The
remaining ones break into at most $h+1$ contiguous intervals
of unique minimizers. Indeed the set on which any one line
is strictly minimal is an interval.

Let $[l,r]$ be one such interval with minimizing power $j$.
Divide each retained column $i$ by $a_j\tau_i^j$. Its difference
from $\widehat C_j E_{\cdot i}$ has valuation at least
$6b_i$, where $b_i=\min(i-l,r-i)$. In fact for every competing
power the difference of the costs is positive at both ends
and changes monotonically by at least six per step. Now take
linear combinations of the scaled columns using the entries
of $E^{-1}$, restricting the summation index to $[l,r]$.
The resulting column at $i$ differs from
$\widehat C_j e_i$ by entries of valuation at least $2b_i$,
where $e_i$ is the standard basis vector. Indeed for an inside
index $k$, $6b_k+2|k-i|\ge2b_i$. The omitted outside terms
also have valuation at least $2b_i$ by (B1) for the inverse.

Discard at most two endpoints per interval. Split each
remaining interval into a left and right part at the midpoint,
assigning the midpoint to at most one side. On either side
partition by $2^a\le b_i<2^{a+1}$, $a\ge0$. There are at most
$2(1+\lfloor\log_2 n\rfloor)$ subintervals per original
interval. Each has length $m\le2^a$, with precision
$\ell=2^{a+1}\ge2m$. Apply (R3) on it to $\widehat C_j$.
The retained interior columns agree with that matrix modulo
$2^\ell$ on all rows, including zeros outside the subinterval.

To combine the ranks, perform the integral column operations
of (R3) separately in each subinterval and use the direct sum
of the corresponding row operations, extending by the identity.
For each good elementary divisor divide its column by that
divisor. The resulting column is integral and reduces modulo
$\mathfrak m$ to a distinct standard basis vector. In fact the
error in that whole column was divisible by $2^\ell$ before
division. The precisions can thus differ between subintervals.
These columns are independent upstairs. All selected columns
were obtained by linear operations on the original columns,
so this lower bounds the original rank. Adding the quoted
losses proves (R1), also when a displayed lower rank bound
is nonpositive.
