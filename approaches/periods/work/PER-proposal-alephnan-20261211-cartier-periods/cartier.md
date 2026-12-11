# Odd primes in the cubic recurrence

Use the notation of [the descent](descent.md). To avoid conflict with the conic coordinate $p$, write $\ell$ for an odd prime greater than $3$, $h=(\ell-1)/2$, $\chi=(-1)^h$. All congruences of series use ordinary coefficients at the origin. Computations involving $i,s$ can be made in the algebraic closure of the residue field with either choice of each root. The conclusions therefore hold at every prime over $\ell$.

**Lemma.** $A_s$ is integral at every odd prime and $\operatorname{lcm}(1,\ldots,n)^2 b_n$ is integral at every odd prime. For $0\le j,m<\ell$ the recurrence solutions satisfy
$$
 \begin{aligned}
 a_{m\ell+j}(s)&\equiv a_j(s)a_m(\chi s),\\
 \ell^2 b_{m\ell+j}(s)&\equiv a_j(s)\chi b_m(\chi s)\pmod\ell .
 \end{aligned}                                                    \tag{9}
$$
The $s$ argument indicates which root is used in [(1)](proof.md). The second line concerns poles of the actual inhomogeneous solution.

## Homogeneous factor

Integrality of $A_s$ follows from (7) and integral reversion of $x=uQ/P$. Define
$$
          H(t)=\sum_{j=0}^h\binom{2j}j^2(t/16)^j .
$$
One has $E(t)=H(t)E(t^\ell)$ modulo $\ell$. This follows by extracting binomial coefficients from $(1+X)^{m\ell+j}=(1+X^\ell)^m(1+X)^j$ in characteristic $\ell$. A carry in doubling a digit gives a zero. The polynomial $H$ solves $\mathcal L H=0$ modulo $\ell$ and its coefficients are $\binom hj^2$ there. Thus $H(1/t)=t^{-h}H(t)$ and $H(1-t)=\chi H(t)$ by the equation and the value at zero, using $\sum\binom hj^2=\binom{2h}h\equiv\chi$.

In the residue field choose $s'$ among $s,-s$ such that $(s')^\ell=\chi s$. Then $\lambda_{s'}^\ell=\chi\lambda_s$ since $i^\ell=\chi i$. Consider
$$
 J_*=\frac{A_s(x)}{A_{\chi s}(x^\ell)}
      =\frac{D_s}{D_{s'}^\ell} H(t).
$$
Under $S$ the factor $H(t)$ is multiplied by $\chi v^{1-\ell}$ and $D_s/D_{s'}^{\ell}$ by $\chi v^{\ell-1}$. Thus $J_*$ is invariant. The extension from $x$ to $u$ has degree three and $S$ has order three, so $J_*$ belongs to the rational function field of $x$. Using (7) instead gives
$$
 J_*=\frac{P}{1-(1-s)u}
       \left(\frac{1-(1-s')u}{P}\right)^\ell H(-4u^4).
$$
The roots of $P$ and infinity lie over $x=\infty$, each with multiplicity one. At these points the pole order is at most $\ell-1$, since $\deg_u H(-4u^4)=2(\ell-1)$. The only other candidate is a simple pole at $u=1/(1-s)$, a triple ramification point by (8). Its order would have to be a multiple of three, so it is absent. Hence $J_*$ is a polynomial of degree at most $\ell-1$. Its first $\ell$ coefficients are exactly those of $A_s$, proving the first identity of (9).

## Cartier calculation for the two primitives

Let $f=V(t)/E(t)$ and $d=W(w)/E(t)$. For $f$ use variable $z=t$, for $d$ use $z=w$, and let $\partial=z\,d/dz$. In both cases the homogeneous Wronskian gives
$$
 \partial[(1-t)E(t)^2\partial y]=U,\qquad
 \begin{array}{c|cc}
 y&f&d\\ \hline
 U&-tE(t)/(16v)&-w E(t)/4 .
 \end{array}                                                       \tag{10}
$$
The two constants of integration are zero. Both $U$ and $C=1/((1-t)E(t)^2)$ are integral at odd primes. Integrating twice with respect to $\partial$ costs at most $\operatorname{lcm}(1,\ldots,n)^2$ through index $n$. This persists under the integral substitutions in (6) and multiplication by $A_s$, proving the denominator assertion.

Write $\mathcal C(\sum u_n z^n)=\sum u_{\ell n}z^n$ for coefficient extraction in characteristic $\ell$. Then
$$
 \mathcal C(C)=C,\qquad
 \mathcal C(U)=\eta U,\qquad \eta=\chi\ \text{for } f,\quad \eta=1\ \text{for } d .
$$
For the second equality use $E(t)=H(t)E(t^\ell)$. In the first case $1/v=(1-t)^h/v(t^\ell)$, and the only positive multiple of $\ell$ in $tH(t)(1-t)^h$ is at $\ell$ with coefficient $\chi$. In the second case $wH(w^2)$ contributes coefficient one at $\ell$.

For the first equality work in $t$. In the partial fractions of $1/[t(1-t)H(t)^2]$ the simple terms at $0,1$ are $1/t,1/(1-t)$. The roots of $H$ are simple since a multiple root away from $0,1$ contradicts the differential equation in degree below $\ell$. At each such root the residue is zero by
$t(1-t)H''+(1-2t)H'=0$ there. The remaining double poles contribute nothing to coefficients at $\ell n-1$ because the derivative of a Laurent series has zero coefficients there. Multiplying by $t$ and applying extraction proves $\mathcal C(1/((1-t)H^2))=1/(1-t)$. The factor $1/E(t^\ell)^2$ gives the result. Extraction commutes with replacing $t$ by $w^2$ as $\ell$ is odd.

Let $I=\partial^{-1}U$ with zero constant. Through degree $\ell^2-1$, $\ell I\equiv\eta I(z^\ell)$ modulo $\ell$. Therefore $\ell^2 y$ is supported modulo $\ell$ on multiples of $\ell$, and
$$
 \partial\mathcal C(\ell^2 y)
       =\mathcal C(\ell C I)=\eta C I=\eta\partial y
$$
through compressed degree $\ell-1$. The first equality is coefficientwise, since dividing the index by $\ell$ cancels one power in $\ell^2$. The second uses $\mathcal C(C(z) I(z^\ell))=\mathcal C(C)I(z)$. Thus $\ell^2 y(z)\equiv\eta y(z^\ell)$ to the stated precision. All right sides at $z^\ell$ in this argument only use coefficients of index below $\ell$.

## The sign change

Apply (10) to the four terms of $Y_s/E-X_s$ using (6) and the Landen identities. Their nonconstant series, in order, are $f(t),d(w),f(\Lambda(w)),d(p^2)/2$, where $\Lambda(w)=4w/(1+w)^2$ is the rational Landen map. On applying the congruence each $f$ acquires $\chi$ and each $d$ acquires $1$. The outer coefficients $\lambda^2,-i\lambda^2,-i\lambda,i$ stay unchanged. Inside the rational arguments $u(x)^\ell=u(x^\ell)$ and $p^\ell=(1+\chi i)u(x^\ell)$ modulo the prime.

For $\chi=1$ this proves the desired compression directly. For $\chi=-1$, work in the compressed variable and replace $p$ by $-ip$. This takes $t$ to $t'=-t/(1-t)$ and $(w,v)$ to $(-iw/v,1/v)$. Direct differentiation gives
$$
 \mathcal L[v^{-1}y(t')]=-v^{-3}(\mathcal L y)(t'),\qquad E(t')=v E(t).
$$
The last identity follows by regularity and the initial value. Before this change the forcing, in units of $-1/16$, of the signed combination multiplied by $E$ is
$$
 -\lambda^2/v-i\lambda^2/w+i\lambda/[w(1+w)]+i/[v(1+v)] .
$$
After substitution and multiplication by $-v^{-3}$ it becomes
$$
 -\lambda^2/[w(1+w)]+\lambda/w+i\lambda/v-i/[v(1+v)]=-f_{-s},
$$
where $f_{-s}$ is defined in (8) and $\lambda_{-s}=-1/\lambda_s$. Both constant-free germs have zero initial value. The homogeneous equation has only one regular solution up to a scalar, so this identifies the transformed germ in characteristic zero before reduction. In either case
$$
       \ell^2 B_s/A_s\equiv \chi (B_{\chi s}/A_{\chi s})(x^\ell)
                             \pmod{\ell,x^{\ell^2}} .
$$
Multiplying by $A_s=J_* A_{\chi s}(x^\ell)$ proves (9).
