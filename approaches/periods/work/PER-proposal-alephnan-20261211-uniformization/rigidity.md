# Rigidity of the algebraic parameter

Use [the signed solutions and monodromy](proof.md#the-two-signed-solutions). Write
$$
 P(z)=wv/4=\frac{z(1-4z^2)}{(1+4z^2)^2}.
$$
The point of recovering $P$ is that it still has poles at $\pm i/2$, and its inverse at zero has integral Taylor coefficients. One cannot assume at the outset that $Z$ stays single-valued on a disk carrying the row.

## Two pullbacks sharing a transcendental germ

**Lemma 1.** Let $Z_1,Z_2$ be nonconstant algebraic functions of $x$ over $\mathbb C$. Write $w_j=w(Z_j)$, $v_j=v(Z_j)$, $t_j=w_j^2$. Let $Y_j$ solve the pulled-back equation
$$
 \mathcal L_{t_j}Y_j=-(a/w_j+b/v_j)/16
$$
for the same fixed real $a,b$ with $ab\ne0$. Arbitrary homogeneous additions are allowed. If the four germs $Y_1,Y_1',Y_2,Y_2'$ are algebraically dependent over $\mathbb C(x)$, then
$$
 (w_2,v_2)=\pm(w_1,v_1)
 \quad\text{or}\quad
 (w_2,v_2)=\pm(v_1,w_1)\quad\text{with }a^2=b^2,                  \tag{6}
$$
with one common sign in each pair. In particular $P(Z_1)=P(Z_2)$.

### The translation comparison

Work on a connected compact Riemann surface $X$ carrying both substitutions and $x$, removing the preimages of their six cusps. Each system acts on $(S,Y)^{\mathsf t}$, with $S=(E,iC)^{\mathsf t}$, by matrices
$$
 A(M,d)=\begin{pmatrix}M&0\\ d&1\end{pmatrix},
 \qquad M\in\mathrm{SL}_2(\mathbb C),\quad d\in\mathbb C^{1\times2}.
$$
Write $A$ for this group. The Zariski closure $B$ of the paired monodromy projects onto each copy of $A$. Indeed for one projection, the lifted powers of the two regular cusp loops give opposite elementary subgroups fixing the reference particular solution. The loop at $-1/2$ supplies a translation after removing its homogeneous component. These generate $A$, also after a homogeneous addition. To see directly that the projection contains the needed one-parameter groups, lift a path to a cusp avoiding the finitely many extra branch values, followed by a sufficiently high power of its local loop and the return path. Each component of the lifted local action is unipotent (possibly the identity). The matrix powers of the pair are polynomial in the exponent and hence all their complex powers lie in $B$.

If a projection kernel is nontrivial, its image in the other copy contains the whole translation group. Indeed it is normal there, and a nonidentity homogeneous part has a nonzero commutator with a translation. Conjugating any nonzero translation gives all the others. Such independent translations, together with surjectivity on the remaining copy, let the group vary the two value-derivative pairs freely at any ordinary point where both substitutions are unramified. Each homogeneous Wronskian there is nonzero. Every polynomial relation over $\mathbb C(x)$ persists on this orbit by analytic continuation and Zariski closure. Taking the ordinary point variable would force all its coefficients to vanish. Both kernels must therefore be trivial.

Consequently $B$ is the graph of an isomorphism. The translation group is the unique minimal nontrivial normal subgroup, by the same commutator argument. The graph on the translation subgroups is a complex vector space, since it is closed under addition and its Zariski closure contains all complex multiples of each element by taking integer multiples first. Thus translations transform by $d\mapsto dU$ with $U\in\mathrm{GL}_2(\mathbb C)$. Conjugation of translations gives $M_2=U^{-1}M_1U$ for each corresponding pair of homogeneous matrices (subscripts here designate the two systems). Changing $Y_2$ by a homogeneous solution makes $A(-I,0)$ correspond to $A(-I,0)$, since $-I-I$ is invertible. Centralizing this element then gives the correspondence between the two zero-translation copies of $\mathrm{SL}_2$. Hence $d_2=d_1U$ in these bases.

### Marking the cusps by the squared logarithm

The systems have the same cusp preimages on $X$, because exactly the cusp loops have nontrivial local homogeneous monodromy. More precisely, at a cusp of local degree $e$ for $Z_j$ the homogeneous matrix is
$$
 M=I+4eJ u^{\mathsf t}u,\qquad
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},                         \tag{7}
$$
where $u$ is a primitive integral row, determined up to sign by the path. The conic has local degree two over each of $t=0,1,\infty$. The squares of the two basic matrices in the [main proof](proof.md#the-two-signed-solutions) give rows $(1,0),(0,1)$ in (7), and the square of their inverse product gives $(1,1)$ or $(1,-1)$. The remaining paths conjugate by integral determinant-one matrices reducing to $I$ modulo 2.

In particular the points above $t=\infty$ have rows with both coordinates odd. **Every** primitive row of two odd integers occurs up to sign, allowing paths on $X$ to vary. On the $t$-sphere the two simple loops generate elementary operations adding even multiples of one coordinate to the other. They reduce any such row to $(\pm1,\pm1)$ by subtracting the nearest even multiple from the larger coordinate. Equality of the resulting absolute values implies both are one by primitivity, and either sign can then be changed. Each chosen path to infinity lifts from the base point to $X$ after avoiding finitely many extra branch values. The lift need not end at a preassigned point.

The lower left row of $(A(M,d)-I)^2$ is $D=d(M-I)$. By (5) in the main proof it is nonzero exactly above $t=\infty$, so those preimages match in the two systems. At any such point
$$
             D=\delta e^2 u,\qquad |\delta|=c_*>0,                    \tag{8}
$$
with the **same** $c_*$ for both systems and all paths. For a simple conic loop $D$ lies on the row line in (7). Conjugating the full matrix changes $D$ by right multiplication by the inverse homogeneous matrix, preserving the primitive normalization. Adding a homogeneous solution leaves $D$ unchanged because $(M-I)^2=0$. Taking the $e$th power multiplies $D$ by $e^2$ since $(A-I)^3=0$. Finally, complex conjugation exchanges the two conic poles, conjugates the reference real particular solution, acts on $S$ by the integral sign matrix $\operatorname{diag}(1,-1)$ relative to the reflected path, and reverses loop orientation. Inversion leaves the second difference unchanged. This proves the common modulus claim.

Now $U$ sends the row lines for the first system onto those for the second. At least three distinct rational lines correspond, so $U=kB_0$ with $k\in\mathbb C^\times$ and $B_0\in\mathrm{GL}_2(\mathbb Q)$ by uniqueness of a projective map on three points. At a marked cusp write $u_1B_0=\pm\lambda u_2$ with $\lambda>0$ rational. From $B_0^{-1}J=JB_0^{\mathsf t}/\det B_0$ and (7), then $D_2=D_1U$ and (8),
$$
       e_2/e_1=\lambda^2/\det B_0,\qquad
       (e_2/e_1)^2=|k|\lambda.
$$
In particular $\det B_0>0$ and $\lambda^3=|k|(\det B_0)^2$ is constant. Therefore $B_*=B_0/\lambda$ permutes the primitive rows of two odd integers. Both $B_*$ and its inverse are integral. To see this, use the differences of the images of $(1,1),(1,3),(3,1)$, which are even in both coordinates. Hence $B_*\in\mathrm{SL}_2(\mathbb Z)$ and modulo 2 it is the identity or the transposition.

### From common monodromy to the parameter

Let $\tau(t)=iF(1-t)/F(t)$, the multivalued inverse of the universal Legendre covering by the upper half-plane ([CDT, *The unbounded denominators conjecture*, Example 5.1.12](https://math.uchicago.edu/~fcale/papers/UDC.pdf#page=44)). On the universal cover of the punctured $X$, the ratio of the second to first entry of $B_*^{-1}S_1$ and the corresponding ratio of $S_2$ define two holomorphic maps to the upper half-plane with identical projective monodromy.

These maps coincide. Indeed pass to disk coordinates $j,k$. The invariant nonnegative function
$$
 \log\frac{|1-\overline j k|^2}{(1-|j|^2)(1-|k|^2)}
$$
is subharmonic, as differentiation gives the two positive squared hyperbolic derivatives minus a cross term bounded by twice their product. Here one uses $|1-\overline j k|^2\ge(1-|j|^2)(1-|k|^2)$. At a puncture put the common parabolic at infinity with translation $c>0$. Each half-plane map has form $(c/2\pi i)\log s+O(1)$ in a local parameter $s$. Indeed its exponential with multiplier $2\pi i/c$ is bounded and has winding one, so extends with a simple zero. Thus the hyperbolic distance tends to zero. The displayed function descends to the punctured compact surface and tends to zero at its punctures, so the maximum principle makes it zero.

In $\mathrm{SL}_2(\mathbb Z)$, the subgroup congruent to $I$ modulo 2 is generated by the two elementary monodromies and $-I$. Apply the nearest-even-multiple reduction to its first column, whose entries have opposite parities, then clear the remaining even off-diagonal entry. Hence $B_*^{-1}$ acts either by deck transformations or by these and $\tau\mapsto-1/\tau$, which interchanges $t$ and $1-t$ by the formula for $\tau$. We obtain $t_2=t_1$ or $t_2=1-t_1$.

The two forcings now use $1/w_1$ and $1/v_1$, permuted with signs. Unless their coefficient rows are proportional, the two independent translations of $H_1,H_2$ in the main proof make $Y_1,Y_1',Y_2,Y_2'$ algebraically independent even with arbitrary homogeneous additions. Proportionality of $(a,b)$ to $(\pm a,\pm b)$ requires the same sign in the two positions. Proportionality to $(\pm b,\pm a)$ requires $a^2=b^2$ and again the same sign since $a,b$ are real and nonzero. This proves (6).

## Differential recovery

**Lemma 2.** Under the theorem's hypotheses,
$$
 W=P(Z)\in\mathbb Q(x)\langle T\rangle,\qquad
 Z\in x\mathbb Q[[x]],\qquad
 Y\in\mathbb Q(x,Z)\langle T\rangle.                                \tag{9}
$$
Angle brackets adjoin all derivatives. Here we only use convergence at zero from the local inverse of the template.

First let $k=\mathbb C(x,Z)$, $\mathscr F=k(Y,Y')$, and let $\mathscr P$ adjoin to $\mathscr F$ the two homogeneous solutions and their derivatives. This is the Picard–Vessiot field of the affine equation written as a linear system by adjoining a constant component 1. Its group is $A$. The Wronskian belongs to $k$ by Abel's identity, so the group is contained in $A$, and the monodromy closure computed above already equals $A$. At an ordinary fiber the group moves the two homogeneous columns freely subject only to their determinant, and the value and derivative of $Y$ arbitrarily. As for the orbit argument in Lemma 1, this proves there is no other polynomial relation over $k$. In particular $\mathscr P$ is purely transcendental over $\mathscr F$ by eliminating one homogeneous entry via the determinant, and $E(Z),E(Z)',Y,Y'$ are algebraically independent over $k$.

The subgroup fixing $Y$ is $\mathrm{SL}_2$. Any larger subgroup contains a nontrivial translation and therefore all translations by conjugation. By [Singer, Theorem 1.3.9](https://singer.math.ncsu.edu/papers/LMSlectures.pdf#page=13), every $b_0\in\mathscr F\setminus k$ thus generates $\mathscr F$ as a differential field over $k$. The monic minimal polynomial of $T$ over $\mathscr F$ stays irreducible over $\mathscr P$ and has a coefficient $b_0\notin k$ because $T$ is transcendental over $k$. With $D=k\langle T\rangle$, the extension $\mathscr P D/D$ is Picard–Vessiot for the same system. The fundamental matrix still generates it, and all fields are realized by meromorphic germs at a nearby ordinary point, with algebraically closed constants $\mathbb C$. Its differential automorphisms preserve $\mathscr P$, fix $T$, and hence fix the coefficients of that monic minimal polynomial over $\mathscr P$. They fix $Y$ by generation from $b_0$. The same correspondence gives $Y\in D$.

Let $Z_2$ be any conjugate of $Z$ over $\mathbb C(x)\langle T\rangle$. Transport the recovered $Y$ with $Z$ to obtain $Y_2$. This is a local solution of the second pulled-back equation, since derivations extend uniquely across algebraic extensions in characteristic zero. The germ $T$ is algebraic over each of the two value-derivative pairs with $\mathbb C(x)$ adjoined. Thus their joint transcendence degree is at most three, by first adjoining $T$ and then at most one independent element from each pair. Lemma 1 gives $P(Z_2)=P(Z)$, so $W$ belongs to $\mathbb C(x)\langle T\rangle$.

Its expansion at zero is a Taylor series since $W$ has positive order and is meromorphic there. For any automorphism of $\mathbb C$ over $\mathbb Q$, the coefficientwise conjugate $Z_2$ also has a convergent algebraic Puiseux expansion. The corresponding $Y_2=f(Z_2)$ is the conjugate series because $f$ is rational-coefficient. The same argument with the common $T$ gives $P(Z_2)=P(Z)$, hence $W$ has rational coefficients. The inverse of $P$ at zero lies in $x\mathbb Z[[x]]$ by integral implicit recursion, so $Z$ is rational-coefficient Taylor as well. Finally each rational differential expression for $W$ or $Y$ descends from $\mathbb C$ to $\mathbb Q$: after fixing the finitely many monomials and cross multiplying, the linear system on the coefficients is rational and has a solution with nonzero denominator, so its rational kernel basis contains such a solution. This proves (9).

This argument recovers $P(Z)$ over the differential field. It leaves open a simultaneous sign change in $(w,v)$ over that field. Analytic continuation on a complex template rules it out separately in [the complex disk](proof.md#the-complex-disk).
