# Transfer of a Taylor zero to the Catalan endpoint

Let $F(z)=\sum_{j\ge0}(-z)^j/(2j+1)^2$, $f(u)=F(u/(2-u))$ and $G=f(1)$. The selected branch of $F$ is holomorphic on $\mathbb C\setminus(-\infty,-1]$ and bounded there by $C=4/3$. The bound, including both sides of the slit, is proved in [PR #55, uniform disk bound](https://github.com/alephnan/CatalanTranscendence/blob/33d24ee9c3bbf806f7750468172ec5da28035d5d/approaches/periods/work/PER-proposal-alephnan-20261124-endpoint-characters/cyclotomic.md). The variable $y=u-1$ centers the coefficient norm at the evaluation point. Write
$$
 P(y,X)=\sum_{i=0}^n\sum_{a=0}^m p_{ia}y^iX^a,\qquad
 H=\max |p_{ia}|,\qquad W(X)=P(0,X).
$$
The coefficients in this note may be complex. Assume $n\ge1$ and $\operatorname{ord}_{u=0}P(u-1,f(u))\ge M$ for an integer $M\ge1$.

## A finite bound at every ratio

Put $\lambda=M/n$ and $v=\min(\lambda/2,1/\sqrt2)$. Then
$$
 |W(G)|\le(n+1)(m+1)HC^m e^{-n A(\lambda)},\qquad
 A(\lambda)=\lambda\log\frac{1+v}{1-v}+2\log(1-v^2).                 \tag{1}
$$
In particular $A(\lambda)>0$ for **every** $\lambda>0$. For $\lambda\le\sqrt2$ the rate is
$$
 (2+\lambda)\log(1+\lambda/2)+(2-\lambda)\log(1-\lambda/2).
$$
It equals $\lambda^2/2+O(\lambda^4)$ at zero. At and above $\sqrt2$ the rate equals $\lambda\log(3+\sqrt8)-\log4$, recovering the full-slit estimate.

To prove (1), temporarily use $w$ for the centered variable and set $z=(1+w)/(1-w)$. The unit circle $|w|=1$ maps to the imaginary axis, the matching point $w=-1$ maps to $z=0$, and $w=0$ maps to $z=1$. For any $\rho>0$ cut the $z$ plane along the two imaginary rays from $\pm i\rho$ away from the origin and along $(-\infty,-1]$. Remove the rays and their finite endpoints. The following maps take the resulting connected domain conformally onto $\Re b>0$:
$$
 q=z+\sqrt{z^2+\rho^2},\qquad r=\sqrt{1+\rho^2}-1,\qquad
 b=\sqrt{q^2-r^2}.
$$
The first map, before removing the real slit, has inverse $z=(q-\rho^2/q)/2$ on $\Re q>0$. Of the two roots of the inverse quadratic, precisely one has positive real part away from the imaginary rays. The real slit maps onto $(0,r]$. Squaring the right half-plane, translating by $-r^2$ and taking the principal square root shows that removing $(0,r]$ gives precisely $\Re b>0$. Write $b(t)$ for $b$ at the real argument $z=t\ge0$. The map
$$
 w=\phi(\zeta),\qquad \zeta=\frac{b-b(1)}{b+b(1)}
$$
is one-to-one on the open unit disk, with $\phi(0)=0$. Every boundary value of $w$ belongs to the unit circle or to $[1,\infty]$. These descriptions follow directly from the inverses and hold on both banks of each cut. Thus for $0\le i\le n$ the function $(\zeta/\phi(\zeta))^n\phi(\zeta)^i$ has modulus at most one. Its apparent singularity at zero is removable. It has a finite limit at each boundary pole of $\phi$ because $i\le n$. The maximum principle now gives the bound throughout the disk.

In this first application take $y=w$, hence $f(1+w)=F(z)$. Multiply $P(w,F(z))$ by $(\zeta/\phi(\zeta))^n$. The resulting holomorphic function is bounded by $(n+1)(m+1)HC^m$. Its zero of order at least $M$ lies at $\zeta_0=(b(0)-b(1))/(b(0)+b(1))$. Dividing by the $M$th power of the disk automorphism vanishing there bounds its modulus at zero by this constant times $|\zeta_0|^M$. Therefore
$$
 |W(G)|\le (n+1)(m+1)HC^m |\phi'(0)|^n
       \left(\frac{b(1)-b(0)}{b(1)+b(0)}\right)^M.
$$
Set $k=\rho/(1+\sqrt{1+\rho^2})\in(0,1)$. Directly $q(1)=\rho/k$, $r=\rho k$ and $q(0)=\rho$. Consequently
$$
 v=\frac{b(0)}{b(1)}=\frac{k}{\sqrt{1+k^2}},\qquad
 |\phi'(0)|=(1+k^2)^2=(1-v^2)^{-2}.
$$
For the derivative use $db/dq=q/b$, $dz/dq=(1+\rho^2/q^2)/2$, $dw/dz=2/(z+1)^2$ and $db/d\zeta=2b(1)$ at zero. The parameter $v$ ranges from $0$ to $1/\sqrt2$. The derivative of the exponent in (1) with respect to $v$ is $(2\lambda-4v)/(1-v^2)$. Maximizing and taking the endpoint limit when needed proves (1).

## A bound uniform at contact just above square root

Suppose $n\to\infty$, $M=o(n)$ and $R=M^2/n\to\infty$, allowing $R=o(\log n)$. For some absolute $K$ and all sufficiently large indices one has
$$
 |W(G)|\le K(1+R)(m+1)HC^m
      \exp\big(-R/2+O(R(M/n)^2)\big).                                  \tag{2}
$$
The constant in the $O$ term is absolute. In particular, $m+\log H=o(R)$ gives $|W(G)|\le\exp[-(1/2-o(1))R]$ for nonzero integral $P$. The proof below removes the factor $n+1$ in (1), which matters when $R$ increases slowly.

For $0<c\le1/8$, contract the centered variable by $y=-c+(1-c)w$ and keep the same cut domain and the same $z=(1+w)/(1-w)$. Now $z$ parametrizes $w$ and the actual function in the form is $f(1+y)=F((1+y)/(1-y))$. It is bounded by $C$ throughout the domain because $w$ avoids $[1,\infty)$ and $y$ avoids $[1-2c,\infty)$. The matching point stays at $w=-1$. The evaluation point $y=0$ is $w_*=c/(1-c)$ and corresponds to $z=T=1/(1-2c)$.

Put $h=\zeta/w$, continued at its removable zero-over-zero. The analytic multiplier $(1+w)^2h^{n+2}$ gives the uniform bound
$$
 |(1+w)^2h^{n+2} P(-c+(1-c)w,f(1+y))|
 \le (4/c)(m+1)HC^m.                                                    \tag{3}
$$
Indeed on $|w|=1$,
$$
 1-|y|^2=c(1-c)|1+w|^2,\qquad
 |1+w|^2\sum_{i=0}^n|y|^i\le \frac{2}{c(1-c)}\le\frac4c.
$$
On the other boundary $w\ge1$ the inequalities $0\le y/w\le1-c$, $|h|=1/w$, and $(1+w)^2/w^2\le4$ give the same bound. These estimates first apply to the analytic factors multiplying each $X$ column, or to their coefficient sums with fixed $X$ of modulus at most $C$. Each factor extends continuously at boundary poles by the two extra denominator powers. The maximum principle and the uniform bound on the actual $F$ prove (3). Removing the order-$M$ zero in the half-plane by its Blaschke factor now gives
$$
 |W(G)|\le (4/c)(m+1)HC^m(1+w_*)^{-2}
       h_T^{-n-2}\left(\frac{b(T)-b(0)}{b(T)+b(0)}\right)^M,\quad
 h_T=\frac{b(T)-b(1)}{b(T)+b(1)}\frac{T+1}{T-1}.                      \tag{4}
$$
Here $h_T>0$ and $1<T\le4/3$.

As $\rho\to0$, uniformly for these $T$,
$$
 \log(h_T^{-1})=\frac{\rho^2}{2T}+O(\rho^4),\qquad
 \log\frac{b(T)+b(0)}{b(T)-b(0)}=\frac{\rho}{T}+O(\rho^3).
$$
In detail $b(0)=\rho+O(\rho^3)$ and $b(t)=2t+\rho^2/(2t)+O(\rho^4)$ on $1\le t\le4/3$, with the same uniform remainder order after one $t$ derivative. This follows by Taylor expansion of the explicit square roots on a compact neighborhood away from their zeros. The difference quotient $(b(T)-b(1))/(T-1)$ is consequently $2-\rho^2/(2T)+O(\rho^4)$ even as $T\downarrow1$. The sum quotient $(b(T)+b(1))/(T+1)$ equals $2+\rho^2/(2T)+O(\rho^4)$. Their quotient gives the first logarithm, and $b(0)/b(T)=\rho/(2T)+O(\rho^3)$ gives the second.

Take $\rho=M/n$ and $c=1/[8(1+R)]$. The exponent from (4) is $-R/(2T)+O(R\rho^2+\rho^2)$. Since $1/T=1-2c$ and $cR\le1/8$, this proves (2).

## The leading constant and its limitation

The coefficient $1/2$ in (2) is optimal for estimates homogeneous in $H$ that apply to all matching forms in this regime. [PR #50, scalar extremal proposition (9)](https://github.com/alephnan/CatalanTranscendence/blob/5ea4151ab11796324948e60a2570ac002dc86ffe/approaches/periods/work/PER-proposal-alephnan-20261124-continuation-jets/scalar.md) supplies a rational scalar $B(y)$ with $B(0)=1$, $(1+y)^M\mid B$ and
$$
 H(B)\le \|B\|_2=\frac{\sqrt{(n-M)!(n+M)!}}{n!}.
$$
The logarithm of the last quantity is one half the sum, for $j=1,\ldots,M$, of $\log[(n+j)/(n+1-j)]$. For $M=o(n)$ this equals $(1+O(M/n))M^2/(2n)$ by expansion around $1$, with the same relative error uniformly in the summands. Apply any stronger proposed homogeneous upper bound for $|B(0)|/H(B)$ to this rational example. Clearing denominators leaves the ratio unchanged. This comparison places no lower bound on the height of a selected lift that only needs one particular modular endpoint.
