# Imposing all trace equations at once

Use the [notation of the theorem](proof.md). Throughout the proof
$p$-integral means rational with denominator prime to $p$. This
allows us to pass between a local pair and a global pair by
clearing denominators prime to $p$ separately on each side.
The homogeneous trace equations survive.

## 1. Commutation at small cost

We may impose $OMv=MOv$ simultaneously for all operators of (2)
at a further rational codimension $O(e+1)$ on $v$, and likewise
$O^t M^t u=M^t O^t u$ on $u$. We include details on these
conditions so that the unbounded rank assertion does not
require the concurrent signed-shift proposal.

Use $[A,B]=AB-BA$. The rows of $[D,M]$ are combinations of
the lists $1,T_j$, and the columns are combinations of
$c_i,c_i T_i$, by (1). For $i<n-1$ and $j\ge1$,
$$
  [U,M]_{ij}=\frac{c_i}{4(i+1)}\ell_{j-1}
                   (T_{j-1}+1+\ell_i+\ell_{j-1}),
       \qquad \ell_i=1/(2i+1).                                      \tag{12}
$$
To check this, subtract $M_{i,j-1}$ from $M_{i+1,j}$ using
$T_{i+1}=(1+\ell_i)(T_i+\ell_i)$ and
$c_{i+1}(1+\ell_i)=c_i$. On $i=j-1$ the derivative of the
same recurrence gives (12). The exceptional column has entries
$-c_{i+1} T_{i+1}/(4(i+1))$ for $i<n-1$ and the last row
has entries $-M_{n-1,j-1}$ for $j\ge1$. The corner is zero.

By the product rule, the joint row space of $[O,M]$ is
contained in the span of rows of
$[D,M]D^l U^s$ for $l<e,s\le e$ and $[U,M]U^s$ for $s<e$.
Off the initial $e$ coordinates these are combinations of
$1,T_j$ with polynomial coefficients of degree $O(e+1)$
over the common denominator
$$
     \prod_{r=1}^e (j-r+1)(2j-2r+1)^2(n-j+r-1).
$$
Indeed iterate $T_i=(2i+1)T_{i+1}/(2i+2)-\ell_i$
backwards at most $e$ steps and substitute into (12) and
the last row. For the column space use columns of
$D^l[D,M]$ and $D^i U^s[U,M]$ for $l,s<e$, $i\le e$.
Off the last $e$ coordinates use the two lists $c_i,c_i T_i$
with polynomial coefficients of degree $O(e+1)$ over
$$
             \prod_{r=0}^{e-1}(i+r+1)^2(2i+2r+1).
$$
This follows by $c_{i+s}/c_i=\prod_{r<s}(2i+2r+1)/(2i+2r+2)$
and $c_{i+s}T_{i+s}=c_i T_i+\sum_{r<s} c_{i+r}\ell_{i+r}$.
All exceptional coordinates together cost at most $e$ dimensions
on either side. The bounds on the two spaces prove the assertion.

Include these restrictions in $V,W$, now of codimensions
$c_v,c_u=o(n)$. The identity $O(2M-rI)v=(2M-rI)Ov$ reduces
the coupled conditions to annihilating a common range.
For brevity put $T_*=2M-rI$.

## 2. Local rank test

Suppose $v$ varies over an integral parameter family of
dimension $m$ and every $Ov$ is in an enlarged rational family
of dimension $m'$ before imposing $V$. We will take $u$ from
another integral parameter family, requiring $u^t T_*v'=0$
for every column $v'$ of the enlarged family. This gives
at most $m'$ exact linear equations on the row parameters.
In each application the two parameter families meet the graph
integrality conditions even before these linear restrictions.

If the reduced pairing columns, divided by $p^j$, together
with suitably rescaled trace columns have rank $m+m'-O(1)$
on the row parameters modulo $p$, this produces a pair
with $\nu_p(u^t v)=j$ once $m$ exceeds $c_v+c_u+O(1)$.
All scaled columns are required to be integral.
Here is the dimension argument. The equations for $W$ and
the exact trace equations leave row parameters whose reductions
have codimension at most $c_u+m'$. Indeed any rational linear
system of rank $c$ can be cleared and diagonalized by invertible
$p$-integral operations, by pivoting on entries of least
valuation. Its $p$-integral solutions then reduce to a subspace
of codimension $c$. The trace columns vanish on these parameters.
Thus the remaining pairing rank is at least $m-c_u-O(1)$.
Imposing $V$ on the column parameters costs at most $c_v$
more dimensions. A surviving nonzero pairing lifts as asserted.

## 3. The smaller band

Fix $\epsilon>0$ and take $\epsilon n\le p\le2n/3$. Set
$m=\lfloor p/8\rfloor$. In the first complete residue period
take the high interval $J=[b+1+e,b+e+m]$, enlarged to
$J'=[b+1,b+e+m]$. This fits for large $n$.
Use $v=p^2 x$ with $x$ supported in $J$, and $u=p^2 y$
without support restriction. These choices meet (3) by
[the entry costs](local.md). Every $Ov$ has support in $J'$.
Pairings divided by $p^4$ give the $m$ coordinate columns
on $J$. The trace columns for $p^2 x'$ on $J'$, divided by
$p^2$, have matrix $p^2 T_*$ there. On the first $m'=m+e$
low rows this reduces, up to nonzero row and column factors,
to the Cauchy matrix $1/(s-i)$ for $s\in J'$ by (6).
The pairing columns are zero on these rows. Thus §2 gives
the upper cost four.

## 4. The middle band

Take $(2/3+\epsilon)n\le p<n$ and the sets $A,B$ of
[the local proof](local.md). Put $t=n-p$, $k=|A|$ and
$m=\lfloor k/6\rfloor$, $m'=m+e$. Choose $v=p x$ supported on
$J=[t+e,t+e+m-1]$, enlarged to $J'=[t,t+m'-1]$.
We have $k\gg_\epsilon n$ and $3m'+2<k$ for large $n$.
Choose any $p$-integral vector $y$ on $A$ of sum zero.
Take $u=H_1 z$ with
$$
 z_i=p y_i\quad(i\in A),\qquad
 z_s=\frac{p^2}{4}\sum_{i\in A}\frac{y_i}{s-i}\quad(s\in B),
 \qquad z_j=0\text{ elsewhere}.                                    \tag{13}
$$
In $H_0 v$ and $H_0 Dv$ the high poles have order at most one
and the low rows are integral, sufficient for (3).
For $z$, the high rows of $H_0 z$ are integral since the
possible pole of order one cancels by (6) and $K_1=(-4)$.
For $H_0 D z$ subtract $s$ times the corresponding row of
$H_0 z$. The pole vanishes because $\sum y_i=0$.
All low rows are integral in both products. This proves (3).

The pairing columns after removing $p^2$ are diagonal units
on $J$. Before restricting $y$ to sum zero, the trace columns
after removing $p$ reduce to a nonzero scalar times
$$
          \sum_{s\in B}\frac{B_s}{(s-i)(s-j)}
              \quad (i\in A,\ j\in J').                             \tag{14}
$$
Indeed in $-2z^t H_0 v'-r z^t H_1 v'$ only the high coordinates
of $z$ in the first term contribute at this order. Here
$B_s$ denotes the scalar of (6). For $i\ne j$, (14) is a
nonzero scalar times $(A_i-A_j)/(i-j)$, with $A_i$ of (6).
To see this factor $Z^p-Z=L(Z)L_B(Z)$ and use residues of
$1/L_B$ to get $\sum_{s\in B} B_s/(i-s)=2 A_i$.

On the $k-m'$ rows of $A$ outside $J'$ this last matrix
has full column rank. Otherwise a nonzero kernel vector would
give polynomials $P,Q$ of degree below $m'$ with $P\ne0$
and $A_i P(i)=Q(i)$ on those consecutive rows. Indeed multiply
the linear combination by $\prod_{j\in J'}(Z-j)$, with the
coefficients of the fractions for $Q$ weighted by $A_j$.
The row count forces $Q\ne0$. As $A_{i+1}/A_i=(2i+2)/(2i+1)$,
the polynomial
$$
  (2Z+1)Q(Z+1)P(Z)-(2Z+2)Q(Z)P(Z+1)
$$
has at least $k-m'-1$ roots, more than its degree.
Yet the coefficient at degree $\deg P+\deg Q$ is
$2(\deg Q-\deg P)-1$ times the product of leading coefficients,
nonzero modulo $p$ as $2m'<p$. This contradiction proves the rank.
The sum condition on $y$ costs at most one rank. Section 2
therefore gives the upper cost two.

## 5. The upper band

Take $(1+\epsilon)n\le p\le(2-\epsilon)n$ with the notation
and columns $z(P)$ of [the moment lemma](pearson.md), now
formed over $\mathbb Q$ before reduction.
For $\deg P<d$, $z(P)$ is integral at $p$. By partial fractions
it sums to zero and $\sum_{i\in A} z_i(P)/(s-i)=0$ at each
$s\in B$. The same latter vanishing holds with $Dz(P)$.
Thus in $H_0 z(P)$ and $H_0 D z(P)$ the high values $T_s$
drop out exactly, and all remaining terms are integral.
This proves graph integrality for $v=z(P)$ and $u=H_1 z(Y)$,
$\deg Y<d$.

Take $m=\lfloor d/16\rfloor$, $m'=m+3e$ and restrict $P$
to the multiples of
$$
                   \prod_{l=0}^{e-1}(Z-l)(Z-n-l)
$$
by polynomials of degree below $m$. Every $Ov$ belongs to the
enlarged family $z(P')$ with $\deg P'<m'$. Indeed shifting
by $s\le e$ replaces $P(i)$ by
$$
      P(i+s)\prod_{l=1}^s\frac{(i+l-b-1)^2}{(i+l)(i+l-n)} .
$$
This follows by dividing the weights in $z$ at $i+s$ and $i$.
The formula also gives zero on $i\le b<i+s$, as $e<h$.
The prescribed factors cancel the denominators and multiplying
by $i^j$ adds at most $e$ degrees. The enlarged range satisfies
$m'\le d/8$ for sufficiently large $n$.

By (8), the trace columns are $-2\mathcal L_h^{r/2}(P'Y)$
and the pairing columns are $\mathcal Q_h(PY)$. Both sets
are integral at $p$ for large $n$. Their joint reduction
has full column rank by (9), since the prescribed monic
factor preserves independence of the $P$ columns.
Section 2 gives the upper cost zero.
