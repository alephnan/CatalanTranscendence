# The triangular Catalan period as a cyclotomic extension

Let $K=\mathbb Q(i)$ with $i$ in the upper half-plane. All motives have rational coefficients. The de Rham fiber is over the field of definition, whereas the Betti fiber has rational coefficients. Write $\mathfrak L$ for the Tate period framed by $d\log z$ and the positive loop, with numerical period $L=2\pi i$. Write $\mathfrak g=[C,\Delta,\omega_0]$ for the framed period of the Catalan motive of Eskandari, Murty and Nemoto (EMN). The three entries denote a motive, a Betti functional and a de Rham vector.

**Theorem 1.** In the category of rational Nori motives over $K$, $C_K$ is isomorphic to the realization of a mixed Tate extension constructed from the dilogarithm at $i$. In particular $C_K(2)$ lifts to a nonzero class in
$$
\operatorname{Ext}^1_{\mathrm{MT}(K)}(\mathbb Q(0),\mathbb Q(2))
 = K_3(K)_{\mathbb Q}^{(2)}.
$$
If $D(z)$ denotes the framed square dilogarithm period and $z=\pm i$, then in the formal period ring over $K$
$$
2i\mathfrak g=D(i)-D(-i),\qquad
i\mathfrak g=D(i)-\mathfrak L^2/192. \tag{1}
$$
Here the identification concerns the EMN relative cohomology object itself. This permits the use of the global étale cycle class of its extension in [Theorem 2](monodromy.md).

## 1. A change of relative chains

EMN, Definition 6.2 and (6.3), give an extension of $T=\mathbb Q(-2)\otimes\chi_{-4}$ by the unit with comparison
$$
\begin{array}{c|cc}
 &\eta&\omega_0\\ \hline
\Delta&1&G\\
\gamma&0&-2i\pi^2 .
\end{array}
$$
Here $\eta=2\,dx\wedge dy$, $\omega_0=dx\wedge dy/(1-x^2-y^2)$, and $\Delta$ lifts the positive triangle $x,y\ge0$, $x+y\le1$ under the blowups at $(1,0),(0,1)$. We will use only functoriality of relative cohomology, linearity in relative chains and differential forms, and the tautological changes of boundary obtained by subdividing a chain. These are relations among **formal** periods. [EMN, version 3, §§3 and 6](https://arxiv.org/abs/2510.20648) · [Huber–Müller-Stach, Definition 2.8 and Theorem 2.10](https://home.mathematik.uni-freiburg.de/arithgeom/preprints/huber-nori.pdf)

Subdivide along $x=y$. Interchanging $x,y$ reverses both the orientation and the differential form, so each half accounts for the same symbol. On $x\ge y$ put $r=x$, $t=y/x$. The oriented area form is $r\,dr\wedge dt$. The ranges are $0\le t\le1$, $0\le r\le 1/(1+t)$. With
$$
 w=1-(1+t^2)r^2,\quad A(t)=\frac{2t}{(1+t)^2},\quad
 \alpha=\frac{dt}{1+t^2},
$$
the pullback of $\alpha\wedge dw/w$ is $2r\,dr\wedge dt/w$. For each $t$, $w$ decreases as $r$ increases. The interchange of coordinate order from $(r,t)$ to $(t,w)$ compensates this reversal. The two halves together have become the positively oriented strip $0\le t\le1,\ A(t)\le w\le1$ with form $\alpha\wedge dw/w$. The map from the interior of the half-triangle onto the interior of the strip has topological degree one on these real chains.

Replacing $A(t)$ by $t$ leaves an oriented difference with fibers $A(t)\to t$. For $t>0$ set $v=w/t$. Since $\alpha\wedge dt=0$, the difference has form $\alpha\wedge dv/v$ with fiber $B(t)\to1$, where $B(t)=2/(1+t)^2$. Define $h(t)=(1-t)/(1+t)$. Then
$$
h([0,1])=[0,1],\quad h^*\alpha=-\alpha,\quad
 B(h(t))=1/B(t).
$$
The map $(t,v)\mapsto(h(t),1/v)$ pulls the two-form back to itself. It maps the signed chain to its negative. Indeed the oriented fiber endpoints map in order to $B(h(t))$, $1$, and the base interval reverses. Thus the difference symbol is zero over $\mathbb Q$. This also handles the change of sign of the fiber at $t=\sqrt2-1$. For the remaining region $t\le w\le1$, the polynomial map $(a,b)\mapsto(t,w)=(ab,b)$ from the unit square pulls the form back to $da\wedge db/(1+a^2b^2)$ and takes its oriented chain to the strip. We have proved the rational formal identity
$$
 \mathfrak g=
 \left[\int_{[0,1]^2}\frac{da\,db}{1+a^2b^2}\right]^{\mathfrak m}. \tag{2}
$$

Here are details about the boundaries in these substitutions. Blowing up the origin of the subdivided triangle gives the slope chart $(r,t)$ along the entire half under consideration. Blow up $(t,w)=(0,0)$ in the target. The chart $t=aw$ covers the real strips since $t/w$ stays bounded. In this chart $\alpha\wedge dw/w=da\wedge dw/(1+a^2w^2)$ extends across the exceptional divisor. At the corner $(x,y)=(1,0)$ use the EMN coordinates $R=1-x$, $y=Rs$, with $0\le s\le1$. Then
$$
w=R(2-R(1+s^2)),\qquad
t/w=\frac{s}{(1-R)(2-R(1+s^2))}.
$$
Both extend to $R=0$ along the whole lifted corner. The other half uses the interchanged coordinates. The chart $v=w/t$ covers the exceptional edge of the difference chain because $1/2\le v\le2$. All displayed maps are regular on Zariski neighborhoods of the relevant pieces of the resolved chains, after restricting charts to their nonvanishing denominators. To express the subdivisions in ordinary pairs one adds the cut curves to the boundary divisor, pushes each part to the common relative homology group and adds. Restriction of the top forms to the cut curves is zero, so their relative de Rham classes lift to this enlarged boundary. Internal edges cancel. Equivalently one can take the closures of the graphs of the displayed substitutions and use the two projections. The signed strips meet on the rationally defined divisor $t^2+2t-1=0$. Their Betti chains can be subdivided at its real point. No singular limiting integral enters (2).

In the complement of both divisors $1\mp iab=0$ the identity of regular two-forms
$$
 \frac{1}{2i}\left(\frac{i}{1-iab}-\frac{-i}{1+iab}\right)
   da\wedge db=\frac{da\wedge db}{1+a^2b^2}
$$
identifies (2) with the first equation in (1). Neither divisor meets the square. The classes on the common complement are the pullbacks of the classes for the individual divisors. This identifies the two summands with the square coefficients of Dupont and Fresán (DF), Definition 1.2 and Lemma 3.10. [DF, 2025, §§1 and 3](https://epiga.episciences.org/15277)

## 2. A two-dimensional mixed Tate lift

In DF (1.7) the fiber of the dilogarithm motive $\mathcal L_2(z)$ is an extension of $H^1(\mathbb G_m,\{1,z^{-1}\})(-1)$ by $\mathbb Q(0)$. This follows by taking $a$ as coordinate on $1-zab=0$. For $z=\pm i$, fourth power is a morphism of pairs
$$
(\mathbb G_m,\{1,z^{-1}\})\longrightarrow(\mathbb G_m,\{1\}).
$$
Its pullback on absolute $H^1(\mathbb G_m)$ is four times the identity with respect to $d\log a$. The relative-to-absolute map for the target pair is an isomorphism by the exact sequence of the pair. One quarter of pullback therefore gives a section of the absolute quotient of the source pair, also in mixed Tate motives. After the twist it selects a copy of $\mathbb Q(-2)$. Let $E_z$ be its inverse image in $\mathcal L_2(z)$.

The form $\omega_z=z\,da\wedge db/(1-zab)$ belongs to this inverse image. Its residue on $1-zab=0$ is $d\log a$, as follows by writing it $d\log(1-zab)\wedge d\log a$. In *relative* degree one the residue class is represented by $(d\log a,0)$, the pullback of $(d\log(a^4),0)/4$. For example the lift of a logarithmic two-form to the complex relative to the square edges has zero components on the edges, and taking residues retains these zero endpoint components. Restricted to $E_z$, $\omega_z$ is the lift in $F^2$ of the indicated Tate generator by DF, Proposition 3.8. The cube Betti row $\lambda_z$ pairs to $1$ on the subunit. Write $\tau_z$ for the normalized row factoring through the quotient and evaluating on $\omega_z$ to $L^2$. This gives the upper coefficient $D(z)=[E_z,\lambda_z,\omega_z]$ and the lower coefficient $\mathfrak L^2$. The matrix check in DF (1.2) is especially simple here since $\log(\pm i)/L=\pm1/4$ for the principal branches.

Form the Baer difference $E=E_i-E_{-i}$. Concretely take the fiber product over the quotient $\mathbb Q(-2)$ and push its two subunits out by $(u,v)\mapsto u-v$. The pair $(\omega_i,\omega_{-i})$ descends to a vector $\omega_E\in F^2$ above the Tate generator. The functional $\lambda_i-\lambda_{-i}$ on the fiber product vanishes on the diagonal subunit and induces $\lambda_E$, which takes the value $1$ on the resulting subunit. Its top coefficient is $D(i)-D(-i)=2i\mathfrak g$. The Betti period vector of $\omega_E$ in the rows $(\lambda_E,\tau_E)$ is $(2iG,L^2)$. In particular $E$ is a nonsplit real mixed Hodge structure. A real retraction to the unit would be represented by a row $(1,c)$ with $c\in\mathbb R$ annihilating $F^2$, which would require $2iG+cL^2=0$. Here $0<G$ by the alternating series and $L^2$ is real and nonzero. The same argument shows $E_i$ is nonsplit, using $\operatorname{Im}\operatorname{Li}_2(i)=G$.

Mixed Tate motives over $K$ come with the Nori realization, which takes the geometric relative cohomology, Gysin sequence and power-map pullback used here to their Nori counterparts. One can apply the realization to the distinguished triangles defining these objects. Their Betti cohomology is concentrated in the indicated degree, so the resulting sequences lie in the abelian heart and are exact there. In particular the Nori images of $E$ and $E_i$ remain nonsplit, by their Hodge realization. [DF, (1.7), Proposition A.3 and Theorem 1.3](https://epiga.episciences.org/15277) · [Tubach, Theorem 1.1 and §6.1](https://doi.org/10.1112/S0010437X25102431)

Apply the minimal-object lemma for a formal period in the Tannakian category of Nori motives over $K$. For a representative $[M,\lambda,\omega]$, first take the smallest subobject whose de Rham fiber contains $\omega$, then quotient by the largest subobject in $\ker\lambda$ on the Betti side. The resulting framed object depends only on the formal coefficient. A nonsplit extension of two nonisomorphic simple objects of rank one has exactly one nonzero proper subobject, its lower-weight line. For $(E,\lambda_E,\omega_E)$ the vector projects to a generator above that line and the functional is nonzero on the line. Its minimal object is therefore all of $E$. The same symbol is $[C_K,\Delta,2i\omega_0]$ by (1). Its minimal object is a subquotient of $C_K$, which has rank two. Equality of ranks forces a framed isomorphism $C_K\simeq E$ in Nori motives. With the rows $(\Delta,-\gamma)$ for $C_K$ its period vector is indeed $(2iG,L^2)$. This proves the mixed Tate lift and identifies its full $F^2$ line. By descent $F^2C_{\rm dR}=F^1C_{\rm dR}=\mathbb Q\,\omega_0$ in the original rational realization. [Brown, *Notes on motivic periods*, §§2.2–2.4, Lemma 2.4](https://intlpress.com/site/pub/files/_fulltext/journals/cntp/2017/0011/0003/CNTP-2017-0011-0003-a002.pdf)

## 3. The single-dilogarithm normalization

Twisting by $(2)$ identifies the extension classes above with $K_3(K)_{\mathbb Q}^{(2)}$ via the Adams-eigenspace computation in Deligne–Goncharov §1.1 and their (1.1.4)–(1.1.5). The group has rational dimension one for $K=\mathbb Q(i)$ and dimension zero for $\mathbb Q$, by Borel's rank formula. Complex conjugation exchanges the two *framed extensions* $E_i$ and $E_{-i}$ on the pure subunit and quotient, since the square construction, the fourth-power section and their pure generators are defined equivariantly. Restriction after corestriction acts on $K_3(K)_{\mathbb Q}$ as $1+\sigma$ for the nontrivial $\sigma$ of $K/\mathbb Q$. It follows that the sum of their classes is zero. [Deligne–Goncharov, §1.1](https://www.numdam.org/item/ASENS_2005_4_38_1_0/) · [Calegari–Garoufalidis–Zagier, Theorem 3.2](https://people.mpim-bonn.mpg.de/zagier/files/preprints/bloch-groups-and-units.pdf)

In the split Baer sum, the pair $(\omega_i,\omega_{-i})$ is the unique $F^2$ lift of the normalized Tate generator. The rational Betti row obtained by addition on the pullback, evaluated on this lift, gives $q\mathfrak L^2$ for some $q\in\mathbb Q$. Consequently $D(i)+D(-i)=q\mathfrak L^2$ **formally**. Applying the numerical period map determines the already rational scalar $q$ since $L^2\ne0$. The absolutely convergent series gives
$$
\operatorname{Li}_2(i)+\operatorname{Li}_2(-i)
 =\tfrac12\sum_{j\ge1}(-1)^j/j^2=-\zeta(2)/4=-\pi^2/24=L^2/96 .
$$
Take $q=1/96$ and combine with the first equality in (1). This proves the normalized single-dilogarithm identity. Its minimal carrier in $E_i$ is the vector $\omega_i$ and the Betti row $\lambda_i-\tau_i/192$ by the same nonsplitting argument. This gives the alternative framed isomorphism $C_K\simeq E_i$ with vector $i\omega_0$ on the Catalan side. In this normalization the rows $(\Delta,-2\gamma)$ give the numerical coordinates $(iG,L^2)$.

The lift in §2 alone suffices for the all-prime theorem. In particular that theorem would be unchanged if one worked only with the difference of the two cube periods, without determining $q$.
