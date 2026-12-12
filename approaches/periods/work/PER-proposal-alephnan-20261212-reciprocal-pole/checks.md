# Reproduction and finite evidence

Python 3.10+ and its standard library suffice. In this directory run

~~~sh
python3 -B replay.py | diff -u output.txt -
python3 -B compress.py | diff -u compressed.txt -
~~~

[Main replay](replay.py) · [Main output](output.txt) ·
[Log reduction](compress.py) · [Reduced output](compressed.txt) ·
[Intervals](intervals.py)

These are author self-checks. The asymptotic results have separate
proofs. The finite construction chooses convenient representatives
of the allowed polynomial combinations and includes direct checks
of the output integrality and signs.

## Main construction

* `rogers_check` compares all coefficients of the six logarithmic
  monomials and reduces the Rogers dilogarithms in
  [the period proof](periods.md). `rates` uses integer square
  roots and outward log intervals for the four exponential rates.
* `row` evaluates (4) by synthetic division and exact integration.
  `differences` takes the corresponding integer linear combinations
  and compares every coefficient to (6)–(7). `prime_check` tests
  the congruences (A5) for all nineteen rows and (A6) for all
  sixteen differences at the indicated eligible primes. The
  column `full` counts rank two at those primes before excluding
  any exceptional factors. A count below `eligible` is permitted.
* `small` finds an integer kernel basis for $X$ by Bézout
  reduction and applies planar Gauss reduction to select a
  short vector. It checks directly that its residue is positive.
* `adjust` uses the full $d_{n+2}$ in place of the good-prime
  product for the rounding step. It clears the denominators
  of the log coefficients and any extra factors in the rational
  slots of the starting triple beyond $d_{n+2}$. For each prime
  power of $d_{n+2}$ it picks a two-column determinant with minimal
  truncated valuation and solves by the adjugate. Where needed it
  scales the triple and all earlier congruences by an extra power
  of this prime. In the singular case it can simply clear the
  remaining part at that prime. Thus the exceptional factors
  are determined directly in this finite construction.
  It verifies each simultaneous congruence and the final
  integrality. Scaling the triple before the rational corrections
  is a finite convenience. The separate asymptotic choices
  are in [arithmetic §4](arithmetic.md#4-clearing-and-freedom-to-round).
* `controls` uses the origin, six unit vectors and
  $(1,(1,2,3),1,1)$ as targets. It solves the real adjustment
  problem with rational midpoint values of the constants and
  the lower bound for the exponential. It then rounds integer
  multiples of $d_{n+2}$ in the first ten positions while retaining
  all sixteen congruences. Every resulting polynomial is checked
  against the exact slot requirements. The rank on the first
  seven targets must equal seven. The maximum absolute coordinate
  error on all eight targets is enclosed above by $\Delta$,
  using both sides of the final intervals including those of the
  scale. The last column gives $-n^{-1}\log\Delta$.
* `adjust_logs` uses (9)–(10), with all displayed exponents
  treated as exact rational numbers. It brackets
  the logarithm in each degree formula and requires the same
  integer floor at both endpoints. The column `multiplier` is the
  log of the largest absolute multiplier divided by $n$.
  The last column uses the same convention as the first replay,
  here for the six reduced log coefficients with targets
  $(1,2,3)$ and $(-3,-2,-1)$.

## Normalization and error

For the table entries take the least positive integer `den`
clearing all output coefficients in the ordered slots
$G,\pi^2,\log2,\log3,\log5,1$ of both forms. Divide both by
the joint gcd `content` after clearing. The residue column is
the normalized log of the corresponding multiple of $q$, i.e.
three times the absolute $G$ coefficient before taking the log.
Both forms are primitive **together**. The supplementary
[selection argument](primitive.md) is not needed for these
finite normalizations. It permits a simultaneous choice for
any finite list of mixed directions in the theorem.
The two decay columns are required to come from strictly positive
intervals for these particular targets.

The outward evaluations use $N=12n+700$ binary places. To obtain
$\pi/4$ and $G$, sum $a_k$ and $a_k h_k$ respectively, where
$$
  a_0=1/2,\quad a_{k+1}=\frac{(k+1)a_k}{2k+3},\qquad
  h_k=\sum_{j=0}^k\frac1{2j+1}.
$$
These follow by expanding $1/(1+t^2)$ on $[0,1]$ in powers
of $(1-t^2)/2$ and integrating with weights $1,-\log t$.
Indeed repeated integration by parts gives
$\int_0^1 t^s(1-t^2)^kdt=2^kk!/\prod_{j=0}^k(s+2j+1)$
for $s$ near zero. Differentiation at zero gives the second
weight, and the usual geometric series against $-\log t$
identifies the integral with $G$.
The omitted tails after $N$ terms are at most $2^{-N}$
and $(N+2)2^{-N}$ from $a_k\le2^{-k-1}, h_k\le k+1$.
The code rounds down and up at each intermediate step.

For $\log 2,\log 3,\log 5$ the replay uses the series of
$-\log(1-1/2),2\operatorname{atanh}(1/2)$ and
$2\log 2+\log(1+1/4)$. Rounding per term costs at most one
unit of $2^{-N}$ and the quoted padding includes the geometric
or alternating tail. The exponential bounds start with the
first 64 Taylor terms at the requested nonnegative exponent
divided by 1024, below one. Its tail is at most $3/64!<2^{-160}$.
Ten squarings rounded outwards give the two bounds.

For a positive rational $x$ scale by a power of two into $[1,2)$,
round the mantissa outwards at 48 bits, and use
$\log y=2\operatorname{atanh}((y-1)/(y+1))$ through exponent
39 with a geometric bound on the tail. The reported decimals
are accepted only when both endpoints round identically.
