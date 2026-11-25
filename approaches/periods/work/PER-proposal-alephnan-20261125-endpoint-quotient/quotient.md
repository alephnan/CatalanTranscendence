# The real and rational endpoint quotient has only one exponential direction

Write \(F(z)=\sum_{k\ge0}(-z)^k/(2k+1)^2\), \(f(u)=F(u/(2-u))\), \(G=f(1)\) and \(y=u-1\). Fix integers \(1\le M\le n\) and \(m\ge0\). Among bivariate polynomials \(P(y,X)\) of bidegree at most \((n,m)\) impose the exact rational equations
\[
 P(u-1,f(u))=O(u^M),\qquad P(0,X)=W(X).
\]
Let \(q(W)\) be the least Euclidean norm of the full centered coefficient vector of \(P\). Write \(w\) for the ascending coefficients of \(W\), including zeros up to degree \(m\), and put
\[
 C_W=\sum_{a=0}^m |w_a|(4/3)^a,\qquad
 K_{n,M}=\frac{\sqrt{(n-M)!(n+M)!}}{n!}.
\]
Every real endpoint is feasible since \((1+y)^MW(X)\) is a lift. The equations have rational coefficients, so the Euclidean minimizer of any rational endpoint is rational, by orthogonal projection or the normal equations. Integral lifts exist for every integral endpoint by the same scalar construction. Their least Euclidean norm can be much larger.

**Theorem 1.** For every real \(W\),
\[
 \|w\|_2\le q(W)\le \|w\|_2+\sqrt2\,C_W+
 K_{n,M}\bigl(|W(G)|+2^{1-M}C_W\bigr).                                      \tag{1}
\]
Suppose \(n\to\infty,\ M=o(n),\ R=M^2/n\to\infty,\ m=o(R)\). Then uniformly in \(W\)
\[
 e^{-o(R)}\max(\|w\|_2,e^{R/2}|W(G)|)
 \ \le q(W)\le\
 e^{o(R)}\max(\|w\|_2,e^{R/2}|W(G)|).                                      \tag{2}
\]
Thus an exact rational lift of an integral endpoint with \(\log^+ \|w\|_2=o(R)\) has logarithmic size \(o(R)\) precisely when \( |W(G)|\le e^{-R/2+o(R)}\), interpreting zero in this upper bound. This statement concerns the archimedean size of rational coefficients. The height of their common denominator is a separate quantity.

**Proof.** In the disk \(|u|<2\), the principal branch satisfies \(|f(u)|\le4/3\), since the disk is contained in the slit plane \(\mathbb C\setminus[2,\infty)\). Let \(b_t=2^t[u^t]W(f(u))\). The mean-square formula on circles inside \(|u|=2\), followed by its radial limit, gives \(\sum_{t\ge0}|b_t|^2\le C_W^2\). The ordinary truncated Taylor polynomial, converted exactly to the centered basis, is
\[
 S(y)=\sum_{0\le t<M} b_t\,2^{-t}(1+y)^t .
\]
The nonnegative matrix \(K_{it}=2^{-t}\binom ti\), with zero for \(i>t\), has every column sum 1 and every row sum at most 2, since \(\sum_{t\ge i}\binom ti 2^{-t}=2\). Weighted Cauchy–Schwarz in each row and summation over \(i\) give \(\|S\|_2\le\sqrt2\, C_W\). Also \(|S(0)-W(G)|\le 2^{1-M}C_W\) by the geometric tail and \(|b_t|\le C_W\).

There is a rational scalar polynomial \(B\) of degree at most \(n\) with \(B(0)=1\), \((1+y)^M\mid B\) and \(\|B\|_2=K_{n,M}\). This is the exact scalar Gram minimizer in PR #50, equation (9). Now use
\[
 P(y,X)=W(X)-S(y)+S(0)B(y).
\]
Its Taylor contact follows term by term from the interpolation and scalar root. Its endpoint is exactly \(W\), giving (1) by the triangle inequality. For \(M=o(n)\), taking logarithms of the scalar factorial product gives \(\log K_{n,M}=(1+O(M/n))R/2\). The product \(2^{1-M}K_{n,M}\) is bounded eventually since \(R=o(M)\). Finally \(C_W\le\sqrt{m+1}(4/3)^m\|w\|_2\). This gives the upper half of (2). For the lower half, apply PR #59's sparse transfer (2) to each admissible \(P\) with centered height bounded by its Euclidean norm. The transfer factor is \(\exp[-R/2+o(R)]\) when \(m=o(R)\), uniformly even if \(R=o(\log n)\). The lower comparison with \(\|w\|_2\) is exact. [PR #50, scalar minimizer (9)](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/scalar.md) · [PR #55, uniform principal-branch bound](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/cyclotomic.md) · [PR #59, sparse transfer (2)](https://github.com/alephnan/CatalanTranscendence/blob/18a70ba4ff7777011e41a6f7c4ba28c7d8f83e29/approaches/periods/work/PER-proposal-alephnan-20261125-short-lifts/transfer.md)

**Corollary 2.** The positive definite rational matrix \(Q\) defined by \(q(W)^2=w^\mathsf T Qw\) has only one eigenvalue on the exponential scale. Under the hypotheses of (2), its largest eigenvalue is \(\exp(R+o(R))\), and every other eigenvalue lies in \([1,\exp(o(R))]\). Its top unit eigendirection makes an angle with
\[
 v=(1,G,\ldots,G^m)
\]
whose sine is at most \(\exp(-R/2+o(R))\). If \(m=0\) this angle is zero and there are no further eigenvalues.

Indeed \(1\le\|v\|_2\le(1-G^2)^{-1/2}\). Testing (2) on \(v/\|v\|_2\) and on all unit vectors gives the largest eigenvalue. On \(v^\perp\) formula (1) gives \(q(W)\le e^{o(R)}\|w\|_2\). The variational characterization of eigenvalues gives the remaining bounds. For a top eigenvector \(e\) and a unit vector \(w\perp v\), one has \(\sqrt{\lambda_{\max}}|\langle e,w\rangle|\le q(W)\). Taking the supremum gives the angle bound.

For exact computation let \(B\) be the matrix of the first \(M\) Taylor coefficients of the endpoint monomials \(X^a\). Let \(C\) contain the same rows for all remaining monomials \(y^iX^a,\ 1\le i\le n\). The scalar columns \(y,\ldots,y^M\) have rank \(M\) since \(y\) is a unit in \(\mathbb Q[u]/u^M\). Least-squares solution of \(Cz=-Bw\) gives
\[
 Q=I+B^\mathsf T(CC^\mathsf T)^{-1}B.                                      \tag{3}
\]
Equation (3) constructs \(Q\) from rational Taylor data alone. Neither the rational minimizer nor its top spectral direction provides integral height control for a prescribed short lift. The [integral height theorem](integer-layers.md) quantifies this obstruction for a class of mixed lifts.

## The exact integral problem in the unrestricted support

There is also a finite, arithmetic description of the remaining distance for each integral endpoint. Let \(K_0\) be the lattice of integral matched forms with zero endpoint, with the Euclidean metric on centered coefficients. It equals \(y\) times the integral matching lattice at parameter degree \(n-1\): \(y=u-1\) is a unit at the Taylor point. It spans the real kernel with zero endpoint because the equations are rational. Write \(K_0^*\) for its Euclidean dual in that span. Let \(U(w)\) be the rational least-norm lift and \(V(w)=(1+y)^M W(X)\) the explicit integral lift. Then
\[
 \xi(w)=V(w)-U(w)\pmod{K_0}\ \in K_0^*/K_0
\]
defines a homomorphism from \(\mathbb Z^{m+1}\) to a finite abelian group. It is independent of the chosen integral lift. To see membership in the dual, \(U(w)\) is orthogonal to the real kernel with zero endpoint, and \(V(w)\) has integral inner product with every vector in \(K_0\). Rationality of the kernel gives an integral full lattice and hence a finite discriminant group.

With \(\operatorname{dist}(\xi,0)\) denoting the least Euclidean norm of a representative of the indicated coset, the exact minimum over *integral* lifts has square
\[
       w^\mathsf T Qw+\operatorname{dist}(\xi(w),0)^2.                      \tag{4}
\]
Indeed all integral lifts have the form \(V(w)+k\), \(k\in K_0\), and the rational component \(U(w)\) is orthogonal to each representative \(V(w)-U(w)+k\). The induced discriminant pairing on this image is also explicit:
\[
 \langle \xi(w),\xi(v)\rangle\equiv -w^\mathsf T Qv\pmod{\mathbb Z}.
\]
This follows by expanding \(\langle V(w),V(v)\rangle\) and removing its integral value. A nonzero fractional pairing certifies that the rational minimum is unattainable integrally. A zero self-pairing alone does not imply that the coset vanishes, and the group order alone gives no small representative. Controlling the distance **in the needed cosets** remains an arithmetic obligation for the unrestricted lifting criterion. This accounts for height even when the full integral projection has index one.

For \(M=1\) the image and distance can be read off without lattice reduction. Put \(D_0=n(m+1)\), \(s_0=\sum_a w_a\), and let \(b\in\{0,\ldots,D_0-1\}\) be its residue. After changing signs the tail coordinates must sum to \(s_0\). The rational minimum has every signed coordinate equal to \(s_0/D_0\). The best integer coordinates equal its floor or ceiling in the counts that sum to \(s_0\); any pair differing by at least two could otherwise be moved one unit closer. Thus \(Q=I+\boldsymbol1\boldsymbol1^\mathsf T/D_0\), the image is cyclic of order \(D_0\), and the added square distance in (4) is \(b(D_0-b)/D_0\). At \(n=m=M=1,\ W=1\) the rational squared norm is \(3/2\) and the integral squared norm is \(2\).
