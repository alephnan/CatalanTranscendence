# Positive determinant and its lower bound at Catalan's constant

Let $R_{n,l}=|Q(G)|$ for the monic polynomial in [the arithmetic proof](arithmetic.md). In OpenAI's moment integral, pair the two signs of the row variable $t$ and substitute $x=t^2$, $y=s^2$. One gets the positive bimoments
$$
 M(2(a+l),2(b+l))=\frac12\int_0^1\!\int_0^1
 \frac{x^{a+l}y^{b+l-1/2}}{(1-x)^{1/2}(1-xy)}\,dx\,dy.
$$
Both indices and the shift are as in that proof. Restore the columns to increasing $b$. Two determinant integrations (expand, permute variables and antisymmetrize) and the Cauchy determinant formula give
$$
 R_{n,l}=\frac{\int_{[0,1]^{2n}} V(x)^2 V(y)^2
     \prod_i x_i^{n-1+l}(1-x_i)^{-1/2}y_i^{l-1/2}\,dx_i\,dy_i
      /\prod_{i,j}(1-x_i y_j)}
 {2^n(n!)^2 |\det(4C)|}, \tag{1}
$$
where $V$ is the ordinary Vandermonde product. For a clean justification at the corner, first truncate both variables away from 1 and the lower endpoints, then use continuity of the determinant of the converging entries and monotone convergence for the positive final integrand. The integral is strictly positive. Equation (1) proves nonvanishing at the actual $G$ for every $n,l$. The sign removed by the absolute value is $(-1)^{n(n-1)/2}$.

## A lower bound using two trial probability distributions

On $x=(1+\cos\theta)/2$, $0<\theta<\pi$, use the distributions $d\nu_a=(1+a\cos\theta)d\theta/\pi$. Take all $x_i$ independently from $\nu_1$ and all $y_j$ independently from $\nu_{1/2}$. In (1) divide the integrand by the joint density and apply $\log\mathbb E[Z]\ge\mathbb E[\log Z]$. All logarithmic integrals exist: in angle coordinates the densities are bounded, endpoint logarithms and the diagonal kernel $\log|\sin((\theta-\phi)/2)|$ are integrable, and $-\log(1-xy)\le-\log(1-x)$. The density $\nu_1$ vanishes at one endpoint and its logarithm is still integrable against that same law.

The three needed expectations are explicit:
$$
 \int\log x\,d\nu_a=-2\log2+a,\qquad
 \iint\log|x-u|\,d\nu_a(x)d\nu_a(u)=-\log4-a^2/2,
$$
$$
 \mu_j(a)=\int x^j\,d\nu_a(x)=c_j\left(1+a\frac{j}{j+1}\right).
$$
For the first two identities use the Fourier series of $\log|1-e^{i\theta}|$ with coefficients $-\cos(k\theta)/k$. It follows by taking real parts of the series for $\log(1-r e^{i\theta})$ and letting $r\uparrow1$. The logarithms converge in $L^1$ by domination for $r\ge1/2$ using $|1-r e^{i\theta}|^2=(1-r)^2+4r\sin^2(\theta/2)$. In two variables,
$\log|x-u|=-\log4-2\sum_{k\ge1}\cos(k\theta)\cos(k\phi)/k$ in the same integrated sense. The last identity follows from the constant and first cosine moments of $\cos^{2j}(\theta/2)$, or by integrating $x^j(2x-1)$ against the unmodified arcsine law.

In the cross term use the first 64 nonnegative terms of $-\log(1-xy)$. Define
$$ T=\sum_{j=1}^{64}\mu_j(1)\mu_j(1/2)/j. $$
The Gram determinant formula (1) in the [arithmetic proof](arithmetic.md) gives $-\log|\det(4C)|=n^2\log4+O(n)$. The logarithms of the density corrections and the original endpoint powers $-1/2$ have total size $O(n)$. The term $-2\log(n!)$ is $O(n\log(n+1))$. Combining the expectations, with an absolute implied constant independent of the shift, gives
$$
 \log R_{n,l}\ge n^2\left(-4\log2+\frac38+T\right)
              +nl\left(-4\log2+\frac32\right)-O(n\log(n+1)). \tag{2}
$$
The exact rational sum gives $T>0.92541$. Using $\log2<0.69315$ in (2) gives the simpler coefficients $-1.473$ and $-1.273$. The [replay](replay.py) checks the strict inequalities with rational arithmetic.

## All shifts

Since the primitive leading coefficient is $h_n$ and $P(G)=h_nQ(G)$, one always has $|P(G)|\,\|P\|_1\ge h_n^2R_{n,l}$. For $l/n\to\kappa\in[0,1]$, (7) of the arithmetic proof and (2) therefore give
$$
 \liminf\frac{\log(|P(G)|\,\|P\|_1)}{n^2}
 \ \ge\frac{32\kappa^2+8\kappa+14}{9}-1.473-1.273\kappa>0.07.
$$
Completing the square bounds the expression below by
$14/9-1.473-(1.273-8/9)^2/(4\cdot32/9)>0.07$.
For $1\le\kappa<\infty$ the lower bound is $4(2\kappa-1)-1.473-1.273\kappa$, already greater than one at 1 and increasing. In fact
$$
 \liminf\frac{\log|P(G)|}{n^2}\ge 2(2\kappa-1)-1.473-1.273\kappa
 \qquad(1\le\kappa<\infty).
$$
In particular the primitive value alone grows exponentially in $n^2$ when $\kappa\ge4/3$. For $l/n\to\infty$, (2) and the prime band $(l,2l-2)$ give $\liminf\log|P(G)|/(nl)\ge2-1.273>0$. An arbitrary shift sequence has subsequences with $l/n$ convergent in $[0,\infty]$. Applying the bounds along a subsequence approaching the score's liminf proves the uniform assertion for every sequence.

This eliminates this full mixed-moment design as a way of obtaining decay of the primitive coefficient-norm score for degree two or any higher target degree. The argument bounds neither an arbitrary signed value at a hypothetical fixed conjugate nor the score of the published Chebyshev pencil. A more effective design would have to change the moment rows, columns, or their filters beyond the simultaneous shifts covered here.
