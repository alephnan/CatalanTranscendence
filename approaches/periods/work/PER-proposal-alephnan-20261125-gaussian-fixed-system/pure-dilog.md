# A pure-dilogarithm formula of order three

Write \(G=\sum_{j\ge0}(-1)^j/(2j+1)^2\) and take \(\operatorname{Li}_2\) on its power-series branch. For **every integer \(b\ge2\)** one can compute distinct upper-half-plane Gaussian rationals \(z\) and nonzero signed dyadic coefficients \(c_z\) such that

\[
 G=\sum_z c_z\Im\operatorname{Li}_2(z),\qquad
 |z|\le 1/b,\qquad H(z)\ll b^7.
 \tag{1}
\]

Here \(H\) is the absolute multiplicative Weil height. There are \(O(b^3)\) conjugate pairs, \(\sum |c_z|=O(b^3)\), and a common power of two less than \(8\log_2(2b+2)\) clears the coefficients. The ordinary holomorphic dilogarithm is the **same function** at every argument and at every \(b\).

Define a one-variable interpolation of these evaluations by

\[
 F_b(T)=\sum_z\frac{c_z}{2i}
 \{\operatorname{Li}_2(bzT)-\operatorname{Li}_2(b\bar zT)\}.
 \tag{2}
\]

It is a rational-coefficient transcendental G-function, has radius of convergence at least one, and satisfies \(F_b(0)=0,\ F_b(1/b)=G\). Its minimal homogeneous differential order over \(\mathbb C(T)\) is exactly **three**. For each \(d\ge1\), the minimal homogeneous order of \(F_b^d\), and the minimum order of a common homogeneous operator for \(1,F_b,\ldots,F_b^d\), are both \(\binom{d+2}{2}\). None of these order bounds depends on \(b\).

## Eliminating the logarithmic products

For \(\tau u=u/(u-1)\), put \(J(u)=\operatorname{Li}_2(u)+\operatorname{Li}_2(\tau u)\). Landen's identity gives \(J(u)=-\frac12\log^2(1-u)\). It also follows by differentiating the two sides and using their value at zero. If \(y\in[0,1)\) is real and \(z\) is sufficiently small, set \(u=y+(1-y)z\). Since \(1-u=(1-y)(1-z)\) and \(1-y>0\), the principal logarithms add. Polarization gives the exact equality

\[
 \log(1-y)\log(1-z)=J(y)+J(z)-J(u).
 \tag{3}
\]

In particular the imaginary part is \(\Im(J(z)-J(u))\). This identity replaces a product of two ordinary logarithms by values of the ordinary dilogarithm. [NIST DLMF §25.12(i), formula 25.12.3](https://dlmf.nist.gov/25.12.E3)

Run the [Gaussian subdivision, Theorem 1](../PER-proposal-alephnan-20261125-gaussian-dilog/descent.md) at \(R=2b+2\). It gives positive dyadic \(d_w\) such that \(G=\sum_w d_w D(1/w)\) with \(R\le|w|<R^2+1,\ \Re w\ge1,\ \Im w\le-1\). For \(z=1/w,\ N=|w|^2\), its Theorem 2 gives an exact integer decomposition

\[
 \log N=\sum_y m_{w,y}[-\log(1-y)],\qquad 0<y<1/R .
\]

Specifically \(e=\lfloor\log_2N\rfloor,\ j=\lfloor RN/2^e\rfloor,\ v=(RN-j2^e)/(RN)\). Each \(y=1/k,\ R<k\le2R\), has multiplicity \(e+\mathbf1_{k\le j}\); a nonzero \(v\) contributes one more copy. Coincident terms add. The formula telescopes to \(\log N\). Using \(D(z)=\Im\operatorname{Li}_2(z)+\frac12\log N\,\Im[-\log(1-z)]\), equation (3) yields

\[
 D(z)=\Im\!\left(\operatorname{Li}_2(z)+
        \frac12\sum_y m_{w,y}\,[J(z)-J(y+(1-y)z)]\right).
 \tag{4}
\]

Expand \(J\), replace each lower-half-plane argument by its conjugate with reversed sign, add all coincident coefficients and discard zeros. This constructs (1) with real rational coefficients. The intermediate \(u\) has modulus at most \(y+(1-y)|z|\le2/R\). Both \(|\tau u|\) and \(|\tau z|\) are at most \(2/(R-2)=1/b\). Every evaluation in (4) is therefore inside the power-series disk. The original heights satisfy \(H(z)<R^2+1\) and \(H(y)\le R(R^2+1)^2\). The standard height inequalities applied to \(u=1-(1-y)(1-z)\) and the integral linear fractional map \(\tau\) give \(H(u)\le8H(y)H(z)\) and \(H(\tau u)\le2H(u)\).

There are \(O(R^2)\) original leaves and \(O(R)\) real logarithm arguments per leaf. The total multiplicity per leaf is \(O(R\log R)\). Since \(\sum_w d_w\le(R^2+2R)/\log R\) by [(3) of the preceding weight calculation](../PER-proposal-alephnan-20261125-gaussian-dilog/rank.md), the sum of absolute output coefficients is \(O(R^3)\). The single factor \(1/2\) in (4) doubles the common denominator at most once. The subdivision bounds its original value by \(4\log_2R\).

## The minimum homogeneous orders

Let the collected slopes in (2) be \(\lambda=bz,b\bar z\), with nonzero weights \(h_\lambda=c_z/(2i),-c_z/(2i)\), respectively. Put \(\theta=T\,d/dT\). Then

\[
 \theta^2F_b=A_b(T),\qquad
 A_b(T)=\sum_\lambda h_\lambda\frac{\lambda T}{1-\lambda T}\in\mathbb Q(T).
 \tag{5}
\]

Conjugation fixes every Taylor coefficient. At \(1/\lambda\) the summand for \(\lambda\) has a nonzero simple pole and every other summand is regular. Consequently \(A_b\ne0\), and \((\theta-(\theta A_b)/A_b)\theta^2\) annihilates \(F_b\). The coefficients of (2) have exponential conjugate bounds, and a geometric factor times \(\operatorname{lcm}(1,\ldots,n)^2\) clears them through order \(n\), with \(b\) fixed. Together with (5) this verifies the G-function definition. Formula (1) gives its value at \(1/b\).

Here is a lower bound that also treats every symmetric power. At an ordinary base point near zero choose \(L=\log T\). A small based positive loop about any one active \(1/\lambda\), with zero winding about zero or the other poles, changes \(\theta F_b=-\sum h_\lambda\log(1-\lambda T)\) by \(-2\pi i h_\lambda\). It therefore sends \(F_b\) to \(F_b+cL+k\) with \(c\ne0\) and fixes \(L\). A small loop about zero fixes \(F_b\) on its principal branch and translates \(L\) by \(2\pi i\). The commutator of the two actions fixes \(L\) and translates \(F_b\) by a nonzero constant \(c'\) (the sign depends on loop order). The infinitely many translates show that \(F_b\) is transcendental over \(\mathbb C(T,L)\). The zero loop likewise shows that \(L\) is transcendental over \(\mathbb C(T)\).

The continuations of \(F_b^d\) include \((F_b+n(cL+k)+m c')^d\), \(m,n\in\mathbb Z\). Polynomial interpolation in \(m,n\) shows that their constant-linear span contains every multinomial coefficient function \(F_b^{\,d-j-k'}(cL+k)^j\) with \(j,k'\ge0,\ j+k'\le d\). These \(\binom{d+2}{2}\) functions are independent, by the algebraic independence just proved, and span all monomials \(F_b^a L^j\) of total degree at most \(d\). A homogeneous scalar ODE of order \(h\) has local solution space of dimension \(h\). Thus \(F_b^d\) has minimal order at least \(\binom{d+2}{2}\).

For the upper bound the triple \((1,\theta F_b,F_b)\) satisfies a first-order linear system over \(\mathbb Q(T)\) by (5). Its degree-\(d\) monomials form a system of size \(\binom{d+2}{2}\) by the product rule. Elimination supplies an operator of at most that order for \(F_b^d\). Its solution space contains all continuations described above, hence contains \(1,F_b,\ldots,F_b^d\). This proves the common-order statement as well. [Calegari–Dimitrov–Tang, §15.1, Theorem 15.1.3 and Remark 15.1.5, for the separate specialization step](https://math.uchicago.edu/~fcale/papers/L2chi.pdf#page=190)
