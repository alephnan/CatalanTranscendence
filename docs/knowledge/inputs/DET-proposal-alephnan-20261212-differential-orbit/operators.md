# A differential operator and its two boundary spaces

In the [main proof](proof.md), $n=58N$ and $(b,q,g,h)=(9,3,5,3)N$.
Write $t$ for the row variable and $s$ for the column variable.
Let $X$ denote multiplication by $s$, and let
$$
 \mathcal T=s(1-s^2)\frac d{ds}+b-qs-(b+q+1)s^2.                     \tag{O1}
$$
The space $\mathcal D_j$ consists of operators
$\sum_{i+2l\le j}\gamma_{il}X^i\mathcal T^l$ over the coefficient field.
We use both the operators and their matrices on the coefficients in
degrees $0,\ldots,n-1$, with truncation at $n$. No lowering of degree
occurs on a monomial,
$$
           \mathcal T s^i=(i+b)s^i-qs^{i+1}-(i+b+q+1)s^{i+2}.
$$
Consequently matrix products with truncation agree with composition
followed by truncation. Moving $\mathcal T$ past $X$ adds $X-X^3$,
so $\mathcal D_i\mathcal D_j\subset\mathcal D_{i+j}$. Any word of
weight at most $j$ uses $X$ with weight one and $\mathcal T$ with
weight two, and lies in $\mathcal D_j$.

Fix an integer $0\le m<g=5N$. In the row spaces $\mathcal R_l$,
$-m\le l\le m$, keep the degree bounds $<H$ and endpoint orders
$\ge h$ in (4) of the main proof, and change the lower orders to
$A_0+l,A_0+l+1$ and the contact order to $L+l$. The same split
basis construction applies since $0<A_0+l<L+l<C$, giving dimension
$n-2l$. In this note write $D=D_*$.

**Boundary lemma (proved here).** There are rational subspaces
$\mathcal K_m\subset\mathcal K_{\mathbb Q}$ and
$\mathcal L_m\subset\mathcal L_{\mathbb Q}$, each of codimension
at most $5m$ in the indicated space, such that for every
$O\in\mathcal D_m$,
$$
    (Ou,Ov)\in\mathcal K_{\mathbb Q}\quad ((u,v)\in\mathcal K_m),
    \qquad
    (O^t b',O^t a)\in\mathcal L_{\mathbb Q}\quad ((b',a)\in\mathcal L_m).
                                                                         \tag{O2}
$$
We use these inclusions over any extension of $\mathbb Q$ by scalar
extension. The conditions on $\mathcal K_m$ are equations on $u,v$.
Those on $\mathcal L_m$ are equations on the row parameters in the
split basis. Both lists can be taken integral of height $\exp(O(N))$
when $m=o(N)$.

## 1. Adjoint identities

Use $\phi_f(s)=s^b(1-s)^q f(s)$ and
$$
 \begin{aligned}
 W(t)&=\frac{|t|P(t)}{\sqrt{1-t^2}}-\tfrac32{\bf1}_{t>0}D(t),\\
 I_j(P,D)&=\int_{-1}^1 t^{-j}W(t)\,dt,
   &\mu_j(f)&=\int_0^1 s^j\phi_f(s)\,ds .
 \end{aligned}
$$
In this section $M(P,D;f)$ and $A(P;f)$ use (5) with $\phi_f$,
allowing arbitrary polynomial degree. Write $B=M-GA$. For the two
generators take the row operators
$$
 X^*(P,D)=(P/t,D/t),\qquad
 \mathcal T^*(P,D)=
          \big((t-1/t)P',\, (t-1/t)D'+D/t^2\big).                  \tag{O3}
$$
They send $\mathcal R_l$ into $\mathcal R_{l-1}$ and
$\mathcal R_{l-2}$ respectively, whenever the indicated spaces are
in range. In fact the degree caps do not increase, the derivative
in the second action has a factor vanishing at $1$, and
$y=t/\sqrt{1-t^2}$ satisfies $(t-1/t)y'+y/t^2=0$. Thus the new
contact difference for $\mathcal T^*$ is
$(t-1/t)(D-yP)'+(D-yP)/t^2$.

For $J=X,\mathcal T$ and $\lambda_X=0,\lambda_{\mathcal T}=1$, one has
$$
 \begin{aligned}
 M(P,D;Jf)&=M(J^*(P,D);f)-I_1(P,D)\mu_{\lambda_J}(f),\\
 A(P;Jf)&=A((J^*(P,D))_1;f).
 \end{aligned}                                                       \tag{O4}
$$
The same first identity holds for $B$. For $X$ use
$s/(1-ts)=(1/t)((1-ts)^{-1}-1)$ and coefficient extraction.

For $\mathcal T$ write $D_s=(1-s^2)\partial_s-s$, so
$\phi_{\mathcal T f}=sD_s\phi_f$. First use the identity for
multiplication by $s$ at the density $D_s\phi_f$. The scalar integral
of that density is $\mu_1(f)$ by parts and the vanishing of $\phi_f$
at zero. For the other term use
$$
 \int_0^1\frac{D_s\phi_f(s)}{1-ts}\,ds
    =\int_0^1\phi_f(s)\frac{s-t}{(1-ts)^2}\,ds,\qquad
 \frac{s-t}{(1-ts)^2}
        =\big((1-t^2)\partial_t-t\big)\frac1{1-ts}.
$$
Transferring this last derivative to $W(t)/t$ replaces the weight by
$(t^2-1)(W(t)/t)'+tW(t)/t$, precisely the weight of
$\mathcal T^*(P,D)$ by differentiation on each half-interval.
Both integrations by parts have zero boundary terms, by the endpoint
and lower orders. For justification one can use the integrals for
each fixed interior value of the other variable. The only joint
corner to check is $(t,s)=(1,1)$, where
$|s-t|\le 1-ts$ and $1-t^2\le 2(1-ts)$ for $t\ge0$.
The resulting majorants are integrable by $h,q\ge1$ and the
logarithmic estimate in [the real proof](analytic.md).

For the slope use $[s^0]s\,dF/ds=0$ on Laurent series. With
$g=(1-s^2)^{-1/2}$ the expression on the factor opposite $\phi_f$
after moving the derivative is
$$
 -s\frac d{ds}\big((1-s^2)gP(1/s)\big)-s^2gP(1/s)
           =(s^{-1}-s)gP'(1/s),
$$
as desired.

## 2. The boundary conditions

By multiplication or integration by parts,
$$
 \begin{array}{ll}
 \mu_j(Xf)=\mu_{j+1}(f),&
 \mu_j(\mathcal T f)=-(j+1)\mu_j(f)+(j+2)\mu_{j+2}(f),\\
 I_j(X^*(P,D))=I_{j+1}(P,D),&
 I_j(\mathcal T^*(P,D))=(j-1)I_j(P,D)-jI_{j+2}(P,D).
 \end{array}                                                        \tag{O5}
$$
For the last identity integrate the derivative of $W(t)/t$ above.
The lower orders exceed all indices used here. In a word of weight
at most $m$, any scalar correction in (O4) therefore pairs a
combination of $I_1,\ldots,I_m$ on the original row with a
combination of $\mu_0,\ldots,\mu_{m-1}$ on the original column.
Empty lists are used if $m=0$.

On the kernel side impose the following conditions.

* Set the top $m$ coefficients of each of $u,v$ to zero.
* Set $\mu_j(u)=0$ for $0\le j<m$.
* Extend $B(P,D;u)+A(P;v)=0$ from $\mathcal R_0$ to
  $\mathcal R_{-m}$. This costs at most $2m$ equations. A complement
  is given by $m$ new first rows at indices $A_0-m,\ldots,A_0-1$
  and $m$ new pure second rows at indices $L-m,\ldots,L-1$.

These equations are rational. Indeed the labels tested on the
extended space are below $n-m$ before applying any operator, and
contact through degree $L-m-1$ suffices in the calculation of (P2)
in [the arithmetic proof](arithmetic.md). A word of weight at most
$m$ needs no truncation on these pairs. Move each letter in turn
to the row via (O4). Equation (O5) kills the scalar terms and the
final row belongs to $\mathcal R_{-m}$. This proves the first inclusion.

On the row side take parameters $(P,D)$ for $z=(b',a)=(B(P,D),A(P))$
in (5). Impose the following conditions.

* Require $(P,D)\in\mathcal R_m$, at cost $2m$.
* Set $I_j(P,D)=0$ for $1\le j\le m$.
* Set the $B$ and $A$ entries at each of the extra labels
  $n,\ldots,n+m-1$ to zero, at cost $2m$.

Contact of order $L+m$ suffices for the enlarged label list. One
can use the rational formulas (P2) on all rows to impose the extra
conditions after the first step. This gives a subspace in the row
parameters of codimension at most $5m$. Its image is $\mathcal L_m$.
In pairing with an arbitrary input $f$ of degree $<n$, the extra
labels allow us to drop the final truncation of $Of$. Move its
letters to the row as before. Now (O5) kills the scalar terms on
the row side, and the resulting row is in $\mathcal R_0$. Thus the
transpose inclusion holds. The height assertions follow from
[the entry bounds, §6](arithmetic.md), including the beta integrals
$\mu_j$ by expanding $(1-s)^q$ and $I_j$ by the moment formulas.
This proves (O2).

## 3. Finite transfer checks

[The modular replay](operator_check.py) tests (O2) at $N=1$,
$m=1,2,4$ over $\mathbb F_{1000003}$. It builds the restricted
spaces from their split rows, the top and extra labels, and the
two lists of scalar moments. On the kernel side it checks the
residual equations for each monomial $X^i\mathcal T^l$ through
weight $m$. On the row side it checks that every transpose image
annihilates the full kernel. The [output](operator_output.txt)
also gives the dimensions of the two restricted spaces. These
checks exercise the adjoints and truncations, with no inference
about the asymptotic determinant or the prime set.
