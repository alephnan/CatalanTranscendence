# Checks and precision

These are author self-checks. Use Python 3.10+ and its standard
library from this directory, keeping assertions enabled.

~~~sh
set -o pipefail
python3 -B rates.py | diff -u rates_output.txt -
python3 -B profile.py | diff -u profile_output.txt -
python3 -B caps.py | diff -u caps_output.txt -
python3 -B support.py | diff -u support_output.txt -
python3 -B replay.py | diff -u output.txt -
~~~

## 1. Proof certificates

* [Rates](rates.py) uses the rational series for
  $2\operatorname{atanh}((x-1)/(x+1))$ through power 119
  with a geometric tail bound for $1\le x\le4$. It checks
  $4\log(2+\sqrt3)<5.268$, $5\log2>\Lambda$, the choices of
  $\ell$ and all strict [rate inequalities](proof.md) for the
  counts, the large labels, the three-term relation argument
  and the benchmark. In [the output](rates_output.txt) the
  first rows give $B_\tau,L_\tau,A$, the net count coefficient
  after any feedback, and $H$, rounded for display.
* [The quotient determinants](profile.py) are checked modulo
  1000003 by the elimination in [§1](profile.md). The recorded
  [output](profile_output.txt) gives the number of determinants,
  smallest and largest residues and final residue. The
  denominator cutoff and exclusion of $F_1$ are explicit.
* [Full caps](caps.py) and [support caps](support.py) check the
  log energies using integer interval arithmetic in
  [the real comparison](real.md#4-finite-certificate-for-the-three-smaller-caps)
  and [its extension](support.md#3-certificate-for-s5).
  The meshes are nested with 16, 32 and 64 subdivisions of
  each charge cell. Only the last mesh is required for each
  claim. All decisions precede display rounding. Negative
  printed terms use floor rounding. See [full](caps_output.txt)
  and [support](support_output.txt) outputs.

## 2. Finite volume controls

[Replay](replay.py) builds both rational blocks by (L1)
at $n=16,20,24,28$ and clears the common odd least denominator
$E$. For each $m$ it computes the gcd of all maximal minors
of $ER_m$ by an exact column lattice index. The columns include
a square submatrix with absolute determinant $D$ equal to
the product of the retained diagonal entries of $EH_1$ times
the cross determinant of $EH_0$ on the deleted rows and
first $n-m$ columns. The latter is positive by the rank
proof, with the empty determinant one. Hence the lattice
contains $D\mathbb Z^n$ by the adjugate formula. In the
first remaining coordinate start a pivot column $D e_i$.
Given pivot entry $a$ and another nonzero entry $b$, use
Bézout coefficients $x,y$ for $ax+by=d=\gcd(a,b)$ and the
second row $(-b/d,a/d)$ in a unimodular combination of
the two columns. This leaves pivot $d$ and a zero. Reducing
later coordinates modulo $D$ is exact as all unused $D e_j$
are available. Project the first-coordinate kernel onto
the remaining coordinates and iterate. The product of pivot
entries is the desired index by successive projection.

An independent modular check compares this index at
$p=3,5,7,11$ to the minimum minor valuation. At each step
pivot on a least valuation $v$ in the remaining rectangle
modulo $p^b$, with $b$ larger than the expected total.
Multipliers are known modulo $p^{b-v}$, sufficient on entries
divisible by $p^v$. Sum pivot valuations, requiring all $n$
pivots to be visible. The odd log charge in the output is
$n\log E$ minus the log of the odd part of the exact gcd,
divided by $n^2$. This includes numerator primes above $2n$.
The separate `projected_savings` control compares the exact
indices before and after deletion. It checks the coordinate
and output losses of (S2) for each odd prime $p\le2n$ with
$p^2>2n$ and $3p\ne2n+1$, testing that the required quotient
determinants are units before invoking the small-band bound.
It skips any nonunit cases. This check uses actual coefficients
of the finite rectangular matrices.

At two let $b=20n+120$ and compute $2\eta$ modulo $2^b$
using the ratio $(2j+1)(2j+2)/(2j+3)^2$ of consecutive
terms. Stop at the first zero since $w_j$ increases.
Apply the modular procedure to
$2ER_m(\eta,2^{\lfloor\ell n\rfloor})$ and subtract
$n+(n-m)\lfloor\ell n\rfloor$ from the sum. Check the exact
integer version of the minimum in (S1).
The [output](output.txt) reports this valuation as
`dyadic_min`, with `ell_label` the specified $\ell$.
The other columns give $n,m,r$, bit length of the odd gcd,
the odd log charge, the integer cap $q$ below, the real
rate, and the net column rate including $k=\lceil\sqrt n\rceil$
and excluding the commutator and the final size selection.

For the real matrix use second block $2^{-q}H_1$, where $q$
is the integer part of the target cap times $n/\log2$ (the
recorded choices specify the exact check). Compute an enclosure
$[x2^{-b},y2^{-b}]$ of $G$ for $b=q+96$.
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
$b=q+96$, sums $b$ terms, and adds $2^{-b}$ to the upper
endpoint for the omitted tail.

Compute the squared exterior norm at $x2^{-b}$ by the
determinant of the row Gram matrix using integer fraction-free
elimination after multiplying the rectangular matrix by $E2^b$.
Correct for the common scalar. Changing the evaluation to $G$
is a right block shear with off-diagonal norm at most
$2^{q-b}(y-x)$. This and the inverse shear change the log
exterior norm by at most $n2^{q-b}(y-x)<2^{-76}$, by the
operator norm bound on exterior powers. Include the scalar
$2^{(n-m)q}$ of (S3) and take the negative log per $n^2$.
Floating-point logarithms suffice for the displayed finite
rates. Some of the small net rates are negative because
these are finite controls of an asymptotic criterion.
None of those signs is used as a proof.
