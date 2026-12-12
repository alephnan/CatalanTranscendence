# From prime-square residues to primitive content

The [logarithmic density](moments.md) enters through (6). Here
is a transfer principle, including the role of eigenvalue
multiplicities. It gives the arithmetic part of [Theorem 3](proof.md).

## 1. A general pencil

Fix $q\in\mathbb Q$ and rational numbers $u_j$, $j>0$.
Put $u_0=X+q$ and
$$
 M_n(X)=(u_{i+j}+u_{|i-j|})_{0\le i,j<n},\qquad
 \Delta_n(X)=\det M_n(X).
$$
The slope matrix is $B=\operatorname{diag}(2,1,\ldots,1)$, so
$\Delta_n$ has leading coefficient two. Write $c_n>0$ for the
rational number making $P_n=c_n\Delta_n$ primitive over $\mathbb Z$.
In particular $2c_n\in\mathbb Z$.

Assume that for each fixed $L\ge1$, and all sufficiently large
primes $p$, the congruence (8) holds throughout $1\le j\le Lp$.
$$
 p^2u_j\in\mathbb Z_{(p)},\qquad
 p^2u_j\equiv
 \begin{cases}
  v_{\chi(p),j/p} & p\mid j,\\
  0 & p\nmid j
 \end{cases}\pmod p.                                                  \tag{8}
$$
Here the rational sequences $v_{\epsilon,l}$, $\epsilon=\pm1$ are fixed.
Take $v_{\epsilon,0}=0$. Suppose the first nonzero entry of each
sequence is at $k_\epsilon\ge1$. For $d\ge1$ define the **rational**
rank
$$
 r_\epsilon(d)=\operatorname{rank}
        (v_{\epsilon,|i-j|})_{0\le i,j<d}.
$$
Interpolate linearly between integer sizes, starting at $r_\epsilon(0)=0$.

**Proposition.** For any such sequences,
$$
 \liminf_{n\to\infty}\frac{\log c_n}{n^2}
 \ \ge\ \frac12\sum_{\epsilon=\pm1}\int_0^2
                t\,r_\epsilon(2/t)\,dt
 \ \ge\ \frac1{k_+}+\frac1{k_-}.                                    \tag{9}
$$
The first integral computes a specified contribution to the lower
bound. Other contributions, including first powers of primes, can
increase the primitive cost.

## 2. Local eigenvalues

Fix $0<\eta<1$ and restrict to $\eta n<p<2n$. For large enough
$n$, (8) applies to the whole matrix. The matrix
$$
           Z_p=p^2 B^{-1} M_n(0)\pmod p
$$
is defined at all such primes. Let $R_p$ count its nonzero
eigenvalues over an algebraic closure of $\mathbb F_p$, with
algebraic multiplicity. Then
$$
                         v_p(c_n)\ge2R_p .                           \tag{10}
$$
Indeed $p^{2n}\Delta_n(p^{-2}X)/2$ is monic, integral at $p$ and
reduces to $\det(XI+Z_p)$. Its coefficient of $X^{n-R_p}$ is a
unit. Thus the coefficient of that degree in $\Delta_n$ has
valuation $-2R_p$, even after all terms of that coefficient
have been added. This explains why a bound on matrix rank alone
over the residue field would be insufficient.

Group $i=0,\ldots,n-1$ by residues up to sign modulo $p$. Distinct
groups have zero interaction by (8). For each $1\le a\le(p-1)/2$
the group at $\pm a$ is indexed bijectively by
$$
                i=|a+lp|,\qquad l\in\mathbb Z,\quad |a+lp|<n.
$$
These $l$ form a consecutive interval of length $d_a$, possibly
zero. For two different $l,l'$ exactly one of $i+j,|i-j|$ is
divisible by $p$, with value $|l-l'|p$. Diagonal entries reduce
to zero. Row zero is absent, so the block of $Z_p$ is precisely
the reduced symmetric Toeplitz matrix defining $r_{\chi(p)}(d_a)$.
The group at zero has size $O_\eta(1)$.

The rational matrix is real symmetric. Over characteristic zero
its number of nonzero eigenvalues with multiplicity equals its
rank $r$. Its characteristic polynomial has a nonzero rational
coefficient at degree $d_a-r$ and zero coefficients below.
For the finitely many sizes at fixed $\eta$ this property survives
all sufficiently large primes. Thus the rational ranks really do
count the required nonzero eigenvalues modulo $p$.

To count block sizes use the integers $-n+1,\ldots,n-1$ before
identifying opposite residues. Each residue class occurs either
$\lfloor(2n-1)/p\rfloor$ or $\lceil(2n-1)/p\rceil$ times. Opposite
classes have equal counts, and the mean is $(2n-1)/p$. By the
linear interpolation convention, removing class zero and grouping
the remaining pairs gives
$$
       R_p=\tfrac p2 r_{\chi(p)}(2n/p)+O_\eta(1).                     \tag{11}
$$
Here replacing $(2n-1)/p$ by $2n/p$ costs $O(1)$ since adjoining a
row and column increases rank by at most two.

## 3. Summation

Use (10), (11) and $2c_n\in\mathbb Z$. By the
[prime number theorem in the two classes](scope.md), applied first
to step functions and then by uniform approximation, we obtain
$$
 \lim_{n\to\infty}\frac1{n^2}
       \sum_{\eta n<p<2n}2R_p\log p
    =\tfrac12\sum_\epsilon\int_\eta^2 t\,r_\epsilon(2/t)\,dt .
$$
The integrated functions are bounded by two. Letting $\eta$ tend
to zero gives the first bound in (9).

For the second fix a sign and write $k=k_\epsilon$. At sizes
$d=k+u$, $0\le u\le k$, the only possible nonzero entries are
between the first $u$ and the last $u$ indices. The off-diagonal
corner is triangular with diagonal $v_{\epsilon,k}\ne0$, hence
the rank is $2u$. For $d\ge2k$ the size-$2k$ principal submatrix
still gives rank at least $2k$. It follows for $0<t\le2$ that
$$
       t\,r_\epsilon(2/t)\ge 2\min(kt,(2-kt)_+).
$$
Integration gives $2/k$ before the factor $1/2$. This proves (9).

## 4. The positive two-arc pencil

Apply the proposition with $u_j=[w]_j$ for $j>0$. The [prime
calculation](moments.md) verifies (8) with the indicated signs.
If both $k_\epsilon=1$ we obtain the lower bound two in (9).
If one sign $\sigma$ is delayed, another contribution of $1/4$
is available. At $n<p<2n$ in that class all $R_p=0$ since
$k_\sigma>1$. All the entries of $M_n(0)$ have denominator cost
at most one. Let $j_0$ be the first positive index with that cost,
using the infinite sequence. We know $p-1\le j_0\le p+2$. For
$j_0\le2n-2$ the reduction of $p B^{-1}M_n(0)$ is supported
in its last $2n-1-j_0$ rows and columns. This square is invertible
by its nonzero anti-diagonal and the zeros before it. Indeed the
difference indices are all smaller than $j_0$, so the terms
$u_{i+j}$ alone contribute. The same characteristic polynomial
argument as in (10), now using $p$ in place of $p^2$, gives
$v_p(c_n)\ge 2n-p-O(1)$, also true when $j_0>2n-2$.
This contributes
$\frac12\int_1^2(2-t)\,dt=1/4$ without overlap with (9).

Consequently the three unordered pairs
$(1,1),(1,2),(1,3)$ give respective lower bounds
$2,7/4,19/12$ for $\liminf n^{-2}\log c_n$. An upper bound for
the limsup is twice (7), by clearing every row by a common
prefix multiplier and a fixed denominator of $q$.
No equality for the full cost is assumed.

## 5. Deleting arbitrary principal index sets

For the general pencil (8) take any sequence
$A_n\subset\{0,\ldots,n-1\}$, with $h_n=n-|A_n|$ and
$\limsup h_n/n\le\delta<1/2$. Retain only the rows and columns
in $A_n$. Denote the resulting determinant by $\Delta_{n,A}$ and
its primitive multiplier by $c_{n,A}$. Then
$$
 \liminf n^{-2}\log c_{n,A}\ \ge\
       (1-2\delta)^2\left(\frac1{k_+}+\frac1{k_-}\right).             \tag{15}
$$
This uses the original $n$ as the scale. The degree is $|A_n|$,
and the leading coefficient is two when $0\in A_n$, one otherwise.

In fact (10) applies verbatim with this smaller order, using the
appropriate leading coefficient. The nonzero residue blocks now
contain arbitrary principal submatrices of the rational symmetric
matrices of §2. For fixed $\eta$ only finitely many submatrices
are possible. Thus the characteristic polynomial argument there
still identifies the count with their rational ranks once $p$
is large enough. Deleting one matching row and column costs at
most two in rank, even when the choice of deletions varies with
$n$. Ignoring the zero block as before, the count is at least
$$
       \max(0,\min(kp,2n-kp)-2h_n)-O_\eta(1),
       \qquad k=k_{\chi(p)},
$$
by the rank estimate in §3. With $\delta'$ slightly above $\delta$,
the summation in that section now gives, per sign, at least
$$
 \int_0^2(\min(kt,2-kt)-2\delta')_+\,dt=(1-2\delta')^2/k .
$$
Here $\delta'<1/2$. Letting $\delta'$ decrease to $\delta$
proves (15). We do not use any simple-prime contribution in this
bound.

For the positive two-arc weight, the retained matrix at $x_b$
is still positive definite. Every diagonal entry of the full
matrix there is at most $2\int_I w(t)\,dt$. Successive orthogonal
projection of the omitted Gram vectors, or the Schur complement,
gives
$$
       \Delta_n(x_b)
        \le\Delta_{n,A}(x_b)\left(2\int_I w(t)\,dt\right)^{h_n}.
$$
The last factor contributes only $O(n)$ to the logarithm. By
[the energy bound](energy.md), whenever $\limsup h_n/n\le1/4$,
$$
 \liminf n^{-2}\log\!\left(c_{n,A}\Delta_{n,A}(x_b)\right)
          \ge \tfrac14(1+1/3)-D_E > 1/3-0.304 .
$$
As with the full pencil, the primitive height and the coefficient
norm each have logarithm $\log c_{n,A}+o(n^2)$, since the unscaled
entries have bounded coefficient norm and the leading coefficient
is one or two. This proves the claimed obstruction uniformly over
these choices, with no distribution hypothesis on the retained
indices.
