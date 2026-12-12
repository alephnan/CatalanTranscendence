# Which determinant enters the rank comparison?

## The real solution and its monodromy

Here the argument for the index delay works for **every** complex initial value. We supply the normalization at $G/2$ to specify the consumer. In the variable $t=16z$ put
$$
 F(t)=\sum_{j\ge0}\binom{2j}{j}^2(t/16)^j,\quad
 E=F(t),\quad C=F(1-t),\quad v=\sqrt{1-t},\qquad
 \mathcal L=\frac d{dt}t(1-t)\frac d{dt}-\frac14 .
$$
Then $\mathcal L E=\mathcal L C=0$ and (1) gives $\mathcal L(Y/v)=-1/(16v)$. On $0<v<1$ use the signed solution
$$
 H=h(v),\qquad
 h(u)=\kappa F(u^2)-\tfrac u4\sum_{j\ge0}e_j u^{2j},\quad
 \kappa=\pi^2/16,\quad
 e_j=\left(\frac{4^j}{(2j+1)\binom{2j}j}\right)^2 .                   \tag{12}
$$
Substitution gives the inhomogeneous equation. It has an analytic germ at $v=0$. To see regularity also at $v=1$, use
$$
 h(u)=\tfrac14\int_0^{\pi/2}
     \frac{\arccos(u\sin\theta)}{\sqrt{1-u^2\sin^2\theta}}\,d\theta .
$$
Indeed $\sqrt{e_j}=\int_0^1(1-y^2)^jdy$ by integration by parts. In the product of two copies, substitute $y=\cos\theta$ in the first, sum geometrically and integrate the second by arctangent. The constant $\pi/2$ part of the arccosine gives $\kappa F(u^2)$ by the binomial expansion. The integrand without $1/4$ is bounded by $\pi/2$ since $\sin s\ge 2s/\pi$ on $[0,\pi/2]$. At $u=1$ the integral becomes
$$
  \tfrac14\int_0^{\pi/2}\theta\,d\theta/\sin\theta
       =-\tfrac12\int_0^1\log y\,dy/(1+y^2)=G/2 ,
$$
by parts and $y=\tan(\theta/2)$. The series for the last integral integrates absolutely term by term in the sense of the sum of the integrals of absolute values. A local analytic particular solution exists at $t=0$ by (1). The other homogeneous branch has a logarithm. Boundedness gives regularity and
$$
                    Y_{X_0}=v\{H+(X_0-g)E\},\qquad g=G/2.
$$

In the ordered homogeneous column $(E,iC)^{\mathsf t}$, positive loops about $t=0,1$ act by
$$
        M_0=\begin{pmatrix}1&0\\2&1\end{pmatrix},\qquad
        M_1=\begin{pmatrix}1&-2\\0&1\end{pmatrix}.
$$
This follows from the coefficient $-1/\pi$ of the logarithm times the regular homogeneous solution at either cusp ([DLMF 15.8.10](https://dlmf.nist.gov/15.8.E10)). On the signed $v$-sphere punctured at $1,0,-1,\infty$, the first two positive loops from the real interval act by $M_0,M_1^2$ and fix $H$. Reach the negative interval by a half-turn around $v=0$. There
$$
                         H=2\kappa C-h(-v),                          \tag{13}
$$
and the second term is regular at $-1$. The loop there thus moves $H$ by a **nonzero** homogeneous solution.

In particular the monodromy on the affine plane of inhomogeneous solutions has Zariski closure the full group of determinant-one affine transformations. Indeed the powers of the first two loops give both unipotent one-parameter groups in the closure, since a polynomial vanishing on all integer powers vanishes on the entire parameter line. They generate $\mathrm{SL}_2$. With the origin at $H$, cancel the linear part of the third loop using that group. The remaining nonzero translation and its conjugates give all translations. Passing from $H$ to $vH$ and using initial value and derivative as coordinates at an ordinary point is an invertible affine change. The same closure therefore acts for (1). All the signed loops project to loops of (1).

## Order of contact

For every fixed $k$ there is a constant $C_k$ such that a nonzero coefficient vector in (2), combined at any $X_0\in\mathbb C$, has order at zero at most $mN+C_k$. Here nonzero refers to the coefficient vector, so this includes linear independence.

Let $P(z,U,V)$ denote the combination as a polynomial in the two solution variables, of highest total degree $s\le k$. Its coefficients have $z$-degree below $N$. Define $\nabla P$ by differentiating along the solutions of (1), sending $U$ to $V$ and $V$ to the rational affine expression for $Y''$ from (1). Degrees in $U,V$ do not increase. Put $d=(s+1)(s+2)/2$.

The $d$ rows $P,\nabla P,\ldots,\nabla^{d-1}P$ in the monomial basis through degree $s$ are independent over $\mathbb C(z)$. Otherwise take the first dependence, with $j<d$ preceding rows. These $j$ rows satisfy a closed first-order linear system with rational coefficients. At a generic ordinary basepoint evaluate them as polynomials in arbitrary initial data of (1), keeping degree $s$ for the first row. On continuation along any loop avoiding the finitely many extra poles, the list transforms by a constant invertible matrix from the closed system. It also transforms by substitution of the monodromy of the initial data. Thus their span is invariant under the affine group above, since the condition of preserving a subspace is polynomial in the group entries and small detours around extra poles preserve the original monodromy.

Any invariant subspace containing a polynomial of degree $s$ contains the full space through degree $s$. Translations give partial derivatives by taking coefficients in the translation parameter. For $s>0$ these include a polynomial of degree $s-1$, so induction gives every lower degree. In the top degree, diagonal determinant-one matrices separate the monomials by distinct weights. A shear applied to one monomial supplies a pure power and the opposite shear supplies all monomials, by coefficient extraction. The case $s=0$ is immediate. This contradicts $j<d$.

Clear the finitely many row denominators with a fixed polynomial depending only on $k$. The resulting square polynomial matrix has nonzero determinant of degree at most $dN+O_k(1)$. On multiplication by the solution monomial column its entries are the first $d$ successive derivatives of the combination, including order zero, times the fixed clearing polynomial. Applying the adjugate and taking the coordinate of the constant monomial shows that if the combination has order $l$, this determinant has order at least $l-d+1$. This proves the bound. In particular the first $M+C_k+1$ rows have full rank, and greedy selection as in Theorem 1 gives $n_i=i+O_k(1)$.

## The analytic comparison

Let $X_0$ lie in a number field $K$. Use the usual absolute values extending the real absolute value or $|p|=p^{-1}$, with weights $w_\lambda=[K_\lambda:\mathbb Q_p]/[K:\mathbb Q]$, including the infinite places. Let $\phi_\lambda$ be analytic on a neighborhood of the closed unit disk over the completed algebraic closure, fixing zero with nonzero derivative and equal to the identity almost everywhere. Assume $Y_{X_0}\circ\phi_\lambda$ is meromorphic on the open disk at every place, meaning at a finite place that its restriction to any smaller closed disk is a quotient of convergent series. Then $Y_{X_0}'\circ\phi_\lambda$ is meromorphic by the chain rule. Define
$$
 \begin{aligned}
 L_\lambda&=\log|\phi_\lambda'(0)|,\qquad
 I_\lambda=\begin{cases}
 \displaystyle\iint_{\mathbb T^2}\log|\phi_\lambda(u)-\phi_\lambda(v)|\,
                         d\mu(u)d\mu(v),&\lambda\mid\infty,\\
 \log\|\phi_\lambda\|_1,&\text{finite},
 \end{cases}\\
 L&=\sum_\lambda w_\lambda L_\lambda,\qquad
 I=\sum_\lambda w_\lambda I_\lambda ,
 \end{aligned}
$$
using probability Haar measure on the circle and the Gauss norm at finite places.

**Theorem 2 (proved here).** For every such system,
$$
                       mL-I\le 2(B_k-T_k)/m.                         \tag{14}
$$
The comparison is patterned on [Calegari, Dimitrov and Tang, Theorem 2.1](https://arxiv.org/html/2510.04156v1#S2.SS1). We give the determinant argument for this setting, including the dependence on the selected orders.

Choose the greedy nonzero determinant at $X_0$ from Theorem 1 and write $\Delta=\Delta(X_0)$. Composing each column with $\phi=\phi_\lambda$ multiplies $\Delta$ by $\phi'(0)^{\sum n_i}$. Indeed each unselected row is in the span of earlier selected ones, and the composed rows are lower triangular combinations with that diagonal. Multiplying every column by a common analytic factor with constant term one leaves the determinant unchanged by the same argument. At each fixed place we claim
$$
 \limsup_{N\to\infty}\frac2{mN^2}
          \left(\log|\Delta|+\sum_i n_i L_\lambda\right)
                    \le I_\lambda.                                  \tag{15}
$$

First work on radius $\rho<1$. Clear all poles on this disk by a common polynomial with constant term one, independent of $N$ since there are only $m$ fixed monomials. Over the nonarchimedean field this follows by taking slightly larger radii inside the open disk and factoring denominators on the smaller closed disk, as in [the division argument](boundary.md#finite-places). At a finite place the order-$n$ coefficient of a cleared column is bounded by
$$
                C_\rho \rho^{-n}\|\phi\|_\rho^j .
$$
Use the ultrametric determinant inequality and sum the $j$ over the $m$ blocks. Since $\sum n_i=m^2N^2/2+O_k(N)$, taking $N\to\infty$ then $\rho\uparrow1$ gives (15).

At an infinite place let $\nu$ be the image of the uniform measure on the radius-$\rho$ circle under $\phi$. In each of the $m$ polynomial blocks replace the powers by
$$
         Q_j(x)=\prod_{h\ne j}(x-p_h)
$$
for the same $N$ distinct points $p_h$ on this image. The basis change has determinant of absolute value $V=\prod_{h<j}|p_h-p_j|$ by evaluation at the points. A unitary change of all $M$ columns now triangularizes the matrix of the selected coefficients. The resulting columns have successive orders $n_i$, since those orders were selected at the first rank increases and the previous transformations preserve this property. Each column is bounded on the circle by $C_\rho\sqrt M\max_j|Q_j(\phi)|$. Jensen's inequality on its leading coefficient, summed over the columns, gives
$$
 \log|\Delta|+\sum_i n_i\log(\rho|\phi'(0)|)
 \le mN\int\max_j\log|Q_j(x)|\,d\nu(x)-m\log V+O_\rho(N\log N).
$$
Take the $p_j$ independently with law $\nu$. Put $J_\rho=\iint\log|x-y|\,d\nu(x)d\nu(y)$. The expectation of $\log V$ is $N(N-1)J_\rho/2$. The maximum in the integral is the sum of the $N$ logarithms minus the least one. The expected integral of the least term has absolute value $O_\rho(\sqrt N)$ by bounding it by the Euclidean norm of all the terms. Thus the expected right side is $mN^2J_\rho/2+o_\rho(N^2)$.

For these integrations one has $\nu(B(w,s))\le C s^\epsilon$ for small $s$, uniformly for $\rho$ near one. On a compact annulus use finitely many local charts in which $\phi$ is a constant plus a power of a coordinate. Factoring a difference of powers places the preimage in a union of boundedly many disks of radii $O(s^{1/e})$ for power $e$, using smaller charts with Lipschitz inverses. This proves the estimate by arc length. In particular the log kernels are uniformly square integrable, the points are almost surely distinct, and truncation gives $J_\rho\to I_\lambda$. This proves (15).

Take a finite set of places containing the infinite ones, all with nonidentity templates, and those where $X_0$ is nonintegral. Outside it, $q\Delta$ is integral by definition of $q$. The sum of $w_\lambda\log|\Delta|$ outside the set is therefore at most $\log q$. Sum (15) on the set and use the product formula and (3). This proves (14).
