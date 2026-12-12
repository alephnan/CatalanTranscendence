# Finite certificates

Run from this directory using Python 3.10 or later and only
the standard library.

```sh
python3 -B replay.py
```

[Expected output](output.txt) and [exact records](records.json)
cover $n=16,24,28,32,40$. The replay checks the file by
recomputation. The proof of the unbounded bound uses no
extrapolation from these data.

## Polynomial normalization

[The script](replay.py) constructs (3) at $X=0,1$ by the sums
in §3 of [the proof](proof.md). Multiply each row by a common
positive denominator and keep their product. Evaluate the integer
determinant by fraction-free elimination at $0,\ldots,n$.
Newton interpolation uses successive differences divided by
factorials as coefficients of the monic falling factorials.
Check the resulting degree and the extra evaluation at $-1$.
Remove the coefficient gcd and choose the sign giving positive
leading coefficient. Each record contains the primitive
coefficients in ascending order, the degree, maximum absolute
coefficient, coefficient length and the signed ratio
`P_over_Delta` as numerator and denominator. This retains
all odd content, including primes that occur only in numerators.

For each prime $\sqrt{2n+1}<p\le 2n/3$, `small_band` stores
$[p,2n+R-L^+,E,\nu_p(f_n)]$ using [the exact rank formulas](rank.md).
At every actual residue label we check the weights in
[(8)](local.md) for both polynomial evaluations and the counts
in [(16)](count.md). In particular the smaller control primes
also have invertible quotient denominators. The rows in
`upper_band` give $[p,\text{bound (4)},\nu_p(f_n)]$.
For example at $n=40$ the five primes in the smaller band give

| $p$ | $2n+R-L^+$ | $E$ | exact $\nu_p(f_n)$ |
|---:|---:|---:|---:|
| 11 | 96 | 0 | 96 |
| 13 | 95 | 1 | 94 |
| 17 | 93 | 2 | 91 |
| 19 | 90 | 1 | 89 |
| 23 | 91 | 1 | 90 |

The reported saving is $\sum E\log p/n^2$ in this band.
The excess is $\sum(2n+R-L^+-E-\nu_p(f_n))\log p/n^2$
in the same band. At $n=24,p=11$ it includes five additional
powers of $11$. Exact equality at every prime is not claimed.

## Intervals and constants

Each triple $[a,b,h]$ in `G` and `P_G` means
$[a/2^h,b/2^h]$. For
$$
 A_j=\int_0^1(1-x^2)^j\,dx,\qquad
 B_j=\int_0^1(-\log x)(1-x^2)^j\,dx
$$
the Euler expansion is
$G=\int_0^1(-\log x)/(1+x^2)\,dx=\sum_{j\ge0} B_j/2^{j+1}$.
The first equality follows by termwise integration of the
alternating geometric expansion with absolutely summable
integrals. The second uses a positive geometric series.
Integration by parts with $x^\alpha$ in the first integral
gives the ratio $(2j+2)/(2j+3+\alpha)$ from $j$ to $j+1$.
At zero and after negative differentiation at zero this gives
$A_0=B_0=1$ and, with $t=2j+3$,
$$
   A_{j+1}=\frac{t-1}{t}A_j,\qquad
   B_{j+1}=\frac{(t-1)(t B_j+A_j)}{t^2}.
$$
After $h$ terms the tail is at most $2^{-h}$ as $B_j\le1$.
All recurrence and Horner steps round outwards. Each certified
$P_n(G)$ interval excludes zero.

For a positive rational argument, first remove a power of two,
then round outwards on the grid $2^{-64}$ within $[1,2]$.
For $z=(u-1)/(u+1)$ and $1\le u\le2$ sum the terms $2z^j/j$
over odd $1\le j\le41$. The remaining series for $\log u$
lies between zero and $2z^{43}/(43(1-z^2))$. These bounds
check the printed rounding and the joint inequalities (22).
