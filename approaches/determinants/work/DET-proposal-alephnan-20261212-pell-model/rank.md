# Boundary equations and rank in the quadratic model

This note proves properties of [the matrices](model.md) used in
[the main comparison](proof.md). We keep all definitions of
$B,A,H,U,V,P,C,R$ and the selected primes from the construction.

## 1. Operators and common boundary equations

Use column vectors as polynomials of degree $<n$ in ascending
coefficient order. Act with
$$
 X=s,\qquad E=s\frac{d}{ds},\qquad
 \mathcal T=E+9N-3NX-X^2(E+12N+1),
$$
truncating at $n$. This agrees with composing first and then
truncating since no monomial drops in degree. Let $\mathcal D_j$
be the span of the following formal differential operators over the
indicated coefficient field,
$$
 \mathcal B_j=\{X^i\mathcal T^l:i,l\ge0,\ i+2l\le j\},\qquad
 \nu_j=|\mathcal B_j|=\left\lfloor(j+2)^2/4\right\rfloor .
$$
Their leading derivative terms at each order $l$ are independent
since they have coefficients $s^i(s(1-s^2))^l$. The commutator
$[\mathcal T,X]=X-X^3$ implies
$\mathcal D_i\mathcal D_j\subset\mathcal D_{i+j}$ by reordering.
In particular words with weight 1 on $X$ and 2 on $\mathcal T$
belong to the space for their total weight.

**Boundary property.** For $0\le j<5N$ each of the two rational
spaces in (5) has a subspace of codimension at most $5j$ on which
$$
 (Ou,Ov)\in\mathcal K_{\mathbb Q},\qquad
 (O^t b',O^t a')\in\mathcal L_{\mathbb Q},\qquad O\in\mathcal D_j, \tag{8}
$$
respectively. The defining equations can be taken integral of
height $\exp(O(N))$ on kernel coordinates and on row parameters
of (4). The inclusions also hold after scalar extension.

**Commuting with $H$.** Extend (2) to every integer row index,
with input finitely supported on the integers. The bilateral
operator commutes with the shift. The commutator $EH-HE$ sends
a finitely supported array to
$i\mapsto N\sum_{a:\,i-a\ {\rm odd}}x_a$, which has period two.
Thus $(1-X^2)(EH-HE)=0$. This gives $\mathcal T H=H\mathcal T$,
and similarly for the transposes, by the entrywise transpose
identity. Every product here uses a banded operator against $H$,
so all the relevant entry sums are finite.

For simultaneous commutation $HOx=OHx$ after truncation, impose
zero on the last $j$ entries of $x$ and on the extended entries
$(Hx)_i$ for $-j\le i<0$. Indeed $Ox$ fits without loss on the
input, and the omitted negative entries of $Hx$ cannot contribute
to the output. For $H^tO^tx=O^tH^tx$ impose zero on the first
$j$ entries of $x$ and on the extended $(H^t x)_i$ for
$n\le i<n+j$. Products of weight $\le j$ move indices in
the indicated direction by at most $j$. In either orientation
the cost is at most $2j$ conditions, cleared by
$\operatorname{lcm}(1,\ldots,n+j)$.

**The pure rows.** For a polynomial $D_*$ in $t$ let $C_{D_*}(f)$
denote the integral defining $C_i$ with $D_*$ replacing
$t^{70N+i}(1-t)^{3N}$. Put
$$
 I_k(D_*)=\int_0^1t^{-k}D_*(t)\,dt,\qquad
 \mu_k(f)=\int_0^1s^k\phi_f(s)\,ds .
$$
For $J=X,\mathcal T$ respectively set
$$
 X^*D_*=D_*/t,\qquad
 \mathcal T^*D_*=(t-1/t)D_*'+D_*/t^2,\qquad
 \lambda_X=0,\quad\lambda_{\mathcal T}=1 .
$$
For ordinary untruncated polynomials of the relevant degrees,
$$
 C_{D_*}(Jf)=C_{J^*D_*}(f)+\tfrac32 I_1(D_*)\mu_{\lambda_J}(f).
                                                                    \tag{9}
$$
For $X$ use $s/(1-ts)=((1-ts)^{-1}-1)/t$. For $\mathcal T$
write $\phi_{\mathcal T f}=s((1-s^2)\phi_f'-s\phi_f)$.
After the same decomposition, the integral in $s$ of the
parenthesis alone is $\mu_1(f)$ by parts. With the kernel
$(1-ts)^{-1}$ the integral instead has integrand
$\phi_f(s)(s-t)/(1-ts)^2$ after parts. The factor $1/t$ and
integration by parts in $t$ give the displayed adjoint.
All endpoint terms vanish by the available orders, and the
integrands with squared denominators are absolutely integrable
from the factors $(1-t)^{3N},(1-s)^{3N}$.

The adjoints keep the degree $<78N$ and the endpoint order
$\ge3N$ at 1. They lower the order at zero by at most their
weight. Also
$$
 \begin{aligned}
 \mu_k(Xf)&=\mu_{k+1}(f),&
 \mu_k(\mathcal T f)&=-(k+1)\mu_k(f)+(k+2)\mu_{k+2}(f),\\
 I_k(X^*D_*)&=I_{k+1}(D_*),&
 I_k(\mathcal T^*D_*)&=(k-1)I_k(D_*)-k I_{k+2}(D_*).
 \end{aligned}
$$
These follow by integration by parts as well.

On the kernel side require the last $j$ entries of $u$ zero,
$C_i(u)=0$ for $-j\le i<0$, and $\mu_k(u)=0$ for $0\le k<j$.
Then $Cu=0$ implies $C Ou=0$. Indeed iterating (9) on a word
of weight $\le j$ kills all correction terms by the displayed
moment recursion. The final test belongs to the span of the
$C_i$ for $-j\le i<g$, and no column was truncated. On the
surviving columns the highest $s$ exponent is $<70N-j$, below
the lowest $t$ exponent. Thus the harmonic formula in model §2
still applies with denominator dividing $2J_*^2$. All binomial
expansions and single moments have height $\exp(O(N))$ after
this clearing.

On the row side let $D_*=\sum_{i<g}(y_0)_i t^{70N+i}(1-t)^{3N}$.
Require the first $j$ entries of $y_0$ zero,
$I_k(D_*)=0$ for $1\le k\le j$, and
$C_{D_*}(s^l)=0$ for $n\le l<n+j$. The exterior tests are
rational because now the lowest $t$ exponent is $\ge70N+j$,
whereas the largest $s$ exponent is $<70N+j$. They and the
single moments have the same height bound. The exterior tests
remove all truncation terms. Iterating (9) now kills the
corrections by the $I_k$ recursion, and the resulting row stays
in the span of $C$. Hence $O^t C^t y_0$ lies in this span,
written as column arrays.

To combine the two parts on the kernel side impose the $2j$
commutation conditions on $c u-a v$. Then
$V Ou-U Ov=O(Vu-Uv)$, so the upper equation in (5) is preserved
since an array supported on the last $g$ entries stays there.
On the row side impose the transposed commutation conditions
on $P^t y$. Then $O^t P^t y$ is supported on the first $m$
entries and the transposed upper row pair remains a pair of the
same kind. Scaling $y$ by the common nonzero scalar $\omega$
does not affect these separate equations. Together with the
$3j$ pure-row conditions in either orientation this proves (8).

## 2. Three tests at every index

Set $R_*=-B^{-1}A$. Its image is exactly $\ker C$, since this
contains the image and both have dimension $m$. By the choice
of the stack $PU,C$ in the construction, $R_*$ is invertible
on that image. Thus zero is a semisimple eigenvalue, also on
the transpose. For each nonzero complex eigenvalue $\lambda$,
the nullity of $R_*-\lambda I$ is at most two by
[the scalar corank bound](corank.md) at $\xi=1/\lambda$.

Use any starting subspace of the kernel with $u$ injective, or
of the row space with $a'$ injective, over $\mathbb C$.
Consider the following three functionals of the full opposite
space for each input in the starting space,
$$
             a'\cdot u,\qquad a'\cdot v,\qquad b'\cdot v.             \tag{10}
$$
Every nontrivial combination defines a linear map from the
starting space into the opposite dual, of nullity at most four.
In fact $u=R_* v$, $a'=-R_*^t b'$. Thus (10), tested against
the free opposite coordinate, acts by the matrices
$-R_*^2,-R_*,I$ or their transposes. For a nonzero polynomial
of degree $\le2$, the multiplicities of nonzero roots applied
to the graph matrix cost at most four dimensions of nullity
on its image, by factoring and adding the nullities of the
factors. The projection parallel to the zero eigenspace onto
the image is injective on the starting free coordinates, by
the stated assumption. This projection commutes with the
matrix, proving the claim also when the polynomial has a
zero root.

## 3. Prime-index rank

Let $N=p$ be a selected prime. Let $K$ be any number field of
degree at most 52. Use the two orientations
$$
    (\rho(O),R_0,v_0)=(O,R,v)\quad\text{or}\quad(O^t,R^t,b').
$$
For integers $j\ge1$ with $400j<p$, every tuple
$F_0,\ldots,F_{52}$ in $\mathcal D_j$ over $K$, not all zero,
gives a map
$$
             \sum_{h=0}^{52}\rho(F_h)R_0^h                         \tag{11}
$$
of nullity at most $1890j$ on **any** subspace of $K^n$ on which
$R_0$ is injective. This holds uniformly in the coefficient
heights and the subspace.

Work in a completion of $K$ above $p$ with uniformizer $\pi$
and residue field $k$. Write bars for reduction. Each nonzero
eigenvalue of $\bar R_0$ still has degree 53 over $k$, since
$[k:\mathbb F_p]\le52$ is coprime to 53.
Any nonzero formal operator in $\mathcal D_j$ over the algebraic
closure of $k$ has nullity at most $30j$ after truncation at
$n=58p$, also for the transpose. To see this let $l\le j/2<p$
be the differential order. For the **untruncated** equation on
polynomials of degree $<n$, translate to a point where the leading
derivative coefficient is nonzero. The coefficient of degree
$a-l$ of the output determines the coefficient of degree $a$
of the input from earlier coefficients whenever
$a(a-1)\cdots(a-l+1)\ne0$ in the field. There are at most
$58l$ exceptions, including initial indices. For $l=0$ there
are none. In the original variable the output has degree
$<n+j$, so truncation loses at most $j$ further equations.
The transpose has the same rank.

In free coordinates (5) reads $u=p^2 Rv$ or $a'=-p^2R^t b'$.
Thus (8) implies that $R_0$ commutes with all $\rho(O)$ of
weight $\le j$ on free coordinates of the relevant boundary
space. Intersect the kernel under consideration with the
condition that $v_0,R_0 v_0,\ldots,R_0^{53}v_0$ are such free
coordinates. This costs at most $270j$. Call the restricted
space $V_*$. In both $V_*$ and $R_0 V_*$ take the lattice
consisting of the integral vectors. Both lattices have rank
$\dim V_*$ and are saturated, hence direct summands in the
ambient free module. Since $R_0$ is integral, choose respective
bases $v_i,x_i$ by diagonal reduction over the valuation ring
so that
$$
                  R_0 v_i=\pi^{e_i}x_i,\qquad e_i\ge0 .
$$
For example eliminate at an entry of lowest valuation at each
step. Each reduced list is independent. Moreover $\bar x_i$ lies
in the image of $\bar R_0$ by the unit minor of full rank in (6),
also valid for the transpose. When $e_i>0$, $\bar v_i$ belongs
to the kernel of $\bar R_0$.

For each $O\in\mathcal B_j$, $\rho(O)$ commutes with $R_0$
on $R_0^h v_i$ for $0\le h\le53$. By cancellation of
$\pi^{e_i}$ before reduction this holds on $R_0^h x_i$ for
$0\le h\le52$. Thus after reduction the commutation holds on
the full cyclic spans of both arrays because $\bar R_0$ has an
annihilator of degree 54, of degree 53 on its image. Every
spectral projector is a polynomial in $\bar R_0$, by
diagonalizability. It therefore commutes with every reduced
operator of weight $\le j$ on these cyclic spans, also over
the algebraic closure. In particular each operator preserves
the spectral support of these vectors.

If only $F_0$ is present, scale it to have integral coefficients
with some unit. Its reduction kills all $\bar v_i$, so the
restricted nullity is $\le30j$. Otherwise write $F_h=\pi^b G_h$
for $h\ge1$ with integral coefficients in the tuple and some
unit, and $F_0=\pi^a G_0$ with $G_0$ primitive and integral
if present. Set $a=+\infty$ if absent. The equation becomes
$$
 \pi^a\rho(G_0)v_i+
       \pi^{b+e_i}\sum_{h=1}^{52}\rho(G_h)R_0^{h-1}x_i=0 ,
$$
omitting the first term if absent.

* If $a\le b$, divide the original tuple in (11) by $\pi^a$.
  For every eigenvalue $\lambda$, including zero, the resulting
  reduced operator polynomial evaluated at $\lambda$ is nonzero
  as a formal operator. Its constant term is primitive, and at
  a nonzero eigenvalue the degree bound $52<53$ applies to a
  nonzero monomial coefficient polynomial. Apply the spectral
  projector to the reduced equation on $\bar v_i$. By commutation
  the $\lambda$ component is killed by this evaluated operator.
  It therefore lies in a fixed space of dimension at most $30j$.
  The components determine $\bar v_i$, giving at most $54\cdot30j$
  indices.
* If $a>b$ and $b+e_i<a$, divide the displayed equation by
  $\pi^{b+e_i}$ and reduce. Now the tuple on $\bar x_i$ gives
  the polynomial $\sum_{h=1}^{52}\lambda^{h-1}\bar G_h$,
  nonzero at each of the 53 nonzero eigenvalues. There is
  no zero component of $\bar x_i$. The same projector argument
  gives at most $53\cdot30j$ such indices.
* For the rest when $a>b$ we have $b+e_i\ge a$, so $e_i>0$.
  Divide by $\pi^a$ and reduce. The first term belongs to the
  zero spectral subspace and the second term, if present, to
  the nonzero spectral subspace. Thus $\rho(\bar G_0)\bar v_i=0$,
  giving at most $30j$ further indices.

The restricted dimension is at most $54\cdot30j$. Adding $270j$
proves (11).

**Three tests per operator.** On any starting subspace in the
kernel with $u$ injective, or in the row space with $a'$ injective,
consider the functionals
$$
     a'\cdot Ou,\qquad a'\cdot Ov,\qquad b'\cdot Ov,
                         \qquad O\in\mathcal B_j                   \tag{12}
$$
on the full opposite space. Every nonzero $K$-linear combination
of these tests defines a map on the starting subspace of nullity
at most $1900j$.

Indeed denote the three operator coefficients by $F,G,J_0$.
By orthogonality, vanishing on the opposite space requires
$(J_0 v,Fu+Gv)$ in the kernel for the first orientation, and
$(F^ta',G^ta'+J_0^tb')$ in the row space for the second.
Require the pairs with free coordinates $v_0$ and $R_0 v_0$
to satisfy the common boundary conditions (8), at cost at most
$10j$. Then $\rho(O)$ commutes with $R_0$ on both coordinates
by the graph equations. Either of the stated membership tests
now gives
$$
   \rho(J_0)v_0-p^2\rho(G)R_0v_0-p^4\rho(F)R_0^2v_0=0.
$$
Apply (11) using the injectivity assumption and restore the
$10j$ conditions.

## 4. Ordinary shift independence

At a selected prime and over the same fields, suppose $u\ne0$ and
$(X^i u,X^i v)$ fit without truncation in $n$ coordinates and
belong to the kernel for $0\le i\le l<n$. Then
$$
       X^i u,\ X^i v,\qquad 0\le i\le\lfloor l/53\rfloor           \tag{13}
$$
are jointly independent. In particular the same holds for
$i\le\lfloor l/159\rfloor$. Furthermore $s^i u^a v^{b-a}$
for these $i$ and $0\le a\le b$ are independent as ordinary
polynomials for any positive integer $b$, even if it varies.

Work in the same completion and scale both arrays so $v$ is
integral and nonzero in reduction. Write
$x=p^{-2}u=Rv=\pi^h x_*$ with integral $x_*$ nonzero in reduction
and $h\ge0$. Every $X^i x_*$ for $i\le l$ belongs to the image
of $R$ over the field by the graph equation, hence over the
valuation ring by saturation. If $h>0$, every $X^i\bar v$ for
$i\le l$ belongs to the kernel of $\bar R$. A dependence in (13)
would yield one for $x_*,v$, and after making its coefficients
integral and primitive, also a nontrivial dependence in reduction.
This is impossible since each list separately is independent
by ordinary polynomial multiplication and the kernel and image
of $\bar R$ are disjoint.

If $h=0$, such a reduced dependence would give
$\bar x=f_0 Z,\ \bar v=g_0 Z$ with nonzero $f_0,g_0$ of degrees
$\le\lfloor l/53\rfloor$ by taking out the gcd in $k[s]$. For
any polynomial $a$ of degree at most $l$ one has
$\bar R(a g_0 Z)=a f_0 Z$, so
$$
          \bar R^i(g_0^{54}Z)=f_0^i g_0^{54-i} Z,
                          \qquad 0\le i\le54 .
$$
Each step uses a multiplier of degree $\le l$, hence fits. The
annihilator of $\bar R$ given by $Y$ times the degree-53 coarse
polynomial in $Y$ would therefore vanish at $f_0/g_0$. A nonzero
constant in $k$ cannot be a root and a nonconstant rational function
of $s$ is transcendental over $k$. This proves (13).

For the assertion about products, write $u=f_1 Z_1$, $v=g_1 Z_1$
with coprime $f_1,g_1$ in characteristic zero. At least one has
degree $>\lfloor l/53\rfloor$ by (13). In any dependence, after
canceling $Z_1^b$, reduce modulo that larger polynomial. The
coefficient multiplying the pure power of the other polynomial
is divisible by it, hence zero by the degree bound. Divide
through and repeat to remove all terms.
