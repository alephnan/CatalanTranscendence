# Clearing the five-component determinants

## 1. Rate and normalization

**Proved here.** In the notation of [the rank argument](rank.md) use
$$
 \begin{gathered}
 (n,b,q,g,h,r,k,\ell)=(126,16,0,19,-4,19,-13,25)N,\\
 (A,B,L,H)=(35,35,142,157)N,\qquad N\in\mathbb Z_{>0}.
 \end{gathered}
$$
The permitted minors delete $e\le6$ first-component rows and
$e$ moment columns of (R1). One positive integer $D_N$ clears all
coefficients of all these determinants in $\mathbb Q[x,\kappa]$, with
$$
 \limsup_{N\to\infty}\frac{\log D_N}{n^2}
 \le \frac{2\cdot126\cdot157-I+7720\log2}{126^2}
 <2.01034591,\qquad I>12998.8446404 .                           \tag{A1}
$$
Here $I$ is an integral computed below. In particular, dividing a
determinant by a power of $\kappa$ that divides it formally does
not require increasing the multiplier. This is used in the
[uniform estimate](uniform.md).

Throughout take $x,\kappa\in\mathbb Z$. [The local estimates](digits.md)
give a loss of at most $7720N^2+O(n\log(n+2))$ powers at 2.
The odd primes at most $2\sqrt H$ contribute $o(n^2)$ to the log
by the entry bounds there. No prime above $H$ is needed. At each
odd prime $2\sqrt H<p\le H$ multiply all $n$ moment columns by $p^2$.
Keep the $n$ contact columns unchanged. This gives an integral
matrix over $\mathbb Z_p$.

Let $\nu$ be a lower bound for its corank modulo $p$. Suppose
an invertible change over $\mathbb Z_p$ among the scaled moment
columns makes $c$ columns divisible by $p^2$. Any permitted minor
after the change contains at least $(c-e)_+$ of these columns.
Taking out one power of $p$ from each leaves the same reduction.
The rank is still at most $2n-\nu$, so elimination gives at least
$(\nu-e)_+$ more factors of $p$. By multilinearity the same
divisibility holds before the column change. Writing $t_+=\max(t,0)$,
the loss in powers of $p$ on undoing the scaling is at most
$$
       2(n-e)-(c-e)_+-(\nu-e)_+\le2n-c-\nu .                    \tag{A2}
$$
This allows any source of corank to be combined with the column
change of §2. Below $p=2N$ we may take $c=\nu=0$.

## 2. Two columns in a residue and a second prime factor

For $p>2\ell$ use (11)–(12) of [the local note](digits.md). This is
the pair and central interval argument of [the earlier construction][prior],
here with all raw labels in $[b,L)$. Each integer
$$
           \max(b,H-2p)\le a<\min(p,L-p,A)
$$
gives a pair of moment labels $a,p+a$. Their scaled reductions sum
to zero by (11), since $a<A=B$. The pairs are disjoint.
For $2p\le H$ let $\nu$ equal their count and $c=0$.

For $2p>H$ set
$$
 \begin{aligned}
 J&=H-p,\quad K=L-p,\quad T=(\min(A,K)-b)_+,\\
 R&=K_++(J-b)_+-T,\qquad E=(\min(b,J)-K_+)_+.
 \end{aligned}
$$
Here $b<p$ and $0\le J<\min(p,L)$. The labels outside the central
interval $\max(b,J)\le j<\min(p,L)$ are the low labels $b\le a<J$
and the high labels $p+a$ with $0\le a<K$. By (12) the scaled
central columns reduce to zero. The other $R+T$ labels include
$T$ pairs, so $\nu\ge n-R$ is available from the moment columns.

For each $0\le a<J$ except possibly the $E$ labels with
$K_+\le a<\min(b,J)$ there is a scaled noncentral column $B_a$
reducing to $\varepsilon_a V_a$ with $\varepsilon_a=\pm1$ in (11).
The low label works if $a\ge b$, and otherwise the high label
works when $a<K$ since $a<A$. Add to each scaled central column
$j$ the sum of $p\varepsilon_a B_a/(j-a)$ over the represented
indices. All denominators are units. By (12), dividing these
changed columns by $p$ gives reductions in the span of the $E$
possibly missing $V_a$. Change basis among those columns using
a lift of a basis adapted to this kernel modulo $p$. Before
division, this makes at least $c=(n-R-T-E)_+$ columns divisible
by $p^2$.

Equivalently, on writing $z=p/N$ the available $(\nu,c)$ are
$N(a(z),c(z))$, where by substitution
$$
 a(z)=
 \begin{cases}
 0 &z\le61,\\
 2z-122&61<z\le141/2,\\
 19&141/2<z\le157/2,\\
 2z-138&157/2<z\le107,\\
 z-31&107<z\le126,\\
 2z-157&126<z\le141,\\
 z-16&141<z\le142,\\
 126&142<z\le157,
 \end{cases}
 \qquad c(z)=\max(0,\min(2z-157,z-31)).
 \tag{A3}
$$
Both counts are set to zero for $p\le2\ell$.

## 3. Three endpoint orders after removing whole multiples of $p$

For all $2N<p\le H$ in the range of §1 use $s=(p-1)/2$.
Over $\mathbb F_p$ take a row combination
$$
 P=t^A(1-t)^{8N}(1+t)^{-25N}P_1,\qquad
 D=t^A(1-t)^{9N}D_1,\qquad
 \deg P_1<139N,\quad\deg D_1<113N .
$$
Use the integers
$$
 \sigma=\left\lceil\frac{25N-s}{p}\right\rceil,\quad
 \tau=\left\lfloor\frac{s+8N}{p}\right\rfloor,\quad
 \delta=\left\lfloor\frac{9N}{p}\right\rfloor .
$$
They are nonnegative. Form
$$
 Q=t(1-t^2)^sP,\qquad
 Z=Q\frac{(1+t^p)^\sigma}{(1-t^p)^\tau},\qquad
 T_0=\frac{D}{(1-t^p)^\delta}.
$$
In this section $Q$ is a rational function, independent of the
filter in the rank proof. Using $1\pm t^p=(1\pm t)^p$ gives an
equivalence with the following polynomial data.
$$
 \begin{array}{c|c|cc}
 &\text{support}&\text{order at }1&\text{order at }-1\\ \hline
 Z&[A+1,H+(1+\sigma-\tau)p)&s+8N-\tau p&s-25N+\sigma p\\
 T_0&[A,H-\delta p)&9N-\delta p&0
 \end{array}                                                       \tag{A4}
$$
The orders are lower bounds in $[0,p)$. Indeed one recovers
$P_1,D_1$ by dividing out the powers of $t$ and of $1\pm t$ in
this table. The support limits follow from $2s=p-1$.

Temporarily start the support of $Z$ at $A$ and postpone the orders.
For each $0\le a<p$ collect terms with exponent $a\bmod p$ as
$t^a Z_a(t^p),t^a T_a(t^p)$ respectively. Write $w=t^p$ in these
expressions. The corresponding residue functions for $Q,D$ are
$$
              R_a(w)=\frac{(1-w)^\tau Z_a(w)}{(1+w)^\sigma},
              \qquad D_a(w)=(1-w)^\delta T_a(w).
$$
For every label $pJ+a\in[b,L)$ set the two expressions in
[(10)](digits.md) to zero, using $R_a,D_a$ there. In particular
the moment expression uses [the Laurent formula (L1)](../laurent.md)
even when $p\le2\ell$. These are linear equations in the slots
of $Z_a,T_a$ only. Use them simply as linear expressions until
all the support and order conditions are restored. They are
defined on the enlarged slots as well, since
$\deg (1-w)^\tau Z_a\le\lfloor H/p\rfloor+1+\sigma$ and
$\deg D_a\le\lfloor(H-1)/p\rfloor$.

Put
$$
 (i,j,b',l')=\left(
 \left\lceil\frac{A-a}{p}\right\rceil,\quad
 \left\lceil\frac{H-a}{p}\right\rceil,\quad
 \left\lceil\frac{b-a}{p}\right\rceil,\quad
 \left\lceil\frac{L-a}{p}\right\rceil\right).
$$
There are $j-i+1+\sigma-\tau$ coefficient slots of $Z_a$ and
$j-i-\delta$ of $T_a$, with $2(l'-b')$ equations. The slot
counts are nonnegative by (A4). Thus the dimension in this
residue is at least
$$
                     d_a=2(j-i)+1+\sigma-\tau-\delta-2(l'-b').
$$

Sort the three nontrivial order requirements from (A4) in
decreasing order $m_1\ge m_2\ge m_3$, retaining their positions.
For any $f=0,1,2,3$ impose the first $f$ requirements separately
in each residue, by vanishing of the corresponding evaluations
from $Z_a(1),T_a(1),Z_a(-1)$. Indeed this enforces order at least
$p$ at the indicated endpoint by $1\pm t^p=(1\pm t)^p$.
This costs at most $f$ dimensions in each residue. Recombine
the residues and impose the remaining orders by Taylor coefficients
globally, and $[t^A]Z=0$ by one additional equation. Every resulting
pair corresponds to a unique row combination, and (10) now shows
it lies in the left kernel. We can therefore use
$$
          \nu\ \ge\ \sum_{a=0}^{p-1}(d_a-f)_+
                       -\sum_{i>f}m_i-1 .                       \tag{A5}
$$
The calculation allows arbitrary reductions of $x,\kappa$,
even zero.

## 4. An integral with rational value

On $2<z\le157$ scale (A5) by dividing by $N$, omitting the
terminal $-1$ and replacing $s/N$ by $z/2$. Thus $\sigma,\tau,\delta$
use $z$ in place of $p$ and $(25,8,9)$ in place of $(25N,8N,9N)$.
Replace $A,H,b,L$ in the ceilings by $35,157,16,142$, and $a,p$
by $u,z$. Replace the normalized sum by the integral for
$0\le u<z$. Call the resulting four functions $F_f(z)$. Define
$$
          F(z)=c(z)+\max\big\{a(z),F_0(z),F_1(z),F_2(z),F_3(z)\big\},
          \qquad I=\int_2^{157} F(z)\,dz .                       \tag{A6}
$$

Here is a complete subdivision for computing the integral.

* Use the breaks in (A3) and both endpoints. Include each positive
  difference among $0,16,35,142,157$ divided by every positive
  integer giving a point in the interval. These include all
  changes of order of the remainders of the four marks modulo $z$.
  Between cuts the four ceilings are fixed on each successive
  interval of remainders, and its width is affine in $z$.
* The three residual orders are the remainders modulo $z$ of
  $z/2+8,9,z/2-25$. Add $2d/j$ in range for positive integers
  $j$ and $d\in\{8,9,25,33,34,1\}$. The first three choices
  cover changes in the three integer quotients. The last three
  cover all exchanges in the order of the remainders, by taking
  pairwise differences.

On each open piece the five candidates in (A6) are affine,
so two interior evaluations determine them. [The exact
calculation](arithmetic.py) splits at all their crossings,
integrates the maximum and coalesces equal adjacent pieces.
It gives 328 affine pieces, verifies $0\le F(z)\le252$ on them,
and gives $I>12998.8446404$.

At $z=p/N$, using $s/N$ exactly, the integral over $u$ reproduces
the normalized sum since the ceilings are constant on every
$[a/N,(a+1)/N)$. The replacement by $z/2$ affects the resulting
powers of $p$ by $O(1)$ except possibly if $\sigma$ or $\tau$
changes. That requires $z$ within $1/N$ of a listed cut by
the half-integer slopes of the defining equalities. We may
charge $2n$ powers at every prime within these neighborhoods
and at the cuts themselves, for total logarithmic cost
$O(N\log N)$. Elsewhere the resulting loss in (A2) is at most
$N(252-F(z))+O(1)$. The $O(1)$ errors cost $O(N)$ in the log
by the [prime number theorem][pnt].

By the same theorem $\sum_{p\le X}\log p=X+o(X)$. Step-function
approximation on this fixed bounded interval gives odd loss at
most $(2\cdot126\cdot157-I+o(1))N^2$ in the log. Taking the product
of these prime powers and the dyadic contribution clears all
values at integer $x,\kappa$. Every minor has degree at most $n$
in each variable. Taking finite differences on the grid
$\{0,\ldots,n\}^2$ gives integer coefficients in the product
binomial basis, so a further factor $(n!)^2$ suffices in the
ordinary basis at logarithmic cost $o(n^2)$. This proves (A1).
The script bounds $\log2$ by the positive series for
$2\operatorname{atanh}(1/3)$ with a geometric tail, and compares
the interval counts with direct enumeration at $N=1,2,4$.

[prior]: https://github.com/alephnan/CatalanTranscendence/blob/f08cd0420bacaf192b92a1e1f81e7ae52856b3f3/approaches/determinants/work/DET-proposal-alephnan-20261212-all-slopes/arithmetic.md
[pnt]: https://dlmf.nist.gov/25.16.i
