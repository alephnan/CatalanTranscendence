# The sign and the size of the specialized form

## Theorem 4 (proved here)

Let $K\ge3$ be fixed and odd. With $\alpha_N,\beta_N$ from
[the specialization (2)](target.md), every $N\ge1$ satisfies
$$
 (-1)^{N(N-1)/2}\alpha_N>0.
$$
As $N\to\infty$,
$$
 \log|\alpha_N|=-(\log 2)N^2-2N\log N+O_K(N),\qquad
 \frac{\beta_N}{\alpha_N}=\frac{\pi}{8}\log N+O_K(1).
 \tag{1}
$$
In particular $E_N(1)/\alpha_N=G+\beta_N/\alpha_N$ tends to positive
infinity. After **any** nonzero scaling of these rational coefficients
to integers $A_N,B_N$, one has
$$
 |A_N G+B_N|\ge \frac{\pi}{8}\log N-O_K(1)
 \tag{2}
$$
for large $N$. This is an obstruction to direct specialization of
this family, including primitive normalization.

## 1. The moment matrix

Use $\rho(t)=\operatorname{sech}(\pi t)$, of integral one on
$\mathbb R$. The beta integral as in [the analytic proof](proof.md)
gives $\int_{\mathbb R} e^{zt}\rho(t)\,dt=\sec(z/2)$ for
$|\Re z|<\pi$. All integrals below are on the real line unless
limits are given. By [the derivative formula (1)](target.md),
$$
 f(w)=\frac18\int e^{itw}\big(1+iS(t)\big)\rho(t)\,dt,\qquad
 S(t)=2\sum_{v>1}\nu(\{v\})\sin(2t\log v).
 \tag{3}
$$
Indeed the integrand in the original trace for $f$ uses
$\operatorname{sech}(w/2+\log v)/8$, and
$\nu-[1]$ changes sign under inversion. Thus $S$ is a real odd
finite sine sum. Both $S$ and
$$
 M_K=\sup_{t\ne0}\sqrt{t^2+1/4}\,|S(t)/t|
$$
are bounded for fixed $K$.

Set $d\sigma(t)=(1+iS(t))\rho(t)\,dt$. Multiply row and column $j$
of the specialized determinant by $j!\,i^{-j}$ for $j\ge2$.
For each entry of positive derivative order $j+k$ the result is
$- \int t^{j+k-2}d\sigma(t)/8$ by (3), since $V''=f$.
The transformed matrix is
$$
 \begin{pmatrix}
 G&-b^{\mathsf T}/8\\
 -b/8&-H/8
 \end{pmatrix},\qquad
 H_{rs}=\int t^{r+s}\,d\sigma(t),\quad b_r=\int t^{r-1}\,d\sigma(t),
 \qquad 1\le r,s\le N-1 .
 \tag{4}
$$
Here $r=j-1$ for the high rows. Write $H_0$ for the same Gram
matrix with $S=0$. It is positive definite because $\rho>0$, and
it is the Hermitian part of $H$. In particular $H$ is nonsingular.

Order the high indices with positive even degrees first, then odd.
For $m=\lfloor N/2\rfloor$ there are $N-1-m$ even indices and
$m$ odd indices. In this order write
$$
 H=\begin{pmatrix}X&iY\\ iY^{\mathsf T}&Z\end{pmatrix},
 \qquad H_0=\operatorname{diag}(X,Z),\qquad
 b=\binom{i d}{e}.
$$
All five blocks $X,Y,Z,d,e$ are real by parity. The determinant
$\det H=\det Z\det(X+YZ^{-1}Y^{\mathsf T})$ is positive.
Empty blocks have determinant one and empty quadratic forms are
zero. Undoing the row and column factors gives
$$
 \alpha_N=(-1)^{N(N-1)/2}
 \frac{\det H}{8^{N-1}\prod_{j=2}^N(j!)^2}.
 \tag{5}
$$
Taking the Schur complement in (4), using ordinary **transpose**
in the symmetric pairing, gives for $N\ge2$
$$
 \begin{aligned}
 8\frac{\beta_N}{\alpha_N}
 &=b^{\mathsf T} H^{-1}b=e^{\mathsf T}Z^{-1}e-\mathcal R_N,\\
 \mathcal R_N
 &=(d-YZ^{-1}e)^{\mathsf T}
     (X+YZ^{-1}Y^{\mathsf T})^{-1}(d-YZ^{-1}e)\ge0.
 \end{aligned}
 \tag{6}
$$

## 2. The real orthogonal polynomials

Define $P_n$ by
$$
 \mathcal P(z,t)=\sum_{n\ge0}P_n(t)z^n
   =\frac{\exp(2t\arctan z)}{\sqrt{1+z^2}}.
$$
For $z,u$ sufficiently small the exponential decay of $\rho$
permits integration of the Taylor coefficients. The transform
of $\rho$ yields
$$
 \int\mathcal P(z,t)\mathcal P(u,t)\rho(t)\,dt=\frac1{1-zu},
 \quad
 \int e^{ixt}\mathcal P(z,t)\rho(t)\,dt=
 \frac{\operatorname{sech}(x/2)}{1-iz\tanh(x/2)}
 \quad (x\in\mathbb R).
 \tag{7}
$$
Thus $P_n$ are orthonormal, of parity $n$ and leading coefficient
$2^n/n!$. Differentiating the generating function gives
$$
 2tP_n=(n+1)P_{n+1}+nP_{n-1},\qquad P_0=1,\quad P_1=2t .
 \tag{8}
$$

For the determinant in (5) one has
$$
 1\le\frac{\det H}{\det H_0}\le(1+\|S\|_\infty^2)^{(N-1)/2}.
$$
Indeed $H_0^{-1/2}H H_0^{-1/2}=I+iT$ with $T$ real symmetric
of norm at most $\|S\|_\infty$, by its integral quadratic form.
On degrees $0,\ldots,N-1$ the ordinary real Gram determinant
for $\rho$ is $\prod_{j=0}^{N-1}(j!/2^j)^2$ by the leading
coefficients. Its principal cofactor $\det H_0$ is this determinant
times $\sum_{j<N}P_j(0)^2$, the $(0,0)$ entry of the inverse.
Indeed if $C$ is the coefficient matrix of the orthonormal
polynomials in increasing powers, the inverse is $C^{\mathsf T}C$.
The sum is between 1 and $N$ by
$\mathcal P(z,0)=(1+z^2)^{-1/2}$. In (5) this gives
$$
 \log|\alpha_N|=-N(N-1)\log2-2\log(N!)+O_K(N),
$$
the first asymptotic in (1).

## 3. The growing term and the bounded correction

In the odd polynomials of degree at most $2m-1$ take the vector
representing $Q\mapsto\int Q(t)\rho(t)\,dt/t$ for the real
$\rho$ inner product. This functional is well defined on that
space because $Q(0)=0$. Its vector has monomial coefficients
$Z^{-1}e$. In the orthonormal basis it is
$$
 P(t)=\sum_{\ell=0}^{m-1} a_\ell P_{2\ell+1}(t),\qquad
 a_\ell=\int \frac{P_{2\ell+1}(t)}t\,\rho(t)\,dt
       =2(-1)^\ell\prod_{j=1}^{\ell}\frac{2j}{2j+1}.
 \tag{9}
$$
Indeed $a_0=2$ and integrating (8) divided by $t$ for $n=2\ell>0$
yields the recursion since $\int P_{2\ell}\rho=0$.
As $a_\ell=2(-1)^\ell 4^\ell(\ell!)^2/(2\ell+1)!$,
Stirling's formula gives $a_\ell^2=\pi/\ell+O(\ell^{-2})$
for $\ell\ge1$. Hence
$$
 e^{\mathsf T}Z^{-1}e=\sum_{\ell<m} a_\ell^2
  =\pi\log N+O(1),\qquad tP(t)=1+m a_{m-1}P_{2m}(t).
 \tag{10}
$$
The second identity follows by (8), since the inner even degrees
cancel. Both statements use $m=N/2$ for even $N$ and
$m=(N-1)/2$ for odd $N$.

To estimate $\mathcal R_N$, observe that $d-YZ^{-1}e$ pairs the
positive even monomials with $S(t)(1/t-P(t))$ under $\rho$.
Since $X+YZ^{-1}Y^{\mathsf T}\ge X$, the quadratic form in
(6) is at most the squared norm of the orthogonal projection of
this function onto those monomials' span. Thus
$$
 0\le\mathcal R_N\le
 \int |S(t)(1/t-P(t))|^2\rho(t)\,dt
 \le M_K^2 m^2 a_{m-1}^2
       \int\frac{P_{2m}(t)^2}{t^2+1/4}\rho(t)\,dt .
 \tag{11}
$$
The apparent singularity is removable since $S(0)=0$.

For each $n\ge0$ the last type of integral has a direct bound.
Orthogonality permits replacing one $P_n(t)$ by $P_n(-i/2)$
in $\int P_n(t)^2\rho(t)\,dt/(1/2-it)$ because the difference
quotient is a polynomial of degree below $n$. By the generating
function $P_n(-i/2)=(-i)^n$. Using the Laplace integral of
$1/(1/2-it)$ and (7) gives
$$
 \begin{aligned}
 \int\frac{P_n(t)^2}{1/2-it}\rho(t)\,dt
 &=\int_0^\infty e^{-x/2}\operatorname{sech}(x/2)\tanh^n(x/2)\,dx\\
 &=2\int_0^1\frac{u^n}{1+u}\,du\le\frac{2}{n+1}.
 \end{aligned}
$$
The integrals interchange by absolute integrability.
Taking real parts bounds the integral with denominator $t^2+1/4$
by $4/(n+1)$. Thus (11) gives
$\mathcal R_N\le 4M_K^2 m^2 a_{m-1}^2/(2m+1)=O_K(1)$.
Equations (6) and (10) prove (1). Finally every nonzero integer
scaling has $|A_N|\ge1$ by (5), which proves (2).

## 4. A range of varying delays

**Corollary.** Suppose the odd integers $K=K(N)\ge3$ satisfy
$K=o(\log\log N)$. Then
$$
 \frac{\beta_N}{\alpha_N}=(\pi/8+o(1))\log N .
$$
In particular the absolute values after integer scaling still tend
to infinity.

Indeed [the total variation estimate](inputs.md) and the common
support $1/\Lambda\le v\le\Lambda$ imply $M_K\le C^K$ after an
absolute increase of $C$. Use $|\sin(2t\log v)|\le2|t|\log\Lambda$
when $|t|\le1$ and the bound 1 otherwise. Thus (11) gives
$\mathcal R_N\le O(1) C^{2K}=o(\log N)$, while the growing term
in (10) is independent of $K$. This estimate concerns the ratio.
The limit of the joint denominator at the origin in
[Theorem 1](proof.md) fixes $K$ before letting the prefix grow.
