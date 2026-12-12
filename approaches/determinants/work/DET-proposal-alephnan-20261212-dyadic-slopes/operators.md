# Polynomial weights on the node coordinates

Write $H(X)=H_0+XH_1$ as in [§2](proof.md#2-the-general-grid).
For the column labels $J$, let
$$
  M_J=-H_1^{-1}H_0,\qquad D_J=\operatorname{diag}(-j)_{j\in J}.
$$
Use $M_I=-(H_1^t)^{-1}H_0^t$ and $D_I=\operatorname{diag}(-i)_{i\in I}$
for the transposed pencil. Thus $M_J$ is the matrix $M$ from
[the scalar rank result](applications.md#1-scalar-polynomials-and-orbits).

## 1. Uniform nullity

**Theorem.** Fix either label set $A$. Define $\delta=0$
if the multiset of parities in $A$ contains those of
$B,B-1,\ldots,B-n+2$ with multiplicity, and $\delta=1$
otherwise. The list tested is empty for $n=1$.
For the signed grid $n=4a$ we have $\delta=0$ on both sides.

Put $D=D_A$ and take $T=M_A$ or $M_A^t$. Let $d,h\ge0$ be integers.
Over any number field, for any scalar polynomials $p_0,\ldots,p_h$
of degree at most $d$, not all zero, each of
$$
       \sum_{j=0}^h p_j(D)T^j,\qquad
       \sum_{j=0}^h T^j p_j(D)                                      \tag{25}
$$
has nullity at most
$$
                        R=(h+1+\delta)d+h.                        \tag{26}
$$
This holds at every size. The coefficients may vary with the size.
In particular there is no bound on the field degree. For $h=0$
the distinct labels already give nullity at most $d$.

The argument uses the slope separation in (6) and controls the
change of basis as well. We work with $M_J$ over $\mathbb Q_2$
until the coefficients in (25) are needed. The transposed pencil
will work by the same argument. Transposition of (25) exchanges
the two orders since $D^t=D$.

## 2. Two systems of evaluation points

Use $N=n-1$, $u_y=B-y$ for $0\le y<L$, and $x_k=k+1/2$
for $k\ge0$. The $u_y,x_k$ are the atoms in
[(7)](proof.md#3-every-taylor-valuation).
We identify a column vector $v$ with the polynomial of degree
at most $N$
$$
     \sum_{j\in J} v_j \prod_{l\in J,\ l\ne j}(z+l).
$$
Evaluation at $-j$ shows this is an isomorphism. On polynomials
$D_J$ is multiplication by $z$ modulo $\prod_{j\in J}(z+j)$.
The equation $H(\rho)v=0$ says that this polynomial pairs to
zero with every polynomial of degree at most $N$ for the
pairing $\mathcal L_{\rho-\eta}(PQ)$, since the row polynomials
from (7) also form a basis.

With $m_i=N-i$, use
$$
 \Pi_i(z)=\prod_{y<i}(z-u_y)\prod_{k<m_i}(z-x_k),
 \qquad
 Z_i(z)=2^{N-2i}\Pi_i(z)
       =2^{-i}\prod_{y<i}(z-u_y)\prod_{k<m_i}(2z-2k-1),
            \qquad 0\le i\le N .
$$
These two lists give bases. Evaluation at $u_0,\ldots,u_N$
is triangular with nonzero diagonal, since $N<L$.
Write
$$
           A_{ij}+Y B_{ij}=\mathcal L_Y(Z_i Z_j).
$$
Here $B_{ij}$ denotes a matrix entry, while the unindexed
$B$ is the number of negative labels. Define
$$
     a_i=2n-1-4N+7m_i+3f(m_i),\qquad
     b_i=2-B-i+f(i)-2f(L-1-i).
$$
Then $a_i-b_i=\lambda_i$ of (6). We have
$$
 \begin{array}{ll}
 \nu(B_{ii})=b_i,&\nu(B_{ij})\ge b_i,\quad
                                    \text{strict if }j<i,\\
 \nu(A_{ii})=a_i,&\nu(A_{ij})\ge a_i+4(i-j),\quad
                                    \text{strict if }j>i.
 \end{array}                                                        \tag{27}
$$

Indeed $Z_i(u_y)$ vanishes for $y<i$ and otherwise has valuation
$-i+f(y)-f(y-i)$. For $y\ge\max(i,j)$ the valuation of its
contribution to $B_{ij}$, less $b_i$, is by (8)
$$
  s_2(y-j)+\nu\binom yi+2\big(f(L-1-i)-f(L-1-y)\big)\ge0 .
$$
This is positive for $j<i$ and on the diagonal only $y=i$
attains equality.

Likewise $Z_i(x_k)$ vanishes for $k<m_i$ and otherwise has
valuation $-2N+3m_i+f(k)-f(k-m_i)$. For $k\ge\max(m_i,m_j)$
the atom weight has valuation $w_k-1+2n$. Subtracting
$a_i+4(i-j)$ from the valuation of the contribution to
$A_{ij}$ gives
$$
      s_2(k-m_j)+3(f(k)-f(m_i))-f(k-m_i)\ge0
$$
by integrality of $\binom k{m_i}$. This is positive when
$j>i$, and the diagonal minimum occurs only at $k=m_i$.
This proves (27).

## 3. An eigenbasis

Let $S$ be a matrix whose columns are the eigenvectors for
$M_J$ written in the $\Pi_i$ basis, in the order of (6).
They can be normalized so that
$$
             S_{rr}=1,\qquad \nu(S_{ir})\ge 2|i-r|.                \tag{28}
$$
In fact, fix $\tau=\rho_r-\eta$. In $A+\tau B$ multiply
column $j$ by $2^{g_j}$, $g_j=4\max(j-r,0)$, and divide
row $i$ by $2^{g_i+\min(a_i,b_i+\lambda_r)}$.
The two contributions have valuation at least, respectively,
$$
 \begin{aligned}
      &4(i-j)+g_j-g_i+(\lambda_i-\lambda_r)_+,\\
      &g_j-g_i+(\lambda_r-\lambda_i)_+ .
 \end{aligned}                                                       \tag{29}
$$
By (6) consecutive valuations drop by at least six.

* If $i<r$, the first expression is at least $2(r-i)>0$.
  The second is nonnegative, with the $B$ contribution strict
  for $j<i$ by (27), and the diagonal a unit.
* If $i>r$, the second expression is at least $2(i-r)>0$.
  The first is nonnegative, with the $A$ contribution strict
  for $j>i$ by (27), and the diagonal a unit.
* If $i=r$, both contributions are integral. For $j<r$ the
  first bound is strict and the second contribution is strict
  by (27). For $j>r$ the roles reverse.

After removing row and column $r$, the reduction modulo two
therefore consists of an upper and a lower triangular block
with unit diagonals and zero cross blocks. The cross blocks
vanish by $g_j>0$ for $i<r<j$, and by
$4(i-j)-g_i>0$ for $j<r<i$.
This minor is invertible over $\mathbb Z_2$, including the
empty case. The full matrix is singular. Setting coordinate
$r$ equal to one and solving the other rows gives an integral
kernel vector $v$, since the remaining row must then vanish too.
In the $Z_i$ basis its unscaled coordinates are $2^{g_i}v_i$.
Passing to the monic basis and normalizing at $r$ gives
$2^{g_i-2(i-r)}v_i$, which proves (28).

## 4. A bidiagonal reduction

Use the scaled polynomial basis
$$
  \Phi_i=2^{N-i}\Pi_i,\qquad
  \bar\Phi_i=\prod_{y<i}(z-u_y)\quad\text{over }\mathbb F_2 .
$$
The bar denotes reduction modulo two. The $\Phi_i$ have
integral coefficients and their reductions are monic of
degrees $0,\ldots,N$. They form a basis over $\mathbb Z_2$.
Multiplication by $z$ modulo the monic $Q_J=\prod_{j\in J}(z+j)$
is integral in this basis. In reduction column $i<N$ of
$D_J$ has entry $u_i$ on the diagonal, a one immediately
below it and zeros elsewhere, since
$z\bar\Phi_i=u_i\bar\Phi_i+\bar\Phi_{i+1}$.

For $A=J$, the condition $\delta=0$ is precisely
$\bar\Phi_N\mid\bar Q_J$. Indeed signs do not affect parity.
Then the quotient is monic linear and column $N$ in reduction
also has zeros off the diagonal. For the signed grid the
required multiset consists of $2a$ even and $2a-1$ odd
integers. The list $I$ has $2a$ of each, and $J$ has $2a$
of each for $a$ even or $2a+1$ even and $2a-1$ odd for $a$
odd. This proves the stated parity claim.

Take $K=D_J$ for $\delta=0$. Otherwise obtain $K$ by
setting the last column of $D_J$ to zero in the $\Phi_i$
basis. Thus $\operatorname{rank}(D_J-K)\le\delta$ and
$\bar K$ is lower bidiagonal with subdiagonal ones.
This argument includes $C=0$ and makes no use of a common
endpoint. In (25), for the first order, the entire change
has image in the span of $K^i\operatorname{im}(D_J-K)$
for $0\le i<d$. This follows by telescoping each difference
$D_J^l-K^l$ as
$\sum_{i=0}^{l-1}K^i(D_J-K)D_J^{l-1-i}$. For the reversed
order use the telescoping with $D_J,K$ reversed on the two
sides of the difference. The row space of the entire change
lies in the span of the rows of $(D_J-K)K^i$ for $0\le i<d$.
Both changes cost at most $\delta d$ in rank.

Multiply eigenvector $i$ from (28) by $2^{N-i}$ and let
$E=\operatorname{diag}(2^{N-i})$. Relative to the $\Phi_i$
basis the resulting eigenbasis has matrix $E^{-1}SE$.
By (28) this matrix is integral with identity reduction, since
every off-diagonal entry has valuation at least
$2|i-j|+i-j>0$. Hence $K$ in this eigenbasis is still
integral with the same lower bidiagonal reduction.

## 5. Dominant powers

Embed the coefficient field of (25) in a finite extension of
$\mathbb Q_2$ containing it and use the extended valuation,
normalized at two. Replace $D_J$ by $K$ as above and expand
the powers in $M_J-\eta I_n$. The new coefficient polynomials
$q_j$ still have degree at most $d$ and are not all zero,
since this is just a translation. Let $c_j$ be the minimum
valuation of their coefficients, omitting zero polynomials.

For the first order in (25), in the eigenbasis just obtained,
column $i$ has summands from $q_j(K)$ multiplied by
$(\rho_i-\eta)^j$. The minimum of
$$
                        c_j + j\lambda_i
$$
has a unique index $j$ except at at most $h$ columns.
Indeed the lower envelope of these affine functions has
at most $h$ breakpoints and the $\lambda_i$ strictly decrease.
The unique minimizers give at most $h+1$ contiguous blocks
after omitting ties. For each $j$, divide $q_j$ by one of
its coefficients of valuation $c_j$, obtaining an integral
polynomial with nonzero reduction.

In each block divide column $i$ by the product of this
coefficient and $(\rho_i-\eta)^j$ for its minimizing $j$.
Every other summand vanishes in the residue field. The reduction of the retained columns
is thus block lower triangular when restricted to the same
row indices. Within a block the entries are those of the
same nonzero reduced polynomial evaluated at the lower
bidiagonal matrix. If its degree is $l$, the $l$-th lower
diagonal is its nonzero leading coefficient, with all entries
farther down zero. On a block of size $s$ this gives rank at
least $\max(0,s-l)$ by taking the first $s-l$ columns and
last $s-l$ rows when $s>l$. A principal interval restriction
of a polynomial of a lower triangular matrix is the polynomial
of that restriction, because every contributing index lies
between the two endpoints. The same minors can be combined
across blocks by triangularity. For the other order in (25)
apply the argument to rows, with the same lower triangular
reductions. Reduction of the integral submatrix gives a lower
bound on rank upstairs.

Losing at most $h$ ties, at most $(h+1)d$ inside the blocks
and at most $\delta d$ from the replacement by $K$ proves (26).
Swapping $I,J$ and transposing as in §1 gives the other
versions. The argument only uses the signed-grid hypotheses
in their general form in [§2 of the main proof](proof.md#2-the-general-grid).

## 6. Joint orbits from a subspace

Let $m=(d+1)(h+1)$. For either order in (25), take the
corresponding family of $m$ operators
$$
             D^a T^b\quad\text{or}\quad T^b D^a,
                   \qquad 0\le a\le d,\quad 0\le b\le h .
$$
Over a number field let $V$ have dimension $k\ge tm+R$
for a positive integer $t$. Then $t$ vectors of $V$ can be
chosen so that all $tm$ images are jointly independent.
Each vector is a combination of any given basis of $V$
with integer coefficients between zero and $m$ inclusive.

Indeed suppose previously chosen images span $W$ of
dimension $l\le(t-1)m$. Work with a vector in $V$ whose $k$
coordinates in the given basis are algebraically independent
indeterminates over the field. If its $m$ images were dependent
modulo $W$ over the rational function field, some combination
$U$ of the operators, with one coefficient normalized to one,
would map it into $W$. The nullity bound still holds for $U$.
Otherwise all minors required for the rank bound would vanish
identically and a specialization to the number field avoiding
the finitely many denominators would contradict (26).
The field generated by the combination coefficients has
transcendence degree at most $m-1$ over the number field.
Over that field the subspace of $V$ defined by $Uv\in W$
has dimension at most $R+l$. Its basis would express the
indeterminate vector using at most $R+l$ further scalars,
contradicting $k>m-1+R+l$.

Thus some minor certifying independence modulo $W$ is a
nonzero polynomial of degree at most $m$ in the new coordinates.
Interpolation on $\{0,\ldots,m\}^k$ supplies a choice and
induction gives the assertion. The input vectors have norm
at most $km$ times the largest basis norm in any fixed
archimedean norm. This controls the cost of selecting inputs.
Bounds on the sizes of all their images remain separate.

## 7. Three tests against the opposite space

For $M=M_J$ and $D=D_J$ let
$$
    \mathcal K=\{(v,u):u=Mv\},\qquad
    \mathcal L=\{(a,b):a=-M^t b\}.
$$
The two spaces annihilate one another under the ordinary
bilinear pairing. Use $v,b$ as their free coordinates.
All statements hold also for $M_I,D_I$ with labels swapped.

For each $0\le i\le d$ consider the tests
$$
                a^tD^i u,\qquad a^t D^i v,\qquad b^t D^i v .          \tag{30}
$$
Every nontrivial scalar combination over a number field, as a
map from either space into the dual of the other, has nullity
at most
$$
                       R_*=(6+\delta)d+2.                            \tag{31}
$$
Indeed write the combination as
$$
              b^t\big(-M F(D) M-M G_0(D)+H_*(D)\big)v
$$
for polynomials of degrees at most $d$, not all zero.
The divided differences of (2) give
$$
 D_I H(X)-H(X)D_J
       ={\bf1} T_J(X)^t-T_I(X){\bf1}^t ,
$$
where $T_A(X)=(T_i)_{i\in A}$. This identity holds on the
common diagonal too. Using $H_1 M=-H_0$ gives
$$
 H_1 [D,M]
       =(H_1 D_J-D_I H_1)M+(H_0 D_J-D_I H_0)
$$
with $[D,M]=DM-MD$. The image of $H_1[D,M]$ is contained in the span of
$\mathbf1$ and the two coefficient vectors of $T_I(X)$.
Therefore $[D,M]$ has rank at most three. For $0\le i\le d$
the image of $[D^i,M]$ is contained in the sum of
$D^l\operatorname{im}[D,M]$ for $0\le l<d$, by telescoping.
Moving $M$ past both coefficient polynomials on its right
costs at most $3d$ in total. Apply (26) for $h=2$ to
$-F(D)M^2-G_0(D)M+H_*(D)$. This gives (31) on the kernel
side, and equality of ranks under transposition gives the
row side.

For $m_*=3(d+1)$, a subspace of either space of dimension
at least $tm_*+R_*$ thus contains $t$ vectors on which all
$tm_*$ tests are jointly independent as functionals on the
**full** opposite space. Coefficients in any prescribed basis
can be taken from $\{0,\ldots,m_*\}$ by the proof in §6.
A restriction on the opposite space can destroy this independence.

If needed, one may first impose at most $3d$ linear equations
on the starting space to ensure that $D^i$ applied to both
coordinates stays in that space's ambient graph for all
$0\le i\le d$. On $\mathcal K$ use $[D,M]D^l v=0$ for
$0\le l<d$ and telescope. On $\mathcal L$ use $M^t$ and $b$
in place of $M$ and $v$. For integral coordinates these
multiplications preserve integrality, and multiply the
maximum norm by at most $(2n)^d$.
