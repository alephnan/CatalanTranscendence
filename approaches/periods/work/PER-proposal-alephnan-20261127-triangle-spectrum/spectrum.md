# Location of the roots of the triangle pencil

Let $\Delta=\{x,y\ge0:x+y\le1\}$, let $\mu$ be the image of $dx\,dy/(1-x^2-y^2)$ under $t=(2xy)^2$, and let $\nu$ be the arcsine probability measure $dt/(\pi\sqrt{t(1-t)})$ on $[0,1]$. The mass of $\mu$ is $G=L(2,\chi_{-4})$ and its support is $[0,1/4]$. In the rational moment pencil $L_j(X)=a_j+b_jX$ of PR #12, $L_j(G)=\int t^j\,d\mu$ and $b_j=\int t^j\,d\nu$. Both measures give positive mass to every interval inside their supports. [Moment identities and recurrence, §§1–2](../PER-proposal-alephnan-20261122-triangle-hankel/proof.md)

For integers $n\ge1$, $h,k\ge0$, use the weight $w=t^h(1-t)^k$. Write $U,V$ for the Gram matrices of $1,t,\ldots,t^{n-1}$ for $w\,d\mu,w\,d\nu$. Both are positive definite. The determinant from #12 is $\det(U+(X-G)V)$. Its leading coefficient is $\det V$. Its monic normalization $M\in\mathbb Q[X]$ and positive-leading primitive normalization $P=AM\in\mathbb Z[X]$ therefore satisfy

$$
M(X)=\prod_{i=1}^n(X-G+\lambda_i),\qquad
0<\lambda_1\le\cdots\le\lambda_n,\qquad
A=\operatorname{lcm}_{0\le j\le n}\operatorname{den}([X^j]M).
\tag{1}
$$

Here the $\lambda_i$ are the eigenvalues of $V^{-1/2}UV^{-1/2}$. Their extrema are the minimum and maximum, over nonzero real $f$ of degree less than $n$, of $\int f^2w\,d\mu/\int f^2w\,d\nu$. All logarithms are natural.

## 1. The exact density

Set $s=2xy$ and $r=x^2+y^2$. Each interior point $0<s<1/2$, $s<r<1-s$ has two preimages, interchanged by $x\leftrightarrow y$. The absolute Jacobian of $(x,y)\mapsto(r,s)$ is $4\sqrt{r^2-s^2}$. As $t=s^2$, the density relative to $\nu$ is

$$
F(t)=\frac{\pi\sqrt{1-s^2}}4\int_s^{1-s}
  \frac{dr}{(1-r)\sqrt{r^2-s^2}}
 =\frac\pi2\operatorname{artanh}\sqrt{1-\frac{2t}{1-\sqrt t}}
 \quad(0<t<1/4).
\tag{2}
$$

Indeed $z=\sqrt{(r-s)/(r+s)}$ changes the integral to $\int_0^{\sqrt{1-2s}}2\,dz/[1-s-(1+s)z^2]$. Extend $F$ by zero on $[1/4,1]$. It decreases strictly from infinity to zero on $(0,1/4]$ and is continuous on $(0,1]$. Neither measure has an endpoint atom. Writing $v=\sqrt{1-2t/(1-\sqrt t)}$, the logarithm in (2) gives

$$
\frac{\pi}{4}\log\frac1{4t}\ \le F(t)\le\
\frac{\pi}{4}\log\frac2t,\qquad 0<t\le1.                 \tag{3}
$$

On $0<t<1/4$ the correction to $(\pi/4)\log(1/t)$ is $(\pi/4)\log((1+v)^2(1-\sqrt t)/2)$, whose argument lies between $1/4$ and $2$. On $[1/4,1]$ both inequalities follow directly from $F=0$.

## 2. When the factor $(1-t)^k$ dominates

**Theorem 1.** Put $N=h+n$, $R=1+k/N$ and $\bar\lambda=n^{-1}\sum_i\lambda_i$. At all indices,

$$
\frac{\pi}{4}\log(R/16)\le\lambda_1\le\bar\lambda
 \le\frac{\pi}{4}\big(\log(8R)+3\big).                   \tag{4}
$$

Consequently every root tends uniformly to $-\infty$ along a sequence precisely when $k/(h+n)\to\infty$. Along such sequences, for every nonempty fixed compact $K\subset\mathbb C$,

$$
 |M(z)|^{1/n}=\frac{\pi}{4}\log R+O_K(1)\qquad(z\in K). \tag{5}
$$

The same estimate for $|P(z)|^{1/n}/A^{1/n}$ retains the primitive normalization. It applies simultaneously to every conjugate in any fixed number field orbit.

**Lower bound.** Put $a=h+1/2$, $b=k+1/2$, $S=a+b$, $d=n-1$. For the probability measure proportional to $f^2w\,d\nu$ write $m=\mathbb E[t]$. On polynomials of degree at most $d$ the operator
$\mathcal L f=-t(1-t)f''-(a-St)f'$ is self-adjoint for $w\,d\nu$. Integration by parts gives its energy $\int t(1-t)(f')^2w\,d\nu$, since $t^a(1-t)^b$ vanishes at both endpoints. Its triangular action on monomials has diagonal $j(S+j-1)$, $0\le j\le d$. Thus the energy is at most $D\int f^2w\,d\nu$ with $D=d(S+d-1)$. This also proves the bound for $d=0$. [Jacobi equation, DLMF Table 18.8.1, row 1](https://dlmf.nist.gov/18.8#T1)

Integrating the derivative of $t^a(1-t)^bf^2$ yields $Sm-a\le 2\sqrt{D\,m(1-m)}$ by Cauchy–Schwarz and $\mathbb E[t(1-t)]\le m(1-m)$. Enlarge $D$ to $d(S+d)$. The upper root obtained by squaring when $Sm\ge a$ gives

$$
m\le \frac{(\sqrt{(d+a)(S+d)}+\sqrt{d(d+b)})^2}{(S+2d)^2}
 \le\frac{4(d+a)}{S+d}<\frac4R.
$$

The upper root also bounds $a/S$, covering $Sm<a$. The quadratic has leading coefficient $(S+2d)^2$ because $S^2+4d(S+d)=(S+2d)^2$. Apply (3) and Jensen's inequality for $-\log t$ under the same probability measure. This proves the first bound in (4) for every Rayleigh quotient.

**Mean upper bound.** Differentiation in $h$ is legitimate for $h>-1/2$ locally, by integrability after multiplication by $|\log t|$. The average of $-\log t$ over any orthonormal polynomial basis for $w\,d\nu$ (squared, summed and divided by $n$) equals $-n^{-1}\partial_h\log\det V$, by the trace formula for the derivative of a determinant. The beta determinant of #12, equation (5), gives

$$
\det V=\pi^{-n}\prod_{j=0}^{n-1}
 \frac{j!\,\Gamma(a+j)\Gamma(b+j)}{\Gamma(S+n+j-1)} .
$$

The row-factor proof of the beta determinant uses only $a,b>0$, so the identity holds on the real parameter interval used for differentiation. With $\psi=\Gamma'/\Gamma$, minus its logarithmic derivative is $\sum_j[\psi(h+k+n+j)-\psi(h+j+1/2)]$. Log-convexity of the gamma integral and $\Gamma(x+1)=x\Gamma(x)$ give $\log x-1/x\le\psi(x)\le\log x$ for $x>0$. Each difference is at most $\log(4Rn/(j+1))+2$, since $h+j+1/2\ge N(j+1)/(2n)$ and $h+k+n+j\le2RN$. The average of $\log(n/(j+1))$ is at most one by $n!\ge(n/e)^n$. Taking the trace in the upper inequality of (3) proves (4).

For $C=\max_{z\in K}|z-G|$ and $\lambda_1>C$, every factor in (1) has modulus at least $\lambda_1-C$. Its geometric mean is at most $\bar\lambda+C$ by the triangle and arithmetic-geometric mean inequalities. This proves (5). The converse on root escape uses the upper bound on $\lambda_1$ in (4).

## 3. All remaining limits when $n=o(h+k)$

**Theorem 2.** Let $m=h+k\to\infty$, $n=o(m)$, and $h/m\to x\in(0,1]$. Then

$$
 \max_i|\lambda_i-F(x)|\longrightarrow0,\qquad
 \max_i\left|m^{-1}\log\lambda_i+I(x)\right|\longrightarrow0, \tag{6}
$$

where $I(x)=0$ for $x\le1/4$, and

$$
 I(x)=x\log(4x)+(1-x)\log\!\big(4(1-x)/3\big)
 \quad(1/4<x\le1),\qquad 0\log0=0.
$$

In particular at $x=1/4$ all roots approach $G$ at a subexponential rate on the $m$ scale. At $x>1/4$ all root distances to $G$ are $\exp(-m I(x)+o(m))$ uniformly in $i$. At $x=0$, Theorem 1 applies because $(h+n)/m\to0$.

**Uniformity in the test polynomial.** Normalize $\|f\|_{\infty,[0,1]}=1$. On each fixed closed interval $J\subset(0,1)$ of length $\ell>0$ there is a constant $C_J$ such that
$\int_J f^2\,dt\ge e^{-C_J n}$. To see this, partition $J$ into $2n$ equal pieces and take one point of squared value at most $(2n/\ell)\int_J f^2$ in each of the $n$ alternate pieces. Their pairwise distances are at least $|i-j|\ell/(2n)$. Lagrange interpolation on $[0,1]$ bounds the sum of absolute cardinal polynomials by $(4n/\ell)^{n-1}/(n-1)!$. This is bounded by a constant to the power $n$, also when $n=1$. The stated estimate follows. Its cost is $o(m)$ for all allowed growth rates of $n$.

For $\sigma=\mu,\nu$, let $J_\sigma$ be its closed support. Write $\phi_x(t)=x\log t+(1-x)\log(1-t)$ with endpoint values by continuity from the interior, allowing $-\infty$. Uniformly in the normalized polynomials,

$$
 m^{-1}\log\int f^2w\,d\sigma\ \longrightarrow\
 \sup_{t\in J_\sigma}\phi_x(t).                            \tag{7}
$$

For the upper bound use the maximum of $w$ on the support and the total mass. Its maximizer is $\min(h/m,\sup J_\sigma)$, including $k=0$. For the lower bound choose a closed interior interval where $\phi_x$ is within $\varepsilon$ of the supremum. On that interval $m^{-1}\log w\to\phi_x$ uniformly and the density of $\sigma$ is bounded below by a positive constant. Apply the interpolation estimate and then let $\varepsilon\downarrow0$. The maxima for $\nu,\mu$ occur at $x,\min(x,1/4)$ respectively. Subtracting (7) gives the second assertion in (6) for every Rayleigh quotient.

For the first assertion, fix a neighborhood of $x$ inside $[0,1]$. On its closed complement the maximum of $m^{-1}\log w$ has a fixed gap below $\phi_x(x)$ eventually. This follows from strict maximality and monotonicity on each side of $h/m$, also at $x=1$. The integrals over that complement against **both** measures, divided by $\int f^2w\,d\nu$, are exponentially small uniformly in $f$ by the denominator lower bound in (7). This step handles the logarithmic singularity of $F$ at zero. On the neighborhood the ratio is controlled by the oscillation of $F$ at $x$. Shrinking the neighborhood proves the first assertion, including $x=1/4$. The eigenvalues satisfy the same uniform bounds by (1).
