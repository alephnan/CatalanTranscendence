# Rank after the two residue eliminations

Continue with the notation and the generic specialization rule
of [the local calculation](local.md). All residue ranks below
use the field with the generic variables. The row and column
counts differ by at most one in each residue. Put
$$
 R=\sum_{s>b}\min(|I_s|,|J_s|).
$$
Call a residue balanced when these counts agree. Otherwise
it has one excess row or one excess column. Let
$H^+,H^-,L^+,L^-$ be the numbers of residues with an excess
row on the high side, an excess column on the high side,
an excess row on the low side and an excess column on the
low side, respectively. Then $H^++L^+=H^-+L^-$.

We prove an exact counting bound of the form
$$
           \nu_p(f_n)\le 2n+R-L^+-E                                  \tag{11}
$$
with the nonnegative integer $E$ specified in each of two
cases below. The essential point is that an excess in one
residue leaves just one row or column whose interactions
with all the other residues are constrained.

## 1. Common reductions

Start with $M=p^3H$ and let $\mathcal O$ be the valuation ring
of the Gauss valuation. In each unbalanced residue choose a
basis change on the longer side over $\mathcal O$, invertible
on reduction, so its last row or column reduces to a null
vector of the diagonal block in [the table](local.md).
Here the low block is read after dividing by $p$.
Keep the other rows and columns as a square block using any
nonsingular maximal minor. This is possible by §3 there.
Leaving the other basis vectors as coordinate vectors works
because a null vector has nonzero coordinate at the deleted
index. Use these normalizations for the extra vectors.

* At high $s$ divide the null vector by $B_s(u^T w_U)$.
* At low $r$ divide the null vector by $u^T\mathbf1$.

Transpose to use the longer list $U$ in each instruction.
With $u$ so normalized the first pairing, respectively the
second, has become one.

Eliminate all the square high blocks together by a Schur
complement. Their combined matrix is a unit modulo $p$ since
its reduction is block diagonal of total size $R$, with blocks
$B_s K$. Every remaining coupling to this matrix is divisible
by $p$, so this elimination changes residual entries only at
order $p^2$ or higher. All remaining entries are divisible
by $p$. Divide every remaining row by $p$ to obtain a matrix
$M_1$ of size $n-R$. In particular
$$
    \nu_p(\det M)=n-R+\nu_p(\det M_1).
$$
In $M_1$ the reduced low blocks are $A_r F$ in their chosen
bases and there is no coupling modulo $p$ between distinct
low residues. Eliminate their square parts together. Again
the pivot determinant is a unit. Call the remaining square
matrix $M_2$, with rows and columns indexed by excesses.
Then $\nu_p(\det M_1)=\nu_p(\det M_2)$.

We will use the elementary bound that a square integral matrix
of nullity at least $h$ on reduction has determinant valuation
at least $h$. Indeed reduce by invertible row operations lifted
to $\mathcal O$ to get at least $h$ rows divisible by $p$.

## 2. No low excess rows

Suppose $L^+=0$. Then $M_2$ has $H^+$ rows, $H^-$ high columns
and $L^-$ low columns. Let $s,t$ denote a high excess row and
column, necessarily in distinct residues. Before the low
elimination their entry in $M_1$ reduces to
$$
       \frac{\rho_t/B_t-\rho_s/B_s}{s-t}.
$$
Indeed this is the high off-diagonal entry in the table paired
with the two normalized null vectors. The couplings to low
labels of residue $r$ reduce to the constant row
$\mathbf1^T/(s-r)$ and column $\mathbf1/(t-r)$, written here
in the original low bases. Thus the extra low column for an
unbalanced low $r$ reduces to $(1/(s-r))_s$ in $M_2$. Its
coupling to the square low part vanishes modulo $p$ by the
null condition. The high entries of $M_2$ reduce to
$$
   \frac{\rho_t/B_t-\rho_s/B_s}{s-t}
      -\sum_{r\le b}\frac{\beta_r}{A_r(s-r)(t-r)},                    \tag{12}
$$
where $\beta_r$ uses the selected square low minor. This
formula also covers an empty minor with $\beta_r=0$.

Choose $m\ge0$ and $N\ge0$. Call a high excess matched if its
negative count is $2m+1$ and its common count is $N$. Call
a balanced low residue matched if its negative count is $2m$
and its common count is $N+1$. Let $e$ count all unmatched
high excesses plus all unmatched balanced low residues.
Then take
$$
                       E=(H^--e)_+ .                                  \tag{13}
$$
To prove this, delete the unmatched high rows and columns for
the rank estimate, charging one rank per deletion. On the
remaining high pairs $\rho_s=\rho_t=\rho$ by partition
invariance. If no such pair remains, (13) is zero and there is
nothing to show. By (6) the first term in (12) becomes
$$
     \frac{\rho}{2}\sum_{r\le b}\frac{1}{A_r(s-r)(t-r)} .
$$
Every matched balanced low contribution now cancels by (9).
Each unmatched balanced low residue adds rank at most one.
For an unbalanced low residue the contribution is in the span
of the extra low column already present. Thus the rank of
$M_2$ modulo $p$ is at most $L^-+e$, proving the claimed
nullity. This gives (11) on recalling $M=p^3H$ and using
the specialization rule.

## 3. No high excess columns

Suppose $H^-=0$. The columns of $M_2$ are all low excesses,
numbering $L^-$. The rows comprise $H^+$ high excesses and
$L^+$ low excesses. The high rows reduce to $(1/(s-t))_t$
for high residue $s$ and low excess columns $t$. All low
rows are divisible by $p$, by the null conditions and the
vanishing of couplings between distinct low residues.
Divide just these rows by $p$ to get $M_3$. This accounts
for the $L^+$ saving in (11).

For low excess row $r$ and column $t$, the reduced entries
after this division are
$$
      \frac{A_r\sigma_r-A_t\sigma_t}{r-t}
              -\sum_{s>b}\frac{B_s\chi_s}{(s-r)(s-t)},               \tag{14}
$$
with $\chi_s$ for the selected square high minor, zero for an
empty minor. To check the order of the error, return to $M$.
The two low excesses have distinct residues, so their original
entry is taken at order $p^2$. The high elimination contributes
at this order the two couplings $p B_s w_i/(s-r)$ and
$p B_s w_j/(s-t)$ against the reduced inverse of the high
square part, block diagonal with entries $(B_s K)^{-1}$.
This gives the sum after division by $p^2$. The subsequent
low elimination in $M_1$ changes these entries by multiples of
$p^2$ **in $M_1$**, because both excess vectors annihilate
the low square couplings on reduction. Thus it contributes
zero after the extra division by $p$. This proves (14).

Choose $m\ge1$ and $N\ge1$. Call a low excess matched if its
negative count is $2m-1$ and common count $N$. Call a balanced
high residue matched if its negative count is $2m$ and common
count $N-1$. Now let $e$ count all unmatched low excesses
plus all unmatched balanced high residues. Take
$$
                        E=(L^+-e)_+ .                                \tag{15}
$$
After charging deletion of unmatched low excesses, the
remaining low pairs have a common $\sigma$. Again if no such
pair remains, (15) is zero. By (6) the first term of (14)
becomes
$$
        -\frac{\sigma}{2}\sum_{s>b}\frac{B_s}{(s-r)(s-t)} .
$$
Equation (10) cancels all matched balanced high terms.
Unmatched balanced high residues contribute at most one rank
each, and contributions from high excesses lie in the span
of the high rows. Thus $M_3$ has rank at most $H^++e$ on
reduction. This proves (15) and (11).

The [residue counts](count.md) show that the two cases
cover the entire smaller band.
