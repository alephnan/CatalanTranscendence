# Positive two-interval moments for arbitrary rational Catalan slopes

## 1. Rate check

Let $G=L(2,\chi_{-4})$ and $x_b=G+b\pi^2$, $b\in\mathbb Q$.
The question is whether the regularity constructions of
[#137](https://github.com/alephnan/CatalanTranscendence/pull/137)
and [#139](https://github.com/alephnan/CatalanTranscendence/pull/139)
can be replaced by **positive moments** giving unbounded
nonvanishing and a strict determinant gain, and whether optimizing
the companion could give irrationality. We change the square root
to $(1-4x)^{-1/2}$. The singular support in the reciprocal variable
then contracts from $[0,4]$ to a translate of
$E=[-2,-\sqrt2]\cup[0,\sqrt2]$. The construction handles every
rational slope in the same coordinate.

For the degree-$n$ rational determinant $\Delta_n$ below, let
$c_n\Delta_n=P_n$ be primitive integral with positive leading
coefficient. Write
$$
 D_n=-n^{-2}\log\Delta_n(x_b),\qquad
 \Lambda_n=n^{-2}\log c_n .
$$
To exclude rational $x_b$ by small nonzero values it suffices to
have $D_n-\Lambda_n$ bounded below by a positive constant on an
unbounded subsequence. Indeed a denominator $q_0$ for $x_b$ would give
$|P_n(x_b)|\ge q_0^{-n}$. For exact algebraic degree $d$ the analogous
coefficient-norm test needs a positive $D_n-d\Lambda_n$ margin,
since $\log\|P_n\|_1=n^2\Lambda_n+o(n^2)$. Indeed, if
$A$ is a primitive minimal polynomial of degree $d$ and leading
coefficient $a$, its nonzero resultant with $P_n$ is bounded by
$$
 |a|^n|P_n(x_b)|\,\|P_n\|_1^{d-1}
           \prod_{\xi\ne x_b:\,A(\xi)=0}\max(1,|\xi|)^n .
$$
The bound follows by evaluating at each root. All these tests
require nonvanishing at $x_b$.

**After primitive normalization.** We get $D_n\to D_E$ with
$0.158<D_E<0.304$, while $\liminf\Lambda_n\ge19/12$ throughout
the stated companion class. The primitive values actually diverge
at least as $\exp((19/12-0.304-o(1))n^2)$. [Exact examples](output.txt)
give the following pairs $(\Lambda_n,D_n)$ using (1), (3) below.

| Weight | $b$ | $n=8$ | $n=16$ | $n=32$ |
| --- | ---: | ---: | ---: | ---: |
| $\rho$ | 0 | 1.837, 0.293 | 2.294, 0.288 | 2.630, 0.277 |
| $\rho-2H+5K+2S$ | 0 | 1.994, 0.072 | 2.319, 0.167 | 2.457, 0.214 |
| $\rho+4H-5K/2$ | $1/8$ | 1.823, 0.161 | 2.083, 0.219 | 2.328, 0.242 |

The obstruction survives arbitrary matching row and column deletions
of up to a quarter of the original cosine indices. The primitive
log-value divided by the original $n^2$ has liminf at least
$1/3-D_E>0.029$. Deleting indices $2\bmod 4$ in the last row
of the table gives $(1.029,-0.012),(1.283,0.039),(1.427,0.062)$
for the same three original sizes. The sign of a finite unscaled
decay rate is immaterial to this lower bound.

**Decision.** The analytic and nonvanishing targets both pass.
Stop the full consecutive Hankel test even with the optimal
piecewise linear correction. The reusable part is the actual
positive measure, together with an arithmetic test that can be
applied before estimating a new determinant. Other row spaces, the
logarithmic term or the arcs could change this calculation.
No irrationality, independence or degree exclusion follows.

## 2. Construction

The [moment formulas](moments.md) define a logarithmic weight
$\rho$, two continuous piecewise linear functions $H,K$, and
$S=\mathbf1_I\sin t$ on
$I=[\pi/4,\pi/2]\cup[3\pi/4,\pi]$. For $[w]_j=\int_0^\pi
w(t)\cos(jt)\,dt$ set
$$
      w=\rho+rH+sK+qS,\qquad
      r,s,q\in\mathbb Q,\qquad b=r/24+s/60 .
$$

**Theorem 1 (proved here).** For each rational $b$ one can choose
$r,s,q$ explicitly so that $w$ is positive almost everywhere on
$I$ and zero off $I$. In every case $[w]_0=x_b+q$ and $[w]_j$
for $j\ge1$ are rational. In particular $\rho$ alone works for
$G$ with $q=0$. The associated generating function
$$
   Y_X(x)=\frac{X+q+2\sum_{j\ge1}[w]_j u^j}{\sqrt{1-4x}},
   \qquad u=x(1+u)^2,\quad u(0)=0,
$$
has Taylor coefficients in $\mathbb Q[X]$ with $X$ coefficient
$\binom{2n}{n}$ at order $n$. For a positive weight as above
its exact radius at $X=x_b$ is $1/(2+\sqrt2)$ and at every other
complex $X$ it is $1/4$.

Indeed $u\in x\mathbb Z[[x]]$ by recursion. At $x_b$, summing
the elementary geometric cosine series gives
$$
  Y_{x_b}(x)=\int_I\frac{w(t)\,dt}{1-x(2+2\cos t)} .
$$
The coefficients are positive moments supported on $2+E$.
Every neighborhood of the right endpoint has positive mass.
Taking $n$th roots gives the exact radius, and the extra term
$(X-x_b)/\sqrt{1-4x}$ gives the other assertion. This also shows
that translating from $2+E$ to $E$ leaves the ordinary moment
determinant unchanged, by a triangular change of polynomials.

## 3. Full companion class

Call a correction admissible if it is real, continuous, piecewise
linear on finitely many intervals, zero off $I$, and has rational
cosine moments of positive index whose prefix denominator through
$N$ has valuation $o(N)$ at each fixed prime.

**Theorem 2 (proved here).** The admissible corrections are
exactly the rational span of $H,K$. For every $b$, among all the
positive weights above with that mass parameter, the minimum of
the limit of $N^{-1}\log\operatorname{lcm}_{1\le j\le N}
\operatorname{den}([w]_j)$ equals
$$
      \begin{cases}
        5/3 & b=1/8\text{ or }-1/8,\\
        7/4 & \text{otherwise}.
      \end{cases}
$$
The same rate holds for the corresponding $Y_X$ at any fixed
rational $X$. Indeed the two power series for $u,x$ are mutual
integral inverses and the square root and its inverse are integral
series. Applying them in both directions preserves prefixes up to
fixed denominators and the fixed factor two. The
[classification and optimization](companions.md) and the
[prime-power calculation](moments.md) give the claims for $[w]_j$.
In particular for each fixed weight the first cost of $p^{2h}$
is $k_{\chi_{-4}(p)^h}p^h$ at all sufficiently large primes,
simultaneously for all $h\ge1$.

## 4. Determinants

Use $u_0=X+q$, $u_j=[w]_j$ for $j>0$, now denoting moments
instead of the earlier change of variable. Put
$$
     \Delta_n(X)=\det (u_{i+j}+u_{|i-j|})_{0\le i,j<n}.
$$

**Theorem 3 (proved here, with the indicated test obstructed).**
Fix any rational parameters above for which $w>0$ almost everywhere
on $I$. For every $n\ge1$ the degree is $n$, the leading coefficient
is two, $\Delta_n(x_b)>0$ and every root is real and strictly below
$x_b$. The [energy calculation](energy.md) proves the limit in §1,
independent of the parameters. The [local spectrum calculation](spectrum.md)
gives a general lower bound (9) on the *primitive* scale for all
sequences satisfying the congruence (8). In this family we obtain

| Unordered $k_+,k_-$ | Prefix rate | Lower bound on $\liminf\Lambda_n$ | Upper bound on $\limsup\Lambda_n$ |
|---|---:|---:|---:|
| 1,1 | 2 | 2 | 4 |
| 1,2 | $7/4$ | $7/4$ | $7/2$ |
| 1,3 | $5/3$ | $19/12$ | $10/3$ |

In particular neither the rational nor any higher-degree
coefficient-norm test in §1 can succeed in this family. The proof extends to [arbitrary principal
deletions](spectrum.md#5-deleting-arbitrary-principal-index-sets)
among these cosine indices with limsup deleted fraction at most
$1/4$. There is no lower bound here for a small conjugate value,
or an analysis of nonprincipal minors. [Scope, sources and prior work](scope.md)
