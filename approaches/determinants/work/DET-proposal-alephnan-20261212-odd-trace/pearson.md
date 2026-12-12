# Two truncated moment functionals in the largest prime band

This is the rank input for [the coupled upper bound](coupled.md)
at primes $(1+\epsilon)n\le p\le(2-\epsilon)n$. Set
$$
 b=(p-1)/2,\quad h=n-b-1,\quad h<l\le b,\quad d=l-h,\quad
 A=[0,l],\quad B=[b+1,b+h].
$$
The initial application uses $l=b$ and $d=p-n$. We allow
shorter low intervals for [the height bound](heights.md).
Work in $\mathbb F_p$. Let $L_E(Z)=\prod_{j\in E}(Z-j)$.
On $A$ the value and the first derivative of $T_X$ in
[(1)](proof.md) are integral at $p$. Use their reductions
with any $X$ in the field. We need only these first-order
Taylor polynomials at the low nodes. Define
$$
 \mathcal L_h^X(Y)=\sum_{i=0}^l
     \operatorname{Res}_{Z=i}
       T_X(Z)\frac{L_B(Z)^2}{L_A(Z)^2}Y(Z),\qquad
 \mathcal Q_h=\mathcal L_h^1-\mathcal L_h^0 .
$$
Here the residue denotes the coefficient of $(Z-i)^{-1}$.
All poles are at most double. For a polynomial $P$ of degree
below $d$ form the column
$$
 z_i(P)=L_B(i)P(i)/L_A'(i)\quad(i\in A),\qquad z_i(P)=0\quad(i\notin A).
$$
Expanding $L_B P/L_A$ in partial fractions gives
$$
 z(P)^t H(X) z(R)=\mathcal L_h^X(PR),\qquad
 z(P)^t H_1 z(R)=\mathcal Q_h(PR)                                    \tag{8}
$$
when $\deg R<d$. Only the low blocks of the matrices are
used in (8). Indeed each cross term in the product uses
the divided difference at the two nodes, and a repeated
pole uses the derivative.

**Lemma.** Suppose $h\ge4$, $d\ge32$ and $s\le d/8$.
If $P,Q$ have degree at most $s$, the equations
$$
     \mathcal L_h^X(PR)+\mathcal Q_h(QR)=0\qquad(\deg R<d)           \tag{9}
$$
force $P=Q=0$. This holds over any extension field, with any
$X$ there. We give the proof because independence of the
two functionals alone would be insufficient.

## 1. Pearson equation

For this section allow $0\le h<l\le b$, again with $d=l-h$.
Write $a(Z)=(Z-b)(Z-l)^2$, $c_h(Z)=Z(Z-b-h-1)^2$ and
$W=L_B^2/L_A^2$. Every linear combination $\mathcal L$ of
$\mathcal L_h^0,\mathcal Q_h$ satisfies
$$
     \mathcal L\big(c_h(Z)Y(Z)-a(Z)Y(Z+1)\big)=0
                            \qquad(\deg Y\le 2d-2).                \tag{10}
$$
Indeed the recurrence and the two products give
$$
 \begin{aligned}
 T_X(Z+1)&=\frac{Z+1}{Z-b}T_X(Z)+\frac{Z+1}{2(Z-b)^2},\\
 W(Z+1)&=\frac{(Z-b)^2(Z-l)^2}{(Z+1)^2(Z-b-h)^2}\,W(Z).
 \end{aligned}
$$
The first identity is used through first order at
$0,\ldots,l-1$. Shift the residues in the term with $c_h$.
The residue at zero before shifting is zero because $c_h$
and $T_X$ both vanish there. After shifting we obtain the
term with $a$ and the extra rational factor
$\tfrac12(Z-l)^2 W(Z)Y(Z+1)$. Neither term has a pole
at $l$. The extra factor has no finite poles outside $A$
and decays as $O(Z^{-2})$ at infinity, so its finite
residues sum to zero by partial fractions. This proves (10).

## 2. No small polynomial annihilator

Suppose $\mathcal L$ vanishes on $E R$ for all
$\deg R\le N-j$, where $j=\deg E\ge0$, $E\ne0$,
$2j+2\le N\le2d-2$ and $j<l+1$.
Then $\mathcal L$ vanishes on every polynomial of degree
at most $N$.

For constant $E$ this is immediate. Otherwise pass to a
splitting field. On these degrees the functional factors
through the quotient by $E$, by polynomial division.
Extend the resulting functional to all polynomials by
remainder modulo $E$. It depends only on Taylor polynomials
at the roots of $E$ to their prescribed multiplicities.
Both sides of (10) for this extension depend only on such
data for $Y$ at the roots and their translates by one.
Any data required can be represented by a polynomial of
degree at most $2j-1$ by the Chinese remainder theorem.
For this degree both arguments in (10) have degree at most
$2j+2\le N$. Thus the extended functional satisfies (10)
for all $Y$.

Its support consists of the roots where the local functional
is nonzero. If nonempty, this support has a chain of successive
translates beginning at a point $u$ with no predecessor and
ending at $v$ with no successor, since it has at most $j<p$
points. Testing the Taylor data supported only at $u$ in
(10) forces $c_h(u)=0$ because a nonvanishing multiplier
acts invertibly there. Testing only at $v+1$ forces $a(v)=0$.
The chain begins at $0$ or $b+h+1$ and ends at $l$ or $b$.
From zero it needs at least $l+1$ points. From $b+h+1$
it needs at least $p-b-h+l=b+1+d$ points. Both are impossible.
This proves the assertion.

We will also use the following nonvanishing. If $h\ge4$,
$d\ge32$ and
$$
       \mathcal L=\alpha\mathcal L_h^0+\beta\mathcal Q_h
$$
vanishes on degrees through $d-4$, then $\alpha=\beta=0$.
In fact on $Y=Z^j$ the polynomial in (10) has degree at most
$j+2$ with coefficient $2d-b-2-j$ there. For
$d-5\le j\le2d-4$ this coefficient lies between $2-b$
and $3-h<0$, hence is a unit. We obtain vanishing through
$2d-2$ by induction.

Now decrease $h$ by one and keep $\alpha,\beta$ fixed.
The previous functional is obtained from this new one
by inserting $(Z-b-h)^2$ into its argument. The assertion
just proved about small annihilators, with $j=2$ and
$N=2d$, gives vanishing through $2d$ at level $h-1$.
Iteration ends at $h=0$ with vanishing through degree $2l-2$.
In (8) the columns $e_i-e_j$ then correspond to polynomials
of degree at most $l-1$, since the top coefficients of
$L_A(Z)/(Z-i)$ and $L_A(Z)/(Z-j)$ cancel. But
$$
  (e_0-e_1)^t H_0(e_2-e_3)=8/75,\qquad
  (e_0-e_1)^t H_1(e_2-e_3)=0,\qquad
  (e_0-e_1)^t H_1(e_0-e_1)=12
$$
by the recurrence. These force $\alpha=\beta=0$.

## 3. Separating the moments

If $P,Q$ in (9) span only one dimension, the small-annihilator
assertion with $N=d-1$ gives vanishing of a nontrivial
combination through degree $d-1$. This is impossible by §2.
Suppose they are independent and take $s$ to be their actual
maximum degree. In (10) for $\mathcal L_h^X$ use
$Y(Z)=P(Z)P(Z-1)R(Z)$ with $\deg R\le d-s-4$.
Both terms contain $P(Z)$, so apply (9). Subtract the
identity (10) for $\mathcal Q_h$ using
$Y(Z)=Q(Z)P(Z-1)R(Z)$. The conclusion is
$$
  \mathcal Q_h\big(E(Z) R(Z+1)\big)=0,\qquad
  E(Z)=a(Z)\big(P(Z)Q(Z+1)-Q(Z)P(Z+1)\big).                         \tag{11}
$$
The polynomial $E$ is nonzero with $s+2\le j=\deg E\le2s+2$.
Indeed a change of basis among $P,Q$ rescales the bracket.
Choose degrees $s$ and $t<s$. The bracket has degree
$s+t-1$ since its top coefficient is the product of the
leading coefficients times $t-s$, a unit.
Translations of $R$ span all polynomials through degree
$d-s-4$. With $N=d-s-4+j$ the inequalities
$N\ge d-2$, $2j+2\le N\le 2d-2$ follow from $s\le d/8$.
Also $j<l+1$. Thus §2 would force $\mathcal Q_h$ to vanish
through degree $d-2$, a contradiction. This proves the lemma.
