# A proposed irrationality exponent below 224.69 for Catalan’s constant

## 1. Rate check

**Conditional, target M1.** Assume (2) of §3 and the four uniform block bounds in [the endpoint transfer, §5](jets.md) on the same auxiliary arc and disk for each fixed $\sigma>0$, at every sufficiently large scale $N/128$. Under these hypotheses the irrationality exponent of
$G=L(2,\chi_{-4})=\sum_{j\ge0}(-1)^j/(2j+1)^2$, for the primitive
odd character of conductor four, satisfies
$$
 \mu(G)\le \frac{22101261341}{98363888}<224.69 .
$$
In particular $|G-a/b'|>(b')^{-224.69}$ for all integers $a$
and all sufficiently large positive integers $b'$. The target is M1.
We draw no conclusion about higher algebraic degrees or independence
of $1,\pi^2,G$.

Take $S=128$, $S\mid N$ and
$$
 (n,b,q,g,h,\kappa)=(7424,1118,405,676,490,74)\frac NS,\qquad
 d=\frac{n-g-\kappa}N=\frac{3337}{64}.
$$
We change the respective vanishing orders of two polynomials in each
row of the mixed-moment pencil from $h,h$ to $h+\kappa,h-\kappa$.
The compensating shifts preserve the number of rows, create extra
first-digit divisibility, and reduce the polynomial degree.
Analytically the shift costs a determinant of $\kappa$ endpoint
Taylor coefficients. The proposed uniform bound uses a fixed circle about one and the jump on the positive slit.

Section 6 reruns the rational-approximation argument of [Litsey G239, Proposition 2.1][paper] for this pencil. The enlarged disk can contain zeros. At each rational input Result R supplies a minor with nonzero value there, while the disk bound applies to every allowed minor. The base determinant decay $D$, the correction $J_0$ for
the change of basis, the jet cost $F_1$, the disk cost $F$ and the
log clearing $\Lambda$ are given per $N^2$. The negative log
radius $\rho$ and its reduction $\delta$ are given per $N$.
We need
$$
 \eta=D+J_0-F_1-\Lambda-F>0,\qquad
 \mu>\frac{d(\rho-\delta)}{\eta}.
 \tag{1}
$$
Use
$$
 \begin{aligned}
 D&=6548.63082,&J_0&=972.88689,&F_1&=4.91496,\\
 \Lambda&=7455.00619,&\rho&=266.07372,&\delta&=1.15,\\
 F&=0.11913,&\eta&=61.47743 .
 \end{aligned}
$$
The threshold is $224.688773394\ldots$. The positive margin yields a bound once the two uniform estimates hold. Multiplication by the common clearing for integer values
and by $(dN)!$ clears the coefficients. For every nonzero polynomial
take coefficients in ascending powers, divide by their positive gcd
and choose the leading coefficient positive. This operation can only
improve the upper bound. We use bounds before division by the gcd.

**Controls and provenance.** The [replay](replay.py) checks the rate
from [Litsey v7, Proposition 2.2 and §8](https://hexagonmath.org/pdf/2610.00187v7)
as $269.78696586\ldots$ and the [G239, §§2–3, 8][paper] rate as
$238.97906222\ldots$ for stride four. The unreviewed
[equal-order stride-128 manuscript][equal] at
a39b7706490ecbeb56aa2d0a981cc5c7cdff11d1 gave the threshold
$237.969593887\ldots$, with first-digit saving $22.91807794\ldots$.
Here the saving exceeds $28.0454579$. The raw dyadic costs have
different basis conventions. The change of basis in (1) precisely
accounts for the difference in normalization.

G239 at e0600b0eb920c02237c14515057b77f2638423e8 is unreviewed by this repository. It provides method and comparison. The hypotheses above refer directly to this design and its auxiliary parameters. The equal-order manuscript and this package share the proposed analytic argument for the base matrix at every offset. The [endpoint argument](jets.md) treats the additional growing Taylor block. The outstanding estimates and review scope are recorded in [scope.md](scope.md).

The [finite displays](output.txt) use the Gaussian product of §5
with $k=l$ near the maximizing point of the fine bound.
The four columns on the right are logs divided by $N^2$. They
include the exact basis determinant (J2), the displayed bound for
the endpoint factors and coefficient clearing. Other lower-order
terms in the proof are omitted. The table evaluates the terms in the rate formula. It contains no numerical evaluations of the moment determinants. The estimates in §5 range over all $k,l$.

| $N$ | $k$ | Gaussian | Endpoint | Basis | Coefficient clearing |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4096 | 447 | 0.11949281 | 4.91315097 | 972.87396182 | 0.14348529 |
| 16384 | 1787 | 0.11920938 | 4.91450111 | 972.88366315 | 0.04028301 |
| 65536 | 7150 | 0.11912485 | 4.91483864 | 972.88608849 | 0.01117369 |

## 2. Two row spaces

Use the construction of [OpenAI, §2][oai] at
adc7f1241b42e322a6451854ab7e4b4c146bf78a and the method of
[Sean Litsey, G239][paper] at e0600b0eb920c02237c14515057b77f2638423e8.
Set
$$
 L=n+b+q,\quad C=L+g,\quad H=C+h,\quad A_0=b+q+2g,\quad
 h_P=h+\kappa,\quad h_D=h-\kappa .
$$
For $0\le j<n$ take $B_j(s)=s^{b+j}(1-s)^q$.
The moment functional on a row pair $(P,D_*)$ is
$$
 M_j(P,D_*)=
 \int_{-1}^1\int_0^1
 \left(\frac{|t|P(t)}{\sqrt{1-t^2}}-\frac32{\bf1}_{t>0}D_*(t)\right)
       \frac{B_j(s)}{1-ts}\,ds\,dt .
$$
Use the affine continuation $M_j+(X-G)L_j$ with
$$
 L_j(P)=4[t^0]\frac{P(1/t) B_j(t)}{\sqrt{1-t^2}} .
$$
Both families satisfy the contact
$tP/\sqrt{1-t^2}\equiv D_*\bmod t^L$. Thus they have rational
affine continuations by [the moment calculation, §1](digits.md),
which also treats the raw columns $s^v$ for $b\le v<L$.

The **base matrix** $\mathcal A(X)$ has common order $h$.
Write $d_i=|i-g|$ for $0\le i<n$ and take
$$
 P_i(t)=(1-t)^h t^{C-1}T_{d_i}(1/t),\qquad
 D_i(t)=(1-t)^h t^{C-1}\operatorname{sgn}(i-g)U_{d_i-1}(1/t).
$$
Here $T,U$ are Chebyshev polynomials of first and second kind,
$U_{-1}=0$. With $w=t/(1+\sqrt{1-t^2})$ we have
$tP_i/\sqrt{1-t^2}-D_i=t^C(1-t)^h w^{i-g}/\sqrt{1-t^2}=O(t^L)$.
Write $L_X$ for the matrix of these base slopes.

The **split matrix** $\widehat{\mathcal A}(X)$ has rows of two types.

* For $A_0\le i<C-\kappa$ take $P=t^i(1-t)^{h_P}$. Prescribe
  $D_*$ through degree $L-1$ by contact, then choose coefficients
  through degree $L+h_D-1$ for divisibility by $(1-t)^{h_D}$,
  with all higher coefficients zero. Explicitly, divide the
  prescribed series by this factor, truncate below $L$, and multiply
  back. The extension acts integrally on the given coefficients.
* For $L\le i<C+\kappa$ take $P=0$ and $D_*=t^i(1-t)^{h_D}$.

The two index ranges are separate labels. These rows form a basis
of all pairs satisfying contact, the two endpoint orders, support
of $P$ in $[A_0,H)$ and of $D_*$ in $[A_0+1,H)$. This follows by
first prescribing $P$, then the tail of $D_*$. Their number is
$(n-g-\kappa)+(g+\kappa)=n$. For increasing sets $I$ from the
first row range and $J\subset\{0,\ldots,n-1\}$, $|I|=|J|=e\le2$,
use the family
$$
 P_{I,J}(X)=\det\widehat{\mathcal A}(X)_{I^c,J^c}
      \in\mathbb Q[X],\qquad \deg P_{I,J}\le dN .
$$
The degree bound holds because the second row range has zero slope.

The argument uses the following three inputs.

* **R, nonvanishing.** At every complex $x$ some $P_{I,J}(x)\ne0$.
  The [rank proof](rank.md) adapts the four-row Wronskian of the
  [earlier rank proposal][rank]. The indices can depend on $x$.
* **A, arithmetic.** The [arithmetic proof](arithmetic.md) gives
  a common coefficient multiplier of log at most $(\Lambda+o(1))N^2$
  after arbitrary allowed deletions.
* **K, analytic hypothesis.** Section 3 needs one arc for every large scale,
  the step offsets, and both kernel arguments at fixed auxiliary decay.
  The proposed proof uses the [certified curve](curve.md), [base matrix](rh.md),
  [compactness argument](compact.md) and [local bounds](local.md).
  The [endpoint transfer](jets.md) derives the four block bounds from
  the compact estimates on the normalized matrix and its inverse,
  on that same arc. This uses stronger input than (2) by itself.
  The bound in §1 remains conditional pending independent review.


## 3. Analytic estimates needed on one arc

Use the auxiliary matrix $A(\alpha,\beta)$ of [G239 §5.1][paper]. It uses $t=2x/(1+x^2)$ with row density
$$
 w_{\alpha,\beta}(x)x^{i-g}(1-t)^ht^{C-1}\frac{4|x|}{(1+x^2)^2}\,dx,
 \qquad
 w_{\alpha,\beta}(x)=
 \begin{cases}
 1/2 &x<0,\\
 -\alpha\beta/4 &0<x<1,\\
 -\alpha/4 &x>1 ,
 \end{cases}
$$
against the same $\int_0^1 B_j(s)/(1-ts)\,ds$. This is affine separately in each auxiliary variable. On each branch the Jacobian gives $|t|\,|dt|/\sqrt{1-t^2}$. The negative branches average the reciprocal powers. The positive ones at $\alpha=1,\beta=-5$ combine them with weights $5/4,-1/4$, so $A(1,-5)=\mathcal A(G)$ entrywise.

Write $g_j$ for the functions of the curve, $\gamma=g/n$, $z_2=z+\sqrt{z-1}\sqrt{z+1}$ on the upper half-plane with the principal branches. Extend the real rates below by reflection.
$$
 \begin{aligned}
 r&=-58\Re g_4,&
 c_1&=58(\Re g_1-\gamma\log|z_2|),&
 c_2&=58(\Re g_2+\gamma\log|z_2|),\\
 c&=\max(c_1,c_2),&
 H_i(z)&=r(z)+c_i(z)+\frac{h+q}N\log|1-z|-\frac{H-b}N\log|z|.
 \end{aligned}
$$
For $\det A\ne0$, set
$$
 K_N(\xi,\zeta)=\sum_{j,i=0}^{n-1}\xi^j(A^{-1})_{ji}T_{|i-g|}(\zeta).
$$

**Result K (required estimate).** For each fixed $\sigma>0$, there exists a closed arc of positive length of $|\alpha|=1$ that can depend on $\sigma$. For all sufficiently large integral scales $N/S$, uniformly on that arc and $|\beta|\le e^{-\sigma N}$, we have
$$
 \det A\ne0,\qquad |\det A|\le e^{(-D+o(1))N^2},
 \qquad
 |(\zeta-\xi)K_N(\xi,\zeta)|\le C_* e^{N(r(\xi)+c(\zeta))}.
 \tag{2}
$$
The last bound is for nonreal $\xi,\zeta$ on any fixed compact set avoiding the finitely many marked points of the curve. Its constant and first index can also depend on the compact set.

For the proposed derivation of (2), the integer design uses index $j=N/S$, parameter $\sigma S$ and rate $S^2D$. The common arc must support every step of the determinant telescope and the two-variable numerator bound. At earlier indices the allowed $\beta$-disk grows. Constants and starting indices may depend on fixed $\sigma$ until the limit in §6. The [curve certificate](curve.md) checks the curve and rate at the fixed ratios of §1, where $n\ge1$, $2g<n$, $b,q,h>0$ and $C=n+b+q+g$.

For the proposed derivation, [the earlier #138 revision](https://github.com/alephnan/CatalanTranscendence/commit/0953500476b09eb39a833b51a430cea2459e5f81)
supplied the four shared files at
[#143 revision 04f4ad7](https://github.com/alephnan/CatalanTranscendence/commit/04f4ad7c820186b4fd5987a3478e153cc5eef702).
The [scope note](scope.md#explicit-arc-and-historical-editions) identifies
the revised common argument and its exact inputs. The [advisory review](https://github.com/alephnan/CatalanTranscendence/pull/138#issuecomment-7645418532)
left this step open.

Fix one zero-period curve with (C1)–(C6), the local expansions and
the rate bound in [the certificate](curve.md). Assume the
[marked-disk lemma](local.md) for every prefix on both faces.
For each **fixed** offset and parity of $k=N/128$ the
[exceptional set](compact.md#reflection-fixes-the-offset-and-parity)
has at most one element. Reflection takes that same set to itself.
Thus every exception is real and the arc $\pi/4\le\arg\alpha\le3\pi/4$
avoids the union. The analytic phases use $n=7424k$ while the
[signed ratios](rh.md#4-ratios) use the actual pre-step size $m$
and $[X^{-1}]p_2=1/2$ in the second size step.

For fixed $\sigma$ keep the terminal parameters fixed in the
[telescope](rh.md#5-using-the-compactness-bound) down to its
common first valid scale $j_0\ge6$. Earlier scales $j\ge j_0$
have larger allowed $\beta$-disks. Their ratios use only (13).
The [fixed-disk proof](uniform.md) shows why imposing terminal
orders at every earlier size could fail. The four blocks use
the terminal empty prefix on the same arc and disk.

A sufficient condition for the four block bounds is the estimate
for the normalized matrix at nominal size in [compact.md, §2, conclusion 2](compact.md#2-bounds-to-prove)
on the arc and disk of (2). The [slit reduction](jets.md#4-from-a-fixed-circle-to-both-faces-of-the-slit)
derives (J6)–(J9) from that additional hypothesis. The growing
order $\kappa$ enters only in the bordered determinant.
The scalar estimate for $\det A$ alone gives no inverse-row
control. The conditional statement in §1 continues to assume
(2) and the four bounds directly.

On every fixed compact set, including all real points and the diagonal,
$$
 |K_N(\xi,\zeta)|\le e^{N(r(\xi)+c(\zeta)+o(1))}.
 \tag{3}
$$
In fact enlarge the set with room to spare. Remove small disjoint disks around the marked points. By continuity include the remaining real points in the numerator estimate. Fill each removed disk successively in each variable by the maximum modulus principle for the numerator polynomial. The loss in the exponent divided by $N$ can be made arbitrarily small by uniform continuity of the rates. Away from the diagonal divide by $|\zeta-\xi|$. In a small disk around $\xi$ in the second variable apply the maximum principle to $K_N$ using the preceding bound on the boundary. First choose the radii, then take a limsup, giving (3) uniformly.

## 4. Extracting and estimating a minor

Let $\Gamma$ be the upper cubic $z(t)$, $-1/2\le t\le1/2$, of [the certificate, §5](curve.md), followed by its reversed conjugate. Let $v(z)=(z^j)_{j=0}^{n-1}$, $t_*(z)=(T_{|i-g|}(z))_{i=0}^{n-1}$. The constant coefficient in §2 gives
$$
 L_X=\lambda_N\int_\Gamma t_*(z)v(z)^t s_N(z)\,dz,\qquad
 \lambda_N=\frac{4(-1)^h}{2\pi i},\qquad
 s_N(z)=\frac{(1-z)^{h+q}z^{-(H-b)}}{\sqrt{1-z^2}} .
$$
The square root is one at zero, with cuts outward from $\pm1$. The contour lies off the cuts and winds once positively around zero. Thus
$$
 |s_N(z)|e^{N(r(z)+c(z))}
 =e^{N\max_i H_i(z)}/|\sqrt{1-z^2}|.
 \tag{4}
$$

Use the appended rows $G_0$ and the $\kappa$ columns $E$ of
[the endpoint argument](jets.md). For $I=(i_1,\ldots,i_e)$ and
$J=(j_1,\ldots,j_e)$ put
$$
 w_i=[t^i]\,t^{C-1}(1-t)^{-\kappa} t_*(1/t).
$$
This vector applies the functional $P\mapsto[t^i]P/(1-t)^{h_P}$
to the base rows. It is zero on the appended rows. Consider the
coefficient of $u_1\cdots u_e$ in
$$
 \det\begin{pmatrix}
  A+\omega L_X+\sum_{a=1}^e u_a w_{i_a}e_{j_a}^t & E\\
  G_0&0
 \end{pmatrix}.
$$
By [§1 of the endpoint argument](jets.md), its modulus is $M_N$
times that of the required split minor at auxiliary weights with
slope increment $\omega$. Indeed in the enlarged monomial basis
the last $\kappa$ columns force the extra $\kappa$ pivot rows.
Each functional then picks precisely the indicated first-range
monomial row in the remaining block. This is an identity of
determinants up to constant signs and factor (J2), valid for all
auxiliary weights. At $(\alpha,\beta)=(1,-5)$ it gives the minor
$P_{I,J}(G+\omega)$. Moreover
$$
 \log M_N \ge (J_0+o(1))N^2,\qquad
 \frac{(n-g)^2+g^2}{2N^2}\log 2
   =\frac{1437265}{1024}\log 2>972.88689=J_0 .
$$

On the common arc divide this coefficient by $\det A$.
The expansion for a sum of rank-one matrices gives, up to sign,
$$
 \sum_{p=0}^{n-e}\frac{(\omega\lambda_N)^p}{p!}
  \int_{\Gamma^p}\mathcal B(\mathbf z)\prod_{i=1}^p s_N(z_i)\,dz_i .
 \tag{5}
$$
To form $\mathcal B$, start with independent variables
$\boldsymbol\xi,\boldsymbol\zeta$ of length $p+e$ each. Let
$V,T$ have columns $v(\xi_i),t_*(\zeta_i)$ and put
$$
 B(\boldsymbol\xi,\boldsymbol\zeta)=
 \det \begin{pmatrix}
 V^t A^{-1}T & V^t A^{-1}E\\
 G_0 A^{-1}T & G_0 A^{-1}E
 \end{pmatrix}.
$$
In the final $e$ variables of each kind take $[\xi^{j_a}]$ and
$[t^{i_a}]$ after substituting $\zeta=1/t$ and multiplying by
$t^{C-1}(1-t)^{-\kappa}$ in the latter case. Use the circles
$|\xi|=2$ and $|t|=1/2$. Set the first $p$ pairs equal to the
integration points after this extraction. Formula (5) follows
first for finite sums by appending one auxiliary row and column
for each rank-one term and taking the Schur complement of $A$.
Selecting the coefficient selects the corresponding rows and
columns in that complement, with all $\kappa$ fixed pairs included.
Then pass to Riemann integrals, dividing by $p!$ for permutations
of the integrated terms.

Write $I_*= [-0.18,0.18]$, and let $\mathcal U$ be the image of the unit disk under the conformal map $f$ of [the certificate, §6](curve.md). On its closure $c_1>c_2$ and it contains $z(I_*)$. Thus $c$ is harmonic on $\mathcal U$ and its reflection. The rate $r$ is harmonic on the complement of $[0.006,1]$ in the plane. Indeed the [curve verification](curve.md) gives $s_1>0.006$ and $y_4$ real on the real intervals outside $[s_1,s_2]$. By (C5) this gives harmonic reflection of $\Re g_4$. Continuity removes the finitely many exceptional points there. At infinity $r(z)=58\log|z|+O(1)$.

Map the slit sphere to the unit disk by $\phi$, choosing $|\phi|<1$ and $\phi(\infty)=0$ in
$$
 z=\frac{1+0.006}2+\frac{1-0.006}4(\phi+\phi^{-1}).
$$
For $q_D(u,v)=|(u-v)/(1-u\bar v)|$, use
$$
 q_r(z,z')=q_D(\phi(z),\phi(z')),\quad
 q_c(z,z')=q_D(f^{-1}(z),f^{-1}(z'))
$$
on $\mathcal U$, and use the conjugate map on the reflected domain. In (5) suppose $k,l$ of the $p$ variables are on the upper and lower copies of $I_*$ respectively. Order their indices first. The determinant bound from (3) and [§5 of the endpoint argument](jets.md) improves to
$$
\begin{aligned}
 |B| \le{}& (p+e+\kappa)!\exp\!\left(N\sum_{i=1}^{p+e}(r(\xi_i)+c(\zeta_i))+F_1 N^2+N(p+e+\kappa)o(1)\right)\\
 &{}\cdot\prod_{j<i\le k+l}q_r(\xi_i,\xi_j)
 \prod_{\substack{j<i\le k+l\\\mathrm{same\ copy}}}q_c(\zeta_i,\zeta_j)
\end{aligned}
\tag{6}
$$
when the first $k+l$ row and column variables are on their assigned arcs, still independent.

Use the fixed compact set consisting of $\Gamma$, the slit and
the extraction circle for $\xi$. For $\zeta$ use $\Gamma$,
the extraction circle and the closures of both conformal images.
The latter set avoids all marked points. Its real points are
$1/2,-.95,\pm2$, ordinary by the certificate. It satisfies
$|\zeta-1|>R$ for $R=.0017^2$ by the lower bound $.01$
on the absolute imaginary part in the two conformal images and
the bound $\Re z(t)\le1.6/2+.6/8=.875$ on the cubic. The latter
uses $\Re w<0$ in $w(1-4t^2)$.

In $\xi_i$, divide by the disk factors $(\phi(\xi_i)-\phi(\xi_j))/(1-\phi(\xi_i)\overline{\phi(\xi_j)})$ for $j<i$. The poles are removable by alternation for distinct earlier variables. Subtract $Nr(\xi_i)$ from the log modulus of the quotient. The result is subharmonic through infinity by removable extension, since the degree is at most $n-1$, earlier images are nonzero and $Nr=n\log|z|+O_N(1)$. The boundary factors have modulus one. All other bounds are independent of $\xi_i$. The maximum principle therefore gives the row factors successively. Apply the same argument in the $\zeta_i$ variables using the two inverse conformal maps, retaining all row factors since they are independent of these variables. Repeated points give zero directly. The fixed final pairs used in the coefficient extractions cost at most $e^{O(N)}$ by compactness and the indicated coefficient circles. The error $N(p+e+\kappa)o(1)=o(N^2)$ is uniform.

## 5. Gaussian cost

Put $M=H_1(z(0))<\rho$, $v(t)=t+t^2/3$. The [certificate, §§5–7](curve.md) proves $\max_i H_i\le M-\delta$ outside the two critical arcs and $\max_i H_i\le M-53.5v^2$ on them. For $T=v(t)^2+v(u)^2$ it gives
$$
 \begin{aligned}
 (q_r q_c)(z(t),z(u))&\le |v(t)-v(u)|^2\min(0.82,0.300 e^{20T}),\\
 q_r(z(t),\overline{z(u)})&\le\min(0.29,0.211 e^{14T}).
 \end{aligned}
$$
Take $|\omega|\le e^{-(\rho-\delta)N}$, $x=k/N$, $y=l/N$. With the first constants use $(A,C_*,a_x,a_y)=(0.82,0.29,53.5,53.5)$. On the square $0\le x,y\le1/5$ use the second constants with
$$
 A=0.300,\quad C_*=0.211,\quad
 a_x=53.5-20x-14y,\qquad a_y=53.5-20y-14x.
$$
The extra exponent for one upper point is $(20(k-1)+14l)v^2$, and the lower one has $k,l$ interchanged. This accounts for the two Gaussian coefficients.

Apply (4)–(6). The quotient $(p+e+\kappa)!/p!$ costs $e^{O(N\log N)}$. The lengths, scalars, inverse square roots, choices of portions and Jacobians of $t\mapsto v$ ($v'\ge0.88$) cost $e^{O(N)}$ in total. Extend the Gaussian integrals to the real line. Up to a factor $e^{(F_1+o(1))N^2}$, (5) is bounded by the maximum over the counts of
$$
 e^{\delta N(k+l)} A^{\binom k2+\binom l2} C_*^{kl} J_k(a_x)J_l(a_y),\quad
 J_k(a)=\pi^{k/2}(aN)^{-k^2/2}2^{-k(k-1)/2}\prod_{j=1}^k j! .
$$
Indeed $J_k$ integrates $e^{-aN\sum v_i^2}\prod_{j<i}(v_i-v_j)^2$. Scale to $aN=1$ and replace the monomials in the Vandermonde by monic polynomials $(-2)^{-j}e^{s^2}(d/ds)^je^{-s^2}$. Integration by parts gives orthogonality to lower powers and squared norms $\sqrt\pi\,j!/2^j$. Expanding the square now gives $k!$ times their product.

Using $\sum_{j\le k}\log j!=\frac12 k^2\log k-\frac34 k^2+O(k\log(k+1))$ by integral comparison, the normalized log bound is, uniformly up to $o(1)$,
$$
 \mathcal F(x,y)=\delta(x+y)+f(x,a_x)+f(y,a_y)+xy\log C_*,
 \quad f(x,a)=x^2\left(\tfrac12\log\frac{Ax}{2a}-\tfrac34\right)
$$
with $f(0,a)=0$. For the coarse constants $f''(x)=\log(Ax/(2a))<0$ on $(0,58]$, and $\partial_x\mathcal F(1/5,0)<0$. Outside the small square reduce the large coordinates to $1/5$ and by symmetry bound on $x=1/5$, $0\le y\le1/5$. The tangent at $y=0.112$ gives $\mathcal F<0.11781$.

On the small square $a_x,a_y\ge46.7$. The diagonal second derivative in $x$ is
$$
 \log\frac{Ax}{2a_x}+\frac{40x}{a_x}+
 \frac{200x^2}{a_x^2}+\frac{98y^2}{a_y^2}<-6.
$$
The mixed derivative is $\log C_*+14(x/a_x+y/a_y)+140(x^2/a_x^2+y^2/a_y^2)$, of absolute value less than two. Thus $\mathcal F$ is concave and symmetric, with maximum on the diagonal by averaging. Its restriction there is
$$
 2\delta t+t^2\left(\log\frac{AC_*t}{2(53.5-34t)}-\tfrac32\right).
$$
The tangent at $t=0.1091$ bounds it above by $0.11913$ throughout $[0,1/5]$. Continuity covers the boundary. Both tangent tests in [the replay](replay.py) use rational enclosures of logarithms by the odd series for $2\operatorname{atanh}$ after power-of-two scaling.

## 6. Return to rational inputs

Multiplying the bound from §5 by $|\det A|$ in (2) and dividing by $M_N$ in §4 gives exponent $-D-J_0+F_1+F$ on the common arc. At fixed $\omega$ the split minor has degree at most $n$ separately in $\alpha,\beta$ since each row uses the original two-branch moment weights. At $\beta=-5$ reverse the polynomial of degree at most $n$ in $\beta$, giving a multiplier at most $(5e^{\sigma N})^n$ relative to its maximum on the small disk. Interpolate at $\alpha=1$ using $n+1$ equally spaced angles on a subarc of length $0<L_0\le\pi$. Pairwise distances between nodes are at least $2L_0|i-j|/(\pi n)$, so the sum of absolute interpolation weights is at most $(\pi n/L_0)^n 2^n/n!=e^{O_\sigma(N)}$. Taking the limsup then letting $\sigma\downarrow0$ removes the cost $58\sigma N^2$. Consequently, uniformly for the allowed deletions,
$$
 \sup_{|X-G|\le e^{-(\rho-\delta)N}} |P_{I,J}(X)|
 \le \exp((-D-J_0+F_1+F+o(1))N^2).
$$

For any $\mu$ satisfying (1), choose constants $d/\eta<u_1<u_2<\mu/(\rho-\delta)$. For every sufficiently large $b'$ a multiple of $128$ lies in $[u_1\log b',u_2\log b']$. If $|G-a/b'|\le(b')^{-\mu}$, take that size and choose a nonzero evaluation by R. After clearing by A and [the arithmetic calculation](arithmetic.md), take the primitive polynomial and multiply its value by $(b')^{dN}$. The resulting nonzero integer has modulus at most
$$
 \exp((d/u_1-\eta+o(1))N^2),
$$
tending to zero. Under the common-arc and endpoint hypotheses this contradiction proves the stated implication.

## 7. What this bounds for higher degrees

For a nonzero minor let $P(X)=\sum_{j=0}^m a_j X^j$ denote its
primitive polynomial, with $(a_0,\ldots,a_m)$ in ascending powers,
positive leading coefficient, $m\le dN$, $H(P)=\max_j |a_j|$ and
$\|P\|_1=\sum_j |a_j|$. Under the same hypotheses the preceding argument gives the uniform estimates
$$
 |P(G)|\le e^{(-\eta+o(1))N^2},\qquad
 H(P)\le\|P\|_1\le e^{(13751.810908125+o(1))N^2}.
$$
Indeed apply Cauchy's estimate on the disk in §6 after clearing,
then expand each $(X-G)^j$ at cost $(1+G)^j\le 2^j$. For any
specific instance and $J\ge1$ the rational sum
$G_J=\sum_{k=0}^{J-1}(-1)^k/(2k+1)^2$ yields the interval
$$
 P(G_J)-\frac{m\|P\|_1}{(2J+1)^2}\ \le P(G)\le\
 P(G_J)+\frac{m\|P\|_1}{(2J+1)^2}
$$
by the alternating series bound and the derivative bound on $[0,1]$.
An interval containing zero is unresolved. No finite evaluation is
needed to choose the minor in §6. For an input of algebraic degree
two, paying even one further coefficient norm from these estimates
leaves the **upper** log bound $13690.333478125N^2+o(N^2)$.
Thus the estimate used here does not establish the decay needed
for a quadratic exclusion.

[equal]: https://github.com/alephnan/CatalanTranscendence/blob/a39b7706490ecbeb56aa2d0a981cc5c7cdff11d1/approaches/determinants/work/DET-proposal-alephnan-20261211-unconditional/proof.md
[paper]: https://github.com/slitsey/catalan-irrationality-measure/blob/e0600b0eb920c02237c14515057b77f2638423e8/paper-g239/catalan-measure-239-hexagon.tex
[oai]: https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/foundations.tex
[rank]: https://github.com/alephnan/CatalanTranscendence/blob/c2e73f106b83c8d69d59efed4c7d51b232339f20/approaches/determinants/work/DET-proposal-alephnan-20261211-pencil-corank/proof.md
