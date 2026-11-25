# Global Galois action and the remaining comparison question

Use $K=\mathbb Q(i)$ and the geometric mixed Tate lift in [Theorem 1](research.md). For a prime $\ell$, put $G_K=\operatorname{Gal}(\bar K/K)$, let $\chi_\ell$ be the cyclotomic character and write $V_\ell=C_{\rm et}|_{G_K}$. A Betti–étale comparison is fixed using the chosen embedding $\bar K\hookrightarrow\mathbb C$.

**Theorem 2.** For every prime $\ell$, including $2$, the sequence
$$
0\longrightarrow\mathbb Q_\ell(0)\longrightarrow V_\ell
 \longrightarrow\mathbb Q_\ell(-2)\longrightarrow0 \tag{3}
$$
is nonsplit over every finite extension of $K$. In any basis adapted to the subunit, the Zariski closure of its image is the entire group
$$
 \left\{\begin{pmatrix}1&u\\0&t\end{pmatrix}
     : t\in\mathbb G_m,\ u\in\mathbb G_a\right\}_{\mathbb Q_\ell}.
$$
Fix any $G_K$-stable full $\mathbb Z_\ell$-lattice and a basis adapted to its intersection with the subunit. There exists an integer $r\ge0$, depending on the lattice and $\ell$, with the following property. For all sufficiently large $m$, among prime ideals of $K$ splitting completely in $K(\mu_{\ell^m})/K$, the relative natural density at which Frobenius acts on the lattice modulo $\ell^m$ as a nonidentity unipotent is exactly
$$
 1-\ell^{\,r-m}. \tag{4}
$$
Finite sets of ramified primes are omitted at each level. Formula (4) takes an ordinary prime-counting limit at each fixed $m$.

## 1. The extension under étale realization

The class $\xi$ of $E(2)$ in $H^1_{\rm mot}(K,\mathbb Q(2))$ is nonzero by the real Hodge calculation in Theorem 1. Its étale realization is the twist of (3). Indeed relative cohomology of the geometric pairs commutes with étale realization, as do the residue, fourth-power pullback and Baer operations. The Nori isomorphism identifying $C_K$ with the lift respects the étale realization. One way to see the latter is to put the continuous Galois actions on the Betti fibers tensored with $\mathbb Q_\ell$ using Betti–étale comparison on Nori's diagram of pairs. These actions respect the diagram arrows and hence define tensor automorphisms on its abelian category. For the cube this gives its usual étale cohomology with Galois action. [EMN, §2 and Definition 6.2](https://arxiv.org/html/2510.20648v3) · [Huber–Müller-Stach, *Periods and Nori motives*](https://doi.org/10.1007/978-3-319-50926-6) · [Deligne–Goncharov, §1.5, and the proof of Proposition 1.8](https://www.numdam.org/item/ASENS_2005_4_38_1_0/)

For a precise comparison functor, perverse Nori motives over $\operatorname{Spec} K$ agree with ordinary rational Nori motives by Ivorra–Morel, Proposition 2.11. Tubach, Theorem 1.1, gives the realization from constructible rational étale motives to their bounded derived category, compatible with Betti realization, $\ell$-adic realization and the six operations. Applied to the geometric pairs and maps in Theorem 1, these compatibilities identify the $\ell$-adic extension of $E$ with that of $C_K$. On an integral representative, the $\ell$-adic realization is obtained by completing the compatible finite-coefficient maps and rationalizing. [Ivorra–Morel, Proposition 2.11](https://doi.org/10.4171/JEMS/1402) · [Tubach, Theorem 1.1, p. 2157](https://doi.org/10.1112/S0010437X25102431) · [Cisinski–Déglise, §7.2, Theorem 7.2.24](https://arxiv.org/abs/1305.5361)

Here is a finite-coefficient proof that this class survives at **all** primes. Write $A=H^1_{\rm mot}(K,\mathbb Z(2))$. We justify finite generation over the **field** $K$. In the integral spectral sequence $E_2^{p,q}=H^{p-q}(K,\mathbb Z(-q))\Rightarrow K_{-p-q}(K)$ of Friedlander–Suslin, $A=E_2^{-1,-2}$. Every outgoing differential has target $p>0$, which vanishes for a field by the dimension bound on higher Chow cycles. The possible incoming terms have weight one, zero or negative and strictly negative cohomological degree, so vanish using $\mathbb Z(1)=\mathbb G_m[-1]$ and $\mathbb Z(0)=\mathbb Z$. Thus $A$ is a subquotient of $K_3(K)$ (in fact $A=K_3^{\rm ind}(K)$). Quillen's finite-generation theorem applies directly to $K_3(\mathcal O_K)$. The localization exact sequence then makes $K_3(\mathcal O_K)\to K_3(K)$ surjective, because its boundary takes values in $\bigoplus_v K_2(k_v)=0$ for finite residue fields. This proves finite generation of $A$. [Friedlander–Suslin, Theorem 13.13, (13.13.1)](https://doi.org/10.1016/S0012-9593(02)01109-6) · [Quillen, *Finite generation of the groups $K_i$ of rings of algebraic integers*, Theorem 1 and Remark (2), citing the localization and finite-field theorems](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/bass-seattle.pdf)

The coefficient triangle gives an injection $A/\ell^m\hookrightarrow H^1_{\rm mot}(K,\mathbb Z/\ell^m(2))$. In bidegree $(1,2)$ the étale comparison for finite motivic coefficients is an isomorphism for every $\ell^m$ because $1\le2$ and $K$ has characteristic zero. After the étale identification $\mathbb Z/\ell^m(2)\simeq\mu_{\ell^m}^{\otimes2}$ we get compatible injections
$$
 A/\ell^m\hookrightarrow H^1(G_K,\mu_{\ell^m}^{\otimes2}).
$$
These are the reductions of the étale realization on motivic cohomology. Étale sheafification induces the comparison on the coefficient complex, compatibly with the maps of multiplication triangles. A rational class such as $\xi$ can first be multiplied by a nonzero integer to take an integral representative. This uses the actual extension class of the geometric lift. [Garkusha, *Semilocal Milnor K-theory*, §1, weight-two identification](https://arxiv.org/abs/2007.09044) · [Calegari–Garoufalidis–Zagier, §3.2, Theorem 3.2 and the paragraph before Lemma 3.4](https://people.mpim-bonn.mpg.de/zagier/files/preprints/bloch-groups-and-units.pdf) · [Voevodsky, *On motivic cohomology with Z/l-coefficients*, Theorem 6.17(1), applied to $\operatorname{Spec}(K)_+$](https://arxiv.org/pdf/0805.4430) · [Mazza–Voevodsky–Weibel, *Lecture notes on motivic cohomology*, Theorem 10.3](https://www.math.ias.edu/vladimir/sites/math.ias.edu.vladimir/files/Lecture_notes_on_motivic_cohology_published.pdf)

Passing to inverse limits gives an injection on $A\otimes\mathbb Z_\ell$. Finite generation gives $A\otimes\mathbb Z_\ell=\varprojlim_m A/\ell^m$. The finite $H^0(G_K,\mu_{\ell^m}^{\otimes2})$ satisfy the Mittag-Leffler condition, so their derived inverse limit contributes zero to continuous $H^1$. Tensor with $\mathbb Q_\ell$. Continuous cocycles from the compact $G_K$ into $\mathbb Q_\ell(2)$ are bounded, and any coboundary can likewise be multiplied by a power of $\ell$ to have integral defining vector. Thus the natural étale realization
$$
 H^1_{\rm mot}(K,\mathbb Q(2))\otimes_{\mathbb Q}\mathbb Q_\ell
  \ \longrightarrow\ H^1_{\rm cont}(G_K,\mathbb Q_\ell(2)) \tag{5}
$$
is injective. In particular the image of $\xi$ is nonzero. For odd primes this also follows directly from Ogaki's Corollary 10.8 with a number field, or from Theorem 10.2 and the Chern-class isomorphism of Calegari–Garoufalidis–Zagier, Theorem 3.2. The finite-coefficient argument includes the dyadic prime with the same normalization of the Tate twist. [Ogaki, *Realization of Levine's motives and Chern class map*, §§10.2 and 10.8](https://doi.org/10.18910/56066)

For a finite extension $J/K$, corestriction after restriction on degree-one Galois cohomology is $[J:K]$. Since this scalar is invertible in $\mathbb Q_\ell$, the class remains nonzero on $G_J$. Consequently (3) admits no retraction even after such a base change. This is a statement about the global Galois representation at every coefficient prime.

## 2. Translations and the density

We work over $K$ first. In the adapted integral basis the representation has the form
$$
 \rho(g)=\begin{pmatrix}1&b(g)\\0&\chi_\ell(g)^{-2}\end{pmatrix}.
$$
The unit intersection of the lattice is saturated. Its quotient is free of rank one, and both diagonal characters have values in $\mathbb Z_\ell^\times$. Let $H=\ker\chi_\ell$. The image $b(H)$ is a closed additive subgroup of $\mathbb Z_\ell$. If it were zero the whole representation would factor through the abelian group $\chi_\ell(G_K)$. This group contains an element whose square differs from $1$ since $K/\mathbb Q$ is finite. Its triangular matrix has distinct eigenvalues over $\mathbb Q_\ell$. Every commuting matrix preserves its two eigenspaces, yielding a splitting of (3). Thus $b(H)=\ell^r\mathbb Z_\ell$ for a unique $r\ge0$. This supplies the complete algebraic translation subgroup in the Zariski closure. The diagonal character has infinite image and hence is Zariski-dense in $\mathbb G_m$. Together they give the asserted affine group. The same reasoning applies after any finite base extension by §1. It also proves that every functional nonzero on the subunit has infinite étale orbit over every finite extension.

Modulo $\ell^r$, the continuous function $b$ is constant on cosets of $H$. Indeed multiplication by an element of $H$ on either side changes $b$ by an element of $\ell^r\mathbb Z_\ell$. Therefore $b\bmod\ell^r$ descends continuously to the compact quotient $\chi_\ell(G_K)$. It takes value zero at $1$. Choose $m_0>r$ so that it vanishes when $\chi_\ell\equiv1\bmod\ell^{m_0}$. For $r=0$ this vanishing holds identically. For $m\ge m_0$, in the finite joint quotient
$$
 G_m=\operatorname{im}(\chi_\ell\bmod\ell^m,\rho\bmod\ell^m),
$$
the kernel of projection to the cyclotomic factor consists exactly of the $\ell^{m-r}$ unipotent translations with upper entry in $\ell^r\mathbb Z_\ell/\ell^m$. One inclusion follows from $m\ge m_0$. The other follows already from the image of $H$. This finite kernel and its subset of nonidentity elements are stable under conjugation. Chebotarev's theorem over $K$ gives (4) by taking the ratio of their cardinalities. Neither $r$ nor $m_0$ is uniform as one changes the lattice. [Milne, *Algebraic Number Theory*, Theorem 8.31 (natural density)](https://www.math.ucsd.edu/~csorense/teaching/math204B_W19/Milne_ANT.pdf)

## 3. The numerical comparison that would settle all degrees

Over $\overline{\mathbb Q}\subset\mathbb C$, let $f$ be a de Rham–Betti morphism from $C_{\overline{\mathbb Q}}$ to the unit with rational Betti row $(a,b)$. Its de Rham row in EMN's columns must be
$$
 (a,\ a G-2bi\pi^2)\in\overline{\mathbb Q}^{\,2}.
$$
The imaginary part of an algebraic number is algebraic. Since $G$ is real and $\pi^2$ transcendental, $b=0$. Thus this Hom space is zero if $G$ is transcendental and consists of the rational multiples of the top row if $G$ is algebraic. Every such nonzero row takes a nonzero value on the subunit. This recovers the exact candidate from PR #32, with its rational Betti coefficients. [PR #32, comparison and base-change calculation](../PER-proposal-alephnan-20261124-regulator-period/proof.md)

Fix **one** prime $\ell$. It follows from Theorem 2 that
$$
\begin{split}
&G=L(2,\chi_{-4})\text{ is transcendental over }\mathbb Q\\
&\quad\Longleftrightarrow
\text{every such de Rham–Betti row has finite }G_K
\text{-orbit after Betti–étale comparison at }\ell .
\end{split}
$$
A nonzero row would have infinite orbit already under the subgroup fixing every $\ell$-power root of unity. A proof of the finite-orbit implication from algebraic de Rham coordinates, even for this one row at one prime, would therefore exclude all finite algebraic degrees of $G$. The étale calculation provides the infinite orbit unconditionally. Algebraicity of a de Rham coordinate at the *complex* comparison does not itself identify that coordinate with a Galois-invariant $\ell$-adic tensor. Establishing such a connection for this row remains open.

The formal group computation can also be stated without arithmetic conjectures. The geometric Nori group on $C_K$ contains the Zariski closure of the actual $\ell$-adic action after extending scalars to $\mathbb Q_\ell$. It fixes the subunit and preserves the quotient. Theorem 2 therefore forces the same full affine group over $\mathbb Q$. Its torsor of comparisons has coordinate ring $K[X,D,D^{-1}]$ in the adapted frames, where $X$ is the upper-right entry and $D$ the quotient period. To see this, choose the origins given by any two adapted vector-space bases and use simple transitivity of the affine group on the affine matrices with nonzero lower-right entry. Taking $X=2i\mathfrak g$ and $D=\mathfrak L^2$ in the difference frame gives algebraic independence as **formal** coordinates. The complex period homomorphism sends these indeterminates to $2iG$ and $(2\pi i)^2$. The particular injectivity on $K[X]$ remains precisely the main numerical question.
