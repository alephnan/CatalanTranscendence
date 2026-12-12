# The two residue classes of quotient kernels

Use [(2)–(3)](proof.md) and a prime
$\sqrt{2n+1}<p\le 2n/3$. All reductions here are coefficientwise.
Only sufficiently large $n$ matter. We need distinct quotient
labels to remain distinct modulo $p$ and $2k+1$ and $k+1$
to be units for the required steps, except at $k=-1$ for the
second expression. These hold, for example, when $p\ge17$,
since $|k|\le3n/(4p)+1$ with $n<p^2/2$. The smaller control
primes use these same conditions checked directly.

## 1. Leading residues

Let $i=kp+r$ with $0\le r<p$, $b=(p-1)/2$. Work first
in $\mathbb F_p$, with the original indeterminate $X$ retained
when needed. Put
$$
 P(Z)=\prod_{r=0}^b(Z-r),\qquad Q(Z)=\prod_{s=b+1}^{p-1}(Z-s),
 \qquad A_r=P'(r)/b!,\qquad B_s=2P(s)/b!
$$
for low $r\le b$ and high $s>b$. These are nonzero constants
$A_r,B_s$. As $PQ=Z^p-Z$, partial fractions give
$$
 \frac1{B_s}=\frac12\sum_{r=0}^b\frac{1}{A_r(s-r)},\qquad
 A_r=\frac12\sum_{s>b}\frac{B_s}{r-s}.                              \tag{6}
$$
Indeed the first identity expands $1/P$. In the second use
$P'(r)=-1/Q(r)$ and $P(s)=-1/Q'(s)$.

Let $v_k$ be $T_k(0)$, meaning the quotient-index value
specialized at $X=0$, and $v'_k=T'_k(0)$ for $k\ge0$. Set
$$
 w_k=\frac{v_k}{2k+1}+\frac{1}{(2k+1)^2}
$$
with $w'_k$ defined by differentiation at nonnegative $k$.
Equation (2) gives
$$
 v_{k+1}=2(k+1)w_k,\qquad
 v'_{k+1}=2w_k+2(k+1)w'_k.                                          \tag{7}
$$
At $k=-1$ the first formula still holds, $w_{-1}=0$, and
the second means $v'_0=2w_{-1}=0$. No derivative at a negative
label is needed.

The leading residues at low $r$ and high $s$ are
$$
\begin{array}{ll}
 p T_{kp+r}\equiv A_r v_k, &p^2 T'_{kp+r}\equiv A_r v'_k,\\
 p^2 T_{kp+s}\equiv B_s w_k, &p^3 T'_{kp+s}\equiv B_s w'_k
\end{array}
 \qquad(\bmod p).                                                    \tag{8}
$$
Derivatives apply only for $k\ge0$.

For a simultaneous proof replace an argument $kp+r$ by
$kp+r+pY$, keeping only the constant and linear terms in $Y$.
For negative arguments set $Y=0$. On the right sides replace
$k$ by $k+Y$ using the indicated first derivatives. All
scaled quantities are integral by §3 of the main proof.
The base on the low side is $pT(pY)\equiv0$.
Within the low side consecutive multipliers reduce to
$(2r+2)/(2r+1)=A_{r+1}/A_r$ by the product for $P'(r)$.
The additive term after scaling vanishes. At the crossing
from $b$ to $b+1$, use $A_b=B_{b+1}=1$ and
$2(kp+b+pY)+1=p(2k+2Y+1)$. Multiplying the recurrence by
$p^2$ gives exactly the formula for $w_{k+Y}$.
Within the high side the ratio is again
$(2s+2)/(2s+1)=B_{s+1}/B_s$ with no surviving additive term.
Finally $B_{p-1}=-A_0$ by the product for $P$. The last step
to $(k+1)p+pY$, multiplied by $p$, gives
$-2(k+1+Y)B_{p-1} w_{k+Y}$, as required by (7).

For negative arguments start at $-1$, where $p^2T_{-1}\equiv0$
agrees with $B_{p-1}w_{-1}$. All steps backwards from there
invert the displayed affine reductions. The factor $k+1$
is inverted only at crossings with $k\le-2$. This proves (8).

## 2. Generic matrices with integral specialization

For each residue $r$, let $I_r,J_r$ be the quotient lists
obtained from $I,J$. Each has the common nonnegative segment
$0,\ldots,N_r-1$. The negative parts are disjoint and together
are an interval $-m_r,\ldots,-1$. Their lengths differ by
at most one, by the equal lengths of the two original negative
intervals. Let
$$
 F_{ij}=\frac{v_i-v_j}{i-j},\qquad
 K_{ij}=\frac{w_i-w_j}{i-j}
$$
with diagonal entries the corresponding derivatives.
In the matrix $M=p^3 H$ group rows and columns by residues.
Equations (3) and (8) give these leading blocks. Here $i,j$
are quotient labels, and each displayed entry is correct up
to a multiple of one further power of $p$.

| Row and column | Leading entry in $M$ |
|---|---|
| high $s,s$ | $B_s K_{ij}$ |
| low $r,r$ | $p A_r F_{ij}$ |
| high $s,t$, $s\ne t$ | $p(B_s w_i-B_t w_j)/(s-t)$ |
| high $s$, low $r$ | $p B_s w_i/(s-r)$ |
| low $r$, high $s$ | $p B_s w_j/(s-r)$ |
| low $r,t$, $r\ne t$ | $p^2(A_r v_i-A_t v_j)/(r-t)$ |

In a common residue the off-diagonal division costs one power
of $p$. The diagonal formulas follow from the derivative part
of (8).

**Specialization rule.** We may prove lower bounds on
$\nu_p(\det M)$ with independent indeterminates $w_i,w'_i$
and $v_i,v'_i$ defined by (7). This includes a free $w_{-1}$
and $v'_0=2w_{-1}$. To see this, lift the table to rational
coefficients integral at $p$ and add to every entry an
independent variable times the indicated next power of $p$.
Use the Gauss valuation on the resulting rational function
field. On polynomials it is the minimum coefficient valuation.
Multiplicativity follows by reducing two normalized polynomials
modulo $p$ and using that their product remains nonzero.
In particular a bound for the determinant with generic
variables holds on **every** integral specialization, even
if pivots used over the rational function field vanish
after specialization. The determinant itself is polynomial.
The entries of the actual matrix arise by specializing (7)
to the quotient values above and then choosing the integral
remainders from the table in $\mathbb Z_{(p)}[X]$.
This also justifies computing ranks over the residue field
with generic variables. No assumption on the numerator primes
of any smaller determinant is being made.

## 3. The scalar left by deleting one label

Work over the generic residue field. For a divided-difference
matrix $E_f(U,V)$ on two quotient lists $U,V$ use values
$f_i$ and derivatives at common labels. We use $f=v,w$.
All square submatrices are invertible generically.
Indeed for size $d$ specialize $w(z)$ to a sum of $d$
simple fractions $1/(z-\xi_\ell)$ at independent poles.
Then $v(z)=2z w(z-1)$ has the same number of simple poles
with nonzero residues. Each matrix factors into two square
Cauchy matrices with a nonsingular diagonal between them.
For a $(d+1)$ by $d$ matrix let $u$ span its left nullspace,
in column-vector notation. Then $u^T\mathbf1\ne0$ by using
the same specialization and appending a column of ones to
the Cauchy matrix on the larger list. The resulting matrix is
nonsingular since a constant plus these simple fractions
cannot vanish at $d+1$ distinct nodes unless identically zero.
Also $u^T w_U\ne0$ when $f=w$, by adding a nonzero constant
to that specialization of $w$. These arguments include $d=0$
with the empty determinant one.

The following scalars depend only on the multiset union of
the lists and the choice of $f$, whenever the indicated
shapes and overlaps are respected.

* On square lists use $\beta=\mathbf1^T F^{-1}\mathbf1$
  and $\chi=w_V^T K^{-1} w_U$.
* On lists with one excess label, transpose if necessary so
  $|U|=|V|+1$. Use
  $\rho=u^T\mathbf1/(u^Tw_U)$ for $K$ and
  $\sigma=u^Tv_U/(u^T\mathbf1)$ for $F$.

Here is a proof of the invariance. Let
$D(z)=\prod_{i\in U}(z-i)\prod_{j\in V}(z-j)$. Define a functional
$\mathcal L(R)$ to be the sum of the finite residues of
$f(z)R(z)/D(z)$ at the labels, using the prescribed values
and first derivatives. Put $A_i^U=\prod_{h\in U\setminus\{i\}}(z-h)$
and define $A_j^V$ similarly. Cancellation gives
$\mathcal L(A_i^U A_j^V)=E_f(U,V)_{ij}$, including the double
poles on the diagonal. These two polynomial bases are monic
in their respective top degrees, so the vectors of ones are
the top-coefficient functionals. Hence the inverse pairing
between these functionals on square lists is independent of
the partition. This proves the assertion for $\beta$. It
also proves it for $\chi$ by taking $f=-1/w$, whose matrix is
$K$ divided entrywise by $w_i w_j$.

In the rectangular case $R=\sum_i u_i A_i^U$ spans the
one-dimensional space of degree at most $d=|V|$ orthogonal
under $\mathcal L$ to all polynomials of degree below $d$.
Its top coefficient is $u^T\mathbf1$. For any monic $S$ of
degree $d$, $\mathcal L(RS)=u^T f_U$, by choosing
$S=\prod_{j\in V}(z-j)$. Their ratio in either order, when
defined, is thus independent of the partition. This proves
the remaining assertions.

## 4. Matching the two levels

Use the following two consequences of (7). In each statement
$N$ counts common nonnegative labels, and the negative union
is the full indicated number of consecutive negative integers
ending at $-1$.

1. A rectangular $K$ with $2m+1$ negative labels and $N$
   common labels satisfies
   $$
        \rho=2\beta                                                     \tag{9}
   $$
   for a square $F$ with $2m$ negative labels and $N+1$ common
   labels. Place $-1$ in the longer list $U$ of $K$. Use
   $U+1,(V+1)\cup\{0\}$ for $F$. This is an allowed partition.
   Since
   $F_{i+1,j+1}=2(j+1)K_{ij}+2w_i$ and $F_{i+1,0}=2w_i$
   including $i=-1$, multiplying on the left by $u^T$
   gives $2(u^T w_U)\mathbf1^T$. This proves (9).

2. A rectangular $F$ with $2m-1$ negative labels and $N\ge1$
   common labels satisfies
   $$
         \sigma=-2\chi                                                 \tag{10}
   $$
   for a square $K$ with $2m$ negative labels and $N-1$ common
   labels. Here $m\ge1$. Use $(U-1)\setminus\{-1\},V-1$
   for $K$. In
   $F_{ij}=2i K_{i-1,j-1}+2w_{j-1}$ omit the first term if
   $i=0$, including at $j=0$. Multiplication by $u^T$
   gives $(i u_i)_{i\ne0}^T K=-(u^T\mathbf1) w_{V-1}^T$.
   Now use $v_i=2i w_{i-1}$ to get (10).

The two identities involve matrices of the quotient labels
only. Their use across residues is the [rank argument](rank.md).
