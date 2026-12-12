# Controlling exceptional primes together

An upper bound for a universal gcd must include primes outside
the denominator range. Near the small and transition bands
one also cannot assume that a space of free local parameters
is large enough for the exact equations. We handle all these
cases with one determinant.

Use [§1 of the coupled proof](coupled.md) to include the
commutation equations in the prescribed spaces. Write
$c_v,c_u=o(n)$ for the two resulting codimensions.
Take an integer $m=o(n)$ tending to infinity with
$m>2(c_v+c_u+e)$, for instance
$m=2(c_v+c_u+e)+1+\lceil\sqrt n\rceil$. Put
$$
      J=[e,e+m-1],\quad J'=[0,m'-1],\qquad m'=m+e,\qquad
      I=[m',3m'+2].
$$
All labels are below $n$ for sufficiently large $n$.

The $I$ by $J'$ block of $T_*=2M-rI_n$ has full column rank
over $\mathbb Q$. Indeed a nonzero column relation would
give $P,Q\in\mathbb Q[Z]$ of degree below $m'$, with $P\ne0$
and $T_i P(i)=Q(i)$ at every $i\in I$. This follows by clearing
$\prod_{j\in J'}(Z-j)$ in the divided differences. The
coefficients for $P$ are the partial fraction numerators of
the relation and those for $Q$ carry an extra $T_j$.
By (1) the polynomial
$$
 (2Z+1)^2 Q(Z+1)P(Z)
 -(2Z+2)\big((2Z+1)Q(Z)+P(Z)\big)P(Z+1)
$$
vanishes at all but the last integer of $I$. Its degree is
at most $2m'$, so the identity holds everywhere.
Thus $Q/P$ satisfies the recurrence as a rational function.
It must have a pole at $-1/2$ or $1/2$ by evaluation of
the cleared recurrence at $-1/2$. The former propagates by
backward recurrence to all smaller half-integers and the
latter by forward recurrence to all larger ones. This is
impossible for a rational function.

Take $m'$ rows $I'\subset I$ giving a nonzero square minor.
On the rows $I'\cup J$ use the square matrix $C$ with columns
$T_* e_j$ for $j\in J'$ followed by $e_j$ for $j\in J$,
where $e_j$ here denotes a coordinate vector.
The first minor gives $\det C\ne0$. A common positive
denominator $D'$ of log size $O_r(m)$ suffices for all its
entries by [the entry bounds](local.md) applied at size
$3m'+3$. In fact the entries on these labels are unchanged
with the smaller size. Their real magnitudes are polynomially
bounded there by the sums in the same note and
$1/(2i+1)\le c_i\le1$. Therefore
$$
              0<|\det(D'C)|\le\exp(O_r(m^2)).                      \tag{15}
$$

At any odd prime $p$ let $a_p\ge0$ be the smallest integer
with $p^{a_p}M$ integral at $p$. Let $g_p$ be the minimum
$p$-valuation of a pairing in the theorem, allowing infinity
if all are zero. On $J$ take $p$-integral vectors $x$ in
the prescribed $V$ and on $I'\cup J$ take $p$-integral vectors
$y$ in $W$ annihilating the first $m'$ columns of $C$.
All vectors are extended by zeros off their indicated sets.
Then $v=p^{a_p}x$ and $u=p^{a_p}y$ satisfy local integrality,
commutation and all trace equations since each $Ov$ has
support in $J'$. Hence $y^t x$ is divisible by $p^{g_p-2a_p}$
if $g_p>2a_p$.

The reductions of the two spaces of parameters have dimensions
at least $m-c_v$ and $m-c_u$ by the diagonalization argument
of [§2](coupled.md). Complete independent lifts of $m-c_u$
such $y$ to an invertible local row operation on $D'C$.
Likewise use $m-c_v$ independent $x$ on the last $m$ columns.
The first $m-c_u$ rows now vanish in the initial $m'$ columns.
Of the last $m$ columns, $m-c_v$ have in those rows entries
divisible by $p^{(g_p-2a_p)_+}$. Every nonzero permutation
term uses at least $m-c_v-c_u$ such entries. This proves
finiteness of $g_p$ and
$$
 (m-c_v-c_u)(g_p-2a_p)_+\le \nu_p(\det(D'C)).
$$
Here the infinite case would give a zero determinant directly.
Summing over odd primes proves
$$
        \sum_{p>2}(g_p-2a_p)_+\log p=O_r(m)=o(n).                    \tag{16}
$$
The proof concerns unrestricted heights and exact rational
subspaces. It uses no bound on the heights of their equations.
