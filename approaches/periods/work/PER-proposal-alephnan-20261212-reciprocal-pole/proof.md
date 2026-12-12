# Legendre forms with simultaneous control of six real coordinates

## 1. Rate check and statement

Write $G=L(2,\chi_{-4})$, $L=\log(3/2)$ and
$b=(\log 2,\log 3,\log 5)$. The intended M2 test for fixed
$\kappa\in\mathbb Q$ takes $3g+6\kappa h$ in (1). Once all
logarithms vanish *exactly*, a nonzero value tending to zero
would exclude $G-\kappa\pi^2\in\mathbb Q$. The real estimate
below has positive margin before that elimination. The
logarithm coefficients are still large.

Set
$$
 \alpha=\log(7+4\sqrt3),\quad
 \gamma=\log(5+2\sqrt6),\quad
 \beta=\log(9+\sqrt{80}),\quad \nu=\log(19+\sqrt{360}),
 \quad \sigma=(1+\alpha)/2,\quad \tau=91/50.
$$
The elementary rates to check are
$$
 \sigma<1.817<\tau,\qquad
 \tau-1-(\nu-\beta)>.069,\qquad
 \gamma-\tau>.472.
$$
The first is a lattice bound for the disappearance of one
extra logarithm. The second pays for rounding in two simultaneous
congruences. The third measures the resulting real decay.
All powers below use the Legendre index $n$.

Let $P_j(w)$ denote the shifted Legendre polynomial with $P_j(0)=1$
and put
$$
 S_g=e^{\tau n}|P_n(3)|,\quad
 S_h=e^{\tau n}P_n(-4),\quad E=\frac{e^{\tau n}}{n|P_n(3)|}.
$$

**Theorem, proved here, rung none.** For all sufficiently large
$n$ there is a positive integer $q=q_n$ with
$1-o(1)\le n^{-1}\log q\le\sigma+o(1)$.
For any fixed bounded set of targets in $\mathbb R^6$ and each
target $(a,d,u,v)$ in it, $d\in\mathbb R^3$, there are two forms
$$
       g=qG/3+A L+B,\qquad
       h=-q\pi^2/6+D\cdot b+F,                                   \tag{1}
$$
where $A,B,F$ and the three coordinates of $D$ are integers, with
$$
 (A/S_g,D/S_h,g/E,h/E)=(a,d,u,v)+O(e^{-.06n}).                     \tag{2}
$$
The implied constant is uniform on the bounded set.
Both forms use the **same** integer combination of $P_{n-16},
\ldots,P_{n+2}$ in the integrals below. Its multipliers are
bounded by $e^{(\tau+o(1))n}$. The integer $q$ is unchanged
when varying all six targets.

The scales have log rates $\tau+\gamma<4.113$,
$\tau+\beta<4.708$ and $\tau-\gamma<-.472$, respectively.
In particular one can prescribe both real signs and independent
signs for the four logarithmic coefficients. The seven rational
coordinates $(q,A,B,D,F)$ span rank seven at each sufficiently
large index. Indeed, take the origin and the six unit vectors
as targets. Their six differences have zero $q$ and an invertible
matrix after the real changes of coordinates (2).
The logarithms in the mixed form vanish precisely when
$$
         3A(-1,1,0)+6\kappa D=0.                                  \tag{3}
$$
For $u+2\kappa v\ne0$ the mixed form is nonzero with log decay
$\gamma-\tau$. For example, taking both target log vectors zero
bounds the discrepancy by $O_\kappa((S_g+S_h)e^{-.06n})$.
This does not give (3) for the integer output.
The [reduction](reduction.md) brings the two log vectors to
one smaller scale with separate additional rows.
The [primitive argument](primitive.md) bounds the content in
any prescribed finite list of directions in either version.

**Finite certificates.** The [replay](replay.py) uses the target
$(1,(1,2,3),1,1)$ and the lattice and congruences of the proof.
The table records $\log q$, $\log$ heights and
$-\log$ absolute values, each divided by $n$, after clearing the
fixed denominators $3,6$ and removing the joint content.
See [checks](checks.md) for the precise convention and intervals.

| $n$ | Residue | Height of $g$ | Height of $h$ | Decay of $g$ | Decay of $h$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 96 | 1.819620 | 4.051531 | 4.667621 | .521488 | .521488 |
| 192 | 1.849161 | 4.088562 | 4.694027 | .490386 | .490386 |
| 384 | 1.855842 | 4.096734 | 4.696886 | .485173 | .485173 |

The finite residue rates still exceed the asymptotic upper
rate. The proof uses subexponential factors without assigning
an onset index. In particular (A4) precedes the final clearing
at exceptional primes.

## 2. The two kernels and the logarithms

Put
$$
 H(w)=\frac{\operatorname{atanh}\sqrt{w/3}}{\sqrt{w/3}},\quad
 \Phi_c(w)=\log(1-w/c),\qquad
 T(w)=\sum_{c\in S}m_c\Phi_c(w),
$$
with $H(0)=1$ and
$$
 \begin{array}{c|rrrrrrr}
 c&-9&-2&-3&-4&6&5&-5\\ \hline
 m_c&14&5&-35&-10&-7&10&-10.
 \end{array}
$$
For any polynomial $P$ let $g(P),h(P)$ be the integrals of
$P(w)H(w)/(w+3)$ and $P(w)T(w)/(w+3)$ over $[0,1]$.
[The elementary period computations](periods.md) give
$g(1)=G/3,\ h(1)=-\pi^2/6$.

For a polynomial $R$ use the notation
$$
 Z_c(R)=\int_0^1\frac{R(w)-R(c)}{w-c}\,dw .
$$
Write
$$
 Q=Q(P)=P(-3),\quad B_P=(P-Q)/(w+3)=\sum b_iw^i,\quad
 C_P=\sum\frac{b_iw^i}{2i+1},\quad U_P=\sum\frac{b_i w^{i+1}}{i+1}.
$$
Set $X(P)=C_P(1)$ and $b_c=\log((c-1)/c)$.
Then
$$
 \begin{split}
 g(P)&=Q G/3+2X(P)H(1)-3 C_P(3)L+3 Z_3(C_P),\\
 h(P)&=-Q\pi^2/6+\sum_{c\in S}m_c
       \big((U_P(1)-U_P(c)) b_c-Z_c(U_P)\big).                     \tag{4}
 \end{split}
$$
Indeed $2wH'+H=3/(3-w)$ and $2wC_P'+C_P=B_P$.
Integrate the derivative of $2wC_PH$ for the first equality.
For the second, integrate by parts using
$\Phi_c'=1/(w-c)$. In particular $c=-3$ is included without
an additional denominator beyond those of $U_P$ and $Z_c$.
Every $b_c$ is an integral linear combination of $b$.
The term $2X(P)H(1)$ involves
$2H(1)=\sqrt3\log(2+\sqrt3)$ and will vanish exactly.

## 3. Legendre estimates and exact differences

We use
$$
 P_j(w)=\frac1{j!}\left(\frac d{dw}\right)^j(w(1-w))^j
       =\sum_{i=0}^j(-1)^i\binom ji\binom{j+i}i w^i .
$$
Its generating function is
$\sum P_j(w)t^j=((1-t)^2+4wt)^{-1/2}$ by expanding first in $w$.
Differentiation gives
$$
 (j+1)P_{j+1}=(2j+1)(1-2w)P_j-jP_{j-1},\qquad
 P_{j+1}'-P_{j-1}'=-2(2j+1)P_j,\quad j\ge1 .
$$
Integration of the geometric series gives
$$
 P_j(w)=\frac1\pi\int_0^\pi
  \left(1-2w+\sqrt{(1-2w)^2-1}\cos t\right)^j dt .
$$
Indeed the generating function of these integrals follows by the
tangent half-angle substitution for small series parameter, or by
expanding and integrating even powers of cosine. Thus
$|P_j|\le1$ on $[0,1]$.

For any fixed real $c$ outside $[0,1]$, write
$\lambda_c=x+\operatorname{sgn}(x)\sqrt{x^2-1}$ with $x=1-2c$,
and put
$$
 K_j(c)=\int_0^1\frac{P_j(w)}{w-c}\,dw
       =\int_0^1\left(\frac{w(1-w)}{w-c}\right)^j\frac{dw}{w-c}.
$$
The latter equality follows from $j$ integrations by parts.
For nonzero real constants depending on $c$,
$$
 P_j(c)\sim a_c\lambda_c^j/\sqrt{j},\qquad
 K_j(c)\sim k_c\lambda_c^{-j}/\sqrt{j}.                             \tag{5}
$$
In the first integral for $P_j(c)$ the absolute base has a
unique quadratic maximum at an endpoint, of value $|\lambda_c|$.
In the second for $K_j(c)$ the critical equation
$w^2-2cw+c=0$ has one root inside the interval. The base
there is $1/\lambda_c$ and its absolute value has a strict
quadratic maximum. These statements give (5) by rescaling the
distance from the maximum by $\sqrt j$. After dividing out
the maximal absolute base to power $j$, the integrands nearby
are bounded by a Gaussian in that rescaled variable and converge
up to their common signs to nonzero Gaussian multiples. Outside
a fixed neighborhood the ratio decays geometrically.

For $j\ge2$ define the polynomials
$$
 R_j=(j+1)P_{j+1}-7(2j+1)P_j+jP_{j-1}
       =-2(2j+1)(w+3)P_j,\qquad V_j=R_j-R_{j-1}.
$$
Then $Q(R_j)=0$ and $X(R_j)=-2$.
Indeed $(2j+1)C_{(w+3)P_j}=W_j=P_j+2\sum_{i<j}P_i$ by applying
$2w\,d/dw+1$ to both sides or comparing generating functions.
Now $W_j(1)=1$ and $W_j-W_{j-1}=P_j+P_{j-1}$.
Putting $Y_j=P_{j+1}-P_{j-1}-P_j+P_{j-2}$, we have
$$
 \begin{split}
 g(V_j)&=-6(K_j(3)+K_{j-1}(3)),\\
 h(V_j)&=-\sum_{c\in S}m_c\int_0^1Y_j(w)\frac{dw}{w-c}.             \tag{6}
 \end{split}
$$
The first equality uses (4), the second the derivative
identity and integration by parts. Both $Q$ and $X$ vanish on
these polynomials. In (6) all log coefficients are integers,
and the rational slots use just $Z_c$ applied to integer
polynomials. More explicitly, their $L$ and individual
$b_c$ coefficients are
$$
 6(P_j(3)+P_{j-1}(3)),\qquad -m_cY_j(c),                            \tag{7}
$$
respectively.

We will also use
$$
 \max(|g(P_n)|,|h(P_n)|)\le e^{(-\gamma+o(1))n}.                    \tag{8}
$$
For completeness an ellipse centered at $1/2$ with semiaxes
$(r+r^{-1})/4,(r-r^{-1})/4$ for $1<r<e^\gamma$
stays inside $-2<\Re w<3$. Both kernels are analytic there.
For $H$ use $\int_0^1(1-wt^2/3)^{-1}dt$.
Substitute $w=(2+z+z^{-1})/4$ and truncate the Laurent
series symmetrically to degree $n-1$. By the circle estimates
at $r$ and $1/r$, on $|z|=1$ this gives a polynomial in $w$
of degree below $n$ with error $O_r(r^{-n})$.
Rodrigues' formula makes $P_n$ orthogonal to that polynomial.
Letting $r$ increase to $e^\gamma$ gives (8).
## 4. Exact arithmetic, then real adjustment

The [arithmetic argument](arithmetic.md) constructs $P_*$ as a
combination of $P_n,P_{n+1},P_{n+2}$ with multipliers
$e^{(\sigma+o(1))n}$ or smaller. It proves $X(P_*)=0$ and
$1-o(1)\le n^{-1}\log Q(P_*)\le \sigma+o(1)$. It also supplies
integers $L_*=e^{o(n)}, M=e^{n+o(n)}$ and one residue class
modulo $M$ for each $t_j$ in
$$
         P=L_*\left(P_*+\sum_{j=n-14}^{n+1} t_jV_j\right).
$$
For any such choice of integers the output in (4) has integral
log and rational coordinates, with $X(P)=0$ and the same $q$.

First choose the $t_j$ over $\mathbb R$. Use ten output
coordinates consisting of the $L$ coefficient of $g$, the seven
individual $b_c$ coefficients of $h$, and the two values $g,h$.
All are linear in the polynomial. Divide the first eight rows by
$P_n(3)$ and the corresponding $P_n(c)$ respectively. Divide
the last two by $K_n(3)$ and $K_n(-2)$ respectively.
By (5)–(7), on the first ten consecutive columns $V_j$ the
resulting matrix has an invertible limit. Its rows are nonzero
multiples of geometric rows with ratios
$$
      \lambda_3,\quad (\lambda_c)_{c\in S},\quad
      1/\lambda_3,\quad 1/\lambda_{-2}.
$$
In the last row $c=-2$ alone survives, since every other term
has larger $|\lambda_c|$. The multipliers are nonzero for
the same reason as in the [finite-prime argument](arithmetic.md#3-two-independent-corrections-at-almost-all-primes).
All sixteen columns stay bounded in this scaling.

The scaled $P_*$ coordinates are $O(e^{(\sigma+o(1))n})$.
For the two values this follows from (8) and (5).
For $C_{P_*}(3)$ use (A3) with $t^2$ replaced by $3t^2$ in
the numerator and denominator. For $U_{P_*}(1)-U_{P_*}(c)$
integrate $B_{P_*}$ between $c$ and $1$. The bound
$|P_{n+i}(w)|\le|\lambda_c|^{n+i}$
on this segment, including the endpoints,
follows from §3. If $-3$ lies on the segment, apply the same
bound up to a polynomial factor to the divided difference.
For instance, differentiate the integral for $P_{n+i}$
on a neighborhood of $-3$ within the segment and use the mean
value theorem there. Elsewhere the denominator is bounded away
from zero. The separate $Q(P_*)$ term obeys (A4).

Prescribe $A=aS_g$ and the last two coordinates $uE,vE$.
The log vectors of $b_{-9},b_{-5},b_{-4}$ in the basis $b$ are
$(1,-2,1),(1,1,-1),(-2,0,1)$, with determinant $1$.
Use them alone to represent $dS_h$, taking zero in the four
remaining individual coordinates. Since the smallest
$|\lambda_c|$ of these three is $e^\beta$, the scaled targets
are $O(e^{\tau n})$. Divide the targets by $L_*$, subtract the
scaled $P_*$ contribution and solve on the ten columns,
setting the last six real coefficients to zero.
The real $t_j$ are $O(e^{\tau n})$.

Round each real $t_j$ into its prescribed residue class.
The change in every scaled output is at most
$O(L_* M)=e^{(1+o(1))n}$.
On returning to the scales of (2) the costliest coordinate
change is from $P_n(-9)$ to $S_h$, with relative rate
$1+\nu-\beta-\tau<-.069$. This proves (2).
The polynomial factors in the coefficients of $V_j$ and
the common factor $L_*$ preserve the asserted bound on
the nineteen integer multipliers.
