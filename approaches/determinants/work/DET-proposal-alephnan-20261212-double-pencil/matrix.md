# From the bordered determinant to local Taylor conditions

## 1. Which determinant is estimated?

Throughout use
$$
 (n,b,q,g,h,r,k)=(40,6,0,6,3,6,1)N,\quad
 H=55N,\quad L=46N,\quad A=B=12N,\quad
 h_P=4N,\quad h_D=2N,\qquad \kappa=\pm 4/3 .
$$
In this note $r$ in the displayed tuple denotes the support parameter of [the rank proof](rank.md). The rank and the integer $h$ **in the energy lemma** are instead $5$ and $55$.

Use the polynomial pairs $(P,D)$ of [the rank proof, §1](rank.md) in its monomial bases. Let
$$
 \begin{aligned}
 M_j(P,D)&=\int_{-1}^1\int_0^1
     \left(\frac{|x|P(x)}{\sqrt{1-x^2}}-\tfrac32{\bf1}_{x>0}D(x)\right)
                      \frac{s^j}{1-xs}\,ds\,dx ,\\
 C_j(P,D)&=[t^j]\bigl(yP-D\bigr)+\kappa W_j(P),\qquad
 y=t/\sqrt{1-t^2},\qquad W_j(P)=[t^j]P(t)(1-t^{-2})^{-1/2}.
 \end{aligned}
$$
Use the Taylor branch for $y$ and the series at infinity in $W_j$. Take the matrix with the $n$ moment columns and $n$ contact columns for $b\le j<L$. At the desired input $G-\kappa\pi^2/16$, adding $\pi^2/4$ times the corresponding contact column to each rational moment column gives exactly this matrix by [the moment evaluation](digits.md). Since every contact column is retained, the same operation applies after any permitted deletions.

We prove the following **analytic bound**, using the [energy lemma](energy.md) and [trial system](surface.md). Uniformly after deleting $e\le6$ first-component rows and $e$ moment columns,
$$
       |\det(\text{remaining matrix})|\le
                             \exp((-2.193771+o(1))n^2).                \tag{M1}
$$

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

Use five original components $f=(P,D,U,V,R)$ in variable $t$. On each open half-plane take the following invertible change of component functionals:
$$
      p=P/d,\quad D,\quad u=U+\phi P+\psi_*D,\quad
      v=V+T U+S P+J D,\quad R.                                      \tag{M2}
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

For [the energy lemma, §1](energy.md), use the following rows of $C_a$ and the indicated nonnegative orders $v_{ai}$ before multiplication by $N$. The letter $C$ without a subscript denotes a component functional.
$$
\begin{array}{c|c|c|c}
 z & a=t & \text{component frame} & (v_{ai})\\ \hline
 0 &\infty & (P,D,u,v-Tu,R-(1-z^2)^{-1/2}P)& (0,0,55,49,49)\\
 \infty &0& (P,D,U,v,C=p-D+\kappa R)&(12,12,0,46,46)\\
 1&1&(P,D,U,V,R)&(4,2,0,0,0)
\end{array}                                                        \tag{M4}
$$
Their sum is $275$. At $z=0$ the fourth component is $V+(S-T\phi)P+(J-T\psi_*)D$. The two differences extend holomorphically there by subtraction under the integral near zero. The last component is $R-ip$ on the upper side. At $z=\infty$, $v$ and $p$ are holomorphic functionals in $t$ by their series, and the coefficient of $R$ in $C$ is nonzero. Thus all three matrices are holomorphic and invertible in the required charts.

We also record a chart at the ordinary point $z=-1$. In the upper half-plane use $u+i p$ and in the lower half-plane $u-i p$. These agree across both adjacent rays by (M3). They extend holomorphically at $-1$. To verify the growth there, in the integral for $\phi$ split off the portion near $x=-1$. In the coordinate $s=1+x$ its density is $s^{-1/2}$ times a holomorphic factor. Subtract the value of this factor at $1+1/z$ to reduce the singular term to a constant times $\int_0^\epsilon s^{-1/2}/(1+1/z-s)\,ds$. Substituting $s=y^2$ gives a bounded holomorphic part and a term of order $O(|1+1/z|^{-1/2})$ up to either side. The same growth holds for $p$. A single-valued holomorphic function of this growth has no pole or essential singularity. The following five components consequently form a regular frame at $-1$:
$$
                  (v,\ -i(u+i p-R),\ P,\ R,\ D)                     \tag{M5}
$$
with the indicated continuation of the second component.

## 4. Eliminating the auxiliary components

Initially take $e=0$. The polynomials $P,D,U,V,R$ have degrees $<H$ in $t$. Conditions in the first two entries of (M4) reduce $P,D$ to precisely the required monomial row spaces. The low coefficients at zero and then the jets at one are independent, with absolute determinant one on complementary monomials. For example in the first component use $t^j$ below $A$, then $t^A(t-1)^l$ for $0\le l<h_P$, then $t^{A+i}(1-t)^{h_P}$ for $0\le i<H-A-h_P$. Their leading coefficients are units and the jet equations on the middle group are triangular with diagonal one.

At $z=0$ the third equation requires $u=O(z)$. It determines all of $U$ with unit pivots. Indeed the solution is given by
$$
             u(z)=\frac z\pi\int_{-1}^1
          \left(\frac{|x|P(x)}{\sqrt{1-x^2}}-\tfrac32{\bf1}_{x>0}D(x)\right)
                                \frac{dx}{1-xz}.
$$
After subtracting $\phi P+\psi_*D$ this is a polynomial in $t$ of degree $<H$ by the divided differences $(P(x)-P(t))/(t-x)$ and the corresponding ones for $D$.

The condition at $z=0$ on the last component gives $[t^j]R=W_j(P)$ for $b\le j<H$. At $t=0$ the first $b$ equations on $C$ determine the remaining coefficients of $R$, with diagonal $\kappa$. The next $n$ equations give exactly $C_j(P,D)$.

For the fourth component use the condition $v-Tu=O(z^{1-b})$ at $z=0$, and the first $b$ equations at $t=0$, namely $v=O(t^b)$. They determine $V$ with unit pivots by specifying its coefficients of degree at least $b$ and then those of degree below $b$. The resulting function is
$$
                 v(z)=\frac{z^{1-b}}\pi\int_0^1
                                  \frac{s^{b-1}u(s)}{s-z}\,ds.       \tag{M6}
$$
For verification, subtract $T U+S P+J D$. The differences in the integrand are of the form
$$
               \frac{(s/z)^{b-1}F(1/s)-F(1/z)}{s-z}
$$
for $F=U,P,D$, respectively multiplied by $1,\phi(s),\psi_*(s)$. Taken together they are integrable since $u(s)=O(s)$ at zero. In the variable $t$ each difference for fixed $s>0$ is a polynomial of degree $<H$ by division by $st-1$ after multiplying by $t$. The sum can be integrated coefficientwise, for example by interpolation at $H$ nonreal points. This proves that (M6) gives a polynomial $V$ as required. Subtracting $Tu$ locally at $z=0$ gives the requested bound, either by subtracting the density $s^{b-1}u(s)$ at $z$ or by its analytic divided difference. Expansion at infinity gives
$$
                  v(z)=-\frac1{\pi^2}\sum_{j\ge b} M_j(P,D)t^j .
$$
Thus the last $n$ equations yield the moment columns scaled by $-1/\pi^2$. These eliminations change the absolute determinant by factors with absolute logs $O(n)$ only.

## 5. Arbitrary bounded deletions

Fix $0<e\le6$. Choose $a_l,\xi_l$ on fixed circles about zero with pairwise different radii, all $>2$, and set
$g(t)=\prod_{l=1}^e(1-a_l t)$. Use ordinary conditions in the energy lemma as follows. At $t=1/a_l$ make the four components other than $V$ zero. At $t=\xi_l$ make the first component zero. The total number is $5e$. All points are uniformly separated from one another and from the marks.

After the four conditions at each $1/a_l$, divide every component by $g$. This returns to the degree bounds of §4, with the sole exception that $V$ now has $e$ additional parameters. Use the functions $t^b/(1-a_l t)$ beside the polynomial part of $V$. Their residues are nonzero and independent, and at infinity each has order $O(t^{b-1})$. To see the determinant factors explicitly, in each polynomial space of degree $<H+e$ take the basis $g t^j$ for $0\le j<H$ and $e$ lower-degree interpolation polynomials at the zeros of $g$. Its determinant is a fixed Vandermonde factor times the $H$th power of the leading coefficient of $g$ up to sign. In the $V$ space use $g t^b/(1-a_l t)$ instead of those interpolation polynomials, changing the factor by the product of their values at the matching zeros. All these factors and inverses have log modulus $O(n)$, uniformly on the circles. At the marks, multiplication by $g$ acts on the imposed jets by triangular matrices with nonzero constant diagonals, using $w^e g(1/w)$ at infinity. The new evaluations on $P$ have the extra factors $g(\xi_l)$. This accounts for all changes in the absolute determinant up to $\exp(O(n))$ in both directions.

The extra parameters of $V$ have no effect on the solved equations of §4. In the unsolved rows at $t=0$ they give $a_l^{j-b}$ in the moment positions only. The new evaluations give $\xi_l^{A+i}(1-\xi_l)^{h_P}$ on first-component monomials and zero on the other rows. Consequently the energy lemma bounds the determinant with the following borders, after dividing out nonzero factors of absolute log $O(n)$:
* $e$ extra rows, the $l$th with entries $a_l^{j-b}$ in moment positions and zero elsewhere,
* $e$ extra columns, the $l$th with entries $\xi_l^i$ in first-component positions and zero elsewhere,
* a zero $e$ by $e$ corner.

Here the entry scalings of §4 are also removed. The coefficient of a product of prescribed powers of the $a_l$ and $\xi_l$, with the respective exponents distinct within each group, is up to sign the complementary minor. This follows by multilinearity in those rows and columns. The uniform bound on the circles bounds every such coefficient by Cauchy's formula.

By [the trial system](surface.md), the right side of (E3) for the orders (M4) is at most $-2.193771\cdot 40^2$. This gives (M1) for $e=0$ and for every stated deletion, with no assumption on the nonsingularity of the original matrix.

## 6. A disk around the required value

For the quantitative statement we need (M1) also when the rational pencil has argument
$$
          x=G-\kappa\pi^2/16+\omega,\qquad |\omega|\le e^{-4.474 n}.
$$
After the same column additions, the moment columns now read $M_j+4\omega W_j$, with the same contacts as before.

Use the chart change at $t=0$ given by
$$
                 V\longmapsto V-(4\omega/\pi^2)R .
$$
This precomposition changes just $v$ in that chart, by $-(4\omega/\pi^2)R$. All other charts at marked points stay as before. In the elimination of §4, the first $b$ equations on $v$ now add $(4\omega/\pi^2)$ times the part of $R$ below $b$ to the solved $V$. The equations of degrees $b$ through $L-1$ therefore contain the required additional $-4\omega W_j/\pi^2$. The $e$ extra polar parameters are unchanged. The determinant factors used for clearing $g$ in §5 are unchanged as well.

By [the spread estimate](surface.md) and [the uniform perturbation argument](energy.md) the energy bound holds uniformly on this disk. Together with the coefficient extraction of §5 this gives
$$
 \sup_{|\omega|\le e^{-4.474 n}}
     |\det(\text{permitted minor at }G-\kappa\pi^2/16+\omega)|
            \le \exp((-2.193771+o(1))n^2).                           \tag{M7}
$$
No change to the arithmetic calculation is needed.
