# A bound for integer linear forms in $1,\pi^2,G$

## 1. Rate check and statement

**Theorem (proved here, M2, author manuscript).** Write
$$
 G=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2}=L(2,\chi_{-4})
$$
for the value at two of the primitive odd character modulo four.
With
$$
        \mu_*=\frac{2607750500}{10981803}<237.462,\qquad
        \omega_*=\mu_*-1<236.462,
$$
for every real $\omega>\omega_*$ and every integer triple
$(a,b,c)$ of sufficiently large height $H_*=\max(|a|,|b|,|c|)$,
$$
                     |a+b\pi^2+cG|>H_*^{-\omega}.                 \tag{1}
$$
The threshold depends only on $\omega$ and is ineffective.
Consequently $1,\pi^2,G$ are linearly independent over
$\mathbb Q$ and
$$
           \mu(G-\kappa\pi^2/16)\le\mu_*
                      \qquad(\kappa\in\mathbb Q).
$$
This argument leaves the exclusion of degree two and transcendence
of $G$ open. It awaits independent review.

**Criterion.** Use positive integers $N$ and
$$
        (n,b,q,g,h,r,k,\ell)=(126,16,0,19,-4,19,-13,25)N.
$$
In the design $b$ denotes an index shift, unrelated to the
coefficient of $\pi^2$ in (1). Let $X_\kappa=G-\kappa\pi^2/16$.
We need some determinant nonzero at each rational specialization,
a common multiplier of log cost at most $(\Lambda+o(1))n^2$,
and log decay at least $(D-o(1))n^2$ within $e^{-\rho n}$
of $X_\kappa$. After normalizing the determinants to total degree
$\le dn$ in the argument and slope, the sufficient inequality
for (1) is $(\omega+1)(D-\Lambda)>d\rho$. The certified rates are
$$
 \begin{aligned}
 D&=2.02603420,\qquad \Lambda=2.01034591,\qquad
 \eta=D-\Lambda=0.01568829,\\
 d&=107/126,\qquad \rho=4.38687,\qquad d\rho/\eta=\mu_* .
 \end{aligned}
$$
The [exact replay](replay.py) checks these inequalities. The passage
from pointwise real parameters to growing rational slopes uses
interpolation and total degree, proved in [the uniform argument](uniform.md).

**Finite comparison.** The [primitive calculations](finite.md) at
$\kappa=11/13$ use three smaller shapes with rounded parameters.
For the raw undeleted determinant $D_0$ and its primitive multiple
$P=fD_0$ with positive leading coefficient, the columns give
$-\log|D_0(X_\kappa)|$, $\log|f|$, $-\log|P(X_\kappa)|$ divided
by $n^2$.

| $(n,b,q,g,h,r,k,\ell)$ | Degree | Raw decay | Primitive cost | Net |
|---|---:|---:|---:|---:|
| $(16,2,0,2,0,2,-2,3)$ | 14 | 1.7876821 | 1.8457788 | −0.0580967 |
| $(32,4,0,5,-1,5,-3,6)$ | 27 | 1.8991983 | 1.9189217 | −0.0197233 |
| $(63,8,0,10,-2,10,-7,13)$ | 53 | 1.9660499 | 1.9665446 | −0.0004947 |

All three finite margins are negative. The [Taylor comparison](controls.md)
includes the exact design at $N=1$. Neither comparison supplies
an asymptotic inequality.

**Closest predecessor.** The [first all-slope manuscript][prior]
uses a positive difference order, smaller relative pole and
a common line in the first reduction. Its stated uniform threshold
is $1218888287/2503713$. We instead let $h<0$, take $q=0$, remove
whole multiples of $p$ at each endpoint and use the [Laurent
reduction](../laurent.md) even with pole order larger than $p$.
This leaves just three residual orders to charge. The trial uses
new lengths, a split of the terminal pair at $1$ and a refined
grid with the [quadratic interpolation](../m1/surface.md#6-quadratic-interpolation-on-interior-edges)
from the four-component calculation. The earlier manuscript is unreviewed and used for
comparison and as a starting point for the proofs and checks.
We prove the needed statements here, with no priority claim.

## 2. Which minors are needed?

Set $L=142N$, $H=157N$, $A=B=35N$, $h_P=-17N$, $h_D=9N$.
Use the $2n$ rows
$$
 \begin{array}{ll}
 (P,D_*)=(t^i(1-t)^{8N}/(1+t)^{25N},0)&(35N\le i<174N),\\
 (P,D_*)=(0,t^i(1-t)^{9N})&(35N\le i<148N).
 \end{array}
$$
There are $139N$ first-component rows and $113N$ second-component
rows. In the other notes $D_*$ is called $D$. The two groups
of columns, moments then contacts, take the following values for $b\le j<L$.
$$
 \begin{aligned}
 F_j(x)&=M^0(P,j)-\tfrac32 Z^0(D_*,j)+4x W_j(P),\\
 C_j&=[t^j]_0(tP/\sqrt{1-t^2}-D_*)+\kappa W_j(P),\qquad
 W_j(P)=[t^j]_\infty P/\sqrt{1-t^{-2}} .
 \end{aligned}
$$
Both square roots have constant coefficient one at the indicated
end. The rational arrays are defined in [the common formulas](../digits.md)
and [the rank argument, (R1)](rank.md). In particular $M^0$ is
evaluated on the principal part of $P$ as well as its polynomial
part. The shift $f\mapsto\Delta f$ of the companion notes simply
starts a sequence at $b$, since $q=0$.

Write $\mathcal A_\kappa(x)$ for this matrix. A permitted minor
$P_{I,J}(x,\kappa)$ deletes $e\le6$ first-component rows $I$ and
$e$ moment columns $J$. Eliminating $n-r$ contacts by the triangular
block in [§6 of the rank argument](rank.md) preserves these minors
up to sign. The first $r$ contacts are precisely $\kappa W_j$.
Normalizing them to $W_j$ gives a polynomial $R_{I,J}$ with
$P_{I,J}=\kappa^r R_{I,J}$. Each nonzero term in the expansion
of $R_{I,J}$ uses at most one parameter from each of the last
$n-r$ pairs of labels and none from the first $r$, since two uses
of the same $W_j$ give proportional columns. This is the basis of
the total degree bound in [the uniform argument](uniform.md).

## 3. Proof inputs and consequences

* [The rank argument](rank.md) supplies a permitted minor nonzero
  at every complex $x$ for every nonzero $\kappa$. Its Wronskian
  count allows the negative value of $h$ under an explicit degree
  inequality. [The zero-slope extension](uniform.md) treats the
  normalized family at $\kappa=0$.
* [The arithmetic bound (A1)](arithmetic.md) uses the [local
  formulas](digits.md). One positive integer $D_N$ clears
  the coefficients of every $R_{I,J}$ in both variables, with
  $\log D_N\le(\Lambda+o(1))n^2$.
* For fixed real $\kappa\ne0$, add $\pi^2/4$ times the matching
  contact to every retained moment column. By [identity (3)](digits.md)
  this gives the finite-part physical moment plus $4\epsilon W_j$
  at $x=X_\kappa+\epsilon$. By [the Taylor estimate (M1)](matrix.md),
  uniformly in the deletions,
$$
     \sup_{|\epsilon|\le e^{-\rho n}} |P_{I,J}(X_\kappa+\epsilon,\kappa)|
                    \le \exp((-D+o(1))n^2).
$$
  The [trial](surface.md) and [energy lemma](../energy.md) bound
  the Taylor determinant. Removing the factor $2^{225N^2}$ in
  (M5a) is included in $D$. The shear (M7) controls complex
  displacements, and coefficient extraction in (M8) handles
  the required minors.

[The uniform proof](uniform.md) combines these inputs to establish
(1), including $c=0$ by an elementary estimate for $\pi^2$.
Taking multiples of a proposed nontrivial rational relation
after clearing denominators proves independence.

For the exponent statement write $\kappa=r_0/s_0$ with
$r_0,s_0\in\mathbb Z$, $s_0>0$, and take integers $u,v$ with
$v\to+\infty$. For $|X_\kappa-u/v|\le1$, the triple
$(-16s_0u,-r_0v,16s_0v)$ has height between $16s_0v$ and
$O_\kappa(v)$ and gives $16s_0v(X_\kappa-u/v)$.
For any $\mu>\mu_*$ take $\omega_*<\omega<\mu-1$ in (1).
It follows that $|X_\kappa-u/v|>v^{-\mu}$ for all sufficiently
large $v$, as claimed.

[prior]: https://github.com/alephnan/CatalanTranscendence/blob/f08cd0420bacaf192b92a1e1f81e7ae52856b3f3/approaches/determinants/work/DET-proposal-alephnan-20261212-all-slopes/uniform.md
