# Resolving the individual roots in a concentration window

Use the positive measures of [PR #89, equations (1)–(3)](https://github.com/alephnan/CatalanTranscendence/blob/b441884d4bcfa520e344fdad63728950203e37c5/approaches/periods/work/PER-proposal-alephnan-20261127-triangle-spectrum/spectrum.md). The arcsine measure is denoted by $\nu$. Relative to it, the triangle measure has density
$$
F(t)=\frac{\pi}{2}\operatorname{artanh}\sqrt{1-\frac{2t}{1-\sqrt t}},
\quad 0<t<1/4.
$$
It vanishes for $1/4\le t\le1$. It is strictly decreasing on $(0,1/4)$, has $F'<0$ there, and is $O(1+|\log t|)$ on its support. Fix the matrix order $n\ge1$ throughout. Write $m=h+k$, $q=h/m$, $s=s(q)=\sqrt{q(1-q)}$ and $w=1-2q$. The estimates below are uniform when $q$ ranges over any fixed compact subinterval of $(0,1/4)$. They also hold for real $h,k$ in the same range. The arithmetic conclusions use integer $h,k$.

In the space of polynomials of degree $<n$ with inner product for the beta probability of parameters $qm+1/2,(1-q)m+1/2$, let $L$ be compressed multiplication by $F(t)$. Its $n$ eigenvalues $\lambda$ are the generalized eigenvalues of the actual triangle pencil. The monic determinant is $\prod_\lambda(X-G+\lambda)$. Let $H_j$ be the monic probabilists' Hermite polynomials, $H_0=1,H_1=Z,H_{j+1}=ZH_j-jH_{j-1}$. Each zero $z$ of $H_n$ labels a distinct eigenvalue for large $m$ in the compact interval.

**Theorem 1.** With this indexing,
$$
\lambda_z=F(q)+m^{-1/2} F'(q)s z
 +m^{-1}\left[F'(q)w\frac{2z^2+4n-1}{6}
 +\frac{F''(q)s^2}{2}(z^2+1)\right]+O(m^{-3/2}).                 \tag{1}
$$
The spacings of neighboring eigenvalues have order $m^{-1/2}$. Their ordering reverses the ordering of $z$ because $F'<0$.

**The orthogonal polynomial calculation.** Put $e=m^{-1/2}$ and $Z=(t-q)/(s e)$. The monic degree-$n$ orthogonal polynomial $Y(Z)$ satisfies the shifted Jacobi differential equation
$$
(1+e w Z/s-e^2Z^2)Y''+(-Z+e w/(2s)-e^2Z)Y'+(n+n^2e^2)Y=0.
$$
Before rescaling, the coefficient of the first derivative is $qm+1/2-(m+1)t$. The equation also follows by integration by parts with the beta weight, since its symmetric second-order operator preserves polynomial degrees and has distinct diagonal entries. With $D_nY=Y''-ZY'+nY$, one has $D_nH_j=(n-j)H_j$. Comparing coefficients at order $e$ gives
$$
Y=H_n-e\,\frac{w}{s}\left[n(n-1/2)H_{n-1}
    +\frac{n(n-1)(n-2)}3 H_{n-3}\right]+O(e^2),
$$
where absent terms are omitted. The monic triangular equations give smooth coefficient expansions to arbitrary fixed order. The zeros of the Jacobi polynomial are the eigenvalues of compressed multiplication by $Z$, by the three-term recurrence. The zeros of $H_n$ are simple. Substitution at each $z$, using $H_n'=nH_{n-1}$ and the recurrence twice, gives the corresponding eigenvalue of compressed multiplication by $t$ as
$$
q+s e z+e^2 w(2z^2+4n-1)/6+O(e^3).
$$
For $n=1,2$ the same formula follows directly. [Jacobi differential equation, DLMF Table 18.8.1](https://dlmf.nist.gov/18.8#T1) · [Jacobi matrix and its zeros, DLMF §18.2(vi)](https://dlmf.nist.gov/18.2#vi)

**Compression of the quadratic Taylor term.** If $J$ is the $n$ by $n$ compression of multiplication by $Z$, the compression of $Z^2$ is $J^2+c_n^2 E$, with $E$ the projection onto the last orthonormal polynomial. Multiplication by $Z$ can leave this space only through that last basis element. The recurrence coefficient $c_n$ tends to $\sqrt n$ with error $O(e)$. In fact the moments of $Z$ tend to the standard Gaussian moments with error $O(e)$, as verified below, so Gram–Schmidt in fixed dimension gives these assertions and convergence of the eigenprojections with the same error. At a limiting Hermite root, the squared last component of the unit eigenvector is $1/n$. The last diagonal entry of $(XI-J_{\rm Hermite})^{-1}$ is $H_{n-1}(X)/H_n(X)$. Its residue at $z$ is $1/n$. Hence the diagonal expectation of compressed $Z^2$ on this eigenvector is $z^2+1$ in the limit.

Compress the Taylor expansion of $F(q+s eZ)$ through its quadratic term. After the scalar $F(q)$ is removed, divide by $e$. The leading matrix has simple eigenvalues $F'(q)s z$, separated uniformly on the compact interval. First-order perturbation of a simple eigenvalue gives the diagonal expectation of the perturbation with an $O(e^2)$ remainder in this rescaled matrix. This follows by splitting along its normalized eigenvector and solving the complementary equation using the fixed spectral gap. Applying this to the already computed Jacobi eigenvalue plus the quadratic Taylor term proves (1).

**All fixed orders and the coefficient field.** Put $M_j=\mathbb E[(T-q)^j]$, $M_0=1$. Integration of the derivative of $t^{qm+1/2}(1-t)^{(1-q)m+1/2}(t-q)^j$ gives
$$
(m+1+j)M_{j+1}=(j+1/2)w M_j+j s^2 M_{j-1}.                     \tag{2}
$$
At $j=0$ omit the last term. For $C_j=M_j/(se)^j$ this becomes
$$
[1+(j+1)e^2]C_{j+1}=e(j+1/2)(w/s)C_j+jC_{j-1}.
$$
Thus $C_j$ is regular at $e=0$ for fixed $j$, with leading terms the standard Gaussian moments. To expand a polynomially weighted entry involving $F$, take its Taylor expansion on a fixed neighborhood of $q$. Even moments bound the integral of the absolute Taylor remainder, including any fixed polynomial in $Z$, to the stated power of $e$. Off this neighborhood the beta factor $t^{qm}(1-t)^{(1-q)m}$ has a fixed logarithmic gap below its maximum. Normalizing on a smaller neighborhood gives an exponentially small contribution also with the factor $1+|F|$, since this is integrable against $\nu$. A fixed power of $Z$ costs at most a power of $m$ there. These bounds justify truncation at any fixed order.

In the monomial basis in $Z$, use the Gram pencil for $(F(T)-F(q))/(eF'(q))$. Its leading eigenvalues are $s z$. Its entries have expansions to every fixed order in $e$ with coefficients in $\mathbb Q(\sqrt q,s)$ for algebraic $q$. Indeed $F''/F'$ is rational in $\sqrt q$ by logarithmic differentiation of the explicit $F'$ below. Further differentiation gives the same property for $F^{(j)}/F'$, $j\ge1$. The moment recursion supplies the other entries. The limiting Gram determinant is positive. At a simple root, the characteristic equation recursively determines every next coefficient by a nonzero linear equation over $\mathbb Q(\sqrt q,s,z)$. Finite-order errors transfer to the ordered eigenvalues using the uniform separation. The coefficient functions are analytic near each fixed interior $q$.

**A necessary rounded value of $h$.** Fix $0<x<1/4$, write $r=\sqrt{x}$, $s_x=\sqrt{x(1-x)}$ and $w_x=1-2x$. In a fixed neighborhood of $x$ a residual $|\lambda_z-F(x)|\le m^{-3/2}$ forces
$$
 h=mx-s_x z\sqrt m + b_z(x)+O(m^{-1/2}),\quad
 b_z(x)=\frac{w_x(z^2-4n+1)}6-\frac{s_x^2 F''(x)}{2F'(x)}.       \tag{3}
$$
First (1) and $F'(x)\ne0$ give $q=x+O(e)$. Substituting $q=x+a e+b e^2$ successively in (1) gives $a=-s_x z$ and (3). Taylor's theorem with the nonzero leading derivative justifies each inversion, including the $O(e^3)$ residual in $q$. If the residual tends to zero faster than every inverse power along a sequence, inversion repeats to any fixed order. In $v=m^{-1/2}$ the resulting formal Laurent series for $h$ starts $xv^{-2}-s_xzv^{-1}+b_z(x)$. At algebraic $x$ all its coefficients belong to the single fixed number field
$$K=\mathbb Q(\sqrt{x},s_x,z).$$
For this assertion expand the coefficient functions about $x$ before solving. After division by $F'(x)$, all ratios of derivatives of $F$, including those arising from $F'(q)/F'(x)$, belong to $\mathbb Q(\sqrt{x})$. No arithmetic assumption on $F(x)$ enters.

For later use let
$$
 b_0^{(1)}(x)=-w_x/2-s_x^2F''(x)/(2F'(x))
 =\frac{r(3r^3-4r^2+r-1)}{4(r-2)(2r-1)}.                        \tag{4}
$$
This follows by substituting $F'=-(\pi/4)(2-r)/(2r^2(1-r)\sqrt{(1-r-2r^2)/(1-r)})$ and differentiating in $x$. Thus $b_z=b_0^{(1)}+w_x(z^2-4n+4)/6$. [Order-one comparison, PR #90 at its submitted head](https://github.com/alephnan/CatalanTranscendence/blob/b37bf00c268ed0632f40b730d34f0919257468bf/approaches/periods/work/PER-proposal-alephnan-20261128-triangle-rounding/rounding.md)
