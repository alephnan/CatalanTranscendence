# The contributions of every embedding

Use the usual absolute value at each local field in this proof. Local-degree weights are restored at the end. Retain \(E,V,H,g,\kappa,w,v,t\) from [(2)](recovery.md). Put \(C_*=\pi F(1/2)^2/2\).

**Proposition 3.** Suppose \(g\) algebraic of degree \(d\), \(K=\mathbb Q(g)\), and \(H\circ\phi_\lambda\) meromorphic at every place, with the maps in [Lemma 1](criterion.md). Let \(\eta=-\tfrac12\sum e_n\in\mathbb Q_2\) be the actual dyadic endpoint from #41. Write \(e=1\) if an embedding sends \(g\) to \(\eta/2\), and \(e=0\) otherwise. Then
\[
                         L_\phi\le\frac{\log C_*+e\log2}{d}.            \tag{3}
\]
No relation between the real \(g\) and the dyadic \(\eta/2\) is assumed.

### One integral homogeneous solution

At any one place where \(E\circ\phi\) is meromorphic, its local derivative has usual absolute value at most one. First observe
\[
 E=\sum_{j\ge0}\binom{2j}j^2\frac{z^{2j}}{(1+4z^2)^{2j}}\in\mathbb Z[[z]].
\]
Its powers are integral, holonomic and independent over \(K(z)\) by the homogeneous monodromy proved in [Lemma 2](recovery.md). At every finite place the identity is an admissible template for these powers. At every complex or real embedding there are admissible templates of derivative arbitrarily close to one. Here is an explicit choice. Write \(Q=\exp(\pi i\tau/2)\), and define
\[
 \Phi(Q)=\frac{\theta_2(0\mid2\tau)}{2\theta_3(0\mid2\tau)}
     =Q\frac{\sum_{n\ge0}Q^{4n(n+1)}}{\sum_{n\in\mathbb Z}Q^{4n^2}} .
\]
The Jacobi product gives a nonzero denominator for \(|Q|<1\), and \(\Phi'(0)=1\). Put \(w=\theta_2(\tau)^2/\theta_3(\tau)^2\), \(v=\theta_4(\tau)^2/\theta_3(\tau)^2\). The sums of squares and the identities
\(\theta_2(\tau)^2=2\theta_2(2\tau)\theta_3(2\tau)\),
\(\theta_3(\tau)^2+\theta_4(\tau)^2=2\theta_3(2\tau)^2\)
give \(\Phi=w/(2(1+v))\), the conic coordinate above. The latter identities also follow directly by separating the parities of the two summation indices in a product of theta series. The complete elliptic integral identity gives \(E(\Phi(Q))=\theta_3(0\mid\tau)^2\), holomorphic on the open disc. Use \(\Phi(rQ)\) with \(0<r<1\) for the neighborhood-of-closed-disc requirement. [DLMF (20.9.1)-(20.9.2)](https://dlmf.nist.gov/20.9#i) and [Jacobi product (20.5.3)](https://dlmf.nist.gov/20.5.E3)

If \(|\phi'(0)|>1\) at the one tested place, choose \(r\) close enough to one at the other infinite places. Use the identity at the remaining finite places. This gives \(L_\phi>0\) for these *alternate* templates for the homogeneous powers. By (1) their number would be bounded by the finite \(I_\phi/L_\phi\), which is impossible. This argument proves the single-place assertion for arbitrary nonlinear templates, including nonarchimedean ones.

### Infinite places

Every branch of \(V+qE\) solves \(L(V+qE)=-1/(16v)\), for any constant \(q\). At \(z=\pm i/2\), use \(s=1/w\). Then \(v/w\to\pm i\) and the forcing is \(c s+O(s^3)\) with \(c\ne0\). Direct substitution gives
\[
 L=-\tfrac14(1-\theta_s)^2+\tfrac14 s^2\theta_s^2,\qquad
 \theta_s=s\,d/ds .
\]
This equation has no formal Puiseux solution there, over any algebraically closed characteristic-zero field. Indeed any term below exponent one would give an uncanceled lowest term with nonzero indicial factor. At exponent one the indicial factor vanishes and the shifted part could only receive a term from exponent minus one, which has already been excluded. Hence it cannot produce \(cs\). A meromorphic pullback at a preimage of \(z=\pm i/2\) would give just such a Puiseux solution, since the local map has positive integer multiplicity. This excludes both points from the image of every template on which the Catalan column is meromorphic.

At the distinguished real embedding, lift \(1/2+i\phi\) from \(\mathbb C\setminus\{0,1\}\) to its Legendre universal cover of the upper half-plane, with inverse branch \(iF(1-y)/F(y)\) taking \(y=1/2\) to \(i\). Its derivative there has absolute value \(4/(\pi F(1/2)^2)\) by Abel's Wronskian \(-1/(\pi y(1-y))\), fixed by the Gauss logarithm at zero. Schwarz's lemma bounds the derivative of a map from the unit disc to the upper half-plane taking \(0\) to \(i\) by 2. Hence \(|\phi'(0)|\le C_*\). The coefficients \(c_n=\binom{2n}n^2/16^n\) decrease, so bounding the tail after \(n=1\) by \(c_2=9/64\) gives \(F(1/2)\le153/128\). With \(\pi<22/7\), this gives \(C_*<9/4\). [CDT, *The unbounded denominators conjecture*, Example 5.1.12](https://math.uchicago.edu/~fcale/papers/UDC.pdf#page=44)

At an embedding \(\sigma\) with \(\sigma g\ne g\), the continued conjugate column is \(H_\sigma=H+\delta E\) with the nonzero algebraic \(\delta=\sigma g-g\). Along every loop in the punctured conic, the translation of \(H\) has homogeneous coefficients in \(\kappa\mathbb Q(i)\), while the change of \(E\) has coefficients in \(\mathbb Q(i)\), in the basis \(E,C\). To see the translation assertion, use the signed \(v\)-line punctured at \(0,+1,-1,\infty\). Its group is generated by three finite cusp loops. The first two loops fix \(H\) by the two regular expressions in (2). On the negative branch at \(-1\), equation (2) reads \(2\kappa F(v^2)-H_+(v^2)\) with \(H_+\) regular. A loop there therefore contributes \(2\kappa\) times the homogeneous increment of \(F(v^2)\). The homogeneous matrices have Gaussian-rational entries by the standard Gauss logarithm (the two oriented Legendre cusp generators have off-diagonal entries \(2\) and \(-2\) in the basis \(E,iC\)). The assertion follows for every word, including the loops lifted to the conic. [DLMF zero-balanced connection (15.8.10)](https://dlmf.nist.gov/15.8.E10)

Every loop in a template disc minus the preimages of the finitely many cusps must fix \(H_\sigma\). Since \(\kappa\) is transcendental and \(\delta\ne0\) is algebraic, independence over \(\mathbb Q(i)\) forces the \(H\) and the \(E\) increments separately to vanish. Thus \(E\circ\phi\) is single-valued there. At each omitted preimage a single-valued homogeneous Legendre solution has a meromorphic regular-singular expansion; the conic doubles the local exponents at infinity and the two finite \(t\)-cusps have integral exponents already. This proves \(E\circ\phi\) meromorphic on the disc. Its local derivative bound is therefore one. Since \(K=\mathbb Q(g)\) and \(g\) is real, just one embedding sends it to the distinguished value, with local degree one.

### Finite places

The Puiseux obstruction above is valid in \(\mathbb C_p\) as well. The ODE for the pullback holds as a meromorphic identity on the disc by analytic continuation of its identity near the origin. Ramification does not remove the obstruction. A nonconstant analytic map on an open nonarchimedean disc fixing zero has as image a disc centered at zero. On each smaller rational closed disc of radius \(r\) the image radius is \(\max_n |a_n|r^n\) for its power series \(\sum a_n x^n\). This follows from Weierstrass preparation, and is at least \(|a_1|r\). Since the map omits both specified points, its image lies in \(|z|_p<|\tfrac i2|_p\). In particular its derivative is at most one at every odd place and at most two at each dyadic place. [Benedetto and Ih, *Discreteness of postcritically finite maps in \(p\)-adic moduli space*, §2.1 after (2.1)](https://rlbenedetto.people.amherst.edu/papers/pcfdisc.pdf#page=4)

At \(\lambda\mid2\) the dyadic starting identity at every embedding is
\[
 H_\lambda=(g_\lambda-\eta/2)E-\tfrac14v\sum_{n\ge0} e_n v^{2n}.
\]
Indeed \(B+\eta A/2=D\) at \(x=0\) in the predecessor's dyadic normalization. Substitute \(x=-w^2/16,\ 1+16x=v^2\) and divide by \(v\). The last sum is analytic on \(|z|_2<2\), since \(1+4z^2\) is a unit there, \(|v|_2=1\) and \(v_2(e_n)=4n-2s_2(n)\), where \(s_2\) is binary digit sum. It is analytic throughout the image of every admissible template for \(H_\lambda\). When \(g_\lambda\ne\eta/2\), this proves \(E\circ\phi_\lambda\) meromorphic, and the local derivative is at most one by the first part of the proof. This conclusion uses the theta parametrization and (1), so it covers nonlinear finite-place templates as well as scalings. [#41, dyadic identity, proof §2](https://github.com/alephnan/CatalanTranscendence/blob/85794d006a82a46026dadb5f4fad91928f67ef37/approaches/periods/work/PER-proposal-alephnan-20261124-dyadic-ramanujan/proof.md)

If a dyadic embedding sends \(g\) to \(\eta/2\in\mathbb Q_2\), then it maps \(K=\mathbb Q(g)\) into \(\mathbb Q_2\). Its completion is \(\mathbb Q_2\), so its local degree is exactly one. There is at most one such embedding since \(g\) generates \(K\). At that place \(\phi(x)=x/2\) actually gives local derivative two, by the convergent displayed expression. A matching place exists precisely when the minimal polynomial of \(g\) vanishes at \(\eta/2\) in \(\mathbb Q_2\). Applying the degree weights \(1/d\) to this potential gain and the one distinguished real embedding establishes (3).
