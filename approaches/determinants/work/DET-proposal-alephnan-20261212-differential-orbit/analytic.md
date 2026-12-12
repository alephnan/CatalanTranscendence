# The real estimate for all mixed minors

## 1. Which determinant is estimated?

Use the split row basis and columns of [the main proof, §2](proof.md).
Here $D$ denotes its second row polynomial $D_*$. Write
$$
 (n,b,q,g,h)=(58,9,3,5,3)N,\qquad
 (A_0,L,C,H,H')=(22,70,75,78,81)N,\qquad H'=H+q .
$$
For $0\le j<n$ the physical and slope columns respectively act by
$$
 \begin{aligned}
 M_j(P,D)&=\int_{-1}^1\int_0^1
     \left(\frac{|x|P(x)}{\sqrt{1-x^2}}-\tfrac32{\bf1}_{x>0}D(x)\right)
                      \frac{s^{b+j}(1-s)^q}{1-xs}\,ds\,dx ,\\
 A_j(P)&=4[t^0]\frac{P(1/t)t^{b+j}(1-t)^q}{\sqrt{1-t^2}} .
 \end{aligned}
$$
The integral converges absolutely even for arbitrary polynomials, since integrating in $s$ costs at most a logarithmic singularity near $x=1$. Use the Taylor branch at zero for the square root.

**Analytic bound (proved here).** For $k=o(N)$ delete any $k$ rows and choose independently $n-k-a$ columns of $M$ and $a$ columns of $A$. Denote the resulting square matrix by $Y$, for $0\le a\le n-k$. Then
$$
       \log|\det Y|\le-2.203328\,n^2+7.2\,na+o(n^2),                 \tag{M1}
$$
uniformly in the three sets and in $a$, as $N\to\infty$. A slope can have the same label as a retained moment. Use $\log 0=-\infty$.

This extends [DET-20261212.mixed-borders][dual] at
caac4ed7867edf26f0407ce74e529fd7b5f8e1aa (unreviewed) by
allowing $o(N)$ arbitrary row deletions with corresponding smaller
column sets. We reproduce the common argument, including the energy
lemma and rational trial data. The [five-component manuscript][old] (DET-20261212.twelfths, `1c1ba49aa67b20bd869b2acc4024b9ed9e6ce580`, unreviewed) supplies a model for the local frames. We give the argument here for four components, including the factor $(1-s)^q$ and an unbounded number of ordinary points. The [energy lemma](energy.md) and [trial calculation](surface.md) in this package include the underlying analytic proofs.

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

For [the energy lemma, §1](energy.md), take rank $4$ and degree parameter $81$ (called $h$ there). Use the following frames $C_a$ and orders $v_{ai}$ before multiplication by $N$.
$$
\begin{array}{c|c|c|c}
 z & a=t & \text{component frame} & (v_{ai})\\ \hline
 0 &\infty & (P,D,u,v-Tu)& (0,0,78,69)\\
 \infty &0& (P,p-D,U,v)&(22,70,0,70)\\
 1&1&(P,D,U,V)&(6,6,3,0)
\end{array}                                                        \tag{M4}
$$
Their sum is $324$. At $z=0$ the fourth component is $V+(S-T\phi)P+(J-T\psi_*)D$. The differences extend holomorphically there by subtraction under the integral near zero. At $z=\infty$ the coefficients of $v$ and $p$ are holomorphic in $t$, with $p=tP/\sqrt{1-t^2}$. All three frames are holomorphic and invertible at their respective centers.

We also record a chart at the ordinary point $z=-1$. In the upper half-plane use $u+i p$ and in the lower half-plane $u-i p$. These agree across both adjacent rays by (M3). They extend holomorphically at $-1$. To verify the growth there, in the integral for $\phi$ split off the portion near $x=-1$. In the coordinate $s=1+x$ its density is $s^{-1/2}$ times a holomorphic factor. Subtract the value of this factor at $1+1/z$ to reduce the singular term to a constant times $\int_0^\epsilon s^{-1/2}/(1+1/z-s)\,ds$. Substituting $s=y^2$ gives a bounded holomorphic part and a term of order $O(|1+1/z|^{-1/2})$ up to either side. The same growth holds for $p$. A single-valued holomorphic function of this growth has no pole or essential singularity. A regular frame at $-1$ is therefore
$$
                  (v,\ u+i p,\ P,\ D)                              \tag{M5}
$$
with the indicated continuation of the second component. Invertibility follows from unit coefficients on $V$ and $U$ in the first two rows.

## 4. Eliminating the auxiliary components

First take $e=0$ in the energy lemma. We use a bar to distinguish the polynomial input $(\bar P,\bar D,\bar U,\bar V)$ of degrees $<H'$ to (M4). Set $(P,D,U,V)=(1-t)^{-q}(\bar P,\bar D,\bar U,\bar V)$. The component functionals at the barred input will also be marked with a bar. All solved equations below use pivots of absolute value one.

* The jets at $t=1$ make $P,D,U$ polynomials of degrees $<H$, with $P,D$ divisible by $(1-t)^h$. For the first two components take monomials in $t-1$ below degree $q+h$ followed by $(1-t)^{q+h}t^i$ for $0\le i<C$. Use order $q$ in the third component. These are triangular basis changes with unit absolute diagonals.
* At $t=0$ the first two rows of (M4) impose order $A_0$ on $P$ and the contact $D\equiv tP/\sqrt{1-t^2}\bmod t^L$. Dividing out $(1-t)^{q+h}$ costs a unit triangular matrix. In the second polynomial quotient the first $L$ coefficients are fixed. Setting the others free gives exactly the split basis in the main proof, with $n$ variables remaining in $P,D$.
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

## 5. Borders with a growing number of points

Write $e=a+k$. Choose $e$ distinct $\alpha_l$ from twice the $n$th roots of unity and $e$ evaluations at points $\xi_l$ from twice the $H$th roots of unity. Define
$$
 \beta_l=1/\alpha_l,\qquad F(t)=\prod_{l=1}^e(1-\alpha_l t),
 \qquad F_\infty=\prod_{l=1}^e(-\alpha_l),\qquad
 \Delta=\prod_{l<m}(\beta_m-\beta_l).
$$
In the energy lemma use ordinary conditions on the first three polynomial components at each $\beta_l$. For each $\xi_l$ choose $\rho_l=P$ or $\rho_l=D$ and prescribe the corresponding component there. Assume the points within each type are distinct. A coincidence between the types gives two independent evaluations at one point. This gives $4e$ ordinary conditions. Denote the full Taylor determinant including these rows by $\tau$. Let
$$
 Z=\begin{pmatrix}
          M & (\rho_{l,i}(\xi_l))_{i,l}\\
          (\alpha_l^j)_{l,j} & 0
     \end{pmatrix},                                                  \tag{M7}
$$
where $\rho_{l,i}$ is the polynomial of type $\rho_l$ on split row $i$. We claim the exact identity
$$
 \begin{aligned}
 |\tau|
  ={}& \pi^{-2(n-e)}|\det Z|\,|\Delta|^2 |F(1)|^{2h+3q}
       |F_\infty|^{\,2H-b-4H' + b+q-e+1}\\
     &{}\cdot\prod_{l=1}^e |F(\xi_l)(1-\xi_l)^q| .                  \tag{M8}
 \end{aligned}
$$

In each component of degree $<H'+e$, use $F(t)t^j$ for $0\le j<H'$ and the $e$ interpolation polynomials of degree $<e$ at $\beta_l$. Their absolute basis determinant is $|F_\infty|^{H'}/|\Delta|$ by the leading terms and the Vandermonde determinant. In the fourth component replace the interpolation polynomials by
$$
                       F(t)\frac{t^{b+q}}{1-\alpha_l t} .
$$
This multiplies its basis determinant by the absolute product of their evaluations at the matching points, since the off-diagonal evaluations vanish. This product is
$$
 \prod_l \left|\beta_l^{b+q}\prod_{m\ne l}(1-\alpha_m\beta_l)\right|
                         =|F_\infty|^{-(b+q)+e-1}|\Delta|^2 .
$$
The first three sets of interpolation coordinates eliminate the conditions at the $\beta_l$ with determinant one. Divide the other inputs by $F$. At the marks, multiplication by $F$ acts triangularly on the ordered jets. It contributes $|F(1)|^{2h+3q}$ at one and $|F_\infty|^{2H-b}$ at infinity, where the local multiplier is $z^e F(1/z)$. At zero $F(0)=1$. At the $\xi_l$ the factors are $F(\xi_l)(1-\xi_l)^q$ after passing to $P,D$.

After this division the fourth **barred** component now has the additional functions $t^{b+q}/(1-\alpha_l t)$, which are $O(t^{b+q-1})$ at infinity and $O(t^{b+q})$ at zero. Thus the solved equations of §4 are unchanged. Their entries in the final $n$ equations are $\alpha_l^j$, and they do not affect either type of evaluation. This gives (M7) with the moment block scaled by $(-1)^{q+1}/\pi^2$. Every surviving determinant term uses $n-e$ entries in this block. Dividing the result by the domain basis determinant proves (M8), including the empty borders when $e=0$.

We have $|F(1)|\ge1$, $|1-\xi_l|\ge1$, $|F(\xi_l)|\ge3^e$, and $|F_\infty|=2^e$. Also
$$
                      |\Delta|^2\ge (n 2^{1-n})^e \ge 2^{-ne}.
$$
Indeed the $\beta_l$ belong to the roots of $t^n-2^{-n}$. At each root the product of all distances to the others equals $n 2^{1-n}$ and every omitted distance is at most one. Consequently (M8) implies
$$
 \log|\det Z|\le\log|\tau|+(n+165N)e\log2
                         + e^2\log(2/3)+O(n),                        \tag{M9}
$$
using $4H'-2H-q=165N$.

## 6. Prescribed columns and the final rate

To recover a particular $Y$, place coordinate rows of the $e$ omitted physical columns in the lower block of (M7) and the required $a$ slope columns and $k$ coordinate columns for the deleted rows in place of its upper right block. The corner remains zero, so its determinant is $\pm\det Y$. We accomplish all three replacements by finite Fourier inversion.

* The coordinate row at $k$ is the average of $\alpha^{-k}(\alpha^j)_{0\le j<n}$ over twice the $n$th roots. The prefactors have absolute value at most one.
* The coefficient $[t^i]P$ for $0\le i<H$ is the average of $\xi^{-i}P(\xi)$ over twice the $H$th roots. The slope $A_j$ is a linear combination of these coefficients with indices $A_0\le i<H$ only, since every $P$ vanishes to order at least $A_0$. Each coefficient multiplier is bounded by $4\cdot2^q$ by the binomial theorem and $|[t^k]\,(1-t^2)^{-1/2}|\le1$. The new slope column is therefore an average of the evaluation columns times scalars of absolute value at most $8\cdot2^{q-A_0}$, using $\sum_{i\ge A_0}2^{-i}=2^{1-A_0}$.

* For the first row type the coordinate at index $i$ equals $[t^i]P/(1-t)^h$. For the second type it equals $[t^i]D/(1-t)^h$ since the first group has that quotient truncated below $L$. Fourier inversion works for either type with cost $\exp(O(N))$ per coordinate column. Indeed each needed binomial coefficient in $(1-t)^{-h}$ is at most $2^{H+h}$.

By multilinearity, repeated evaluation points within one group and type give zero. Bound all remaining terms by (M9). This costs at most $(q-A_0)a\log2+O(n+kN)$ in the additive upper bound for $\log|\det Y|$.

By [the trial construction, §§6–7](surface.md) choose a fixed smooth system with $E(U)\le-2.203328\cdot58^2$ and the bounds (S7). In [the energy lemma (E3)](energy.md), $S=e\log(25/8)$, and (S6)–(S7) give
$$
 \begin{aligned}
 N\sum_l \left(L_3(\beta_l)+L_1(\xi_l)\right)
  &\le ne\left(5.5+\frac{-369\log2+60\log3}{232}\right).
 \end{aligned}
$$
For coinciding evaluations use $L_2\le2L_1$. At $|\beta_l|=1/2$ use $|1-\beta_l|\le3/2$ in $c(\beta_l)$, and at $|\xi_l|=2$ use $|1-\xi_l|\le3$. The remaining quadratic terms in $e$ in (E3) and (M9) together contribute at most
$$
         e^2(\log(25/8)-1+\log(2/3))=e^2(\log(25/12)-1)\le0 .
$$
Replacing $e$ by $a$ in the remaining linear terms costs $O(kN)=o(N^2)$. Combining them gives the coefficient
$$
     5.5+\frac{447\log2+60\log3}{232}<7.2
$$
of $na$, using $\log2<0.7$ and $\log3<1.1$ by the exponential series. This proves (M1), with a uniform remainder since all ordinary evaluations are on the two fixed circles.

## 7. Finite normalization checks

Run the [modular check](matrix_check.py) to reproduce its [output](matrix_output.txt). It includes both types of evaluation and repeated points across types. It adapts the check in [the dual manuscript][dual] and [its predecessor][check].

Scale $U,u$ by $\pi$ and $V,v$ by $\pi^2$ before taking the jets and the ordinary conditions. With these coordinates the physical block after elimination has only a sign, so omit the $\pi$ factor in (M8). Give the formal parameters $G,\pi^2/4$ the values $41,19$ modulo each prime. Use $X(i,j)=M_0(i,j)$, $Y(i,j)=-3 Z_0(i,j)/2$ from [the arithmetic proof, §1](arithmetic.md), including these formal constants. The scaled $u$ frame at $z=0$ uses $m_i,-3/(2i+2)$ in degree $i+1$. In the scaled $v-Tu$ frame there the coefficients on $P,D$ in degree $i$ are $X(i,0),Y(i,0)$ by the divided difference of $s/(1-xs)$. For the negative scaled $v$ frame at $t=0$, expansion of $1/(s-z)$ gives $X(0,j),Y(0,j),1/j$ in degree $j\ge1$ on $P,D$ and the scaled $U$, with $-1$ on the scaled $V$.

The test compares the squared jet determinant to the square of the independently assembled bordered determinant times its factor from (M8). The latter calculation uses the diagonal recurrences, binomial differences of orders $h,q$ and the explicit split rows. These are finite checks of signs up to a global determinant sign, index ranges and normalization. The analytic inequality uses no modular experiment.

[old]: https://github.com/alephnan/CatalanTranscendence/blob/1c1ba49aa67b20bd869b2acc4024b9ed9e6ce580/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/matrix.md
[check]: https://github.com/alephnan/CatalanTranscendence/blob/1c1ba49aa67b20bd869b2acc4024b9ed9e6ce580/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/chart_checks.py

[dual]: https://github.com/alephnan/CatalanTranscendence/blob/caac4ed7867edf26f0407ce74e529fd7b5f8e1aa/approaches/determinants/work/DET-proposal-alephnan-20261212-dual-kernel/analytic.md
