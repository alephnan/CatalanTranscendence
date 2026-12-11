# Integer traces and Taylor series for powers of Catalan's constant

## 1. Rate check

The arithmetic question here is whether the reduced Taylor prefix
denominators of a series for $G^m$ can have arbitrarily small exponential
rate with a **fixed open set of continuation** from the expansion point
to the value. Put
$$
 L_N(U)=\operatorname{lcm}_{0\le n\le N}\operatorname{den}([z^n]U),
 \quad \lambda(U)=\lim_{N\to\infty}\frac{\log L_N(U)}{N},
 \quad D(t)=\operatorname{lcm}(1,\ldots,\lfloor t\rfloor).
$$
Use reduced positive denominators, $\operatorname{den}(0)=1$, the empty
lcm $1$ and natural logs. All limits below fix the series and polynomial
first.

For comparison, in the variable of the
[square-lcm theorem](../PER-proposal-alephnan-20261123-square-lcm-rates/denominators.md)
the original square has rate $6$. Its diagonal and arctangent
corrections have infimum $4$ under that theorem's restrictions. The
multiplier $D(n)D(n/2)$ in Calegari–Dimitrov–Tang (CDT), Theorem 2.8.4,
has rate $3/2$. In the new family the square $Z_K^2$ has rate $6/K$ at odd
cutoff $K\ge3$. The margin against $3/2$ is positive for $K\ge5$.
Here are exact reduced lcm calculations with the logarithms rounded.

| $K$ | $\log L_{50}/50$ | $\log L_{100}/100$ | $\log L_{200}/200$ | limit | $3/2-6/K$ |
|---:|---:|---:|---:|---:|---:|
| 3 | 1.663517 | 1.724353 | 1.866296 | 2 | $-1/2$ |
| 5 | 0.889826 | 0.984838 | 1.080544 | $6/5$ | $3/10$ |
| 7 | 0.614775 | 0.606880 | 0.723266 | $6/7$ | $9/14$ |
| 9 | 0.294480 | 0.492871 | 0.567167 | $2/3$ | $5/6$ |

**Decision.** Proceed with the total denominator estimate. Stop the
direct application of CDT to $Z_K^2$. Its coefficient at $Kp-1$ has
denominator divisible by $p^4$ for every sufficiently large prime $p$.
There the CDT multiplier supplies only $p^2$. The analytic hypotheses
of that theorem are also separate. We give **analytic continuation** to
the value. Radial convergence of the original Taylor series there is
not required. Simple dilation would itself reduce the rate, but would
move branch points toward the endpoint. The common domain is essential
to this comparison.

## 2. The result

Let $\chi=\chi_{-4}$ be the real primitive odd character modulo four,
zero on even integers, with no shift. Write
$G=L(2,\chi)$ and $H_m=\sum_{a=1}^m 1/a$.

**Theorem.** For every odd $K\ge3$ the construction below gives three
rational Taylor series at zero, $Z_K(z), A_K(x), B_K(x)$. Each continues
to a neighborhood of the indicated closed disk, independent of $K$.

| series $U$ | disk | value | order at zero | $\lambda(P(t,U(t)))$ |
|---|---|---|---:|---:|
| $Z_K$ | $\lvert z+1\rvert\le1$ | $Z_K(-1)=G$ | $(K-1)/2$ | $4H_m/K$ |
| $A_K$ | $\lvert x-1\rvert\le1$ | $A_K(1)=G$ | $K$ | $2H_m/K$ |
| $B_K$ | $\lvert x-1\rvert\le1$ | $B_K(1)=G$ | $K$ | $2H_m/K$ |

Here $P(t,Y)$ is **any fixed** polynomial over $\mathbb Q$ of degree
$m\ge1$ in $Y$. In particular $P=Y^m$ gives the stated rates for $G^m$.
The series satisfy $A_K(x)=x Z_K(-x^2)$ and
$B_K(1+y)-G\in y^2\mathbb Q[[y]]$. On slightly enlarged closed disks the
suprema are $\le C^K$ for a single constant $C$. There is no uniform
bound independent of $K$ asserted for the suprema or for the rational
denominators of the jets at $1$.

More precisely, if $P$ has **integer** coefficients, then
$$
 L_N(P(t,U(t)))\ \mid\
 \prod_{a=1}^m D\left(\frac{b_N}{Ka}\right)^2,\qquad
 b_N=\begin{cases}
  2N+m & U=Z_K,\\
  N & U=A_K,B_K .
 \end{cases}                                                     \tag{1}
$$
This holds for every $N\ge0$. A common coefficient denominator of a
rational $P$ multiplies the right hand side. For $m=1$ and $U=A_K,B_K$
the arithmetic hypothesis $D(n)D(n/2)[t^n]U\in\mathbb Z$ follows at
every index. For every $m\ge2$ the corresponding hypothesis fails for
$P(t,U(t))$, even with a fixed additional integer multiplier.

## 3. A trace with prescribed initial moments

For $s\in[-2,2]$ let $\rho$ run over the three roots of
$$
 R_s(X)=X^3-(10+s)X^2+10X-1 .
$$
They lie in $(1/12,12)$, are positive and have product $1$. Indeed the
signs at $1/12,1/5,2,12$ are $-,+,-,+$ throughout this interval of
parameters. They and their inverses are algebraic integers when
$s=\zeta+\zeta^{-1}$ for a root of unity $\zeta$. Define
$$
 Q_n(s)=\sum_\rho(\rho^n-\rho^{-n}),\quad
 S_d(n)=\sum_{\zeta^d=1} Q_n(\zeta+\zeta^{-1}).
$$
The power sums show $Q_n\in\mathbb Z[s]$, so $S_d(n)$ is integral.

We will choose signed integers $c_d$ for $1\le d\le K+2$ such that
$$
 \sum d c_d=0,\qquad M(n)=\frac12\sum c_d S_d(n),\qquad
 M(1)=\cdots=M(K-1)=1,\quad M(K)=1+2K.                             \tag{2}
$$
The factor $1/2$ is harmless, as shown next. The use of complete
**sums** matters at the small primes dividing $d$.

Put $P_0(w)=1-10w+10w^2-w^3$. Define $a,b\in w\mathbb Z[[w]]$ by
$$
 \frac{a}{1+a^2}=\frac{w}{P_0(w)},\qquad
 \frac{b}{1+b^2}=\frac{-w^2}{P_0(w)}.
$$
These equations determine integral series recursively with
$a=w+O(w^2)$ and $b=-w^2+O(w^3)$. They are analytic near zero.
Using the roots and their inverses gives the formal identity
$$
 \sum_{n\ge1}Q_n(s)\frac{w^n}{n}
 =\log\frac{P_0(w)+s w^2}{P_0(w)-s w}.
$$
For $s=\zeta+\zeta^{-1}$ use
$1-sa/(1+a^2)=(1-\zeta a)(1-\zeta^{-1}a)/(1+a^2)$ and the same
factorization for $b$. Summing over the $d$th roots and using
$\sum d c_d=0$ cancels the terms independent of $\zeta$. Thus
$$
 \sum_{n\ge1}M(n)\frac{w^n}{n}=\log E(w),\qquad
 E(w)=\prod_{d=1}^{K+2}\left(\frac{1-b^d}{1-a^d}\right)^{c_d}.
                                                                    \tag{3}
$$

Each factor before exponentiation is $1+w^d+O(w^{d+1})$ over the
integers. Inductively choose $c_1,\ldots,c_K$ so the product agrees with
$(1-w)^{-1}$ through degree $K$. Increase $c_K$ by $2$. With
$S=\sum_{d=1}^K d c_d$ set $c_{K+1}=S,\ c_{K+2}=-S$. These last factors
do not change the first $K$ coefficients. Taking the logarithm proves
(2), including the $2K$ increment. The normalized sum in (2) is integral
at **every** index, since $w E'/E$ has integer coefficients.

An additional consequence needed below is
$$
 M(n)\equiv M(n/p)\pmod{p^{v_p(n)}}\quad(p\mid n).                  \tag{4}
$$
Indeed every series $E\in1+w\mathbb Z[[w]]$ has a formal factorization
$\prod_{j\ge1}(1-w^j)^{-e_j}$ with integers $e_j$, by the same
successive-coefficient argument. Therefore $M(n)=\sum_{j\mid n}j e_j$.
The summands lost on replacing $n$ by $n/p$ have $v_p(j)=v_p(n)$.

**Size of the weights.** To check dependence on $K$, temporarily
continue the induction matching $(1-w)^{-1}$ forever, without the
increment or the two balancing terms. For the resulting exponents
$\gamma_d$ put $C_0(v)=\prod_{d\ge1}(1-v^d)^{-\gamma_d}$. Then
$C_0(a(w))/C_0(b(w))=(1-w)^{-1}$. Write $h$ for the local inverse of
$a$, and $\phi=b\circ h$. The identity becomes
$C_0(v)=C_0(\phi(v))/(1-h(v))$. On a sufficiently small disk,
$|\phi(v)|\le|v|/2$ and $|h(v)|\le 2|v|$. Iteration gives a locally
uniformly convergent product of the reciprocal factors
$1/(1-h(\phi^{\circ j}(v)))$, $j\ge0$, with value $1$ at zero.
Its series is the unique formal solution with that value. Thus
$\sum_{d\mid n} d\gamma_d=[v^n]v C_0'/C_0$ grows at most exponentially
by Cauchy's estimate. Möbius inversion gives the same bound for
$\gamma_n$. Including the increment and the balancing terms,
$\sum_{d\le K+2} d |c_d|\le C_1^K$ for some absolute $C_1$.

## 4. The value and a common complex domain

Set $W(T)=(T-1)^2(T+2)/2=1-3T/2+T^3/2$. For positive $n$ write
$w_n=W(M(n))$. This is an integer since either $M(n)-1$ or $M(n)+2$
is even. Define
$$
 A_K(x)=\sum_{n\ge1}\chi(n)\frac{w_n x^n}{n^2},\qquad
 Z_K(z)=\sum_{j\ge0}\frac{w_{2j+1}z^j}{(2j+1)^2}.
                                                                    \tag{5}
$$
In particular $A_K(x)=x Z_K(-x^2)$. The leading coefficients of $Z_K$
and $A_K$ are $2(2K+3)$ and $\chi(K)2(2K+3)$, respectively.

For $u>0$ write $\delta_u$ for unit mass at $u$. For signed measures
with finite support let $*$ be convolution under multiplication, so
$\delta_u*\delta_v=\delta_{uv}$. Define
$$
 \mu=\tfrac12\sum_{d=1}^{K+2} c_d
        \sum_{\zeta^d=1}\sum_{\rho:R_{\zeta+\zeta^{-1}}(\rho)=0}
                (\delta_\rho-\delta_{1/\rho}),\qquad
 \nu=\delta_1-\tfrac32\mu+\tfrac12\mu*\mu*\mu .
$$
The $n$th moments of $\mu,\nu$ are $M(n),w_n$. Both $\mu$ and its
convolution cube reverse sign under inversion. The logarithmic moment
of $\mu$ is zero by the product of the three roots. That of the cube
also vanishes by additivity of the logarithm. In particular $\nu$ has
mass exactly $1$ at $1$. Its support is in $[1/L,L]$ for $L=12^3$,
and its total variation is at most $C_2^K$ by §3.

Let $T(x)=\int_0^x\arctan(t)\,dt/t$ near zero. Integration of the
geometric series twice gives the coefficients $\chi(n)/n^2$ and
$T(1)=G$ by absolute convergence at $1$. Differentiating in $\log u$
and checking at $1$ gives $T(u)-T(1/u)=(\pi/2)\log u$ on $u>0$.
Consequently
$$
 A_K(x)=\int T(u x)\,d\nu(u),\qquad A_K(1)=G.                        \tag{6}
$$
Indeed the integral of $T(u)$ against $\nu-\delta_1$ is half the integral
of $T(u)-T(1/u)$ against that measure. This proves the value without
any equality conjectured for periods.

Each summand is holomorphic on the plane cut along the two imaginary
rays starting at $\pm i/L$ and extending away from zero. This follows
by integrating the branch of $\arctan$ from zero. For $Z_K$ the
corresponding domain is $\mathbb C\setminus[L^{-2},\infty)$, using
oddness in (6) and division by $x$. In the square-series normalization
$F(z)=\sum_{j\ge0} z^j/(2j+1)^2$ one has
$Z_K(z)=\int u F(u^2 z)\,d\nu(u)$. The term $F(z)$ has coefficient one.
The other arguments are algebraic scalings. This changes the class of
admissible corrections.

To obtain rational positive-order jets at the evaluation point, set
$$
 H=10^7,\qquad h(x)=\frac{(H+1)x}{1+Hx},\qquad
 B_K(x)= A_K(x)+A_K(h(x))-A_K(xh(x)).                                \tag{7}
$$
The three arguments equal one at $x=1$. For $\lvert x-1\rvert\le1$ we have
$\Re x\ge0$, and $h(x)$ has positive real part except at $x=0$.
Moreover
$$
 |xh(x)-x|=\frac{|x||x-1|}{|1+Hx|}\le 1/H
 <\sqrt{1+L^{-2}}-1.
$$
The rightmost quantity is the distance of the disk to the two cut rays.
Thus all arguments avoid the cuts on a slightly larger disk by
compactness. The same compactness, now also over $u\in[1/L,L]$ in (6),
gives the asserted exponential bounds for all three series.

With $\mathcal D=x\,d/dx$ we have
$\mathcal D^2 A_K=\int u x/(1+u^2x^2)\,d\nu(u)\in\mathbb Q(x)$.
Indeed the finite sum is invariant under every conjugation in the
splitting field, by the complete root sums. Near $x=1$ integrate twice,
using $dx/x$, to obtain
$$
 A_K(x)=G+\mathcal D A_K(1)\log x+Q(x-1),\qquad
 Q(y)\in y^2\mathbb Q[[y]] .
$$
All terms in $\log x+\log h(x)-\log(xh(x))$ cancel near $1$, proving
the claimed rationality for $B_K$. Its leading coefficient at zero is
that of $A_K$ times $1+(H+1)^K$.

## 5. Every coefficient, including at small primes

For $n\ge K$ odd, let $p\mid n$ and $e=v_p(n)$.
Put $f=\lfloor\log_p(n/K)\rfloor$. If $e>f$, then
$n/p^{f+1}<K$. Telescoping (4) down to that index shows
$M(n)\equiv1\pmod{p^{e-f}}$. Since $p$ is odd, the double zero in $W$
removes at least $2(e-f)$ copies of $p$ from the denominator $n^2$.
For $e\le f$ the full $p^{2e}$ already divides $D(n/K)^2$.
For $n<K$ the coefficient vanishes. We have proved
$$
                D(n/K)^2\, w_n/n^2\in\mathbb Z\quad(n\text{ odd}).
                                                                    \tag{8}
$$
Both substitutions in (7) have integer Taylor coefficients at zero
and positive order, so the same clearing holds for $[x^n]B_K$.
For $Z_K$ replace $n$ in (8) by $2n+1$.

For a product of $j\le m$ terms, order the corresponding indices in
descending order, using $2n_i+1$ in the $Z_K$ case. For any contributing
term of total Taylor degree at most $N$, their sum is at most $b_N$
from (1). The $a$th largest is therefore at most $b_N/a$. Multiplying
(8) proves (1), including shifts from coefficient polynomials. By the
prime number theorem $\log D(t)=t+o(t)$, giving the upper rates.

## 6. Why the rates are sharp for every polynomial

Let $U$ be any of the three series. It is transcendental **as a function**
over $\mathbb C(t)$. The term $T(x)$ in (6) has
$\mathcal D T(x)=\arctan x$ with logarithmic monodromy at $i$.
No other positive scale has a singularity there. The derivative of (7)
retains this monodromy, since $h(i)$ and $ih(i)$ both have nonzero
real part. One may continue from zero along paths avoiding the finite
set of preimages of the branch points, poles and zeros of the
arguments. The two substituted terms are locally regular at $i$ in
each such branch. An algebraic function would have an algebraic
derivative with only finitely many branches there. The assertion for
$Z_K$ follows from $A_K(x)=x Z_K(-x^2)$. This argument concerns no
special value.

For each sufficiently large prime $p$ put
$$
 J_p=\begin{cases}
 (Kp-1)/2 & U=Z_K,\\
 Kp & U=A_K,B_K .
 \end{cases}
$$
Before $J_p$ all coefficients are $p$-integral by (8). At $J_p$ the
valuation is exactly $-2$. In fact $M(Kp)\equiv M(K)\pmod p$ and
$W(M(K))=2K^2(2K+3)$ is a unit for all sufficiently large $p$.
For $B_K$ the only extra factor in the scaled residue is
$1+(H+1)^{Kp}\equiv 1+(H+1)^K\pmod p$, a unit with finitely many
exceptions.

For $1\le a\le m$ put
$$
 P_a(t,Y)=[v^a]P(t,Y+v),\qquad
 r_a=\operatorname{ord}_0 P_a(t,U(t)).
$$
Each $r_a$ is finite by functional transcendence and characteristic
zero. We claim that at $aJ_p+r_a$ the valuation of the coefficient
of $P(t,U)$ is exactly $-2a$, and **all earlier coefficients** have
valuation at least $-2(a-1)$, for all sufficiently large $p$.

To prove this, take $U_0$ to be the truncation to degrees below $J_p$.
Through degree $mJ_p+\max r_a=O(p)$ write $U=U_0+p^{-2}V$.
By (8) both polynomials on the right before the factor $p^{-2}$ have
$p$-integral coefficients, $\operatorname{ord}_0 V=J_p$, and its
initial coefficient is a unit. For $p$ large, $r_a<J_p$, so
$P_a(t,U_0)$ and $P_a(t,U)$ have the same initial term and this fixed
nonzero rational coefficient is also a $p$-unit. In the expansion
$\sum_{j=0}^m p^{-2j}V^j P_j(t,U_0)$ the first term of the $j=a$
summand occurs at the claimed index. All higher summands start later
and lower ones have valuation at least $-2(a-1)$. This proves the claim.
In particular a mixed polynomial can change a bounded offset without
changing the rate.

For $a=1,\ldots,m$, every sufficiently large prime with
$aJ_p+r_a\le N$ contributes at least two **additional** factors to the
prefix lcm at that threshold. The thresholds are strictly increasing
for each such $p$. Sum $2\log p$ over these sets and use
$\sum_{p\le X}\log p=X+o(X)$. This gives the matching lower rates
$4H_m/K$ or $2H_m/K$. Finally, at $mJ_p+r_m=O(p)$ the two CDT lcm
factors together supply at most $p^2$ for $p$ sufficiently large.
The coefficient requires $p^{2m}$, proving the failure for $m\ge2$.
For the square of $Z_K$ the offset $r_2$ is zero.

## 7. Inputs and scope

* The only external asymptotic used above is the prime number theorem
  over all primes, [Selberg (1949), (1.1)–(1.2)](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf).
  The prime-power terms of $\log D(t)$ beyond the first powers cost
  $O(\sqrt t\log t)$. **Source statement checked.**
* [CDT, arXiv:2408.15403v2, Theorem 2.8.4](https://arxiv.org/html/2408.15403v2)
  uses $D(n)D(n/2)$ for every coefficient, holomorphy off $[1,\infty)$
  and continuation along paths outside $\{0,\delta,1,\infty\}$ for
  some real $\delta<1$. **Source statement checked** for comparison.
  Our open sets do not verify these analytic hypotheses.
* The [square-poles package, §3](../PER-proposal-alephnan-20261123-square-poles/denominators.md)
  at `3318d5ee40348ec3703231f5be8726846ec521e3` and the
  [square-lcm-rates package, theorem and §4](../PER-proposal-alephnan-20261123-square-lcm-rates/denominators.md)
  at `a59b9c57f13ff8989510f88c367e0181a1ec88d5` are comparison
  results, treated as unreviewed here. Their fixed families use
  different corrections and radial values. Neither is a premise.
* A second-center comparison is the [delayed-capacity calculation, (D5)](../PER-proposal-alephnan-20261124-swept-contacts/delayed-capacity.md)
  at `3fc0dc1fe8460ae5cbd91954a8cd602610897a52`, treated as unreviewed.
  Its arguments are monomials $a_i u^{N_i}(1-u)^{A_i}$. Equations
  (5)–(7) change the arithmetic through cancellation among scales.
  The size of the source coefficients and the denominators at the
  other center still matter in any interpolation test.

The theorem supplies a denominator input. An application to an
algebraic-degree exclusion would still need a small, **nonzero**
evaluation at $G$ after paying every height cost. No auxiliary form,
degree exclusion or independence statement is inferred here.
