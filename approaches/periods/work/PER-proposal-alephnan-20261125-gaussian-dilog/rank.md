# Boundary rank required by any Gaussian small-argument formula

Let \(K=\mathbb Q(i)\). For finitely many distinct \(z_j\in K^\times\) with \(0<|z_j|\le1/R\), \(R\ge2\), consider the columns \(C_j=\delta S(z_j)\) of [the boundary calculation](symbols.md). Give \(z=a/b\), written in coprime Gaussian integers, the absolute multiplicative Weil height \(H(z)=\max(|a|,|b|)\). It agrees with the absolute height over every finite extension. Its logarithm is \(h(z)\). Put \(H=\max_j H(z_j)\) and \(t=\operatorname{rank}_{\mathbb Q}(C_j)_j\). Real arguments give zero antisymmetric symbols and may be discarded.

## A rank bound independent of the coefficients

Suppose there exist **arbitrary rational** \(d_j\) such that \(\sum_jd_j C_j=0\) and \(\sum_jd_jD(z_j)\ne0\). One then has
\[
 R\le \frac{16}{\delta_K}(t+1)(1+\log R)
       \left[32\left(\frac{\log(2H)}{\log 2}\right)^2\right]^t.
 \tag{1}
\]
Here \(\delta_K>0\) is the least positive value in the image of the **integral** Gaussian Bloch regulator with the ordinary \(D\) convention. Its exact value is unnecessary. In particular, along every such family with \(R\to\infty\) and \(H\le R^C\) for a fixed \(C\),
\[
 t\ge (1/2-o(1))\,\frac{\log R}{\log\log R}.
 \tag{2}
\]
Both inequalities apply if the combination represents a nonzero rational multiple of \(S(i)\). Neither posits a bound on the representing coefficients or on the number of redundant terms.

**Integral regulator.** Use the integral group defined in (14)–(16) of Boyd–Rodriguez-Villegas. The theorem after (16) gives a finitely generated group of rank \(r_2=1\) for \(K\). The regulator is nonzero because a multiple of \([i]\) has zero integral boundary and \(D(i)=G>0\). Hence its image is cyclic and discrete. Gaussian unique factorization identifies \(K^\times\) with the direct sum of the four roots of unity and a free abelian group on Gaussian prime ideals. In the exterior square, a torsion class maps to zero in the exterior square of that free summand. It is killed by four, as follows by expanding the direct sum. In the skew-tensor convention the possible diagonals of free generators have order two and are also killed by four. Consequently a symbol with integral coefficients and rationally vanishing boundary becomes integrally closed after multiplication by four. These facts give the fixed regulator step used in (1). Finite generation of the integral group matters here because a rational vector space of dimension one can have dense image. [Boyd–Rodriguez-Villegas, *Mahler’s Measure and the Dilogarithm (I)*, §3, (14)–(17) and the unnumbered theorem, p. 472](https://frvillegas.github.io/pdf/frv-mahlers-measure-and-the-dilogarithm-i.pdf)

**Proof of (1).** A nonzero Gaussian integer \(a\) has at most \(2\log|a|/\log2\) prime-ideal factors counted with multiplicity. If \(H(z)\le H\), the valuation vectors of \(z\) and \(1-z=(b-a)/b\) consequently have \(\ell^1\) norms at most \(4\log(2H)/\log2\). In the basis of pairs of distinct primes each exterior product has \(\ell^1\) norm at most the product of the two norms. Subtracting the conjugate bounds the Euclidean norm of every integral column \(C_j\) by
\[
 L_H=32\bigl(\log(2H)/\log2\bigr)^2 .
\]

Select \(t\) independent columns and \(t\) rows with an invertible minor on them. For each other column take the signed maximal minors of the resulting \(t\)-by-\((t+1)\) matrix. Extended by zero, these vectors give relations on the full matrix, since the selected rows already detect every vector in its column space. They span its rational kernel, as the coefficient on the extra column is the fixed nonzero minor. The empty minor is 1 when \(t=0\). At least one of these relations \(c\) satisfies \(\sum c_jD(z_j)\ne0\). Hadamard's inequality gives \(|c_j|\le L_H^t\) with at most \(t+1\) nonzero entries.

The integral Bloch element \(4\sum_j c_jS(z_j)\) has nonzero regulator \(8\sum_j c_jD(z_j)\), whose absolute value is at least \(\delta_K\). The power-series bound in [Theorem 1](descent.md) makes its absolute value at most \(16(t+1)L_H^t(1+\log R)/R\). This proves (1). For (2), use \(\log L_H\le2\log\log R+O_C(1)\) and take logarithms. If \(t>\log R\) the conclusion already holds. Otherwise the two remaining logarithmic terms are \(O(\log\log R)\). ∎

## Kawashima's simultaneous criterion cannot hold at arbitrarily small Gaussian arguments of this kind

Fix a number field \(E\) containing the displayed Gaussian arguments and a complex place \(v\) inducing the chosen embedding or its conjugate. The field and place may vary with the alphabet. Consider any distinct nonzero points \(\xi_1,\ldots,\xi_m\in E\) including those arguments, any common scaling \(\beta\in E^\times\), and set \(\alpha_i=\beta\xi_i\). Additional points can include the conjugates and the real logarithmic arguments. For any positive integer weight \(q\ge2\), suppose the local size condition of Kawashima, Theorem 2.2, holds. Under the closed nonzero-regulator hypothesis of (1), his sufficient condition \(V_v(\boldsymbol\alpha,\beta)>0\) fails for all sufficiently large \(R\), uniformly in **all** these choices. Here \(R^{-1}=\max_j|z_j|\) for the Gaussian support. The same conclusion holds for any sequence with this maximum tending to zero. [Kawashima, *Linear independence of periods related to polylogarithms*, arXiv:2605.17756v1, §2, (1), Theorem 2.2 and Corollary 2.3](https://arxiv.org/html/2605.17756v1#S2)

**Proof.** Put \(B=\log R\), \(\kappa=[E_v:\mathbb R]/[E:\mathbb Q]\le1\), \(M=(m+1)^q-1\), and use the source's affine local and global heights. The stipulated inequality \(|\beta|_v>H_v(\boldsymbol\alpha)\ge1\) gives \(h_v(\beta)=\log|\beta|_v\). One included Gaussian argument has normalized absolute value \(R^{-\kappa}\), so
\[
 h_v(\beta)-h_v(\boldsymbol\alpha)\le\kappa B .
\]
With \(E_0=h(\beta)-h_v(\beta)+h(\boldsymbol\alpha)+m^{-1}\sum_i h(\alpha_i)\), every term of \(E_0\) is nonnegative. The source's formula (1) is
\[
 V_v=h_v(\beta)-h_v(\boldsymbol\alpha)-M E_0-
 \left[M(\log2+q)+\tfrac12q(q+1)\log(m+1)+q\right].
\]
Positivity would force \(M(q+\log2)<\kappa B\) and \(E_0<\kappa B/M\). For each included Gaussian argument \(z_j=\alpha_i/\beta\), the absolute height inequalities give
\[
 h(z_j)\le h(\alpha_i)+h(\beta)
 \le \kappa B+h(\beta)-h_v(\beta)+h_v(\boldsymbol\alpha)+h(\alpha_i)
 \le \kappa B+2E_0.
\]
Thus \(H\le R^{1+2/M}\le R^3\) automatically. The rank bound (2) forces \(m\ge t\ge(1/2-o(1))B/\log B\). On the other hand \(M\ge m^2\) bounds \(m\) by \(O(\sqrt B)\), a contradiction as \(B\to\infty\). The constants do not depend on the extension because \(\kappa\le1\) and the heights of the Gaussian points are absolute. ∎

**Every radius of the constructed ladder.** Its weights give an actual rational boundary relation. Indeed \(\delta[z/(1+z)]=-\ell(z)\wedge\ell(1+z)\) and \(\delta[z^2]/2=\ell(z)\wedge(\ell(1-z)+\ell(1+z))\). Their sum equals \(\delta[z]\). Conjugating and subtracting preserves the identity. The normalized square child also preserves the antisymmetric boundary because \(\delta[z/(z-1)]=-\delta[z]\) and \(S(\bar z)=-S(z)\). The initial \(z=(1+i)/2\) has \(1-z=-iz\) and zero rational boundary. Thus (2) applies to these terminal columns, since their weighted regulator is \(2G\). As a finite check, their exact ranks at \(R=2,4,8,16,32\) are respectively \(1,5,15,64,196\), and their weighted boundary vectors are zero in all five cases.

On the branch which always takes \(w\mapsto w+1\), \(w=k-i\) is internal for \(1\le k\le R-1\) and \(R-i\) is terminal. For
\(\max(2,\lceil\sqrt{R-1}\rceil)\le k\le R-1\) the other child \(w^2=(k^2-1)-2ki\) is already terminal. These children are distinct from each other and from \(R-i\). For \(R\ge3\) this gives at least \(1+\lfloor R/2\rfloor\) distinct nonreal Gaussian arguments. At \(R=2\) the two children of \(1-i\) are distinct. Their maximum modulus is at least \(1/\sqrt{R^2+1}\). In the inequalities above one may therefore take \(B\le\log\sqrt{R^2+1}<\log(R+1)\), whereas \(M(q+\log2)>R\). Thus the displayed simultaneous criterion fails at **every** integer radius of Theorem 1, even before adding the logarithm arguments. This conclusion concerns the specific explicit sufficient inequality in that theorem and the indicated Gaussian symbols. The scalar specialization question for \(H_R\) is still open.

## Total coefficient weight in the positive ladder

For the particular ladder of [Theorem 1](descent.md), put \(T(R)=\sum_{w\in W_R}c_w\) and \(B=\log R\). Then
\[
 \frac{(\log64)^6}{262144}\frac{R^2}{B^6}
 \ \le\ T(R)\ \le\ \frac{R^2+2R}{B}.
 \tag{3}
\]
The upper bound holds for every integer \(R\ge2\), the lower bound for \(R\ge256\). In particular \(\log T(R)/\log R\to2\). The common dyadic denominator in Theorem 1 grows at most logarithmically even as the sum of the positive coefficients grows to this power.

**Proof.** Count paths before coincident denominations are merged. Each addition preserves the path's weight, and each square halves it. For a path with \(k\) squares let \(r_i\) be the number of consecutive additions immediately before its \(i\)-th square, and let \(u_i\) be the modulus at that point. Since real parts are at least one, \(u_i\ge1+r_i\). A normalized square of a denominator of modulus \(u\) has modulus between \(u^2\) and \(u^2+1\). Both moves strictly increase modulus.

If the terminal move is a square, then \(k\ge1\) and \(u_i^{2^{k-i}}\le u_k<R\). There are at most \(x_i=R^{2^{i-k}}\) choices for each \(r_i\), so at most \(\prod_i x_i=R^{2-2^{1-k}}\) paths. If the terminal move is an addition, all \(k\) squares have children of modulus less than \(R\). Then \(u_i^{2^{k+1-i}}<R\), and the final run of additions is determined by the previous choices. There are at most \(R^{1-2^{-k}}\) paths of this type, including the unique path for \(k=0\). Each path contributes \(s_k=2^{-k}\). For \(a>0\), monotonicity gives \(s_k e^{-a s_k}\le2\int_{s_k/2}^{s_k} e^{-ax}\,dx\). Applying this estimate to the two types gives the upper bound in (3), since
\[
 T(R)\le R^2\sum_{k\ge1}s_k e^{-2Bs_k}+R\sum_{k\ge0}s_k e^{-Bs_k}.
\]

For the lower bound take the largest \(k\ge1\) such that \(x_1=R^{2^{1-k}}\ge64\). Thus \(x_1<4096\), \(x_k=R\) and \(x_{i+1}=x_i^2\). Choose each integer \(r_i\in[x_i/16,x_i/8]\), giving at least \(x_i/32\) choices. Starting at modulus \(\sqrt2\), the triangle inequality gives \(u_1\le\sqrt2+x_1/8\le x_1/2\). Inductively \(u_i\le u_{i-1}^2+1+x_i/8\le3x_i/8+1\le x_i/2\). Hence all runs before a square stay below \(R\), and every square before the last has a child of modulus at most \(x_{i+1}/4+1<R\). The last square has modulus at least \(u_k^2\ge(1+R/16)^2\ge R\) for \(R\ge256\), so every selected path is indeed terminal. Their weights remain additive upon merging, and give
\[
 T(R)\ge 2^{-k}\prod_{i=1}^k(x_i/32)=\frac{R^2}{x_1\,64^k}.
\]
Now \(2^{k-1}\le B/\log64\), so \(64^k\le(2B/\log64)^6\). Together with \(x_1<4096\), this proves (3). ∎

## A fixed number field and a prescribed Bloch class

Fix a number field \(F\), a complex embedding \(\sigma\), and a rational Bloch class \(\gamma\in\mathcal B(F)\otimes\mathbb Q\) with \(D(\sigma\gamma)\ne0\). Let \(r=r_2(F)\) count conjugate pairs of complex embeddings. Take columns given by ordinary symbols \(X_j=[z_j]\), \(z_j\in F\setminus\{0,1\}\), or differences \(X_j=[z_j]-[z'_j]\). Require every argument in a column to have absolute Weil height at most \(H\) and modulus at most \(1/R\) at \(\sigma\), where \(R\ge2\). This includes antisymmetric symbols when the appropriate conjugates lie in \(F\). Let \(t\) be the rational rank of their boundaries in \(\bigwedge^2(F^\times\otimes\mathbb Q)\). Suppose some rational combination of the columns is closed and represents a nonzero rational multiple of \(\gamma\) **in the Bloch group**. There are constants \(A_F\ge1\) and \(C_{F,\gamma,\sigma}>0\) such that
\[
 R\le C_{F,\gamma,\sigma}(1+\log R)
   \left[(t+1)\{A_F(1+\log H)^2\}^t\right]^r.
 \tag{4}
\]
In particular, if \(H\le R^C\) and \(R\to\infty\), then
\[
 t\ge \bigl(1/(2r)-o(1)\bigr)\,\frac{\log R}{\log\log R}.
 \tag{5}
\]
For the application to \(G\) one can take any fixed \(F\supseteq\mathbb Q(i)\) and the class of \([i]\) in rational coefficients. Its chosen regulator has absolute value \(G\). The argument uses no size restrictions on the other complex images of the arguments.

**Integral multiplicative coordinates of controlled size.** Let \(d=[F:\mathbb Q]\) and \(b\) be the ideal class number. For each nonzero prime ideal \(\mathfrak p\) choose a generator \(\pi_{\mathfrak p}\) of \(\mathfrak p^b\). Multiplication by a unit permits the choice
\[
 \log|\tau\pi_{\mathfrak p}|=(b/d)\log N\mathfrak p+O_F(1)
 \quad\text{for every archimedean embedding }\tau.
\]
Indeed, the vector after subtracting that common term has weighted sum zero by the norm formula. Dirichlet's unit theorem lets one translate it into the fixed bounded fundamental parallelepiped of the logarithmic unit lattice. Fix fundamental units. Map \(x\in F^\times\) to the vector formed by all \(v_{\mathfrak p}(x)\) and the fundamental-unit exponents of
\[
 x^b\prod_{\mathfrak p}\pi_{\mathfrak p}^{-v_{\mathfrak p}(x)}.
\]
This is a homomorphism to a free abelian group with kernel \(\mu(F)\). Its integral coordinate vector has \(\ell^1\) norm \(O_F(1+h(x))\). In fact \(\sum_{\mathfrak p}|v_{\mathfrak p}(x)|\log N\mathfrak p\le2d h(x)\) by the height formulas for \(x\) and \(x^{-1}\). Also \(|\log|\tau x||\le d h(x)\). The balanced-generator estimate now bounds the logarithms of the displayed unit, and the inverse of the fixed logarithmic unit basis bounds its exponents. As \(h(1-z)\le h(z)+\log2\), the integral exterior-product columns in these coordinates have Euclidean norm at most \(L=A_F(1+\log H)^2\), including the difference of two columns. The induced map of rational exterior squares is injective, so it preserves the rational boundary rank and relations.

**Recovering the prescribed regulator coordinate.** The cofactor construction in (1) gives a rational basis of integral boundary relations with at most \(t+1\) coefficients of magnitude \(\le L^t\) each. Set \(U=(t+1)L^t\). Multiply each relation by \(|\mu(F)|\) to obtain an integral Bloch class \(Y\). To see why this suffices, \(F^\times/\mu(F)\) embeds in the free abelian group of the preceding paragraph and is itself free. Lifting a basis splits \(F^\times\) into its torsion and free parts. Thus \(|\mu(F)|\) kills the kernel of passage from the integral to the rational exterior square, including the order-two diagonals if skew tensors are used.

Fix an integral basis of \(\mathcal B(F)/\mathrm{torsion}\). The regulator matrix obtained by evaluating that basis at all \(r\) complex places is invertible, by the theorem following (16) in Boyd–Rodriguez-Villegas. The Bloch–Wigner function extends continuously to the Riemann sphere, so it is uniformly bounded there. Thus all \(r\) regulator coordinates of every \(Y\) are \(O_F(U)\), and applying the inverse matrix gives the same bound for its **integer** basis coordinates. At the chosen embedding the stronger bound \(|D(\sigma Y)|\ll_F U(1+\log R)/R\) follows from the small-argument estimate. [Boyd–Rodriguez-Villegas, §3, integral definition (14)–(16) and both parts of the theorem (17), p. 472](https://frvillegas.github.io/pdf/frv-mahlers-measure-and-the-dilogarithm-i.pdf) · [Borel, *Cohomologie de SLn et valeurs de fonctions zêta aux points entiers*, §§6.2–6.4, on higher regulators](https://www.numdam.org/item/ASNSP_1977_4_4_4_613_0/) · [Calegari–Garoufalidis–Zagier, *Bloch groups, algebraic K-theory, units, and Nahm’s conjecture*, Definition 1.1 and §2.1, Lemma 2.2, on integral conventions](https://arxiv.org/pdf/1712.04887v3)

Choose the primitive integral vector \(g\) on the fixed rational line of \(\gamma\). By hypothesis the span of the classes \(Y\) contains \(g\). Choose \(s\le r\) independent \(Y_j\) spanning this space and \(s\) rows yielding a square matrix of nonzero integer determinant \(\Delta\). Cramer's rule expresses \(\Delta g=\sum_{j=1}^s a_jY_j\) throughout the lattice, since these rows detect the span. Each determinant \(a_j\) contains the fixed column from \(g\) and \(s-1\) columns bounded by \(O_F(U)\). Hence \(|a_j|\ll_{F,\gamma} U^{s-1}\). The chosen regulator of \(\Delta g\) has absolute value at least \(|D(\sigma g)|>0\), whereas the sum has absolute value \(O_{F,\gamma}(U^s(1+\log R)/R)\). This proves (4), and taking logarithms as in (2) gives (5). The use of the entire regulator lattice is what permits the estimate at a single complex place. ∎

**Consequence for Kawashima.** Set \(1/R\) equal to the largest modulus among the arguments of the columns. If the simultaneous alphabet includes these arguments, the preceding positivity calculation still gives \(H\le R^3\) and \(m=O(\sqrt{\log R})\). Even with two entries per column their ordinary boundary vectors span a space of rank at most \(m\), so \(t\le m\). This contradicts (5) for every sufficiently large \(R\). If the only unlisted entries are complex conjugates in antisymmetric columns, their heights and moduli agree with those of the listed partners. There are at most \(2m\) ordinary boundary vectors after adjoining all conjugates, which yields the same contradiction. The field of the formal identity and the class \(\gamma\) are fixed. The scaling, extra alphabet points and the auxiliary field used to evaluate Kawashima's inequality may all vary. Equality of one numerical regulator value alone does not assert equality of Bloch classes in higher rank.

## A uniform height bound for individually closed arguments

Let \(z\in\overline{\mathbb Q}\setminus\{0,1\}\). If \(\delta[z]=0\) rationally, or if \(z\) is nonreal and \(\delta([z]-[\bar z])=0\) rationally, then \(h(z)\le\log2\). Here conjugation is the ordinary one on the displayed algebraic numbers. The bound is independent of their field and degree.

For the first assertion, multiplicative dependence modulo roots of unity gives \(z^p(1-z)^q\in\mu_\infty\), with \((p,q)\ne(0,0)\). Attach the exponents \((p,q,-p-q)\) to the signed homogeneous coordinates \((z,1-z,-1)\), whose sum is zero. After changing all exponents' signs if needed, choose the unique negative exponent's coordinate as denominator. Dividing the other two coordinates by its negative produces \(w,1-w\) and \(w^a(1-w)^b\in\mu_\infty\), where \(a,b\ge0\) and \(a+b>0\). At finite places \(|w|>1\) forces \(|1-w|>1\), contradicting the relation, so both numbers are integral. At an archimedean place \(|w|>2\) forces \(|1-w|>1\), again impossible. The same bound holds for \(1-w\). The projective triple \([w:1-w:1]\) consequently has absolute logarithmic height at most \(\log2\). The original \(z\) is a signed ratio of two of these coordinates, giving the asserted height bound.

For the second assertion with \(\delta[z]\ne0\), conjugation preserves the plane spanned by the independent vectors \(\ell(z),\ell(1-z)\) and acts with determinant one because it fixes their exterior product. An involution of a rational plane with determinant one is \(+I\) or \(-I\). For \(-I\), the positive real numbers \(z\bar z,(1-z)(1-\bar z)\) are roots of unity, hence both equal one. The two resulting points \((1\pm i\sqrt3)/2\) have height zero. For \(+I\), write \(u=z/\bar z\), \(v=(1-z)/(1-\bar z)\), both roots of unity. Nonreality forces \(u\ne v\), since \(u=v\) would give \(1=u=v\). Thus \(z=u(1-v)/(u-v)\). Both projective coordinates \(u(1-v),u-v\) are integral and bounded in modulus by two at all embeddings. This proves the bound.

In particular, Kawashima's positivity fails at **every** radius and in **any** auxiliary number field when the simultaneous alphabet includes even one argument of either type. Indeed for that \(z=\alpha_i/\beta\), the local size condition gives \(h_v(\beta)-h_v(\boldsymbol\alpha)\le-\log|z|_v\le h(1/z)=h(z)\le\log2\). Positivity requires this difference to exceed \(M(q+\log2)\). This also covers cyclotomic arguments made small by any of the six classical symmetries.

## Every complete alphabet satisfying Kawashima's inequality has independent boundaries

Let \(E,v,\alpha_1,\ldots,\alpha_m,\beta,q\) satisfy the local size and distinctness hypotheses of Kawashima's Theorem 2.2, with \(q\ge2\). The place may now be archimedean or nonarchimedean. Put \(x_j=\alpha_j/\beta\) and \(y_j=1-x_j\). If \(V_v(\boldsymbol\alpha,\beta)>0\), then the \(m\) ordinary boundaries
\[
 \ell(x_j)\wedge\ell(y_j)\quad(1\le j\le m)
 \quad\text{in }\bigwedge^2(E^\times\otimes\mathbb Q)
 \tag{6}
\]
are linearly independent over \(\mathbb Q\). Consequently **no nonzero rationally closed combination of a complete alphabet can meet that positivity inequality**, whatever the arguments, coefficient field, scaling or radius. Here completeness means that every ordinary argument used in the combination occurs in the alphabet. For an antisymmetric representation this includes the conjugate arguments with nonzero final coefficients. Adding further distinct points preserves the obstruction. [Kawashima, arXiv:2605.17756v1, §2, local absolute values, (1) and Theorem 2.2](https://arxiv.org/html/2605.17756v1#S2)

**Proof.** At every place \(w\), write \(l_w(s)=\log|s|_w\) in the source's product-formula normalization. Let \(\eta_w=0\) at finite places and \(\eta_w=([E_w:\mathbb R]/[E:\mathbb Q])\log2\) at infinite places. The triangle inequality has additive logarithmic cost \(\eta_w\), and \(\sum_w\eta_w=\log2\). Write \(s^+=\max(s,0)\), \(s^-=\max(-s,0)\),
\[
 g=h_v(\beta)-h_v(\boldsymbol\alpha),\quad b=h(\beta)-h_v(\beta),\quad A=h(\boldsymbol\alpha),\quad a=m^{-1}\sum_i h(\alpha_i).
\]
With \(M=(m+1)^q-1\), positivity gives \(g>M(b+A+a)+M(q+\log2)>8\). For every \(j\), \(-l_v(x_j)\ge g\), while \(|l_v(y_j)|<\varepsilon=1/100\). At a finite place this last logarithm is zero. At an infinite place the ordinary modulus of \(x_j\) is at most \(e^{-g}\), so the assertion follows from \(-\log(1-e^{-8})<\varepsilon\). Also
\[
 g\le h(x_j)\le g+b+2A\le g+2(b+A+a),\qquad h(y_j)\ge g-\log2.
 \tag{7}
\]

At each place where at least one \(l_w(y_i)<0\), assign the place to an index attaining the minimum, breaking ties by index. Denote the resulting disjoint sets by \(S_i\). They are finite because each nonzero algebraic number is a unit at almost all finite places. Set \(\phi_i=\sum_{w\in S_i}l_w\), an additive functional on the multiplicative group. Fix a column \(j\). Its total negative charge assigned to another index and its total positive charge on assigned places are
\[
 N_j=\sum_{i\ne j}\sum_{w\in S_i}l_w(y_j)^-,\qquad
 P_j=\sum_i\sum_{w\in S_i}l_w(y_j)^+ .
\]
They satisfy
\[
 N_j\le b+(m-1)A+m\log2+\varepsilon,
 \qquad P_j\le A+ma+2\log2 . \tag{8}
\]
Indeed, for \(w\in S_i\) with \(i\ne j\) and \(l_w(y_j)<0\),
\(l_w(y_i-y_j)\le l_w(y_j)+\eta_w\). Since \(y_i-y_j=(\alpha_j-\alpha_i)/\beta\), this bounds \(l_w(y_j)^-\) by \(l_w(\beta)^++l_w(\alpha_i-\alpha_j)^-+\eta_w\). The distinguished place contributes at most \(\varepsilon\) on its own. Elsewhere the first term sums to at most \(b\). Each difference has height at most \(A+\log2\) by the local triangle inequality, and the final \(\eta_w\) sum is at most \(\log2\). This proves the estimate on \(N_j\). For the second estimate, \(w\in S_i\) gives \(|y_i|_w<1\), so \(l_w(\alpha_i)=l_w(\beta)+l_w(1-y_i)\le l_w(\beta)+\eta_w\). Therefore
\(l_w(y_j)^+\le \eta_w+l_w(\alpha_j)^++l_w(\beta)^-\le2\eta_w+l_w(\alpha_j)^++l_w(\alpha_i)^-\).
Summing and using \(h(\alpha_j)\le A\) gives (8).

The matrix \((\phi_i(y_j))_{ij}\) has negative diagonal in every column with negative charge assigned to that index. Its diagonal absolute value minus the sum of off-diagonal absolute values is at least \(h(y_j)-2N_j-P_j\), because all negative charge of \(y_j\) occurs on assigned places and its total equals \(h(y_j)\). Evaluate the exterior columns instead with the functionals \(l_v\wedge\phi_i\), and divide the \(j\)-th real column by \(l_v(x_j)\ne0\). This replaces \(\phi_i(y_j)\) by \(\phi_i(y_j)-\lambda_j\phi_i(x_j)\), where \(\lambda_j=l_v(y_j)/l_v(x_j)\). The possible loss in diagonal dominance is at most
\[
 |\lambda_j|\sum_i |\phi_i(x_j)|\le (\varepsilon/g)\,2h(x_j)
 \le 2\varepsilon(1+2/M)<4\varepsilon
\]
by (7) and disjointness. The resulting column margin is therefore at least
\[
 g-2b-(2m-1)A-ma-(2m+3)\log2-6\varepsilon>0.
\]
In fact \(M\ge\max(2,2m-1,m)\), and \(M(q+\log2)>(2m+3)\log2+1\) for \(m\ge1,q\ge2\). Strict column diagonal dominance makes this square real matrix invertible. Its columns were obtained from (6) by evaluations and nonzero rescalings, proving (6). ∎
