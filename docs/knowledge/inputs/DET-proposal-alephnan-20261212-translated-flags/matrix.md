# A truncated translation matrix

Use $h\ge1$, $D\ge6h$, $h\le k\le4h$, $\tau\ne0$ as in
[the block comparison, §3](proof.md). This note proves the two
facts following (6).

First work over $\mathbb C[[z]]$, with the $w$ coordinate truncated
to degree $<h$. Use $C$ for multiplication by $e^{-\tau w}$ with
this truncation, and $Y$ for $w\mapsto w+z$ on the polynomial
representative. Let $M=e^{\tau z} Y C-CY$. Its $(j,i)$ entry is
$$
 M_{ji}=-e^{\tau z}\sum_{r=h}^{\infty}
                  \binom rj z^{r-j}\frac{(-\tau)^{r-i}}{(r-i)!},
                  \qquad 0\le i,j<h.                                \tag{9}
$$
Indeed on $w^i$, substituting in the full product before truncating
would give $e^{-\tau w}(w+z)^i$ after multiplying by $e^{\tau z}$.
The second term removes this expression in degrees $<h$. The
negative omitted tail gives (9). Substitution preserves total degree,
so these formulas descend to the component quotients in the proof.

**Orders of minors.** Every $q$ by $q$ minor has order at least
$q^2$ in $z$. Expand using (9) as a product of two arrays indexed
by $r$. Only distinct indices contribute. The smallest sum of
$q$ indices is $qh+\binom q2$, and the largest sum of the used
row numbers is $q(h-1)-\binom q2$. The difference is $q^2$.
The sums are valid coefficient by coefficient since only finitely
many terms contribute to any fixed order.

Equality holds with rows $h-q,\dots,h-1$ and columns $0,\dots,q-1$.
At the lowest order the index set must be $h,\dots,h+q-1$.
After removing powers of $-\tau$ and nonzero factorial factors the
two determinants to check are
$$
       \det\left[\binom rj\right]_{j,r},\qquad
       \det\left[r(r-1)\cdots(r-i+1)\right]_{r,i}.
$$
In the first, divide the column at $r$ by $\binom r{h-q}$.
The remaining polynomials in $r$ have successive degrees
$0,\ldots,q-1$ and nonzero leading coefficients. The same is
already true in the second determinant. Both are nonzero by
evaluation at $q$ distinct points.

**First $k$ coefficients.** Over $\mathbb C[[z]]$, move an entry of
smallest order to the first diagonal position, scale by a unit and
clear its row and column. That pivot divides every entry, and
the remaining entries still have at least its order. Iterate.
Invertible row and column operations preserve the minimum order
of each size of minor by multilinearity in both directions.
For the resulting diagonal powers of $z$ in nondecreasing order
the sum of the first $q$ exponents is therefore $q^2$.
The exponents are $1,3,\dots,2h-1$. Modulo $z^k$ the rank over
$\mathbb C$ is
$$
                    hk-\sum_{i=0}^{h-1}\min(k,2i+1).
$$
All components have at least $k$ coefficients, so the same bound
on the number of equations applies to the block.

**Full kernel.** Lift any input in the kernel of (6) to formal
series. Its output has every component divisible by $z^{D-h+2}$.
Inverting the diagonal decomposition loses at most $2h-1$ powers.
Thus the input has every component divisible by $z^{D-3h+3}$.
This suffices when $k\le D-3h+3$. For the entire stated range use
the following sharper inverse.

Multiply row $j$ by $z^j$ in (9) and remove the common unit
$-e^{\tau z}$. Write $a_r=(\binom rj)_{j=0}^{h-1}$ as a column
and $b_r= ((-\tau)^{r-i}/(r-i)!)_{i=0}^{h-1}$ as a row. The
result has the factorization
$$
  \sum_{r\ge h} a_r z^r b_r =
  [a_h\ \cdots\ a_{2h-1}]
     \operatorname{diag}(z^h,\ldots,z^{2h-1})\, B(z).
$$
The constant part of $B$ has rows $b_h,\ldots,b_{2h-1}$.
Indeed the terms from $r\ge2h$ give only positive powers after
inverting the first two factors. Both constant square matrices are
invertible by the computation at $q=h$. The scaled output vanishes
modulo $z^{D+1}$ in every row. Therefore the input vanishes modulo
$z^{D+1-(2h-1)}$. Since $D\ge6h$ and $k\le4h$, this proves the
second assertion.

[The replay](replay.py) computes the matrix both from its two
finite operations and from (9). It also computes the ranks modulo
powers of $z$ by independent rational elimination for two nonzero
shifts in sizes through $h=7$.
