# Checks for the product construction

These are author self-checks on Python 3.14.7. Use Python
3.10 or newer and the standard library in this directory.

~~~sh
set -o pipefail
python3 -B rates.py | diff -u rates_output.txt -
python3 -B replay.py | diff -u output.txt -
python3 -B matrix_check.py | diff -u matrix_output.txt -
~~~

## 1. Decisions at the rate threshold

[rates.py](rates.py) uses rational lower and upper bounds on
$\log x$ for $1\le x\le4$. They follow from the series for
$2\operatorname{atanh}((x-1)/(x+1))$ through the term with
exponent 119 and a geometric bound on the tail. The first tests
include $4\log(2+\sqrt3)<5.268$ in [the real comparison](real.md)
and $5\log2>\Lambda$ in [the dyadic argument](local.md).

The [recorded output](rates_output.txt) shows lower bounds on
$A,B,J,K$ and the upper bound on $S$ from (1)–(2) for each
design, rounded for display. At $n=10^{12},10^{14},10^{16}$
it shows $d$, the margins after replacing the limiting counts
and zero asymptotic rank losses by the actual finite counts and
bounds, then the unused log norm allowance per $n$ after
$16n(2d+1)^2n^{2d}$. These are controls of the leading
comparison. Terms from the volume estimates and counting with
unspecified $o(n^2)$ remain asymptotic. The last lines check
[the auxiliary choices](relations.md) by displaying the
surpluses of $A,B$ over $a,b$, the two slacks in (T2)
and an upper bound on $H/\beta$. The comparisons for the
relaxed row bound in §3 there and both ratio thresholds
from §5 of the main proof are also checked.
Floating-point logarithms are used for the illustrative
finite norm costs only.

## 2. Maximal minors

[replay.py](replay.py) works at $n=8,16,24,32$. It builds both
rational matrices by (L1) and clears the least common
denominator $E$, which is odd. It checks
$2^{2n}\operatorname{lcm}(1,\ldots,2n)^2 M$ is integral.

For each odd prime through $2n$ compute the minimum valuation
of all maximal minors of $ER$ jointly by elimination on the
rectangular matrix modulo $p^{32}$. Subtract $n\nu_p(E)$ and
compare with the bounds in (L3)'s proof for $p^2>2n$.
At each step pivot on a nonzero residue of least valuation $v$
in the entire trailing rectangle. Elimination multipliers
are determined modulo $p^{32-v}$, sufficient since they multiply
entries divisible by $p^v$. After clearing the pivot column the
rest of the pivot row could be cleared by integral column
operations without changing the trailing rectangle. Thus the
sum of the pivot valuations gives the desired minimum. The
check fails if the trailing rectangle vanishes at working
precision before all pivots have been found.

At two let $b=20n+120$ and compute $2\eta$ modulo $2^b$
using the ratio $(2j+1)(2j+2)/(2j+3)^2$ of consecutive summands,
stopping at the first zero residue since the valuations $w_j$
increase. Run the same elimination on
$$
           E[2H_0+(2\eta)H_1\quad 2^{1+t+r}H_1] \pmod {2^b}
$$
and subtract $n(1+t)$. Compare with (L6) for $(r,t)=(10n,0)$
and $(0,k')$ in both designs.

For the real matrix use second block $2^{-q}H_1$, where $q$
is the integer part of the target cap times $n/\log2$ (the
recorded choices specify the exact check). Compute an enclosure
$[x2^{-b},y2^{-b}]$ of $G$ for $b=q+64$.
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
$b=q+64$, sums $b$ terms, and adds $2^{-b}$ to the upper
endpoint for the omitted tail.

Compute the squared exterior norm at $x2^{-b}$ by the
determinant of the row Gram matrix using integer fraction-free
elimination after multiplying the rectangular matrix by $E2^b$.
Correct for the common scalar. Changing the evaluation to $G$
is a right block shear with off-diagonal norm at most
$2^{q-b}(y-x)$. This and the inverse shear change the log
exterior norm by at most $n2^{q-b}(y-x)<2^{-44}$ by the
checked inequality. The displayed logs use floating-point
arithmetic for orientation.

In the [volume output](output.txt), lines beginning with a
number show the odd log charge per $n^2$, the column
minimum valuation at two, the real $q$ for $\rho'=C$ and
the negative log of the corresponding real exterior norm per
$n^2$. Design lines give $n$, the row minimum at two, $q$
for $\rho$, the corresponding real rate and the two net
negative log volume bounds per $n^2$. These use the measured
minima and the exact common odd charge, including the $nk$
column charge in (7) and the possible $n$ extra row powers
of two. They precede any trace and boundary equations.
The real weights used here differ from the exponentials in
the theorem by a bounded factor and the comparison at
the modified caps only concerns the leading rates.

## 3. Shifts and trace products

[matrix_check.py](matrix_check.py) checks (B2) at all
$n=1,\ldots,12$. It applies the rational cardinal basis
matrices for the $Z_i$ to the recurrence entries, approximating
$2\eta$ to $64n+64$ bits. The induced entry errors have
valuation at least $64n+63+b_i$ with $b_i$ as in (B2), by
the checked bound on $B$. This exceeds every required finite
threshold, including after row scaling at each $\lambda_r$.
At odd argument one it checks the two triangular reductions
and the vanishing of the special diagonal entry.
Rational elimination in the monic basis checks (B3) on all
adjacent differences and (B4) for all admissible $s,e$.
The power identity for $K$ is tested for $1\le t\le\min(5,n)$.

At three sizes $m=24,48,96$, respectively $w=2,4,6$ and
$e=1,2,3$, the script tests (R3) directly. The highest formal
unit offset $s_*$ runs through $-w,0,e$. Use
$q_{s_*}(i)=\prod_{y<w}(i-y)$ and
$q_s(i)=2(1+i^2+(s+w)^3)$ at the other offsets. Every
evaluated entry is even. Pivoting on the transposed interior
block at precision $2m$ nevertheless detects at least the
count predicted by (R3).

The remaining [matrix checks](matrix_output.txt) use only the
field of $65537$ elements. Take $n=48,56,64$, $d=1$, $r=7$.
Compute $M$ from (L1), check (C1), and intersect the kernels
of the commutators on columns through weight two. Pick a
vector using coefficients $(i+3)^{i+10}$ in the computed basis
indexed from zero. Test all 27 full opposite-space functions
for joint independence. On the other side take the same type
of combination in the kernel after imposing the transposed
commutators through weight one and all nine traces. Test its
12 functions on the full column space. Check (8)'s product
identity at four field values, all shifted graph memberships
in the two lists and rank two of the array of evaluated $p,q$.
These finite-field examples neither lift the constrained pairs
nor establish any real or dyadic size control for them.
