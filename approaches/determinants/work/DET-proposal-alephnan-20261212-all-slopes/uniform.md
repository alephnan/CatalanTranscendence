# A uniform measure for the three numbers

## 1. Statement and rate check

**Proved here, M2, author manuscript.** Put $G=L(2,\chi_{-4})$ and
$$
  \omega_*=\frac{1221392000}{2503713}-1
           =\frac{1218888287}{2503713}<486.833 .
$$
For every real $\omega>\omega_*$ and every integer triple
$(a,b,c)$ of sufficiently large height $H_*=\max(|a|,|b|,|c|)$,
$$
                 |a+b\pi^2+cG|>H_*^{-\omega}.                  \tag{V1}
$$
The threshold depends only on $\omega$ and is ineffective. This
also gives independence by taking multiples of a proposed relation.
Here the zero-slope case follows from the same determinant argument.

Use [the main proof, §§1–3](proof.md) with the same allowed minors,
normalizations, primitive controls, $n=63N$ and $r=7N$. The argument
uses $b$ for a design parameter inside that construction. In the
integer triple it denotes the coefficient of $\pi^2$.
One clearance for both variables costs $\Lambda=2.16742762$ per
$n^2$, against decay $D=2.17577333$. The additional cost for a
triple with small linear form will be at most
$d n\log(16H_*)$ where $d=(n-r)/n=8/9$. With $\rho=4.58022$ we need
$$
             \frac{d}{D-\Lambda}<\frac{\omega+1}{\rho},
$$
which holds exactly for $\omega>\omega_*$. The gain of one
in the numerator on the right comes from total degree in the two
variables. Large slope and a large displacement from the center
cannot both be charged the full degree.

## 2. A polynomial family through slope zero

In the full matrix replace each of the first $r=7N$ filtered
contact columns $\Delta C_j$ by $\Delta W_j$. Indeed on this
range $b+q+j<B=A=18N$, so the former are exactly
$\kappa\Delta W_j$ by the orders of $D$ and $yP$. Perform the
replacement at every $\kappa$, including zero. For the resulting
minors $R_{I,J}(x,\kappa)$ the polynomial identity is
$$
             P_{I,J}(x,\kappa)=\kappa^r R_{I,J}(x,\kappa).
$$

Each $R_{I,J}$ belongs to $\mathbb Q[x,\kappa]$ and has **total**
degree at most $m=n-r$. Every nonconstant contribution from a column
uses $\Delta W_j$ with scalar $4x$ or $\kappa$. Two uses at the same
label give proportional columns and zero determinant. The first $r$
labels are already present through the normalized contacts, all of
which are retained.

For $\kappa\ne0$ the existence of a nonzero permitted minor at every
complex $x$ follows from [the rank proof](rank.md). At zero one must
prove nonvanishing for the normalized family separately.

**Claim.** At $\kappa=0$, for every $x\in\mathbb C$ and positive
integer $N$, the normalized matrix has corank at most six and some
permitted normalized minor is nonzero.

We give the proof with the notation and calculations of
[the rank argument](rank.md). In particular $Q=(1-z)^q$ and
$$
 (A,B,b,q,L,H,h_P,h_D,\ell)=(18,18,9,2,74,83,-2,6,8)N .
$$
Consider a pair $(P,D)$ in the left kernel. The last $n-r$
contact columns require
$$
                 [z^u]Q(yP-D)=0,\qquad B\le u<L.
$$
All coefficients below $B$ already vanish. If $P=0$, it follows
that $D=O(z^L)$. The $g+k=3N$ possible tails are independent
on the moment columns by §2 of the rank argument. Hence $P\ne0$
for every nonzero pair.

Keep $U$ equal to the truncation of $QPa$ to powers of degree
at least $b+q$ at infinity, exactly as in that proof. The new
first $r$ contact columns impose
$$
     [z^{b+q+j}]QPa=(-1)^q\Delta W_j=0,\qquad 0\le j<r,
$$
so the polynomial $U$ has order at least $B=b+q+r$ at zero.
It is nonzero for a nonzero kernel pair, since
$\deg_\infty QP=A+h_P+q+\deg P_1=B+\deg P_1$ and $a(\infty)=1$.
Consequently the rational row space $\mathscr V$ and the map
$C\mapsto U$ still have the injectivity in §2. In (R3) take
$$
               \lambda=0,\qquad Y=(0,0,1,3y/2,0)^t.
$$
Now $CY=3Q(yP-D)/2=O(z^L)$. All other formulas of (R2)–(R3)
are unchanged, including $CE=O(z^{b+q-1})$ at infinity.

The differentiation, regularization at $-1$ and Wronskian
nonvanishing in §3 apply unchanged. In particular $KY'=NY$
with the matrix $N$ of that differential system. The degree bounds
of §4 use the same columns at infinity, and every determinant is
cleared by $(1+z)^\ell$.

* For five-row determinants use $F,Y,e_2,e_5,e_4$ at zero, of
  determinant $\pm1$. The orders on each starting row are at
  least $L,L,0,B,A$, respectively. These persist under all
  applications of $\nabla$, since the fifth component evolves by
  $K\,d/dz$ and the fourth by $K\,d/dz+1$. At one the orders on
  components two, three and four are at least
  $q,h_D+q,h_P+\ell+q$. The sum of the two lower bounds is
$$
         2L+B+A+2h+\ell+3q=202N=\mathcal B_5+\ell .
$$
  Thus (R4) persists. At infinity (R5) gives degree at most
  $202N-5+2s$ for total derivative order $s$.

* If $QB_*=c_0 U$ for a constant $c_0$, project the columns as
  in §3. For $c_0\ne0$ use the projected $F,Y,e_2,e_4$ at zero,
  of determinant $\pm c_0$. The order is at least $2L+A$ there.
  For $c_0=0$ we have $D=0$, so $CY=O(z^L)$ gives
  $QP=O(z^{L-1})$. Use the projected $F,e_2,e_4,e_5$, of
  determinant $\pm1$. The order is at least $2L-1+B$ there,
  using $U=O(z^B)$. In both cases count just $q$ and
  $h_P+\ell+q$ at one. We require no vanishing of $U$ at one.
  Thus the sum is at least $176N-1$. The degree upper bound
  for the four successive rows $C_0,\ldots,C_3$ is
  $\mathcal B_4+\ell-4+2(0+1+2+3)=117N+8$. This is strictly
  smaller, contradicting the nonzero projected determinant
  of §3 for any such nonzero $C$.

We can therefore use the five-row argument in §5. The rational
span has dimension at most three, since four independent rows
would give a stable span, contradicting the nonzero successive
determinant. If the kernel dimension over constants were greater
than six, the two limiting maps at infinity would give a nonzero
starting row with all exponents improved by two. The determinant
of the five successive rows would have degree at most $202N+5$.
At zero the leading terms of $CF,CY$ still have common order
bound $L$, giving the extra order one as in §5. The order gain
at $-1$ remains five by the regularization there. The sum of
required orders is thus at least $202N+6$, a contradiction.

Finally the $n-r=56N$ contact pivots in §6 are unchanged and
the Gram calculation on the first $r$ contacts uses scalar
$(-1)^q$ in place of $(-1)^q\kappa$. Indeed the test polynomials
$P_1=z^i(1+z)^\ell$, $1\le i\le r$, have degree at most
$15N<67N$. After column reversal the Gram weight is
$t^2(1-t)^{8N}/(\pi\sqrt{1-t^2})$ on $(-1,1)$. Thus the
normalized contact columns are independent, and the same basis
extensions retaining the tail rows and all contact columns give
the required nonzero minor.

## 3. One integer multiplier

Apply [the arithmetic proof](arithmetic.md) first to the original
minors at integer $x$ and **positive integer** $\kappa$. Its losses
are uniform over this set, including the lower-order terms. Indeed
in [the local bounds](digits.md) there are no primes in the
denominator of $\kappa$. Its contribution to the fixed vectors in
the dyadic argument has nonnegative valuation. The odd-prime
formula (10) accepts every reduction of $\kappa$ and the dimension
counts (A4)–(A5) use the common coefficients across residues at
that reduction. The local solutions may vary, while the lower
bounds on their dimensions are independent of the parameters.
No step divides by $\kappa$. In particular the product of the
indicated prime powers clears all these **values** at once.

Each old minor has degree at most $n$ in each variable.
Integrality of a polynomial on the integer grid
$\{0,\ldots,n\}\times\{1,\ldots,n+1\}$ then gives integral
coefficients after multiplication by $(n!)^2$. Take forward
differences in both coordinates in the bases $\binom xi$ and
$\binom{\kappa-1}j$. The extra logarithmic cost is $o(n^2)$.
Removing the monomial $\kappa^r$ shifts coefficient indices only.
This gives a single positive integer $E_N$ such that
$$
      E_N R_{I,J}\in\mathbb Z[x,\kappa],\qquad
      \log E_N\le(\Lambda+o(1))n^2.                            \tag{V2}
$$

## 4. Uniform analytic bound

Write $\Pi=\pi^2/16$. For each permitted minor form the polynomial
$$
      T_{I,J}(t,u)=R_{I,J}(G-t\Pi+e^{-\rho n}u,t).
$$
Its total degree is at most $m=dn$. For each fixed real $t\in[1,2]$,
[the Taylor determinant estimate (M1)](matrix.md) and
[the trial for real parameters](surface.md) imply
$$
       f_N(t)=\max_{I,J}\ \max_{|u|\le1}|T_{I,J}(t,u)|
                 \le \exp((-D+o_t(1))n^2)
$$
with $u$ complex. Removing $t^r$ in fact only helps on this interval.
No uniformity in $t$ is assumed. At each $N$ the function $f_N$ is
continuous by uniform continuity on a compact product and the
finite number of minors.

Fix $\delta>0$. For $k=1,2,\ldots$ the closed sets
$$
 \{t\in[1,2]: f_N(t)\le\exp((-D+\delta)n^2)
                                       \text{ for every }N\ge k\}
$$
cover $[1,2]$. Some one of them contains a closed interval of
positive length $l$. Otherwise one could recursively choose nested
closed intervals of positive length avoiding each successive set,
contradicting compactness. On the resulting interval, for each
$N\ge k$, the Cauchy coefficient bound in $u$ bounds every
$[u^i]T_{I,J}$ by $\exp((-D+\delta)n^2)$ in absolute value.

Interpolate each such coefficient in $t$ on $m+1$ equally spaced
points of that interval. Every Lagrange basis polynomial has
coefficient sum in absolute value at most $(3m/l)^m$, since its
numerator is a product of $m$ factors $t-t_j$ with $|t_j|\le2$,
and the distances between distinct nodes are at least $l/m$.
The log cost of $(m+1)(3m/l)^m$ is $o(n^2)$ for fixed $\delta$.
Letting $\delta$ decrease to zero proves
$$
 \max_{I,J,\ i+j\le m}\big|[u^it^j]T_{I,J}\big|
                      \le\exp((-D+o(1))n^2).                   \tag{V3}
$$
Summing the $O(n^2)$ monomials, at any complex $t,u$,
$$
 |T_{I,J}(t,u)|\le\max(1,|t|,|u|)^m\exp((-D+o(1))n^2)
$$
with uniform remainder. This includes $t=0$ without a Taylor
frame at that parameter.

## 5. The integer contradiction for $c\ne0$

Choose $v$ with $d/(D-\Lambda)<v<(\omega+1)/\rho$. Set
$N=\lceil v\log H_*/63\rceil$, so that $n/\log H_*\to v$.
Suppose (V1) fails and put
$$
  x=-a/c,\qquad t=-16b/c,\qquad
  u=e^{\rho n}(x-G+t\Pi)=-e^{\rho n}(a+b\pi^2+cG)/c .
$$
For large $H_*$ the inequality $\rho v-\omega<1$ gives
$|cu|\le H_*$. Thus $|c|\max(1,|t|,|u|)\le16H_*$.
By §2 choose a permitted minor nonzero at $(x,t)$. Total
degree and (V2) make $c^m E_N R_{I,J}(x,t)$ a nonzero integer.
By §4,
$$
 \begin{aligned}
 1 &\le |c|^m E_N |T_{I,J}(t,u)|\\
   &\le (16H_*)^m\exp((\Lambda-D+o(1))n^2)
    =\exp((d/v+\Lambda-D+o(1))n^2)<1
 \end{aligned}
$$
for sufficiently large $H_*$. This proves (V1) for $c\ne0$.

## 6. A separate estimate for $\pi^2$

For $c=0$ in the linear form $a+b\pi^2+cG$, the following
estimate suffices since $\omega_*>100$. Put $H_*=\max(|a|,|b|)$ for
$a,b\in\mathbb Z$. For every $\mu>100$ and all sufficiently
large $H_*$,
$$
                   |a+b\pi^2|>H_*^{-\mu}.
$$

Use [Beukers’s double integral](https://doi.org/10.1112/blms/11.3.268) for $\zeta(2)$. For a positive
integer $j$ put $d_j=\operatorname{lcm}(1,\ldots,j)$ and
$$
   L_j=6d_j^2\int_0^1\int_0^1
      \left(\frac{x(1-x)y(1-y)}{1-xy}\right)^j
       \frac{dx\,dy}{1-xy}.
$$
This equals $U_j+V_j\pi^2$ for integers $U_j,V_j$, with
$|V_j|\le d_j^2 16^j$. Indeed set
$$
  P_j(x)=\frac1{j!}\frac{d^j}{dx^j}(x^j(1-x)^j)
         =\sum_{i=0}^j(-1)^i\binom ji\binom{j+i}i x^i.
$$
Integrating by parts $j$ times at fixed $0<y<1$ replaces
the $j$th power in parentheses by $(-1)^j P_j(x)(1-y)^j$.
Boundary terms vanish by the two factors of order $j$, and
the resulting integral is absolutely convergent. Every monomial
integral is $Z(u,v)$ of [the local formulas](digits.md) with
$0\le u,v\le j$. Its rational part has denominator dividing
$d_j^2$, and its coefficient of $\pi^2/6$ is zero or one.
The sums of absolute coefficients are at most $8^j$ for $P_j$
and $2^j$ for $(1-y)^j$, giving the claim.

For $t=\sqrt{xy}$ the expression in parentheses is at most
$t^2(1-t)/(1+t)$ by $x+y\ge2t$. This last function has maximum
$((\sqrt5-1)/2)^5<1/10$ on $[0,1]$, by differentiation.
On $[1/3,2/3]^2$ the original expression is at least $4/81$.
Since $\log d_j=j+o(j)$ by the [prime number theorem, DLMF
(25.16.1) and (25.16.3)](https://dlmf.nist.gov/25.16.i),
for large $j$ we have
$$
          e^{-4j}<L_j<e^{-j/4},\qquad |V_j|<e^{6j}.
$$
Here $\int_0^1\int_0^1(1-xy)^{-1}\,dx\,dy=\pi^2/6$ is finite.

If $b=0$ the estimate is immediate. Otherwise take
$j=\lceil 10\log H_*\rceil$. If $|a+b\pi^2|\le H_*^{-\mu}$,
then
$$
 |bL_j-V_j(a+b\pi^2)|\le H_*e^{-j/4}+e^{6j}H_*^{-\mu}<1
$$
for large $H_*$. The expression inside absolute values is
integral, hence zero. But then
$e^{-4j}<|bL_j|\le e^{6j}H_*^{-\mu}$, impossible for large
$H_*$ since $\mu>100$.

## 7. Finite controls

The [line check](uniform_check.py) specializes the full and reduced
arrays of [the primitive controls](finite.md) at $\kappa=0,1$.
The reduced intercept is affine in $\kappa$ because the contact
pivots are constant and their rows have no parameter. On both
arrays the script checks the exact multiplier $4$ between the two
slopes for labels below $r$, then takes the normalized contacts
there. It computes both determinants on
$(x,\kappa)=(x_0,\kappa_0)+z(s,t)$ at each of the three sizes and
two primes. The [transcript](uniform.txt) lists $x_0,\kappa_0,s,t$,
the sign relating the two determinants, and the reduced constant
and top coefficients modulo the stated prime. All 30 coefficient
lists agree up to sign and have degree $n-r$. In particular the
line $\kappa=0$ has the indicated degree on these samples. These
finite checks neither establish the universal rank bound nor
control the asymptotic error.
