# Two lattices of short Catalan forms and their products

## 1. Rate check and theorem

Let $G=L(2,\chi_{-4})$ with the odd primitive character modulo four.
For a fixed rational $r$ consider the number
$$
                        \theta_r=G^2-rG .
$$
If this number is irrational for **every** rational $r$, then $G$
cannot have degree two. We construct small matrix products with
coefficients in this two-dimensional formal space. The integer
coefficients might all vanish. Even for a nonzero pair of coefficients
we do not know the sign or strict nonvanishing of the resulting
real number. Rung attained **none**.

Use $N=1,2,\ldots$, $n=58N$, the design in §2 and real and arithmetic
constants per $N^2$. The criterion for two exponentially small families
is positive decay of a weighted volume after primitive normalization.
For a rectangular matrix of products we need enough left after imposing
the linear coefficient on every pair. With natural logarithms set
$$
 \begin{aligned}
 D&=2.20330\cdot58^2=7411.9012,\qquad R=418>7.2\cdot58,\\
 \Lambda&=24733/4+(14009/8)\log2-395/24<7380.580,\\
 \eta&=31.3<D-\Lambda,\quad \delta_0=1/15,\quad
 \delta=1/16,\quad m=\lfloor N/64\rfloor .
 \end{aligned}                                                     \tag{1}
$$
The conditions are
$$
  D>\Lambda,\qquad
  \frac{\eta-58\delta_0-2R/64}{R-\delta_0}>2/64,\qquad
  \delta_0>\delta .
$$
The middle left side exceeds $0.0343$. Here $2R/64$ pays for one
constraint for each of $m$ vectors when selecting the second family.
The right side allows both that constraint and a **second independent
one** in the rank test. No bound on a scalar pencil alone is used as
a bound for a set of independently chosen columns.

**Three controls.** The table uses the actual integer $m$ and
$\eta$, with
$J=(\eta-58\delta_0)N^2-2RNm$.
The last two columns test the margin for the rank lemma and the
loss from a grid of integer linear combinations, omitting lower order
terms in the determinant and volume estimates. These are rate
calculations and give no effective starting index.

| $N$ | $m$ | $J/N^2$ | $J/((R-\delta_0)N)-2m-24$ | $(\delta_0-\delta)N-\log(2n(2m)(2m+1))$ |
| ---: | ---: | ---: | ---: | ---: |
| 32768 | 512 | 14.37083 | 78.743 | 107.519 |
| 65536 | 1024 | 14.37083 | 181.486 | 241.973 |
| 131072 | 2048 | 14.37083 | 386.972 | 512.960 |

**Theorem (proved here).** Write the rational pencil of §2 as
$B+XA$ and take the saturated integer lattices
$$
 \mathcal K=\{(u,v)\in\mathbb Z^n\times\mathbb Z^n:Bu+Av=0\},
 \qquad
 \mathcal L=\mathrm{rowspan}_{\mathbb Q}[B\ A]\cap\mathbb Z^{2n}.
$$
Use $w=(u,v)$ for column pairs and $z=(b',a)$ for row pairs. Vectors
appearing in dot products are identified with their coefficient arrays.
For $s\in\mathbb C$ put
$$
 S_r(z,w)=2a\cdot v-r a\cdot u,\qquad
 T_s(z,w)=b'\cdot v+s a\cdot u.                                    \tag{2}
$$

For every fixed $r\in\mathbb Q$ and all sufficiently large $N$ there
are $m$ pairs $w_j\in\mathcal K$ and $m$ pairs $z_i\in\mathcal L$
satisfying the following properties.

1. The $u_j$ are independent and so are the $a_i$. At Euclidean norms
   the simultaneous estimates are
   $$
      \|u_j\|,\|a_i\|\le e^{(R-\delta)N},\qquad
      \|v_j-Gu_j\|,\|b'_i+Ga_i\|\le e^{-\delta N}.
   $$
2. For every $i,j$, $S_r(z_i,w_j)=0$. Set
   $p_{ij}=b'_i\cdot v_j$ and $q_{ij}=a_i\cdot u_j$. Then
   $$
     (b'_i+Ga_i)\cdot(v_j-Gu_j)=p_{ij}-\theta_r q_{ij},
        \qquad |p_{ij}-\theta_r q_{ij}|\le e^{-N/8}.                 \tag{3}
   $$
   Both coefficients are integral, of size at most
   $O(e^{(2R-2\delta)N})$.
3. Simultaneously for every **complex** $s$, the $2m$ functionals
   $S_r(\,\cdot\,,w_j),T_s(\,\cdot\,,w_j)$ are independent on
   $\mathcal L\otimes\mathbb C$. The corresponding $2m$ functionals
   $S_r(z_i,\,\cdot\,),T_s(z_i,\,\cdot\,)$ are independent on
   $\mathcal K\otimes\mathbb C$.

If $G^2-rG+s=0$ for fixed rationals $r,s$, **all** the $T_s(z_i,w_j)$
vanish for these families, eventually. Thus one can test a possible
trace and norm by studying a second system on a short subspace in
either lattice. Item 3 says none of the second equations are redundant
on the ambient space after imposing the first ones. It gives no
independence on the selected short subspace itself.

**Decision.** Proceed with the volume and rank proofs. A nonzero
product in (3) at arbitrarily large indices for each fixed $r$ would
suffice for M3. We also obtain the short vectors on each side without
any algebraicity assumption or conditional analytic estimate.
The [comparison and review record](scope.md) distinguishes this
from the earlier kernel and shift proposals.

## 2. The mixed moments

Use Litsey's v7 design
$$
 (b,q,g,h)=(9,3,5,3)N,\quad
 L=n+b+q,\quad C=L+g,\quad H=C+h,\quad A_0=b+q+2g .
$$
Here $L,C,H,A_0$ are $70,75,78,22$ times $N$ respectively.
Let $c_k=[t^k]\,(1-t^2)^{-1/2}$, zero also at negative indices.
In the row variable $t$, take polynomials $(P,D_*)$ of degrees
$<H$, divisible by $(1-t)^h$, of orders at zero at least $A_0,A_0+1$,
respectively, such that
$$
     D_*\equiv tP/\sqrt{1-t^2}\pmod {t^L}.                            \tag{4}
$$
Use the following split basis.
* For $A_0\le i<C$, take $P=t^i(1-t)^h$,
  $D_*=(1-t)^h[t^{i+1}/\sqrt{1-t^2}]_{<L}$.
* For $L\le i<C$, take $P=0$, $D_*=t^i(1-t)^h$.

Here brackets with subscript $<L$ mean truncation below degree $L$.
Divide by $(1-t)^h$ to see that the first polynomial is free with
$53N$ coefficients, that (4) fixes the low second coefficients and
that the remaining $5N$ are free. This works over characteristic
zero and at every odd prime.

Use $\phi_j(x)=x^{b+j}(1-x)^q$, $0\le j<n$. On each row define
$$
 \begin{aligned}
  M_j&=\int_{-1}^1\int_0^1
       \left(\frac{|t|P(t)}{\sqrt{1-t^2}}-\frac32{\bf1}_{t>0}D_*(t)\right)
       \frac{\phi_j(x)}{1-tx}\,dx\,dt,\\
  A_j&=4[t^0]\frac{P(1/t)\phi_j(t)}{\sqrt{1-t^2}},\qquad
  B_j=M_j-GA_j .
 \end{aligned}                                                       \tag{5}
$$
These are row entries of $n$ by $n$ matrices. Both $B,A$ are rational
by the [arithmetic calculation](arithmetic.md). That proof uses raw
columns $x^j$ for $b\le j<L$ and the integral column filter given by
the coefficients of $(1-x)^q$.

The matrix $[B\ A]$ has row rank $n$. On the first $n-g$ rows the
slope entries are
$4(-1)^h[t^{i+h-b-j}]\,(1-t)^{h+q}/\sqrt{1-t^2}$. If coefficients $d_i$
give a dependence there, put $U=\sum d_i t^{C-1-i}$, $w=h+q$. Then
$$
 (1-t)^w U/\sqrt{1-t^2}=V+O(t^{n+w+g}),\qquad \deg V<w+g
$$
by vanishing of the consecutive coefficients from $H-b-n$ to
$H-b-1$. Hence $(1-t^2)(U'V-UV')+(t-w(1+t))UV$ has order at least
$n+w+g-1$ and degree at most $n+w-1$. It vanishes. For nonzero
$U,V$ this makes the quotient of the algebraic expression by $V$
constant, impossible by its square root. If $V=0$ the order
forces $U=0$. On the last $g$ rows the slope vanishes while the
first $g$ columns of $B$ give a nonsingular matrix. After removal
of a factor $-3/2$ in every row it is the moment matrix of the
kernel $(1-tx)^{-1}$ on $[0,1]^2$ with weights $t^L(1-t)^h$ and
$x^b(1-x)^q$. Expanding the determinant and symmetrizing separately
in both variable lists gives the integral of those weights times
two Vandermondes times the Cauchy determinant, divided by $(g!)^2$.
By the Cauchy determinant identity this product is positive almost
everywhere. Integrability follows by expanding the determinant,
since the kernel is integrable. This proves the rank assertion.

## 3. The shared volume

Let $d_N>0$ be the rational gcd of **all** $n$-minors of $[B\ A]$.
Equivalently it generates the additive subgroup of $\mathbb Q$
generated by the minors. We use two results proved in this package.

* The [joint minor calculation](arithmetic.md) gives
  $-\log d_N\le (\Lambda+o(1))N^2$.
* For any $n$-minor of $[M\ A]$ with $j$ slope columns,
  the [analytic estimate](analytic.md) gives
  $$
                  \log|\det|\le-DN^2+RNj+o(N^2) .                   \tag{6}
  $$
  This holds uniformly in the two label sets. A slope column can
  have the same index as a selected physical column. A zero
  determinant is assigned log absolute value $-\infty$.

Let $\epsilon=e^{-RN}$. Give the two lattices their Euclidean
volumes in the spans after the transformations
$$
   w\longmapsto(\epsilon u,v-Gu),\qquad
   z\longmapsto(b'+Ga,\epsilon a).
$$
Both volumes are exactly
$$
  V_N=\frac{\sqrt{\det(MM^t+\epsilon^2 AA^t)}}{d_N}
                       \le e^{-\eta N^2}                             \tag{7}
$$
eventually.

Indeed in an integral basis of $\mathcal L$ the exterior product
of the rows is the exterior product of $[B\ A]$ divided by $d_N$,
up to sign. Saturation gives a primitive exterior product by extending
the basis to a unimodular basis via integer elimination. Both products
span the same rational line. The transformed rows therefore have
exterior length as in (7) by Cauchy–Binet. To check the other volume
write $Q(u,v)=(\epsilon u,v-Gu)$. The exterior basis vector for
$\mathcal K$ is the Hodge star of that for $\mathcal L$ up to sign,
by orthogonality and primitivity. Its length after $Q$ is the
length on $\mathcal L$ after $Q^{-t}$ times $\det Q=\epsilon^n$.
This complementary-minor identity follows by pairing two exterior
$n$-vectors to their $2n$-fold product, on which $Q$ acts by its
determinant. But $\epsilon Q^{-t}$ acts exactly as the second map
on the transpose of each row. Finally (6) applied to the minors of
$[M\ \epsilon A]$ gives (7) since their number is at most $4^n$.

In particular, for **any** $0<\xi<\eta/58$ there are in each lattice
at least
$$
    \exp\{(\eta-58\xi+o(1))N^2\}                                    \tag{8}
$$
distinct pairs of transformed length at most $e^{-\xi N}$.
Integrate the count in a translate of the ball of half that radius
over a fundamental cell. Its average is the ball volume divided
by $V_N$. The logarithm of the ball volume is $-58\xi N^2+o(N^2)$
by inscribed and circumscribed cubes. Subtract a fixed member from
all points of a translate attaining at least the average.

All pairs in this set have distinct projections onto $u$ on the
kernel side and onto $a$ on the row side for large $N$. Two equal
projections force their other integral components to differ by less
than one in Euclidean norm. If a set of integral projections has size
$\exp((\tau+o(1))N^2)$ and norms at most $C_0 e^{(R-\xi)N}$ for a fixed
$C_0$, the dimension of its span is at least
$$
                  \left(\frac{\tau}{R-\xi}-o(1)\right)N .           \tag{9}
$$
Use disjoint open balls of radius $1/2$ in that span and compare with
the enclosing ball. Thus both sides already give many independent
short pairs without using any putative algebraic relation.

## 4. Products and selection

Use $\xi=\delta_0$ in (8). Choose a basis of the projected kernel
span from the projected points and lift by their corresponding pairs.
Its rational span has injective first projection and dimension
at least $((\eta-58\delta_0)/(R-\delta_0)-o(1))N$. This is greater
than $2m+24$ eventually. By the [selection lemma](algebra.md) take
$m$ integral combinations $w_j$ for which the kernel half of item 3
holds for every $s$. Each multiplier is at most $2m(2m+1)$ and
the number of basis vectors is at most $n$. In particular the first
projections are independent, since the functionals $S_r(\cdot,w_j)$
are independent and the projection is injective.

Now use the set on the row side of (8). For fixed $w_j$ the values
$S_r(z,w_j)$ have a fixed common denominator dividing that of $r$.
Their absolute values are at most $\exp((2R+o(1))N)$ by the triangle
inequality, including the polynomial factor in the selection. Taking
a common fiber for all $m$ values costs a factor at most
$\exp((2R/64+o(1))N^2)$ by counting the possibilities. Subtract
one member on that fiber. All the new row points satisfy every
$S_r(z,w_j)=0$. Their transformed norms are at most $2e^{-\delta_0N}$.
The projected points remain distinct. By (1) and (9) their rank
exceeds $2m+24$ eventually. Lift a projected basis as above. Use
the same selection lemma on this span to obtain $z_i$ for the
other half of item 3. The projections $a_i$ are independent by
the same reasoning. The strict difference $\delta_0-\delta$
absorbs the factor $2n(2m)(2m+1)$ in both norm estimates.

For these choices $b'_i\cdot u_j=-a_i\cdot v_j$ by membership
in the two complementary lattices. Hence
$$
 (b'_i+Xa_i)\cdot(v_j-Xu_j)
  = b'_i\cdot v_j + X S_r(z_i,w_j)-(X^2-rX)a_i\cdot u_j .
$$
Use $X=G$, the imposed equations and Cauchy–Schwarz. This gives (3)
with the stated integer bounds. If $\theta_r=-s$ is rational, the
left side at $G$ is in $(1/\operatorname{den}s)\mathbb Z$. The
estimate forces $p_{ij}+s q_{ij}=0$ for all $i,j$, proving the last
assertion.

## 5. Scope of the test

For any fixed $w_j$-family of the theorem, imposing $S_r$ on all
of $\mathcal L\otimes\mathbb Q$ leaves dimension $n-m$. If $s$ is
rational, adding all $T_s$ leaves exactly $n-2m$. The same assertions
hold on exchanging the two lattices. This proves a strict rank
difference at every sufficiently large scale even after the pairs
are chosen to be short. The number $m$ of selected vectors is much
smaller than $n-2m$. The rank difference alone cannot force any
one of the short rows to leave the smaller space.

A witness against a fixed quadratic would be a short pair on each
side satisfying $S_r=0$ but $T_s\ne0$ at an unbounded sequence of
indices. The test would also work with
$\|b'+Ga\|\|v-Gu\|=o(1)$ in place of the specific size bounds.
Finding these witnesses, or proving an upper bound that precludes
the simultaneous short families in the smaller spaces, remains
**open**. No claim about an individual nonzero primitive polynomial
evaluated at $G$ is used in this proof.
