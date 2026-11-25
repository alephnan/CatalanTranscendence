# Common-denominator Padé approximants for the real beta values

Throughout, the weights are positive integers. Fix a multiplicity $d\ge 1$, an index $n\ge 1$, $m=dn$, and $a=1/2$. Put

$$
 Q(x)=\sum_{k=0}^m c_kx^k,\qquad
 c_k=(-1)^k\binom mk\binom{n+k-1/2}{n}^{d},
 \qquad B=Q(-1)>0.
$$

Write $D(x)=(B-Q(x))/(1+x)=\sum_{j<m}D_jx^j$. Define $A_s=\sum_{j<m}D_j/(2j+1)^s$ and $r_s=A_s/B$. The notation suppresses $d,n$. The arithmetic statements below use reduced rationals. These approximants come from the established type-II Hermite–Padé construction for logarithmic weights, specialized to half-integer moments. Multiple Jacobi–Piñeiro polynomials and their Mellin transforms are treated by Smet and Van Assche, §2, in particular their type-II orthogonality definition (1.3)–(1.4). We prove the formulas used at the half-integer confluence and the two local specializations here. [Smet and Van Assche, J. Approx. Theory 162 (2010)](https://doi.org/10.1016/j.jat.2009.09.004)

## The Mellin transform

For $\Re t>0$,
$$
 M(t)=\int_0^1 Q(x)x^{t-1}dx
 =\frac{(-1)^m m!}{(n!)^d}
   \frac{\prod_{j=0}^{n-1}(t-a-j)^d}{\prod_{k=0}^m(t+k)}.       \tag{1}
$$
Both sides as rational functions vanish at infinity and have the same residue $c_k$ at each pole $-k$. In particular $M$ has a zero of order $d$ at every $a+j$ with $0\le j<n$. Writing $r=s-1$, the weights $(-\log u)^r/r!$ satisfy
$$
 \beta(s)-r_s=\frac1B\int_0^1\frac{Q(u^2)}{1+u^2}
                       \frac{(-\log u)^r}{r!}\,du.                  \tag{2}
$$
To verify the normalization, integrate $u^{2j}$ against the log weight to get $(2j+1)^{-s}$. The integral with the denominator alone is $\beta(s)$, by the finite geometric identity and dominated convergence, also for $s=1$.

## A real bound at the common endpoint

For $d=2$, $1\le s\le 2$, and for $d=3$, $1\le s\le3$, respectively,
$$
 |\beta(s)-r_s|\le
 \begin{cases}2^{-9n+o(n)}&d=2,\\ 2^{-11n+o(n)}&d=3.\end{cases}    \tag{3}
$$
The estimates bound the absolute error, allowing either sign. The constants are sufficient lower bounds on the number of accurate bits per index.

Use Mellin inversion of $1/(1+x)$ with kernel $\pi/\sin(\pi z)$ on $0<\Re z<a$. This inversion follows directly by residues for $0<x<1$. Integrating first in $x=u^2$ in (2) multiplies this kernel by $(-1)^r M^{(r)}(a-z)/(2^{r+1}r!B)$. The interchange follows by the exponential decay of the sine kernel and integrability of the log weight at zero. Move the line to $\Re z=-\lfloor n/2\rfloor-1/2$. The crossed poles $z=-j$ are removable by (1) since $r<d$, for $n\ge2$. The horizontal sides vanish by the same exponential decay for fixed $n$.

Set $\sigma=1/2$, $y=|\Im z|/n$, and define
$$
 \Phi_d(y)=d\log d
 +d\int_0^1\log|\sigma-u+iy|\,du
 -\int_0^d\log|\sigma+u+iy|\,du-\pi y.
$$
The integral before division by $B$ has upper exponential rate $\max_{y\ge0}\Phi_d(y)$, using natural logarithms and dividing by $n$. Here are details of the estimate. The zeros of $M(a-z)$ on the real axis are at distance at least $1/2$ from the shifted line. By the product rule, $M^{(r)}/M$ there grows at most polynomially in $n$ for fixed $r,d$, uniformly in $y$, since the sum of the absolute reciprocals of its $O_d(n)$ linear factors is $O_d(n)$. The sine has absolute value $\cosh(\pi n y)$. Stirling's formula for $m!/(n!)^d$ and the products in (1) give the two Riemann integrals on compact $y$-intervals. For an upper bound at the integrable logarithmic singularity $y=0,u=\sigma$, replace the numerator logarithm by its maximum with $-K$. This bounded continuous truncation gives uniform Riemann sums. Its integral differs from the untruncated one by $O(e^{-K})$ uniformly in $y$, by comparison with $\log|u-\sigma|$. For $y\ge Y\ge1$, each numerator factor divided by $n y$ has modulus at most $1+O_d(1/Y^2)$ and each denominator factor divided by $n y$ has modulus at least one. The extra denominator factor and exponentially decaying sine bound the whole integrated tail by exponent at most $d\log d+O_d(Y^{-2})-\pi Y$. These estimates also justify taking the absolute integral with derivatives.

For $y>0$,
$$
 \Phi'_d(y)=(2d+1)\arctan(1/(2y))-
             \arctan((2d+1)/(2y))-\pi .
$$
It is strictly decreasing since its derivative is the sum of
$-(d+1/2)/(y^2+1/4)$ and $(d+1/2)/(y^2+(d+1/2)^2)$.
For $d=2,3$ there is a unique maximum $y_d>0$. The antiderivative $z\log z-z$ in the two integrals and the stationary equation give
$$
 \Phi_d(y_d)=d\log d+\frac{2d+1}{4}
 \log\!\frac{1/4+y_d^2}{(d+1/2)^2+y_d^2}.                      \tag{4}
$$
For the exact locations, put $x=1/(2y_d)$ and take the imaginary part of $(1+ix)^{2d+1}(1-(2d+1)ix)$. For $d=2$ its only positive zero has $x^2=5/3$, giving $y_2^2=3/20$ and $\Phi_2(y_2)=-3\log2$. For $d=3$ the nonzero factor is $3x^4-14x^2+7$. As $x$ rises from zero, $7\arctan x-\arctan(7x)$ increases strictly from zero to $3\pi$. The root at angle $\pi$ is the smaller one, $x^2=(7-2\sqrt7)/3>1/2$. Thus $y_3^2<1/2$ and the ratio in (4) is below $1/16$, giving $\Phi_3(y_3)<3\log3-7\log2$.

Finally the single positive $k=n$ summand of $B$ gives
$$
 n^{-1}\log B\ge d\log d-(d-1)\log(d-1)+2d\log2+o(1).
$$
It supplies $6\log2$ for $d=2$ and $3\log3+4\log2$ for $d=3$. Subtracting (4) proves (3).
