# Primitive determinants and checks of the common line

**Finite certificate.** For $\kappa=11/13$ the [replay](finite.py)
computes three primitive polynomials and bounds their values at both
$G$ and $G-11\pi^2/208$. The first two shapes round the proportions,
with a nonzero filter in each. The last is the stated design at $N=1$.
The seven-decimal logs are diagnostics. The sign and size checks on
the intervals are rational. These examples have negative finite margins
and supply no asymptotic inequalities.

| $(n,b,q,g,h,r,k,\ell)$ | Degree | Raw decay | Primitive cost | Net |
|---|---:|---:|---:|---:|
| $(16,2,1,2,1,2,-1,2)$ | 14 | 2.0231490 | 2.0679582 | −0.0448092 |
| $(32,5,1,4,1,4,-2,4)$ | 28 | 2.0768647 | 2.1036561 | −0.0267914 |
| $(63,9,2,7,2,7,-4,8)$ | 56 | 2.1113967 | 2.1237477 | −0.0123510 |

Each raw determinant uses the undeleted reduced matrix of
[§6 of the rank proof](rank.md), in first-component then tail
row order, moment then contact column order. For that determinant
$D$ write $P=fD$ with primitive integer coefficients and positive
leading coefficient. The three diagnostics are
$-\log|D(G-11\pi^2/208)|$, $\log|f|$ and
$-\log|P(G-11\pi^2/208)|$, each divided by $n^2$.

Run these commands in this directory with Python 3.10+ and assertions.
The first verifies the [transcript](finite.txt). The second emits the
full records as one JSON object per line.

~~~sh
python -B finite.py | diff -u finite.txt -
python -B finite.py --details
~~~

In each record the coefficients are in ascending order, the height
is their maximum absolute value, and the length is their sum of
absolute values. The multiplier is its signed numerator and positive
denominator. The two pairs of interval numerators, at the shifted
target and at $G$ respectively, have denominator
$2^{6n^2+200}$. These larger integers are signed hexadecimal strings,
including the coefficients and multiplier entries. The transcript gives
$n,q,\kappa$, degree, the three diagnostics and the SHA-256 digest
of the corresponding JSON line before the newline.

## Rational construction and reconstruction

The arrays at $x=0$ and the moment slopes use [§1 of the rank
proof](rank.md). At each pole order $v$ start with $(1+z)^{-v}$
and compute the rows for $z^i(1+z)^{-v}$ successively from
$z=(1+z)-1$. Differences on the rows introduce the powers of $1-z$,
and differences on the columns give the filters in (R1).
Independently, for every first-component row and every column label
the replay recomputes both series in the contact and the parameter
coefficient in the moment. It uses the binomial expansion of
$(1-z)^{h_P+\ell}(1+z)^{-\ell}$ at zero and its reversed series
with leading sign $(-1)^{h_P+\ell}$ at infinity. It checks the
vanishing Taylor contribution in the first $r$ contact positions.

Eliminate the pivot rows by their unit entries. Multiply each resulting
row by its denominator lcm, obtaining an integer matrix $A+tB$ of
size $m=n+r$. The script takes no degree reduction for granted.
By determinant expansion a coefficient bound is
$$
             C=\prod_i\sum_j(|A_{ij}|+|B_{ij}|).
$$
The calculation modulo a sequence of distinct primes reconstructs
each integer coefficient when the accumulated modulus exceeds $2C$.
Here $p=1+d2^{252}$ with $d$ positive odd and $d<2^{252}$. The
test $3^{(p-1)/2}\equiv-1\bmod p$ proves primality. At every prime
factor the order of $3$ is divisible by $2^{252}$, so each such
factor exceeds $\sqrt p$.

Use only primes with $A$ invertible. Row elimination returns
$\det A$ and $A^{-1}B$. By matching row operations with inverse
column operations, put $A^{-1}B$ in upper Hessenberg form $H$.
If $P_j$ denotes the corresponding leading principal determinant of
$I+tH$ of size $j$, expansion along its last column gives
$$
 P_0=1,\qquad
 P_j=P_{j-1}+
 \sum_{i=1}^j(-1)^{j-i}t^{j-i+1}H_{ij}
            \left(\prod_{u=i}^{j-1}H_{u+1,u}\right)P_{i-1}.
$$
Hence $\det(A+tB)=(\det A)P_m$ modulo each prime. Independent
fraction-free elimination checks the reconstructed polynomial at $3$
and, for $n=16,32$, compares the full and reduced determinants in
absolute value at $3$. Remove the signed coefficient gcd after
reconstruction and account for the row denominators in $f$.

## Real intervals

Use the geometric expansion in $(1-x^2)/2$ to write
$$
 G=\int_0^1\frac{-\log x}{1+x^2}\,dx
    =\sum_{j\ge0}2^{-j-1}D_j,\qquad
 (C_j,D_j)=\int_0^1(1-x^2)^j(1,-\log x)\,dx .
$$
The first equality follows by integrating finite geometric sums in
$-x^2$, with remainder bounded by $1/(2k+1)^2$ after $k$ terms.
Here $C_0=D_0=1$, and integration by parts gives
$(2j+1)C_j=2j C_{j-1}$,
$(2j+1)D_j=2j D_{j-1}+C_j$ for $j\ge1$.
The error after $l$ terms is at most $2^{-l}$ since $D_j\le1$.
For $\pi$ use $16\arctan(1/5)-4\arctan(1/239)$, as follows by
the tangent addition formulas with
$4\arctan(1/5)-\arctan(1/239)$ in $(0,\pi/2)$.
Bound each arctangent tail by the first omitted term.
All endpoints use outward rounding on the binary grid, including
squaring and interval Horner evaluation.

## First two prime powers

For $N=1$ the [arithmetic proof](arithmetic.md) improves the first
corank estimate at $p=19,23,29,31$ via (A5). The replay computes
the count by enumerating all $p$ residues and all choices of local
system, then tests actual divisibility at $x=0$. It multiplies the
full moment columns by $p^2$ and works modulo $p^2$. After taking out
all unit pivots, every remaining entry is divisible by $p$.
Count those remaining dimensions, divide the block by $p$ and take
out unit pivots again. The two counts give the numbers of Smith
factors divisible by $p$ and $p^2$ respectively. The final lines of
the transcript list $p$, the stronger of the pair count and (A4),
the improvement using (A5), and both measured counts.

The [polynomial controls][control] and [moment arrays][array] at
commit `ef66fb329633ebda0e82a0d88c40652ea08838f9` supplied the
starting code for the enclosures, fraction-free check and monomial
arrays. No earlier finite record or asymptotic result is assumed.

[control]: https://github.com/alephnan/CatalanTranscendence/blob/ef66fb329633ebda0e82a0d88c40652ea08838f9/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/finite.py
[array]: https://github.com/alephnan/CatalanTranscendence/blob/ef66fb329633ebda0e82a0d88c40652ea08838f9/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/arithmetic_checks.py
