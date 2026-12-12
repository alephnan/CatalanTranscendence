# A determinant estimate for the two groups of columns

## 1. Rate at every point of a disk

Use [the full matrix (R1)](rank.md) with
$$
 \begin{gathered}
 (n,b,q,g,h,r,k,\ell)=(63,9,2,7,2,7,-4,8)N,\qquad
 (A,B,L,H,H',J_*)=(18,18,74,83,85,93)N,\\
 H'=H+q,\qquad J_*=H'+\ell,\qquad X_\kappa=G-\kappa\pi^2/16 .
 \end{gathered}
$$
Fix $\kappa\in\mathbb R\setminus\{0\}$. The Taylor calculation uses no rationality of the parameter. Identity (3) of [the local formulas](digits.md) holds for these values as well, by linearity. We develop the [five-component argument of #144][prior] using the fourth marked point, prescribed principal parts, nonzero $q$ and a trial for all these slopes. The perturbation and filtering also use the [four-component method of #182][previous].

**Uniform estimate.** For every allowed deletion of $e\le6$ first-component rows and $e$ moment columns in (R1), the determinant at $x=X_\kappa+\epsilon$ satisfies
$$
 \log |P_{I,J}(X_\kappa+\epsilon)|\le(-2.17577333+o(1))n^2
       \qquad (|\epsilon|\le \exp(-4.58022 n)).                     \tag{M1}
$$
Here $\epsilon$ may be complex, $\log 0=-\infty$, and constants can depend on the fixed slope. For the qualitative irrationality argument one may use $\epsilon=0$ and the weaker decay $2.17360120$ from the uncorrected trial. Omit §5 and use the original charts throughout §6 in that case.

In this note write $\Delta f_j=\sum_{l=0}^q(-1)^l\binom ql f_{b+j+l}$. Define
$$
 \begin{aligned}
 M_j(P,D)&=\operatorname{FP}\int_{-1}^1\int_0^1
  \left(\frac{|x|P(x)}{\sqrt{1-x^2}}-\tfrac32{\bf1}_{x>0}D(x)\right)
                       \frac{s^{b+j}(1-s)^q}{1-xs}\,ds\,dx,\\
 W_a(P)&=[t^a]_\infty P(t)/\sqrt{1-t^{-2}},\\
 C_a(P,D)&=[t^a]_0\bigl(tP(t)/\sqrt{1-t^2}-D(t)\bigr)+\kappa W_a(P).
 \end{aligned}
$$
Here $\operatorname{FP}$ is the finite part of [the local formulas, §1](digits.md) and roots in coefficient extractions have constant term one. By (3) there, adding $\pi^2/4$ times each corresponding contact column to its surviving moment column gives the physical columns $M_j(P,D)+4\epsilon\Delta W_j(P)$ and $\Delta C_j(P,D)$. This works for every allowed minor because all contact columns are retained.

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
  (P,D,U,V,R)\longmapsto (p,D,u,v,R)
  = (P/d,\ D,\ U+\phi P+\psi_*D,\ V+T U+S P+J D,\ R).                  \tag{M2}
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

In [the energy lemma](energy.md) take rank five, degree increment $93$, and $N$ layers. Use the following frames $C_a$ and orders $v_{ai}$ per layer. Write $C=p-D+\kappa R$ for a functional, distinct from the columns $C_a(P,D)$.
$$
\begin{array}{c|c|c|c}
 z & a=t & \text{component frame} & (v_{ai})\\ \hline
 0 &\infty & (P,D,u,v-Tu,R-P/\sqrt{1-z^2})& (0,0,83,74,74)\\
 \infty &0& (P,D,U,v,C)&(18,18,0,74,74)\\
 1&1&(P,D,U,V,R)&(8,8,2,0,0)\\
 -1&-1&(P,D,-i(u+i p-R),v,R)&(0,8,8,8,8)
\end{array}                                                        \tag{M4}
$$
The sum is $465$. In the upper half-plane near $z=0$ one has $P/\sqrt{1-z^2}=i p$. The last row uses this same half-plane. In the lower half-plane its third entry is $-i(u-i p-R)$, giving the same line as the conjugate functional. The term $-R$ inside the parentheses matters for compatibility with the strict gap in [the trial](surface.md). In the $t=0$ chart the entry of $R$ in $C$ is $\kappa\ne0$.

At $z=0$ the fourth component is $V+(S-T\phi)P+(J-T\psi_*)D$. The two differences extend holomorphically by subtraction under the integral near zero. At $t=0$ the coefficients of $v$ and $p$ are holomorphic by their series, with $p=tP/\sqrt{1-t^2}$. These frames are invertible by the unit entries of the auxiliary components and the two indicated choices in the first rows.

At $z=-1$ use $u+i p$ in the upper half-plane and $u-i p$ in the lower half-plane. These agree by continuation across both adjacent rays by (M3). We need the exact Taylor coefficients of the resulting functional. With $\mathfrak m(x)=|x|/\sqrt{1-x^2}$ and $a\ge1$,
$$
 [(1+t)^{a-1}]\left(\phi+\frac i{d}\right)
       =-\frac1\pi\operatorname{FP}\int_{-1}^1\mathfrak m(x)(1+x)^{-a}\,dx .
                                                                    \tag{M5}
$$
Here and below use the constant term after deleting $[-1,-1+\delta)$, as in [the moment evaluation](digits.md). To prove (M5) put $s=1+x$, $v_0=1+t$ and first take $v_0<0$, boundary value from the upper $z$ side. On $0<s<c<1$ the density is $s^{-1/2}F(s)$ with $F(s)=(1-s)/\sqrt{2-s}$. The elementary integral is
$$
 \int_0^c\frac{s^{-1/2}}{v_0-s}\,ds
    =-\frac{\pi}{\sqrt{-v_0}}+
       \sum_{j\ge0}\frac{v_0^j c^{-j-1/2}}{j+1/2},\qquad |v_0|<c .
$$
This follows by $s=y^2$ and the arctangent series. With an extra factor $s^k$ in the numerator, divide by $v_0-s$. The first term gains the factor $v_0^k$, and the coefficient at $v_0^j$ in the analytic part is
$-c^{k-j-1/2}/(k-j-1/2)$. This is exactly the negative finite part of the integral of $s^{k-j-3/2}$. Summation with the Taylor coefficients of $F$ is justified by geometric convergence on $[0,c]$ and locally uniformly for $|v_0|<c$ in the analytic part. The remaining interval is regular. After division by $\pi$ the singular term is $-F(v_0)/\sqrt{-v_0}$, canceled by $i/d$ on this side. This proves holomorphic extension and (M5) by continuation. The other coefficients in $u+i p$ and $v$ are regular there, and their entries on $U,V$ give an invertible triangular block.

## 4. Elimination at the physical point

Take $e=0$ and $\epsilon=0$ first. The barred input $(\bar P,\bar D,\bar U,\bar V,\bar R)$ to (M4) consists of polynomials of degrees $<J_*$. Put $Q=(1-t)^q$, $E=(1+t)^{\ell}$, and divide all components by $QE$ to get $(P,D,U,V,R)$. The same bar convention applies to their images under (M2). At $t=0$ remove $E$ from the equations by unit triangular changes, and at $z=0$ use $z^{\ell}E(1/z)=(1+z)^{\ell}$, also a unit.

For elimination alone replace the third component at $-1$ by $u+i p$, using the prescribed continuation in the lower half-plane. This is a constant triangular row operation and a unit-modulus scaling on the Taylor rows, since the $R$ jets there have the same length $\ell$. The energy bound uses (M4) as printed, before this operation.

For $\bar P$, the $t=1$ conditions require divisibility by $(1-t)^{q+h_P+\ell}$. For $\bar D$ the conditions at $1,-1$ require divisibility by $(1-t)^{q+h_D}E$. At $t=1$ the condition on $\bar U$ is divisibility by $Q$. With $\bar P,\bar D$ fixed, the condition on $\bar u+i\bar p$ at $-1$ specifies the first $\ell$ coefficients of $\bar U$ there. Likewise, after $\bar U$ is fixed the condition on $\bar v$ at $-1$ specifies the first $\ell$ coefficients of $\bar V$ there.

These eliminations contribute a factor
$$
                      2^{\ell(h_D+2q)}                               \tag{M5a}
$$
**multiplying** the absolute determinant of the unsolved equations to give the Taylor determinant. Indeed for successive conditions of lengths $c,d$ at $1,-1$, respectively, use the basis
$$
 (t-1)^i\ (0\le i<c),\quad
 (1-t)^c(1+t)^i\ (0\le i<d),\quad
 (1-t)^c(1+t)^d t^i\ (0\le i<J_*-c-d).
$$
Its absolute determinant is one by degrees and leading coefficients. The two sets of pivots have absolute values $1$ and $2^c$. Use $(c,d)=(q+h_D,\ell)$ in $\bar D$ and $(q,\ell)$ in $\bar U$. Conditions at only one point contribute no factor.

The conditions on $\bar R$ at $-1$ require $\bar R=E R_0$ with $R_0$ polynomial of degree $<H'$. At $t=0$ the orders $A,B$ on $P,D$ give unit pivots on the remaining quotients, leaving the $2n$ rows of [the full matrix](rank.md).

At $z=0$, multiplying the last component in the first row of (M4) by $z^{J_*-1}$ fixes the coefficients
$$
         [t^j]R_0=[t^j]_\infty QP/\sqrt{1-t^{-2}}
                         \qquad (b+q\le j<H') .
$$
At $t=0$ the low $b+q$ equations on $\bar C/E=Q(p-D)+\kappa R_0$ fix the other coefficients with pivot $\kappa$. The next $n$ give exactly $(-1)^q\Delta C_j(P,D)$ for $0\le j<n$, since $[t^{b+q+j}]Qf=(-1)^q\Delta f_j$ when $f_j$ denotes the coefficients at the appropriate end.

**The third component.** At $z=0$ multiplication by $z^{J_*-1}$ makes order $H$ on the third component equivalent to $u=O(z)$. The remaining freedom of $\bar U$ is $QE$ times a polynomial of degree $<H$. Thus these equations determine all its free coefficients with absolute pivots one. The solution is
$$
 u(z)=\frac1\pi\operatorname{FP}\int_{-1}^1
     \left(\mathfrak m(x)P(x)-\tfrac32{\bf1}_{x>0}D(x)\right)\frac{dx}{t-x}.
                                                                    \tag{M5b}
$$
It has the required order at $z=0$ by uniform expansion. Subtracting $\phi P+\psi_*D$ gives $U$ by divided differences. The polynomial parts of $P,D$ yield a polynomial of degree $<H$. For $\mathcal W_a(x)=(1+x)^{-a}$,
$$
 \frac{\mathcal W_a(x)-\mathcal W_a(t)}{t-x}
       =\sum_{j=1}^a \mathcal W_j(x)\mathcal W_{a+1-j}(t).
$$
Thus the polar part of $P$ adds poles at $-1$ of order at most $\ell$ to $U$, so $QEU$ is a polynomial of degree $<J_*$ divisible by $Q$. By (M5) those same terms in $U$ cancel the entire principal part of $(\phi+i/d)P$. This proves the required vanishing of $\bar u+i\bar p$ at $-1$ to order $\ell$.

**The fourth component.** Similarly the remaining freedom of $\bar V$ after the conditions at $-1$ is $E$ times a polynomial of degree $<H'$. At $z=0$ the order $H-b$ requires $v-Tu=O(z^{1-b})$. It fixes the coefficients of this polynomial from $b+q$ up. At $t=0$ the first $b+q$ equations on $\bar v/E$ fix the other coefficients. These pivots have absolute value one. The solution is
$$
            v(z)=\frac{z^{1-b}}{\pi(1-z)^q}\int_0^1
                      \frac{s^{b-1}(1-s)^q u(s)}{s-z}\,ds .          \tag{M6}
$$
Indeed, to verify that $\bar V=QE(v-TU-SP-JD)$ is polynomial, the integrands apart from $1/\pi$ for $F=U,P,D$ respectively are
$$
       \frac{t}{st-1}
       \left[(-t)^q(st)^{b-1}(1-s)^q E(t)F(1/s)-Q(t)E(t)F(t)\right]
$$
times $1,\phi(s),\psi_*(s)$. The bracket is polynomial of degree $<J_*$ and vanishes at $t=1/s$, for fixed $0<s<1$. Hence each expression is a polynomial of degree $<J_*$. Their sum is integrable at zero by $u(s)=O(s)$, and at one by the endpoint bounds of §2, since all rational inputs are regular there. Interpolation at $J_*$ nonreal points proves the polynomial assertion after integration. Formula (M6) is regular at $-1$, so $\bar v$ there has the required order.

Locally at $z=0$ subtract the density $s^{b-1}(1-s)^q u(s)$ at $s=z$ in (M6). Its divided difference integrates to a holomorphic function there, giving the required order of $v-Tu$. Expansion at $t=0$ gives
$$
             \bar v/E=Q v=\frac{(-1)^{q+1}}{\pi^2}
                                \sum_{j\ge0} M_j(P,D)t^{b+q+j}.
$$
The finite part in (M5b) commutes with the $s$ integral by uniform subtraction on a negative endpoint neighborhood and ordinary integrability elsewhere, as in [the moment evaluation](digits.md). This proves that the last $n$ fourth-component equations are the desired moments, scaled by $(-1)^{q+1}/\pi^2$.

## 5. A change at zero in the polynomial coordinate

Precompose the $t=0$ frame by the identity with one added entry, changing
$$
                  \bar V\longmapsto\bar V-(4\epsilon/\pi^2)\bar R.  \tag{M7}
$$
The other components there stay fixed. After removing $E$ this changes $Qv$ by $-(4\epsilon/\pi^2)R_0$ in that frame. The first $b+q$ coefficients of this change are canceled by adding to $\bar V$ the polynomial $E$ times $(4\epsilon/\pi^2)$ times the truncation of $R_0$ below $b+q$, preserving the other solved equations. At the remaining $n$ places the change is $(-1)^{q+1}4\epsilon\Delta W_j(P)/\pi^2$, exactly the required slope. Thus, denoting the Taylor determinant by $\tau$, we have
$$
 |\tau|=2^{\ell(h_D+2q)}|\kappa|^{b+q}\pi^{-2n}
                 |\det\mathcal A_\kappa(X_\kappa+\epsilon)|,
$$
where $\mathcal A_\kappa$ is the full matrix (R1). The change (M7) is constant in $t$ and has determinant one. By [the trial bound and the separating curve](surface.md), including (S5a), and [the uniform perturbation estimate](energy.md#6-a-uniform-perturbation-on-one-side-of-a-curve), this gives (M1) for $e=0$.

## 6. Arbitrary allowed deletions

For $1\le e\le 6$ choose $\alpha_l,\xi_l$, $1\le l\le e$, on circles about zero with fixed pairwise different radii greater than two. Put $\beta_l=1/\alpha_l$ and $F(t)=\prod_{l=1}^e(1-\alpha_l t)$. Take inputs of degrees $<J_*+e$. Prescribe zeros of all barred components other than $\bar V$ at each $\beta_l$ and zeros of $\bar P$ at each $\xi_l$. This adds the required number of ordinary conditions in [the energy lemma](energy.md), independent at each point with uniformly disjoint compact loci.

Divide the components by $F$. The components other than the fourth are again polynomials of degrees $<J_*$. The fourth has, in addition to such a polynomial, $e$ free terms
$$
                    \frac{E(t)t^{b+q}}{1-\alpha_l t}.
$$
Indeed, multiplying back by $F$ gives independent values at the $\beta_l$. At each mark the division changes the equations by triangular matrices with nonzero constant diagonals, using $z^e F(1/z)$ at $z=0$. This includes the changed frame (M7). At $t=\xi_l$ it contributes an additional nonzero factor $F(\xi_l)$.

All basis changes and triangular factors in this division have absolute log determinants $O(n)$, uniformly on the circles. Beside $Ft^i$ for $0\le i<J_*$ use $e$ interpolation polynomials of degrees $<e$ at $\beta_l$ in each component other than the fourth. Their combined basis in each component has determinant of modulus $|\operatorname{lc} F|^{J_*}/|\prod_{l<m}(\beta_m-\beta_l)|$ by the leading coefficients. In the fourth component replace those interpolation polynomials by $F(t)E(t)t^{b+q}/(1-\alpha_l t)$, contributing the extra product of the diagonal evaluation values. All factors and their reciprocals are bounded by fixed constants raised to $O(n)$ by the separate radii.

The extra fourth-component terms vanish at $-1$ to order $\ell$, have growth $O(t^{b+q+\ell-1})$ at infinity, and after division by $E$ vanish to order $b+q$ at zero. Thus they do not affect the solved equations. They give $\alpha_l^j$ in the remaining moment positions $0\le j<n$, and zero elsewhere. The extra evaluations of the first component give $\xi_l^i(1-\xi_l)^{h_P+q+\ell}$ on a row with $P=t^i(1-t)^{h_P+\ell}/E$, and zero on a row with $P=0$. They do not involve the new fourth-component terms.

After removing these row and column factors, and accounting for (M5a) exactly as in §5, we get the estimate in (M1) for the bordered determinant
$$
 \det\begin{pmatrix}
  \mathcal A_\kappa(X_\kappa+\epsilon)&
       (\mathbf1_{P\ne0}\xi_l^i)\\
       (\mathbf1_{\rm moment}\alpha_l^j)&0
 \end{pmatrix}.                                                     \tag{M8}
$$
Here $i$ is the actual power of $t$ in [the row definition](digits.md), from $A$ through $H-h_P-1$, and $j$ is the filtered column index starting at zero.

For allowed $I,J$ label the $e$ variables of each type in the order of the deleted rows and columns respectively. The coefficient of $\prod_l \xi_l^{i_l}\alpha_l^{j_l}$ in (M8) is the required minor up to sign, by expansion in the extra columns and rows. The coefficient estimate by integration on the circles costs no increase since all radii exceed one. This proves (M1) uniformly in the deleted indices and $\epsilon$, including at zeros of the full determinant.

[previous]: https://github.com/alephnan/CatalanTranscendence/blob/51ea4920733476746eb6a6169dfea8c5080ccb3f/approaches/determinants/work/DET-proposal-alephnan-20261212-deformed-energy/analytic.md
[prior]: https://github.com/alephnan/CatalanTranscendence/blob/30fd5dd14e6480ebecec90d26c0cf47bc4a973d9/approaches/determinants/work/DET-proposal-alephnan-20261212-double-pencil/matrix.md
