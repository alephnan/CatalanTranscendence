# What the short-pair estimates leave open

## 1. Rate check and theorem

The [companion, shift, dual and orbit proposals](scope.md) seek to
exclude a quadratic equation for Catalan's constant
$G=L(2,\chi_{-4})$. An intermediate test needs positive log decay
of two weighted lattice volumes. Later tests need a nonzero product
after setting a rational trace expression to zero. We ask whether
the listed bounds, even with the pure moment equations intact,
can force that nonvanishing.

**Rate test.** In the [model calculation](model.md), on $n=58N$
coordinates with $m=53N$ upper and $g=5N$ lower rows, we obtain
the following rates per $N^2$ for every fixed real quadratic
irrational $\alpha$,
$$
 D=53(284\log2-58)+179\log2>7483,\qquad
 \Lambda=53\cdot181\log2+710<7360,\qquad
 \eta=123<D-\Lambda .
$$
Here $D$ bounds decay of the physical determinant, $\Lambda$
bounds the log cost of integral primitive scaling, and the charge
for $j$ independently prescribed slope columns is at most
$(206\log2)Nj$. This suffices for both slope weights
$\rho=295.062$ and $\rho=418$ below. The [three numerical controls](model.md#1-rate-check)
at $N=1181,1187,1531$ give respective decay margins
$123.485,124.112,127.393$, using a common multiplier before
content removal. We can afford *three* equations on each of
$\lfloor N/64\rfloor$ pairs or each operator through weight
$2\lfloor\sqrt{N/50}\rfloor$, since
$$
 \frac{\eta-58/15-6\cdot418/50}{418-1/15}>\frac{3}{50}.
$$
Both displayed short-family tests will therefore have substantial
strict margins. The separate nonzero-product requirement will
fail identically at the actual trace.

Use rational matrices $B,A$ defined in [(4) of the model](model.md)
and the saturated integral lattices
$$
 \mathcal K=\ker_{\mathbb Z}[B\ A],\qquad
 \mathcal L=\operatorname{rowspan}_{\mathbb Q}[B\ A]\cap
                          \mathbb Z^{2n}.
$$
Write their column arrays as $w=(u,v)$ and $z=(b',a')$. Call the
respective pairs short at weight $\rho$ if
$$
 \begin{aligned}
  \|u\|&\le e^{(\rho-1/16)N},&\|v-\alpha u\|&\le e^{-N/16},\\
  \|a'\|&\le e^{(\rho-1/16)N},&\|b'+\alpha a'\|&\le e^{-N/16}.
 \end{aligned}                                                     \tag{16}
$$
All norms are Euclidean. Use a dot for the bilinear coordinate
pairing. Define
$$
  S_r=2a'\cdot v-r a'\cdot u,\qquad
  T_\sigma=b'\cdot v+\sigma a'\cdot u .
$$

**Theorem (proved here, scoped obstruction).** For any such
$\alpha$ there are pencils for all sufficiently large $N$ with
the following simultaneous properties. A selected prime means
an index $N=p$ on the set of [model §3](model.md#3-prime-reduction-and-spectrum),
of natural density at least $1/53$ among primes.

1. They satisfy the mixed minor, primitive and weighted volume
   bounds above, also the versions for $o(N)$ deletions or
   constraints specified in [model §§1, 4](model.md).
   The last $5N$ rows are the actual pure $D_*$ rows in the
   split construction. Every nonzero $u$ from a real kernel
   vector has at least $5N$ sign changes on $(0,1)$. The slope
   is dyadic with rank $53N$. Every $B+\xi A$, $\xi\in\mathbb C$,
   has [corank at most two](corank.md).
2. For all sufficiently large prime indices $N=p$, the matrix
   $p^2B$ is invertible over $\mathbb Z_p$,
   $A$ is integral there, and for each fixed $r,\sigma\in\mathbb Q$
   the rational map $w\mapsto Bv+A(rv-\sigma u)$ is invertible
   onto $\mathbb Q^n$. At selected primes $R=-(p^2B)^{-1}A$
   reduces to a diagonalizable matrix of rank $53p$ with all
   nonzero eigenvalues of degree 53. We have the
   [boundary, graph-power rank and shift estimates](rank.md),
   including codimension $\le5j$ through weight $j<5N$ and
   nullity $\le1890j$ in (11), for both orientations over the
   fields specified there.
3. At weight $295.062$ all three [shifted systems in §3](#3-the-shifted-systems)
   have the stated short solutions and rank bounds, including
   560 jointly independent shift lists on selected primes.
   The pure and filtered second-row tests there can hold on
   the same families for every fixed choice of $r,\sigma$.
4. At weight 418 there are [short rectangles and short
   differential orbits](#4-rectangles-and-differential-orbits)
   at the indicated sizes, with the individual tests linearly
   independent on the entire opposite space. All three pairings
   $a'\cdot u,a'\cdot v,b'\cdot v$ can vanish across the chosen
   rectangle or across the chosen orbits.
5. For the actual trace $r$ and norm $\sigma$ of $\alpha$,
   **every** short pair from either family paired with **any**
   short pair on the opposite side satisfies
   $S_r=0\Longrightarrow T_\sigma=0$. This applies to all
   short pairs in the lattices, even outside the constructed
   lists. In particular $S_r=0$ never yields a nonzero
   product $(b'+\alpha a')\cdot(v-\alpha u)$ for large $N$.

Items 1–2 are proved in the linked notes. For item 5 use
$b'\cdot u=-a'\cdot v$ and expand to obtain
$$
   (b'+\alpha a')\cdot(v-\alpha u)
    =b'\cdot v+\alpha S_r-(\alpha^2-r\alpha)a'\cdot u
    =T_\sigma+\alpha S_r .
$$
When $S_r=0$ the result is rational of denominator dividing the
fixed denominator of $\sigma$. By (16) its modulus is at most
$e^{-N/8}$, hence eventually zero. The same reasoning applies
to an integral pairing matrix $J$ inserted in the dot products
if one uses the full linear coefficient
$a'\cdot Jv-b'\cdot Ju-r a'\cdot Ju$ and $\|J\|e^{-N/8}=o(1)$.
For the ordinary dot product when the two arrays are in the
lattices the stated $S_r$ is exactly this coefficient.

## 2. Counting and selecting pairs

The weighted transformations in model §4 act by scaling $u$
or $a'$ by $e^{-\rho N}$ and keeping the respective error
coordinate of (16). Their lattice covolumes are at most
$e^{-\eta N^2}$ eventually. For $0<\delta_0<\eta/58$ each
lattice therefore contains at least
$$
                 \exp((\eta-58\delta_0+o(1))N^2)                   \tag{17}
$$
distinct points of transformed length $\le e^{-\delta_0N}$.
Indeed the mean count in a translate of the ball of half this
radius, averaged over a fundamental cell, is its volume divided
by the covolume. The log volume is $-58\delta_0 N^2+o(N^2)$ by
inscribed and circumscribed cubes. Take differences from one
member of a translate attaining at least the mean.

One may impose further linear equations by retaining a largest
fiber of the list of values and subtracting one of its members.
This costs the log of the number of possible values and at most
a factor two in the transformed norms. A fixed number of stages
therefore costs only a constant in those norms. If the remaining
count is at least $\exp((\tau+o(1))N^2)$, then the projected
points on $u$ or $a'$ span a space of dimension at least
$$
                  \left(\frac{\tau}{\rho-\delta_0}-o(1)\right)N .  \tag{18}
$$
Indeed two equal projections would give integral other coordinates
at distance less than one, so the points coincide. If the span
has dimension $t$, select $t$ coordinate positions giving an
injective map on the span. Each has at most $O(e^{(\rho-\delta_0)N})$
integer values. Lifting a basis of projections by the corresponding
pairs gives a rational space with injective projection. In particular
for any $0<\delta_0<32.627/58$ the first counting step at weight
$295.062$ already supplies the unshifted rank in the companion
comparison. For all selections that follow take $\delta_0=1/15$.
The gap $\delta_0-1/16$ absorbs factors $e^{o(N)}$ in (16).

**Selection fact.** Let $M_1,\ldots,M_k$ be rational linear maps
on a rational space with given basis, into another rational
space. If every nontrivial linear combination has rank at least
$k$, some input with basis coefficients in $\{0,\ldots,k\}$
has $k$ independent images. Indeed take a rational input $x$
maximizing the number $r_*$ of independent images. If $r_*<k$,
change the basis of the formal list of maps so the first $r_*$
images are independent and the next map $M$ satisfies $Mx=0$.
For any $y$ expand the vanishing wedge of those $r_*+1$ images
at $x+t y$. The coefficient of $t$ forces $My$ into the fixed
span of the first $r_*$ images at $x$, a contradiction. Thus a
maximal minor is a nonzero polynomial of degree at most $k$
in the input coefficients. Repeated univariate interpolation
gives the stated grid. To choose $q$ inputs with all $kq$
images independent, it suffices that the initial rank bound
is $kq$. At each step quotient by the span of the previous
images, losing at most its dimension in the rank bound. The
independence obtained holds after extension to $\mathbb C$.

## 3. The shifted systems

Fix $r,\sigma\in\mathbb Q$. At weight $\rho=295.062$ use the
ordinary shift $X$ and any row of this table. The last two
columns give rank lower bounds on the linearly independent
starting pairs, respectively the bound to be matched and the
one obtained here for all sufficiently large $N$.

| $I$ | $l$ | Comparison | Model |
| --- | --- | ---: | ---: |
| $\lfloor N/16\rfloor$ | 0 | $0.21N$ | $0.28N$ |
| $\lfloor N/8\rfloor$ | 0 | $0.13N$ | $0.15N$ |
| $\lfloor N/16\rfloor$ | $\lfloor N/128\rfloor$ | $0.11N$ | $0.14N$ |

All $l+1$ shifts $w'=(u',v')=(X^j u,X^j v)$ for $0\le j\le l$
fit without truncation and are short members of $\mathcal K$.
Write $B_i,A_i$ for upper rows numbered from zero and
$h_*=g-I-l$. Each shift satisfies, for $l\le i<l+I$,
$$
 \begin{aligned}
  &\sum_{k=0}^{h_*}\binom{h_*}k
     \left(B_{48N+i+k}v'+A_{48N+i+k}(rv'-\sigma u')\right)=0,\\
  & C_i(u')=C_i(v')=0 .                                           \tag{19}
 \end{aligned}
$$
The upper tests use exactly the coefficient lists corresponding
to $t^{70N+i}(1-t)^{3N}(1+t)^{h_*}$ in the comparison, now
on our upper block. The lower tests are literally the original
pure rows.

Here are the expenses starting from (17).

* Impose the kernel-side boundary equations of [rank §1](rank.md#1-operators-and-common-boundary-equations)
  at weight $l$ on each of $(u,v)$ and $(v,rv-\sigma u)$.
  These at most $10l$ equations are used also on the second
  pair without requiring it to be in the kernel. Their integral
  heights are at most $\exp((150+o(1))N)$ each. For the two
  commutation lists use the bound (3) on $a,c$ and the lcm
  through $n+l$, giving exponent at most
  $\beta+58+1/128<130$. The negative pure rows on the
  truncated inputs use at most $L_{73N}L_{64N}$ and a factor
  two by the harmonic formula, with $L_k$ as in model §4.
  The individual moments use at most $L_{70N}$ after the top
  $l$ entries vanish. To write equations before imposing these
  zeros, simply omit those entries in the extra moment tests.
  Fixed denominators of $r,\sigma$ cost $O(1)$ in log.
  Thus each equation costs at most $(446+o(1))N$ in log count.
* Require the upper equations of (19) on the original pair
  for $0\le i<I+l$. Every index used is $<m$. Their integral
  heights are $\le\exp((134+o(1))N)$ by the common upper
  denominator $N^2 W$, the entry exponent 3.94, and the
  multiplier norm $\le2^{5N}$. Indeed $\gamma+3.94+5\log2<134$.
  The cost is at most $(430+o(1))N$ per equation.
* Require $C_i(v)=0$ for $0\le i<I+l$. Since $C_i(u)=0$,
  each value equals $C_i(v-\alpha u)$, bounded by
  $O(\sqrt n\,e^{-\delta_0 N})$. Its denominator divides
  $2 L_{73N+i}L_{64N+i}$ by (7), of log at most
  $(147+o(1))N$. Thus we pay at most $(148+o(1))N$ per
  equation.

The boundary equations force the highest $l$ coordinates of both
$u$ and $v$ to vanish. For both pairs they make the upper
outputs shift with the input, since $P X^j$ is the shift truncated
at $m$ applied to $P$, and the relevant commutations hold.
The first pair remains in the kernel by (8). For the second,
an upper equation at $i$ after shifting by $j$ is the original
one at $i-j$. The same holds for the pure equation on $v$
by (9) and the imposed moment conditions. This proves (19).
The norm bounds hold for every shift since there is no truncation.

Subtracting the total expense per $N^2$,
$$
     4460\,l/N+578\,(I+l)/N+o(1),
$$
from $\eta-58/15$ and using (18) gives the last column of the
table. For the last row at a selected prime let
$t_*=\lfloor l/159\rfloor$. We can choose 560 starting pairs
for which all $X^i u_j,X^i v_j$ ($0\le i\le t_*$, $1\le j\le560$)
are jointly independent. Indeed in the projected-basis lift of
§2 every nonzero member has $u\ne0$ and satisfies the same fit
and kernel equations. By [rank §4](rank.md#4-ordinary-shift-independence)
every nonzero combination of the $2(t_*+1)$ maps is injective.
The selection fact applies because
$1120(t_*+1)=(1120/20352+o(1))N<0.14N$ eventually. The grid
costs only a polynomial factor in the norms. Every nonzero real
combination of these polynomials has at least $I$ sign changes
in $(0,1)$ by the pure-row argument of model §2, starting at row
$l$ and using $I$ rows. The same proof there only changes the
positive weight by $t^l$.

## 4. Rectangles and differential orbits

Here $\rho=418$. For every large $N$ one can choose
$q_*=\lfloor N/64\rfloor$ short integral pairs in each lattice
such that all three tests in [(10)](rank.md#2-three-tests-at-every-index)
vanish on every cross pair. For each of the two chosen lists
its $3q_*$ tests are jointly independent as functionals on
the **full** opposite complex space. In particular $u$ on the
kernel side and $a'$ on the row side give independent lists,
and for every $r,\sigma\in\mathbb C$ the corresponding $2q_*$
tests $S_r,T_\sigma$ on the opposite space are independent.
Indeed these two fixed combinations of the three tests have
independent coefficient vectors.

To select the first list use (17)–(18) on the kernel side.
Every nonzero combination of the three test maps into the
opposite dual has nullity at most four on the lifted space
by rank §2. Thus the selection fact supplies $q_*$ vectors
if the dimension is at least $3q_*+4$. For the second list
impose on the row side that the three tests vanish for each
selected kernel pair. Each value is integral of size at most
$\exp((2\rho+o(1))N)$ since selection cost only polynomial
factors. The remaining projected rank is at least
$$
       \left(\frac{\eta-58/15-6\rho/64}{\rho-1/15}-o(1)\right)N
                      >3q_*+4 .
$$
The first list did not require the subtraction $6\rho/64$.
Applying the same selection fact on this lifted row space
proves the rectangle assertion. Independence of the selected
projections follows from injectivity on each lift and
independence of the tests.

At selected primes $N=p$ take $d_*=\lfloor\sqrt{N/50}\rfloor$
and the monomial operators $\mathcal B_j$ in rank §1. There
are one short kernel pair $w$ and one short row pair $z$ with
all the following properties.

1. Every $Ow$ for $O\in\mathcal B_{2d_*}$ and $O^t z$ for
   $O\in\mathcal B_{d_*}$ is a short pair in its respective
   lattice, acting on both arrays of the pair.
2. For fixed $w$ all $3\nu_{2d_*}$ tests of (12) are jointly
   independent on $\mathcal L_{\mathbb C}$, and for fixed $z$
   the analogous $3\nu_{d_*}$ tests are jointly independent on
   $\mathcal K_{\mathbb C}$. Thus all the separate arrays
   $Ou,Ov$ in the first orbit are jointly independent, and
   likewise $O^t a',O^t b'$ in the second.
3. On this chosen $w,z$ all three tests in (12) vanish for
   every $O\in\mathcal B_{2d_*}$. Hence all three pairings in
   (10) vanish for every pair of orbit elements with operators
   in $\mathcal B_{d_*}$, since the composed operators belong
   to $\mathcal D_{2d_*}$.

Indeed impose the two sets of boundary equations (8) at weight
$800d_*$, with $O(d_*)$ equations of height $\exp(O(N))$,
costing $o(N^2)$ in log count. At the required weights the
operator norms are $\exp(O(d_*\log N))=\exp(o(N))$ by the
formula for $\mathcal T$. The ranks before and after the
opposite tests both exceed
$$
                    3\nu_{2d_*}+1900\cdot2d_*
$$
eventually. To see this use (18) and
$\nu_{2d_*}/N\to1/50$. For each of the $3\nu_{2d_*}$ tests
on the row side the cost is at most $(2\rho+o(1))N$ as in
the rectangle proof. Thus the inequality in §1 suffices even
after this cost. The nullity bound for (12) applies since
$800d_*<p$ eventually. Select first $w$ and then $z$ by the
selection fact, applying the extra tests only on the row side.
All subexponential norm costs fit in (16). Joint independence
of the separate arrays follows from the first two types of
test for $w$ and the last two for $z$. This proves item 4 of
the theorem.

## 5. Decision and a separating test

The obstruction is to deducing a nonzero product from the
**listed estimates and linear algebra alone**. A rule using just
these properties would apply to $\alpha=\sqrt2$, for example,
where the trace and norm are $0,-2$. By item 5 no short arrays
could supply its conclusion. Thus the remaining nonvanishing
question needs an additional property of the target or pencil.
This says nothing against the truth of the preceding estimates
for the Catalan pencil.

Here is a distinction that survives arbitrary changes of row
basis. For a vector $v$ put
$\widetilde v(t)=\sum_{j=0}^{n-1}v_jt^{n-1-j}$. In the model
there is a rational $v\in\ker A$ for which $\widetilde v>0$
on $[-1,1]$. Indeed take
$$
 v=b U^{-1} e_{n-1}=(I+(a/b)H)^{-1}e_{n-1}
$$
with the last coordinate vector in zero-based numbering.
Here $P e_{n-1}=0$. The matrix 1-norm of $H$ is at most
$2N(1+\log n)$. The extra shift in the construction of (3)
ensures $\|(a/b)H\|_1<1/3$ eventually. By the geometric series
$\|v-e_{n-1}\|_1<1/2$, proving strict positivity. The
[replay](replay.py) also checks this norm criterion at the
three displayed primes.

In the actual [split slope definition][slopes] take the $g$
rows with $P_*(t)=t^i(1-t)^{3N}$ and $D_*=0$,
$70N\le i<75N$. The slope on these rows and column $j$ is
$$
 4(-1)^{3N}[t^{i+3N-9N-j}]\,
               (1-t)^{6N}(1-t^2)^{-1/2}.
$$
This follows by the binomial expansion of the row and column
filters in the slope definition. Put $i=70N+k$ and reverse
the degree-$6N$ factor, which is unchanged. The resulting
sum against $v_j$ is
$$
 4(-1)^{3N}\int_{-1}^1
       t^{k+1}(1-t)^{6N}\widetilde v(t)
                 \frac{dt}{\pi\sqrt{1-t^2}} .                     \tag{20}
$$
Indeed the even moments of this probability measure are
$\binom{2l}l/4^l$, by $t=\cos\theta$ and the constant term
of $\cos^{2l}\theta$, and its odd moments vanish. All exponents
before the endpoint factor are nonnegative since
$i-9N-3N-j=k+1+n-1-j$. This proves (20) directly.

Consequently **every** nonzero real vector in the actual slope
kernel has at least $5N-1$ reciprocal sign changes in $(-1,1)$.
Use $k=1,\ldots,g-1$ in (20), which tests all powers through
$g-2$ with the positive almost-everywhere weight
$t^2(1-t)^{6N}/(\pi\sqrt{1-t^2})$. If there were fewer sign
changes, the polynomial with exactly those simple roots would
give a nonzero integral. So the actual slope condition is
stronger than the properties under test here. Whether one
can combine this second family of signs with the pure rows
to force a nonzero product remains open.

For clarity, the model does not assert the actual upper
moment formulas, the prime-by-prime denominator bounds of
those formulas, their three specific coarse characteristic
polynomials or their analytic continuation identities. It
uses one degree-53 polynomial with $p$ repetitions. We also
do not require nonzero integer coefficients in the selected
products. In §4 both vanish on all chosen cross pairs. The
universal implication in item 5 covers any short pairs with
the actual trace zero condition, whatever their coefficients.
No irrationality or degree claim about $G$ follows.

[slopes]: https://github.com/alephnan/CatalanTranscendence/blob/22c3d8c37a54bdc0ba46837869da7f03f77eb38f/approaches/determinants/work/DET-proposal-alephnan-20261212-differential-orbit/proof.md
