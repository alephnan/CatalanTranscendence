# Monodromy and the coefficient field of a germ

Put \(G=L(2,\chi_{-4})\), \(g=G/2\), \(\kappa=\pi^2/16\), and
\(x=(w^2-1)/16\). We start at \(w=1\) and continue towards \(w=0\) along \(0<w<1\). Write \(F(t)={}_2F_1(1/2,1/2;1;t)\) and use the positive real branches to define
\[
 A=wF(1-w^2),\qquad C=wF(w^2),\qquad
 D=-\frac{w^2}{4}\sum_{j\ge0}
 \left(\frac{4^j}{(2j+1){2j\choose j}}\right)^2w^{2j}.
\]
Let \(B\) be the holomorphic solution of the published inhomogeneous equation at \(x=0\) with \(B(0)=0,\ B_x(0)=1\). In these definitions \(A,B\) have rational Taylor series at \(w=1\). Unless a subscript specifies \(x\), primes below are derivatives in \(w\).

The normalized real connection is
\[
 H=B+gA=D+\kappa C .                                                   \tag{1}
\]
Here (1) uses the sign established in #36, real analysis §§1–3, and #81, real analysis (3)–(4). It can also be obtained by integrating the coefficients of \(D\) twice with
\(4^j/((2j+1){2j\choose j})=\int_0^1(1-y^2)^j\,dy\). The result is
\[
 D+\kappa C
 =\frac w4\int_0^{\pi/2}
       \frac{\arccos(w\sin\theta)}{\sqrt{1-w^2\sin^2\theta}}\,d\theta .
\]
Its limit at \(w=1\) is \(\frac14\int_0^{\pi/2}u/\sin u\,du=G/2\), by integration by parts and the alternating odd-square series. Subtracting \(B\) leaves a homogeneous solution bounded at \(w=1\), hence a multiple of \(A\) with this constant. In particular \(H\) is analytic at \(w=1,0\), and \(H(-w)=H(w)-2\kappa C(w)\) near zero. [Source ODE (5.9) and its normalizations](https://arxiv.org/html/2510.04156v1#S5.SS2) · [#36 at submitted head](https://github.com/alephnan/CatalanTranscendence/blob/7cc46a2c7ca9ea9a6f208fc3fb89062b4ced3940/approaches/determinants/work/DET-proposal-alephnan-20261124-number-field-holonomy/real.md) · [#81 at submitted head](https://github.com/alephnan/CatalanTranscendence/blob/a0d623c385d03a67dd8437dc2cb3c71e9cea2808/approaches/periods/work/PER-proposal-alephnan-20261125-calegari-real/real.md)

## The monodromy of the three cusps

Let \(E=\mathbb C(w)\), and let \(\mathcal P=E(A,C,H,A',C',H')\) be the field of multivalued solution germs, regarded at an ordinary base point \(0<w_*<1\). The ODE
\[
 Ly=w^2(w^2-1)y''+w(w^2+1)y'-y,\qquad LA=LC=0,\quad LH=w^2/4
\]
expresses every higher derivative in this field. We use analytic monodromy. Its Zariski closure means the matrices satisfying the polynomial identities of all its elements.

**Lemma 1.** The loops about 0 and 1 have Zariski closure \(\mathrm{SL}_2(\mathbb C)\) on the column pair \(A,C\), fixing \(H\). The loops about \(0,1,-1\) have closure \(\mathrm{SL}_2(\mathbb C)\ltimes\mathbb C^2\), where the additive part sends \(H\) to \(H+uA+vC\). Both conclusions hold if each of the indicated loops is replaced by a positive power.

At zero the coefficient of \(\log w\) in \(A\) is \(-2C/\pi\). At one the coefficient of \(\log(1-w^2)\) in \(C\) is \(-A/\pi\). These identities for the complete coefficient functions follow from the zero-balanced hypergeometric expansion. Positively oriented loops thus act as
\[
 A\mapsto A-4iC \quad (w=0),\qquad C\mapsto C-2iA \quad (w=1),
\]
fixing the other homogeneous column in each case. Both fix \(H\) by (1). Every nonzero power of a nonidentity elementary unipotent matrix has integer iterates Zariski dense in its one-parameter subgroup, since a one-variable polynomial vanishing at infinitely many points is zero. The two opposite elementary subgroups generate \(\mathrm{SL}_2\) by row reduction. [DLMF (15.8.10) with \(m=0\)](https://dlmf.nist.gov/15.8.E10)

To reach \(-1\), follow an upper semicircle about zero and then the negative real interval. The continuation of \(C=wF(w^2)\) is odd. Near \(-1\), \(H(w)-2\kappa C(w)=H(-w)\) is analytic, whereas \(C\) again has a nonzero logarithm. Consequently the loop about \(-1\) changes \(H\) by a nonzero homogeneous solution. The homogeneous monodromy of every loop has determinant one by the single-valued Wronskian
\[
 AC'-A'C=\frac{2w}{\pi(1-w^2)} .                                      \tag{2}
\]
Indeed the ODE gives its logarithmic derivative and the expansions at zero give its constant. Remove the homogeneous part of the third monodromy by an element of the first two loops' closure. The resulting nonzero translation, its iterates, and its \(\mathrm{SL}_2\)-conjugates give all translations. A positive power of the third loop still changes \(H\), since its increment is a nonzero multiple of the homogeneous solution regular at \(-1\), fixed by that loop. This proves the lemma.

For an explicit orientation check, set \(V=iC,\ Z=H/(-4i\kappa)\). In the basis \((A,V,Z)^t\) the matrices for \(0,1,-1\) are, respectively,
\[
 \begin{pmatrix}1&-4&0\\0&1&0\\0&0&1\end{pmatrix},\qquad
 \begin{pmatrix}1&0&0\\2&1&0\\0&0&1\end{pmatrix},\qquad
 \begin{pmatrix}-3&-8&0\\2&5&0\\1&2&1\end{pmatrix}.                 \tag{3}
\]
On the chosen upper path \(A+2V\) is the branch of \(wF(1-w^2)\) regular at \(-1\), since continuation of \(\log(w^2)\) over the upper half-turn adds \(2\pi i\).

**Lemma 2.** The only algebraic relation among \(A,C,A',C',H,H'\) over \(E\), up to consequences, is (2). The subfield fixed by the two-cusp group from Lemma 1 is precisely \(E(H,H')\). The full three-cusp group fixes precisely \(E\).

For a proof, take the numerical two-by-two matrix \(U\) with columns \((A,A')^t,(C,C')^t\) and \(J=(H,H')^t\) at any ordinary base point. Its determinant is the nonzero value (2). On this fiber the full affine group is transitive on all pairs with this determinant. Its linear part changes \(U\) to any matrix of the same determinant, and translations then change \(J\) arbitrarily. Every algebraic relation over \(E\) must vanish on the dense monodromy orbit on every ordinary fiber where its coefficients are finite. Localizing at the first entry of \(U\) and eliminating the last by (2) leaves five free coordinates on a dense open part of each fiber. Vanishing there for all ordinary base points makes all reduced rational coefficients zero. This proves the relation assertion. In particular \(A,A',B,B'\) are algebraically independent over \(E\), as are \(C,C',H,H'\). The group fixing \(J\) is transitive on the determinant fiber for \(U\), giving exactly the first invariant field. Equivalently the invariants can be evaluated at \(U=\operatorname{diag}(1,\det U)\) after a generic constant group translation to avoid poles. Allowing translations of \(J\) gives the second invariant field.

## Algebraic germs with prescribed Taylor coefficients

**Theorem 3.** Let \(K\subset\mathbb C\) be a subfield. Let \(f\) be a germ algebraic over \(\mathcal P\), with a convergent Laurent–Puiseux expansion in \(K(( (w-1)^{1/N}))\) at the starting cusp for some \(N\ge1\). Continue along the path defining (1), allowing small detours around branch points of \(f\) at ordinary points. Assume that around \(w=0\) this continued branch is fixed by some positive power of a small loop. Then

1. \(f\) is algebraic over \(E(H,H')\).
2. If \(G\notin K\), then \(f\) is algebraic over \(K(w)\).
3. If \(G\in K\), then \(f\) is algebraic over \(K(w,H,H')\), and \(H,H'\) themselves are algebraically independent examples, holomorphic at both cusps.
4. If \(f\) also has finite local monodromy around \(-1\) on the reflected path in Lemma 1, it is algebraic over \(K(w)\) for every \(K\).

The starting coefficient field concerns the chosen local parameter. The finite-cover form below permits rational coefficients in the new parameter even if writing its inverse at \(w=1\) requires constant radicals.

Let \(m_f(T)\) be the monic minimal polynomial of \(f\) over \(\mathcal P\). A power of the starting loop fixes \(f\) by its Puiseux expansion, and a power of the loop at zero fixes it by hypothesis. Analytic continuation preserves \(\mathcal P\) and transports the minimal polynomial to another monic minimal polynomial. For the powers which fix \(f\), uniqueness fixes all coefficients. By Lemmas 1–2, they lie in \(E(H,H')\). Including \(-1\) puts them in \(E\). This argument only needs continuations along the chosen loops and their powers. Additional branching of an algebraic function at ordinary points does not change the solution-field monodromy around those points.

For assertion 2, choose a field automorphism \(\sigma\) of \(\mathbb C\) fixing \(K\) and moving \(g\). Such an automorphism exists in characteristic zero whenever \(g\notin K\). For algebraic \(g\), extend a different conjugate embedding, and for transcendental \(g\) complete it to a transcendence basis and start with \(g\mapsto g+1\). In either case extend to the algebraic closure after a choice of transcendence basis. Apply \(\sigma\) only to the coefficients of the **formal** identity at \(w=1\), with the formal parameter and its chosen root fixed. No topological property of \(\sigma\) is used. Since \(A,B\) have rational Taylor coefficients, \(f\) is algebraic over both
\[
 E(H_g,H_g')\quad\hbox{and}\quad E(H_{\sigma g},H_{\sigma g}'),\qquad
 H_c=B+cA .
\]
The four generators together are algebraically independent by Lemma 2 and the invertible change of variables with determinant \(g-\sigma g\) in each derivative order. If \(f\) were transcendental over \(E\), each pair would contribute at most one further transcendence degree over \(E(f)\). Jointly their transcendence degree over \(E\) would be at most three, contradicting four. Thus \(f\) is algebraic over \(E\).

Descend the polynomial relation from \(\mathbb C\) to \(K\) as follows. Clear rational denominators to get a finite linear dependence of distinct monomials \(w^i f^j\), all of whose Laurent–Puiseux coefficients are in \(K\). The coefficient matrix has finitely many columns, so its rank is witnessed by a finite minor and is unchanged after scalar extension. A nontrivial dependence already exists over \(K\), giving algebraicity over \(K(w)\). This also finishes assertion 4. The same argument with monomials in \(w,H,H',f\) proves assertion 3. Algebraic independence of \(H,H'\) ensures that a nontrivial relation with distinct monomials gives a nonzero polynomial over \(K(w,H,H')\). Holomorphy at both cusps follows from (1).

**Coefficient-field consequence.** Every such \(f\) transcendental over \(\mathbb C(w)\) has \(G\) in the field generated over \(\mathbb Q\) by its starting Puiseux coefficients. In particular, taking \(K=\mathbb Q\) and the released Theorem 1.1 that \(G\) is irrational proves that every rational-coefficient germ in this entire algebraic solution-field construction with the stated two-cusp continuation is an algebraic function of \(w\). On the other hand a transcendental example with algebraic Taylor coefficients exists exactly when \(G\) is algebraic: take \(K=\overline{\mathbb Q}\) for the forward direction, and \(H\) for the reverse. [OpenAI, Theorem 1.1, pinned introduction and definition](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/introduction.tex)

**Sharp fields at the two ends.** If a transcendental \(f\) has convergent Puiseux expansions at *both* cusps, let \(K_1,K_0\) be the fields generated by their coefficients over \(\mathbb Q\) in the local parameters \(w-1,w\). Then
\[
                 G\in K_1,\qquad \pi^2\in K_0 .                         \tag{7}
\]
For the second assertion, apply the same formal-automorphism argument at \(w=0\). Now \(C,D\) have rational Taylor coefficients and \(H=D+\kappa C\). The four quantities \(D,D',C,C'\) are independent by Lemma 2. An automorphism fixing \(K_0\) and moving \(\kappa\) would again give two independent pairs over which \(f\) is algebraic. Thus \(\kappa\in K_0\). The single function \(H\) attains both lower bounds as equalities. Its Taylor coefficients lie respectively in \(\mathbb Q(G),\mathbb Q(\pi^2)\), and \(H(1)=g,\ H'(0)=\kappa\). In particular algebraic Taylor coefficients at the zero end are already impossible for such a transcendental germ, by the transcendence of \(\pi\). This last obstruction is independent of the arithmetic status of \(G\).

For rational differential expressions there is a sharper field identity. Inside \(K(w,A,A',B,B')\), the elements single-valued around zero are exactly \(K(w)\) if \(G\notin K\), and \(K(w,H,H')\) if \(G\in K\). Rational expressions are meromorphic at the starting cusp. The invariant-field argument gives rational membership in \(E(H,H')\). In the first case Theorem 3 gives algebraicity over \(K(w)\), which is relatively algebraically closed in a pure rational function field. In the second case \((A,A',H,H')\) are independent variables over \(\mathbb C(w)\) and the same intersection is immediate by coefficient descent. Higher derivatives reduce by the ODE.

**Finite-cover form.** Take any nonconstant convergent \(w(t)\in K[[t]]\), algebraic over \(K(t)\), with \(w(0)=1\). Choose the lift of the continuation path to a point above \(w=0\), permitting detours at the finitely many additional branch values of the covering. Require the beginning expansion of \(f\) in a root of \(t\) to have coefficients in \(K\), and finite monodromy at this lifted endpoint. If \(f\) is algebraic over the pulled-back solution field and \(G\notin K\), then \(f\) is algebraic over \(K(t)\).

Indeed \(E'=\mathbb C(t,w(t))\) is finite over both \(E\) and \(\mathbb C(t)\). Loops about the chosen starting and endpoint cusps on the parameter curve project to positive powers of the corresponding original loops. The same applies to the third cusp for the computation of the full solution-field group, using a lift of its specified path. By Lemma 1 these powers have the same closures. On the finite cover, the fiber proof of Lemma 2 applies over \(E'\), with (2) expressed using \(w\)-derivatives. Apply the minimal-polynomial and two-independent-pairs arguments over \(E'\). Coefficientwise automorphisms now fix \(t,w(t),f\) and still send \(H_g(w(t))\) to \(H_{\sigma g}(w(t))\). Algebraicity over \(E'\) implies algebraicity over \(\mathbb C(t)\), and rank descent gives algebraicity over \(K(t)\). Derivatives with respect to either variable introduce only algebraic-function coefficients by the chain rule. In particular, arranging ramification over the canceled cusp can change the numerical increment of the logarithm and cannot make a nonzero logarithmic increment finite.
