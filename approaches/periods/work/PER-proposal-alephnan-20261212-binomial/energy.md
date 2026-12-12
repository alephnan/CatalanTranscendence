# Real determinant and coefficient size

Let $w$ be as in [Theorem 3](proof.md). In particular $w$ is
integrable, positive almost everywhere on $I$ and zero elsewhere.
Write $x_b=G+b\pi^2$. Push $w(t)\,dt$ to a measure $\mu$ on
$E=[-2,-\sqrt2]\cup[0,\sqrt2]$ by $y=2\cos t$. The density with
respect to length is positive almost everywhere on $E$.

For $j\ge1$ let $C_j(y)=2\cos(jt)$, a monic integer polynomial
of degree $j$, and let $C_0=2$. Then $M_n(x_b)$ in the
[arithmetic proof](spectrum.md) is the Gram matrix of $C_j/\sqrt2$
for $0\le j<n$, by the product formula for cosines. It is positive
definite. Its determinant equals
$$
           \Delta_n(x_b)
           =\frac{2^{2-n}}{n!}
              \int_{E^n}\prod_{i<j}(y_i-y_j)^2\prod_i d\mu(y_i).       \tag{12}
$$
Indeed passage to ordinary powers gives the factor $2^{2-n}$ by
the leading coefficients. Expanding the two Vandermonde determinants
gives $n!$ copies of the moment determinant. Also $M_n(X)$ equals
$M_n(x_b)+(X-x_b)B$ with $B$ positive definite. All its determinant
roots are real and strictly below $x_b$, by conjugating the matrix
by $B^{-1/2}$.

## Exact logarithmic scale

Write $\mathcal P(E)$ for the probability measures on $E$ and set
$$
 -D_E=\sup_{\nu\in\mathcal P(E)}
                 \iint \log|y-z|\,d\nu(y)d\nu(z).                    \tag{13}
$$
We give the limit argument for (12) to account for the two gaps in
the full interval and the vanishing of the weight at some endpoints.
For the upper bound take a maximizing tuple for the continuous squared
Vandermonde and a weakly convergent subsequence of its empirical
probabilities. Such a subsequence exists by compactness on a compact
interval. Replace the kernel by $\max(\log|y-z|,-A)$ with $A>0$.
The off-diagonal average divided by $n^2$ is bounded above by the
double integral of this continuous kernel against the empirical
probability, plus $A/n$ for the diagonal. Pass to the weak limit
and then let $A$ increase to infinity, using monotone convergence
after subtraction from a constant. The factor $\mu(E)^n$ in bounding
the integral and the prefactor in (12) have logarithms $o(n^2)$.
This gives the upper bound $-D_E$ for the limsup.

For a lower bound first take any probability $\nu\le C\mu$ of finite
logarithmic energy. In (12) use $d\mu\ge C^{-1}d\nu$ and Jensen's
inequality for the exponential. This gives the energy of $\nu$ as
a lower bound for the liminf of $n^{-2}\log\Delta_n(x_b)$.
We can approximate the energy in (13) by such probabilities.

1. On each interval contract any finite-energy probability about the
   interval midpoint by a common factor $1-\delta$. The energies tend
   to the original one as $\delta\downarrow0$. Within an interval the
   kernel gains $\log(1-\delta)$ and across intervals it converges
   uniformly.
2. Smooth the contracted measure by adding an independent uniform
   variable on $[-h,h]$, with $h$ below the new endpoint distances.
   This gives bounded density and the energies converge as $h\downarrow0$.
   Indeed if $U,V$ are independent uniform on $[-1,1]$, the expectation
   of $\log|a+h(U-V)|$ is at least $\log|a|-C_0'$ for a universal
   constant and all $a\ne0$. For $|a|\ge4h$ use the triangle inequality.
   Otherwise factor out $h$ and use the density bound $1/2$ for $U-V$
   and $\int_{-1}^1-\log|x|\,dx=2$. This gives domination together with
   the uniform upper bound. A finite-energy measure has no atoms.
3. Restrict the smoothed probability to where the density of $\mu$
   is at least $1/l$ and renormalize. As $l\to\infty$ the energy
   converges by integrability of the absolute logarithmic kernel
   against bounded densities. Each sufficiently late restriction
   is bounded by a constant times $\mu$.

Thus $\log\Delta_n(x_b)=(-D_E+o(1))n^2$.

## Explicit bounds

The containing interval has length $2+\sqrt2$. On an interval of
length $l$ the monic Chebyshev polynomials of degree $j>0$ have
supremum $2(l/4)^j$ by rescaling $2\cos(jt)$ on $[-2,2]$. Use
these in the ordinary Gram determinant and bound by the product
of the diagonal entries. This yields
$$
                     D_E\ge\log(4/(2+\sqrt2))>0.158 .
$$

For a lower energy bound take a mixture of the arcsine probabilities
on $[0,\sqrt2]$ and $[-2,-\sqrt2]$, with weights $3/5,2/5$.
The arcsine probability on an interval of length $l$ is the law
of its midpoint plus $(l/2)\cos t$ with uniform $t\in[0,\pi]$.
Its energy is $\log(l/4)$. Indeed on $[-2,2]$ one can instead take
two independent angles uniform on a full circle. The absolute
difference of their doubled cosines is the product of the two
chord lengths $|1-e^{i(t\pm s)}|$. Each log has mean zero by
the radial expansion used in [the moment calculation](moments.md).
Scaling gives the formula.

The distance between points on opposite intervals lies in
$[\sqrt2,2+\sqrt2]$ and has mean the midpoint of that interval.
Bound the logarithm below by its chord. With $r=\sqrt2$ this gives
$$
 -D_E\ \ge\
   \frac9{25}\log(r/4)+\frac4{25}\log((2-r)/4)
           +\frac6{25}\log(r(2+r))>-0.304 .                           \tag{14}
$$
The [replay](replay.py) bounds both logarithmic comparisons by
rational arithmetic.

Finally, $\log\|\Delta_n\|_1=O(n\log(n+1))$. The leading coefficient
is two and the entries have bounded coefficient norm since each
nonconstant moment has magnitude at most $\int|w|$. Expand by
permutations. Thus the primitive polynomial has both log-height
and log-coefficient norm $\log c_n+o(n^2)$, by comparing the
coefficient sum with $(n+1)$ times the height.
