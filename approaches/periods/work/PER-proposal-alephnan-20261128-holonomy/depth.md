# How many powers of the logarithm can a polynomial cancel?

Use the functions, normalization and path in [the monodromy proof](monodromy.md). Put \(X=(A,A')\), \(Y=(B,B')\), \(Z=Y+gX=(H,H')\), and \(\Delta=X_0Y_1-X_1Y_0\). Take a coefficient field \(K\subset\mathbb C\). For a nonzero homogeneous polynomial \(P\in K(w)[X_0,X_1,Y_0,Y_1]\) of total degree \(D\), define its **logarithmic depth** at zero as the degree in the winding number \(n\) of the continued germ \(T_0^nP\). Around zero \(A\) is a holomorphic function plus \(-2C\log w/\pi\), and \(H,C\) are holomorphic. This makes the definition equivalently the highest power of \(\log w\) with nonzero meromorphic coefficient. Lemma 2 makes the four input functions algebraically independent, so a nonzero formal polynomial gives a nonzero germ. The coefficients in \(K(w)\) can have poles at the cusp.

Write \(e=[K(g):K]\), with \(e=\infty\) for \(g\) transcendental over \(K\). Let \(V_{D,m}\) be the \(K(w)\)-space of degree-\(D\) forms of depth at most \(D-m\), including zero. Here \(0\le m\le D\), and we set \(V_{D,D+1}=0\).

**Theorem 4.** For every such \(D,m\),
\[
 \dim V_{D,m}=
 \sum_{j=0}^{\lfloor D/2\rfloor}(k_j+1)
          \max(0,k_j+1-e\,\max(m-j,0)),\qquad k_j=D-2j .              \tag{4}
\]
When \(e=\infty\), a term is zero if \(j<m\) and equals \((k_j+1)^2\) otherwise. In that case \(V_{D,m}\) consists exactly of the multiples of \(\Delta^m\) of degree \(D\).

Over any field \(K\) omitting \(G\), the minimum possible depth is **\(\lceil D/2\rceil\)**. The form \(\Delta^{\lfloor D/2\rfloor}X_0^{D\bmod2}\) attains it. For even degree \(2r>0\), the dimension of the extremal space is \((r+1)^2\) if \(e=2\) and is 1 if \(e\ge3\) or \(e=\infty\). In the latter cases its generator is \(\Delta^r\). In particular the actual irrationality of \(G\) makes the lower bound unconditional at \(K=\mathbb Q\). Classifying which of the two even-degree dimensions occurs over \(\mathbb Q\) still requires deciding whether \(G\) is quadratic.

### Connecting logarithmic depth to vanishing conditions

In the coordinates \(X,Z\), a loop changes \(X\) to \(X-4in(C,C')\) and fixes \(Z\). If the highest degree in \(X\) of \(P(X,Z-gX)\) is \(k\), the coefficient of \(n^k\) is its top \(X\)-homogeneous piece evaluated at \(-4i(C,C')\) and \(Z\). These two pairs are algebraically independent by Lemma 2. Therefore the depth is exactly \(k\). By homogeneity, the requirement \(k\le D-m\) means that every term has \(Z\)-degree at least \(m\), or equivalently
\[
           P\in (Y_0+gX_0,\ Y_1+gX_1)^m.                              \tag{5}
\]
Over a splitting field, rationality of the coefficients imposes (5) for each conjugate of \(g\) over \(K\). If \(g\) is transcendental, the coefficient equations polynomial in \(g\) vanish identically, imposing (5) for every finite slope. In geometric language these are vanishing orders along lines of one ruling of the smooth quadric \(\Delta=0\) in projective three-space. The computation below uses an explicit polynomial restriction and works over the given field.

### Restriction to the determinant quadric

Restrict a form to rank-one matrices by \(X=a v,\ Y=b v\), with \(v=(v_0,v_1)\). Its restriction has bidegree \((D,D)\) in \((a,b)\) and \(v\). The kernel of restriction is \((\Delta)\): on \(X_0\ne0\) the equation determines \(Y_1=X_1Y_0/X_0\), and the irreducible \(\Delta\) cannot divide \(X_0\). For finite \(e\) let
\[
 M(a,b)=\prod_{\gamma}(b+\gamma a)\in K[a,b],
\]
the product over the distinct conjugates of \(g\). For a form in \(V_{D,m}\) its restriction is divisible by \(M(a,b)^m\), by (5). Hence the restriction contributes at most \((D+1)\max(0,D-em+1)\) dimensions.

Every one of these restrictions has a lift. By linearity take \(S(v)M(a,b)^m a^j b^\ell\), where \(S\) has degree \(D\) and \(em+j+\ell=D\). Polarize \(S\) to a symmetric \(D\)-linear form with diagonal \(S\), possible in characteristic zero. Use as arguments \(m\) copies of each vector \(Y+\gamma X\), then \(j\) copies of \(X\) and \(\ell\) of \(Y\). The result has coefficients in \(K(w)\) by symmetry in the conjugates. It belongs to every ideal power in (5) and has the prescribed restriction. This proves surjectivity onto the stated subspace. For \(e=\infty,\ m>0\), restriction vanishes identically because of infinitely many distinct linear factors. For \(m=0\) every bidegree \((D,D)\) restriction is attained by the same polarization with \(j+\ell=D\).

In the kernel, division by \(\Delta\) reduces \(D\) by 2 and the required order at each line by 1 down to zero. Indeed at the slope \(\gamma\), writing \(Z=Y+\gamma X\) gives \(\Delta=X_0 Z_1-X_1 Z_0\), homogeneous of exact \(Z\)-degree one. Multiplication by it increases the lowest \(Z\)-degree by exactly one since the associated polynomial ring is a domain. We have proved the restriction dimension plus the kernel dimension \(\dim V_{D-2,\max(m-1,0)}\), with the kernel zero if \(D<2\). Iteration gives (4). It also gives the pure divisibility assertion for infinitely many slopes. This use of thickened lines is related to the ideal-theoretic setting studied by Guardo, Harbourne and Van Tuyl. The restriction proof here is self-contained. [Guardo, Harbourne and Van Tuyl, *Fat lines in \(\mathbb P^3\)*](https://doi.org/10.1016/j.jalgebra.2013.05.028)

For the sharp bound, when \(e\ge2\), choose any two distinct slopes. Their two-dimensional planes in the four-dimensional variable space are complementary. In coordinates given by their two pairs of defining linear forms, membership in both \(m\)th powers requires total degree at least \(2m\). The displayed Wronskian form attains equality in the resulting depth estimate, also for odd \(D\). Substituting \(D=2r,\ m=r\) into (4) gives the two dimensions in the theorem.

### Norms and the extremal Wronskian

If derivatives are omitted and \(P=P(X_0,Y_0)\), write \(p(y)=P(1,y)\). Its depth is \(D-\operatorname{ord}_{-g}p\). In particular for a hypothetical real \(G\) of degree \(e\ge2\) over \(K\), the ordinary functional norm
\[
            \prod_\gamma (B+\gamma A)
\]
has degree \(e\), depth \(e-1\), and a surviving logarithm even for \(e=2\). Among all binary forms of degree \(D\) the minimum depth is \(D-\lfloor D/e\rfloor\) for finite \(e\), attained using the corresponding homogenized minimal polynomial to that power and a suitable power of \(X_0\). For transcendental \(g\) it is \(D\). These are products of analytic functions before coefficient extraction. The coefficientwise norms of #36 obey a different arithmetic estimate.

The extremal \(\Delta=AB'-A'B\) is an explicit positive-depth check on the analytic conclusion. Let \(p(w)=(1-w^2)/w\). From (1), (2) and the ODE,
\[
 (p\Delta)'=-\frac{A}{4w},\qquad
  \lim_{w\to0^+}p(w)\Delta(w)=\frac{2\kappa}{\pi}=\frac{\pi}{8}.       \tag{6}
\]
Indeed \(\Delta=\kappa(AC'-A'C)+AD'-A'D\), where \(D=-w^2/4+O(w^4)\) and \(A=O(w|\log w|)\). Under \(T_0\) the increment of \(\Delta\) is \(-4i(CH'-C'H)=-4i(CD'-C'D)=i w^2+O(w^4)\). Thus this rational-coefficient germ has a finite, transcendental scaled boundary value while retaining logarithmic monodromy. A finite limit at zero is insufficient for the common analytic continuation used in the descent theorem.
