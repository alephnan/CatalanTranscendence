# Compression modulo a prime square

Use the recurrence in [the rate check](proof.md). Fix a prime $p>3$. Congruences hold in $\mathbb Z_{(p)}[s]$ or after adjoining $i$. Write
$$
 h=(p-1)/2,\quad \chi=(-1)^h,\quad U=2^{p-1},\quad
 w=1-(U-1)/2,\quad d_s=\frac{1+s}{\chi+s}.
$$
In these congruences $U^c$ for a half-integer $c$ means $1+c(U-1)$ modulo $p^2$. Thus $w\equiv U^{-1/2}$, with no square-root choice in a finite field.

## Logarithmic solution

Put $C_j(s)=10j(j-1)+3-(2j-1)s$. Use the recurrence
$$
 (j+t)^2 A_j(t)=C_{j+t}(s) A_{j-1}(t)
                       +2(j+t-1)^2 A_{j-2}(t),\qquad
 A_{-1}=0,\quad A_0=1,\qquad j\ge1 .                                 \tag{5}
$$
In this proof $t$ is a shift and $A_j$ depends on $s$. Then $A_j(0)=a_j(s)$. Write $\dot a_j=A'_j(0)$. Both values are integral at $p$ through $j=p-1$.

Use the change of variable and prefactor from [the Legendre calculation](inputs.md). Put
$$
 \begin{gathered}
 k_s=1-s,\quad P=1+2u+2u^2,\quad Q=1-2u+2u^2,\quad
 x=uQ/P,\quad z=-4u^4,\quad M_s(u)=P/(1-k_su),\\
 E_b(z)=\sum_{j\ge0}\left(\frac{(1/2+b)_j}{(1+b)_j}\right)^2z^j,\qquad
 E=E_0,\qquad A_s(x)=\sum_{j\ge0}a_j(s)x^j=M_s(u)E(z).
 \end{gathered}
$$
The factorials in parentheses are rising. We work at $u=x+O(x^2)$. To first order in the shift,
$$
 \sum_{j\ge0} A_j(t)x^j
       =M_s(u)(u/x)^t E_{t/4}(z)+O(t^2).                              \tag{6}
$$
Indeed $z^b E_b(z)$ satisfies the hypergeometric equation modulo $b^2$, as coefficient comparison gives just the residual $b^2 z^b$ for the Euler operator $(z\,d/dz)^2-z(z\,d/dz+1/2)^2$. Remove the constant $(-4)^b$ and put $b=t/4$. The homogeneous pullback in [inputs.md](inputs.md) then gives the shifted recurrence (5) modulo $t^2$ on removing $x^t$. Both constant terms in $x$ are one.

We first prove
$$
 \begin{array}{ll}
 a_{p-1}(s)\equiv d_s U^{3/2},& p\dot a_{p-1}(s)\equiv 2d_s(U-1),\\
 a_p(s)\equiv(3-\chi s)w,&p\dot a_p(s)\equiv4w
 \end{array}
                     \pmod{p^2}.                                     \tag{7}
$$

## Reversal and the two central coefficients

Let
$$
 H(z)=\sum_{j=0}^h\frac{(-h)_j(h+1)_j}{(j!)^2}z^j,\quad
 L=[z^h]H=\chi\binom{p-1}h,\quad
 H^\vee(z)=z^h H(1/z)/L,\quad J=(H+H^\vee)/2.
$$
This shifted Legendre polynomial satisfies $H(1-z)=\chi H(z)$ by its differential equation $[z(1-z)H']'+h(h+1)H=0$ and its leading coefficient. The polynomial solution of degree at most $h$ is unique up to scale by the coefficient recurrence. We have
$$
 H(z)\equiv E(z)\pmod{p^2,z^p},\quad
 L\equiv U^2,\quad H^\vee(z)\equiv E_{-p/2}(z)\pmod{p^2,z^{h+1}}.
$$
For the first congruence pair $(1/2-p/2)_j(1/2+p/2)_j$ before division. For the last use $[z^j]H^\vee=(-h)_j^2/(j!(-2h)_j)$ and pair the denominator factors. For the middle equality $L=\prod_{j=1}^h(1-p/j)$. Expanding $2^p-2=\sum_{j=1}^{p-1}\binom pj$ gives $(2^p-2)/p\equiv\sum_{j=1}^{p-1}(-1)^{j-1}/j\equiv-\sum_{j=1}^h1/j$ modulo $p$, by pairing opposite residues in the full harmonic sum. In particular
$$
 z^h J(1/z)\equiv J(z)\pmod{p^2},\qquad J(1)\equiv\chi U^{-1}\pmod{p^2}.
$$
Indeed $H^\vee\equiv H$ modulo $p$, so the asymmetric part of $J$ vanishes modulo $p^2$.

Put $N_s=(1-k_su)(1-k_{-s}u)^2$. Extract coefficients in (6) by $dx/x=(1-2u-2u^2)^2 du/(uPQ)$. For $j=p-1,p$, this gives
$$
 a_j-p\dot a_j\equiv
 [u^j]\,\frac{N_s}{Q}\left(\frac P Q\right)^{j-p}J(-4u^4)
                       \pmod{p^2}.                                  \tag{8}
$$
The extra logarithm in (6) is $\log(P/Q)$. To degree $p$, $(P/Q)^{-p}\equiv 1-p\log(P/Q)$ modulo $p^2$. All powers of the logarithm of order at least two use only coefficients of index below $p$ in this range. The term of order $p$ still has a factor $p^p/p!$ divisible by $p^2$. For the other factor the needed degrees in $z$ are at most $\lfloor p/4\rfloor$, so $E-(p/4)(\partial_b E_b)|_{b=0}\equiv J$ there. The derivative has zero constant, keeping the mixed terms divisible by $p^2$. This also proves that $p\dot a_p$ is integral at $p$.

The even part of $N_s/P$ and odd part of $N_s/Q$ are, respectively,
$$
 -1+\frac{2+4(2+s)u^2}{1+4u^4},\qquad
 (1+s)u-\frac{2(1+s)u+4(1-s)u^3}{1+4u^4}.
$$
For $p=4e+1$, the two coefficients in (8) are therefore $(-4)^eJ(1)$ and $-(1+s)(-4)^e J(1)$ modulo $p^2$. The central term is counted once because $2\sum_{j=0}^e J_j-J_e\equiv J(1)$ by reversal, where $J_j=[z^j]J$. For $p=4e+3$ we use $2\sum_{j=0}^eJ_j\equiv J(1)$ and obtain $2(2+s)(-4)^eJ(1)$ and $-2(1-s)(-4)^eJ(1)$. In the first case $(-4)^e\equiv U^{1/2}$, in the second $2(-4)^e\equiv-U^{1/2}$ modulo $p^2$. The squares equal $U$ and the signs modulo $p$ follow by expanding $(1+i)^p\equiv1+\chi i$. Each sign has a unique lift modulo $p^2$ since $p$ is odd. We conclude
$$
 a_{p-1}-p\dot a_{p-1}\equiv d_s w,\qquad
 a_p-p\dot a_p\equiv -(1+\chi s)w\pmod{p^2}.                         \tag{9}
$$

## Trace from the three branches

Take the sum of $M_s(u)H(-4u^4)$ over the three roots of $x=uQ/P$, a rational function of $x$. At $u=1/k_s$ the possible simple pole lies over a point with ramification index three, by the displayed logarithmic derivative. It disappears from the sum, since summing the three Laurent series in a local cube root keeps only integral powers. All other finite $u$ are regular. The trace is thus polynomial in $x$ of degree at most $2p-1$, the order of the pole in $u$ at infinity.

At $x=0$, the root near $u=0$ gives $A_s(x)$ modulo $p^2$ through degree $p$. At the other roots $u_\pm=(1\pm i)/2$ one has
$$
 M_s(u_\pm)=s\pm i,\qquad 1-z=P^2 x/u=8(1\pm i)x+O(x^2).
$$
Here $M_s(u)E(1-z)=(s\pm i)A_s(x)$ on the corresponding branch by the same homogeneous equation and uniqueness at zero. All three inverse branches have integral series at $p$ by the unit derivatives. Use $H(z)=\chi H(1-z)$ and subtract the first missed coefficient $[z^p]E=\binom{2p}p^2/16^p\equiv U^{-4}/4$ in the last two branches. The central binomial congruence follows from $\binom{2p}p=2\prod_{j=1}^{p-1}(1+p/j)$. Since $(1\pm i)^p\equiv (1\pm\chi i)U^{1/2}$, the trace coefficients in degrees $p-1,p$ are
$$
 D_s a_{p-1}(s),\qquad D_s a_p(s)-4(\chi s-1)w,\qquad D_s=1+2\chi s
                       \pmod{p^2}.                                   \tag{10}
$$

At infinity only $u=\infty$ contributes to positive powers of $x$. Write $v=-1/(2u)$, $y=-1/(2x)=vQ(v)/P(v)$. Then $z(u)=1/z(v)$ and $M_s(u)=y M_{-s}(v)/(k_s v^2)$. The contribution is
$$
 \frac{L(-4)^{-h}}{k_s} y^{1-2p}
      M_{-s}(v)(v/y)^{-2p}H^\vee(-4v^4).
$$
Through degree $p$ in the series following $y^{1-2p}$, (6) gives coefficients $a_j(-s)-2p\dot a_j(-s)$ modulo $p^2$. The degree-$p$ logarithm is handled just as in (8). Set $c_s=\chi U^2/k_s$. Comparing with (10) and applying (9) gives
$$
 \begin{aligned}
 D_s a_{p-1}(s)
    &\equiv c_s[-2(1-\chi s)w-a_p(-s)],\\
 D_s a_p(s)-4(\chi s-1)w
    &\equiv-2c_s[2d_{-s}w-a_{p-1}(-s)] .
 \end{aligned}                                                       \tag{11}
$$
Pair the first row with the second at the opposite sign. The determinant $D_s D_{-s}+2c_s c_{-s}$ is $-12$ modulo $p$, a unit. Substitution shows the two undifferentiated values in (7) solve both rows, using $U^2(2w-U^{3/2})\equiv w$. The other two values now follow from (9).

## Passing an entire block

Use (5) and let $B_{-1}(t)=1$, $B_0(t)=0$ with the same recurrence. Each $B_j(t)$, $j\ge1$, has a factor $t^2$ before division by the squared index denominators. Put
$$
 \begin{pmatrix} A_p(t)&B_p(t)\\ A_{p-1}(t)&B_{p-1}(t)\end{pmatrix}
 =
 \begin{pmatrix}
 F(t)/(p+t)^2 & t^2 J_1(t)/(p+t)^2\\
 R(t)&t^2 J_2(t)
 \end{pmatrix}.
$$
The four functions $F,J_1,R,J_2$ are regular with integral power series at $t=0$ over $\mathbb Z_{(p)}[s]$. Reversing the numerator continuant of $F$ sends $(s,t)$ to $(-s,-p-t)$ without changing it. Indeed after clearing $\prod_{j=1}^{p-1}(j+t)^2$, a singleton $j$ in $1,\dots,p$ contributes $C_{j+t}(s)$ and a pair $j,j+1$ contributes $2(j+t)^4$. Reversal preserves these factors since $C_{1-x}(-s)=C_x(s)$, and the denominator product is unchanged too.

Modulo $p^2$, $F(mp)/p^2$ is polynomial in $m$ of degree at most three, since (7) gives
$$
 F(0)/p^2=a_p\equiv w C_1(\chi s),\qquad
 F'(0)/p=2a_p+p\dot a_p\equiv w(10-2\chi s).
$$
The constant and linear coefficients thus agree with $w C_{m+1}(\chi s)$, and reversal gives agreement of value and derivative at $m=-1$ as well. The difference is divisible by $m^2(m+1)^2$, proving
$$
 F(mp)/p^2\equiv w C_{m+1}(\chi s),\qquad
 R(mp)\equiv d_s U^{2m+3/2}\pmod{p^2}.                                \tag{12}
$$
The second follows directly from (7). Taking determinants in the block transfer gives $FJ_2-J_1 R=(-2)^p$. Consequently $J_1(mp)R((m-1)p)\equiv2w^2$ modulo $p^2$.

Apply this transfer first to $c=a$ and then to $c=p^2 b$. At index $p$ the initial data of the latter give
$$
 p^2 b_p a_{p-1}\equiv (-2)^{p-1} b_1\pmod{p^2}
$$
by the consecutive determinant (3) and integrality of $b_{p-1}$. Thus $p^2 b_p\equiv w\chi b_1(\chi s)$. For $1\le m\le p-2$ the entry just before $mp$ is congruent to $R((m-1)p)c_{(m-1)p}$ by the second row, also at $m=1$ by the initial values. All entries remain integral by induction. The first row therefore gives
$$
 (m+1)^2 c_{(m+1)p}\equiv
 w C_{m+1}(\chi s)c_{mp}+2m^2 w^2 c_{(m-1)p}\pmod{p^2}.
$$
The solution at multiples of $p$ is the stated one in (2). Inside the block the transfer from $c_{mp-1}$ has a factor $(mp)^2$, and $A_j(mp)\equiv a_j+mp\dot a_j$ for $0\le j<p$. For $m=0$ the second sequence is zero modulo $p^2$ before index $p$. This proves [the full congruences](proof.md) including indices at which $a_j$ is a nonunit.
