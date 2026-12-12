# Rank, the exact kernel and the cost of eliminating two logarithms

Use [the polynomial, coefficients and estimates in (1)–(13)](proof.md).
All linear algebra in this note is over $\mathbb Q$ unless another
field is displayed.

## 1. The equation and its two solutions

Let $J=P/S^b$, with $S=y(1-y)$ and $n=10N$, $b=N$. The endpoint
zeroes before differentiation show that $J$ is a polynomial of
degree $n$. Integration by parts gives
$\int_0^1 P(y)T(y)\,dy=0$ for $\deg T<n$. Thus $J$ is orthogonal
for the positive weight $S^b$, and has $n$ distinct zeroes in
$(0,1)$. Indeed otherwise multiplying by the polynomial whose
simple roots are the sign changes there would contradict
orthogonality. In particular, writing $p=P(i)$,
$$
         |p|\ge\binom{2n+2b}n(5/4)^{d/2}.                         \tag{14}
$$
Here the leading coefficient of $P$ is
$(-1)^{n+b}\binom{2n+2b}n$. The roots, including the two
endpoints with multiplicity $b$, are symmetric about $1/2$
since $P(1-y)=(-1)^nP(y)$. Apply Jensen's inequality to the
convex function $\log(1+y^2)$ on $[0,1]$ to bound the product
of their squared distances from $i$.

Put $\lambda=n(n+2b+1)$. The equations in polynomial form are
$$
 (S^{b+1}J')'+\lambda S^b J=0,\qquad
 (SP'-bS'P)'+\lambda P=0.                                       \tag{15}
$$
For the first, the operator
$T\mapsto ST''+(b+1)S'T'$ is symmetric for the weight $S^b$
by parts and preserves degree bounds. Its degree $n$ coefficient
on $y^n$ is $-\lambda$. Applying it to $J$ therefore gives
$-\lambda J$ by orthogonality. The identity
$S^{b+1}J'=SP'-bS'P$ gives the second equation.

The integral $I(z)=\int_0^1 P(y)/(y-z)\,dy$ satisfies the same
second equation as $P$, now with derivatives in $z$. Indeed integrate
that equation in $y$ against $1/(y-z)$ and move both derivatives
off $P$. The boundary terms vanish by $S^{b+1}J'=0$ and $SP=0$
at both ends. The resulting integral against $P$ has kernel
$$
        \frac{2S(y)}{(y-z)^3}-(b+1)\frac{S'(y)}{(y-z)^2}
                                      +\frac{\lambda}{y-z}.
$$
Expanding $S(y)$ around $z$ gives
$S I''+(1-b)S'I'+(\lambda+2b)I=0$, as asserted. It follows that
$W=P I'-P'I$ satisfies $S W'=(b-1)S'W$. The precise normalization is
$$
         W(z)=-\frac{(n+b)!^2}{n!(n+2b)!}\, S(z)^{b-1}.             \tag{16}
$$
In fact the first nonzero term of $I$ at infinity is
$$
      (-1)^{n+1}\frac{(n+b)!^2}{(2n+2b+1)!}z^{-n-1}
$$
by (11) and the integer beta integral. Combining this with the
leading coefficient used in (14) gives (16), including the sign.

## 2. Four logarithmic and rational rows

The two columns for $G,\pi^2$ have rank two on the first two rows
by (6) and (14). In particular the space of combinations eliminating
both columns consists exactly of $M=P(1+y^2)R$ with $\deg R\le3$.
To analyze this four-dimensional space, write
$$
 R=-\lambda Q-SQ''-(b+1)S'Q',\qquad
 V=S^{b+1}(QJ'-Q'J),\qquad \deg Q\le3 .
$$
The first map is triangular with diagonal
$k(k+2b+1)-\lambda$ for $0\le k\le3$, hence invertible.
By (15), $V'=RP$, and $V$ vanishes at both ends. The integral
in (6) is now $-4\int_0^1 V(y)/(1+y^2)\,dy$. Put
$F=S/(1+y^2)$. One more integration by parts gives
$$
 \int_0^1\frac{V(y)}{1+y^2}\,dy
   =\int_0^1 P(y)
       \left(-2FQ'-F'Q-b\frac{S'}{S}FQ\right)(y)\,dy .             \tag{17}
$$
Indeed before integrating the derivative of $P$, the integrand is
$FQP'-FQ'P-b(S'/S)FQP$. This identity preserves the formal
reduction into $1,\pi,\log2$. Their two rational integrands differ
by the derivative of $FQP$, which has zero simple residues and a
zero endpoint difference. Partial fractions integrate all higher
poles by rational primitives and all simple poles by their specified
logarithms.

Write $c_0=S(i)/(2i)$, the residue of $F$ at $i$. The principal
part of the parenthesis in (17) at $i$ is
$$
 \frac{A}{y-i}+\frac{B}{(y-i)^2},\qquad
 B=c_0 Q(i),\qquad
 A=-c_0\left(Q'(i)+b\frac{S'(i)}{S(i)}Q(i)\right).                 \tag{18}
$$
The other principal part is its conjugate. The polynomial part
has degree at most two and integrates to zero against $P$.
The map from $Q$ to $(A,B)\in\mathbb Q(i)^2$ is an isomorphism.
Its kernel would require double zeroes at both $i$ and $-i$,
impossible for a nonzero cubic. In particular the simple and
double poles can be prescribed independently. It follows that
the integral on the right of (17) is
$$
                   2\Re\big(A I(i)+B I'(i)\big).                   \tag{19}
$$

For the coefficient computation write
$$
 L(z)=\int_0^1\frac{dy}{y-z},\qquad
 U_*(z)=\int_0^1\frac{P(y)-P(z)}{y-z}\,dy,\qquad
 I(z)=P(z)L(z)+U_*(z).
$$
The logarithm here satisfies
$L(i)=(\log2)/2+i\pi/4$, $L'(i)=-1/S(i)$ by direct integration.
Also $d_d U_*(z)\in\mathbb Z[z]$ by monomial division and
integration, for the lcm $d_d$ of [§3](proof.md). Thus the
two logarithmic columns of (19) vanish precisely when
$$
                          A p+B p'=0,\qquad p'=P'(i).                \tag{20}
$$
They have rank two since $A$ is arbitrary and $p\ne0$.
The choice $(A,B)=(-p',p)$ in (19) gives $2\Re W(i)$ and
multiplying both by $i$ gives $-2\Im W(i)$. At least one is a
nonzero rational number by (16). This proves rank three on the
four-dimensional space and rank five for the original six rows.
It also justifies the assertion that some physical value is nonzero
at every index. The row space contains the formal constant form.

## 3. Lower bound at the kernel

Consider an integer vector $c=(c_0^*,\ldots,c_5^*)$ with its
first four formal coefficients in (1) zero. Write
$T(y)=\sum_{j=0}^5 c_j^* y^j$. As above $T=(1+y^2)R$, now
with $R$ integral. For $c\ne0$ the pair (18) is nonzero and
satisfies (20). After multiplying by a fixed polynomially
bounded integer it is a pair of Gaussian integers $(A_*,B_*)$ with
$$
                 \max(|A_*|,|B_*|)\le N^{O(1)}\|c\|_\infty.
$$
Indeed the division by $1+y^2$ has fixed degree. The triangular
map to $R$ has size four and entries polynomial in $N$, so use
its determinant and adjugate. In (18) only fixed numerical
denominators remain. In particular $B_*\ne0$.

Let $q$ be a Gaussian gcd of $p,p'$. Equation (20) gives
$p/q\mid B_*$. We claim
$$
       |q|\le 2d_d|W(i)|.
$$
In fact $W(i)=p^2 L'(i)+p U_*'(i)-p' U_*(i)$.
Each term after multiplying by $2d_d$ is an integral Gaussian
multiple of $q$. This proves the claim by (16) and the fact that
a nonzero Gaussian integer has modulus at least one. We conclude
using (14) and (16) that
$$
 N^{O(1)}\|c\|_\infty\ \ge\ |B_*|
 \ \ge\ \frac{\binom{2n+2b}{n+b}(5/4)^{d/2}}
                {2 d_d\,2^{(b-1)/2}}.                           \tag{21}
$$
For example the central binomial lower bound
$4^{n+b}/(2n+2b+1)$ suffices. By the prime number theorem
the right side has limiting log divided by $d$ equal to
$$
              \frac{21.5}{12}\log2-1+\tfrac12\log(5/4)>.353 .
$$
This proves (3), even without specifying the rational coefficient.
The one-dimensional formal kernel does contain integer vectors.
Inequality (21) bounds their minimum size from below.

## 4. Projection to one slope

For (4), if $g=0$ then $h=0$ and (3) applies. Thus $g\ne0$.
For two putative solutions $c,\tilde c$ to (4), the Gaussian
integers $p T(i)$ and $p\widetilde T(i)$ have the same rational
direction by (6) and $h=-\kappa g$. Consequently $T(i)$ and
$\widetilde T(i)$ are nonzero and parallel over $\mathbb Q$.
A nonzero real or imaginary coordinate on that line gives
integers $m,\tilde m$ with
$$
       |m|,|\tilde m|\le6e^{.117d},\qquad
       \tilde m T(i)-m\widetilde T(i)=0.
$$
Then $\tilde m c-m\tilde c$ kills all four nonconstant slots and
has norm at most $12e^{.234d}$. By (3) it must be zero for
sufficiently large $N$, proving the last assertion of Theorem 2.

The six-shift cutoff matters. Allowing one more shift permits
$Q=(1+y^2)^2$, which makes (18) zero. The corresponding degree-four
$R$ gives a nonzero polynomial $(1+y^2)R$ of degree six with
integer coefficients polynomial in $N$ and zero physical integral
for $n\ge10$. Indeed (17) now leaves only a polynomial of degree
at most three against $P$. Thus a small exact relation can occur
already for seven shifts. It cannot be used to meet (4).

## 5. A separate direction test before elimination

Write $p=P(i)=p_1+i p_2$ and define
$$
 H_0(N)=\frac{\max(|p_1|,|p_2|)}{\gcd(p_1,p_2)}.
$$
This uses the ordinary integer gcd of the two coordinates. The
Gaussian gcd of $p$ with $P'(i)$ used in (21) is a different
quantity. For fixed $\kappa=a/b_0$ with $a,b_0$ coprime integers
and $b_0>0$, set
$$
 M_\kappa=\begin{pmatrix}3b_0&16a\\16a&-3b_0\end{pmatrix},\qquad
 v=M_\kappa(p_1,p_2)^{\mathsf T},\qquad
 H_\kappa(N)=\frac{\max(|v_1|,|v_2|)}{\gcd(v_1,v_2)}.
$$
For $\kappa=0$ this agrees with the preceding definition.
For every sufficiently large $N$ admitting (4),
$$
 \frac{H_0(N)}{3b_0+16|a|}
       \le H_\kappa(N)\le 3\|c\|_\infty\le 3e^{.117d}.            \tag{22}
$$
Indeed $h+\kappa g=0$ says that the real and imaginary coordinates
of $T(i)$ are orthogonal to $v$. The least maximum norm of a
nonzero integral vector in this direction is $H_\kappa(N)$ and
each coordinate uses just three entries of $c$. The other
inequality follows by applying $M_\kappa$ to the primitive direction
of $v$ and observing that $M_\kappa^2$ is a nonzero scalar matrix.

Thus a common necessary condition for any fixed slope is
$\liminf d^{-1}\log H_0(N)\le .117$ if the proposed construction
is to work along an unbounded subsequence. The finite examples in
[the replay notes](checks.md) have much larger direction costs.
They settle no asymptotic lower bound for (22). A useful alternative
would be to combine blocks with different evaluations at $i$.
