# A slit integral and the real volume of the Taylor rows

Let $F(z)=\sum_{j\ge0}(-z)^j/(2j+1)^2$ near zero and $f(u)=F(u/(2-u))$. On its principal branch $f$ is holomorphic on $\mathbb C\setminus[2,\infty)$ and uniformly bounded there by $C=4/3$. Both boundary values on the open cut exist. These facts and the explicit boundary expressions are proved in [PR #55, uniform disk bound](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/cyclotomic.md). At $u=1$ the value is $G=L(2,\chi_{-4})$.

Fix integers $s\ge1$ and $1\le b\le s$. In the centered coefficient basis $y^iX^a$, $y=u-1$, $0\le i\le n$, $0\le a\le s$, let $A$ be the rational matrix for vanishing to order $M=\lfloor\lambda n\rfloor$ at $u=0$ of the first $b$ divided $X$ derivatives of the form along $f$. We take $1<\lambda<2$ with $b\lambda<s+1$ and $b\lambda<s+2-b$. Denote the integer kernel by $\Lambda$ and let $\det\Lambda$ mean its Euclidean covolume in its real span. Write
$$
 S_{b,c}=\sum_{i=1}^b\sum_{j=1}^c\frac1{i+j-1},\qquad c=s+1-b,\qquad
 \delta_\lambda=\lambda\log2-\lambda\log\lambda+(\lambda-1)\log(\lambda-1)
$$
and
$$
 J_\lambda=\int_0^{\lambda-1}
 [(2+2t)\log(2+2t)-t\log t-(2+t)\log(2+t)]\,dt .
$$
The convention is $0\log0=0$. We prove
$$
 \limsup_{n\to\infty}\frac{\log\det\Lambda}{n^2}
 \le 2\lambda^2 S_{b,c}+b(\delta_\lambda-J_\lambda).                   \tag{1}
$$
Here $\delta_\lambda\ge0$ by the binary entropy bound. The arithmetic term in (1) is inherited. [PR #50, Propositions 1 and 2](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/confluent.md) gives full row rank under the stated inequalities and a positive integer $D$ clearing the original full-minor denominators with $\log D\le(2\lambda^2 S_{b,c}+o(1))n^2$. The primitive exterior-power formula there gives $\det\Lambda\le D\sqrt{\det(AA^\mathsf{T})}$. Below we bound only this **real row volume**, using determinant-one row transformations. The denominator estimate always applies to the original matrix.

## Centered rows up to degree $n$

It suffices to describe one derivative block; its columns have generating functions
$$
 E(u)=(u-1)^i f(u)^d
$$
times fixed binomial factors or zero, where $0\le d\le s$. Set $a_\ell=[u^\ell]E(u)$. For $\ell>n$, Cauchy's formula and the jump $D_d(v)=f(v+i0)^d-f(v-i0)^d$ give
$$
 a_\ell=\frac{1}{2\pi i}\int_2^\infty
       (v-1)^i D_d(v) v^{-\ell-1}\,dv.                                 \tag{2}
$$
Indeed the large circle in the slit contour contributes $O_s(R^{n-\ell})$ as its radius $R$ tends to infinity for each fixed $n,\ell$. The circle at $2$ shrinks to zero by boundedness. The two banks have opposite orientations and the upper one runs from $2$ to infinity. The integral converges absolutely since $|D_d|\le2C^s$.

For the first $n+1$ new rows use the coefficients of the full order-$M$ truncation in the centered variable,
$$
 L_j=\sum_{\ell=j}^{M-1}\binom{\ell}{j}a_\ell
     =[y^j]\sum_{\ell<M}a_\ell(1+y)^\ell,\qquad 0\le j\le n.
$$
Combined with retaining the rows $a_{n+1},\ldots,a_{M-1}$, this transformation is block upper triangular with both diagonal determinants one. At $|y|\le1-1/n$, put $u=1+y$. Summing (2) for $\ell\ge M$ gives
$$
 E(u)-\sum_{\ell<M}a_\ell u^\ell=
 \frac{u^M}{2\pi i}\int_2^\infty
              \frac{(v-1)^i D_d(v)}{v^M(v-u)}\,dv .
$$
Here $|u|<2$ and the geometric expansion is absolutely integrable. For $M\ge n+2$ the absolute value of the tail is at most
$$
 \frac{nC^s2^M}{\pi}\int_1^\infty\frac{(v-1)^n}{v^M}\,dv
 =\frac{nC^s2^M}{\pi}\,
       \frac{n!\,(M-n-2)!}{(M-1)!}.
$$
We used $|v-u|\ge1/n$ on the actual cut and increased the interval after replacing $i$ by $n$, which is valid there since $v-1\ge1$. The factorial follows by substituting $1/v$. Also $|E(1+y)|\le C^s$ on this circle. Cauchy's coefficient bound multiplies the total by at most $(1-1/n)^{-n}$ for $j\le n$. Stirling's formula shows that every new low row, including its $O_s(\sqrt n)$ Euclidean column-count factor, has norm at most $\exp[(\delta_\lambda+o(1))n]$. The error is uniform in the row. For fixed $1<\lambda<2$ the condition $M\ge n+2$ holds eventually.

## The remaining rows

For an integer $k\ge0$ let $p_k(x)$ be the monic shifted Jacobi polynomial for the weight $(1-x)^{2n}$ on $[0,1]$. Its squared norm is
$$
 \int_0^1p_k(x)^2(1-x)^{2n}\,dx
 =\frac{1}{(2n+2k+1)\binom{2n+2k}{k}^2}.                               \tag{3}
$$
To check the normalization, take the $k$th derivative of $x^k(1-x)^{2n+k}$, divide it by $(1-x)^{2n}$, and multiply by $(-1)^k/[k!\binom{2n+2k}{k}]$. This gives a monic polynomial. In its integral against a polynomial of degree at most $k$, integrate by parts $k$ times. The lower derivatives of the differentiated factor vanish at both endpoints, giving zero for lower degrees, and giving the beta integral $k!(2n+k)!/(2n+2k+1)!$ divided by $\binom{2n+2k}{k}$ for the monic degree-$k$ polynomial. This is (3).

In the high rows replace $a_{n+1+k}$ by $\sum_{l=0}^k [x^l]p_k(x)\,a_{n+1+l}$. This second transformation is triangular with diagonal one. With $x=1/v$, (2) turns this row into the integral of
$$
 \frac{1}{2\pi i}\,p_k(x)x^{n-i}(1-x)^i D_d(1/x),\qquad 0<x<1/2 .
$$
Since $x\le1-x$, its absolute integral is at most $(C^s/\pi)\int_0^{1/2}|p_k(x)|(1-x)^n\,dx$. Cauchy–Schwarz and (3) bound each coefficient by
$$
 \frac{C^s}{\pi\sqrt{2n+2k+1}\binom{2n+2k}{k}}.
$$
The fixed divided-derivative binomials and the Euclidean norm over all columns cost only a polynomial in $n$.

Summing the logarithms of these bounds for $0\le k<M-n-1$ gives at most $-J_\lambda n^2+o(n^2)$, by the uniform Stirling estimate and a Riemann sum. A convenient exact expression is
$$
 J_\lambda=\lambda^2\log(2\lambda)+\log2
 -\tfrac12(\lambda-1)^2\log(\lambda-1)
 -\tfrac12(\lambda+1)^2\log(\lambda+1).
$$
Hadamard's inequality uses the product of the transformed row norms across all $b$ blocks. The product of the determinants of the transformations is exactly one, so the real row volume of $A$ is unchanged. Combining the high and low estimates with the original denominator bound proves (1).
