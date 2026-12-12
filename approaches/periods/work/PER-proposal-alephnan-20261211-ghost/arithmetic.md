# Exact prime thresholds

We prove parts 2 and 3 of [Theorem 1](proof.md). In each coordinate
we compute reduced denominators at a fixed prime. Multiplication by
an integral unit series with integral inverse preserves all prefix
denominators, by applying both series in turn. Substitution of a
zero-constant integral series with unit linear coefficient likewise
preserves them by recursive inversion.

## 1. A finite test at the basepoint

We first work at an odd prime $p$ and with a general factorization
$$
 C(z)=c z^d\prod_\lambda(1-\lambda z)^{e_\lambda},\qquad
 C(1)=1,\qquad
 C^{[p]}(z)=c^p z^d\prod_\lambda(1-\lambda^p z)^{e_\lambda}.           \tag{6}
$$
All products are finite. The exponents are integers. Use as coefficient
ring $\mathcal O$ the integral closure of $\mathbb Z_{(p)}$ in a
number field containing the parameters. Assume that $c,\lambda$ and
$1-\lambda$ are units there. We use divisibility by $p^k$ in this
ring, with the usual interpretation for negative $k$. On rational
coefficients this agrees with $\nu_p(p)=1$ since a rational number
integral over $\mathbb Z_{(p)}$ belongs to $\mathbb Z_{(p)}$.

Use $Z=z-1$ and the zero-constant logarithm. Define
$$
 \begin{aligned}
 f(Z)&=\int_1^{1+Z}\log C(z)\,\frac{dz}{z},\qquad
 r_\lambda=-\frac{\lambda}{1-\lambda},\\
 A_m&=d+\sum_\lambda e_\lambda r_\lambda^m,\qquad
 S_n=\sum_{1\le m<n} A_m/m.
 \end{aligned}
$$
Expansion at $Z=0$ gives
$$
 m[Z^m]\log C(1+Z)=(-1)^{m+1}A_m,\qquad
 [Z^n]f=(-1)^n S_n/n\quad (m,n\ge1).                                  \tag{7}
$$
Suppose $A_1=0$. Then $S_p,S_{2p}$ are integral because
$A_p\equiv A_1^p\equiv0\bmod p$. We claim
$$
 \begin{aligned}
 S_p&\equiv-\frac{C^{[p]}(1)-1}{p},\\
 S_{2p}-S_p&\equiv
   \frac1p\left(z\frac{d}{dz}\log C^{[p]}(z)\right)_{z=1}
                    \pmod p .                                        \tag{8}
 \end{aligned}
$$
In particular a first cost at $p$ is avoided exactly when
$C^{[p]}(1)\equiv1\bmod p^2$.

For the proof let $U(r)=r^p+(1-r)^p$. By the binomial theorem,
$$
 H(r)=\sum_{m=1}^{p-1}r^m/m\equiv(1-U(r))/p\pmod p .
$$
Here $(1-U(r))/p$ is an integer polynomial. Since $H(1)\equiv0$
and
$$
 U(r_\lambda)=\frac{1-\lambda^p}{(1-\lambda)^p},\qquad
 C^{[p]}(1)=\prod_\lambda U(r_\lambda)^{e_\lambda},
$$
the first formula in (8) follows by expanding the product modulo
$p^2$. For the second, split off $m=p$, reduce the denominators
$p+m$ to $m$ in the remaining sum, and obtain
$$
 S_{2p}-S_p\equiv A_p/p+\sum_\lambda e_\lambda
                           r_\lambda^p H(r_\lambda)\pmod p .
$$
After multiplication by $p$ the right side becomes
$d+\sum e_\lambda r_\lambda^p(2-U(r_\lambda))$ modulo $p^2$.
Since $U\equiv1\bmod p$, replace $2-U$ by $1/U$. Now
$r_\lambda^p/U(r_\lambda)=-\lambda^p/(1-\lambda^p)$, proving (8).

## 2. Application to the four factors

Apply (6) to either $C$ or $C_+$ of
[equation (4)](proof.md), using [the angle factors](angles.md) and
$$
 \begin{aligned}
 R_A&=\frac{1+i}{4z}(1+z)(1-iz),\\
 R_B&=\frac{1+i}{2z}(1-iz^2),\\
 C_n&=2(1-\lambda z^n)(1-\bar\lambda z^{-n}),
                \qquad \lambda=(1-i)/2,\quad n=1,-3 .
 \end{aligned}
$$
The displayed constants and parameters are units for every odd
$p$. Rewriting negative powers by
$1-\eta z^{-k}=-\eta z^{-k}(1-\eta^{-1}z^k)$ and factoring the
positive powers over a splitting field gives (6). The factors
$1-\lambda'$ in (6) are units since their products for each
polynomial are units by evaluation at one.

Since $z^2=\sqrt{1-s^2}+is$, the series
$Z=z-1=2ix+O(x^2)$ is integral with unit linear coefficient for
every odd $p$, by successive square roots with constant one.
Also $U_0(x)=-f(Z)/(4i)$. Thus we can work entirely with (7).
From $(L,L_+)=(-216,24)x^2+O(x^3)$ we get $A_1=0$ in both cases
and respective values $A_2=-108,12$.

For now let $p\ge5$. In applying (6) to a binomial $1-\eta z^k$
with $\gcd(p,k)=1$ we can simply replace $\eta$ by $\eta^p$.
Indeed $p$th powers permute the $k$th roots of unity for $k>0$,
and the rule for negative $k$ follows by the same rewriting as above.
For the torsion products $R_A^{48}R_B^{-104}$ and
$R_A^{48}R_B^{-24}$ the operation in (6) replaces $i$ by $i^p$
and multiplies by $2^{-20(p-1)}$ and $2^{-60(p-1)}$ respectively. To see the constant, the
leading factors $(1+i)/4,(1+i)/2$ have moduli $2^{-3/2},2^{-1/2}$
and phases eighth roots of unity. Both exponents are multiples of
eight. The logarithmic derivatives with respect to $\log z$ at
one are respectively $80i^p$ and zero, since $zW'(z)|_{z=1}=-i$.

Write $\lambda^p=\tau(1-i^p)/2$ with
$\tau=\pm2^{-(p-1)/2}\in\mathbb Q$, as follows by taking powers of
$(1-i)/2$. Its conjugate has the same $\tau$. Reduction modulo $p$
gives $\tau\equiv1$ by the binomial theorem. Then
$$
 \begin{aligned}
 C_n^{[p]}(1)&=2^p(1-\lambda^p)(1-\bar\lambda^p)
             =2^{p-1}\big(1+(\tau-1)^2\big),\\
 \left(z\frac{d}{dz}\log C_n^{[p]}\right)_{z=1}
       &=\frac{2n i^p\tau}{1+(\tau-1)^2}.
 \end{aligned}
$$
Consequently the full product satisfies
$$
 C^{[p]}(1)=\big(1+(\tau-1)^2\big)^{20}\equiv1\pmod{p^2}.
$$
As $\tau^2=2^{1-p}$, we have
$\tau-1\equiv-pq_p(2)/2\bmod p^2$. The weighted sum of the two
integers $n$ is $5-45=-40$. Equation (8) now gives
$$
 S_p\equiv0,\qquad S_{2p}\equiv
 \frac{80i^p}{p}\left(1-\frac{\tau}{1+(\tau-1)^2}\right)
        \equiv40i^p q_p(2)\pmod p .                                   \tag{9}
$$
For $C_+$ let $\Xi=\{1,e^{i\pi/3},e^{-i\pi/3}\}$ and
$J(v,w)=\prod_{\xi\in\Xi}(2-2v\xi w+v^2\xi^2)$. The $p$th powers
permute $\Xi$, so (6) sends $C_1C_6^*$ to
$2^{3(p-1)}J(\tau,W_p(z))$, where $W_p$ replaces $i$ by $i^p$
in $W$. Expanding at $v=1$ gives
$$
 J(v,1)=1-2(v-1)+O((v-1)^2),\qquad
 J_w(v,1)=8(v-1)+O((v-1)^2).
$$
For example, the product of the two nonreal factors is
$4-4vw-2v^2+4v^2w^2-2v^3 w+v^4$. Therefore
$C_+^{[p]}(1)=(\tau^2J(\tau,1))^{15}\equiv1\bmod p^2$. In (8)
the logarithmic derivative in the second line now gives
$$
 S_{2p}\equiv -\frac{15 i^p J_w(\tau,1)}{pJ(\tau,1)}
             \equiv 60i^p q_p(2)\pmod p,\qquad S_p\equiv0\pmod p .
$$
The two values $40,60$ have the same prime divisors above three.
This is where the prime-dependent shift in (2) enters.

## 3. All prime powers for $p\ge5$

For $h\ge1$ there is an elementary lifting identity
$$
 A_{p^h}/p\equiv (A_p/p)^{p^{h-1}}\pmod p .
$$
In fact
$$
 V((X_\lambda))=
 \frac{d+\sum e_\lambda X_\lambda^p-
              (d+\sum e_\lambda X_\lambda)^p}{p}
$$
is an integer polynomial. Evaluate it at $r_\lambda^{p^{h-1}}$.
The subtracted term divided by $p$ vanishes modulo $p$, since
$A_{p^{h-1}}\equiv A_1^{p^{h-1}}\equiv0\bmod p$. Reduction of $V$
commutes with powering by $p$ in characteristic $p$. This proves
the identity. The same argument works with $A_{mp^h}$ in place of
$A_{p^h}$ if $A_m\equiv0\bmod p$, by replacing $r_\lambda$ by
$r_\lambda^m$.

Keep the terms divisible in index by $p^{h-1}$ in each sum below.
All others disappear modulo $p$ after rescaling. At the one index
$p^h$ in the second sum use the lifting identity. This gives
$$
 p^{h-1}S_{p^h}\equiv S_p^{p^{h-1}},\qquad
 p^{h-1}S_{2p^h}\equiv S_{2p}^{p^{h-1}}\pmod p .                      \tag{10}
$$
We record all bounds for $n$ in the range $p^h\le n<p^{h+1}$,
calling an upper bound on the denominator exponent a cost.

* At $n=p^h$, (9) and (10) give cost at most $2h-2$ in (7).
  For $p^h<n<2p^h$ every summand of $S_n$ is in
  $p^{1-h}\mathcal O$, using $p\mid A_{p^h}$ at the only possible
  exceptional index. As $\nu_p(n)\le h-1$, the same cost holds.
* At $2p^h$ the cost is at most $2h-1$, attained exactly when
  $\epsilon_p=0$ by (9) and (10). For $2p^h<n\le3p^h$ the only
  summand of $S_n$ surviving modulo $p$ after multiplication by
  $p^h$ is $A_{2p^h}/2$, a unit since $A_2=-108$ or $12$.
  The cost is exactly $h+\nu_p(n)$. The first index after $2p^h$
  giving $2h-1$ is $2p^h+p^{h-1}$. The first giving $2h$ is
  $3p^h$.
* For $3p^h<n<p^{h+1}$ every $m<n$ and $n$ have valuation at
  most $h$, giving cost at most $2h$.

The coefficients for $n<p$ are integral directly. The bounds prove
(2) for $A,E$ at these primes and the clearing by $D(N/2)D(N/3)$.

For an additional check define $\chi_p=(-1)^{(p-1)/2}$. At $h=1$
the proof gives the following rational congruences, also checked
by the [replay](replay.py).
$$
 \begin{aligned}
 p[x^{2p}]T(A,E)&\equiv(20,30)\chi_p q_p(2),\\
 p^2[x^{3p}]T(A,E)&\equiv(36,-4)\chi_p,\\
 p[x^{2p+1}]T(A,E)&\equiv(108,-12)\qquad(\epsilon_p=1)\pmod p .
 \end{aligned}
$$
Indeed $pS_{2p+1}$ and $pS_{3p}$ are both congruent to $A_2/2$
modulo $p$, namely $-54$ for $A$ or $6$ for $E$. At a first
cost the formulas transfer to $TU_0$ by
multiplication by $-(2i)^n/(4i)$ since the earlier coefficients have
lower cost. The first congruence is zero on both sides when the
cost is delayed.

## 4. The prime three

First consider $A$. For later use let $h_j=j[x^j]L$. From $P=(1+3x)^3-32x^3$ we have
$$
 h_j=-6+104(-1)^j-5^{j+1}-15 b_j,\qquad
 b_j=\sum_{\xi^3=1}(q\xi-3)^j,\qquad q=\sqrt[3]{32}.
$$
Expanding powers shows $b_j$ is an integer and
$b_j\equiv3(-3)^j\bmod32$. In particular $3\mid h_j$ for all $j$.
By the chain rule this implies $3\mid A_j$ for all $j$ in (7).
Indeed $Z\,dL/dZ=(Zx'/x)\,x\,dL/dx$ under the integral inverse
substitution $x=x(Z)$, and $Zx'/x$ is integral at three.

We need only the two initial residues
$$
 A_3\equiv A_6\equiv6i\pmod9 .
$$
For a short check, let $v_0=2$, $v_1=1-i$ and
$v_j=(1-i)v_{j-1}-(1-i)v_{j-2}/2$. These are the power sums for
the two linear factors of
$1+(1-i)Z+(1-i)Z^2/2=(1+Z)R_B$. Factoring $(1+Z)R_A$ and
$(1+Z)C_1$ similarly, one obtains
$$
 A_j\equiv48(2^{-j}+\lambda^j-1)
        -104(v_j-1)+5(i^j+(1+i)^j-1)\pmod9 .
$$
The omitted $C_{-3}$ contribution carries a factor $15$ and another
factor $3$ from differentiating $z^{\pm3}$. Substitution of $3$ and
$6$ gives the displayed residues.

For $h\ge1$ the lifting identity in §3 now gives
$$
 A_{3^h}/3\equiv A_{2\cdot3^h}/3
       \equiv(2i)^{3^{h-1}}\pmod3 .
$$
Thus for $3^h<n\le2\cdot3^h$ the sum $3^{h-1}S_n$ is a unit, from
the index $3^h$ alone. For $2\cdot3^h<n\le3^{h+1}$ it vanishes
modulo three since the two leading terms have relative multipliers
$1,1/2$. In the first interval the cost in (7) is $h-1+\nu_3(n)$.
It first reaches $2h-2$ there at $4\cdot3^{h-1}$ and $2h-1$ at
$2\cdot3^h$. In the second interval it is at most $2h-1$, including
the right endpoint. The initial $n\le3$ are integral. This proves
the stated positive thresholds at three.

For $E$ every exponent of $C_+$ in (4) is divisible by three.
Write $\widetilde A_m=A_m/3$ for the integral moments of the
corresponding product with exponents divided by three.
Then $\widetilde A_1=0$, $\widetilde A_2=4$. Reduction modulo
three gives $\widetilde A_{3^h}\equiv0$ and
$\widetilde A_{2\cdot3^h}\equiv1$. Hence on
$3^h\le n\le2\cdot3^h$ each summand in $S_n$ has valuation at
least $2-h$ for $h\ge1$. On $2\cdot3^h<n\le3^{h+1}$ the sum
has valuation exactly $1-h$, from the index $2\cdot3^h$ alone.
Consequently the cost stays at most $2h-2$ until the right endpoint
$3^{h+1}$, where it jumps to $2h$. This proves the two simultaneous
thresholds for $E$.

## 5. The prime two

The formula for $h_j$ and $b_j\bmod32$ gives
$$
 h_j\equiv
 \begin{cases}
   16& j\text{ even},\\
    0& j\text{ odd}
 \end{cases}\pmod{32}
$$
by checking the eight residues of $j$ modulo eight. The same
congruence holds for $h_j=j[x^j]L_+$ since the logarithmic
derivative of $1-64x^3/(1-x)^3$ is zero modulo $64$ and the
first term of $L_+$ contributes $48$ for even $j$. Put
$V(x)=\arcsin(s)/4=\sum_{j\ge1} v_j x^j$, so $V'=T/(1-x)$.
The coefficients are integral at two and $v_j\equiv j\bmod2$.
Indeed integrating the binomial series gives
$$
 V=\sum_{m\ge0}\frac{\binom{2m}{m}4^m}{2m+1}
                  \left(\frac{x}{(1-x)^2}\right)^{2m+1}.
$$
It follows that
$$
 [x^n]U_0=-\sum_{1\le j<n}\frac{h_j v_{n-j}}{2}
                           \left(\frac1j-\frac1n\right).
$$
Each summand has valuation at least $3-\max(\nu_2(j),\nu_2(n))$.
For $n=2^h$ with $h\ge1$ we gain one further factor of two from
$h_j$ if $j$ is odd, or $v_{n-j}$ if $j$ is even. At $n=2^h+1$
only $j=2^h$ has valuation $3-h$ as a summand, since $v_1=1$ and
$h_{2^h}$ has valuation four. These bounds give the first cost
$k\ge1$ at $2^{k+3}+1$.

## 6. Adding the companion

All thresholds found for $A,E$ are at or beyond those of
$D(N/2)D(N/3)$. The series $B$ has prefix multiplier $D(N/4)^2$
directly from (1) and $t\in2x\mathbb Z[[x]]$. For $p\ge5$ it
has cost at most $2j-2$ through $3p^j$. At two it is integral
because $2^{rk}/k^2$ is integral there for all $r\ge4$, $k\ge1$.

At three the coefficients $90,-144,60$ have valuations $2,2,1$.
Through $4\cdot3^j$, only the term with $t^4$ can use an index
$k$ divisible by $3^j$ in the dilogarithm expansion. Its cost is
at most $2j-2$, and the other terms cost no more. Thus $bB$
cannot alter the first occurrences in $aU_0$ when $p\nmid a$.
The multiplier applies even when $p\mid a$. Multiplication by $T$
preserves all prefixes and $XT$ is integral coefficientwise in $X$.
This proves part 2.

## 7. Polynomials of fixed degree

Consider $H(x,U)$ from [Theorem 1](proof.md). For the upper bound
take integral data. In a product term each factor of $U$ receives
one denominator charge at $2p^h$ and a second at $3p^h$ for every
fixed prime power $p^h$, by the preceding multiplier. To receive
$2j$ charges at this power requires total degree at least $3jp^h$,
and $2j-1$ charges require at least $(3j-1)p^h$. Indeed two charges
in the same factor use less degree than two single charges. Adding
the bounds over $h$ gives the product multiplier of part 3.
Fixed rational coefficients and initial values incur the fixed
additional clearing stated there.

For the reverse bound set $H_j(x,Z)=[v^j]H(x,Z+v)$ and
$d_j=\operatorname{ord}_0 H_j(x,U)$, $1\le j\le m$. These are
finite since $U$ has infinite monodromy as proved in §4 of
[the analytic calculation](proof.md). For sufficiently large $p$,
work up to $3mp+1+\max_j d_j<p^2$. Split the coefficients of $U$
in that range by valuation into
$$
 U=V_0+p^{-1}V_1+p^{-2}V_2,
$$
with integral $V_i$ at $p$. Here $V_1,V_2$ have orders
$2p+\epsilon_p,3p$ and unit leading coefficients by (2).
The initial terms of $H_j(x,V_0)$ are the fixed ones for
$H_j(x,U)$ and are units for sufficiently large $p$.

Expand $H$ about $V_0$. The first costs $2j-1$ and $2j$ occur at
$$
 (3j-1)p+\epsilon_p+d_j,\qquad 3jp+d_j ,
$$
respectively. For the first, use one copy of $V_1$ and $j-1$
of $V_2$ in the degree-$j$ term, with unit multiplier $j$. For
the second use $j$ copies of $V_2$. Terms of smaller degree in
$U-V_0$ cannot meet those costs. For degree $k>j$ with $l$
copies of $V_2$ the cost is at most $k+l$ and the order is at
least $(2k+l)p$. If $k+l$ reaches a given threshold, this lower
bound exceeds its proposed first index by at least
$p-1-\max d_j$. Thus there is no cancellation or earlier higher
cost.

Each threshold contributes another $\log p$ to the prefix logarithm.
The prime number theorem
$\sum_{p\le u}\log p=u+o(u)$
([Selberg, 1949, (1.1)–(1.2)](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf))
gives the lower bound in (3), since each index differs from its
leading multiple of $p$ by a bounded amount. It gives the matching
upper bound from the multiplier, as prime powers of exponent at
least two contribute $O(\sqrt u\log u)$ to $\log D(u)$.

## 8. Cancelling the leading term

For use in [the prime-class construction](matching.md), put
$J=(A+9E)/10$. Its endpoint is $G$ and $T(G-J)$ still has exact
radius $r$ since $E$ has no logarithm at the nonreal roots of $P$.
The first nonzero term of $J$ is $112x^4$. We determine the first
two denominator costs of $J$ for every prime $p>29$.

Use $CC_+^9$ in (6) and absorb $1/10$ into the outer scalar. Now
$L+9L_+=-8960x^3+O(x^4)$, so $A_1=A_2=0$ and $A_3=-3360i$.
We have $S_p\equiv0$ and $S_{2p}\equiv580i^p q_p(2)\bmod p$.
The proof of (8), this time separating the index $2p$, gives
$$
 S_{3p}-S_{2p}\equiv A_2((CC_+^9)^{[p]})/(2p)\pmod p
$$
where the notation on the right means the moment of the indicated
product. Indeed $1+2(1-U(r))\equiv U(r)^{-2}\bmod p^2$ in the
same block sum. When $p\mid q_p(2)$, the parameter $\tau$
equals one modulo $p^2$, so this moment is zero modulo $p^2$
by the substitution formulas of §2 and $A_2=0$.

For $n\le3p$, all terms of $S_n$ are integral by
$A_p\equiv A_{2p}\equiv0\bmod p$. For $3p<n\le4p$ the index
$3p$ alone gives valuation $-1$. Thus the first cost occurs at
$2p$ if $p\nmid q_p(2)$ and at $3p+1$ otherwise. The second
occurs at $4p$.
