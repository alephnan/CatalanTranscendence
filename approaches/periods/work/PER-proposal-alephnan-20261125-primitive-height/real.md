# The real error and its oscillation

Use $B=B_n$, $a=1/2$, $r_{s,n}$ as in the [claim review](README.md). Let $x_*$ be the unique root in $(1,2)$ of $2x^3-3x-2=0$. Put
\[
 b=2\log\frac{2(1+x_*)}{2-x_*},\qquad
       \alpha=\frac{3b}{2\log2}=9.71798129\ldots .
\]
We give a sharp exponential envelope and describe its cancellations at the real place. All statements hold along every positive integer index, with the density statements also valid relative to the even indices.

## Normalization and the Mellin contour

Stirling's formula and the discrete Laplace method give
\[
 B=\kappa n^{-1}e^{bn}(1+O(1/n)),\qquad \kappa>0 .
\]
Here the exponent function for the index $k/n=x$ is
\[
 f(x)=2\log2-(2-x)\log(2-x)-3x\log x+2(1+x)\log(1+x).
\]
It has $f'(x)=\log((2-x)(1+x)^2/x^3)$ and $f''(x)<0$ on $(0,2)$. This locates the unique maximum at $x_*$ and gives $f(x_*)=b$. In a compact neighborhood of $x_*$ the summand of $B$ equals
$n^{-3/2}e^{nf(x)}(1+O(1/n))/(2\pi\sqrt{\pi x(2-x)})$. Outside this neighborhood uniform logarithmic Stirling estimates bound the total with a fixed exponential saving. Expanding $f$ and the smooth prefactor at $x_*$ and summing the resulting Gaussian gives
\[
 \kappa=\frac{\sqrt{2\pi}}{2\pi\sqrt{\pi x_*(2-x_*)(-f''(x_*))}} .
\]
For the error term, on the scale $u=(k-nx_*)/\sqrt n$ the odd first correction is a Gaussian times an odd polynomial. The discrete Gaussian sums of it equal their zero integral up to $O(n^{-1})$ after mesh normalization, uniformly in the mesh offset, by two integrations in the Euler summation formula. The same formula gives the $O(n^{-1})$ error on the leading smooth Gaussian. The next Taylor terms are bounded by $O(n^{-1})$ times an integrable polynomial times a Gaussian.

Set $M(t)=\sum_{k=0}^{2n}c_k/(t+k)$. Partial fractions give
\[
 M(t)=\frac{(2n)!}{(n!)^2}
 \frac{\prod_{j=0}^{n-1}(t-a-j)^2}{\prod_{k=0}^{2n}(t+k)}.
\]
For $r=s-1=0,1$, Mellin inversion of $1/(1+u^2)$ gives
\[
 \beta(s)-r_{s,n}=
 \frac{(-1)^r}{2^{r+1}r!B}\frac1{2\pi i}
 \int_{\Re z=c}\frac{\pi}{\sin(\pi z)}M^{(r)}(a-z)\,dz,\qquad 0<c<a.    \tag{4}
\]
For instance the log moment of $u^{2j}$ in the original beta integral is $1/(2j+1)^s$, fixing the signs and powers of two. The crossed poles of the sine kernel at $0,-1,\ldots$ are removable through $-(n-1)$ since $M$ has the indicated double zeros.

Let $w_+$ be the upper-half-plane root of $2w^3-3w+2=0$, and $\sigma=\Re w_+=x_*/2\in(0,1)$. The other roots are $\bar w_+$ and $-x_*$. Shift to $z=-n w$ with $\Re w=\sigma$. The value $\sigma$ solves the irreducible cubic $8\sigma^3-3\sigma-1=0$, so $\|n\sigma\|\gg n^{-2}$. Indeed evaluating the integer cubic at the nearest rational with denominator $n$ and applying the mean value theorem gives this estimate. Thus proximity to a sine pole on the real axis costs at most a polynomial. Horizontal segments vanish at infinity for each fixed $n$ by exponential sine decay.

On $\Im w>0$ define with principal complex logarithms
\[
 S(w)=2\log2+3w\log w-2(w-1)\log(w-1)-(w+2)\log(w+2)+i\pi w .
\]
It is analytic near the saddle. Its derivative vanishes at $w_+$ because $w_+^3/((w_+-1)^2(w_++2))=-1$ and the argument combination
$3\arg w_+-2\arg(w_+-1)-\arg(w_++2)$ lies between $-5\pi/2$ and $\pi/2$, forcing its value to be $-\pi$.

On the vertical line the real part is
\[
 \Phi(y)=2\log 2+
 2\int_0^1\log|\sigma-u+iy|\,du-
 \int_0^2\log|\sigma+u+iy|\,du-\pi y,\qquad y\ge0 .
\]
Its derivative for $y>0$ is $2\arctan((1-\sigma)/y)+3\arctan(\sigma/y)-\arctan((\sigma+2)/y)-\pi$.
It decreases strictly since $\sigma+2=2(1-\sigma)+3\sigma$ and $\sigma+2$ exceeds both $1-\sigma$ and $\sigma$. In particular $\Phi$ has a nondegenerate unique maximum at $y_+=\Im w_+$ and $\Re S''(w_+)>0$.

We record the global bounds needed to discard the complement of the two saddle neighborhoods. On compact $y$-intervals, the logarithmic products for $M$ have uniform upper exponential rate given by the displayed integrals. For the integrable numerator singularity at $y=0$, truncate its logarithm from below at $-K$, apply uniform Riemann summation, and then let $K\to\infty$. The loss in the integral is $O(e^{-K})$ uniformly in $y$, by comparison with $\log|u-\sigma|$. The sine inverse contributes at most $O(n^2)e^{-\pi n y}$ since its squared modulus denominator is $\sin^2(\pi n\sigma)+\sinh^2(\pi n y)$. For $M'/M$ the distance bound for $n\sigma$ yields a polynomial bound on the sum of its reciprocal linear factors. For $y\ge Y\ge1$ each numerator factor divided by $ny$ has modulus at most $1+O(Y^{-2})$ and each denominator factor at least one. The integrated tail has exponent bounded above by $2\log2+O(Y^{-2})-\pi Y$. Choose $Y$ large and use strict maximality on the compact remainder. These estimates leave a fixed exponential saving outside fixed saddle neighborhoods, including the interval near $y=0$.

## Complex saddle and phase

Uniformly on a small fixed neighborhood of $w_+$, endpoint summation in the product gives
\[
 M(a+nw)=n^{-3/2}\frac{w}{\sqrt\pi(w-1)(w+2)}
                e^{n(S(w)-i\pi w)}(1+O(1/n)).
\]
The product of $w-j/n$ contributes the endpoint ratio $w/(w-1)$ after squaring. In the denominator the endpoint factor $\sqrt{w(w+2)}$ combines with the shift $a=1/2$ to give $w+2$. The binomial coefficient $(2n)!/(n!)^2$ contributes $(\pi n)^{-1/2}4^n$. The expansions are analytic on a slightly larger compact neighborhood, so the error can be differentiated there by Cauchy's estimate. In particular $M'/M=S'(w)-i\pi+O(1/n)$. The upper saddle has sine factor $1/\sin(-\pi n w)=2i e^{i\pi n w}(1+O(e^{-c n}))$ for some $c>0$.

Define $S''$ by differentiating the indicated branch and take the square root with positive real part. Put
\[
 \lambda=4\left(\frac{w_+-1}{w_++2}\right)^2,\quad
 u=\lambda/|\lambda|,\qquad
 K=\frac{i w_+}{\kappa(w_+-1)(w_++2)\sqrt{\,2S''(w_+)\,}}\ne0 .
\]
At the saddle $e^{S(w_+)}=\lambda$. The analogous value at the real root $-x_*$ is $4((1+x_*)/(2-x_*))^2=e^b$. The product of all three values is 1, since the product of $(w-1)/(w+2)$ over the roots is $1/(-2)^3$. Hence $|\lambda|=e^{-b/2}$.

In (4), $z=-nw$ reverses the orientation and contributes $n\,dw$ after restoring it. The upper saddle Gaussian has integral multiplier $\sqrt{2\pi/(nS''(w_+))}$. This follows by Taylor expansion along $w=w_++iv$ where the quadratic term is $-S''(w_+)v^2/2$. The omitted odd terms integrate to zero at first order on a symmetric neighborhood. The fourth and higher terms and the varying analytic prefactor contribute relative $O(1/n)$ to this individual nonzero saddle term, by domination by a Gaussian times a polynomial on the scale $\sqrt n\,v$. The lower saddle is its conjugate, as can also be seen directly in the original Mellin integral. For $s=2$ the derivative and outside sign give the additional factor $i\pi/2$. Thus the two **signed** errors satisfy
\[
\begin{aligned}
 \beta(1)-r_{1,n}&=2e^{-3bn/2}\big(\Re(Ku^n)+O(1/n)\big),\\
 G-r_n&=2e^{-3bn/2}\big(\Re(i\pi K u^n/2)+O(1/n)\big).             \tag{5}
\end{aligned}
\]
The errors in parentheses are additive, including when a leading cosine is very small.

The cubic is irreducible by the rational root test. Its splitting field acts transitively on the three roots. If $\lambda/\bar\lambda$ were a root of unity, an automorphism sending $w_+$ to $-x_*$ would give a conjugate of modulus $e^{3b/2}>1$, which is impossible. Thus $u^2=\lambda/\bar\lambda$ and $u$ are not roots of unity. The orbit $u^n$ is equidistributed around the circle, also along the even indices, by the finite geometric-series form of Weyl's criterion. Each sign in the second line of (5) therefore has natural density $1/2$, including relative to the even integers. The indices with $|\Re(i K u^n/|K|)|<n^{-1/2}$ have density zero by first bounding their tail using any fixed small arc. On their complement $-n^{-1}\log_2|G-r_n|\to\alpha$. It follows in particular that the uniform bound $|G-r_n|\le 2^{-\alpha n+O(1)}$ has the best possible exponential rate for the whole sequence. For either step $j=1,2$, at least one of the two errors at $n,n+j$ is $\gg_j 2^{-\alpha n}$, since the real projections of a unit vector and its rotation by $u^j$ cannot vanish simultaneously. Subsequence-specific extra real precision remains possible.
