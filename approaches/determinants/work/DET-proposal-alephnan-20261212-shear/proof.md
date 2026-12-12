# Can one flat symmetry exchange two inputs of the Catalan determinant?

## 1. Rate and decision

Let $G=L(2,\chi_{-4})=\sum_{j\ge0}(-1)^j/(2j+1)^2$ for the
primitive odd character modulo four. Suppose $G$ had degree two
over $\mathbb Q$, with rational trace $r$, second root $G'=r-G$ and
primitive minimal polynomial of leading coefficient $a>0$.
If $P_n$ is an integer polynomial of degree $m_n$ and $P_n(G)\ne0$,
the integer resultant gives
$$
  1\le a^{m_n}|P_n(G)P_n(G')|.
  \tag{1}
$$
Indeed the two polynomials are coprime and the right side is the
absolute determinant of their Sylvester matrix.
Take $m_n=O(n)$ and use natural logs per $n^2$. On an unbounded
sequence suppose $P_n=c_n\Delta_n\in\mathbb Z[X]$ with
$\Delta_n\in\mathbb Q[X]$, $c_n\in\mathbb Q^\times$ and
$$
 0<|\Delta_n(G)|\le e^{-Dn^2+o(n^2)},\qquad
 |c_n|\le e^{\Lambda n^2+o(n^2)} .
$$
Then $\eta=D-\Lambda>0$ beats the rational test since a fixed
rational denominator costs only $O(m_n)$ in the log. To contradict
(1) it suffices to have $\eta>\sigma$ where
$|P_n(G')|\le e^{\sigma n^2+o(n^2)}$. The coefficient length
exponent works for $\sigma$ since
$|P_n(G')|\le\|P_n\|_1\max(1,|G'|)^{m_n}$.
Transporting the decay at $G$ to $G'$ with loss $o(n^2)$ in the
log would instead give margin $2\eta$.

Here are controls for one small specialization of the mixed moments.
Each uses the actual positive-leading primitive polynomial, its
absolute rational multiplier for $\Lambda$ and its coefficient
length for $\sigma$. These decimal logs are diagnostics.

| $n$ | $m_n$ | $D$ | $\Lambda$ | $\eta$ | $\sigma$ | $\eta-\sigma$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 5 | 1.343266 | 1.123005 | .220262 | 1.279974 | −1.059713 |
| 12 | 10 | 1.677686 | 1.445749 | .231937 | 1.447261 | −1.215324 |
| 18 | 15 | 1.792230 | 1.622460 | .169770 | 1.570694 | −1.400924 |

[The exact check](controls.md) proves both nonvanishing and failure
of the length test at these three sizes. No asymptotic rate or
estimate at the unknown $G'$ follows from the table.

We test a particular way to change the inequality in (1). The
moment input moves a flag, meaning a nested set of subspaces of
component functionals. Try to identify the two inputs by a
complex-linear flat automorphism, acting over the identity on the
independent variable. One could look for an involution implementing
reflection about $r/2$, or ask only to move one pair of local flags
to the other. **Both approaches fail on the four-component system
even after finite covers.** The same holds with a fifth component
in the two-group variant, allowing an input change at either end.
On tensor constructions the result is about reversing the shear or
moving a nonconstant orbit of flags by an involution. It does not
exclude an arbitrary one-way move on such a construction.
Finally, two nonconstant meromorphic substitutions on a common
compact connected curve can give equivalent pullbacks of the
original system only when the substitutions coincide.
The obstruction is structural and independent of the asymptotic
estimates in any particular paper. The target is M3 and the
attained rung is none.

## 2. The matrices of continuation

We work on the $z$ sphere punctured at $-1,0,1,\infty$. Use
column coordinates in the order
$$
                  (p,D,u,v)\quad\text{or}\quad (p,D,u,v,R).
$$
Write $E_{ab}$ for the matrix adding the $b$ coordinate into the
$a$ position when added to the identity. The upper-to-lower
transition matrices for $(-1,0),(0,1),(-\infty,-1),(1,\infty)$
in that order are
$$
 \begin{aligned}
 J_0&=I-2E_{pp}, & J_1&=J_0-2iE_{vu},\\
 J_2&=I+2iE_{up}, &J_3&=I-2iE_{up}+3iE_{uD}.
 \end{aligned}                                                    \tag{2}
$$
These matrices define the local system by gluing the two trivial
systems chart by chart. Section 3 derives them directly from the
mixed moments. Choose a basepoint in the upper half-plane.
Crossing interval $j$ and returning across interval zero gives
the monodromy $L_j=J_0^{-1}J_j$. We use the same symbol for a loop
and its matrix, with products acting rightmost first.

To see why a finite cover preserves the obstruction, compute
$$
 \begin{aligned}
 U&=L_1=I-2iE_{vu},\\
 L_3^2&=I+6iE_{uD},\\
 L_2^{-1}L_3&=I-4iE_{up}+3iE_{uD},\\
 V_*&=(L_2^{-1}L_3)^2 L_3^{-2}=I-8iE_{up},\\
 \mathcal W&=UV_*U^{-1}V_*^{-1}=I-16E_{vp}.
 \end{aligned}                                                     \tag{3}
$$
Every line follows by $E_{ab}E_{cd}=\delta_{bc}E_{ad}$.
In particular the one-parameter shear
$$
 H_\tau=I+\tau E_{vp},\qquad \tau\in\mathbb C,                      \tag{4}
$$
has a nontrivial element in the monodromy group itself.

A horizontal map is a linear map constant in flat frames and
compatible with continuation. At the basepoint it intertwines
the relevant monodromy representations. A finite connected
cover restricts the action to a subgroup of finite index. This
follows by lifting loops and taking the stabilizer of the chosen
sheet. It suffices to work over the complement of any extra
branch points. Removing more points still allows the loops above,
since they can be perturbed to avoid finitely many new points.
Every fixed loop has a positive power in the subgroup, by the
finite coset action. Thus an endomorphism over any such cover
commutes with $E_{vu},E_{uD},E_{up}$ separately, by taking powers
in the first, second and fourth lines of (3).

## 3. Where the input occurs

Put $t=1/z$. Let $P,D$ be polynomials of degree $<H$ in $t$.
Take integers $1\le b<L<H$. Use columns $b\le j<L$, with
the following notation for all integers $j\ge0$.
$$
 \begin{aligned}
 M_j(P,D)&=\int_{-1}^1\int_0^1
  \left(\frac{|x|P(x)}{\sqrt{1-x^2}}-\tfrac32{\bf1}_{x>0}D(x)\right)
                 \frac{s^j}{1-xs}\,ds\,dx,\\
 W_j(P)&=[t^j]\,P(t)(1-t^{-2})^{-1/2}
          \quad\text{at infinity},\\
 y(t)&=t(1-t^2)^{-1/2}\quad\text{at zero}.
 \end{aligned}
$$
Both inverse square roots have constant term one. In rank four
use $D\equiv yP\pmod{t^L}$. Then for $b\le j<L$ the expression
$M_j(P,D)+4(X-G)W_j(P)$ is a rational affine function of $X$
for rational $P,D$, as shown in
[the controls](controls.md). The same statement holds after
rational column combinations. In rank five add contact columns
$[t^j]\,(yP-D)+\kappa W_j(P)$, $\kappa\ne0$, beside the moments.
For rational $\kappa$ the argument of the rational pencil that
recovers the physical moments after column addition is now
$G-\kappa\pi^2/16$, by the same calculation. A change $\omega$
in the input always adds $4\omega W_j(P)$ to each moment.

Here is a direct derivation of the local description. On the
upper and lower half-planes take
$$
\begin{aligned}
 d(z)&=\sqrt{z-1}\sqrt{z+1}\sim z,\\
 \phi(z)&=\frac z\pi\int_{-1}^1\frac{|x|\,dx}
                              {\sqrt{1-x^2}(1-xz)},&
 \psi(z)&=-\frac{3z}{2\pi}\int_0^1\frac{dx}{1-xz},\\
 (T,S,J)(z)&=\frac1\pi\int_0^1
                          \frac{(1,\phi(s),\psi(s))}{s-z}\,ds .
\end{aligned}
$$
The endpoint growth of $\phi(s),\psi(s)$ at $1$ is at most a
constant times $(1-s)^{-1/2}$ and $1+|\log(1-s)|$, respectively.
For the first estimate integrate $w^{-1/2}/(1-s+w)$ near
$w=1-x=0$ and for the second integrate directly.
With polynomials $U_0,V_0$ and, in rank five, $R$ of degree $<H$,
write
$$
 p=P/d,\qquad u=U_0+\phi P+\psi D,\qquad
 v=V_0+T U_0+S P+J D .
 \tag{5}
$$
All the polynomial arguments here are $t=1/z$. Across $(-1,1)$
the sign of $p$ changes. On $(0,1)$ the upper value of $v$ minus
the lower is $2iu$. Indeed subtract the analytic density at the
moving point in the Cauchy integrals, then integrate the constant
density for the jump. For $\phi,\psi$ use
$z/(1-xz)=1/(1/z-x)$ and the same subtraction at $x=1/z$.
The first density there is $1/|d(z)|$, with $d$ negative on
the left exterior ray. Thus $u_+-u_-=-2ip$ there and
$u_+-u_-=2ip-3iD$ on the right exterior ray. These are all the
changes, giving (2).

At $z=0$ impose $u=O(z)$ and
$$
              v-Tu+\tau p=O(z^{1-b}).
 \tag{6}
$$
In rank five impose also $R-ip=O(z^{1-b})$. These expressions
use the upper chart. Here $p=-iP/\sqrt{1-z^2}$ and $S-T\phi$,
$J-T\psi$ are regular by subtraction inside their integrals near
zero. After first multiplying all component functions by $z^{H-1}$,
the orders in (6) and on $R-ip$ are $H-b$, the order on $u$ is
$H$ and $P,D$ have order zero. Their component rows form an
invertible local frame at the mark. The span of the rows with
positive orders in the flat frame on a punctured neighborhood is
$$
 F_0(\tau)=
 \begin{cases}
 \langle u,v+\tau p\rangle &\text{in rank four},\\
 \langle u,v+\tau p,R-ip\rangle &\text{in rank five}.
 \end{cases}                                                       \tag{7}
$$

At $t=0$ take the two rows of order $L$
$$
 F_\infty(\sigma)=\langle v+\sigma R,\ p-D+\kappa R\rangle,            \tag{8}
$$
omitting $R$ and setting $\kappa=\sigma=0$ in rank four.
These are regular since $p=yP$ there, and $T,S,J$ have convergent
series in $t$. Complete the frame by $P,U_0$ in rank four and
$P,D,U_0$ in rank five, with orders $<L$. The frames are invertible,
using $\kappa\ne0$ in rank five. In applying this to a determinant
one first solves the coefficients below $b$ in the two rows.
The remaining coefficients from $b$ through $L-1$ give the
moment and contact equations, with contact already imposed in
rank four. Thus (7) and (8) are subspaces at strict gaps of
orders in these local conditions. Our test requires that both
subspaces be carried to their counterparts. The same test can be
applied to a stronger collection of conditions that includes them.

For clarity, we verify the change in the moment equations. At
$\tau=\sigma=0$ the solution for $U_0$ gives
$$
 u(z)=\frac z\pi\int_{-1}^1
   \left(\frac{|x|P(x)}{\sqrt{1-x^2}}-\tfrac32{\bf1}_{x>0}D(x)\right)
                              \frac{dx}{1-xz}.
$$
Subtracting $\phi P+\psi D$ gives a polynomial of degree $<H$ in
$t$ by divided differences. It is unique by $u=O(z)$. The solution
for $V_0$ gives
$$
 v(z)=\frac{z^{1-b}}\pi\int_0^1\frac{s^{b-1}u(s)}{s-z}\,ds
      =-\frac1{\pi^2}\sum_{j\ge b}M_j(P,D)t^j
           \quad (|t|<1).
 \tag{9}
$$
To check polynomiality subtract $T U_0+S P+J D$. The differences
in the integrand are
$((s/z)^{b-1}A(1/s)-A(1/z))/(s-z)$ for $A=U_0,P,D$ with the
respective multipliers $1,\phi(s),\psi(s)$. Each difference at
fixed $s>0$ is polynomial in $t$ of degree $<H$ by division by
$st-1$ after multiplying the numerator by $t$. The sum is
integrable since $u(s)=O(s)$ near zero. Interpolation at $H$
nonreal points justifies integration of its coefficients.
Subtracting $Tu$ near $z=0$ in (9) gives (6) by the analytic
divided difference of $s^{b-1}u(s)$. The conditions at $z=0$
and $t=0$ specify respectively the coefficients of $V_0$ of
degree $\ge b$ and $<b$. Finally the series in (9) follows by
geometric expansion and absolute integrability.

In rank five (6) and the condition on $R$ give
$[t^j]R=W_j(P)$ for $b\le j<H$, while the contact row at $t=0$
specifies $R$ below $b$ by its coefficient $\kappa$. Changing
$\tau$ from zero adds $i\tau W_j(P)$ to the high coefficients
of $V_0$. Changing $\sigma$ adjusts $V_0$ below $b$ and adds
$\sigma W_j(P)$ to the high equations at $t=0$ for $v+\sigma R$.
Thus by (9) the input change is exactly
$$
              \omega=-\frac{\pi^2}{4}(i\tau+\sigma).
 \tag{10}
$$
In particular rank four uses precisely the shear $H_\tau$ in
(4), with $\tau=4i\omega/\pi^2$.

**Column differences in rank four.** For integer $0<q<L-b$
use the columns with weights $s^{b+j}(1-s)^q$, $0\le j<L-b-q$,
as in [the split proposal][split]. To retain the same two marked
subspaces allow an additional term $t^b Q(t)/(1-t)^q$ in $V_0$,
where $\deg Q<q$. This is single-valued, with the only extra pole
allowed at $t=1$ away from the two marks, and is $O(t^{b-1})$
as $t\to\infty$. Thus (2), (6) and the equations below $b$ at
$t=0$ are unaffected. Multiply the order-$L$ equation on $v$ at
$t=0$ by the unit $(1-t)^q$. Degrees $b,\ldots,b+q-1$ solve
for $Q$. In degree $b+q+j$ the remaining coefficient is
$$
 \frac{(-1)^{q+1}}{\pi^2}
 \sum_{\ell=0}^q(-1)^\ell\binom q\ell
    (M_{b+j+\ell}(P,D)+4\omega W_{b+j+\ell}(P)).
$$
These are the desired columns with a common scalar. The contact
conditions are unchanged. This realizes the two subspaces for
this presentation of the differences, without presupposing that
every determinant identity must preserve the presentation.

## 4. Transport of the two local flags

**Theorem 1.** On any finite cover, let an invertible horizontal
complex-linear map of the system (2) act by substitution on
component functionals. Use the same upper-half-plane sheet to
identify both marked charts with the base fiber, or lift fixed
paths in the upper half-plane from one chosen basepoint. Suppose
the map carries (7) and (8) for $(\tau,\sigma,\kappa)$ to (7)
and (8) for $(\tau',\sigma',\kappa')$ respectively.
Then
$$
             \kappa'=\kappa,\qquad i\tau'+\sigma'=i\tau+\sigma .
$$
The converse holds on the original system. In particular no such
transport changes the input in (10).

**Proof.** A map on flat coordinate columns is a matrix $A$.
We precompose a row $f$ by $A$, giving $fA$. Using the inverse
convention interchanges the two pairs and gives the same invariant.
Commutation with $E_{ij}$ forces column $i$ and row $j$ of $A$
to agree with those of a scalar matrix with the same scalar for
both. Apply this to $E_{vu},E_{uD},E_{up}$ using (3).
The possible substitutions in rank five are therefore contained
in
$$
 \begin{aligned}
 p&\longmapsto c p,\quad D\longmapsto cD,\quad u\longmapsto cu,\\
 v&\longmapsto a p+b_1D+cv+d_1 R,\\
 R&\longmapsto f p+gD+hR,\qquad c h\ne0.
 \end{aligned}                                                    \tag{11}
$$
The last row of (7) gives $g=0$ and $f=i(c-h)$ since it has
zero $u,v$ coefficients after substitution. The second row of
(8) must go to $c$ times the corresponding target row by its
$v,D$ coefficients. Its $p$ coefficient gives $\kappa f=0$.
As $\kappa\ne0$, this gives $f=0$, $h=c$ and $\kappa'=\kappa$.
The image of $v+\tau p$ in (7) forces $b_1=0$ and
$a+c(\tau-\tau')=-i d_1$. The first row of (8) now gives
$a=0$ and $d_1=c(\sigma'-\sigma)$. Consequently
$\tau'-\tau=i(\sigma'-\sigma)$ as claimed. Conversely
$I+(\sigma'-\sigma)E_{vR}$ commutes with every jump and makes
exactly this change of the two subspaces.

In rank four omit $R$ throughout (11). From (7) get $b_1=0$
and $a+c(\tau-\tau')=0$. From (8), $a=0$ and hence
$\tau'=\tau$. The identity suffices for the converse. $\square$

In particular the extra component in rank five allows redistributing
a fixed shift. Reversing $R$ by itself would also conjugate
$I+\sigma E_{vR}$ to $I-\sigma E_{vR}$, but fails the two
required flag conditions.

**Antilinear variant.** With entrywise conjugation, the diagonal
matrix with signs $(1,1,-1,1,-1)$, dropping the last sign in
rank four, defines an antilinear horizontal involution. Indeed
it commutes as an antilinear map with every jump (2). On rows
conjugate coefficients and apply these signs. Direct substitution
in (7) and (8) gives
$$
       (\tau,\sigma,\kappa)\longmapsto
       (\overline\tau,-\overline\sigma,-\overline\kappa),
       \qquad \omega\longmapsto-\overline\omega .
$$
Every antilinear horizontal automorphism factors through this
one and a complex-linear horizontal automorphism. Thus (10) can
only change to $-\overline\omega$ and $\kappa$ can only change to
$-\overline\kappa$. In particular the zero offset in rank four
still cannot be sent to a nonzero offset. This argument concerns
the pair of flags. On the shear alone, complex conjugation can
indeed reverse the sign of a purely imaginary parameter.

### Independent choices of paths

Even if both marked identifications are changed independently by
monodromy, in rank four the zero offset still cannot be moved to
a nonzero **real** offset. To see this, normalize $c=1$ in (11).
At each mark $j=0,\infty$ allow arbitrary monodromy matrices on
both the left and the right of (11). This covers independent
choices of access paths, since any two paths to the same chart
differ by a loop. In rank four the resulting substitutions have
the form
$$
 \begin{aligned}
 p&\longmapsto\varepsilon_jp,\qquad D\longmapsto D,\qquad
 u\longmapsto u+i\alpha_jp+i\beta_jD,\\
 v&\longmapsto v+i\gamma_j u+(\delta_j a+A_j)p+(b_1+B_j)D,
 \end{aligned}
$$
where $\varepsilon_j,\delta_j=\pm1$ and
$\alpha_j,\beta_j,\gamma_j,A_j,B_j$ are integers. Indeed (2)
and its inverses have this shape with $a=b_1=0$. The product of
two purely imaginary integer entries in the $u$ column and row
contributes an integer to the $v$ row. Only the sign of $p$ in
the right multiplier acts on $a$, and both multipliers preserve
the contribution of $b_1$.

At zero the image of $v+\tau p$ must lie in the target (7).
Thus $b_1=-B_0$ and
$\tau'=\varepsilon_0\tau+\delta_0a+A_0$. At infinity the $p,D$
coefficients in the image of $v$ must sum to zero by (8). Thus
$\delta_\infty a+A_\infty=-(b_1+B_\infty)$. Hence $a,b_1$
are integers and $\tau'-\varepsilon_0\tau\in\mathbb Z$.
By (10) the corresponding change in $\omega$ up to sign is
purely imaginary. The antilinear variant follows by first
applying the antilinear involution above. This proves the claim
even for paths ending at different lifts over the same mark.
Reality matters. In this independent-path test, take the identity
as horizontal map and use the word $\mathcal W$ from (3) at
zero on just one side. This takes $F_0(0)$ to $F_0(-16)$,
while leaving (8) alone. The resulting offset is $4\pi^2 i$.

## 5. Tensors, twists and subquotients

We state a separate result for the shear itself. The distinction
matters when new tensor subspaces no longer single out the two
flags of Theorem 1.

Take finite direct sums of tensor products of the systems (2)
and their complex duals. All factors come by pullback along
the **same** map to the punctured sphere. We allow restriction
to any finite-index subgroup $K$ as above. Each summand can
additionally be tensored with an auxiliary complex local system
defined on that cover as follows. Choose $m>0$ with
$\mathcal W^m\in K$ for the loop word in (3). Require that this
element act diagonally in some complex basis of each auxiliary
factor. This includes arbitrary rank-one characters and finite
monodromy, in particular finite algebraic permutation systems.
A common multiple of finitely many admissible $m$ works.
Allow any subquotient $B_0/B_1$ of the resulting sum, with
$B_1\subset B_0$ both invariant under $K$. No invariance under
the original full group is required.

On the ambient space let $\mathcal H_\tau$ act by $H_\tau$ on
each original factor, by $(H_\tau^{-1})^{\mathsf T}$ on a dual
factor and by the identity on each auxiliary factor. This is
the simultaneous action of the chart change on the specified
construction. Its matrix is polynomial in $\tau$ and
$\mathcal H_\tau\mathcal H_\nu=\mathcal H_{\tau+\nu}$.

**Theorem 2.** The action $\mathcal H_\tau$ descends to every
such subquotient. Every horizontal complex-linear map between
two such constructions intertwines their induced actions for
all $\tau$. The following consequences hold on a fixed
subquotient.

1. If the induced action is nontrivial, no horizontal automorphism
   conjugates $\mathcal H_\tau$ to $\mathcal H_{-\tau}$ for
   even one $\tau\ne0$. More generally any horizontal map satisfying
   this opposite-sign relation factors from the quotient by the
   shear differences to the space of shear invariants.
2. Let $F$ be a subspace or flag and let $F_\tau=F\mathcal H_\tau$
   in the dual row convention. A horizontal automorphism of
   finite projective order cannot move $F_\tau$ to $F_{\tau'}$
   for $\tau\ne\tau'$ unless the whole orbit is constant.
   The same holds for an arbitrary horizontal automorphism fixing
   one point of that orbit. In particular reflection about a
   specified center on any nonconstant orbit is impossible.

**Proof.** On the direct sum the action $M$ of $\mathcal W^m$
is $S\mathcal H_{-16m}$, where $S$ acts by the auxiliary matrices
on the corresponding factors and trivially on the originals.
Here $S$ is diagonalizable and commutes with
$\mathcal H_{-16m}$. The latter is unipotent, as seen in tensor
products of triangular bases of the individual factors. So for
each eigenvalue $\alpha$ of $S$, on its eigenspace
$(M-\alpha I)^d=0$ with $d$ the total dimension. These
eigenvalues are nonzero.

There is one polynomial $P$ with
$$
               P(X)\equiv X/\alpha \pmod{(X-\alpha)^d}
$$
for every such $\alpha$, by coprimality of the distinct powers.
The direct decomposition by $S$ now proves
$P(M)=\mathcal H_{-16m}$. Consequently every $M$-invariant
subspace, in particular $B_0$ and $B_1$, is invariant under
$\mathcal H_{-16m}$. In fact
$$
 \mathcal H_\tau=\sum_{j=0}^{d-1}
   \binom{\tau/(-16m)}{j}
   (\mathcal H_{-16m}-I)^j.                                      \tag{12}
$$
Both sides are polynomial in $\tau$ and agree at all nonnegative
integer multiples of $-16m$ by the ordinary binomial theorem.
This proves the claimed descent, including on subspaces that were
given only for $K$. For two constructions use their direct sum,
so the same polynomials in $M$ work on both. An intertwiner
commutes with applying each polynomial, proving the assertion
on maps. The zero space needs no argument.

If a horizontal map $A$ also satisfies
$A\mathcal H_\tau=\mathcal H_{-\tau}A$ for one nonzero $\tau$,
then $A\mathcal H_{2\tau}=A=\mathcal H_{2\tau}A$. By taking
integer powers and using polynomiality this holds for all
parameters. Hence $A$ kills the span of the images of
$\mathcal H_s-I$ and its image lies in the intersection of their
kernels. An invertible $A$ forces the action to be trivial.

For the flag assertion suppose $F_\tau A=F_{\tau'}$, and put
$\delta=\tau'-\tau$. Commutation gives
$F_\nu A=F_{\nu+\delta}$ for every $\nu$. Finite projective
order gives a nonzero period if $\delta\ne0$, and a fixed orbit
point does so as well. A subspace stable under one nonzero
parameter is stable under the whole shear by the same
integer-powers argument, applied to row vectors modulo that
subspace. Apply this to every space in the flag. $\square$

On the physical rank-four chart reflection $X\mapsto r-X$
is affine reflection of the shear parameter in (10), with
nonzero displacement between $G$ and $G'$ under the quadratic
hypothesis. Theorem 2 rules out implementing it on any retained
nontrivial shear action by a horizontal change of basis. If
the shear becomes trivial on a quotient, changing this parameter
there has no effect at all. The theorem does not assert that an
input-dependent determinant formed by other operations must lose
its dependence on the input.

## 6. Rigidity of the independent variable

**Theorem 3.** Let $f,g$ be nonconstant meromorphic functions on
the same compact connected Riemann surface. Pull the system (2)
back by each map to the common complement of their inverse images
of the four punctures, possibly deleting finitely many more
points. If the resulting representations become isomorphic
after restriction to any common subgroup of finite index, then
$f=g$. The conclusion holds even for an isomorphism up to scalar
characters or a complex-antilinear isomorphism.

**Proof.** We distinguish the fibers and recover ratios of local
degrees using oriented small loops. First compute on the punctured
sphere. With the basepoint above the real axis, paths in the
upper half-plane to the punctures and positive orientation in
each local coordinate, the four monodromies are
$$
 B_0=J_1^{-1}J_0,\qquad B_\infty=J_2^{-1}J_3,\qquad
 B_1=J_3^{-1}J_1,\qquad B_{-1}=J_0^{-1}J_2.
$$
For instance the positive loop about infinity travels clockwise
in the $z$ plane, first crossing the right exterior interval.
Put $N_a=B_a^2-I$. From (2),
$$
 \begin{aligned}
 N_{-1}&=0,&N_0&=4iE_{vu},&
 N_\infty&=-8i E_{up}+6iE_{uD},\\
 N_1&=-6iE_{uD}-4iE_{vu}-4E_{vp}-6E_{vD},&
 N_1^2&=-24E_{vD},&N_1^3&=0 .
 \end{aligned}                                                       \tag{13}
$$
Every monodromy matrix fixes the column vector $e_v$ and the
row $D$, sends the row $p$ to $\pm p$, sends the row $u$ to
$u$ plus a combination of $p,D$, and sends the column $e_u$
to $e_u$ plus a multiple of $e_v$. Each of these properties
holds already for the jumps. In particular $E_{vD}$ is invariant
under conjugation.

For each deleted point $x$ fix a based positive small loop
$\ell_x$ and choose $q_x>0$ with $\ell_x^{q_x}$ in the common
subgroup. For the pullback by $f$ write
$$
      T_x=\rho_f(\ell_x^{2q_x})-I,\qquad
      m_x=q_x\,\operatorname{ord}_x(f-f(x))
$$
using $1/f$ in the local degree formula at a pole.
The local map winds by its positive local degree, so at a point
over $a$ the matrix $T_x$ is conjugate by monodromy to
$(I+N_a)^{m_x}-I$. It vanishes over ordinary values.
All these squared monodromies are unipotent. Thus any scalar
in an intertwining relation for $\ell_x^{2q_x}$ is one, by
the eigenvalues. An antilinear relation works as well in all
comparisons of real ratios below.

The points with $T_x^2\ne0$ are exactly the fiber of $1$, and
there $T_x^2=-24m_x^2E_{vD}$. Among the other points, the
nonzero $T_x$ are partitioned into the fibers of $0$ and
$\infty$. To see the order of these two fibers, the conjugation
rules above give respectively
$$
 \begin{aligned}
 T_x &=4i m_x e_v(u+\alpha_x p+\beta_x D) &&(f(x)=0),\\
 T_y &=m_y(e_u+\delta_y e_v)(-8i\varepsilon_y p+6iD)
                         &&(f(y)=\infty),\quad \varepsilon_y=\pm1.
 \end{aligned}
$$
Here a column times a row denotes their outer product. Among
points in these two fibers, $T_xT_y\ne0$ holds **exactly** for
$f(x)=0$ and $f(y)=\infty$, in that order. Both fibers exist by
surjectivity. For fixed $y$ over infinity, the ratios between
the nonzero products $T_xT_y$ recover all ratios $m_x/m_{x'}$
in the zero fiber.

It follows that $f,g$ have identical fibers over $0,1,\infty$
as sets. Their local degrees in the zero fiber are proportional,
since the same $q_x$ were used on both sides. The same holds
in the one fiber by the ratios of $T_x^2$ and positivity. The
two proportionality constants coincide by summing local degrees
in a fiber, which gives the degree of the map. This last fact
also follows by counting preimages of a nearby regular value
on small disjoint disks, using compactness to exclude others.

Set $F=f/(f-1)$ and $G_*=g/(g-1)$. Their divisors are therefore
proportional. For some positive coprime $a,b$ the quotient
$F^a/G_*^b$ has no zero or pole, hence is constant on the compact
surface. At a common pole of $f,g$ both $F$ and $G_*$ equal one,
so $F^a=G_*^b$. If $rb+sa=1$, the meromorphic function
$h=F^rG_*^s$ satisfies $h^b=F$ and $h^a=G_*$. The fibers of
$F,G_*$ at one are identical since both are the common pole set.
As $h$ is nonconstant and surjective, the sets of $b$th and
$a$th roots of unity coincide. Hence $a=b=1$ and $f=g$.
$\square$

In particular a change of variable cannot give two different
maps and still identify the original flat systems, even before
matching any marked flags. The argument applies to algebraic
correspondences by taking the two meromorphic projections on
a common smooth compact curve.

When the substitutions agree, the finite-index argument in §2
applies again. Indeed, delete from the target the branch values
and the images of all extra punctures. The inverse image of the
remaining open set is a connected finite cover, and intersecting
with the prescribed subgroup still gives finite index. A scalar
character in a self-equivalence becomes trivial on the subgroup
fixing the sign of $p$, since all matrices there are triangular
with diagonal one. Thus the rank-four obstruction for real offsets
also applies after such pullbacks, with the marks matched over
$0,\infty$ respectively.

## 7. Boundaries of the conclusion

* A single flag without the other mark, a fixed point or a finite
  order condition can move. On the subgroup where the sign of $p$
  is trivial the matrices in (2) give products that fix the $v$
  column vector and the $p$ row. Thus $H_s$ commutes with this
  subgroup and translates $F_0(\tau)$ by $s$. In rank four this
  violates (8) for $s\ne0$.
* Theorem 2 concerns complex-linear maps over a common base.
  A field conjugation of the numerical entries, independently
  placed tensor factors, or a gauge varying in flat coordinates
  is outside that theorem. So is a general auxiliary factor with
  nonsemisimple action of the word. Theorem 3 compares the
  original systems under substitutions, without the general
  tensor operations of Theorem 2.
* Theorem 1 treats simultaneous transport of the specified
  subspaces. An equality of determinants need not come from
  such a map. Theorem 2 concerns the specified simultaneous
  $E_{vp}$ action. It makes no assertion about reversing an
  unrelated operator. An estimate at $G'$ by new analytic or
  arithmetic means remains open.

## 8. Context and checks

The [resultant criterion](../../README.md) and
[the signed Taylor block calculation][blocks] on main at
fe3b5abcf1024f6a8de7fff023a392ad07505226 motivate (1).
The [fixed-input G239 study][fixed] distinguishes the actual
conjugate from a coefficient-height bound. The [reflected
Legendre study][leg], Lemma 1 at
0d326d3d3a1692958e095b2bb0a5727234a221a3, treats different
substitutions in the inhomogeneous Legendre equation. Here we
distinguish the substitutions by ordered products of peripheral
matrices of (2). The [split endpoint
proposal][split], §2 at bf47867f7d1c5a27619ccf979d7375ac71213bed,
uses the rank-four moments with contact and column differences.
The [two-group proposal][double], (M2)–(M6) at
1c1ba49aa67b20bd869b2acc4024b9ed9e6ce580, gives the rank-five
flat components and the opposite-end perturbation.
Those proposals and the earlier signed and fixed-input results
are treated as unreviewed here. The jump computation, effect
on the raw columns, obstruction and finite controls are proved
directly. No proposed rate or independent validation is used.

Run [replay.py](replay.py) for the matrix identities over Gaussian
integers, represented by real blocks, and [the three controls](controls.md).
The replay checks the commutant dimensions and flag examples,
including the single-flag exception. It also checks a rank-three
subquotient in rank five, a tensor square with a semisimple
twist, and 12,120 formal coefficient tests of (9)–(10).
These include the smallest possible $b,L,H=1,2,3$ respectively,
with the two positive orders $H-b=2$ and $H=3$ at zero.
The difference check solves for $Q$ on coordinate rows for
$2\le L-b\le12$ and every $1\le q<L-b$ and compares all
2,717 remaining entries with the direct column combinations.
The group arguments above prove the assertions for all covers
and all indicated tensor subquotients. The finite checks only
test examples and the sign conventions.

[blocks]: ../DET-proposal-alephnan-20261124-taylor-support/README.md
[fixed]: ../DET-proposal-alephnan-20261211-g239-conjugate/README.md
[leg]: ../../../periods/work/PER-proposal-alephnan-20261211-uniformization/rigidity.md
[split]: https://github.com/alephnan/CatalanTranscendence/blob/bf47867f7d1c5a27619ccf979d7375ac71213bed/approaches/determinants/work/DET-proposal-alephnan-20261212-joint/proof.md
[double]: https://github.com/alephnan/CatalanTranscendence/blob/1c1ba49aa67b20bd869b2acc4024b9ed9e6ce580/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/matrix.md
