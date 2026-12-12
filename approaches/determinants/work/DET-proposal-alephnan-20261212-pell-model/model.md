# A rational pencil at a real quadratic irrational

## 1. Rate check

Fix a real quadratic irrational $\alpha$. We construct $n$ by $n$
rational matrices $B,A$ at every sufficiently large integer $N$.
These are the matrices for the counterexample in [the main proof](proof.md).
The question is whether one can exclude such a target solely from
the [intermediate estimates](scope.md) in the companion, shift,
dual and orbit proposals. We compare inequalities in the split
normalization. We retain the entire last $5N$ rows of the Catalan
pencil, specifying them below without using any estimate on $G$.

The volume method needs the log decay of mixed determinants to exceed
the log cost of making them integral and then primitive. Use
$$
 \begin{aligned}
 &n=58N,\quad m=53N,\quad g=5N,\quad \beta=103\log 2,\quad
 \gamma=181\log 2,\\
 &D=53(\beta+\gamma-58)+179\log2,\quad \Lambda=53\gamma+710,
                         \qquad M=B+\alpha A.
 \end{aligned}
$$
For integers $k\ge0$ with $k=o(N)$ let $d_k$ be the positive
rational gcd of the nonzero
size $n-k$ minors of $[B\ A]$. Choose any $n-k$ rows and take
$n-k-j$ columns from $M$ and $j$ from $A$ independently, allowing
overlapping labels across the two pools. We prove uniformly for the
resulting square matrix $Y$ that
$$
       -\log d_k\le(\Lambda+o(1))N^2,\qquad
       \log|\det Y|\le-DN^2+2\beta Nj+o(N^2).                    \tag{1}
$$
Use $\log0=-\infty$. A nonzero minor requires $j\le m$.
Here $D>7483$, $\Lambda<7360$, $2\beta<143$ and
$D-\Lambda>123$. All individual entries of $B,A$ are bounded
in modulus by $\exp((3.94+o(1))N)$.

This implies the numerical bounds (P) and (M1) of the
[orbit proposal][orbit], with room for its weight $\rho=418$.
It also implies the stronger numerical border requirement in
[the shift proposal, (6)][shift], translated to the split
normalization. Indeed for full row count, missing physical labels
$K$ and inserted slope labels $J$, each of size $j$, that bound is
$$
 -(6447.4755+1417\log 2)N^2+278.376313578Nj
       +\log(4/3)\left(\sum_{i\in J}i-\sum_{i\in K}i\right)+o(N^2).
$$
The parenthesis is at least $-58Nj$. Thus the slope charge here
is at least $260Nj$. No basis change is made on our matrix. For
these comparisons it suffices that $0.693146<\log 2<0.693148$
and $\log(4/3)<0.3$, for instance by the series for
$2\operatorname{arctanh}(x)$ at $x=1/3,1/7$ through degree 13
with the geometric tail bound.

**Three controls.** For $\alpha=\sqrt2$ these are lower bounds on
decay, upper bounds on cost and resulting lower bounds on net
decay at $k=j=0$, divided by $N^2$ and rounded for display. The
cost uses a common multiplier before content removal. Making a
nonzero determinant polynomial primitive with positive leading
coefficient can only decrease it. The [replay](replay.py) also
checks a degree-53 condition at each prime.

| $N$ | Decay | Cost | Margin |
| ---: | ---: | ---: | ---: |
| 1181 | 7483.290 | 7359.805 | 123.485 |
| 1187 | 7483.909 | 7359.797 | 124.112 |
| 1531 | 7487.132 | 7359.739 | 127.393 |

The small value alone cannot exclude degree two. The second
conjugate contributes to the norm, and the product test in the main
proof needs nonvanishing as well.

## 2. Construction and the pure rows

Let $P$ project onto the first $m$ coordinates of $n$, with indices
starting at zero. Put $Q=2^{103N}$, $W=2^{181N}$,
$L=\operatorname{lcm}(1,\ldots,n)$ and
$J_*=\operatorname{lcm}(1,\ldots,78N)$. Define the skew matrix
$$
 H_{ij}=\begin{cases}
      N/(i-j)&i-j\text{ odd},\\
      0& i-j\text{ even}
 \end{cases}
                       \qquad (0\le i,j<n).                       \tag{2}
$$
It is invertible. The even and odd indices have equal size and
the block between them is a Cauchy matrix times $N$. A linear
combination of $n/2$ simple fractions with distinct poles that
vanishes at $n/2$ other points must be zero by its numerator degree.

For a polynomial $f$ in the column variable put
$$
 \phi_f(s)=s^{9N}(1-s)^{3N}f(s),\qquad
 C_i(f)=-\frac32\int_0^1\int_0^1
 \frac{t^{70N+i}(1-t)^{3N}\phi_f(s)}{1-ts}\,ds\,dt .
$$
Write $C$ for the $g$ by $n$ matrix on $0\le i<g$ and
$f=s^j$, $0\le j<n$. These are exactly the pure $D_*$ rows in
[the orbit construction, §2][orbit]. For $a>b\ge0$,
$$
     \int_0^1\int_0^1\frac{t^a s^b}{1-ts}\,ds\,dt
      = Z(a,b)=\frac{\mathcal H_a-\mathcal H_b}{a-b},\qquad
      \mathcal H_i=\sum_{l=1}^i\frac1l.
$$
Expand geometrically and telescope by partial fractions. Expanding
the two endpoint factors in $C$ gives $70N\le a<78N$,
$9N\le b<70N$. Hence $2J_*^2 C$ is integral. The same integral
with $a=b=0$ is $\sum_{l\ge1}l^{-2}<2$, so $|C_{ij}|<3$.

The last $g$ columns $C_{\rm hi}$ are invertible, and every
nonzero real polynomial killed by $C$ has at least $g$ sign
changes in $(0,1)$. Here is a direct verification. Write
$\psi_i(s)=\int_0^1 t^{70N+i}(1-t)^{3N}/(1-ts)\,dt$. For
$k\le g$ and $0<s_1<\cdots<s_k<1$ the determinant of
$(\psi_i(s_j))_{0\le i<k,1\le j\le k}$ is positive. Indeed
expand by multilinearity and group the permutations of the $k$
integration variables. On their ordered simplex the integrand
is a positive weight times a Vandermonde determinant and
$\det(1/(1-t_i s_j))$. The latter equals the two increasing
Vandermonde products divided by $\prod_{i,j}(1-t_i s_j)$ by
the Cauchy identity, or by clearing denominators and comparing
the alternating factors. If a polynomial has $k-1<g$ sign
changes, use those points for the first $k-1$ columns and
let the last point vary. The determinant is a combination
of $\psi_0,\ldots,\psi_{k-1}$ which changes sign just at the
prescribed points. Its weighted integral against the polynomial
is nonzero. This proves the sign assertion. A polynomial
$s^m f$ with $\deg f<g$ cannot have the required number of
changes, proving invertibility.

Choose integers $a,b,c,d$ with
$$
 F=\begin{pmatrix}a&b\\c&d\end{pmatrix}
     \equiv\begin{pmatrix}N^2&0\\0&1\end{pmatrix}\pmod{N^3},
 \qquad
 |a|+|b|+|c|+|d|\le N^{O(1)}Q,\qquad
 |c-\alpha a|+|d-\alpha b|\le N^{O(1)}/Q.                         \tag{3}
$$
Then $\det F\ne0$ for $N>1$. The matrices $U=aH+bI_n$,
$V=cH+dI_n$ are invertible since $H$ is real, skew and
invertible. Put
$$
 B=\begin{pmatrix}\omega PV\\ C\end{pmatrix},\qquad
 A=\begin{pmatrix}-\omega PU\\ 0\end{pmatrix},\qquad
 \omega=\frac{L/N}{N^2 W}.                                        \tag{4}
$$
We require $B$ and the stack of $PU,C$ invertible too.
The slope $A$ has rank $m$.

Here is an elementary way to meet these conditions. By pigeonholing
the fractional parts of $0,\alpha,\ldots,Q\alpha$ and reducing
a fraction, find coprime $q,r$ with $1\le q\le Q$,
$|r-\alpha q|\le1/Q$. The minimal polynomial of $\alpha$ with
integer coefficients gives $|q\alpha-r|\gg_\alpha1/q$ by
evaluating at $r/q$ and bounding the other factor in a fixed
neighborhood of $\alpha$. Thus $q\gg_\alpha Q$. Choose $0\le t<q$
and $s$ with $qs-rt=1$. Then
$|s-\alpha t|\le(1+t|r-\alpha q|)/q\ll_\alpha Q^{-1}$.
Let $F_0$ have columns $(q,r)^t,(t,s)^t$. Take $F=F_0 Z_0$,
where the entries of $Z_0$ represent
$F_0^{-1}\operatorname{diag}(N^2,1)$ modulo $N^3$. Begin with
least nonnegative representatives and add $N^6$ to the
upper right entry. Allow the
addition of $N^3$ times any integer from 0 to $2m$ independently
in each entry. The product of the two required determinants on
the four grid variables has degree at most $2m$ and is nonzero.
Indeed the affine map to $(a,b,c,d)$ is invertible over
$\mathbb Q$ and taking $V=I_n$ or $U=I_n$ in the respective
factors uses just invertibility of $C_{\rm hi}$. Repeated univariate
interpolation gives a grid point with nonzero determinant. This
preserves (3). Since $a=O_\alpha(QN^4)$ and $b\ge qN^6$,
the extra shift gives $|a/b|=O_\alpha(N^{-2})$. On the
prime set in §3 the initial representatives with this extra
shift already work.

Let $\mathcal K,\mathcal L$ denote the saturated integral kernel
and row lattices of $[B\ A]$. Write $w=(u,v)$, $z=(b',a')$,
using column arrays. Over $\mathbb Q$ their spaces are given by
$$
 \begin{aligned}
      &C u=0,\qquad P(Vu-Uv)=0,\\
      &b'=V^tP^t y+C^t y_0,\qquad a'=-U^tP^t y
                   \qquad (y\in\mathbb Q^m,\ y_0\in\mathbb Q^g).
 \end{aligned}                                                     \tag{5}
$$
In the second line we have absorbed $\omega$ into $y$. In particular
$w=(Ux,Vx)$ belongs to the kernel whenever $CUx=0$,
since $U,V$ commute.

## 3. Prime reduction and spectrum

Take $N=p>78$ prime. Then $L/N$ is a $p$-unit and $H$ is
$p$-integral. The matrices $p^2 B,A$ are integral at $p$, by
(3)–(4) and §2. To compute the lower block, note
$$
 p\mathcal H_a\equiv\mathcal H_{\lfloor a/p\rfloor}\pmod p
                   \qquad (a<78p).
$$
In each endpoint factor use
$(1-t)^{3p}\equiv(1-t^p)^3\bmod p$, since each $p^2 Z(a,b)$
is integral. A contribution of $p^2 Z(a,b)$ survives only
when $a\equiv b\bmod p$, and then reduces to
$Z(\lfloor a/p\rfloor,\lfloor b/p\rfloor)$.
Thus $p^2 C$ reduces, grouped by residue, to $p$ copies of the
same 5 by 58 rational matrix reduced modulo $p$,
$$
 C^0_{ij}=-\tfrac32\sum_{a,b=0}^3
      (-1)^{a+b}\binom3a\binom3b Z(70+i+a,9+j+b).
$$
This is $C$ at $N=1$. Its last five columns are invertible over
$\mathbb Q$ by §2, hence modulo all sufficiently large primes.
The upper block of $p^2 B$ reduces to a unit times $P$. So $p^2 B$
is invertible over $\mathbb Z_p$ for all sufficiently large
primes, and $B$ is invertible with any choice in (3).

Write $P_0$ for projection onto the first 53 of 58 coordinates.
Define $S_0$ by $P_0 S_0=I_{53}$ and $C^0 S_0=0$.
Let $H^0$ be (2) at $N=1$. Modulo $p$, $H$ has entries supported
on equal residues and gives $H^0$ on each such block, because
$p$ is odd. Since $V\equiv I_n$ and $U/p^2\equiv H\bmod p$,
$$
      R=-(p^2 B)^{-1}A\quad\text{reduces to }p\text{ copies of }
                   S_0P_0 H^0 .                                    \tag{6}
$$
Indeed on each block the output of the reduction has prescribed
first 53 entries $P_0 H^0 x$ and belongs to the kernel of $C^0$.

**Finite certificate.** The characteristic polynomial of
$P_0 H^0 S_0$ is irreducible modulo 1181. In [replay.py](replay.py)
the function `coarse` constructs the matrix by reducing the last
five columns of $C^0$ to the identity and subtracting the indicated
correction from the leading block of $H^0$. The scalar $-3/2$
cancels. Put $D_0=P_0 H^0 S_0$. The function `charpoly`
reduces $e_0,D_0 e_0,\ldots,D_0^{53} e_0$ in that order with
the same operations on the formal monomials. The first 53 are
independent by the checked pivots. Thus the last relation is the
monic characteristic polynomial. The code tests every field
element to exclude roots. Repeated Frobenius, by substitution of
$X^p$ modulo this polynomial, gives $X^{p^{53}}\equiv X$.
Every irreducible factor therefore has degree dividing 53, so
there is just one factor of degree 53. The full residue
coefficients are in [output.txt](output.txt).

In particular the characteristic polynomial $h$ over $\mathbb Q$
is irreducible by reduction at 1181. In the transitive Galois
group on its roots, the order is divisible by 53, so some element
is a 53-cycle. Its centralizer in the symmetric group has order
53. By [Chebotarev, Fact 2.1 and Theorem 3.1][chebotarev], the
primes where $h$ reduces to an irreducible polynomial have
natural density at least $1/53$ among primes. Indeed the class
of that cycle alone has at least this proportion. Exclude finitely
many bad primes as above, as well as primes of ramification and
primes dividing the denominators. We call the resulting set the
**selected primes**. At such primes $D_0$ reduces to an invertible
diagonalizable matrix over an algebraic closure by separability.
On $\operatorname{im} S_0$ the operator in (6) acts by $D_0$ in
these coordinates. Its image is this subspace, which therefore
meets its kernel trivially. It follows that $\bar R$ has rank
$53p$, is diagonalizable over an algebraic closure, has 53
nonzero eigenvalues all of degree 53 and is annihilated by
$Xh(X)$. The rank upstairs is $53p$ by (4).
In addition $PU$ stacked above $C$ is invertible on this
prime set for any representatives in (3). After rescaling the
blocks by $p^{-2}$ and $p^2$ respectively, invertibility on
reduction follows from that of $P_0 H^0 S_0$.

For fixed rationals $r,\sigma$ the second map
$$
          (u,v)\longmapsto Bv+A(rv-\sigma u)
$$
on the rational kernel is invertible onto $\mathbb Q^n$ for **all**
large prime indices. Indeed $u=p^2Rv$ and the map is
$B(I_n-rp^2R+\sigma p^4R^2)$ in the free coordinate.
The factor following $B$ reduces to the identity away from the
fixed denominators. At a selected prime $B+\xi A$ is invertible
for every $\xi$ of degree at most 52 over $\mathbb Q$. Otherwise,
for $\xi\ne0$, $1/(p^2\xi)$ would be a nonzero eigenvalue of $R$.
The restriction of $R$ to its image is integral and invertible
there on the image lattice, since reduction has full rank on its
image. Explicitly a unit minor of size equal to the rank makes
the image a direct summand by elimination, and (6) acts invertibly
on its reduction. The eigenvalue would reduce to a nonzero element
over an extension of residue degree at most 52, impossible by (6).
The case $\xi=0$ uses $B$ itself.

## 4. Minors and volumes

By the prime number theorem in the form $\psi(x)\sim x$
([analytic number theory, §§5, 8][pnt]), the log of
$L_k=\operatorname{lcm}(1,\ldots,k)$ is $k+o(k)$, since it
equals $\sum_{\ell^e\le k}\log\ell$ over prime powers.
In particular $\log L=58N+o(N)$ and $\log J_*=78N+o(N)$.
Both $(L/N)H$ and $L/N$ are integral. In particular every
entry of $A$ belongs to $\mathbb Z[1/2]$, since $N^2$ divides
$a,b$. In pure row $i$, the exponents in $Z(a,b)$ satisfy
$a\le73N+i$, $0<a-b\le64N+i$. Thus all minors of $[B\ A]$
are cleared simultaneously by
$$
          (N^2 W)^m \prod_{i=0}^{g-1}2 L_{73N+i}L_{64N+i}.           \tag{7}
$$
The pure part has log $(710+o(1))N^2$, by summing
$137N+2i+o(N)$ uniformly for $0\le i<5N$.
This proves (1) for $d_k$, as the rational gcd has the least
valuation at each prime among nonzero minors of the given size.
Multilinearity gives the same clearing for all coefficients of
every scalar minor of $B+XA$.

By (2)–(4) the upper entries of $M$ have modulus at most
$N^{O(1)}(L/N)/(QW)$, and those of $A$ at most
$N^{O(1)}(L/N)Q/W$. The latter bound holds for the upper part
of $B$ too and has log $(\beta+58-\gamma+o(1))N$ with
$\beta+58-\gamma<3.94$. The lower slope rows vanish.

For the physical matrix replace each lower row $C_i$ by
$\sum_{k=0}^i(-1)^k\binom ik C_k$. The row now has the same
integral with $t^{70N}(1-t)^{3N+i}$ in the first variable.
This is a triangular change of determinant $\pm1$. In a band
$rN\le i<(r+1)N$ the row entries are bounded by
$$
   3 \big(Y(70,3+r)Y(9,3)\big)^{-N},\qquad
             Y(a,b)=\frac{(a+b)^{a+b}}{a^a b^b},
$$
using the maximum of $t^a(1-t)^b$ and the integral bound in §2.
The integer comparison
$Y(9,3)^5\prod_{r=0}^4 Y(70,3+r)>2^{179}$
is checked by the replay. Thus the lower rows give log at most
$-179(\log2)N^2+o(N^2)$ in each nonzero determinant term, even
after deleting $k=o(N)$ rows.
Such a term also uses at least $m-k-j$ upper physical entries
and exactly $j$ upper slope entries. The number of terms is at
most $n^n$. To return to the original rows, use Cauchy–Binet
on the inverse row change. Its minors of size $n-k$ have absolute
value at most $k!\,2^{gk}$ by complementary minors of the original
change, and there are at most $2^n$ choices. This costs $o(N^2)$
in log and proves (1).

At a selected prime $\det(B+XA)$ has exact degree $m$ by (6) and
the rank of $A$. It is nonzero at $\alpha$ by §3. If $\Pi$ is
the primitive normalization and $a_\alpha$ is the positive leading
coefficient of the primitive minimal polynomial, then
$$
       1\le a_\alpha^m|\Pi(\alpha)\Pi(\alpha')|,
$$
where $\alpha'$ is the other root, by the nonzero integer resultant.
Thus the other value grows at least as
$\exp((D-\Lambda+o(1))N^2)$.

**Finite calculations.** At $\sqrt2$, `pell` in the replay uses
$r+q\sqrt2=(1+\sqrt2)^e$ with the largest $e$ for which $q\le Q$.
The Bézout companion and the modular multiplication use (3) and
its construction with the shifted representatives. At each of the
three primes the program checks $0<a\le3QN^3$, $0<b\le3QN^6$ and
$$
 Q|c^2-2a^2|<16N^3(a+c),\qquad Q|d^2-2b^2|<16N^6(b+d)
$$
with nonnegative entries. Consequently each upper entry of $M$
has absolute value $\le64N^4(L/N)/(QW)$. In the full determinant
the lower bound for log decay divided by $N^2$ is therefore
$$
   \big(m\log(QW/(64N^4(L/N)))-n\log n-g\log3\big)/N^2
                 +179\log2 .
$$
The table uses this bound and (7). The integer tests, including
those on the characteristic polynomial, are exact. Floating
logarithms give the displayed diagnostics only.

**Weighted volumes.** Set $\epsilon=\exp(-\rho N)$ with
$\rho\ge143$ fixed. Apply respectively
$$
  T_{\mathcal K}w=(\epsilon u,v-\alpha u),\qquad
  T_{\mathcal L}z=(b'+\alpha a',\epsilon a')
$$
to the two integral lattices, with Euclidean volume in their
spans. Each log volume is at most
$-(D-\Lambda+o(1))N^2$. To see this, the exterior product of
a basis of $\mathcal L$ is primitive in $\bigwedge^n\mathbb Z^{2n}$
since the row lattice is saturated. The product of the given
rational rows is this vector times $\pm d_0$. After transforming,
each coordinate is a minor of $[M\ \epsilon A]$ divided by
$\pm d_0$, so (1) suffices since there are at most $2^{2n}$
coordinates. The two primitive exterior vectors for the original
lattices are Hodge dual up to sign by orthogonality, saturation
and equality of the ranks. The transformed volumes coincide
because $T_{\mathcal K}=\epsilon T_{\mathcal L}^{-t}$ and
$\det T_{\mathcal L}=\epsilon^n$, by the complementary-minor
identity.

The bound holds after imposing $k=o(N)$ independent integral
constraints of height $\exp(O(N))$ on the row parameters of (4).
Indeed wedge the surviving $n-k$ rational rows by taking the
linear combination of the size $n-k$ row wedges with coefficients
the signed complementary minors of the $k$ equations. This vector
is nonzero and represents the restricted subspace, by applying
the row map to the Hodge dual of the constraint wedge. Before
transforming, division by $d_k$ makes it integral and hence an
integer multiple of the primitive exterior vector of the
restricted lattice. After transforming use (1) for each term.
The constraint minors cost $O(kN)$ in log and the number of
terms has log $O(N)$. For conditions on the pair coordinates
the same conclusion follows by contracting the primitive
wedge with the given integral forms. After transformation their
norms cost at most $\exp(O(N))$ each by the inverse maps, so the
loss is again $o(N^2)$. This last argument applies to either
lattice.

[orbit]: https://github.com/alephnan/CatalanTranscendence/blob/22c3d8c37a54bdc0ba46837869da7f03f77eb38f/approaches/determinants/work/DET-proposal-alephnan-20261212-differential-orbit/proof.md
[shift]: https://github.com/alephnan/CatalanTranscendence/blob/5741323ad203607c7d726febb290491ad4c2b8f5/approaches/determinants/work/DET-proposal-alephnan-20261212-column-shifts/proof.md
[chebotarev]: https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf#page=3
[pnt]: https://math.berkeley.edu/~ltomczak/notes/Mich2022/AnaNT_Notes.pdf#page=28
