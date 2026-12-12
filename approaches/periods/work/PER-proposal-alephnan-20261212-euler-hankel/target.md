# The value and a specialization cost at unbounded sizes

## 1. The coefficient of Catalan's constant

Use $U,\nu$ from [the trace input](inputs.md). Set $D=x\,d/dx$,
$J_N=\{0\}\cup\{2,\ldots,N\}$ and
$$
 E_N(x)=\det\left[\frac{(D+1/2)^{j+k} U(x)}{j!k!}\right]_{j,k\in J_N}.
$$
For $w$ near zero set $V(w)=e^{w/2}U(e^w)$. Then
$$
 V(0)=G,\qquad
 f(w):=V''(w)=\frac14\int
    \frac{v e^{w/2}}{1+v^2e^w}\,d\nu(v).
 \tag{1}
$$
Every derivative of $f$ at zero is rational by invariance of the
full root sums under the Galois group. The entries at $x=1$ use
$V^{(j+k)}(0)$, so the omission of index 1 leaves a rational linear form
$$
 E_N(1)=\alpha_N G+\beta_N,\qquad
 \alpha_N=\det\left[\frac{f^{(j+k-2)}(0)}{j!k!}\right]_{2\le j,k\le N}.
 \tag{2}
$$

The real analysis in [Theorem 4](real.md) proves nonvanishing of
the coefficient at every size and gives the sign. Below we investigate
the denominator separately.

## 2. The prime 23509 for $K=3$

**Theorem 3 (proved here).** Put $p=23509$. For every integer
$a\ge1$ the odd size $N=(p-1)p^{a-1}-1$ satisfies
$$
 v_p(\alpha_N)=1-N^2-2v_p(N!).
 \tag{3}
$$
The [replay](replay.py) checks the finite input concerning the
trace weights and the reductions of the pole locations. The
matrix argument below applies at every indicated size.

The weights $c_d$ in [the construction](inputs.md) are
$1,-11,111,312,-312$ as verified by [replay.py](replay.py).
The parameter $s=0$ contributes zero to $\mu$, since its cubic
is reciprocal. For $s=2,-2,-1$ and the two roots of $s^2+s-1=0$,
respectively, the three roots of each cubic have $\mu$-weights
$$
 101/2,\quad301/2,\quad111,\quad-312,\quad-312,
$$
with opposite weights at the inverse roots.

Set $p=23509$, $i_0=16441\bmod p$. Primality and
$i_0^2=-1$ are checked in the replay. Work in a splitting field
at any place over $p$, with valuation normalized by $v_p(p)=1$.
The polynomial $A$ on the 30 roots just listed (including the inverses)
is squarefree modulo $p$, by the gcd check below.
There is a root $z$ reducing to $i_0$. Indeed
$P_s(i_0)=9+s+9i_0$ in the residue field, and $-9-9i_0$
is one of the two quadratic parameters. Only $z$ and $1/z$
reduce to $\pm i_0$. Moreover
$$
 \delta=1+z^2,\qquad v_p(\delta)=1.
$$
To see this, the product of $1+v^2$ over all six roots of the
two original cubics at the quadratic parameters is
$$
 \prod_{s^2+s-1=0} ((9+s)^2+81)
 =\prod_{s^2+s-1=0}(163+17s)=23509.
$$
Exactly one factor has positive valuation. The inverse $1/z$
belongs to the inverse cubic, by squarefreeness.

### Counting the triples

Let $B$ be the monic polynomial on the 900 ordered pair products
of roots of $A$, and $C(X)=X^{30}A(i_0/X)$. The replay over
$\mathbb F_p$ gives
$$
 \deg\gcd(A,A')=0,\qquad \deg\gcd(B,C^{30})=88.
$$
For $B$ the power sum at each positive index is the square of
that for $A$, and Newton's identities are valid through index
$900<p$. A fixed pair product occurs at most 30 times, since
the first factor determines the second. Thus 88 counts all
ordered triples reducing to product $i_0$. There are already
$3\cdot30-3=87$ obtained by choosing $z$ in one place and
an inverse pair in the others, subtracting the duplicate counts
of the permutations of $(z,z,1/z)$. The last triple is
$(1/z,1/z,1/z)$. Inversion supplies the complete list for $-i_0$.

Put $m=-312$ and $S=\sum_v\mu(\{v\})^2$ over the 30 roots.
The weights of $\nu$ at $z,z^3$ are
$$
 b=\tfrac32 m(m^2-S-1),\qquad c=\tfrac12m^3.
$$
For $b$, the convolution sum for inverse pairs gives $-3mS$,
corrected by $3m^3$ for duplicates. The weights at the inverses
are opposite. The triple count proves that these four locations
exhaust the terms in (1) with positive valuation of $1+v^2$.
Modulo $p$ the values $(S,b,c)$ are $(6226,2570,1150)$.

### A basis change valid in every size

Use the functional $L(t^j)=f^{(j)}(0)$, $j\ge0$.
Put $B_i(t)=\binom ti$. Equation (2) is a Gram determinant on the
polynomials $t^i/(i+1)!$ for $1\le i\le N-1$. The $B_i$ for these
indices have zero constant term and leading coefficients $1/i!$.
Triangular change of basis gives the exact identity
$$
 (N!)^2\alpha_N=
 \det\big[L(B_i B_j)\big]_{1\le i,j\le N-1}.
 \tag{4}
$$
This accounts for factorials even when $N\ge p$.

Write $d_n=L(B_n)$. Formal substitution into (1) gives
$$
 \sum_{n\ge0}d_n X^n=f(\log(1+X))
   =\frac14\int\frac{v(1+X)^{1/2}}{1+v^2+v^2X}\,d\nu(v).
$$
The square root has coefficients integral at every odd prime, by
recursive squaring. All scales are units and all trace weights are
integral at the place. For $v=z,z^3,1/z,1/z^3$, respectively,
$\delta/(1+v^2)$ reduces to $1,1/3,-1,-1/3$, as follows from
$(1+z^6)/\delta=1-z^2+z^4$ and inversion. Every other scale has
unit $1+v^2$. In the expansion of each fraction only the constant
term of the square root can contribute modulo the place after
multiplication by $\delta^{n+1}$. Its contribution before the
weight and $1/4$ is
$v(-v^2)^n(\delta/(1+v^2))^{n+1}$.
Using the opposite weights at inverse scales therefore gives
$$
 \delta^{n+1} d_n\quad\text{integral, reducing to}\quad
 h_n=
 \begin{cases}
 0 & n\ \text{even},\\
 (i_0/2)(2570-1150\cdot3^{-n-1}) & n\ \text{odd}.
 \end{cases}
 \tag{5}
$$
The product $B_iB_j$ is an integral linear combination of the
$B_k$, $k\le i+j$, with coefficient $\binom{i+j}i$ at the top.
Indeed classify two subsets by the size of their union.
Thus $\delta^{i+j+1}L(B_iB_j)$ is integral with reduction
$$
 R_{ij}=\binom{i+j}i h_{i+j}.
 \tag{6}
$$
Multiplying row $i$ by $\delta^i$ and column $j$ by $\delta^{j+1}$
in (4) yields the exponent $N^2-1$ in (3). It remains to prove
that (6) is nonsingular.

### An antidiagonal at arbitrarily large sizes

Take $L_0=p^{a-1}$, so $N=(p-2)L_0+(L_0-1)$. Write an index as
$i=uL_0+r$, $0\le r<L_0$, and order rows and columns by the
lexicographic order on $(r,u)$, lower residue first.
The involution $i\mapsto N-i$ reverses this order since it takes
$(r,u)$ to $(L_0-1-r,p-2-u)$. It preserves the set $1,\ldots,N-1$,
including when $a=1$.

An addition with a base-$p$ carry makes $\binom{i+j}i$ vanish
modulo $p$. In the absence of carries this binomial coefficient
is a unit. Both facts follow by summing the floor differences
in the factorial valuation formula. If $j$ occurs after $N-i$
in our order, its lower residue is larger than $L_0-1-r$
or is equal and its upper digit exceeds $p-2-u$. In the first
case there is a carry into the upper digit. In the second case
the sum of the upper digits is at least $p-1$. Equality makes
$i+j=p^a-1$ even, so $h_{i+j}=0$. Greater sums cause a carry.
Thus every entry after the antidiagonal vanishes.

On the antidiagonal addition is carry-free, since the lower
residues have complementary base-$p$ digits. Also $N$ is odd
and $3^{N+1}\equiv1\pmod p$, giving
$h_N=(i_0/2)(2570-1150)\ne0$. The determinant is a unit. This
proves (3) for all $a$.

As a further check the reduced determinant has a constant residue
$$
 p^{N^2-1}(N!)^2\alpha_N\equiv h_N^{-2}=5232\pmod p.
$$
Indeed, the [replay](replay.py) verifies the lift of the parameter
$s$ and root $z$ by direct substitution,
$$
 (s,z)\equiv(440833844,161358708)\pmod{p^2},\qquad
 \delta/p\equiv17773\pmod p.
$$
The lifts are unique since the polynomial derivatives are units.
Thus replacing $\delta$ by $p$ leaves the reduction unchanged since
$p-1\mid N^2-1$.

In (6) the antidiagonal sign is $-1$ as $N\equiv3\pmod4$.
The product of $\binom Ni$ for $0\le i\le N$ reduces to $-1$.
Indeed expand $(1+X)^N$ in characteristic $p$ using
$(1+X)^{p^j}=1+X^{p^j}$. Each coefficient is the product of the
digit binomials, with upper indices $p-2$ at the top and $p-1$
at lower positions. The product over one full digit is $-1$
at the top and 1 below, from $\binom{p-2}k\equiv(-1)^k(k+1)$,
$\binom{p-1}k\equiv(-1)^k$ and $(p-1)!\equiv-1$. The top product
is repeated $p^{a-1}$ times. Dropping $i=0,N$ does not affect
the product. The remaining factor in the determinant is
$h_N^{N-1}=h_N^{-2}$ in the residue field.

### The common denominator at this prime

In the pairing with moments $V^{(j)}(0)$ the polynomial basis for
$E_N(1)$ is $1,t^2/2!,\ldots,t^N/N!$. Replace the nonconstant
elements by $t B_i(t)/(i+1)$, $1\le i\le N-1$. This triangular
change has diagonal entries one and respects the missing degree,
since $B_i(0)=0$. The moments on multiples of $t^2$ are given by
$L$ after removing that square. Thus the Schur complement gives
$$
 \frac{\beta_N}{\alpha_N}=-u^{\mathsf T} H^{-1}u,\qquad
 H_{ij}=L(B_i B_j),\qquad
 u_i=L(B_i/t)=\frac1i\sum_{k<i}(-1)^{i-1-k}d_k,
 \tag{7}
$$
where the sum starts at 0. The last identity follows from
$B_i/t=\binom{t-1}{i-1}/i$.

Put $D_0=\operatorname{diag}(\delta^i)$. On the subsequence in
(3), $\delta D_0 H D_0$ is integral with unit determinant, so
its inverse is integral too. By (5), $i\delta^i u_i$ is integral.
Substituting into (7) yields
$$
 v_p(\beta_N/\alpha_N)\ \ge\
 1-2\lfloor\log_p(N-1)\rfloor
$$
with valuation $+\infty$ at zero. In particular the least common
positive denominator $q_N$ of the rational pair has
$$
 0\le v_p(q_N)-(N^2-1+2v_p(N!))
 \le\max(0,2\lfloor\log_p(N-1)\rfloor-1).
 \tag{8}
$$
This estimates one prime in the scaling of the rational pair.
The common numerator content in a primitive integer normalization
can involve other primes.

### Finite checks outside the subsequence

**Finite certificate.** For every odd $3\le N\le513$ formula (3)
holds. Indeed $N<p$ and indices of each parity
number $l=(N-1)/2$. After ordering by parity, (6) has zero
diagonal blocks. Up to unit row and column factors and transpose,
the off-diagonal blocks are
$$
 \left[(2i+2j+3)!\,(2570-1150\cdot3^{-2i-2j-4})\right]_{0\le i,j<l}.
$$
The replay uses unpivoted elimination up to $l=256$ and checks
every diagonal pivot is nonzero. The [output](output.txt)
includes nine intermediate determinants. These finite computations
are independent of the antidiagonal proof.

## 3. An upper bound at all primes

For every fixed odd $K\ge3$ take
$$
 R_K=64\min\{m\in\mathbb Z_{>0}: m/(1+v^2)
       \text{ is an algebraic integer for all } v\in\operatorname{supp}\nu\}.
$$
The set is nonempty since each reciprocal has a rational integer
multiple integral over $\mathbb Z$ and the support is finite.
For all $N\ge1$,
$$
 q_N\mid (N!)^2\operatorname{lcm}(1,\ldots,N-1)^2 R_K^{N^2-1},
 \tag{9}
$$
with empty lcm one. At $K=3$, $v_{23509}(R_3)=1$, giving the same
quadratic cost at that prime as in (8). Indeed the support is
Galois stable and all its denominators $1+v^2$ have valuation
at most one at the chosen place by the pole calculation. Equality
occurs at $z$ since $b$ is a unit there. To see why this computes
the exponent of the minimum, form
the monic polynomial on all $m/(1+v^2)$, rational by Galois
invariance. The roots are algebraic integers exactly when the
coefficients are integers. For each prime, the coefficients are
integral at that prime exactly when the roots are integral at
one fixed extension of the valuation. Indeed use the symmetric
functions for one direction, and a root of negative valuation
would force the monic term to dominate for the other. Thus the
minimum takes at each prime the ceiling of the maximum of the
normalized valuations of $1+v^2$.

To prove (9), use the definitions of $L,d_k,B_i,H,u$ from §2
for this $K$, without choosing a prime. Formula (4) holds unchanged
and the full change of basis preceding (7) gives
$$
 (N!)^2\beta_N=\det\begin{pmatrix}0&u^{\mathsf T}\\u&H\end{pmatrix},
$$
also if $H$ is singular. The expansion of $f(\log(1+X))$ gives
$R_K^{k+1}d_k\in\mathbb Z$. In detail, all weights of $\nu/4$ have
denominators dividing 64 by the cubic convolution, and the degree
$j$ coefficient of $(1+X)^{1/2}$ has denominator dividing $4^j$
by the binomial formula
$\binom{1/2}j=(-1)^{j-1}2(\binom{2j-2}{j-1}-\binom{2j-2}j)/4^j$
for $j\ge1$. The term using this coefficient also uses
$(1+v^2)^{-(k-j+1)}$. Hence the scaled coefficient is an algebraic
integer, rational by invariance.

It follows that $R_K^{i+j+1}H_{ij}$ and $i R_K^i u_i$ are integers.
For $\alpha_N$ each determinant term has total exponent $N^2-1$.
For $\beta_N$ the terms with $u_i,u_j$ replace one pairing of
indices $i,j$ by two entries of total exponent $i+j$, saving one
power of $R_K$. Their remaining factor $ij$ divides the squared
lcm. This proves (9), with $\beta_1=0$ separately.
