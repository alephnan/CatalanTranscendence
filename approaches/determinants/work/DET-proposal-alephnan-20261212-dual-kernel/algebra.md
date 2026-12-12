# Uniform independence of the two product equations

Use $A,B,\mathcal K,\mathcal L,S_r,T_s$ from the [main proof](proof.md).
A space defined over $\mathbb Q$ may be extended to $\mathbb C$ or a
larger field by using the same basis. We will need the constant
corank bound
$$
        \dim\ker(B+xA)\le 12\quad(x\in\mathbb C).                    \tag{A1}
$$
The [rank calculation](rank.md) gives a direct proof. Any absolute
bound would suffice with a change to the fixed dimension allowance.

## 1. A pencil of bilinear forms

Take a rational space $W\subset\mathcal K\otimes\mathbb Q$ with
injective projection onto $u$, or a rational space
$W\subset\mathcal L\otimes\mathbb Q$ with injective projection
onto $a$. Write $d=\dim W$. Regard $S_r$ and $T_s$ as linear maps
from $W$ into the dual of the **full opposite space**. We claim that
for $(\alpha,\beta)\ne(0,0)$ each map
$$
                          \alpha T_s+\beta S_r                     \tag{A2}
$$
has rank at least $d-24$, for every $s,\alpha,\beta\in\mathbb C$.

For $\alpha\ne0$ first use both full spaces. As a bilinear
pairing on $z,w$ the map is $z C w$, with $C$ acting on the two
components by the scalar matrix
$$
              C=\begin{pmatrix}0&\alpha\\
                       \alpha s-\beta r&2\beta\end{pmatrix}.
$$
Its right radical consists of $w\in\mathcal K\otimes\mathbb C$
for which $Cw$ also belongs to this kernel. The radical is stable
under $C$ by the quadratic characteristic identity. At any eigenvalue
$\lambda$ the eigenvectors on the ambient space have
$v=(\lambda/\alpha)u$. Those in the radical therefore have $u$ in
$\ker(B+(\lambda/\alpha)A)$. By (A1) their space has dimension at most
12. For distinct eigenvalues the two spaces exhaust the radical. For
a repeated eigenvalue, $C-\lambda$ maps the radical into its nullspace,
so rank plus nullity again gives at most 24. The left radical has
the same dimension because both full spaces have dimension $n$.
Restriction on one side cannot increase the dimension of the kernel
on that side.

For $\alpha=0$ rescale to $\beta=1$. On the right radical we have
$A(2v-r u)=0$, hence $(B+rA/2)u=0$. On the left radical
$(-ra,2a)\in\mathcal L\otimes\mathbb C$, so it equals $(cB,cA)$
for a row $c$ satisfying $c(B+rA/2)=0$. Injectivity of the indicated
projection on $W$ now bounds the kernel on either side by 12.
The same conclusions hold over algebraically closed extensions of
$\mathbb C$. For (A1), minors witnessing the rank have no common
complex root and thus have constant gcd. All the other calculations
are linear algebra.

## 2. Choosing a bounded integer grid independently of the norm

**Selection lemma.** If $d>2m+24$ and $m\ge1$, from any integral
basis vectors spanning $W$ over $\mathbb Q$ we can take $m$ linear
combinations with coefficients in $\{0,\ldots,2m(2m+1)\}$ so that
the $2m$ images under $S_r$ and $T_s$ are independent for every
complex $s$ simultaneously. Here $r$ is fixed and rational. The
input basis need not span a saturated lattice.

Write $x_1,\ldots,x_m$ for formal combinations, using $md$
algebraically independent variables in a matrix $Y$. In the algebraic
closure of $\mathbb Q(Y)$ there cannot be a dependence
$$
     \sum_{j=1}^m(\alpha_j T_s+\beta_j S_r)x_j=0                     \tag{A3}
$$
for any $s$ with the $2m$ coefficients not all zero. Indeed normalize
one nonzero coefficient to 1 and choose an index with nonzero pair.
By (A2), a nonsingular minor permits solving for at least $d-24$
coordinates of that $x_j$. The solved variables are rational
functions of the $md-(d-24)$ remaining coordinates, the $2m-1$
other coefficients and $s$. Their total number of parameters is
strictly less than $md$, contradicting algebraic independence.
The argument uses (A2) after embedding this field into an algebraically
closed extension of $\mathbb C$.

It remains to specialize without introducing a bad $s$. The maximal
minors $f_i(Y,s)$ of the image matrix have degree at most $m$ in $s$
and at most $2m$ in $Y$. By (A3) their gcd in $\mathbb Q(Y)[s]$ is a
unit. There is an identity
$$
                   \sum_i g_i(s) f_i(Y,s)=1,\qquad \deg_s g_i\le m
$$
over this field. If a nonzero constant minor occurs this is immediate.
Otherwise take a nonzero minor of maximal $s$-degree and a linear
combination avoiding its finitely many roots, possible over the
infinite coefficient field since the whole list has no common root.
Apply the ordinary two-polynomial Euclidean algorithm, or invert the
second polynomial modulo the first and divide to get the other
coefficient. This gives the displayed degree bound.

Match the coefficients of degrees $0,\ldots,2m$ in $s$ in this
identity. It is a consistent linear system over $\mathbb Q(Y)$.
Use an independent subset of its columns spanning the right side
and a nonsingular square submatrix in these columns. Its determinant
$D(Y)$ has degree at most $(2m+1)2m$ and is nonzero. By Cramer's
rule, clearing $D$ gives a polynomial identity with right side $D$
in **all** the equations, including the unused rows. One variable
at a time, interpolation shows that $D$ cannot vanish on the indicated
integer grid. At a point where it survives the minors have no common
complex zero, as required.

This use of a polynomial identity is important. Avoiding one exceptional
norm at each dimension separately would not give simultaneous
independence for every $s$ on a common choice of short vectors.
