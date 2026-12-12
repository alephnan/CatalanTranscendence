# Primitive rates at any prescribed finite list of slopes

For the [theorem](proof.md) or its [corollary](reduction.md),
fix any finite collection of pairs of relatively prime integers
$(r,s)$. This includes the pure outputs and the directions
corresponding to any finite list of rational slopes.
For every target the forms can be chosen so that all
$6(rg+sh)$ have primitive content $e^{o(n)}$ simultaneously,
and similarly with primes on $g,h$. Here content is the gcd
of the integer coefficients in the ordered slots
$$
        G,\quad\pi^2,\quad\log2,\quad\log3,\quad\log5,\quad1.
$$
In particular the real decay exponent and coefficient height
exponent, when defined, are unchanged on division by content.
We can include $(1,0)$ and $(0,1)$ to cover the joint content
of both rows as well.

## A selection argument

Consider integer perturbations preserving $q$. Suppose for a
fixed $(r,s)$ the gcd $D$ of all coefficients over all the
corresponding perturbation rows $6(r\Delta g+s\Delta h)$
satisfies $\log D=o(n)$. Allow independent multipliers in
$\{0,\ldots,n^2\}$ for the perturbations. Any prime divisor
of the resulting content divides $2q$, since the first two
slots are $2rq,-sq$ and $\gcd(2r,s)\le2$.

Choose these multipliers uniformly and independently.
For each $p\mid2q$ there is a coefficient of some perturbation
of valuation $v_p(D)$. Conditioning on all other multipliers,
the probability that all output coefficients are divisible by
$p^{v_p(D)+k}$ is at most $p^{-k}+1/(n^2+1)$. Indeed the
selected coefficient imposes at most one residue class modulo
$p^k$ on its multiplier. Take $k=1$ at
$p>n/\sqrt{\log n}$. These probabilities sum to $o(1)$
because $\log q=O(n)$ implies $O(n/\log n)$ such prime divisors.
At smaller primes take $k$ a sufficiently large constant that
$\sum_{j\ge2}j^{-k}$ is less than the reciprocal of twice the
number of prescribed directions. The accumulated rounding
terms $1/(n^2+1)$ also tend to zero. The union bound thus
allows a choice avoiding all bad events for the full list.
The resulting content in each direction divides
$$
             D\prod_{p\le n/\sqrt{\log n}}p^{k-1}
$$
using the constant $k$ in the product, so its log is $o(n)$.
This uses just the prime number theorem and the hypotheses on
$D,q$.

## Perturbations before reducing the logarithmic coefficients

Use the sixteen $L_* M V_j$ from [the arithmetic construction](arithmetic.md).
Multipliers of size $n^2$ leave the rounding error rate unchanged.
At every good prime, (A6) has rank two. Since $M$ has valuation
one and $6L_*$ is a unit, some rational slot of a perturbation is
nonzero modulo the prime in the chosen direction.

For the remaining primes we bound the gcd of the logarithmic
coefficients **before** multiplying by $L_* M$.
Choose one log coordinate in which (7), after mixing by $(r,s)$,
has a nonzero multiplier at some point. This is possible from
the $L$ term when $r\ne0$, and from the $b_{-2}$ term otherwise.
Apply the invertible sixteen by sixteen matrix of arithmetic §3
over the rationals at $n-14$.
The sixteen values of the chosen coordinate are that matrix
applied to the eight pairs of Legendre values, each pair scaled
by the corresponding fixed multiplier. The denominators of the
inverse divide a fixed nonzero polynomial in $n$, after clearing
constants, since its entries are rational functions of $n$.
Consequently their gcd divides a nonzero polynomial factor times
the gcd of the two consecutive Legendre values at one of these
points. This latter gcd has log $o(n)$ by exactly the proof
of [arithmetic §1](arithmetic.md#1-a-short-combination-killing-the-quadratic-logarithm),
with $-3$ replaced by that integer $c$ outside $[0,1]$.
Here the determinant is again $-2/(j+1)$ and $P_k(c)$ does
not vanish. At the remaining primes $M$ is a unit, so the
cost of scaling is at most $\log L_*=o(n)$. This proves the
required property of $D$.

## Perturbations after reducing the logarithmic coefficients

Take $c=-80$, $m=\lfloor .11n\rfloor$. Independently for each
output allow both $d_j K_j(c)$ with $j=m,m+1$. By (5) the
added log coefficients have upper rate $.11(5.775+1)<.746$,
and the real changes have upper rate
$-.11(5.774-1)<-.525$. These rates preserve (10), even with
multipliers of size $n^2$.

It suffices to show that the gcd of
$d_j P_j(c),d_j Z_c(P_j)$ for $j=m,m+1$ has log $o(n)$.
Indeed $b_c$ has primitive coefficient vector and at least
one of $r,s$ is nonzero. The consecutive determinant before
the factors $d_j$ is $-2/(m+1)$, so primes above $m+1$
do not contribute for large $m$, and for fixed $K$ the
primes up to $m/K$ contribute $O(m/K)+o(m)$ in log by the
bound $2d_{m+1}^2$. A prime dividing $m+1$ above $m/K$
costs at most two powers, and their total log cost is
$O(\log m)$. For the other primes above $m/K$ and up to $m+1$,
apply the last congruence of (A5) at these two indices.
The quotient $k$ is fixed in $\{1,\ldots,K\}$, the factor
$Z_c(P_k)$ is a unit for all sufficiently large such primes,
and the two consecutive low Legendre values cannot both
vanish modulo $p$. As $p$ occurs once in both $d_j$, at
least one $d_j Z_c(P_j)$ is a unit there. Taking $K$ arbitrary
finishes the proof.
