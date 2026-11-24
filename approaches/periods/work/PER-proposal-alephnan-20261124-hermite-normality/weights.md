# An odd mixed-moment determinant of fixed sign

Use the unsigned coefficients $u_k=(2k+1)^{-2}$ and
$v_k=\sum_{j=0}^k u_j u_{k-j}$. Write $M=\sum_{j\ge0}u_j$ and
$U(z)=\sum_{j\ge0}u_j z^j$. The Catalan series is
$F(z)=U(-z)$ and $F(1)=G$.

## 1. Two ordinary moment measures on the unit interval

For $0<x<1$, set
$$
w(x)=\frac{-\log x}{4\sqrt{x}},\qquad
h(x)=4M\sqrt{x}-2x U(x).
$$
Then $u_k=\int_0^1 x^k w(x)\,dx$ and
$v_k=\int_0^1 x^k h(x)w(x)\,dx$ for every $k\ge0$.
Indeed $0\le U(x)\le M$, so $h(x)\ge 2M\sqrt{x}>0$.

Here is a direct check of the second identity. With $L=2k+2$,
sum $1/[a^2(L-a)^2]$ over all odd integers $a$. The identity
$L^2/[a^2(L-a)^2]=1/a^2+1/(L-a)^2+2/[a(L-a)]$
gives the full sum $4M/L^2$. The cross term sums to zero because
$L/[a(L-a)]=1/a+1/(L-a)$ and symmetric cutoffs in the two odd harmonic sums differ by only finitely many endpoint terms of size $O_k(1/R)$ at cutoff $R$. The original and cross-term sums are absolutely convergent.
Removing $a<0$ and $a>L$ leaves
$$
v_k=\frac{M}{(k+1)^2}-
  2\sum_{j\ge0}\frac{1}{(2j+1)^2(2k+2j+3)^2}.
$$
This is precisely the integral of $x^kh(x)w(x)$, by the first moment formula and $\int_0^1 x^k(-\log x)\,dx=(k+1)^{-2}$. In particular $F(z)^2=\int_0^1 h(x)w(x)/(1+zx)\,dx$ for every $z>0$, by equality of the Taylor series near zero and analytic continuation along the positive axis.

For $E=(-\infty,0)\cup(1,\infty)$ introduce the positive measure
$$
d\sigma(t)=
\begin{cases}
(4M/\pi)(-t)^{-1/2}\,dt,&t<0,\\
2w(1/t)\,dt/t,&t>1.
\end{cases}
$$
The density on the right equals $(\log t)/(2\sqrt t)$.
We have the absolutely convergent two-cut representation
$$
h(x)=x\int_E\frac{d\sigma(t)}{x-t},\qquad 0<x<1. \tag{1}
$$
For the negative half-line use $\int_0^\infty s^{-1/2}/(x+s)\,ds=\pi/\sqrt{x}$.
For the other half-line substitute $t=1/y$ in the representation
$U(x)=\int_0^1 w(y)/(1-xy)\,dy$.
The convex hull of the exterior support contains the entire first interval. Our sign argument below keeps both exterior cuts.

## 2. The sign lemma

Let $m\ge l\ge1$, $N=m+l$ **odd**, and set
$$
(f_1(x),\ldots,f_N(x))=(1,x,\ldots,x^{m-1},h(x),xh(x),\ldots,x^{l-1}h(x)).
$$
For any $0<x_1<\cdots<x_N<1$, the determinant $J=\det(f_j(x_i))$ is nonzero and has sign independent of the nodes. In particular, for every bounded strictly positive weight $a(x)$ on $(0,1)$, the mixed moment determinant
$$
D(a)=\det\left(\int_0^1 x^k f_j(x)a(x) w(x)\,dx\right)_{0\le k<N,\ 1\le j\le N}
$$
is nonzero with the same sign.

To prove this, first truncate $\sigma$ to compact subsets of $E$. Expand each of the last $l$ columns using (1). In the column indexed by $j=0,\ldots,l-1$, the polynomial part of $x^{j+1}/(x-t)$ has degree $j<m$, so it lies in the first $m$ columns. The residual numerator is $t^{j+1}$. The Cauchy–Vandermonde formula for the remaining columns $1/(x_i-t_j)$ and symmetrization over the $l$ exterior variables yield, up to one sign depending only on $m,l$,
$$
J=\frac{\Delta(x)}{l!}\int_{E^l}\Delta(t)^2
\prod_{j=1}^l\frac{t_j}{\prod_{i=1}^N(x_i-t_j)}\,d\sigma(t_j). \tag{2}
$$
Here $\Delta(s)=\prod_{i<j}(s_j-s_i)$. For the Cauchy–Vandermonde factor one may multiply row $i$ by $\prod_j(x_i-t_j)$ and use the ordinary Vandermonde determinant on polynomial columns: the remaining constant is $\pm\Delta(t)$, as is seen by evaluating the $l$ residual polynomials at $t_1,\ldots,t_l$. The powers $t_j^j$ after pulling out the common $t_j$ give the second Vandermonde on symmetrization.

Every single factor involving $t_j$ in (2) is negative. For $t_j<0$ its numerator is negative and every denominator factor is positive. For $t_j>1$ its numerator is positive and the number of negative denominator factors is odd. The integral is strictly nonzero on any fixed positive-length interval of the negative cut, using tuples with distinct coordinates. On increasing the truncations the modulus increases, while the left determinant converges to the one for $h$ by absolute convergence of (1). Finally, expansion and permutation of variables give
$$
D(a)=\frac{1}{N!}\int_{(0,1)^N}\Delta(x)\det(f_j(x_i))\prod_i a(x_i)w(x_i)\,dx_i.\tag{3}
$$
Both alternating factors change sign together. Their product has a fixed nonzero sign off the diagonals. This proves the lemma; it also supplies a positive probability measure on the nodes by dividing the signed integrand by its integral. Oddness matters in (2). The even determinant of the original diagonal real remainder is outside this lemma.
