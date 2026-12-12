# Exact checks of the thirteen rows

With Python 3.10 or later and its standard library run in this
directory

~~~sh
python3 -B replay.py | diff -u output.txt -
~~~

[Replay](replay.py) · [Saved text](output.txt) ·
[Theorem and rate table](proof.md)

These are author self-checks. The calculations for fixed
indices do not replace any argument about unbounded indices.

## Coefficients, contents and ranks

The function `reduce_form` applies (1), (5) and (6) by Horner
division, for $N=8,16,32,64$ and all thirteen shifts.
Independently, `moments` computes the same rows by summing
the monomial coefficients against monomial moments. It uses
the two initial periods in §2 of the proof. For $k\ge1$,
$$
 \begin{split}
 A_{k,z}&=\int_0^1\frac{y^k}{y-z}\,dy
       =z A_{k-1,z}+1/k,\qquad A_{0,z}=L_z,\\
 J_z(y^k)-2J_z(y^{k-1})
     &=\int_0^1 y^{k-1}\log(1-y/z)\,dy=(L_z-A_{k,z})/k .
 \end{split}
$$
The last equation follows by parts. The same difference for
$I$ equals $1/k$. Both methods must agree on every entry.

The replay checks (8)–(9), then removes the common integer
content across both sets of rows and computes the primitive
height. It checks the paired rank, the combined rank and the
elimination rank, including equality of the constraint spaces
from (3) and from all five unwanted slots. The combined cases
tested use $\tau=0,1,-1,48/7$.

## Arithmetic tests

* `w_at` computes the value, first derivative and both integrated
  divided differences in (R3) using Horner recurrences. It
  verifies (R2) at $a,c,4,-2,2,1/2$.
* `check_prime_table` checks the eight intervals, the four
  determinants of (A2) and their total prime weight.
  `verify_cartier` compares the predictions for $pC(M)$ in A
  and $C(M)$ in B with the exact values on all thirteen rows.
  The last output column counts primes $p\ge17$ in the
  retained windows with $p^2>d+12$ at each test size.
  The low polynomials in B use the same beta sum as in (A6)
  for each monomial of $S^r$, and direct extraction in
  $D_l(S^r L)$.
* To cover every window, `all_windows_at_512` checks one
  stated prime per interval at $N=512$. It computes every
  coefficient of $P_N$ by the binomial recurrence and verifies
  (A3) modulo $p$ in A and (A5) on the exact quotient by
  $p$ in B. At shifts zero and twelve the script also checks
  (A1) against direct summation of the original coefficients.
  These finite checks use $p\mid P_N$ only where division is
  justified by the exact coefficients.

For a second finite screen of $T(2)$ let $z_j=C(y^jP_N)$
as in [§1 of the arithmetic proof](arithmetic.md). Let
$D$ be the least positive integer making
$D(z_j-2^j z_0)$ Gaussian integral for every $j\le12$.
Let $g$ be the ordinary integer gcd of all real and imaginary
coordinates of these differences after multiplication by $D$.
Then (3) forces $(D/g)T(2)z_0\in\mathbb Z[i]$ by summation.
Consequently the common reduced denominator of the two
coordinates of $(D/g)z_0$ divides $T(2)$. The column
`t_divisor` gives the log of this necessary divisor divided
by $d$. Its values at the four sizes are
$.561623,.774430,.901042,1.016807$.
Each already excludes (2) by the bound
$|T(2)|\le8191e^{d/4}$. This comparison is finite.
The replay also checks that $D$ divides the absolute
triangular determinant in (R4). Indeed $y^j-2^j$ is
divisible by $y-2$ in $\mathbb Z[y]$ and the entries in
(R5) are integral after this common multiplier.

## Intervals

For the real evaluations the replay uses $B=8d+300$ binary
places. To enclose $\pi/4,G$, use the respective sums of $a_k$
and $a_k h_k$ with
$$
 a_0=1/2,\quad a_{k+1}=a_k(k+1)/(2k+3),\qquad
 h_k=\sum_{j=0}^k 1/(2j+1).
$$
Expand $1/(1+t^2)$ on $[0,1]$ in powers of $(1-t^2)/2$
and integrate with weights $1,-\log t$ respectively. The
second integral equals $G$ by the alternating geometric
series, whose term integrals against $-\log t$ are absolutely
summable. The weights follow by evaluating
$$
 \int_0^1 t^s(1-t^2)^k\,dt
   =\frac{2^k k!}{(s+1)(s+3)\cdots(s+2k+1)}
$$
and its negative derivative at $s=0$. Since
$a_k\le2^{-k-1}$ and $h_k\le k+1$, the tails from $k=B$ are
at most $2^{-B}$ and $(B+2)2^{-B}$. Every addition and
multiplication of positive interval bounds is rounded outward.

For $\log 2$ sum $2^{-j}/j$ through $B$ with tail at most
$2^{-B}$. For $\theta,\log 3,\log(5/4)$ use the first $B/2$
terms of the respective series
$$
 \sum_{k\ge0}\frac{(-1)^k 2^{-2k-1}}{2k+1},\qquad
 \sum_{k\ge0}\frac{2^{-2k}}{2k+1},\qquad
 \sum_{k\ge1}\frac{(-1)^{k+1} 2^{-2k}}k .
$$
These follow from the series for arctangent, twice the
inverse hyperbolic tangent and the ordinary logarithm.
Each discarded tail is bounded by $4\cdot 2^{-B}$ in
absolute value by a geometric sum. Each flooring costs
at most $2^{-B}$. Recover $\log 5$ by adding $2\log 2$.

Each raw value interval must exclude zero. To enclose the log
of a positive quantity, rescale by a power of two to $1\le x<2$
and bound $x$ outwards on a mesh of $2^{-48}$. At either endpoint
use $t=(x-1)/(x+1)$ and
$$
 \log x=2\sum_{j=0}^{19}\frac{t^{2j+1}}{2j+1}+R,\qquad
       0\le R\le\frac{2t^{41}}{41(1-t^2)}.
$$
Both bounds must round to the same six decimals. The same
log enclosures, with comparisons of rational squares, check
the strict constants in the proof.

## Growing shifts

For [part 4](growth.md) use
$J=12+\lfloor\sqrt N\rfloor+\lfloor d/5000\rfloor$.
The column labelled `kernel` in the output is the dimension
of the explicit space $K_J$, which is contained in the full
formal kernel. The replay constructs each of its displayed
basis elements by taking $E$ to be a monomial. It checks the
degree, vanishing at $2$ and both zero rows. It also checks ranks and primitive
rates for all $J+1$ rows. Here raw decay uses the larger of
the two maxima over the shifts, and rates are divided by $d$.

| $N$ | $d$ | $J$ | $\dim K_J$ | Multiplier | Raw | Net | Height |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 56 | 14 | 2 | 1.165050 | 1.322683 | .157634 | 3.837538 |
| 16 | 112 | 16 | 4 | 1.130762 | 1.382370 | .251609 | 3.688695 |
| 32 | 224 | 17 | 5 | 1.154576 | 1.419976 | .265400 | 3.640862 |
| 64 | 448 | 20 | 8 | 1.186058 | 1.436465 | .250407 | 3.641763 |
