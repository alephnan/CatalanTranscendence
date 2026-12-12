# Integer substitutions with a unique preimage of the branch point

## Rate check and theorem

A substitution of order $K$ divides the prefix log-rate by $K$
away from finitely many primes. To keep the regular initial value
distinguished, the geometric target is a radius at least
$\alpha e^{c/K}$ at that value, with an absolute $c>0$. We give
$c=1/8$. For $K=38$ and $a=1,b=0$ the [replay](output.txt) gives
the following reduced prefix log-rates for the regularity test with
initial value zero, using the leading coefficient verified below.

| $N$ | 34200 | 68400 | 136800 | Limit |
|---|---:|---:|---:|---:|
| Rate | 0.01926637 | 0.01925982 | 0.01927795 | $31/(42\cdot38)$ |

**Theorem 3 (proved here).** For every integer $K\ge6$ there is an
effectively constructible $P_K\in x^K\mathbb Z[x]$ of order exactly
$K$, degree and log-height $O(K\log K)$, with $P_K(\alpha)=\alpha$.
Use any $a,b$ and the $E,M=7$ function $F_*$ of
[Theorem 2](matching.md). Put
$$
  R=\alpha e^{1/(8K)},\qquad
  F_K=F_*(P_K),\qquad Y_{K,X}=T(x)(X-F_K).
$$
Then $F_K(\alpha)=aG+b\pi^2$ along the real interval. The radius
of $Y_{K,X}$ exceeds $R$ at that value of $X$, and equals $\alpha$
for every other complex $X$. The prefix log-rate of $F_K$ and of
$Y_{K,X}$ at fixed rational $X$ is exactly $31/(42K)$. The
polynomial is independent of $a,b$. The theorem takes $K$ fixed
before the prefix length tends to infinity. The guaranteed radius
is below one, so these estimates alone give no direct radial
irrationality proof.

For comparison, a holomorphic map of order $K$ on $|x|<R'$
bounded there by $1/5$ and fixing $\alpha$ must satisfy
$K\log(R'/\alpha)\le\log(1/(5\alpha))=0.15330\ldots$
by Schwarz's lemma. This bounds the gain within this mapping
condition.

## A bounded analytic map

Use $c=1/8$, $u=x/R$, $a_0=e^{-c/K}$, $\beta=5\alpha$,
$\Delta=-\log\beta$, $q_0=1-1/(10K)$ and $\omega=e^{2\pi i/K}$.
We construct a real Taylor series $h(x)$ of order $K$ mapping
$|x|\le R$ into $|h|<1/5$, with $\alpha$ its only preimage of
$\alpha$ there and this preimage simple. Define
$$
 \begin{aligned}
 \delta_j&=\frac{\sinh(cj/K)}j-\frac{c}{K}q_0^j,\\
 g(u)&=\Delta-c+\frac cK\sum_{\ell=1}^{K-1}
              \frac{1+q_0\omega^\ell u}{1-q_0\omega^\ell u}
                       -2\sum_{j=1}^{K-1}\delta_j u^j,\\
 b_0(u)&=\frac{a_0-u}{1-a_0u}\exp(-g(u)),\qquad
 h(x)=\frac15\frac{\beta-b_0(u)}{1-\beta b_0(u)} .
 \end{aligned}
$$
The sum over $\ell$ is real on real inputs by conjugation.
The constant term of $g$ is $\log(a_0/\beta)$ and for
$1\le j<K$ its $j$th coefficient is
$-2\sinh(cj/K)/j=(a_0^j-a_0^{-j})/j$ by the geometric sum.
These are precisely the positive-degree coefficients through
$K-1$ of $\log((a_0-u)/(1-a_0u))$. Hence $b_0=\beta+O(u^K)$.
At degree $K$ the coefficient of $g$ is $2c(K-1)q_0^K/K$. Thus
$$
 [x^K]h=\frac{\beta R^{-K}}{5(1-\beta^2)}
       \left(\frac{2\sinh c}K+\frac{2c(K-1)}K q_0^K\right)
       >\frac1{10} R^{-K},                                           \tag{12}
$$
using $q_0^K\ge9/10$ and $0.85<\beta<0.86$.

Here are uniform estimates for truncating and rounding. Put
$\rho=1+1/(10000K)$. For $|u|\le\rho$ all fractions in the
sum for $g$ have positive real part. The $\delta_j$ are
nonnegative and
$$
 2\sum_{j<K,\ j\ge1}\delta_j\rho^j
 \le 2e^{1/10000}\left(\sinh c-c+\frac c{20}\right)<0.014.
$$
Indeed $\sinh t/t$ is increasing for $t>0$ and
$1-q_0^j\le j/(10K)$. Using $0.15<\Delta<0.16$ gives
$\operatorname{Re}g>0.011$. Also
$$
 \left|\frac{a_0-u}{1-a_0u}\right|
 \le\frac{\rho-a_0}{1-a_0\rho}
 \le 1.002
$$
by maximizing on the boundary and using $1-a_0\rho>1/(10K)$.
Thus $|b_0|<1$ and $|h|<1/5$ throughout the larger disk.
The only zero of $b_0$ there is $u=a_0$, simple, hence
$h(x)=\alpha$ exactly at $x=\alpha$.

On $|u|=1$ we also have $\operatorname{Re}g<3$. Indeed adding
the missing positive term for $\ell=0$ bounds the real part of
the fraction sum by $K(1+q_0^K)/(1-q_0^K)$, and $q_0^K<0.91$.
Consequently $0.04<|b_0|<0.99$ on this circle. The last fractional
linear map gives
$$
 \frac15-|h|\ \ge\
 \frac{(1-\beta)(1-|b_0|)}{5(1+\beta|b_0|)}>10^{-4},\qquad
 |h-\alpha|\ \ge\ \frac{(1-\beta^2)|b_0|}{10}>10^{-4}.                \tag{13}
$$
All decimal comparisons here use strict inequalities. For example
$\sinh(1/8)-1/8<1/2000$ by its positive series and
$0.15<\Delta<0.16$ follows from $0.1715<\alpha<0.1716$ and
the exponential series.

## Integer coefficients with the exact value at $\alpha$

Expand $H(x)=(x-h(x))/Q(x)$. The zero of $Q$ at $\alpha$ is
removable in $H$. For $|x|=R\rho<0.18$ the identity
$Q=(1-x/\alpha)(1-\alpha x)$ gives
$|Q|\ge(1-0.18\alpha)c/K$, so $|H|\le4K$.
Truncate $H$ through
$$
 D_0=20000K\left(24+2\lceil\log_2 K\rceil\right).
$$
On $|x|\le R$ the omitted tail has modulus at most
$4K\rho^{-D_0}/(\rho-1)<4\cdot10^{-6}$ by Cauchy's estimate
and $\log\rho\ge1/(20000K)$.

The coefficients of $H$ below degree $K$ equal those of $x/Q$
and are integers. Keep them unchanged. Round each remaining
coefficient to an integer within one, obtaining $H_0$. For
instance, approximate each to within $1/4$ and take a nearest
integer to the approximation. Define $P_K=x-QH_0$. Its order is
$K$ by (12), and $P_K(\alpha)=\alpha$. The degree and log-height
bounds follow from the truncation degree and the same Cauchy
estimate on coefficients. On $|x|\le R$,
$$
 |P_K-h|\le (1+6\cdot0.18+0.18^2)
       \left(4\cdot10^{-6}+\frac{0.18^6}{1-0.18}\right)<10^{-4}.
$$
By (13), the maximum modulus principle and Rouché's theorem give
$|P_K|<1/5$ throughout the closed disk, with $\alpha$ the unique
simple preimage of $\alpha$ there.

## Transfer

The quotient $Q(P_K(x))/Q(x)$ is holomorphic and nonvanishing
throughout a neighborhood of $|x|\le R$ by the preimage condition
and the bound on $|P_K|$. Its square root with value one at zero
therefore exists on a slightly larger disk. The identity
$$
 Y_{K,X}(x)=\sqrt{\frac{Q(P_K(x))}{Q(x)}}\,Y_X^*(P_K(x))
$$
proves the regularity assertion for $X=\theta=aG+b\pi^2$.
In particular $F_K(\alpha)=\theta$ by continuation. For every
other $X$ the extra term $(X-\theta)T(x)$ forces radius $\alpha$.

For any rational series $V$ and integer polynomial $P_K$ of
order $K$, $\mathcal D_N(V(P_K))$ divides
$\mathcal D_{\lfloor N/K\rfloor}(V)$. At any prime not dividing
the leading Taylor coefficient $[x^K]P_K$ their valuations agree.
Indeed a first denominator cost reached at index $j$ of $V$ is
then reached at $Kj$ of the composition, where its leading term
has a unit multiplier and earlier terms have smaller cost.
For $F_*$ each of the finitely many remaining primes costs
$O(\log N)$ by the fixed clearings and the lcm bounds.
Multiplication by $T$ preserves prefix denominators and fixed
rational constants cost $O(1)$ in the logarithm. This proves the
rate from Theorem 2.

For the finite rate check, at $K=38$ choose the nearest integer to
(12) as $[x^K]P_K$. This is compatible with the rounding above.
The replay bounds $\alpha$ by integer square roots and $e^{-1/8}$
by consecutive alternating partial sums, using
$R^{-K}=\alpha^{-K}e^{-1/8}$. It verifies the nearest integer and
its coprimality to the seed denominator through degree 3600.
Thus the three displayed prefix denominators follow from the
exact transfer for every choice of the remaining rounded
coefficients. No high-degree polynomial was stored or evaluated.
