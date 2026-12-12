# Can translated branches avoid the cost of the conjugates?

## 1. Rate check and decision

A proposed algebraicity contradiction for $G=L(2,\chi_{-4})$ can
interpolate several translates of a primitive at zero and one.
If $G$ were algebraic of arbitrary fixed degree, these translates
could be chosen so **almost all branches match at every embedding**.
This removes one reason that interpolation can be expensive. We
test the resulting inequality even when every match is granted.

The determinant test with individual primitive Taylor rows needs
the gain $\mathcal G_N$ from the analytic disks to exceed the
finite-place cost $\mathcal C_N$ by enough to pay for the column
norms. In §2 we specify the two sums and in §3 derive this test.
We grant zero column cost, allow different pairings at different
embeddings and remove all content separately on each row.

**Theorem (obstructed).** Use the germs and rectangular polynomial
space of §2. Take any fixed number field, any fixed finite lists
of algebraic translates and any fixed $m\ge1$. Allow the lengths
$k_j$ of their initial Taylor segments to vary with $N$, subject
only to $\sum_j k_j=(m+1)N$. All logarithms are natural. Uniformly
in the allocations and the permitted charts and pairings,
$$
       2(\mathcal C_N-\mathcal G_N)\ \ge\
              \delta\sum_j k_j^2/e_{c(j)}-o(N^2).                    \tag{1}
$$
Here $c(j)$ is the mark 0 or 1 of the segment, and $e_c$ is the
local degree of the fixed substitution at that mark.

* For the nonzero unit corrections of [the pole construction](poles.md)
  and **every** rational function over the number field fixing 0 and
  1, take $\delta=1/8$. In particular this applies to every delay
  in [the earlier trace construction, §§3–4][trace].
* For the uncorrected primitive and all such rational substitutions
  take $\delta=1/100$. For the original coordinate with $H\ge0$ the stronger
  $\delta=2/25$ holds with $e_0=e_1=1$. This includes
  $2T(x)-T(x^2)$ with $T(x)=\int_0^x \arctan z\,dz/z$.
  In both parts the companion parameter $H$ can be any nonnegative
  rational number. Both substitution results also cover
  $-1<H<0$ by replacing $H$ with $-H/(1+H)$ and $\varphi$ with
  $h\circ\varphi$. Indeed the new companion map is the inverse
  of $h$, merely exchanging the first two summands of (P1), and
  $h$ has local degree one at each mark.

The right hand side has positive leading coefficient by
Cauchy–Schwarz for every fixed list and substitution. The conclusion
concerns this method of bounding determinants. The determinant
itself can have cancellation across rows, including arithmetic
divisibility invisible in their individual primitive parts. No
assertion about the algebraic degree of $G$ follows. Rung **none**.

**Three controls.** For a unit correction and the identity map,
give one pair $k_0=k_1=N$. Even using the relaxed bounds
$D_0-\log R_0>1.70$, $D_1-\log R_1>.16$,
$g<.20$ from [the cover](covering.md), the leading excess of
twice the cost over twice the gain is at least $1.46N^2$.
For the uncorrected $2T(x)-T(x^2)$ at $m=1$ with the same
allocation, the relaxed upper gain $2\mathcal G_N/N^2$ is $3.65$
at leading order, from [the direct calculation, §3](direct.md).
The leading lower cost $2\mathcal C_N/N^2$ is
$2+3/2+(\log2)/2>3.84$.

| $N$ | Unit leading excess, unscaled | Uncorrected primitive row cost $2\mathcal C_N/N^2$ | Uncorrected relaxed gain |
| ---: | ---: | ---: | ---: |
| 384 | 215285.76 | 3.7013963 | 3.65 |
| 768 | 861143.04 | 3.7695059 | 3.65 |
| 1536 | 3444572.16 | 3.8018744 | 3.65 |

The first column of results uses only the leading comparison and
has no effective error claim. The uncorrected costs use the actual
rational rows and rounded logarithms. At $N=24,48,96$ these costs
are still below $3.65$. See [replay](replay.py) and
[output](output.txt), including the asymmetric $m=2$ checks.
Stop for this test. The first useful change would be a bound
on joint exterior content that saves at least the deficit in (1),
or a way to use additional centers on one analytic branch.

## 2. The translates and the precise comparison

Take $F$ from [(P1)](poles.md) and use the two germs
$$
               f_0=F(\varphi(t)),\qquad
               f_1=F(\varphi(t))-G
$$
at $t=0,1$ respectively. Here $\varphi$ is a nonconstant rational
function over a number field $K$ with $\varphi(c)=c$ at both
marks. Use the branch of $F$ along $[0,1]$ to define its local
values before substitution. The positive-order coefficients are
algebraic by [(P2)](poles.md), with both constant coefficients zero.
For each segment $j$ choose $\beta_j\in K$. Its row of index
$l$ is the functional
$$
        R_{j,l}(P)=[(t-c)^l]\,P(t,\beta_j+f_c(t)),\qquad
        0\le l<k_j,\quad c=c(j),
$$
on the full list $t^i Y^b$ for $0\le i<N,\ 0\le b\le m$.
Here the coefficient is in the expansion at $c$. This is a square
matrix with entries in $K$ whether or not $G$ is algebraic.
Zero lengths are allowed. Equivalently one can use the basis
$(t-c)^iY^b$ in computing any individual finite-place norm,
since this changes columns by an integral unimodular matrix.

**Why a grid?** Suppose $G$ is algebraic, take $K$ to be its
normal closure and use the identity substitution. The additive
group generated by the conjugates of $G$ is finitely generated
and torsion free, hence has an integer basis. Use the box of all
integer combinations in that basis with coefficients in $[-L,L]$
for the translates at **each** center. At a complex embedding
$\sigma$, a sufficient matching condition is
$\sigma(\beta_1-\beta_0)=G$. Translation by the fixed group
element $\sigma^{-1}(G)$ takes a proportion $1-O(1/L)$ of the box
back into the box. This holds simultaneously for the finitely many
embeddings, with different matchings. Thus the comparison in §1
tests an available mechanism for avoiding the contribution of the
other conjugates. The box is fixed before $N$ tends to infinity.
If an allocation gives a singular matrix there is no contradiction
by the nonzero determinant test in any case.

**Finite cost.** Use the normalized weights $n_v$ in
[(P3)–(P4)](poles.md), and define
$$
             \mathcal C_N=\sum_{v\nmid\infty}n_v
                     \sum_{j,l}\log\|R_{j,l}\|_{v,\max}.
$$
For a rational row this is the log of its least positive common
denominator divided by the gcd of the resulting integers, with the
log taken **after** division. Over $K$ the local formula removes
the analogous fractional ideal content without needing a global
generator. The pole bounds show that all rows are nonzero when
$N$ is sufficiently large.

**Analytic gain.** At each infinite place use a representative
embedding of $K$ into $\mathbb C$. Group segments singly or in
pairs, each pair with one segment per center. In each group take
a simply connected proper planar domain $\Omega$ containing its
mark or marks and carrying one holomorphic function giving the
embedded translated germ or germs. Use the conformal radius $r_c$
at each mark. On a pair let $g_\Omega$ be minus the logarithm of
the pseudohyperbolic distance of the marks, namely
$-\log |(z_1-z_0)/(1-\overline{z_0}z_1)|$ in disk coordinates.
With the missing length zero in a singleton, take
$$
 \mathcal G_N=\sum_{v\mid\infty}n_v\sum_{\rm groups}
 \left(\sum_{c=0,1}\frac{k_c(k_c-1)}2\log r_c
                         + k_0 k_1 g_\Omega\right).                 \tag{2}
$$
Only radii at included marks are used. Each pairing and domain
may depend on the embedding and on $N$. Two different local
branches at the same mark are never put on one chart there.

## 3. Why this is the comparison for the determinant

At a finite place the log determinant is bounded above by the
sum of the log row norms. At an infinite place work first in one
group and let $z$ be a disk coordinate on its domain. The following
argument with bounded holomorphic functions applies on compactly
contained smaller disks, and gives the ideal gains in (2) by a
limit. The smaller disks can be taken to contain both marks.
Use any ordering of Taylor rows in the group respecting increasing
order at each mark.

For clarity, consider the Hilbert space of analytic power series
on the unit disk with square summable coefficients. Its norm is
the limiting root mean square on concentric circles by integrating
the monomials. At $z$ the evaluation norm is at most
$(1-|z|^2)^{-1/2}$ by Cauchy–Schwarz. Division by a disk factor
$(u-z)/(1-\bar z u)$ at a zero preserves the norm, since the
modulus of the divisor tends uniformly to one on those circles.

Subtract from each Taylor functional its orthogonal projection
onto the span of earlier functionals in the same group. These
functionals are continuous, for example by Cauchy's formula.
The norm of the residual equals the norm of the original functional
on the joint kernel of its predecessors, by orthogonal decomposition.
Take the row at mark $c$ of order $l$. Functions in that kernel
have at least $l$ zeroes there and $l'$ zeroes at the opposite mark,
counting multiplicity. Divide out the disk factors. The first $l$
give a multiplier of modulus $r_c^{-l}$ on the Taylor coefficient
in the $t$ variable. Indeed the derivative of the centered disk
factor with respect to $t$ has that modulus for $l=1$. The opposite
factors give $e^{-l'g_\Omega}$. Thus the residual norm is at most
$$
                 (1-|z_c|^2)^{-1/2}\,r_c^{-l} e^{-l'g_\Omega}.
$$
Apply these determinant-preserving row operations to the columns
evaluated as analytic functions on the disk. Multiplying the row
bounds, each cross pair is counted once. Hadamard's inequality
gives minus (2) in the log bound, plus the evaluation constants
and the growth of the columns. In this test one bounds the latter
row by row with the square sum of column norms. These factors
are at least one since the constant column occurs. Passing to the
ideal radii and separation and granting zero growth can therefore
only help this test. Equivalently the smaller disks approach (2)
while every one of their comparisons is already covered by (1).

If the determinant is nonzero, its weighted sum of log absolute
values is zero by the product formula. To contradict this with
the stated estimates requires $\mathcal G_N>\mathcal C_N$,
even before paying the extra factors. This explains both the sign
of the test and its limitation to rowwise estimates.

## 4. Proof of (1)

For $\mu\ne0$, [the finite-place argument](poles.md) and
[the substitution proof](pullback.md) give the lower bound
$(k_0^2/e_0+k_1^2/e_1)/8$ for twice the difference at leading order
of a pair, by [the covering calculation](covering.md). For $\mu=0$,
[the prime and disk calculation](direct.md)
gives $(k_0^2/e_0+k_1^2/e_1)/100$ using
[the second covering estimate](bare.md), and
$(2/25)(k_0^2+k_1^2)$ for $\varphi(t)=t$, $H\ge0$. The finite estimates
are additive in the segments. Thus we may form different pairs
at each embedding, using the same separate bounds for every
finite contribution as specified in the substitution proof.
The use of $k_c^2$ in the leading comparisons in place of
$k_c(k_c-1)$ changes the upper bound for the gain by $O(N)$.
Indeed one first substitutes the fixed upper bounds for the log
radii into (2) with their nonnegative multipliers. This avoids
any requirement of a uniform lower bound on chart sizes.
Summing now proves (1).

[trace]: https://github.com/alephnan/CatalanTranscendence/blob/77b17daef3df97bae7b5f4b42705fc0f2fde7b29/approaches/periods/work/PER-proposal-alephnan-20261211-trace-series/proof.md
