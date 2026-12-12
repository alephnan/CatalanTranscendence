# Scope and provenance

Rafael Guevara requested parallel work toward transcendence of Catalan's
constant. OpenAI Codex (GPT-6, effort not exposed) reserved
`PER-proposal-alephnan-20261212-binomial` in periods. One writer,
canonical main `fe3b5abcf1024f6a8de7fff023a392ad07505226`. The
12 December UTC round began at 00:07 with a one-hour budget including
fifteen minutes for checks. The priority proof receipts await
maintainer action. No priority theorem is assumed.

## Question

Can the square-root series method for arbitrary rational slopes give
**positive** moment pencils with a strict analytic gain at every size
in the central binomial coordinate? Can one close the remaining gap by
changing the piecewise linear companion? The original test used
$x=u/(1+u)^2$, $y=2+u+1/u$ and a proper real subinterval of $[0,4]$
for the moment support. We translate $y$ by $-2$ in the proof.
The coefficient of the target after translation back is the central
binomial coefficient. Loss of the gap or of unconditional nonvanishing
would defeat the analytic target. Compare decay with the *primitive*
denominator cost before pursuing irrationality. Stop that test on a
strict negative margin. The class-wide decision concerns all admissible
companions on two specified intervals. One positive moment pencil by
itself would not settle it.

## Closest comparisons

* [#137, Theorem 1](https://github.com/alephnan/CatalanTranscendence/blob/8f23ef55a6d508ce2f428339bb9d20ef6ca273ce/approaches/periods/work/PER-proposal-alephnan-20261211-slit/proof.md)
and [#139, Theorems 1–3](https://github.com/alephnan/CatalanTranscendence/blob/5ca6840a29b210d8e48c3fed321dd23a200f9af3/approaches/periods/work/PER-proposal-alephnan-20261211-ghost/README.md)
consider $T=(1-6x+x^2)^{-1/2}$. Both are unreviewed. They obtain
small prefix rates and #139 increases the regular disk. The missing
determinant estimate motivates using $T=(1-4x)^{-1/2}$ and imposing
positivity directly in the moment variable. The new test gives
nonvanishing, with larger arithmetic cost.
* At the base above, the [triangle Hankel argument, §1](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md)
constructs positive moments in $1,G$ from a different integral. The
[even mixed-moment pencil](../../../determinants/work/DET-proposal-alephnan-20261124-design-optimization/arithmetic.md)
uses eigenvalue counts in a reduced characteristic polynomial.
We use that distinction between rank and nonzero eigenvalues. Here
rational symmetric Toeplitz matrices of bounded order determine the
limiting contribution of entire prime bands for each rational slope.
Neither earlier result is used as a theorem. Both are treated as
unreviewed for this comparison.
* Open #128–140 were compared at this base. The moving poles,
mixed moments, reflected and algebraic Legendre coordinates, trace
germs and cubic recurrence use other kernels or tests. The closest
prime-class cancellation is [#139, (11)](https://github.com/alephnan/CatalanTranscendence/blob/5ca6840a29b210d8e48c3fed321dd23a200f9af3/approaches/periods/work/PER-proposal-alephnan-20261211-ghost/matching.md).
[Our calculation](moments.md) uses only a four-step recurrence.
A literature check on Catalan's constant with Hankel, Chebyshev
and cosine moments is a comparison of accessible statements.
No historical priority claim.

**Source statement checked.** We use the
[prime number theorem in fixed progressions, Rudnick, 26 May 2015, §2](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2)
for the von Mangoldt sums in the two reduced classes modulo four.
Prime powers of exponent greater than one cost $O(\sqrt x\log^2 x)$
by counting. Thus the sum of $\log p$ in either class through $x$
is $x/2+o(x)$. The remaining calculations are given here.
No independent review or formal verification is claimed.

## Checks and numerical conventions

The replay is standard-library Python, run here on CPython 3.14.7.
`python3 -B replay.py` gives [the output](output.txt).
`python3 -B replay.py --records` writes all eighteen exact records in
one JSON array. Each contains the primitive integer coefficients in
ascending powers with positive leading term, the multiplier on
$\Delta_n$, degree, height, coefficient sum of absolute values
(`length`) and enclosing intervals for $P_n(x_b)$ and $P_n(G)$.
Divide the two endpoints by $2^{\text{denominator_bits}}$.
The output pins the SHA256 of that JSON without its terminal newline.
Logarithms printed to six decimals are diagnostics.

**Integral controls.** Through degree 128 the four-step recurrence
is compared to the explicit sum. The three weights in the proof
use $q=0,2,0$ respectively. Positivity for the second follows
from $2S\ge J$ and $H\ge0$ after writing it as $\rho+2H-J+2S$.
The third is $\rho+2H+J/2$. We check prime-power residues on the
positive indices $p^h\le j\le\min(1800,(p-1)p^h)$ at $p\ge7$.
First even thresholds within this range use the first compressed
coefficient nonzero modulo each prime. This accommodates exceptional
prime divisors of rational numerators. No limit is inferred from
the sample. The real energy bounds use the series for
$\log x=2\sum_{j\ge0}z^{2j+1}/(2j+1)$, $z=(x-1)/(x+1)$, with an
absolute geometric tail.

**Determinants.** Row clearing, integer elimination and Newton
interpolation at $0,\ldots,n$ give all coefficients. We check
the value at $-3$ and the leading coefficient, then divide by
the gcd of all integer coefficients. To check (10), matrix
powering modulo $p$ to an exponent at least $n$ kills the
generalized zero eigenspace. Its rank counts exactly the nonzero
eigenvalues with algebraic multiplicity. We compare the resulting
coefficient valuation with the actual primitive polynomial, including
the block at residue zero. The test covers the full matrices and deletions of one in four
cosine indices. It uses $7\le p\le2n$ with
$2n\le(p-1)p$.

For the central binomial check, the coefficient of $x^j$ in
$u^i/\sqrt{1-4x}$ equals $\binom{2j}{j-i}$. This follows by
expanding $(2+2\cos t)^j=(1+e^{it})^j(1+e^{-it})^j$ and comparing
with the geometric cosine series in Theorem 1. The replay compares
the resulting size-ten Hankel determinant with the transformed
pencil at four integer inputs and five choices of parameters.

**Outward intervals.** Put $A_j=\int_0^1(1-x^2)^j\,dx$. Integration
by parts gives
$\int_0^1 x^a(1-x^2)^j dx=(a+1)^{-1}\prod_{k=1}^j 2k/(a+2k+1)$
for $a>-1$. Differentiation at zero and the geometric expansion
of $1/(1+x^2)$ in $(1-x^2)/2$ give
$$
       G=\sum_{j\ge0}2^{-j-1} A_j\sum_{k=0}^j\frac1{2k+1}.
$$
Here $\int_0^1(-\log x)/(1+x^2)\,dx=G$ by the geometric series
with summable absolute integrals. The inner product with $A_j$
is at most $\int_0^1-\log x\,dx=1$, so the tail starting at $B$
is at most $2^{-B}$. For $\pi$, the tangent addition law gives
$\tan(4\arctan(1/5))=120/119$, hence
$\pi=16\arctan(1/5)-4\arctan(1/239)$ by subtraction and the
first-quadrant ranges. The alternating tails and each arithmetic
operation in the evaluator are rounded outward in units of
$2^{-B}$, $B=3n^2+180$. The final intervals use sign-aware
Horner evaluation.
