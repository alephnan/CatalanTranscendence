# A simultaneous height bound

We show how far the same odd divisibility result holds with
explicit size constraints. These bounds are much larger than
the real bounds needed for the quadratic test. In particular
the dyadic precision below can come from common powers of two.

**Theorem (proved here).** Keep the hypotheses of
[the main theorem](proof.md), with the additional assumption
that each prescribed rational space is defined by integer
equations of height $\exp(O(n))$. This includes the full input
spaces. Put $k=\lceil\sqrt n\rceil$, $k'=\lceil21n/4\rceil$.
Fix any real number $x$ and any $\xi\in\mathbb Q_2$ with
$\nu_2(\xi)\ge-1$. Restrict to integral inputs and impose,
for every $O\in\mathcal B_e$,
$$
\begin{aligned}
 \max(\|Ov\|,\|OMv\|,\|O(M-xI)v\|)&\le \exp(4.40n),\\
 \max(\|O^t u\|,\|O^t M^t u\|,\|O^t(M^t-xI)u\|)&\le \exp(13.44n),\\
 \nu_2(O(M-\xi I)v)&\ge k,\\
 \nu_2(O^t(M^t-\xi I)u)&\ge k'.
\end{aligned}                                                       \tag{18}
$$
Use the Euclidean norm, the minimum coordinate valuation,
and assume $e\log(n+2)=o(n)$. Then (5), the full span
conclusions and (17) still hold for all sufficiently large
sizes in their respective asymptotic senses. This applies
in particular at $x=G$. For the dyadic choice
$\xi=\frac12\sum_{j\ge0}4^j/(\binom{2j}j(2j+1)^2)$,
the valuation condition follows from the factorial formula.
After removing the factor $1/2$ the initial term is a unit
and later terms have valuation at least $2j-\lfloor\log_2(2j)\rfloor$.

## 1. Clearing factor

An integer clearing $M$ is
$$
 A_n=2^{2n+1+\lceil\log_2 n\rceil}
      \prod_{2<p\le2n}p^{2\lfloor\log_p(2n)\rfloor},
 \qquad
 \log A_n=(C_0+o(1))n,\qquad C_0=4+2\log2 ,
$$
where the product is over primes. Indeed at odd $p$, with
$f=\lfloor\log_p(2n)\rfloor$, the sums in
[the local proof](local.md) give pole costs at most $f,2f$
for $c_i T_i,c_i T'_i$. If $i\ne j$ and
$h=\nu_p(i-j)$, the factorial counts in $\nu_p(c_i)$ and
$\nu_p(c_j)$ agree at all powers through $p^h$. Each remaining
summand is zero or one, so $\nu_p(c_i/c_j)\ge h-f$.
Thus the cost in $c_i(T_i-T_j)/(i-j)$ is also at most $2f$.
At two $T_i,T'_i$ are integral by the recurrence, so the
loss is at most $2i+2+\log_2 n$ in row $i$.
Use the prime number theorem for the asymptotic.

For columns $j<n/2$ a smaller integer suffices,
$$
          B_n=A_n\bigg/\prod_{n<p\le 2n}p,\qquad
          \log B_n=(C_1+o(1))n,\qquad C_1=3+2\log2 .
$$
Indeed at $p>n$ the label $j$ is low, hence $T_j$ and $T'_j$
are integral. For $i\ne j$ the difference is a unit and
$c_i T_i$ costs at most one power. This proves the claim.

The entries of $M$ have polynomial real size by the same sums.
All operators in (2) have norms $\exp(o(n))$ under the
displayed restriction on $e$. Thus the commutation conditions
of [§1](coupled.md) have integral equations of height
$\exp(O(n))$, by clearing with $A_n$. Include those conditions
in $V,W$ and denote the new codimensions by $c_v,c_u$.

## 2. Getting large reductions from small solutions

Here is a useful integer lattice observation. Suppose $N\le n$
parameters satisfy $r_0$ homogeneous integer equations of
heights $H_i\ge1$. For a real $\lambda>0$ with $\lambda n\to\infty$,
the rational span of integer solutions of maximum norm at most
$\exp(\lambda n)$ has dimension at least
$$
       N-r_0-
       \frac{\sum_i\log H_i+O(N+r_0\log(n+2))}{\lambda n}.           \tag{19}
$$
Indeed take integer points in $[0,\lfloor \exp(\lambda n)\rfloor]^N$.
The list of equation values takes at most
$\prod_i(1+2N H_i \exp(\lambda n))$ values. Taking differences
in a largest fiber gives the lower count. In dimension $a$
a projection to some $a$ coordinates is injective, giving
an upper count $(1+2\exp(\lambda n))^a$.

At a further factor of at most $n$ in the norm we obtain
this dimension also after reduction at **any** prime.
Take independent small solutions spanning that rational space.
Every integer vector in the space differs by integer multiples
of those vectors from one in their half-open parallelepiped.
The latter vectors are still solutions, with the stated bound.
Together they generate all integer points of the space, whose
reductions have the full dimension by integer elimination,
or the local diagonalization in [§2](coupled.md).

Throughout choose
$$
        m=\left\lceil\sqrt{n(c_v+c_u+e+1)}\right\rceil .
$$
Thus $m=o(n)$ and $c_v+c_u+e=o(m)$. In applications to
$O(m)$ parameters with at most $c_v+c_u$ equations of height
$\exp(O(n))$ and $O(m)$ equations of height $\exp(O(m))$,
(19) loses only $o(m)$ beyond the number of equations with
some $\lambda=o(1)$. For example take
$\lambda=\sqrt{(c_v+c_u+1)/m+m/n}$.

## 3. Main bands

In [the coupled proof](coupled.md) and [its extension](span.md)
replace the band-specific $m$ by this $m$. In each fixed
band the room used in the original proof is still available
for all sufficiently large $n$. In particular $m'=m+O(e)$,
and the joint rank of the $m$ pairing and $m'$ trace columns
on the row parameters remains $m+m'-o(m)$ for every nonzero
combination in the span argument.

We keep the column and its enlargement on labels $j<n/2$.
This already holds in the first two bands since the starting
labels there are at most $n/3+o(n)$. In the last band use
the shorter interval of [the moment lemma](pearson.md) with
$d=\lceil\sqrt{mn}\rceil$, $l=h+d$. Then
$m=o(d)$, $l<n/2$ and $l<b$ for all sufficiently large $n$
since $p\ge(1+\epsilon)n$. The same partial fractions
prove integrality, including on the omitted low labels
where all low entries are integral. In the shift formula
the numerator $(i+j-b-1)^2$ of the $j$th factor becomes
$(i+j-l-1)(i+j-b-1)$, by taking the ratio of the weights.
All denominator and degree checks persist, as does the
zero past the endpoint of the support. Thus the rank
loss from the triangular system is still at most $4e$.

We need integral parameter matrices for $v,u$ that preserve
this rank and all integrality conditions at the chosen $p$.

For the row parameter columns, incorporate the sum-zero
requirement of the middle band by taking differences against
one fixed label. In the last band use ordinary monomials
for the row parameters. Replace each entry by its integer
representative modulo $p^6$ between zero and $p^6-1$.
Such replacement, also permitted on the column side,
preserves graph integrality at $p$ for both inputs and
their label multiples since $p^2 M$ is integral there.
It preserves all scaled reductions as well. Pairings were
divided by at most $p^4$, and trace columns by at most $p^2$
with $p^2 T_*$ integral.

In the first two bands the column matrix and its enlargement
are the indicated coordinate columns times $p^2$ or $p$.
In the last band use the columns $z(P)$ with $P$ as in
[§5](coupled.md), replacing the monomial bases of the free
polynomials of degrees below $m,m'$ by $\binom Zj$.
Normalize the prescribed factor $E$ by $(e!)^2$ so it
becomes $\binom Ze\binom{Z-n}e$. Multiply every $z$ column
by $l!/h!$. The weight at $i$ is now
$$
                  w_i=(-1)^{l+h-i}\binom li\binom{n-1-i}h .
$$
These changes are invertible on reduction. The binomial
factors other than $w_i$ have log size $o(n)$ since all
lower indices are $o(n)$.

To reduce the weight height while keeping the exact shift
property, divide the labels $0,\ldots,l$ into
$K=\lfloor\sqrt{m/(e+1)}\rfloor$ consecutive intervals of
nearly equal size. Thus $K\to\infty$ and $Ke=o(m)$. On an
interval $[a,a+L]$, for $0\le s\le L$,
$$
 \frac{w_{a+s}}{w_a}=
       (-1)^s\frac{\binom{l-a}s\binom{b-a}s}{\binom{a+s}s\binom{n-1-a}s}.
$$
Use the common denominator
$$
     D_a=\binom{a+L}L\binom{n-1-a}L
                     \operatorname{lcm}(1,\ldots,L)^2.
$$
Indeed each $\binom Ls$ divides this lcm base by the factorial
valuation formula. Multiplying the first binomial of $D_a$
by $\binom Ls$ gives a multiple of $\binom{a+s}s$ and the
second yields a multiple of $\binom{n-1-a}s$ in the same way.
Here $L=o(n)$, so $\log D_a=o(n)$ by the prime number theorem
and the bound $\binom Nl\le(\exp(1) N/l)^l$ for $l>0$.
Choose $0<t_a<p^6$ with $t_a D_a\equiv w_a\bmod p^6$.
All weights and denominators in this congruence are units.
Replace $w_{a+s}$ by $t_aD_a w_{a+s}/w_a$ on this interval.
These are integers of log height $o(n)$ with the correct
residues.

Apply the same replacement to the enlarged family.
Within each interval the multiplier is constant, so the
shift computation of [§5](coupled.md) is unchanged whenever
$i,i+s$ are in the same interval. A discrepancy is supported
among the last $e$ sites of intervals. Add the corresponding
coordinate columns to the enlargement. This costs at most
$Ke=o(m)$ additional equations, and gives exact containment
of every $Ov$ in the enlarged span. Only the original $m'$
enlargement columns are used in the reduced rank lower bound.

Impose $V$ in column parameters and $W$ in row parameters.
Use (19) with $\lambda=o(1)$ as above on the column side.
This gives $m-o(m)$ independent reductions. On the row
side impose also the $m'+o(m)$ equations annihilating $T_*$
applied to the enlarged column matrix, **exactly**.
After clearing by $B_n\operatorname{den}(r)$ each has
log height at most $(C_1+o(1))n$. The $c_u$ remaining
equations cost $O(n)$ each in log height.
Use (19) with $\lambda=4.40$ on the row side. Here
$N\le n$ and $r_0=m'+o(m)$, so the losses beyond
the count of equations are at most
$$
             \left(\frac{C_1}{4.40}+o(1)\right)m .
$$
This is strictly below $m-o(m)$ since $C_1<4.387$.
Consequently the rank argument in [§2](coupled.md) still
gives a nonzero reduced pairing for every tested combination.
Indeed the trace columns vanish on the new row parameters,
and their codimension is less than the joint rank by a
positive multiple of $m$, even after imposing the column
restrictions.

To obtain global admissibility multiply the column by
$2^{k+1} B_n^{(p)}$ and the row by $2^{k'+1} A_n^{(p)}$,
where the superscript omits the $p$-part.
These are units at $p$, and the original inputs already
meet the required integrality there. All homogeneous
equations survive. The powers of two ensure the last
two bounds of (18) directly. The upper log rates of the
first two bounds are at most
$$
         C_1<4.40,\qquad
         C_0+4.40+(21/4)\log2<13.44 .
$$
The extra polynomial factors from §2 do not affect them.
In particular, in the first band one may also choose
a single pair with every shifted output nonzero. For this,
take bases from the small solutions spanning the reductions
on each side. Their products give a nonzero polynomial for
each coordinate, as in [the span proof](span.md). Evaluate
the product polynomial on integer basis coefficients from
$0$ through $(e+1)^2$ on each side. Successive univariate
interpolation ensures a nonzero evaluation. This adds only
polynomial norm factors.

## 4. Exceptional primes

Use the matrix of [the height-term estimate](span.md#2-the-height-term)
with its $m''=m-o(m)$, including $R=I$ as a special case.
All parameters $x,y$ there have dimension $O(m)$ and the
extra $m'$ trace equations have log height $O_r(m)$
by (15). Use (19) on each side with $\lambda=o(1)$.
At each odd $p$ this gives at least $m''-o(m)$ independent
reductions on either side. Multiply the resulting small
vectors by $2^{k+1}B_n$ and $2^{k'+1}A_n$, respectively.
All column labels are below $n/2$ since $m=o(n)$.
These global pairs meet (18) and all graph conditions.
The determinant proof now uses only the selected small
vectors for the row and column operations, replacing $a_p$
by the upper bound $\nu_p(A_n)$ and the rank count by $m''-o(m)$.
It gives
$$
     \sum_{p>2}(g_p(R)-2\nu_p(A_n))_+\log p
                  \le \log H+o(n)
$$
for the minima with the size restrictions. The contribution
of the omitted prime bands from $2\nu_p(A_n)$ is still
$O(\epsilon n)+o(n)$ by the prime number theorem.
The lower bounds require only (3), so the same summation as
before finishes the proof.
