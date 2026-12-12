# Controls and exact records

Use Python 3.10 or newer with assertions enabled. From this
directory run

~~~sh
python3 -B replay.py | diff -u output.txt -
python3 -B identities.py | diff -u identities.txt -
~~~

The [first program](replay.py) checks equality of all
[primitive records](records.json) with recomputed integers.
It prints the normalized [rates](output.txt) of the proof note.
The [second](identities.py) challenges separate matrix identities
and prints the [counts](identities.txt). Only these finite
cases are certified by the code. All asymptotic arguments are
in the accompanying notes.

## Determinants

Use the recurrence at $X=0,1$ to obtain the affine entries,
clear each row exactly and compute determinants by Bareiss
elimination with row swaps and exact remainder checks.
Interpolate from $X=0,\ldots,n$ by forward differences using
the binomial polynomials. Check against separately generated
matrices at $-3,n+2$. Divide all coefficients by their signed
gcd, with the sign making the leading coefficient positive.
Each record gives the ascending list, degree, maximum absolute
coefficient, sum of absolute coefficients and the numerator
and denominator of the signed factor $P_n/\Delta_n$.

Triples $[a,b,h]$ for real intervals mean
$[a\,2^{-h},b\,2^{-h}]$. Work at $h=6n^2+384$ for evaluating
$G$ and $P_n(G+t)$. To enclose $G$, write
$$
 G=\int_0^1\frac{-\log x}{1+x^2}\,dx
   =\sum_{k\ge0} 2^{-k-1} E_k,\qquad
 E_k=\int_0^1(-\log x)(1-x^2)^k\,dx .
$$
Integrating by parts for
$\int_0^1 x^\alpha(1-x^2)^k\,dx$ near $\alpha=0$ and
differentiating there gives $E_0=B_0=1$ and
$$
 B_{k+1}=\frac{2k+2}{2k+3} B_k,\qquad
 E_{k+1}=\frac{2k+2}{2k+3}\left(E_k+\frac{B_k}{2k+3}\right),
 \qquad B_k=\int_0^1(1-x^2)^k\,dx .
$$
Use the first $h$ terms with outward rounding and add at most
$2^{-h}$ for the tail, since $E_k\le1$. Apply interval Horner
recursion to the polynomial in $G+t$ to enclose every Taylor
coefficient. Both $P_n(G)$ and $P'_n(G)$ exclude zero.
Direct integer sums for the real and imaginary parts of $P_n(i)$
give its squared modulus.

## Two closest zeros at each recorded size

Search increasing radii $2^{-j}$ for circles centered at $G$
where the terms of order zero, one and two respectively
strictly dominate the sum of the other absolute Taylor terms.
Use a lower bound for the chosen magnitude and upper bounds
for all others. The three exponents are stored as
`circle_exponents`. Rouché's theorem gives respectively zero,
one and two zeros counted with multiplicity in these disks.
The three dominating coefficients agree in sign. Thus the
polynomial changes sign on each intervening interval to the
left of $G$, giving one simple real zero in each annulus.
Bisect on $P_n(G-t)$ using the Taylor intervals and outward
rounding through adjacent grid points of denominator
$2^{10n+80}$, checking every sign. The last two interval
triples give the positive distances to $G$. No monotonicity
of the polynomial on an entire annulus is required.

## Constants and matrix checks

For the [rational bounds](constants.py) scale a positive rational
argument into $[1,2]$ by powers of two. Use the first 40 terms
of $2\operatorname{atanh}((x-1)/(x+1))$. Truncating the
transformed argument down to a multiple of $2^{-100}$ costs at
most three units since it lies in $[0,1/3]$. Each term is
rounded down with loss at most one unit. The omitted geometric
majorant is below one unit. Use both bounds also for $\log 2$
and multiply with endpoints reversed for negative exponents.
For $r$ of (1) use integer square roots. All displayed control
decimals require agreement after rounding the two endpoints.

The second program checks the separate partial fractions
underlying (R2) for $0\le k\le24$, and the exact diagonal
similarity on all pairs of common labels at $X=-2$ for
$n=8,12,16$. It then uses nonuniform half-integer sites
$h_{j^2+j}$, $0\le j<m$, with positive weights
$((2j+1)/(j+1)^2)^2$ for each $m=3,\ldots,7$.
Signs of the chosen square roots may vary, giving additional
diagonal signs in (R6) without changing (C3) or (C4).
Check (C3) for every square minor, the doubled-site formula
(C4) for every pair of equal-size disjoint sets, and the
Laplace expansion and signs of the disjoint terms in (C2)
for every principal set.
