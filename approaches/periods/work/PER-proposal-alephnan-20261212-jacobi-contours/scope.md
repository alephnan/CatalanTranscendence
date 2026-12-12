# Coupled integrals along several paths

PER-proposal-alephnan-20261212-jacobi-contours. Rafael's assignment,
OpenAI Codex GPT-6, effort not exposed. Fresh main
8f3d44aee4be3954c7ebd805303549c01ff2ee64. 05:04–06:04 UTC with
last 15 minutes for checks.

Consider a different path design around the two-log problem of the
active Jacobi proposal. For P with orthogonality at all selected
endpoints, sum ∫ P(y) log((y−a)/(s−a))/(y−b) over routes s→t.
The coefficient of the nuisance derivative primitive at a comes
from the total endpoint log at a. Seek a non-shuffle cycle killing
these coefficients while retaining G and π². First price the
archimedean decay over all routes against the primitive denominator
for the joint projection at three sizes. Target M2. Keep only
useful decisions and stop designs with a fixed loss. No overlap on
the open determinants and grids #138,143,144,147–154 or the
univariate Jacobi plan. Five priority verdicts still handed off.
Python standard library only.


## Selection and comparisons

The two paths in (1) both start at 1. The logarithm is normalized
at the other endpoint of each path. For the equal endpoint orders
the three primitive tests at $n=48,96,192$ failed. The all-shift
question was retained because it tests the full class of fixed
polynomial changes that a follow-up would use to cancel the
leading asymptotic terms. The calculation also measures how much
arithmetic survives a variable direction. The projected
irrationality test needs strict nonzero decay. A positive result
at every rational slope would eliminate every dependence having
a nonzero coefficient of $G$.

* [Six Jacobi shifts, Theorems 1–3][multi] at
  d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1 gives integer forms
  after clearing in five slots on $[0,1]$. Its direction and
  elimination tests concern a different polynomial and kernel.
  It is unreviewed for this comparison. Here the endpoint logs
  cancel identically and a single evaluation at $i$ sets the
  two target coefficients.
* [Cubic recurrence, denominator spacing][spacing] at
  0e2114510e7150618d46c87c736b6e4ea2537f7e counts short gaps
  in zeros of a different homogeneous recurrence modulo a prime.
  In the present argument short gaps give evaluations of
  incomplete binomial sums. A three-hit determinant handles
  two varying coordinates. Compare the [fixed shifts][fixed]
  of the logarithmically converging Calegari recurrence at the
  base above. These comparisons are unreviewed. No result from
  any research package is assumed.
* The [NIST DLMF (25.16.3)](https://dlmf.nist.gov/25.16.E3),
  **source statement checked**, gives $\psi(x)=x+o(x)$ as
  $x\to\infty$. This is the logarithm of the lcm through $x$.
  Removing proper prime powers costs $O(\sqrt x\log^2 x)$ by
  counting bases, exponents and weights. The analytic proof
  uses only elementary algebra, complex analysis and coefficient
  bounds. No historical priority is claimed.

## Replay

Python 3.10+ and standard library. Author environment CPython
3.14.7. In this directory run

~~~sh
(python3 -B replay.py && python3 -B shifted.py) | diff -u output.txt -
~~~

The geometric test uses rational arithmetic with the error
account in [the path proof](integral.md). The arithmetic tests
check both coordinates of (5) and (6) at all $2\le n\le96$,
$n<p<2n$ and the extra pair $(404,617)$ where a double pole
reduces to a simple one at both coordinates. The [shifted
tests](shifted.py) compare the exact remainders, the evaluation
of the three high blocks and the binomial differences for
$A_0=n+i+y^2$, $A_1=(1+i)y$, $A_2=2n-iy^3$ at $10\le n\le90$
and $n+8\le p<2n$. The arithmetic in the tests is independent
of the argument counting large gaps.

The six [records](witnesses.json) give the primitive polynomial
at $G-\kappa\pi^2$ in ascending powers with positive leading
coefficient, degree, height, coefficient one-norm and enclosing
rational interval for its value. Regenerate with
`python3 -B replay.py --write`. The constants routine adapts
[the quarter-shift replay, constants()][quarter] at
9344c1daa4debba6f98afd48832e8c78b07e1ee2. For $\pi$ use
$16\arctan(1/5)-4\arctan(1/239)$ by tangent addition and the
range of the angles. Alternating series errors are at most the
first omitted term. For $G$ use
$$
 G=\int_0^1\frac{-\log x}{1+x^2}dx
 =\sum_{k\ge0}2^{-k-1}\int_0^1(1-x^2)^k(-\log x)dx .
$$
The first identity follows from the alternating expansion with
integrated remainder tending to zero. For the second, expand
the geometric series in $(1-x^2)/2$. The tail after $b$ terms
is bounded by $2^{-b}$. The inner integral follows by negative
differentiation at zero of
$\int_0^1 x^a(1-x^2)^k dx=(a+1)^{-1}\prod_{j=1}^k 2j/(2j+1+a)$,
from integration by parts. The four variables in the script
bound the value and negative derivative by outward rounding at
1600 bits. The reported logarithms of the finite examples are
numerical diagnostics. No formal build is claimed.

[multi]: https://github.com/alephnan/CatalanTranscendence/blob/d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1/approaches/periods/work/PER-proposal-alephnan-20261212-multilift/proof.md
[spacing]: https://github.com/alephnan/CatalanTranscendence/blob/0e2114510e7150618d46c87c736b6e4ea2537f7e/approaches/periods/work/PER-proposal-alephnan-20261211-cartier-periods/density.md
[fixed]: ../PER-proposal-alephnan-20261125-calegari-real/shifts.md
[quarter]: https://github.com/alephnan/CatalanTranscendence/blob/9344c1daa4debba6f98afd48832e8c78b07e1ee2/approaches/determinants/work/DET-proposal-alephnan-20261211-quarter-shift/finite.py


The coordinator authored this package. A separate OpenAI Codex
worker provided a same-family advisory reading of the statement,
the congruences and gap determinants, and continuation through
(16) and (17). It led to specifying the first retained hit
in each group. The worker also checked the original single-index
replay. The coordinator checked both replays and the final
submission. These checks do not supply an independent verdict.
Rafael owns admission. No changes to existing claims are requested.
