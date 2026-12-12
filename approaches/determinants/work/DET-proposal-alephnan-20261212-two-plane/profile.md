# Coordinate divisibility for graph inputs

Here $M=-H_1^{-1}H_0$ and $D_0=\operatorname{diag}(0,\ldots,n-1)$.
We use the [pencil and valuations](local.md) and adapt the
quotient argument of [the odd-volume proposal](scope.md).
We include a proof for a fixed cutoff. Only the first 256
quotient sizes are needed.

Suppose $v,Mv,MD_0v$ have dyadic rational entries, that is,
entries in $\mathbb Z[1/2]$. At every sufficiently large $n$,
take the odd primes $n/256\le p\le2n$, omitting the possible
single prime with $3p=2n+1$. For any $1/2\le t\le1$ define
products over these primes by
$$
  E_n=\prod_{p\le2n/3}p^2\prod_{2n/3<p<n}p,\qquad
  E_n(t)=\prod_{p\le 2tn}p^2 .
$$
Then
$$
 E_n\mid v_i\quad\text{for every }i,\qquad
 E_n(t)\mid v_i\quad\text{for }i\ge tn                              \tag{P1}
$$
in $\mathbb Z[1/2]$. In particular, writing $h=1/128$, the prime
number theorem as used in (L3) gives
$$
 \log E_n=(5/3-h+o(1))n,\qquad
 \log E_n(t)=(4t-h+o(1))n .                                         \tag{P2}
$$
For fixed $1<c<2$ and $n\le n'\le cn$,
$\log\gcd(E_n(t),E_{n'}(t))\ge (4t-ch+o(1))n$ uniformly
by including the primes from $cn/256$ to $2tn$ except for
the two possible omissions. We use lower bounds only.

## 1. The short quotient range

For $p$ in the stated range, take $n$ large enough that
$p^2>2n$ and $p>1024$. Write $b=(p-1)/2$. At $X=0$, denote
by $F_m$ the matrix $H_0$ of size $m$, that is, the divided
differences of $T_i$ on $0,\ldots,m-1$ with derivatives on
the diagonal. Write $K_m$ for the same matrix made from
$W(z)=T(z)/(2z+1)+1/(2z+1)^2$. Thus
$T(z+1)=2(z+1)W(z)$. The [finite certificate](profile.py)
shows that
$$
 \det F_m\ne0\quad(2\le m\le256),\qquad
 \det K_m\ne0\quad(1\le m\le256) .                                   \tag{P3}
$$
It computes all these leading determinants modulo the prime
1000003 by ordinary elimination after exchanging rows one
and two in the $F$ case to avoid $F_1=0$. The first two
rows are included in every tested $F_m$. Primality is checked
by trial division, the values and derivatives by recurrence.
Every required denominator and pivot is a unit in this
computation. Thus the rational determinants in (P3) are units
at all sufficiently large primes, including the entire range
in (P1) for all sufficiently large $n$.

For residues $0\le r\le b<s<p$ put
$$
 L(Z)=\prod_{j=0}^b(Z-j),\qquad
 A_r=L'(r)/b!,\qquad B_s=2L(s)/b!
$$
in $\mathbb F_p$. These scalars are nonzero. We have
$$
\begin{aligned}
 p T_{mp+r}&\equiv A_r T_m,&
 p^2 T'_{mp+r}&\equiv A_r T'_m,\\
 p^2 T_{mp+s}&\equiv B_s W_m,&
 p^3 T'_{mp+s}&\equiv B_s W'_m
\end{aligned} \pmod p                                                \tag{P4}
$$
for labels present. Indeed take increments $pY$ at original
labels and $Y$ at quotient labels, $Y^2=0$. Within either half
the consecutive scalar ratios are $(2j+2)/(2j+1)$ by the product,
and the scaled additive terms vanish. At $b\to b+1$ one has
$A_b=B_{b+1}=1$ and the singular denominator equals
$p(2m+1+2Y)$, giving exactly $W_m+YW'_m$ after multiplication
by $p^2$. At $p-1\to0$ use $B_{p-1}=-A_0$ to get
$2(m+1+Y)A_0(W_m+YW'_m)=A_0(T_{m+1}+YT'_{m+1})$ after multiplying
by $p$. This proves the induction from the two zero initial
values at $X=0$.

Scale each row of $H_0$ by $p^3$ at high residues $s$ and by
$p^2$ at low residues $r$. The scaled matrix is integral by
(L3)'s entry bounds and reduces to a block lower triangular
matrix with high labels first. In fact distinct residues have
unit differences, and different low residues cost at most
one power of $p$. By (P4) the diagonal residue blocks of size
$m$ are $B_s K_m$ or $A_r F_m$, since original differences
within a residue are $p$ times the quotient differences.
All sizes are at most 256. For $p\le2n/3$ every low residue
occurs at least twice. Hence (P3) makes this matrix invertible
modulo $p$. It differs from $p^2M$ by multiplying rows by
units. Integrality of $Mv$ then gives $p^2\mid v$ as required.

## 2. Single high labels

For $p>2n/3$ the high set $B=[b+1,\min(p,n)-1]$ has one
label per occurring residue. For $x=v,D_0v$, the right side
$H_0x$ is integral in the low rows and has valuation at least
$-1$ on the high rows. The high square block times $p^3$
reduces to $-4\operatorname{diag}(B_s)$ by (P4), since
$W'_0=-4$. The coupling from high $s$ to a low label of
residue $r$, scaled by $p^2$, reduces to $B_s/(s-r)$.
If $p\ge n$, all low-low entries are integral. The low-high
block times $p^2$ has full column rank on reduction by the
Cauchy determinant, as there are at least as many low labels
as high. Hence $p^2\mid v_s$ throughout $B$, also valid if
$B$ is empty. This suffices since $i\ge tn$ and $p\le 2tn$
imply $i\in B$ here.

Now let $2n/3<p<n$. Put $l=n-p$. The low labels are the
pairs $r,r+p$ for $0\le r<l$ and singletons $A=[l,b]$
of number $k=b+1-l$. We have $2\le k\le b$ by the omission
in (P1). The high equations first give $p\mid x_s$ for $s\in B$,
by multiplication by $p^3$. The paired equations times $p^2$
give divisibility by $p$ on both members of each pair, by
$\det F_2=-4$. Eliminating the high block from the singleton
equations gives a Schur correction with at most a simple pole.
The subtraction from the right side is integral since the
multipliers are divisible by $p$. The paired columns have
at most simple poles after this elimination, hence contribute
integrally. The original singleton block is integral. Thus,
multiplying by $p$ and reducing,
$$
     C^t\operatorname{diag}(B_s)C\,x_A=0,\qquad
          C_{s,r}=1/(s-r)\quad (s\in B,\ r\in A).                   \tag{P5}
$$
Here the scalar $1/4$ from the eliminated high block was dropped.

## 3. Singleton kernel

The kernel in (P5) has dimension at most one, with both
endpoint coordinates nonzero in each nonzero element.
To see this write $s=b+1+j$, $0\le j<b$. Then
$B_s=(-1)^j\binom{b-1}j$ in the field, by the initial value
and the consecutive ratio. Also
$$
      \sum_{r\in A}\frac{y_r}{s-r}
         =\frac{P(j)}{(j+1)_k},\qquad
         (Z+1)_k=\prod_{d=1}^k(Z+d),\qquad \deg P<k .
$$
This is an invertible coefficient change by partial fractions.
For a nonzero null vector $y$, testing against all vectors
means that the first $k$ moments of
$a_jP(j)$ vanish, where
$a_j=(-1)^j/(j!(b-1-j)!(j+1)_k^2)$. Consequently
$$
 \sum_{j=0}^{b-1}\frac{a_jP(j)}{Z-j}
       =\frac{(-1)^{b-1}R(Z)}{\prod_{j=0}^{b-1}(Z-j)},\quad
 \deg R\le b-1-k,\qquad R(j)(j+1)_k^2=P(j).
$$
Here the degree follows by expansion at infinity and the
values by residues. In particular $R\ne0$, excluding $k=b$.
The polynomial
$$
 (Z+k+1)^2 R(Z+1)P(Z)-(Z+1)^2 R(Z)P(Z+1)
$$
vanishes at $0,\ldots,b-2$, and has degree at most $b-1$
by leading cancellation. It cannot vanish identically, since
that would make $R(Z)(Z+1)_k^2/P(Z)$ invariant by translation
by one. Both numerator and denominator have degree below $p$,
so every finite zero or pole would have an impossible orbit
of length $p$ over the algebraic closure. A constant quotient
would force $\deg P\ge2k$. Thus the polynomial has degree
$b-1$, requiring $\deg P=k-1$. This bounds the nullity by
one by taking linear combinations. Its values at $-1,-k-1$
are nonzero, giving $P(-1)P(-k)\ne0$. This proves the endpoint
claim.

Since both $v_A$ and $(D_0 v)_A$ reduce into this kernel, the
distinct endpoint labels imply $p\mid v_A$. Now $p\mid v$
everywhere. The high equations give $p^2\mid v_s$ on $B$
because all low couplings have at most double poles. In each
paired low equation the high contributions are consequently
integral, as are contributions from other low residues.
Invertibility of the scaled paired block yields $p^2$
divisibility on both labels of the pair. Every label at least
$n/2$ is high or paired, completing (P1).
