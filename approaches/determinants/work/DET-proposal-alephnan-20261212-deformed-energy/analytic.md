# The deformed determinant as a Taylor coefficient problem

## 1. Rate at every point of a disk

Take the [split rows and physical columns](proof.md) at
$(n,b,q,g,h,\kappa)=(7424,1113,380,673,483,90)M$ with $M=N/128$ integral, $h_P=h+\kappa$, $h_D=h-\kappa$, and
$$
        (A_0,L,C,H,H')=(2839,8917,9590,10073,10453)M,
                     \qquad H'=H+q .
$$
This proof develops the four-component method of [#151, §§1–5][physical] with unequal orders and a change to one of the holomorphic frames. Use $D$ for the second polynomial $D_*$ in this note.

**Uniform estimate.** For every allowed deletion of $e\le2$ first-range rows and $e$ arbitrary columns, the resulting determinant at $X=G+\epsilon$ satisfies
$$
 \log|P_{I,J}(G+\epsilon)|\le(-7481.5015+o(1))N^2
       \qquad (|\epsilon|\le \exp(-264.85874 N)).                   \tag{M1}
$$
The perturbation is complex. We allow zero determinants and use $\log 0=-\infty$. The bound follows by deforming the conditions near $z=0$ only. In particular there is no inverse moment matrix, choice of auxiliary parameters or simultaneous estimate on a weight arc in this proof.

## 2. Flat components

Write $z=1/t$. On the complement of the indicated real cuts take
$$
 d(z)=\sqrt{z-1}\sqrt{z+1}\sim z,\qquad
 \phi(z)=\frac z\pi\int_{-1}^1\frac{|x|\,dx}{\sqrt{1-x^2}(1-xz)},
 \qquad \psi_*(z)=-\frac{3z}{2\pi}\int_0^1\frac{dx}{1-xz}.
$$
The cut for $d$ is $[-1,1]$, and the two integrals use cuts on the exterior rays. Put
$$
 T(z)=\frac1\pi\int_0^1\frac{ds}{s-z},\quad
 S(z)=\frac1\pi\int_0^1\frac{\phi(s)}{s-z}\,ds,\quad
 J(z)=\frac1\pi\int_0^1\frac{\psi_*(s)}{s-z}\,ds.
$$
They are holomorphic away from $[0,1]$. For example $\phi(s)=O((1-s)^{-1/2})$ and $\psi_*(s)=O(1+|\log(1-s)|)$ as $s\uparrow1$ by direct integration or comparison with the endpoint kernels.

Use the following invertible change of component functionals on each open half-plane. The same formulas apply to any input, polynomial or otherwise.
$$
  (P,D,U,V)\longmapsto (p,D,u,v)
  = (P/d,\ D,\ U+\phi P+\psi_*D,\ V+T U+S P+J D).                  \tag{M2}
$$
We call them flat components because the changes across the real intervals are constant. Denote upper and lower values in **$z$** by $+,-$. The component $p$ changes sign across $(-1,1)$ and has no other jump. The other nontrivial changes are
$$
 \begin{array}{ll}
 u_+-u_-=-2i p & (z<-1),\\
 u_+-u_-=2i(p-\tfrac32D) & (z>1),\\
 v_+-v_-=2i u & (0<z<1).
 \end{array}                                                        \tag{M3}
$$
Indeed for $T,S,J$ subtract the analytic density near an interior point of the interval and integrate the constant density, giving the jump $2i$ times the density. For $\phi,\psi_*$ use $z/(1-xz)=1/(1/z-x)$ and the same argument at $x=1/z$. The first density there is $1/|d(z)|$, with $d(z)$ negative on the left. These are local continuation identities by the same subtraction argument. All functions have conjugate values at conjugate points.

## 3. Regular charts and their orders

For [the energy lemma, §1](energy.md), take rank $4$ and degree parameter $10453$ (called $h$ there). Use the following frames $C_a$ and orders $v_{ai}$ before multiplication by $M$.
$$
\begin{array}{c|c|c|c}
 z & a=t & \text{component frame} & (v_{ai})\\ \hline
 0 &\infty & (P,D,u,v-Tu)& (0,0,10073,8960)\\
 \infty &0& (P,p-D,U,v)&(2839,8917,0,8917)\\
 1&1&(P,D,U,V)&(953,773,380,0)
\end{array}                                                        \tag{M4}
$$
Their sum is $41812$. At $z=0$ the fourth component is $V+(S-T\phi)P+(J-T\psi_*)D$. The differences extend holomorphically there by subtraction under the integral near zero. At $z=\infty$ the coefficients of $v$ and $p$ are holomorphic in $t$, with $p=tP/\sqrt{1-t^2}$. All three frames are holomorphic and invertible at their respective centers.

We also record a chart at the ordinary point $z=-1$. In the upper half-plane use $u+i p$ and in the lower half-plane $u-i p$. These agree across both adjacent rays by (M3). They extend holomorphically at $-1$. To verify the growth there, in the integral for $\phi$ split off the portion near $x=-1$. In the coordinate $s=1+x$ its density is $s^{-1/2}$ times a holomorphic factor. Subtract the value of this factor at $1+1/z$ to reduce the singular term to a constant times $\int_0^\epsilon s^{-1/2}/(1+1/z-s)\,ds$. Substituting $s=y^2$ gives a bounded holomorphic part and a term of order $O(|1+1/z|^{-1/2})$ up to either side. The same growth holds for $p$. A single-valued holomorphic function of this growth has no pole or essential singularity. A regular frame at $-1$ is therefore
$$
                  (v,\ u+i p,\ P,\ D)                              \tag{M5}
$$
with the indicated continuation of the second component. Invertibility follows from unit coefficients on $V$ and $U$ in the first two rows.

## 4. Eliminating the auxiliary components

First take $e=0$ and $\epsilon=0$ in the energy lemma. We use a bar to distinguish the polynomial input $(\bar P,\bar D,\bar U,\bar V)$ of degrees $<H'$ to (M4). Set $(P,D,U,V)=(1-t)^{-q}(\bar P,\bar D,\bar U,\bar V)$. The component functionals at the barred input will also be marked with a bar. All solved equations below use pivots of absolute value one.

* The jets at $t=1$ make $P,D,U$ polynomials of degrees $<H$, with $P,D$ divisible by $(1-t)^{h_P}$ and $(1-t)^{h_D}$ respectively. For the first two components take monomials in $t-1$ below degree $q+h_\bullet$ followed by $(1-t)^{q+h_\bullet}t^i$ for $0\le i<H-h_\bullet$, with $\bullet=P,D$ in the corresponding component. Use order $q$ in the third component. These are triangular basis changes with unit absolute diagonals.
* At $t=0$ the first two rows of (M4) impose order $A_0$ on $P$ and the contact $D\equiv tP/\sqrt{1-t^2}\bmod t^L$. Dividing out $(1-t)^{q+h_D}$ in the contact condition costs a unit triangular matrix. In the second polynomial quotient the first $L$ coefficients are fixed. Setting the others free gives exactly the split basis in the main proof, with $n$ variables remaining in $P,D$.
* At $z=0$ the order $H$ in the third row is tested after multiplying $\bar u$ by $z^{H'-1}$, hence requires $u=O(z)$. It fixes $U$ uniquely, since $z^{H'-1}(1-1/z)^q=z^{H-1}(z-1)^q$. The solution is
$$
             u(z)=\frac z\pi\int_{-1}^1
          \left(\frac{|x|P(x)}{\sqrt{1-x^2}}-\tfrac32{\bf1}_{x>0}D(x)\right)
                                \frac{dx}{1-xz}.
$$
Indeed subtracting $\phi P+\psi_*D$ gives a polynomial in $t$ of degree $<H$ by the divided differences $(P(x)-P(t))/(t-x)$ and their counterparts for $D$.
* The fourth component at $z=0$ requires $v-Tu=O(z^{1-b})$, determining the coefficients of $\bar V$ of degrees $\ge b+q$ since $H'-(H-b)=b+q$. At $t=0$ the first $b+q$ equations in $\bar v$ determine the remaining coefficients of $\bar V$.

For the last step the resulting function is
$$
                 v(z)=\frac{z^{1-b}}{\pi(1-z)^q}\int_0^1
                                  \frac{s^{b-1}(1-s)^q u(s)}{s-z}\,ds.       \tag{M6}
$$
To see this, subtract $T U+S P+J D$ and multiply by $(1-t)^q$. Up to the common factor $1/\pi$ the integrands for $F=U,P,D$ respectively are
$$
       \frac{t}{st-1}
       \left[(-t)^q(st)^{b-1}(1-s)^q F(1/s)-(1-t)^q F(t)\right]
$$
times $1,\phi(s),\psi_*(s)$. The bracket vanishes at $t=1/s$ and has degree $<H'$. Thus each expression is a polynomial of degree $<H'$ for fixed $0<s<1$. Their sum is integrable at zero by $u(s)=O(s)$ and at one by the endpoint bounds of §2. It integrates to a polynomial by interpolation at $H'$ nonreal points. This verifies the degree condition on $\bar V$.

Locally at $z=0$, subtract the density $s^{b-1}(1-s)^q u(s)$ at $s=z$ in (M6). Its divided difference integrates to a holomorphic function there, giving the required order for $v-Tu$. The expansion at $t=0$ gives
$$
           \bar v=(1-t)^q v
                =\frac{(-1)^{q+1}}{\pi^2}
                             \sum_{j\ge0} M_j(P,D)t^{b+q+j}
$$
with the integral defining $M_j$ extended to all nonnegative $j$. Hence the last $n$ unsolved equations are the physical columns, each multiplied by $(-1)^{q+1}/\pi^2$.

## 5. The change at infinity in the polynomial coordinate

The fourth row in (M4) at $z=0$ now acts on the barred components by
$$
         \bar v-T\bar u+
             \frac{4\epsilon}{\pi^2\sqrt{1-z^2}}\bar P .             \tag{M7}
$$
This is precomposition of the local component matrix with the identity plus the indicated entry in position $(4,1)$. All other rows of that matrix are unchanged. Here $\sqrt{1-z^2}$ has value one at zero. This branch is regular on a neighborhood of the closure of the region bounded by the [separating curve](surface.md#8-a-separating-curve). The shear and its inverse differ from the identity by $O(e^{-264.85874N})$ there after shrinking the neighborhood once. Since $264.85874N=4.56653n$, this is exactly the hypothesis allowed by [§6 of the energy proof](energy.md#6-a-uniform-perturbation-on-one-side-of-a-curve).

We verify the induced pencil, including the sign. In §4 only the solution for $\bar V$ changes. Add a polynomial to $\bar V$ with coefficients below $b+q$ zero, preserving the solved low positions at $t=0$. Its coefficients at $b+q\le l<H'$ have to be
$$
    -\frac{4\epsilon}{\pi^2}[t^l]_\infty
             \frac{(1-t)^qP(t)}{\sqrt{1-t^{-2}}},
$$
where $[t^l]_\infty$ uses the Laurent series in $1/t$. These are precisely the coefficients specified by the jets of $z^{H'-1}$ times (M7) at $z=0$. For $l=b+q+j$ the change becomes
$$
 \frac{(-1)^{q+1}4\epsilon}{\pi^2}
       [z^0]\frac{P(1/z)z^{b+j}(1-z)^q}{\sqrt{1-z^2}}
   =\frac{(-1)^{q+1}}{\pi^2}\epsilon L_j(P).
$$
In particular the remaining equations are exactly the desired continuation, scaled by $(-1)^{q+1}/\pi^2$. Their determinant and the Taylor determinant have log moduli differing by $O(n)$ when nonzero. Applying the energy proof with $M$ layers gives (M1) for $e=0$.

## 6. Arbitrary allowed deletions

For $e=1,2$ use $2e$ distinct ordinary points. Choose $\alpha_l,\xi_l$ on circles about zero with fixed pairwise different radii greater than two, and put $\beta_l=1/\alpha_l$, $F(t)=\prod_{l=1}^e(1-\alpha_l t)$. Start with degrees $<H'+e$ and use these additional conditions on the barred inputs before division.
At $\beta_l$ make the first three components zero. At $\xi_l$ make the first component zero. The $4e$ equations have the required disjoint compact loci. At each point they are independent, and we have the [uniform bound](energy.md) for the resulting square determinant.

Divide the four components by $F$. The first three are again polynomials of degrees $<H'$. The fourth has, in addition to a polynomial of degree $<H'$, the $e$ free terms
$$
                    \frac{t^{b+q}}{1-\alpha_l t}.
$$
Indeed, multiplying back by $F$ gives independent values at the $\beta_l$. At each mark the division changes the equations by triangular matrices with nonzero constant diagonals, using $z^e F(1/z)$ at $z=0$. This remains true for (M7) by linearity. At $t=\xi_l$ it contributes the additional nonzero factor $F(\xi_l)$.

All basis changes and triangular factors here have absolute log determinants $O(n)$, uniformly on the circles. To see the basis contribution, beside $Ft^i$ for $0\le i<H'$ use $e$ interpolation polynomials of degrees $<e$ at $\beta_l$ in each of the first three components. Their determinant has modulus $|\operatorname{lc} F|^{H'}/|\prod_{l<m}(\beta_m-\beta_l)|$ by the leading coefficients. In the last component replace those interpolation polynomials by $F(t)t^{b+q}/(1-\alpha_l t)$, contributing the extra product of the nonzero diagonal values. All factors and their reciprocals are bounded by fixed constants raised to $O(n)$ by the separate radii.

These extra terms for the fourth component have degree at infinity $b+q-1$, so they do not enter (M7)'s solved equations. They vanish through degree $b+q-1$ at zero and contribute $\alpha_l^j$ in the remaining slots. The extra evaluations of the first component give $\xi_l^i(1-\xi_l)^{h_P+q}$ in a first-range position $i$ and zero in a pure tail position. They do not involve the new fourth-component terms. After dividing by the fixed row or column factors of log modulus $O(n)$ we get the estimate in (M1) for the bordered determinant
$$
  \det\begin{pmatrix}
  \widehat{\mathcal A}(G+\epsilon)&
       (\mathbf1_{\text{first range}}\xi_l^i)\\
       (\alpha_l^j)&0
  \end{pmatrix}.                                                    \tag{M8}
$$
The labeling in the last columns uses zero on each second-range row even where the numerical labels coincide. On first-range rows $i$ runs from $A_0$ through $C-\kappa-1$.

For fixed allowed $I,J$, label the $e$ variables of each type in the order of the deleted rows and columns respectively. The coefficient of $\prod_l\xi_l^{i_l}\alpha_l^{j_l}$ in (M8) is exactly the requested minor up to sign, by expansion along the extra columns and rows. The coefficient bound by integration on the circles costs no increase since all radii exceed one. This proves (M1) uniformly in the deleted indices and in $\epsilon$, without any division by a determinant that could vanish.

The [finite tests](matrix_check.py) apply (M7) to the two local expansions and compute (M8) separately. See [controls](controls.md) for the normalization and the additional factors in the exact modular checks.

[physical]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/analytic.md
