# Algebraic relations among rational substitutions of the inverse tangent integral

Let $T(0)=0$ and $T'(w)=\arctan(w)/w$ on its initial branch. Termwise integration gives

$$
 T(w)=\sum_{k\ge0}\frac{(-1)^k w^{2k+1}}{(2k+1)^2}
     =\frac{\operatorname{Li}_2(iw)-\operatorname{Li}_2(-iw)}{2i}.
$$

The series converges absolutely at $w=\pm1,\pm i$. In particular $T(1)=G=L(2,\chi_{-4})$, where the character is $0$ on even integers and $+1,-1$ on $1,3\bmod 4$. The holomorphic functions below are analytic continuations of this germ.

## 1. A rank formula for any finite list

Let $K$ be the field generated over $\mathbb C(z)$ by local logarithms of nonzero complex rational functions. A claim over this field means a claim for every finite set of coefficient logarithms, on a common simply connected ordinary patch. The choice of logarithm branch changes it by a complex constant. Poles of meromorphic coefficients are allowed.

For nonconstant $R_1,\ldots,R_s\in\mathbb C(z)$ put

$$
 A_j=R_j,\qquad B_j=\frac{1+iR_j}{1-iR_j},\qquad
 Y_j=2iT(R_j),\qquad dY_j=\log B_j\,d\log A_j.
$$

Choose compatible local branches in this last equality. Let $a_j(p)=\operatorname{ord}_p A_j$ and $b_j(p)=\operatorname{ord}_p B_j$, with zeros positive, at points of $\mathbb P^1(\mathbb C)$ including infinity. Define the integer column $W_j$ by its alternating coordinates

$$
 W_j(p,q)=a_j(p)b_j(q)-a_j(q)b_j(p).
$$

Only the points over $0,\infty,i,-i$ for the listed maps need enter the matrix. The coordinate pairs can be oriented arbitrarily, once for all columns.

**Theorem 1.** For any choice of local continuations at a common ordinary point,

$$
 \operatorname{trdeg}_{K} K(T(R_1),\ldots,T(R_s))
   =\operatorname{rank}_{\mathbb Q}[W_1\ \cdots\ W_s].
$$

Every constant-coefficient kernel vector gives an affine linear relation over $K$. Once a basis of independent columns is chosen, the affine relations expressing the other functions in that basis generate the whole ideal of polynomial relations over $K$.

**Upper bound.** For a finite point $p$ put $\ell_p=\log(z-p)$. Rational factorization gives
$\log B_j=k_j+\sum_p b_j(p)\ell_p$ and $d\log A_j=\sum_q a_j(q)d\ell_q$. The sums are over finite points. The order at infinity is minus the sum of finite orders, so omitting its rows preserves the kernel. For $\lambda\in\mathbb C^s$ with $\sum_j\lambda_jW_j=0$, the matrix $M_{pq}=\sum_j\lambda_j b_j(p)a_j(q)$ is symmetric. Integration gives

$$
 \sum_j\lambda_jY_j=C+\sum_{j,q}\lambda_j k_j a_j(q)\ell_q
                 +\tfrac12\sum_{p,q}M_{pq}\ell_p\ell_q\ \in K.
 \tag{1}
$$

Constants in $K$ include all complex numbers. In particular (1) does not compute its integration constant as an arithmetic period.

**Lower bound.** For any proposed polynomial relation, include the zeros and poles of its rational logarithm arguments in the puncture set. Continue germs around a positively oriented based loop about $p$, with local coordinate $1/z$ at infinity. Write $c=2\pi i$. Its continuation operator $M_p$ adds $c a_j(p)$ to $\log A_j$ and $c b_j(p)$ to $\log B_j$. By differentiating, it sends $Y_j$ to $Y_j+c b_j(p)\log A_j+C_{jp}$ for a constant $C_{jp}$. The operators $M_pM_q$ and $M_qM_p$ differ on $Y_j$ by $c^2 W_j(p,q)$ and agree on all logarithms. Equivalently their commutator is the translation by this vector, with reversed loop convention giving its negative. The unknown path constants cancel. All coefficient germs return after this commutator, including rational expressions in logarithms.

In particular, if a constant-coefficient combination of the $Y_j$ belongs to $K$, every translation fixes it, so its coefficients annihilate every row of the divisor matrix. This proves the converse to (1).

Pick $r$ independent columns. Their rows contain $r$ independent translation vectors. Acting by integer powers of the corresponding commutators on a proposed polynomial identity gives zeros at every integer translate in these $r$ directions. Over the field of meromorphic germs, the affine substitution taking the $r$ standard directions to these vectors and the origin to the tuple of functions is invertible. The resulting polynomial vanishes at every point of $\mathbb Z^r$. Successive use of the univariate root bound forces the polynomial to be zero. This proves algebraic independence. The rank over $\mathbb C$ equals the rational rank since all matrix entries are integers. Elimination using (1) now proves the statement about the whole ideal. Changing the branch of $Y_j$ adds an element of $K$ by the same continuation formula.

## 2. A complete classification for two rational arguments

Write $B(w)=(1+iw)/(1-iw)$. For a variable $w$ let $\mathcal M$ consist of the following four Möbius maps and their negatives. Here $\epsilon$ is the sign in $W_{M\circ R}=\epsilon W_R$ for every nonconstant $R$.

| $M(w)$ | $A_{M\circ R}$ | $B_{M\circ R}$ | $\epsilon$ | $M(1)$ |
| --- | --- | --- | ---: | ---: |
| $w$ | $A_R$ | $B_R$ | $+1$ | $1$ |
| $1/w$ | $1/A_R$ | $-1/B_R$ | $+1$ | $1$ |
| $-iB(w)$ | $-iB_R$ | $i/A_R$ | $+1$ | $1$ |
| $-i/B(w)$ | $-i/B_R$ | $-i/A_R$ | $-1$ | $-1$ |

Negating $M$ inverts $B_{M\circ R}$ and reverses both signs in the last two columns.

**Theorem 2.** For any two nonconstant $R,S\in\mathbb C(z)$, the functions $T(R)$ and $T(S)$ are algebraically dependent over $K$ if and only if $S=M\circ R$ for one of these eight maps. This includes substitutions of arbitrary degree and maps that factor through a common noninvertible rational function.

**Proof.** Each $W_R$ is nonzero. The divisors $a_R=\operatorname{div}R$ and $b_R=\operatorname{div}B(R)$ have disjoint nonempty supports, the inverse images of $\{0,\infty\}$ and $\{i,-i\}$ respectively. Dependency makes $a_S\wedge b_S$ proportional to $a_R\wedge b_R$ by Theorem 1. A nonzero exterior product determines its two-dimensional plane because a vector $v$ belongs to the plane precisely when $v\wedge a_R\wedge b_R=0$. Thus the two divisor pairs span the same rational plane. Write

$$
 a_S=\alpha a_R+\beta b_R,\qquad b_S=\gamma a_R+\delta b_R,
 \quad \alpha\delta-\beta\gamma\ne0 .
$$

The corresponding equalities hold for logarithmic differentials. Indeed on the sphere one obtains $d\log f$ just by summing its finite orders times $dz/(z-p)$. Define

$$
 L(w)=\frac{d\log B(w)}{d\log w}=\frac{2iw}{1+w^2}.
$$

Division in the rational function field gives

$$
 L(S)=\frac{\gamma+\delta L(R)}{\alpha+\beta L(R)}. \tag{2}
$$

The right side is a Möbius transform of $L(R)$, and $L$ has degree two. Degrees multiply under composition, hence $\deg S=\deg R$.

Because $a_S$ and $b_S$ have disjoint supports, their coefficients on $a_R$ cannot both be nonzero, and the same holds for their coefficients on $b_R$. The invertible coefficient matrix is diagonal or antidiagonal. The positive and negative parts of each divisor $a_R,b_R$ have degree $\deg R$, and likewise for $S$. Equality of degrees therefore makes both nonzero scalars $+1$ or $-1$. Equality of divisors up to sign integrates to
$S=cR^{\pm1}$ or $S=cB(R)^{\pm1}$ with $c\ne0$. In the first case the other pair of fibers requires the map $w\mapsto cw^{\pm1}$ to preserve $\{i,-i\}$, so $c=\pm1$. In the second case the other pair requires $cB(w)^{\pm1}$ to map $\{0,\infty\}$ onto $\{i,-i\}$. Since $B(0)=1$ and $B(\infty)=-1$, this gives $c=\pm i$. Surjectivity of $R$ justifies testing all four values in its target. These are exactly the table and its negatives. Conversely each row has the claimed proportionality, so (1) gives $T(M(R))-\epsilon T(R)\in K$.

At $w=1$ take the canonical branches determined by the series at $1$ and $-1$. In every case $T(M(1))=\epsilon G$, hence the coefficient of $G$ cancels in the elementary difference. For example on the positive real axis $T(1/w)=T(w)-(\pi/2)\log w$, by differentiating and fixing the constant at $1$.

## 3. Several affine arguments, and Möbius arguments with a common marked point

**Corollary.** For a finite list of nonconstant affine functions $R_j(z)=a_jz+b_j$, take one representative of each pair of arguments equal up to sign. The corresponding $T(R_j)$ are algebraically independent over $K$.

Use the basis $f_p=[p]-[\infty]$ for finite $p$ in the space of degree-zero divisors on the sphere. For $R(z)=a(z-p)$ put $s=i/a$. Its column is

$$
 W_R=f_p\wedge f_{p+s}+f_{p-s}\wedge f_p.
$$

The unordered pairs of points occurring for different steps modulo $s\sim-s$ are disjoint. For a fixed choice of sign of $s$, split the centers into cosets of $s\mathbb Z$. In one coset let $E_k=f_{p+ks}\wedge f_{p+(k+1)s}$. The column at $p+ks$ is $E_{k-1}+E_k$. Any finite nonzero linear combination has a nonzero coefficient at the edge of largest index. Reversing the step changes the sign of the column and negates the whole affine argument. This proves full rank for the representatives and Theorem 1 gives the assertion.

More generally, suppose a finite list of Möbius arguments $R_j$ has a common point $x$ with every $R_j(x)\in\{0,\infty,i,-i\}$. Its rank equals the number of distinct classes under $S=M\circ R$, $M\in\mathcal M$. To see this, precompose every argument by a single Möbius map sending infinity to $x$. The eight target symmetries permute the four marks transitively, so postcompose each argument by a symmetry taking its value there to infinity. The resulting maps are affine. The source change permutes the divisor coordinates, and each target change only changes a column sign. The table permutes the partition $\{\{0,\infty\},\{i,-i\}\}$ and realizes all eight permutations preserving it up to exchange. It is a group since three images determine a Möbius map. Thus affine equivalence up to sign after this normalization agrees with the original eight-map equivalence, also by Theorem 2.

The [two-endpoint theorem](endpoints.md) treats arbitrary finite lists of rational arguments, including those admitting genuine mixed-argument identities.
