# Height of a secant to a twisted cubic

Use the heights of [the main proof](proof.md). Given a twisted cubic over $\overline{\mathbb Q}$, let $h_Q$ be the height of the Plücker coordinates of its three quadrics, in the ordinary monomial basis. For two distinct projective points $x,y$ of that curve we prove
$$
                  3h(x\wedge y)\le 2h(x)+2h(y)+5h_Q+O(1).            \tag{10}
$$
The constant is absolute. Since $h_Q\le l+O(1)$ by taking minors of the three integral rows in (8), this suffices for (9).

## 1. Coordinates and changes of parameter

Use the model
$$
 \begin{aligned}
  f(s,t)&=(s^3,s^2t,st^2,t^3)^{\mathsf T},\\
  q(z)&=(z_0 z_2-z_1^2,\ z_0 z_3-z_1z_2,\ z_1 z_3-z_2^2)^{\mathsf T}.
 \end{aligned}
$$
The zeros of $q$ are exactly the projective points of $f$, by dividing by $z_0$ or taking $z_0=0$. They give all three independent quadrics, since substitution into the ten monomials spans the seven binary sextics. Choose $T$ of determinant one over $\overline{\mathbb Q}$ such that our curve is $Tf$, scaling the representing matrix by a fourth root if necessary. The three equations are $q(T^{-1}z)$. With quadrics represented by symmetric matrices, direct expansion gives
$$
   \det\big(u^{\mathsf T} q(T^{-1}z)\big)
            = (u_2^2-u_1u_3)^2/16 .
$$
Here and below a determinant of a quadric means that of its symmetric matrix. Write $u^{\mathsf T} J u=u_2^2-u_1u_3$.

Let $G_g$ denote the matrix $f(ga)=G_g f(a)$ for $g\in\mathrm{SL}_2$. We have $\det G_g=1$ and
$$
               q(G_g z)=O_g q(z),\qquad O_g J O_g^{\mathsf T}=J .
$$
In fact $O_g$ is the action on the column $(s^2,2st,t^2)^{\mathsf T}$, of determinant one. This follows by substitution for diagonal matrices and the two elementary shears, which generate $\mathrm{SL}_2$. For instance $t\mapsto t+cs$ sends $(q_1,q_2,q_3)$ to $(q_1,q_2+2c q_1,q_3+c q_2+c^2 q_1)$.

Over an algebraically closed field of characteristic zero these actions give **all** $O$ of determinant one with $OJO^{\mathsf T}=J$. Indeed such $O$ preserves the conic of $J^{-1}$, parameterized bijectively by $(s^2,2st,t^2)$ on the projective line. The parameter change and its inverse are rational by taking coordinate ratios. Degrees of rational maps of the projective line multiply under composition, by substitution into coprime homogeneous pairs with no common zero. Thus the change has degree one, represented after scaling by some $g\in\mathrm{SL}_2$. Since $O$ and $O_g$ agree projectively on the whole conic, they are proportional. Four points of the conic form a projective frame since no three are collinear. Preservation of $J$ and the determinants force the scalar to be one.

## 2. A local normalization

Work in an algebraic closure at any place of $\mathbb Q$ with the maximum norm. In local estimates $\lesssim$ permits a fixed constant at infinity and at two, and has constant one elsewhere. Let $R$ be the coefficient matrix of $q(T^{-1}z)$ and $Z$ the maximum norm of its three-row minors. A change
$$
            T\longmapsto T G_g^{-1},\qquad R\longmapsto O_g R
$$
preserves $Z$ and determinant one. We can make this change locally to obtain
$$
                             \|R\|\lesssim Z.                          \tag{11}
$$

To see this, let $M$ consist of three columns with $|\det M|=Z$. Then $\|M^{-1}R\|\le 1$ by the maximal minors. The determinant formula of §1 applied to these normalized equations gives
$$
         H=M^{-1}J M^{-\mathsf T},\qquad \|H\|\lesssim1.
$$
Indeed the coefficients of $(u^{\mathsf T} H u)^2$ are bounded, and those of the unsquared form have bounded norm by the polynomial norm argument of the main proof. This also bounds the matrix entries after division by two.

Write $H=U J U^{\mathsf T}$ with $\|U\|\lesssim1$. For clarity, a symmetric invertible matrix of bounded norm admits a congruence diagonalization with bounded change and inverse. Use as first pivot a diagonal entry of maximal magnitude if possible. Otherwise a coordinate sum or difference has value comparable to the maximal entry by polarization, with no loss at odd primes. Make that vector a basis vector via an elementary change, then eliminate the first row and column off the diagonal, with bounded coefficients. Iterate in the fixed dimension. Take square roots of the resulting diagonal, using also a fixed factorization of $J$ by the same procedure with bounded inverse, since its determinant is a unit at odd primes. This proves the assertion. We have $|\det U|=Z^{-1}$. Consequently $\|U^{-1}\|\lesssim Z$. Replacing $U$ by $-U$ if necessary, $O=U^{-1}M^{-1}$ has determinant one and $OJO^{\mathsf T}=J$. By §1 it is available, and $\|O R\|\lesssim Z$, proving (11).

## 3. Endpoints, tangents and divided differences

Use the normalization (11). Then
$$
                              \|T\|\lesssim Z^{3/2}.                    \tag{12}
$$
Indeed, the symmetric matrix of $q_3=z_1 z_3-z_2^2$ has adjugate a fixed nonzero multiple of $e_0 e_0^{\mathsf T}$ with coefficient a unit at odd primes. After substitution by $T^{-1}$ its adjugate is that multiple of $(Te_0)(Te_0)^{\mathsf T}$. Its entries are three-row minors of a matrix of norm $\lesssim Z$, giving $\|Te_0\|\lesssim Z^{3/2}$. This also bounds $\|Tf(a)\|$ for any parameter $a$ of norm one, by replacing $T$ by $T G_g$ for a bounded determinant-one change with first column $a$. Complete that column using a largest coordinate, so $g,g^{-1}$ and the actions on the quadrics are bounded. Apply this to $(1,0),(1,1),(1,-1),(0,1)$, whose images under $f$ form a basis of determinant of magnitude two, to get (12).

Write $A=Tf(a)$ and $D=Tf(c)$ for the two points and $[a,c]=a_0c_1-a_1 c_0$. The ratio
$$
                R_*=\frac{\|A\wedge D\|^3}{|[a,c]|^3\|A\|^2\|D\|^2}
$$
is invariant under rescaling either parameter and under the simultaneous changes $T\mapsto TG_g^{-1}$, $(a,c)\mapsto(ga,gc)$. After (11), scale both parameters to norm one and put the smaller image first. By a bounded determinant-one change as above, arrange $a=(1,0)$ while maintaining (11) and (12) up to the allowed constants. Write $c=(s,t)$ of bounded norm, $t=[a,c]\ne0$, and put
$$
                  u=\|A\|=\|Te_0\|,\qquad v=\|D\|,\qquad u\le v .
$$
The simultaneous parameter change leaves the image vectors unchanged.

For $u\ge Z^{-1/2}$, subtract $s^3 A$ from $D$ before wedging to get
$$
        \|A\wedge D\|\lesssim |t|\|T\|u,\qquad
        R_*\lesssim Z^{9/2} u/v^2\le Z^5.
$$
For $u\le Z^{-1/2}$ we use two additional estimates. Write $p_i$ for row $i$ of $T^{-1}$, starting at zero. The polarizations of $q_1(T^{-1}z),q_2(T^{-1}z)$ with first input $A$ are respectively $p_2,p_3$. Therefore
$$
 \begin{aligned}
       \|A\wedge Te_1\|&=\|p_2\wedge p_3\|\lesssim Z^2 u^2,\\
                 |t|^3&=|p_3 D|\lesssim Z u v .
 \end{aligned}
$$
The first equality uses complementary minors and $\det T=1$. It controls the tangent term in the expansion
$$
        \|A\wedge D\|\lesssim
         \max\big(|t| Z^2 u^2,\,|t|^2 Z^{3/2}u\big) ,
$$
using (12) for the two remaining powers of $t$ and the ultrametric inequality at finite places. Consequently
$$
      R_*\lesssim \max\big(Z^6u^4/v^2,\,|t|^3 Z^{9/2}u/v^2\big)
           \lesssim \max\big(Z^6u^2,\,Z^{11/2}u\big)\le Z^5 .
$$
Sum logarithms with the height convention of the main proof on the original global data. The nonzero scalar $[a,c]$ drops out and the sum for $\log Z$ is $h_Q$. This proves (10).
