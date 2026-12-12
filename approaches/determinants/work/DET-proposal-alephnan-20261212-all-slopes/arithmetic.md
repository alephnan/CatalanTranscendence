# One multiplier for all the permitted minors

**Proved here.** For each fixed $\kappa\in\mathbb Q\setminus\{0\}$ take
the matrix [(R1)](rank.md) with
$$
 (n,b,q,g,h,r,k,\ell)=(63,9,2,7,2,7,-4,8)N,
 \qquad A=B=18N,\quad L=74N,\quad H=83N .
$$
Use positive integral $N$. Delete any $e\le6$ first-component rows
and any $e$ moment columns. A common positive integer $D_N$ clears
all coefficients of all these determinants in $\mathbb Q[x]$, with
$$
 \limsup_{N\to\infty}\frac{\log D_N}{n^2}
 \ \le\ \Lambda =
 \frac{325425013/45760+2151\log 2}{3969} < 2.16742762 .
 \tag{A1}
$$
For the qualitative independence theorem one can skip §3 and its estimates in §4. [The unfiltered count](raw.md), using §§1–2, gives an alternative cost below $2.17323776$ per $n^2$, already sufficient. The argument below strengthens the numerical measure.

The exponent is uniform in the fixed slope. The lower-order costs
may depend on $\kappa$. The same multiplier applies to the
corresponding reduced determinants by the unit pivots in §6 of
[the rank proof](rank.md).

The local input is [digits.md](digits.md). We adapt the
[paired and central column counts][prior] and add a dimension bound
for the two groups of differences. It uses a common direction from
one small system of equations. We need no special identity at any
value of $\kappa$.

## 1. Scaling and differences

First take $x\in\mathbb Z$. The dyadic loss is at most
$2151N^2+O_\kappa(n\log(n+2))$ powers by [digits.md](digits.md).
The odd primes $p\le2\sqrt H$ contribute $o(n^2)$ to the log by the
entry bounds there. We may take $N$ large enough that these primes
include all odd primes dividing the denominator of $\kappa$.
No prime $p>H$ contributes.

For $2\sqrt H<p\le H$ scale the moment columns by $p^2$ and leave
the contacts unchanged. Both groups are then integral at $p$. The
unfiltered labels are $b\le j<L$, with $n+q$ labels per group.
The matrix in the statement takes the $q$th differences on each
group, with coefficients $(-1)^i\binom qi$ at offsets $0\le i\le q$.
Write $X_j,Y_j$ for the two unfiltered reductions, moments first.

Let $\nu$ be a lower bound for the corank of the full **filtered**
matrix modulo $p$. Suppose a change of its $n$ scaled moment columns
in $\mathrm{GL}_n(\mathbb Z_p)$ makes at least $c$ columns divisible by
$p^2$. Each transformed minor contains at least $(c-e)_+$ such
columns, where $a_+=\max(a,0)$. Take one factor $p$ out of each.
Their reductions are still zero, so the minor now has rank at most
$2n-\nu$ modulo $p$. Elimination gives another $(\nu-e)_+$ factors
of $p$. Cauchy–Binet for the inverse column change gives the same
bound for the original scaled minors. Thus the loss in powers on
undoing the scaling is at most
$$
             2(n-e)-(c-e)_+-(\nu-e)_+\ \le\ 2n-c-\nu .
 \tag{A2}
$$
We use $c=0$ for $p\le2\ell$ and take $\nu=0$ for $p\le10N$.

If a change among the $n+q$ unfiltered moment columns gives
$c_0$ columns divisible by $p^2$, we may use $c=(c_0-q)_+$.
Indeed the combinations giving those columns span a direct summand
of the coefficient module $\mathbb Z_p^{n+q}$. The combinations
giving the filtered columns also span a direct summand, of rank $n$,
by the triangular leading coefficients of the differences. Their
intersection has rank at least $c_0-q$ and is saturated in the
latter summand, since the quotient embeds in a free module. Thus a
basis of the intersection extends to a basis in the filtered
coordinates. The corresponding assertion about rank modulo $p$
alone follows by ordinary dimension counting.

## 2. Pairs and the central interval

Assume $p>2\ell$. At
$$
             \max(b,H-2p)\le a<\min(p,L-p,A)
$$
there is a pair of moment labels $a,p+a$. They satisfy
$X_a+X_{p+a}=0$ by [(11)](digits.md), since $a<A=B$. The pairs are
disjoint. For $2p\le H$, let $T$ be the number of such pairs.
The filtered moments alone give $\nu\ge(T-q)_+$, and we take $c=0$.

For $2p>H$ set
$$
 \begin{aligned}
 J&=H-p,\qquad K=L-p,\qquad T=(\min(A,K)-b)_+,\\
 R&=K_++(J-b)_+-T,\qquad E=(\min(b,J)-K_+)_+ .
 \end{aligned}
$$
Here $b<p$ and $J<\min(p,L)$. The labels outside the central
interval $\max(b,J)\le j<\min(p,L)$ are the low labels $b\le a<J$
and the high labels $p+a$ with $0\le a<K$. The central columns vanish
modulo $p$ by [(12)](digits.md). There are $R+T$ other labels with
$T$ pairs. Hence the filtered moments have rank at most $R$ modulo
$p$, giving $\nu\ge n-R$.

For the second power of $p$ use the $V_a$ of [(11)](digits.md).
For $0\le a<J$ there is a scaled noncentral column $B_a$ with
reduction $\varepsilon_a V_a$, $\varepsilon_a=\pm1$, except possibly for
$K_+\le a<\min(b,J)$. Indeed the low column works for $a\ge b$.
For $a<b$ and $a<K$ the high column works since $a<A=B$.
Add to each scaled central column $j$ the sum of
$p\varepsilon_a B_a/(j-a)$ over the represented $a$. The denominators
are units. By (12), on dividing the changed columns by $p$, their
reductions are in the span of the $E$ possibly missing $V_a$.
Change basis in the central group using lifts of a basis adapted
to this kernel modulo $p$. Applied before division, this gives
at least $(n+q-R-T-E)_+$ columns divisible by $p^2$. By §1 we can take
$$
                          c=(n-R-T-E)_+ .
$$

## 3. A dimension bound uniform in the slope

Keep $p>2\ell$ and let $s=(p-1)/2$. Form a linear combination of
the $2n$ rows over $\mathbb F_p$. Its two components $(P,D)$ are
as in [§1 of the rank proof](rank.md). In this section use
$$
              Q=t(1-t^2)^sP
$$
for the polynomial of [(10)](digits.md), independently of the
difference factor in the rank proof. Since $s\ge\ell$, the
allowable pairs $(Q,D)$ are exactly those with the following
supports and orders.
$$
 \begin{array}{c|c|cc}
      &\text{support}&\text{order at }1&\text{order at }-1\\ \hline
 Q &[A+1,H+p)&s+6N&s-8N\\
 D &[A,H)&6N&0
 \end{array}
$$
The orders are lower bounds. This equivalence follows by dividing
out the indicated factors and using $2s=p-1$.
Temporarily allow $Q$ to start at $A$ and postpone all the orders.

For each residue $0\le a<p$ let
$$
 \sigma_a=(i_a,j_a,b_a,l_a)=
 \left(
 \left\lceil\frac{A-a}p\right\rceil,\quad
 \left\lceil\frac{H-a}p\right\rceil,\quad
 \left\lceil\frac{b-a}p\right\rceil,\quad
 \left\lceil\frac{L-a}p\right\rceil
 \right).
$$
In $Q=\sum_a t^a Q_a(t^p)$ and $D=\sum_a t^a D_a(t^p)$, the
coefficient slots in $Q_a$ have indices $i_a,\ldots,j_a$ and
those in $D_a$ have indices $i_a,\ldots,j_a-1$. Introduce two
scalars $u_a,v_a$. Impose that the expressions on the right
of [(10)](digits.md) at $pJ+a$ equal $u_a,v_a$ respectively for all
$b_a\le J<l_a$. These are local equations in the indicated slots
and scalars. Their coefficients at fixed $J$ and slot index are
independent of $a$. In particular the sign $(-1)^s$ is common to
all residues. While the orders are postponed we use just these
linear expressions. They give the actual row evaluations once
the orders and support are restored.

Write
$$
          d(\sigma_a)=2(j_a-i_a)+3-2(l_a-b_a).
$$
The dimension of local solutions is at least $d(\sigma_a)$ by
counting variables and equations, even if the label interval
is empty. Define the five local outputs in the order given by
$$
         (u_a,v_a,Q_a(1),D_a(1),Q_a(-1)).
$$
For each coordinate form its generating polynomial in $t$, using
the output as the coefficient at $t^a$. Impose orders
$$
                 m=(p-q,p-q,s+6N,6N,s-8N)
 \tag{A3}
$$
at $1$ for the first four and at $-1$ for the last. All are at
most $p$. The last three conditions restore the orders in the
table, because $t^p\equiv\pm1\bmod(t\mp1)^p$. The first two make
the $q$th differences vanish. In fact
$\sum_a u_a t^a=(1-t)^{p-q}U(t)$ with $\deg U<q$ has the same
first $p$ coefficients as $U(t)/(1-t)^q$. Thus $u_a$ agrees with
a polynomial of degree $<q$ in $a$, by the coefficient formulas
$\binom{a-i+q-1}{q-1}$ for $0\le i<q$. For $a<i$ these are zero,
and $(q-1)!$ is a unit since $q<p$. This gives the same polynomial
on all integer labels reduced modulo $p$. The argument for $v_a$
is identical. The auxiliary scalars are unique once $Q,D$ are
fixed, since the labels include $q$ consecutive integers distinct
modulo $p$. Finally impose $[t^A]Q=0$ at cost at most one.
The resulting space therefore injects into the left kernel.

**Coordinate constraints.** Sort the five orders as
$m_{(1)}\ge\cdots\ge m_{(5)}$. For $0\le f\le5$, set the $f$
outputs with largest orders to zero in every residue. Impose the
remaining orders globally by Taylor coefficients. This gives
$$
 \nu\ \ge\ \sum_{a=0}^{p-1}(d(\sigma_a)-f)_+
                    -\sum_{j>f}m_{(j)}-1 .
 \tag{A4}
$$

**One common line.** Say that $\sigma=(i,j,b',l')$ contains
$\sigma_*=(i_*,j_*,b_*,l_*)$ if
$$
           i\le i_*,\qquad j\ge j_*,\qquad
           b'\ge b_*,\qquad l'\le l_* .
$$
Choose any occurring $\sigma_*$ with $d(\sigma_*)>0$ and take
a nonzero local solution there. For $f=2,3,4$ choose a line in
$\mathbb F_p^f$ containing the first $f$ outputs of this solution,
allowing any line if that projection is zero. Require the first
$f$ outputs to belong to this same line in **every** residue.
This costs at most $f-1$ conditions in each. In each containing
system the chosen solution itself extends by zero in the new
slots, since the equations are a subset of the old ones and the
two scalars are copied unchanged. Its outputs are unchanged too.
Consequently at least one dimension survives there, irrespective
of the count $d(\sigma_a)-f+1$.

The first $f$ generating polynomials are constant multiples of
one polynomial. All their orders are at $1$, so imposing their
maximum order, $p-q$, on this polynomial suffices. Impose the
other orders as before, using (A3) in its original order. We obtain
$$
 \nu\ \ge\
 \sum_{a=0}^{p-1}\max\{0,d(\sigma_a)-f+1,
                    {\bf1}_{\sigma_a\text{ contains }\sigma_*}\}
          -(p-q)-\sum_{j>f}m_j-1 .
 \tag{A5}
$$
This is the extra saving. Only the existence of a local solution
and the common coefficients of (10) are used.

## 4. Summation and exact cost

Set $z=p/N$. For $16<z\le83$, let $a(z),c(z)$ be the two bounds
from §2, divided by $N$. Equivalently,
$$
 a(z)=
 \begin{cases}
 0& z\le67/2,\\
 2z-67&67/2\le z\le37,\\
 7&37\le z\le83/2,\\
 2z-76&83/2\le z\le56,\\
 z-20&56\le z\le65,\\
 2z-85&65\le z\le74,\\
 63&74\le z,
 \end{cases}
 \qquad c(z)=(\min(2z-85,z-20))_+ .
$$
Let $F(z)$ be the maximum of $a(z)$ and the following normalized
forms of (A4) and (A5). Omit the terminal $-1$, use
$$
          (z-2,z-2,z/2+6,6,z/2-8)
$$
as the orders, and replace the sum over residues by the integral
on $0\le u<z$ with the four ceilings formed using $(18,83,9,74)$
in place of $(A,H,b,L)$ and $(u,z)$ in place of $(a,p)$. The
allowed $\sigma_*$ are those on intervals of positive length.
At $z=p/N$ the four ceilings are constant on each half-open
interval $[a/N,(a+1)/N)$, so the integral reproduces the normalized
sum exactly. The change $s\mapsto p/2$ and restoring the terminal
$-1$ cost only $O(1)$ in the powers, uniformly. Thus §1 gives a
loss bounded by
$$
              N(126-c(z)-F(z))+O(1) .
$$
On $10<z<16$ use $c=0$ and the bound from [the unfiltered argument](raw.md) with both endpoint evaluations at $1$ imposed on each residue. The normalized formula is
$$
 F(z)=\left(\int_0^z(2(j-i)-1-2(l'-b'))_+\,du-(6-z/2)_+\right)_+ ,
$$
where $(i,j,b',l')$ is the same ceiling tuple. Indeed the pole order is reduced to $s$ for this subspace. The $O(1)$ error per prime still suffices. On $z\le10$ take $c=F=0$. The computation below also verifies
$0\le c+F\le126$ on the open pieces. At subdivision endpoints we may simply charge $2n$ powers,
for $O(N\log N)$ total in the log of the product.

The [exact replay](arithmetic.py) computes the upper envelope of
the affine functions on each interval and finds
$$
 I=\int_{10}^{83}(c(z)+F(z))\,dz
 =\frac{233447}{15015}+\frac{22383593}{6720}
 =\frac{153133067}{45760}.
$$
For the subdivision take the displayed breaks of $a,c$, the
additional cuts at $12,16,28$ and all positive differences between
members of $\{0,9,18,74,83\}$ divided by positive integers in
range. These include every change in the order of the remainders
of $9,18,74,83$ modulo $z$, including crossings of zero. Between
cuts, the successive widths in $u$ are affine and the quadruples
of ceilings in their interiors are fixed. The index sets in
(A4)–(A5) are fixed as well, and the normalized right sides are
affine. Two interior evaluations determine each line. The script
splits at all crossings, integrates the maximum and coalesces
equal adjacent pieces. There are ten pieces below $16$ and 22 above it.

By the [prime number theorem][pnt],
$\sum_{p\le x}\log p=x+o(x)$. Differencing and step-function
approximation on this fixed interval yield the odd-prime
logarithmic cost at most
$$
        (2\cdot63\cdot83-I+o(1))N^2
           =\left(\frac{325425013}{45760}+o(1)\right)N^2 .
$$
The uniform $O(1)$ errors per prime cost $O(N)$ in the log.
Taking the product of the indicated prime powers gives a
common multiplier for all minors at all integer $x$. Their degrees
are at most $n$, so a further factor $n!$ clears all coefficients
by integer finite differences and expansion in the binomial
basis. Its logarithm is $o(n^2)$. Including the dyadic cost gives
(A1). For the numerical bound the script uses the positive series
for $2\operatorname{atanh}(1/3)$ with a geometric tail bound.

[prior]: https://github.com/alephnan/CatalanTranscendence/blob/ef66fb329633ebda0e82a0d88c40652ea08838f9/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/arithmetic.md
[pnt]: https://math.mit.edu/~drew/PrimeGapsOberwolfach1.pdf#page=3
