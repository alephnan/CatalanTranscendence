# The limiting operator at a quadratic shift

Set $l=n^2\tau$ in [the exact integral (1)](outliers.md). For integer shifts this is the original polynomial; for complex $\tau$ with $\Re\tau>0$, define $H_n(\tau)$ by the integral using real logarithms of $x,y$. The integral is holomorphic there. This continuation is used only to locate zeros as functions of the shift. Fix $d\ne0$ and define
$$
 D_n(\tau,d)=\det(I-H_n(\tau)/d).
$$
At integer shifts $D_n(\tau,d)=Q_{n,l}(G-d)/(-d)^n$.

On $L^2[0,1]$ identify the matrix with the finite-rank step kernel taking value $nH_{ij}$ on the grid cell $(i,j)$, so its nonzero eigenvalues are the matrix eigenvalues with multiplicities. If $i,j>0$, this kernel converges locally uniformly in $\tau$ and uniformly in the grid indices to the values at $(s,u)=(i/n,j/n)$ of
$$
 K_\tau(s,u)=\frac14\int_0^\infty\int_0^\infty
 \frac{e^{-\tau(X+Y)}\cos(2s\sqrt X)\cosh(2u\sqrt Y)}{\sqrt X(X+Y)}\,dY\,dX.       \tag{4}
$$
For index zero, the corresponding row or column receives an extra factor $1/\sqrt2$ from $p_0$. These cells do not affect the integral limit.

Indeed put $x=e^{-X/n^2}, y=e^{-Y/n^2}$. For bounded $X,Y$, $n\arccos(2x-1)\to2\sqrt X$ and $n\operatorname{arcosh}(2/y-1)\to2\sqrt Y$ uniformly, by the half-angle identities. The transformed Jacobian and weight, after multiplying (1) by $n$, converge to those in (4); the two positive-index factors contribute 2. To justify integration on the full quadrant take $\Re\tau\ge\tau_0>0$. The inequality $1-e^{-v}\ge v/(1+v)$ bounds the two reciprocal factors by the limiting reciprocals times powers of $1+X+Y$. The exact relation $\operatorname{arcosh}(2/y-1)=2\operatorname{arcosh}(e^{Y/(2n^2)})$ and $\operatorname{arcosh}(e^z)=z+\log(1+\sqrt{1-e^{-2z}})\le z+\sqrt{2z}$ bound the hyperbolic factor by $e^{Y/n+2\sqrt Y}$. For large $n$ an integrable majorant therefore has the form $C(1+X+Y)^3 e^{-\tau_0(X+Y)/2+2\sqrt Y}/(\sqrt X(X+Y))$. At the origin integrate first in $Y$, giving only an integrable logarithm times $X^{-1/2}$. The uniform convergence follows by compact truncation. In particular there is Hilbert–Schmidt convergence of the step kernels to (4).

**Determinant convergence.** Locally uniformly for $\Re\tau>0$ and locally uniformly in $1/d$,
$$
 D_n(\tau,d)\longrightarrow D(\tau,d)=\det(I-K_\tau/d).                 \tag{5}
$$
One proof uses the classical Fredholm series. For the step kernels it is precisely the expansion in principal minors of the finite matrix (repeated cells give identical rows). On a compact parameter set the entries of all kernels are bounded by $C$, so the absolute value of its $j$th integrated term is at most $j^{j/2}(C/|d|)^j/j!$ by Hadamard's inequality. These bounds are summable. Each term converges uniformly by the integral limit, including its diagonal evaluations almost everywhere; this proves (5) with the limiting Fredholm series. The continuous kernel is trace class: on real compact parameters this also follows from its analytic series below; for complex parameters the singular-value estimate preceding (2) applies with $t$ replaced by $\Re t$ and passes to the limit in operator norm. For a continuous trace-class kernel the Fredholm series is its operator determinant, with zeros exactly at the nonzero eigenvalues as functions of $d$. [Bornemann, §§3 and 5, equations (3.3), (3.7) and Theorem 5.1](https://arxiv.org/abs/0804.2543)

## Reduction to one real symmetric kernel

For real $\tau>0$, insert $1/(X+Y)=\int_0^\infty e^{-v(X+Y)}dv$ into (4). Fubini holds by the same domination. With $a=\tau+v$ the two Gaussian integrals give $\sqrt{\pi/a}\,e^{-s^2/a}$ and $a^{-1}\Phi(u/\sqrt a)$, respectively, where
$$
 \Phi(z)=1+\sqrt\pi\, z e^{z^2}\operatorname{erf}(z)
        =\sum_{j\ge0}\frac{4^j j!}{(2j)!}z^{2j}.
$$
The first integral follows from the Fourier transform of a Gaussian after substituting $\sqrt X$; the second follows by completing the square after substituting $\sqrt Y$, or by the power series of $\cosh$. With $L=1/\sqrt\tau$ and $w=1/\sqrt a$, this yields
$$
 K_\tau(s,u)=\frac{\sqrt\pi}{2}\int_0^L e^{-s^2w^2}\Phi(uw)\,dw .
$$
Under the unitary change of interval $x=Ls$, the resulting kernel on $[0,L]$ is
$$
 U(x,y)=\frac{\sqrt\pi}{2}\int_0^1e^{-x^2v^2}\Phi(yv)\,dv.
$$
Writing $A=x^2,B=y^2$ and integrating the error-function term by parts yields
$$
 U(x,y)=\frac\pi4 e^{-A}\frac{h(B)-h(A)}{B-A},\qquad
 h(B)=\sqrt B e^B\operatorname{erf}(\sqrt B).
$$
The divided difference is continued by $h'$ on the diagonal. Equivalently, multiplying $U$ by $e^{A}$ and comparing coefficients of $A^iB^j$ uses $h(B)=\frac2{\sqrt\pi}\sum_{m\ge0}B^{m+1}/(3/2)_m$, where $(3/2)_0=1$ and $(3/2)_m=\prod_{k=0}^{m-1}(3/2+k)$. Multiplication conjugation by $e^{x^2/2}$ is bounded and invertible on every finite interval. We obtain a self-adjoint compression on $[0,L]$ of the *same* symmetric kernel
$$
 S(x,y)=\frac\pi4 e^{-(A+B)/2}\frac{h(B)-h(A)}{B-A}
 =\frac{\sqrt\pi}{2}e^{-(A+B)/2}\sum_{i,j\ge0}\frac{A^i B^j}{(3/2)_{i+j}}.      \tag{6}
$$
The latter absolutely convergent sum of rank-one operators has summable trace norms on any fixed finite interval. Thus the limit determinant has a direct real spectral interpretation. Its exceptional shift ratios and the consequence for individual integers are proved in [the crossing theorem](crossings.md).
