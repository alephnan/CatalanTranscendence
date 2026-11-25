# The differential pencil and its endpoint

Put $y=u-1$. The three coordinates $X,Z,K$ are the Catalan germ $f$, its arctangent companion $j$ and $k=\log(1+u(1-u)/64)$ of PR #56. The total degree below always counts just $X,Z,K$. For $P\in\mathbb Z[y,X,Z,K]$ let $H(P)$ be its maximum absolute coefficient in this centered basis. Define
$$
 b_0(y)=1-y^2,\qquad a(y)=64-y-y^2,\qquad h(y)=2b_0(y)a(y),
$$
$$
 D=h(y)\partial_y+2a(y)(Z-X)\partial_X+
 a(y)(1-y-2Z)\partial_Z-2b_0(y)(1+2y)\partial_K.           \tag{1}
$$

**Pencil theorem.** Let $b\ge1$, $m\ge0$ and let $P$ have total degree at most $b$, $y$-degree at most $m$, and $W=P(0,X,Z,K)\ne0$. In $\mathbb Q[X,Z,K]$ form
$$
 J(P)=\gcd_{0\le i\le b}(D^iP)(0,X,Z,K),                       \tag{2}
$$
up to a nonzero rational number. There is an integral $E$ of total degree at most $b+1$ and $y$-degree at most $m+3b$ satisfying all the following properties.

1. $H(E)\le C_b(m+1)^bH(P)$ for a constant depending only on $b$.
2. After removal of its parameter content, the gcd in $\mathbb Q[y]$ of the coefficients in $X,Z,K$, $E$ is geometrically irreducible as a polynomial in $X,Z,K$ over $\mathbb Q(y)$. The primitive integer factor $F$ thereby obtained is also absolutely irreducible in all four variables.
3. $E(0,X,Z,K)=J(P)B(X,Z,K)$ with $B$ geometrically irreducible of positive degree and coprime to $J(P)$, up to scalars. In particular every repeated factor of the new endpoint already occurs with that multiplicity in (2).
4. If $P$ on the actual trajectory has Taylor order at least $M$ at $u=0$, so does $E$. Along **any** horizontal solution at $u=1$, including a polynomially parameterized family over a number field, contact of order $T\ge b$ for $P$ implies contact of order at least $T-b$ for $E$.

Here parameter content is removed only in property 2. At a nonzero endpoint it takes a nonzero rational value, so it has no effect on the endpoint factors. The height assertion is about $E$. The bound on the Mahler measure of $F$ is given in the [application](application.md).

## Flow and invariant factors

Writing $z=u/(2-u)$, the series identities $2zF'(z)+F(z)=J_0(z)$ and $2zJ_0'(z)+J_0(z)=1/(1+z)$ follow coefficient by coefficient. Therefore, on every horizontal solution,
$$
 X'=(Z-X)/b_0,\qquad Z'=((1-y)/2-Z)/b_0,\qquad K'=-(1+2y)/a.
$$
Operator (1) acts as $h(y)d/dy$. The simple zero of $h$ at $u=0$ preserves a scalar Taylor order there even under iteration. At $y=0$ the coefficient $h$ is a unit, and each ordinary derivative loses at most one row. These assertions concern exact Taylor coefficients.

There are no positive-functional-degree Darboux factors over $\mathbb C(y)$, that is, no nonconstant irreducible $H\in\mathbb C(y)[X,Z,K]$ with $H\mid DH$. Here is a proof of the needed monodromy statement for arbitrary initial coordinates. On the rational cover $r^2=u/(2-u)$ set $T=rX$, $J=rZ$. Their equations become $dT=J\,dr/r$ and $dJ=dr/(1+r^2)$. At a regular nonzero base point a loop about $i$ avoiding $0,-i$ translates $(T,J)$ by $(d,c)$ with $c=2\pi i/(2i)\ne0$. The first increment is independent of the initial $J$ because this loop has zero winding about $r=0$. A based loop about $r=0$ fixes $J$ and sends $T$ to $T+2\pi i J+d'$ for a constant $d'$. The commutator is a nonzero translation in $T$ alone. The other coordinate is a logarithm of a rational function. A small loop about a simple preimage of $64+u(1-u)=0$ fixes $T,J$ and translates $K$ by $2\pi i$. Such preimages are disjoint from the singularities of the displayed differentials, and are unramified for the map to $u$. Increments in $K$ on the other loops are constants and do not change their commutator. We have obtained three linearly independent translations. The integer span of three independent translation vectors is Zariski dense in three-space, by repeated one-variable interpolation.

If $H\mid DH$, their total degrees show $DH/H\in\mathbb C(y)$, including zero. Away from finitely many poles and zeros of the scalar coefficients, the zero set of any fiber of $H$ is invariant under continuation of solutions of this scalar linear equation. Choose the base point where the fiber has positive degree. The loops above can avoid the finitely many additional points, without changing the transformations. The nonempty proper fiber cannot be invariant under the dense group of translations. This proves the assertion. The special scalar factors from a zero of $h$ have degree zero in $X,Z,K$ and were excluded in its formulation. The sign and field conventions follow the monodromy calculation in [PR #50, continuation proof](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/continuation.md).

## Removing common factors in two polynomial rings

If an irreducible functional factor $H$ has multiplicity $r$ in $P$ over $\mathbb C(y)$, then $D^rP$ has multiplicity zero there. In fact $D(H^r S)$ is $rH^{r-1}(DH)S$ modulo $H^r$ when $H\nmid S$, and the characteristic is zero. Since $r\le b$, the gcd of $P,DP,\ldots,D^bP$ in $\mathbb C(y)[X,Z,K]$ is a unit. The same gcd remains a unit over an algebraic closure. A common geometric irreducible factor can be normalized by a leading coefficient and multiplied over its distinct conjugates to give a common factor over the base field. The same base-change observation applies to (2).

Take $Q_t=\sum_{i=0}^b t^iD^iP$. For each of the at most $b$ irreducible factors of $P$ over $\mathbb C(y)$, reduction modulo that factor leaves a nonzero polynomial in $t$ of degree at most $b$. At the endpoint apply the same argument to the at most $b$ factors of $W/J(P)$ over $\mathbb C$, first dividing every endpoint coefficient by $J(P)$. Exclude the at most $b$ zeros of any non-identically-zero coefficient of $Q_t(0)$ as well. Thus one integer $0\le t\le 2b^2+b$ gives simultaneously
$$
 \gcd(P,Q_t)=1\text{ over }\mathbb C(y),\qquad
 \gcd(W,Q_t(0))=J(P)\text{ over }\mathbb C,\qquad Q_t(0)\ne0.
$$
These gcds treat $X,Z,K$ as the polynomial variables. They do not exclude scalar parameter content. Set $Q=Q_t$.

## One bounded choice of pencil coefficients

Over an algebraically closed field $k$ of characteristic zero, let $A,B\in k[X,Z,K]$ be coprime with $B\ne0$. A general member of
$$
      cA+(c_0+c_1X+c_2Z+c_3K)B                                    \tag{3}
$$
is a nonconstant irreducible polynomial. Indeed the common zero set of this system has codimension at least two or is empty. For a line given by $X=x_0,Z=z_0$ meeting $B\ne0$, the two members $(X-x_0)B,(Z-z_0)B$ cut out that line on the same open set. Its closure is a codimension-two component of their intersection outside the zero set of the third member $B$. These hypotheses give geometric irreducibility of the general hypersurface by [Stacks Project, Lemma 37.32.3](https://stacks.math.columbia.edu/tag/0G4F). The general member is reduced at its generic point as well. On $B\ne0$ its equation after division by $B$ is $cA/B+c_0+c_1X+c_2Z+c_3K=0$. At any given point there, the three gradient equations determine $c_1,c_2,c_3$ from $c$ and the value equation then determines $c_0$. The singular incidence has dimension at most $3+1<5$, so a general coefficient vector avoids it. No component is supported on $B=0$ for $c\ne0$. This also covers constant input polynomials.

Apply (3) over $\overline{\mathbb Q(y)}$ to $(P,Q)$ and over $\mathbb C$ to $(W/J(P),Q(0)/J(P))$. Require also that the endpoint member avoid every factor of $J(P)$. No such factor divides the complete residual system. These are simultaneous nonempty Zariski-open conditions on the five coefficients; the following uniform bound justifies choosing integers of size $O_b(1)$ also as $m$ varies.

For each possible maximum degree $1\le e\le b+1$, homogenize the degree-$e$ polynomial in four homogeneous variables. Reducible forms in that projective coefficient space form a fixed Zariski-closed set over $\mathbb Q$: take the finite union of the images of the projective multiplication maps for pairs of homogeneous forms of degrees $j,e-j$, $1\le j<e$. The maps are proper. Their union has a finite system of defining equations of degrees bounded in terms of $e$ alone. On the locus of degree exactly $e$ the homogenized irreducibility agrees with affine polynomial irreducibility. At each of the two applications, one of these equations, evaluated in the five coefficients, is generically nonzero, unless the reducible locus is empty. In that case use the constant $1$. Include a nonzero highest-degree coefficient to maintain degree. Avoiding each endpoint factor of $J(P)$ costs just one nonzero linear coefficient condition, obtained in the corresponding quotient. Each coefficient condition in an extension field can be replaced by a nonzero scalar-coordinate polynomial on rational parameter tuples by expanding its finitely many coefficients in a $\mathbb Q$-basis of their span. The nonvanishing of that coordinate suffices. The product of the resulting rational polynomials has degree bounded in terms of $b$ alone. A nonzero polynomial of degree $D_0$ cannot vanish on the whole grid $\{0,\ldots,D_0\}^5$. This proves the required uniform choice.

Use those integers in (3) to define $E$. Each operation $D$ preserves functional degree, raises $y$-degree by at most three and raises coefficient height by at most a fixed constant times $1+m+3b+b$ through the first $b$ iterations. The linear multiplier introduces at most one extra functional degree. This gives the stated height and degree bounds. After taking the parameter-primitive part, absolute irreducibility in all variables follows from geometric irreducibility over $\mathbb Q(y)$ and Gauss's lemma (scalar content remains a unit after extension of the constants). The Taylor orders follow term by term from (1).
