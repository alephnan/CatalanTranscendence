# Verification of the examples

All computations use the Python standard library. Run from the
package directory on Python 3.10 or newer. The author checks used
Python 3.14.7. The finite ranges here test the arguments, with
no finite search over possible minimal polynomials.

~~~sh
set -o pipefail
python3 -B replay.py --check | diff -u output.txt -
python3 -B matrix_check.py | diff -u matrix_output.txt -
~~~

## 1. The determinant and its roots

[replay.py](replay.py) generates the two rational entries of each
affine function in (2) directly from the recurrence and its
derivative. It takes the least common denominator $D$ of all
these entries, evaluates $D^n\Delta_n$ by integer fraction-free
elimination at $0,\ldots,n$, and interpolates in falling factorials.
It checks the value at $-1$, and checks the leading coefficient
both by a separate coefficient-matrix determinant and by
[the product formula](leading.md). Dividing by the gcd of all
coefficients yields the primitive positive-leading polynomial,
with the rational scale $d_n=D^n/\gcd$.

The small grids have $B=0,2,4,6,8$ and $0\le C\le5$ with
$n\ge1$, including all partitions. There are 593 such grids.
For each, and for the five signed witnesses, the checks include
the complete valuation lists (5) and (6), strict interlacing
with the shortened list when $C>0$, and the leading and scaling
valuations (12).

For the direct translation compute $2\eta$ modulo a power of
two. Its summands have strictly increasing valuations $w_j$,
so iteration of the summand ratio
$(2j+1)(2j+2)/(2j+3)^2$ stops at the first zero residue.
Translate the integer polynomial to
$2^nD^n\Delta_n(\eta+Y/2)$. The predicted valuations are
$n-r+n\nu(D)+v_r$. The modulus retains at least 20 further
bits in every coefficient. For each predicted slope we check
that exactly the adjacent two coefficients give the minimum,
then lift the scaled root digit by digit to 20 bits. The
two boundary formulas (11) are also evaluated at $0\le j<20$.

For the five signed examples, the script independently computes
the dyadic valuation of the discriminant via the Sylvester
matrix of the primitive polynomial and its derivative.
At each step it pivots on a nonzero residue of least valuation
$v$ in the whole trailing square. With $b$ bits of precision
the elimination multiplier is known modulo $2^{b-v}$. It
multiplies entries divisible by $2^v$, so the new entries
remain known modulo $2^b$. If the entire trailing matrix is
zero at the current precision, the script restarts with
double the precision. On success the pivot valuations sum to
the valuation of the determinant. Subtract the valuation of the
leading coefficient. The full integer Sylvester determinant
is also checked through $n=12$.

## 2. Real enclosures and costs

[witnesses.json](witnesses.json) records the signed grids
$n=4,8,12,16,24$. In each record `coefficients` are primitive
integers in ascending powers, with positive last entry and
degree `n`. They, `height`, `length` and the numerator and
denominator of `d` use hexadecimal integer strings. The
`interval` list $[l,h,e]$ means
$P_n(G)\in[l\,2^e,h\,2^e]$. The endpoint integers have like
signs. The remaining fields give the raw valuations (5), the
slopes (6), and the dyadic valuations of the primitive
discriminant and of $P_n(\eta)$. The flag `--check` compares
the recomputed file byte for byte.

For the enclosure use the Euler expansion
$$
 G=\sum_{j\ge0}g_j,\qquad
 z_j=\frac{1}{2^{j+1}(2j+1)c_j},\qquad
 g_j=z_j\sum_{l=0}^j\frac1{2l+1}.
$$
Indeed expand
$1/(1+x^2)=\sum_{j\ge0}(1-x^2)^j/2^{j+1}$ under the
integral of $-\log x$ on $[0,1]$. The $j$th integral
before division by $2^{j+1}$ is the negative derivative at
$t=1$ of
$$
 \int_0^1 x^{t-1}(1-x^2)^j\,dx
       =\frac{2^j j!}{\prod_{l=0}^j(t+2l)}
$$
by integration by parts. This gives the displayed formula.
The summands are at most $2^{-j-1}$ by the same integral.
Starting with $z_0=g_0=1/2$ iterate
$$
 z_{j+1}=\frac{(j+1)z_j}{2j+3},\qquad
 g_{j+1}=\frac{(j+1)g_j+z_{j+1}}{2j+3}.
$$
The script uses outward integer rounding at scale $2^b$,
$b=8n^2+512$, sums $b$ terms and adds $2^{-b}$ to the
upper endpoint for the omitted tail. Horner evaluation uses
all four endpoint products and outward rounding. Coarsening
the final interval also rounds outwards.

The [output](output.txt) uses ordinary floating-point logarithms
for display only. The last six columns divide by $n^2$.
In order they show $\nu(d_n)$, the odd part of $\log d_n$,
the log of the coefficient length, the log of the absolute
upper bound on $P_n(G)$, the sum of the previous two columns
and the same sum plus $n^{-2}\log\lvert P_n(\eta)\rvert_2$.
The asymptotic inequalities use the exact arguments.

## 3. Polynomial weights

[matrix_check.py](matrix_check.py) uses both row and column
coordinates. It checks 49 grids, namely the preceding small
$(B,C)$ choices with adjacent halves, a second split by parity
for $B\ge4$, and signed $n=12,16$. At each label $j$ the
cardinal coordinate of $Z_i$ is
$Z_i(-j)/\prod_{l\ne j}(l-j)$ over the same list.
Applying the two basis matrices to the original recurrence
pencil verifies (27). The approximation of $\eta$ uses
$64n+64$ bits for $2\eta$. The error in each entry of $A$
has valuation at least $64n+63+b_i$ by the independently
checked $B$ bound, which exceeds every finite threshold in
(27) and the row scaling of (29). For every $\lambda_r$
the reduction of the scaled matrix in §3 of
[operators.md](operators.md) is checked directly with
$\tau=2^{\lambda_r}$, sufficient since the odd part does
not affect this reduction. The action of $D$ in the
$\Phi_i$ basis is computed by rational elimination.
It has the stated reduction, including the exceptional
last columns on 30 of the 98 sides.

At signed $n=16$ the script reduces the two graph matrices
modulo $65537$, with denominators and the inverse checked by
modular arithmetic. It checks the rank-three commutator bound
and both orders and transposes of (25) with $d=h=1$. It
also checks (30) and its transpose at $d=1$. In each case
the samples use all nonzero tuples in $\{-1,0,1\}^m$ up to
sign, for $m=4$ and $6$ respectively. The [recorded ranks](matrix_output.txt)
are lower bounds for the rational ranks. For the orbit tests
input vector $j$ has component $i$ equal to the least residue
of $(i+2)^{j+3}$ modulo 101 reduced further modulo $m+1$,
with indices starting at zero. We check all 12 images of
three inputs when $m=4$ and all six images of one input
when $m=6$.
