# A real bound and nonvanishing on one side

Use $r=6N,\ n=r+1$ and the actual tuple in [the odd estimate](odd.md).
In this note the letters
$$
 (a,b,m,d,e)=\tfrac16(19,22,7,31,34),\qquad s=17/6
$$
are slopes **per $r$**. The actual middle parameter is $rm+\epsilon$.
Use $\Delta$ for (F5). We prove, for $h=11.285$ and
$|\delta|\le\exp(-hr+o(r))$,
$$
 \begin{aligned}
 \log|\Delta(G+\delta)|&\le(-3.75285+o(1))r^2,\\
 \Delta(G+\delta)&>0\quad\text{eventually if }(-1)^\epsilon\delta\ge0 .
 \end{aligned}                                                       \tag{R1}
$$
The upper bound uses $\log0=-\infty$. All estimates apply along any
sequence with these hypotheses.

## 1. Weights and certificate

Define $\ell(x)=x\log|x|$ extended by zero at the origin and put
$$
 \begin{aligned}
 S_0&=[-d,-m]\cup[0,\infty),\\
 F(x)&=\ell(s)+\ell(x+a)+\ell(x+b)+\ell(x+m)
                       -\ell(x)-\ell(x+d)-\ell(x+e),\\
 W(x)&=F(x)-h\mathbf1_{\{x<0\}}.
 \end{aligned}
$$
Use scaled coordinates $x=u/r$ or $x=t_j/r$ for the two sets
of labels in [the moment formula](forms.md). The weights are
$V_u$ on the first set and $8\delta U_j$ for $0\le j\le D$
on the second, with $D=rd-rm-\epsilon$. Uniformly,
$$
 \begin{aligned}
 \log V_u &= r F(u/r)+O(\log(r+u)),\\
 \log |8U_j| &=r F(t_j/r)+O(\log r).
 \end{aligned}                                                       \tag{R2}
$$
Indeed, Stirling gives $\ell(k)-k+O(\log(2+|k|))$ for the
log of $k!$ or $|O_k|$, including the latter for negative $k$
by reciprocity. In (F2) the signed sum of factorial arguments is
bounded and the scaling by $r$ gives the first line. In (F3) the
seven scaled arguments for double poles, up to $O(1/r)$, are
$s,x+a,x+b,-x,-x-m,d+x,e+x$ with the last three in the
denominator. Oddness of $\ell$ gives the same $F$. A bounded
shift of a factorial argument changes the estimate by
$O(\log(2+|k|))$. Also $F(x)=-s\log(1+x)+O(1)$ for $x\ge0$,
by expansion at infinity.

For a compactly supported probability measure $\nu$, write
$$
 U^\nu(x)=\int\log|x-y|\,d\nu(y),\qquad
 I(\nu)=\int U^\nu\,d\nu,\qquad Q(x)=W(x)+2U^\nu(x).
$$
The [trial measure](density.txt) is piecewise uniform, with
density below $1/2$ and support in
$(-d,-b)\cup(0,51)$. The finite certificate in §4 proves
$$
 \begin{aligned}
 I(\nu)&\ge 1.54435,& \sup_{S_0} Q&\le -3.7085,\\
 \inf_{\operatorname{supp}\nu}Q&\ge -3.714,&
 \sup_{[-b,-m]}Q&\le -4.5 .
 \end{aligned}                                                       \tag{R3}
$$
This same measure serves both parts of (R1).

## 2. Controlling the wrong signs

At $\delta=0$ the moment matrix is positive definite. The infinitely
many positive weights $V_u$ test the square of every nonzero real
polynomial of degree at most $r$. By convexity of positive definiteness
in a linear pencil, it suffices for the sign assertion to check
$\delta_*=(-1)^\epsilon\max(|\delta|,e^{-hr})$, which has
$\log|\delta_*|=-hr+o(r)$.

For $j>B=rb-rm-\epsilon$, both $O_{A-j}$ and $O_{B-j}$ in (F3)
have negative subscripts. Their signs give
$\operatorname{sgn}U_j=(-1)^{19N+22N+7N+\epsilon}=(-1)^\epsilon$.
Thus every node whose limit is in $(-d,-b)$ has the desired sign.
All possible negative weights have scaled nodes approaching
$[-b,-m]$. For the endpoint $\delta_*$ the absolute weight $w(x)$
at a scaled node in any fixed compact range satisfies
$$
                     r^{-1}\log w(x)=W(x)+o(1)
$$
uniformly by (R2).

Choose $n=r+1$ points at the quantiles $(i+1/2)/n$ of $\nu$,
$0\le i<n$, taking the left endpoint when an inverse value is
ambiguous and staying on the support. Round each to the nearest
scaled label of its own side. For all large $r$ this moves each by
at most $1/(2r)$ and produces only positive weights. The original
spacing is at least $2/n$, so the rounded labels $x_i$ are distinct
and have spacing at least $1/(2r)$ for large $r$. Their empirical
measures converge weakly to $\nu$, since the unrounded quantiles
have distribution functions within $1/n$ of that of $\nu$.

We record the uniform estimate
$$
           \frac1r\sum_{k\ne i}\log|x_i-x_k|=U^\nu(x_i)+o(1).
$$
For the kernel truncated below at $\log t$ with $0<t<1$, this
follows from continuity on a compact square, by a finite net in
the first variable. Deleting the diagonal then costs $O_t(1/r)$.
For the discarded part, the spacing bounds the loss by
$2r^{-1}\sum_{j=1}^{\lfloor 2rt\rfloor}\log(2rt/j)=O(t)$,
using integration from zero. The bounded density gives the same
$O(t)$ bound for the integral. This also proves continuity of
$U^\nu$. At possible negative nodes $x$ the estimate with
$\log|x-x_k|$ in the sum and $U^\nu(x)$ on the right is uniform
even when omitting any $i$, by a fixed positive distance from
the trial support.

Let $L_i$ denote the Lagrange basis of the $x_i$. For every
possible negative node $x$, the estimates show
$$
 \frac1r\log\frac{w(x)|L_i(x)|^2}{w(x_i)}
     =Q(x)-Q(x_i)+o(1)\le-0.786+o(1).
$$
Here (R3) applies by continuity, including the $O(1/r)$ displacement
at the ends. For any polynomial $f$ of degree at most $r$, interpolate
$f(rx)$ at these $n$ nodes and use Cauchy–Schwarz. The total
absolute contribution of all possible negative weights to the
square of $f$ is at most
$$
             O(rn)e^{(-0.786+o(1))r}
                        \sum_i w(x_i)|f(rx_i)|^2 .
$$
The sum is positive for nonzero $f$. This proves positive definiteness
and hence the second assertion of (R1).

## 3. A logarithmic energy bound for the determinant

Cauchy–Binet gives the sum over sets of $n$ distinct labels of
$$
       \frac{r^{n(n-1)}}{\prod_{i=0}^r(i!)^2}
       \prod_i w_i\prod_{i<j}|x_i-x_j|^2,                              \tag{R4}
$$
where $x_i$ are scaled labels and $w_i$ their signed weights.
The formula follows first for finite sets by the Vandermonde
identity and then by convergence of the moments. Absolute convergence
follows in the same way using absolute weights. The first factor
has log $(3/2+o(1))r^2$ by Stirling.

For clarity about the unbounded support, put $y=x/(6+x)$ and
$\widetilde W(y)=W(x)+2\log(6+x)-\log 6$. For large $r$ the
new coordinates lie in a fixed compact interval. With $n-1=r$,
the product of differences in (R4) transforms exactly into the
product in $y$ with a weight multiplier
$\exp(r(2\log(6+x)-\log6))$ per point.
The function $\widetilde W$ tends to $-\infty$ at $y=1$ since
$s>2$. On the two disjoint ranges in use it is continuous away
from that point.

By (R2) the absolute transformed weights are bounded by
$$
          e^{o(r)} (1+x_+)^{-2}
                    \exp((r-C)\widetilde W(y))
$$
for some fixed $C$, uniformly over all labels. Indeed the positive
side has only a power of $r+u$ to absorb, and there
$\widetilde W=-(s-2)\log(1+x)+O(1)$. On the negative side all
arguments stay in a compact set. The sum of $(1+x_+)^{-2}$ over
the labels is $O(r)$, so the summation adds $o(r^2)$ to the
logarithmic upper bound from a supremum of products.

Take a subsequence approaching the upper limit for this supremum
and pass to a weak limit $\mu$ of the empirical measures on the
compact interval. It is supported on the image of $S_0$ together
with $1$. Truncate $\widetilde W$ and $\log|y-y'|$ from below
at $-M$. Both truncated functions are continuous on the relevant
compact sets, including a small extension at the left endpoint.
For fixed $M$ the diagonal correction costs $O(M/r)$ after division
by $r^2$. Weak convergence and then $M\to\infty$ by monotone
convergence give
$$
 \limsup r^{-2}\log|\Delta(G+\delta)|
       \le 3/2+\int\widetilde W\,d\mu+I(\mu).
$$
We can assume both terms finite.

Let $\widetilde\nu$ be the image of $\nu$. For a compactly
supported signed measure of mass zero with finite mutual energies
of its parts, the logarithmic energy is nonpositive. To see this,
regularize $\log|v|$ by
$$
 \tfrac12\log(v^2+\lambda^2)
 =\log\lambda+\int_0^\infty
      e^{-\lambda t}(1-\cos(tv))\,\frac{dt}{t}
 \qquad(\lambda>0).
$$
Differentiating in $v$ verifies the identity. Integration against
the signed product measure gives the negative of the integral of a
squared Fourier modulus with positive weight. The interchange is
justified by compact support at zero frequency and the exponential
tail. Letting $\lambda$ decrease to zero on each positive
product gives the assertion. It applies to $\mu-\widetilde\nu$
since $\widetilde\nu$ has bounded density and compact support.
Consequently
$$
 \int\widetilde W\,d\mu+I(\mu)
 \le\sup(\widetilde W+2U^{\widetilde\nu})-I(\widetilde\nu)
 =\sup_{S_0}Q-I(\nu).
$$
The first supremum is over the compactified image. The equality
uses $\log|y-y'|=\log|x-x'|+\log6-\log(6+x)-\log(6+x')$,
so the constants cancel. By (R3) the final bound with $3/2$
added is $-3.75285$, proving (R1).

## 4. A rational certificate for (R3)

[The data](density.txt) are a trial measure only. There is no
assumption of equilibrium. In each row $(l_i,r_i,w_i)$ put
constant density $S w_i/M$ on $[l_i/S,r_i/S]$, where
$$
            S=6\,000\,000,\qquad M=\sum_i(r_i-l_i)w_i .
$$
The [checker](real.py) verifies the support, spacing of the
interval interiors and the density bound. Write $b_j$ for jumps
of the tabulated weights at integer coordinates $j$, including
the jumps to and from zero. At $x=X/S$ one has
$$
 \begin{aligned}
 Q(x)&=W(x)-2+\frac{2S}{M}\sum_j b_j\,\ell(x-j/S),\\
 I(\nu)&=-\frac32-\frac1{2M^2}\sum_{j,k}
               b_j b_k(j-k)^2\log\frac{|j-k|}{S}.
 \end{aligned}                                                       \tag{R5}
$$
Zero factors times logs are interpreted by continuity. These follow
by integration once and twice, using the second antiderivative
$v^2(\log|v|-3/2)/2$ of $\log|v|$.

For $x\ge256$, $\log(1+t)\le t$ and
$\log(1+t)\ge t-t^2/2$ for $t\ge0$ give
$$
        x Q'(x)\le -s+\frac{d^2+e^2}{2\cdot256}
                              +\frac{2\cdot256}{256-51}<0 .
$$
For the remaining domain through 256, the checker splits at the
endpoints and every singularity of an $\ell$ term. On a segment
of length $w$ whose distance from the corresponding singularity
is $t$, the error of linear interpolation of that term is at most
$\min(w/2,w^2/(8t))$ with the second bound omitted at $t=0$.
Indeed the second derivative has absolute value at most $1/t$
when $t>0$. The chord error on the positive side decreases with
distance by convexity and the decreasing second derivative,
and on a segment starting at zero it is at most $w/e<w/2$
with $e$ here the base of natural logarithms. Reflection handles
the other side. The checker subdivides until the sum of these
errors weighted by absolute coefficients is at most $1/2000$.
On 2418 resulting segments, endpoint evaluations with that allowance
give all three potential bounds in (R3).

For reproducibility, `atanh2` uses the first 28 terms of
$2\operatorname{atanh}z$ for $0\le z\le1/3$ on integer scale
$A=2^{70}$. Repeated multiplication by $z^2$ and flooring loses
less than two units in each power. Division by the odd denominator
loses less than another unit. The scaled tail is below one by a
geometric bound. Hence the total error is below 170 units. Each
positive logarithm argument in (R5) and in $F$ is $k/S$ with
$k<2^{32}$. Compute $\log k$ as $j\log 2$ plus
$2\operatorname{atanh}((k-2^j)/(k+2^j))$ for $j=\lfloor\log_2 k\rfloor$,
using the same routine for $\log 2$. The error for $\log(k/S)$
is below $20000/A$. The integer checks in `check` bound the
propagated errors in (R5) by $10^{-8}$ using absolute coefficients,
$|x-j/S|<300$ and $|(j-k)/S|\le256$ on the trial support.
All comparisons use rational numbers.
