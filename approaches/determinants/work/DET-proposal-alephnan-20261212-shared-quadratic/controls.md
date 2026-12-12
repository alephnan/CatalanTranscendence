# Finite checks

Run both commands from the package directory with Python 3.10
or newer, the standard library, and assertions enabled.

~~~sh
python3 -B replay.py | diff -u output.txt -
python3 -B analytic.py | diff -u analytic_output.txt -
~~~

The [first script](replay.py) verifies the [saved integer
witnesses](witnesses.json) by equality after JSON parsing.
It also recomputes the [printed output](output.txt).
The [other script](analytic.py) and its [derivation](analytic_checks.md)
check the real kernels and their constants separately, including
all entries at $n=4,8,12$.

## Determinants

At $n=8,16,24$ clear a single common entry denominator $d$
in (4). Compute the scaled determinant at $0,1,\ldots,n$
by integer Bareiss elimination with row pivoting, checking
every exact division. The differences at zero of order $j$
give the coefficient of the falling factorial of order $j$
after division by $j!$. These polynomials span degree at most
$n$. Also evaluate the result and the matrix separately at
$-1,-7,n+3$. Divide the recovered coefficients by their
signed gcd to make the leading coefficient positive. The
ratio of $d^n$ to this signed gcd is the signed multiplier
$\epsilon_n d_n$ of the raw determinant.

Each record contains $n$, the true degree, all primitive
integer coefficients in **ascending** powers, the signed
multiplier as numerator and denominator, the maximum absolute
coefficient, the sum of absolute coefficients, a signed real
interval and the exact dyadic valuation.

## Dyadic and real values

Let $V$ be the valuation predicted by (6) after adding that
of the signed multiplier. With $m=\deg P_n$ compute
$2\eta$ modulo $2^{V+m+1}$ from the rational series, removing
the exact powers of two from each summand before inversion.
Stop once $2k-s_2(k)\ge V+m+1$ since this increases strictly.
Evaluate $2^mP_n((2\eta)/2)$ by integer Horner arithmetic
and check that the residue is $2^{V+m}$.

Use $b_k=\int_0^1(1-x^2)^k\,dx$ and
$M_k=\int_0^1(-\log x)(1-x^2)^k\,dx$. Expanding the
geometric series in $(1-x^2)/2$ gives
$$
 G=\sum_{k\ge0}2^{-k-1}M_k,\qquad
 b_0=M_0=1,\quad b_{k+1}=\frac{2k+2}{2k+3}b_k,\quad
 M_{k+1}=\frac{2k+2}{2k+3}
             \left(M_k+\frac{b_k}{2k+3}\right).
$$
For the recurrences integrate $x^s(1-x^2)^k$ by parts and
differentiate at $s=0$. The multiplier is
$(2k+2)/(2k+3+s)$. Differentiation under the integral follows
by domination for $|s|<1/2$. As $0\le M_k\le1$, after
$B=512+5n^2$ terms the remaining sum is in $[0,2^{-B}]$.
Round each operation outwards at scale $2^{-B}$, also in
interval Horner evaluation of the primitive polynomial. Store
the outward-rounded interval as $[l,h,e]$ meaning
$[l\,2^e,h\,2^e]$. All three intervals exclude zero.
Asymptotic nonvanishing at the real point is unnecessary.

## Rates

The last five numerical columns following the valuation are
the logarithms of the odd part $d_n2^{-\nu(d_n)}$, $d_n$,
$\|P_n\|_1$, $|P_n(G)|$ and the product in (1), each divided
by $n^2$. For positive rational arguments scale to $[1,2)$
by powers of two and enclose the scaled number to 72 binary
places. For $1\le x\le2$, put $t=(x-1)/(x+1)$. Use
$2\sum_{j=1,3,\ldots,53}t^j/j$ and bound the remaining log
series by $2t^{55}/(55(1-t^2))$. Both endpoints must round
to the same printed decimal.

The [prime computation](odd.md) includes an exact finite check
of the large-prime table and its integral, and algebraic
checks of the constants in the small-prime integral. The 160
small-prime sample comparisons test the counting formula. The
full small-prime proof uses the interval decomposition in
that note. The replay also checks every strict rate comparison
for [separation](separation.md) and [stability](stability.md).
No effective starting height is inferred from these checks.
