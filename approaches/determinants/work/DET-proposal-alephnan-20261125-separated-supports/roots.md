# A rational polynomial with simple roots below Catalan's constant

Let
\[
 d\mu(t)=\frac{-\log t}{4\sqrt t}\,dt,\qquad
 d\nu(t)=\frac{d\mu(t)}{1+t}\qquad(0<t<1).
\]
Integration gives $\mu_k=\int t^k\,d\mu=(2k+1)^{-2}$.
The finite geometric expansion of $(1+t)^{-1}$ and the bound
$\mu_k\to0$ give $\nu_0=G=\beta(2)$ for the primitive odd character
modulo four. Define $U_0(X)=X$ and $U_{k+1}(X)=\mu_k-U_k(X)$.
Then $U_k(G)=\int t^k\,d\nu$ and $[X]U_k=(-1)^k$.

Fix $r\ge1$, rational $c_i,s_i$ with $s_i>0$, and positive even
integers $n_i$. Write $N=\sum_i n_i$. Require
\[
 I_i=[c_i,c_i+s_i],\qquad
 p_r<\cdots<p_1<c_1<c_1+s_1<c_2<\cdots<c_r+s_r,\qquad p_i=c_i-s_i .
\]
Here consecutive $I_i$ are strictly disjoint for every $i$. Let
$\nu_i$ be the image of $\nu$ under $x=c_i+s_it$. For $h\in\mathbb Q[x]$ put
\[
 L_{i,X}(h)=Xh(p_i)+\int_0^1
          \frac{h(c_i+s_it)-h(p_i)}{1+t}\,d\mu(t).
\]
Its second term is rational by division in $\mathbb Q[t]$.
At $X=G$ this is integration against $\nu_i$. Set
\[
 M(X)_{(i,k),l}=L_{i,X}(x^{k+l}),\quad 0\le k<n_i,\quad 0\le l<N,
 \qquad D(X)=\det M(X).
\]
Rows are ordered by increasing $i$, then $k$. Define
$U_{(b,k),i}=\mathbf1_{b=i}p_i^k$ and $V_{l,i}=p_i^l$. Thus
$M(X)=M(G)+(X-G)UV^\top$.

**Theorem 1 (proved here).** The polynomial $D\in\mathbb Q[X]$ has degree
$r$, has positive leading coefficient, and has $r$ distinct real roots
strictly below $G$. In particular, $D(G)>0$.

**Proof.** Use $\Delta(y)=\prod_{a<b}(y_b-y_a)$. For configurations
$y_{i,1}<\cdots<y_{i,n_i}$ in the interior of $I_i$, set
\[
 W(y)=\prod_i\Delta(y_i)^2\prod_{i<j}\prod_{a,b}(y_{j,b}-y_{i,a}).
\]
Expanding the determinant of the moments by multilinearity and
antisymmetrizing within each block proves that $\det M(G)$ equals the
integral of $W$ over these ordered configurations with product measure
$\prod_{i,a}d\nu_i(y_{i,a})$. A determinant in the local row monomials
supplies $\prod_i\Delta(y_i)$, and the determinant in all the column
monomials supplies the remaining global Vandermonde. This also proves the
formula for finite signed measures, with the ordered simplex replaced by
the full box divided by $\prod n_i!$. For ordinary positive measures here
the integral is strictly positive. This is the disjoint-support
(Angelesco) moment-determinant identity.

Let $K=V^\top M(G)^{-1}U$. We prove that every minor of $K$ is positive.
Choose rows $A=\{a_1<\cdots<a_h\}$ and columns
$B=\{b_1<\cdots<b_h\}$. The coefficient of $\prod_{\ell=1}^h z_\ell$ in
\[
 \det\left(M(G)+\sum_{\ell=1}^h z_\ell U_{b_\ell} V_{a_\ell}^\top\right)
\]
is $\det M(G)\,\det K[A,B]$ by the matrix determinant lemma.
Here $U_b,V_a$ denote columns. In the integral expansion the coefficient
forces one marked sample in each block $b_\ell$. It has local coordinate
$p_{b_\ell}$ in the row monomials and global coordinate $p_{a_\ell}$ in
the column monomials. This is the same multilinear expansion on pairs of
coordinates $(x,x)$ for ordinary samples and $(p_b,p_a)$ for the mark.
Each ordinary block now has $m_i=n_i-\mathbf1_{i\in B}$ remaining samples.
Order the ordinary samples by block and increasing value and place all
marks at the very end in increasing $b_\ell$ order. This simultaneous
permutation of columns in the two determinants has sign $+1$ in their
product.

To assemble the local block determinant, a mark in block $b$ crosses
$\sum_{j>b}m_j$ ordinary samples. Its coordinate is below all $m_b$
ordinary coordinates in its own block. The local sign is therefore
$(-1)^{\sum_{b\in B}\sum_{j\ge b}m_j}$. The global Vandermonde contributes
$(-1)^{h(N-h)+\binom h2}$ since every mark is left of every ordinary
sample and its coordinates $p_{a_\ell}$ decrease. Evenness of all $n_i$
gives
\[
 \sum_{b\in B}\sum_{j\ge b}m_j
 \equiv h+\binom h2\equiv h(N-h)+\binom h2 \pmod 2.
\]
Thus the integrand is positive on the ordered interiors, including for
nonprincipal minors. These interiors have positive product measure.
Consequently $\det K[A,B]>0$.

For completeness, order the complex eigenvalues of $K$ by decreasing
modulus. Its $h$th compound matrix has all entries positive, and its
eigenvalues are all products of $h$ eigenvalues of $K$, with algebraic
multiplicities. The latter fact follows by triangularizing $K$ over
$\mathbb C$. Perron–Frobenius for positive matrices gives a positive
algebraically simple spectral radius and strict dominance over every
other eigenvalue. At every $h<r$ this forces a strict gap between the
moduli at indices $h$ and $h+1$, since a tie generates another product of
the same modulus counting multiplicity. Each initial product is positive,
including $h=r$ by $\det K>0$. Consecutive products now give distinct
positive eigenvalues $\lambda_1,\ldots,\lambda_r$. Finally
\[
 D(X)=D(G)\det(I+(X-G)K)=D(G)\prod_j(1+(X-G)\lambda_j).
\]
This proves every assertion. $\square$

The ordered-simplex integral follows by expansion above and is also the
standard density in Kuijlaars, *Multiple orthogonal polynomial ensembles*
(2010), section 4, equations (4.4)–(4.8). Strict positivity of the
off-principal minors uses the two different coordinates assigned to a mark.
[Primary source](https://arxiv.org/abs/0902.1058)
